"""r280 (16 Dec raat): LAI-DAM-JAN (office-PC local AI: Damodaran).
Rules written before results:
 A 'Midday swoon': Nifty falls 11:30->13:30 on average? Measure avg/t/sign% of window return 11:30-13:30 vs other same-length windows
   (9:30-11:30, 13:30-15:25); and conditional: morning (9:15->11:30) up vs down. Placebo = all other 2-hour windows (start every 15 min).
   Tradable check: short 11:30, cover 13:30, cost 2 pts (futures proxy). Data Kaggle NIFTY 1-min 2015-May 2026.
 B January / year-end small-cap effect in India: monthly return of 'small' (bottom 30% by 250d avg turnover, liq D out) minus 'large'
   (top 30%), by calendar month, 2004-26 (survivor panel u1000+u2000 -> small-cap bias up, noted) + survivorship-free F&O futures (2011-26).
   Also: last-12m losers (bottom 30% 12m return) among small: Jan excess vs other months (US tax-loss), and April (India FY ends March, r144).
   Bar: month's small-minus-large clearly > other months (t>2 across years) and + in both halves (2004-14, 2015-26)."""
import sys, glob, numpy as np, pandas as pd
sys.path.insert(0, '/home/claude/market-data/study')
from ni_common import load
# ---- A
m = pd.read_csv('/home/claude/market-data/data/intraday_long/NIFTY50_1min_2015_2026.csv.gz', parse_dates=['date'])
m['hm'] = m.date.dt.hour*100 + m.date.dt.minute; m = m[(m.hm >= 915) & (m.hm < 1530)]
m['d'] = m.date.dt.normalize()
px = m.pivot_table(index='d', columns='hm', values='close', aggfunc='last')
op = m.groupby('d').open.first()
def at(hm): return px[hm] if hm in px else None
print('A: days', len(px), px.index[0].date(), px.index[-1].date())
def win(a, b): return (px[b] / px[a] - 1) * 100
rows = []
times = [t for t in px.columns if t % 15 == 0 and 930 <= t <= 1325]
def add2h(t):
    h, mm = divmod(t, 100); mm += 120; h += mm // 60; mm %= 60; return h*100+mm
for a in times:
    b = add2h(a)
    if b not in px or b > 1525: continue
    w = win(a, b).dropna(); rows.append(dict(win=f'{a}-{b}', n=len(w), avg_bp=round(w.mean()*100, 2), t=round(w.mean()/(w.std()/np.sqrt(len(w))), 2), up_pct=round((w > 0).mean()*100, 1)))
W = pd.DataFrame(rows); print(W.to_string(index=False))
sw = win(1130, 1330).dropna(); mor = ((px[1130] / op - 1) * 100).reindex(sw.index)
yr = sw.index.year
print('swoon by year (bp):', ' '.join(f"{y}:{sw[yr == y].mean()*100:.1f}" for y in sorted(set(yr))))
print('morning up -> swoon avg bp', round(sw[mor > 0].mean()*100, 2), 'n', (mor > 0).sum(), '| morning down ->', round(sw[mor < 0].mean()*100, 2), 'n', (mor < 0).sum())
pts = (px[1130] - px[1330]).dropna() - 2
print('short 11:30 cover 13:30, net pts/day', round(pts.mean(), 2), 'win%', round((pts > 0).mean()*100, 1), 'pctile among 2h windows by avg:', int((W.avg_bp > sw.mean()*100).mean()*100))
# ---- B
P = load(); a = P['a']; v = P['v']; c = P['c']
me = pd.DatetimeIndex(a.index.to_series().groupby(a.index.to_period('M')).last().values)
to = (c * v).rolling(250, min_periods=200).mean()
res = []
for i in range(12, len(me) - 1):
    d, d2 = me[i], me[i+1]
    t = to.loc[d].dropna(); t = t[a.loc[d, t.index].notna()]
    if len(t) < 100: continue
    fr = (a.ffill().loc[d2, t.index] / a.loc[d, t.index] - 1) * 100
    fr = fr.replace([np.inf, -np.inf], np.nan).where(lambda x: x.abs() < 300)
    r12 = (a.loc[d, t.index] / a.loc[me[i-12], t.index] - 1)
    small = t <= t.quantile(0.3); large = t >= t.quantile(0.7)
    los = r12 <= r12.quantile(0.3)
    res.append(dict(d=d2, mon=d2.month, yr=d2.year, smb=fr[small].mean() - fr[large].mean(), los_small=fr[small & los].mean() - fr[small].mean(), mkt=fr.mean()))
