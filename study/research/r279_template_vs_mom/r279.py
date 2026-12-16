"""r279 (16 Dec raat): r265 A follow-up — Minervini trend template: does it ADD anything on top of plain 12-1 momentum?
Written before results. Monthly (month-end) cross-section. Groups by MOM12-1 quintile (Q5 top) x template ON/OFF.
Forward 1m and 3m return minus EW-universe return (same stocks present). Double-check: within MOM Q5, template ON - OFF.
And regression-style: within each MOM decile, ON-OFF average (controls momentum).
Panels: (1) u1000+u2000 survivor panel (ni_common, adj close, liq D out) 2004-26; (2) survivorship-free F&O futures close 2011-26
(delisted -> last price). Template on close-only data (same 8 conditions as r265; 52w hi/lo from closes)."""
import sys, glob, os, numpy as np, pandas as pd
sys.path.insert(0, '/home/claude/market-data/study')
from ni_common import load
def template(c):
    s50, s150, s200 = c.rolling(50).mean(), c.rolling(150).mean(), c.rolling(200).mean()
    lo, hi = c.rolling(250, min_periods=240).min(), c.rolling(250, min_periods=240).max()
    tt = (c > s150) & (c > s200) & (s150 > s200) & (s200 > s200.shift(21)) & (s50 > s150) & (c > s50) & (c >= 1.3*lo) & (c >= 0.75*hi)
    return tt & s200.shift(21).notna() & lo.notna()
def run(px, name, start):
    px = px.loc[start:]
    me = pd.DatetimeIndex(px.index.to_series().groupby(px.index.to_period('M')).last().values)
    tt = template(px)
    ff = px.ffill()
    rows = []
    for i in range(12, len(me) - 3):
        d = me[i]
        live = px.loc[d].notna() & (px.loc[me[i-12]:d].notna().sum() >= 230)
        cols = live[live].index
        mom = (px.loc[me[i-1], cols] / px.loc[me[i-12], cols] - 1).dropna()
        if len(mom) < 80: continue
        cols = mom.index
        for h in (1, 3):
            fr = (ff.loc[me[i+h], cols] / px.loc[d, cols] - 1) * 100
            ex = fr - fr.mean()
            q = pd.qcut(mom.rank(method='first'), 5, labels=False) + 1
            dq = pd.qcut(mom.rank(method='first'), 10, labels=False) + 1
            t = tt.loc[d, cols]
            rows.append(dict(d=d, h=h, **{f'Q{k}_{"on" if o else "off"}': ex[(q == k) & (t == o)].mean() for k in range(1, 6) for o in (True, False)},
                             **{f'nQ5_on': int(((q == 5) & t).sum()), 'nQ5_off': int(((q == 5) & ~t).sum()), 'nON': int(t.sum()), 'n': len(cols)},
                             ctrl=np.nanmean([ex[(dq == k) & t].mean() - ex[(dq == k) & ~t].mean() for k in range(1, 11) if ((dq == k) & t).sum() >= 3 and ((dq == k) & ~t).sum() >= 3]),
                             top10mom=ex[mom.rank(ascending=False) <= 20].mean(),
                             top20_on=ex[mom[t].rank(ascending=False).reindex(cols) <= 20].mean() if t.sum() >= 20 else np.nan,
                             on_all=ex[t].mean()))
    R = pd.DataFrame(rows).set_index('d')
    out = []
    for h in (1, 3):
        x = R[R.h == h]
        for era, a, b in [('ALL', '2000', '2027'), ('to2012', '2000', '2012'), ('2013-20', '2013', '2020'), ('2021-26', '2021', '2027')]:
            y = x.loc[a:b]
            if len(y) < 12: continue
            def tt_(s):
                s = s.dropna(); return round(s.mean() / (s.std() / np.sqrt(len(s))) * (1 if h == 1 else 1/np.sqrt(3)), 2) if len(s) > 5 else np.nan
            out.append(dict(panel=name, h=h, era=era, months=len(y),
                            Q5_on=round(y.Q5_on.mean(), 2), Q5_off=round(y.Q5_off.mean(), 2), Q5diff=round((y.Q5_on - y.Q5_off).mean(), 2), t_Q5diff=tt_(y.Q5_on - y.Q5_off),
                            Q1_on=round(y.Q1_on.mean(), 2), Q1_off=round(y.Q1_off.mean(), 2), Q3_on=round(y.Q3_on.mean(), 2), Q3_off=round(y.Q3_off.mean(), 2),
                            decile_ctrl=round(y.ctrl.mean(), 2), t_ctrl=tt_(y.ctrl),
                            top20mom=round(y.top10mom.mean(), 2), top20mom_in_tmpl=round(y.top20_on.mean(), 2), t_top20diff=tt_(y.top20_on - y.top10mom),
                            on_all=round(y.on_all.mean(), 2), pctQ5_on=round((y.nQ5_on / (y.nQ5_on + y.nQ5_off)).mean() * 100, 0)))
    return pd.DataFrame(out)
P = load(); A = run(P['a'], 'survivor u1000', '2003-01-01')
IDX = ['NIFTY','BANKNIFTY','FINNIFTY','MIDCPNIFTY','NIFTYNXT50','NIFTYIT','NIFTYINFRA','NIFTYPSE','NIFTYMID50','NIFTYCPSE','CNXIT','CNXINFRA','CNXPSE','BANKEX','SENSEX']
F = pd.concat([pd.read_csv(f) for f in sorted(glob.glob('/home/claude/nse_hist/fo/*.csv.gz'))]); F['date'] = pd.to_datetime(F.date)
PX = F[~F.symbol.isin(IDX)].pivot_table(index='date', columns='symbol', values='fut_close', aggfunc='last').sort_index()
r = PX.pct_change(fill_method=None); r = r.where((r.abs() <= 0.25) | r.isna(), 0.0)
idx = (1 + r.fillna(0)).cumprod().where(PX.notna())
B = run(idx, 'F&O surv-free', '2010-01-01')
R = pd.concat([A, B]); pd.set_option('display.width', 300); pd.set_option('display.max_columns', 40)
print(R.to_string(index=False)); R.to_csv('r279_table.csv', index=False)
