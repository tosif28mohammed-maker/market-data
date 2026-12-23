# r390 (23 Dec 2026 deep): yahi jaanch fo_clean.py ke sahi returns se (asli crash rakhe, index/demerger hataye)
"""r278: r277 C (Dhan breakout: green breakout day + RSI14>65 + volume > prev) survivorship-free.
Universe = every stock ever in F&O (nse_hist fo/ 2010-26, delisted/removed included). Price = near futures close
(no dividends; |r|>25% days set 0 = rollover/split glitch). Volume = NSE EQ traded qty (nse_hist deliv/).
No OHLC in this data -> 'breakout' proxy = close > max(prev 5 closes) (green, new 5-day closing high).
Event: proxy breakout + RSI14>65 + vol>1.02*prev vol; placebo: proxy breakout without cond.
Forward 20/60d return; if stock leaves F&O/delists inside window -> last available price (ffill) = exit.
Excess vs equal-weight of all F&O stocks present that day. Thin 10 days per stock. Compare: all vs survivors only
(symbols still in today's universe500). Also near-52wH split (momentum overlap, as r277c)."""
import glob, os, numpy as np, pandas as pd
IDX = ['NIFTY','BANKNIFTY','FINNIFTY','MIDCPNIFTY','NIFTYNXT50','NIFTYIT','NIFTYINFRA','NIFTYPSE','NIFTYMID50','NIFTYCPSE','CNXIT','CNXINFRA','CNXPSE','BANKEX','SENSEX']
F = pd.concat([pd.read_csv(f) for f in sorted(glob.glob('/home/claude/nse_hist/fo/*.csv.gz'))]); F['date'] = pd.to_datetime(F.date)
F = F[~F.symbol.isin(IDX)]
PX = F.pivot_table(index='date', columns='symbol', values='fut_close', aggfunc='last').sort_index()
D = pd.concat([pd.read_csv(f, usecols=['date','symbol','series','qty']) for f in sorted(glob.glob('/home/claude/nse_hist/deliv/*.csv.gz'))])
D = D[D.series == 'EQ']; D['date'] = pd.to_datetime(D.date)
D = D[D.symbol.isin(PX.columns) & (D.date >= PX.index[0])]
V = D.pivot_table(index='date', columns='symbol', values='qty', aggfunc='last').reindex(index=PX.index, columns=PX.columns)
import sys as _s;_s.path.insert(0,'/home/claude/market-data/study/champion');import fo_clean as _fc;_,_FR,_=_fc.load();PX=PX[[c for c in PX.columns if c in _FR.columns]];r=_FR.reindex(index=PX.index,columns=PX.columns).where(PX.notna())  # r389b: fo_clean SAHI returns
idx = (1 + r.fillna(0)).cumprod().where(PX.notna())
surv = set(os.path.basename(f)[:-7] for d in ('u1000','u2000') for f in glob.glob(f'/home/claude/u500/{d}/daily/*.csv.gz'))
print('F&O symbols', PX.shape[1], 'survivors', len(set(PX.columns) & surv), 'days', len(PX), PX.index[0].date(), PX.index[-1].date(), 'vol coverage', round(V.notna().sum().sum()/PX.notna().sum().sum(),2))
def rsi(s, n=14):
    d = s.diff(); up = d.clip(lower=0); dn = -d.clip(upper=0)
    return 100 - 100/(1 + up.ewm(alpha=1/n, adjust=False, min_periods=n).mean()/dn.ewm(alpha=1/n, adjust=False, min_periods=n).mean())
mkt = r.mean(axis=1); cm = np.log1p(mkt.fillna(0)).cumsum()
ffi = idx.ffill()  # last available price carried (delisted exit)
def fwd(h):
    end = ffi.shift(-h)
    # only if stock had price at event and window lies inside data
    fr = (end / idx - 1) * 100
    fm = np.expm1(cm.shift(-h) - cm) * 100
    ok = pd.Series(np.arange(len(idx)) + h < len(idx), index=idx.index)
    return fr.where(ok, axis=0).sub(fm, axis=0), fr.where(ok, axis=0)
def thin(ev, gap=10):
    arr = ev.values.copy()
    for j in range(arr.shape[1]):
        last = -10**9
        for i in np.flatnonzero(arr[:, j]):
            if i - last < gap: arr[i, j] = False
            else: last = i
    return pd.DataFrame(arr, index=ev.index, columns=ev.columns)
c = idx
bo = (c > c.shift(1).rolling(5).max()) & (r > 0)
cond = (rsi(c) > 65) & (V > 1.02 * V.shift(1))
bo = bo.reindex(columns=c.columns).fillna(False).astype(bool); cond = cond.reindex(index=c.index, columns=c.columns).fillna(False).astype(bool)
ev = thin(bo & cond); pl = thin(bo & ~cond & V.reindex(index=c.index, columns=c.columns).notna())
hi = c.rolling(250, min_periods=200).max(); near = c >= 0.98 * hi
scol = pd.Series([s in surv for s in c.columns], index=c.columns)
ERAS = [('ALL','2011','2026'),('2011-15','2011','2015'),('2016-20','2016','2020'),('2021-26','2021','2026')]
rows = []
for h in (20, 60):
    ex, raw = fwd(h)
    for uni in ('all', 'surv', 'dead'):
        colm = scol if uni == 'surv' else (~scol if uni == 'dead' else scol | True)
        for nm, e, p in [('C', ev, pl), ('C_near52wH', ev & near, pl & near), ('C_notnear', ev & ~near & hi.notna(), pl & ~near & hi.notna())]:
            for era, a, b in ERAS:
                em = e.loc[a:b, colm[colm].index]; pm = p.loc[a:b, colm[colm].index]
                v = ex.loc[a:b, em.columns].where(em).stack().dropna(); pv = ex.loc[a:b, pm.columns].where(pm).stack().dropna()
                rv = raw.loc[a:b, em.columns].where(em).stack().dropna() - 0.25
                if len(v) < 20: continue
                bd = ex.loc[a:b, em.columns].where(em).mean(axis=1).dropna()
                t = bd.mean()/(bd.std()/np.sqrt(len(bd)))
                rows.append(dict(h=h, uni=uni, study=nm, era=era, n=len(v), excess=round(v.mean(),2), med=round(v.median(),2), t=round(t,2),
                                 placebo=round(pv.mean(),2), vs_pl=round(v.mean()-pv.mean(),2), raw_net=round(rv.mean(),2), win=round((rv>0).mean()*100,1),
                                 avgwin_loss=round(rv[rv>0].mean()/-rv[rv<=0].mean(),2)))
R = pd.DataFrame(rows); pd.set_option('display.width', 250); pd.set_option('display.max_rows', 500)
print(R.to_string(index=False))
R.to_csv(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'r278_table_foclean.csv'), index=False)