R = pd.DataFrame(res)
def tab(R, label):
    out = []
    for mo in range(1, 13):
        x = R[R.mon == mo]; y = R[R.mon != mo]
        tt = lambda s: round(s.mean()/(s.std()/np.sqrt(len(s))), 2)
        out.append(dict(panel=label, month=mo, smb_median=round(x.smb.median(), 2), ex_2009_2020=round(x[~x.yr.isin([2009, 2020])].smb.mean(), 2), yrs=len(x), smb=round(x.smb.mean(), 2), t_smb=tt(x.smb), smb_h1=round(x[x.yr <= 2014].smb.mean(), 2), smb_h2=round(x[x.yr > 2014].smb.mean(), 2),
                        smb_pos_pct=round((x.smb > 0).mean()*100), los_small=round(x.los_small.mean(), 2), t_los=tt(x.los_small), mkt=round(x.mkt.mean(), 2)))
    O = pd.DataFrame(out); print(O.to_string(index=False)); print(label, 'all-months smb avg', round(R.smb.mean(), 2), 'los_small avg', round(R.los_small.mean(), 2)); return O
O1 = tab(R, 'survivor u1000 (turnover size)')
# F&O surv-free: size by futures OI*price proxy? use EQ turnover from deliv qty * fut close
IDX = ['NIFTY','BANKNIFTY','FINNIFTY','MIDCPNIFTY','NIFTYNXT50','NIFTYIT','NIFTYINFRA','NIFTYPSE','NIFTYMID50','NIFTYCPSE','CNXIT','CNXINFRA','CNXPSE','BANKEX','SENSEX']
F = pd.concat([pd.read_csv(f) for f in sorted(glob.glob('/home/claude/nse_hist/fo/*.csv.gz'))]); F['date'] = pd.to_datetime(F.date)
PX = F[~F.symbol.isin(IDX)].pivot_table(index='date', columns='symbol', values='fut_close', aggfunc='last').sort_index()
D = pd.concat([pd.read_csv(f, usecols=['date','symbol','series','qty']) for f in sorted(glob.glob('/home/claude/nse_hist/deliv/*.csv.gz'))])
D = D[D.series == 'EQ']; D['date'] = pd.to_datetime(D.date); D = D[D.symbol.isin(PX.columns) & (D.date >= PX.index[0])]
V = D.pivot_table(index='date', columns='symbol', values='qty', aggfunc='last').reindex(index=PX.index, columns=PX.columns)
r = PX.pct_change(fill_method=None); r = r.where((r.abs() <= 0.25) | r.isna(), 0.0)
idx = (1 + r.fillna(0)).cumprod().where(PX.notna())
to = (PX * V).rolling(250, min_periods=150).mean()
me = pd.DatetimeIndex(PX.index.to_series().groupby(PX.index.to_period('M')).last().values)
res = []
for i in range(12, len(me) - 1):
    d, d2 = me[i], me[i+1]
    t = to.loc[d].dropna(); t = t[idx.loc[d, t.index].notna()]
    if len(t) < 60: continue
    fr = (idx.ffill().loc[d2, t.index] / idx.loc[d, t.index] - 1) * 100
    r12 = (idx.loc[d, t.index] / idx.loc[me[i-12], t.index] - 1)
    small = t <= t.quantile(0.3); large = t >= t.quantile(0.7); los = r12 <= r12.quantile(0.3)
    res.append(dict(d=d2, mon=d2.month, yr=d2.year, smb=fr[small].mean() - fr[large].mean(), los_small=fr[small & los].mean() - fr[small].mean(), mkt=fr.mean()))
O2 = tab(pd.DataFrame(res), 'F&O surv-free (turnover size)')
pd.concat([W.assign(part='A'), O1, O2]).to_csv('r280_table.csv', index=False)
