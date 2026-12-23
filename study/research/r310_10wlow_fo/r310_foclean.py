# r390 (23 Dec 2026 deep): yahi jaanch fo_clean.py ke sahi returns se (asli crash rakhe, index/demerger hataye)
"""r310: i171 (F&O 10-week-low reversal) survivorship-free CLOSE-ONLY proxy on F&O list 2010-26.
Weekly 'low/high' = min/max of daily futures closes in the week. Signal week: weekly low = lowest of last 10 weeks AND
weekly close in top 25% of that week's close-range. Entry: first daily close in next 2 weeks above signal-week max close.
Forward 20/60 trading days excess vs EW F&O. Placebo: weeks at 10w low with close NOT in top 25% -> same entry trigger.
Also market<200DMA (EW F&O index) split as r131. Survivors vs delisted shown."""
import glob, os, numpy as np, pandas as pd
IDX = ['NIFTY','BANKNIFTY','FINNIFTY','MIDCPNIFTY','NIFTYNXT50','NIFTYIT','NIFTYINFRA','NIFTYPSE','NIFTYMID50','NIFTYCPSE','CNXIT','CNXINFRA','CNXPSE','BANKEX','SENSEX']
F = pd.concat([pd.read_csv(f) for f in sorted(glob.glob('/home/claude/nse_hist/fo/*.csv.gz'))]); F['date'] = pd.to_datetime(F.date)
F = F[~F.symbol.isin(IDX)]
PX = F.pivot_table(index='date', columns='symbol', values='fut_close', aggfunc='last').sort_index()
import sys as _s;_s.path.insert(0,'/home/claude/market-data/study/champion');import fo_clean as _fc;_,_FR,_=_fc.load();PX=PX[[c for c in PX.columns if c in _FR.columns]];r=_FR.reindex(index=PX.index,columns=PX.columns).where(PX.notna())  # r389b: fo_clean SAHI returns
c = (1 + r.fillna(0)).cumprod().where(PX.notna()); ffi = c.ffill()
surv = set(os.path.basename(f)[:-7] for d in ('u1000','u2000') for f in glob.glob(f'/home/claude/u500/{d}/daily/*.csv.gz'))
scol = np.array([s in surv for s in c.columns])
mkt = r.mean(axis=1); cm = np.log1p(mkt.fillna(0)).cumsum(); eqi = np.exp(cm); m200 = eqi > eqi.rolling(200).mean()
wk = pd.Series(c.index.to_period('W'), index=c.index)
Wl = c.groupby(wk.values).min(); Wh = c.groupby(wk.values).max(); Wc = c.groupby(wk.values).last()
low10 = Wl <= Wl.rolling(10, min_periods=10).min(); pos = (Wc - Wl) / (Wh - Wl).replace(0, np.nan)
sig = low10 & (pos >= 0.75); pla = low10 & (pos < 0.75)
weeks = list(Wl.index); widx = {w: i for i, w in enumerate(weeks)}
dates_by_week = c.index.to_series().groupby(wk.values).apply(list)
def entries(S):
    E = np.zeros(c.shape, bool); pos_of = {d: i for i, d in enumerate(c.index)}
    cv = c.values
    for j, sym in enumerate(c.columns):
        ws = S.index[S[sym].values]
        for w in ws:
            k = widx[w]
            if k + 2 >= len(weeks): continue
            trig = Wh.iloc[k, j]
            for w2 in (weeks[k + 1], weeks[k + 2]):
                done = False
                for d in dates_by_week[w2]:
                    i = pos_of[d]
                    if cv[i, j] > trig: E[i, j] = True; done = True; break
                if done: break
    return pd.DataFrame(E, index=c.index, columns=c.columns)
Es, Ep = entries(sig), entries(pla)
out = []
def Pp(s): print(s); out.append(s)
for h in (20, 60):
    fr = (ffi.shift(-h) / c - 1) * 100; fm = np.expm1(cm.shift(-h) - cm) * 100
    ok = pd.Series(np.arange(len(c)) + h < len(c), index=c.index)
    ex = fr.where(ok, axis=0).sub(fm, axis=0); raw = fr.where(ok, axis=0)
    for era, a0, a1 in [('ALL', '2010', '2026'), ('2010-15', '2010', '2015'), ('2016-20', '2016', '2020'), ('2021-26', '2021', '2026'), ('Nov23+', '2023-11', '2026')]:
        for lab, mm in [('all', None), ('mkt<200', ~m200)]:
            def v(E, cols=None):
                e = E.loc[a0:a1]
                if mm is not None: e = e & mm.loc[a0:a1].values[:, None]
                x = ex.loc[a0:a1].where(e)
                if cols is not None: x = x.loc[:, cols]
                return x.stack().dropna(), raw.loc[a0:a1].where(e).stack().dropna()
            s, sr = v(Es); p, _ = v(Ep); ns, _ = v(Es, ~scol)
            if len(s) < 10: continue
            Pp(f'h{h} {era:8s} {lab:7s}: signal n{len(s)} excess {s.mean():+.2f} (raw {sr.mean():+.2f}, win {(sr>0.25).mean()*100:.0f}%) vs placebo {p.mean():+.2f} (n{len(p)}) diff {s.mean()-p.mean():+.2f} | delisted part {ns.mean():+.2f} (n{len(ns)})')
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'r310_out_foclean.txt'), 'w').write('\n'.join(out))
