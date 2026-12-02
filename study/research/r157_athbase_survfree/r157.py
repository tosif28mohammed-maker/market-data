# r157: survivorship check for r137 (5y+ base ATH breakout) on F&O panel (nse_hist fo/, delisted incl., futures-close index, data from 2010 so ATH = high since 2010)
# monthly close first time above prior max (of monthly closes since 2010) with prior max set >= 36 / 60 months earlier -> B rule (-10/+20 on daily path, 250d) + 120d excess vs EW F&O
import glob, os, numpy as np, pandas as pd
F = pd.concat([pd.read_csv(f) for f in sorted(glob.glob('/home/claude/nh/fo/*.csv.gz'))]); F['date'] = pd.to_datetime(F.date)
PX = F.pivot_table(index='date', columns='symbol', values='fut_close', aggfunc='last').sort_index()
PX = PX.drop(columns=[c for c in PX.columns if 'NIFTY' in c], errors='ignore')
r = PX.pct_change(fill_method=None); r = r.where((r.abs() <= 0.25) | r.isna(), 0.0)  # keep NaN for absent symbols (fix 2 Dec 23:40)
I = (1 + r.fillna(0)).cumprod().where(PX.notna())
surv = set(os.path.basename(f)[:-7] for d in ('u1000', 'u2000') for f in glob.glob(f'/home/claude/u500/{d}/daily/*.csv.gz'))
M = I.resample('ME').last()
ew = r.mean(axis=1).fillna(0); EWI = (1 + ew).cumprod()
rows = []
for s in M.columns:
    m = M[s]; ok = m.notna()
    if ok.sum() < 40: continue
    best = -np.inf; bi = -1; vals = m.values
    for k in range(len(vals)):
        v = vals[k]
        if np.isnan(v): continue
        if bi >= 0 and v > best and (k - bi) >= 36:
            d = m.index[k]; di = I.index[I.index.get_indexer([d], method='ffill')[0]]
            i = I.index.get_loc(di); path = I[s].iloc[i+1:i+251].dropna(); e = I[s].iloc[i]
            res = None
            for x in path.values:
                if x <= e * 0.9: res = -10.25; break
                if x >= e * 1.2: res = 19.75; break
            if res is None and len(path): res = (path.iloc[-1] / e - 1) * 100 - 0.25
            j = min(i + 120, len(I) - 1); seg = I[s].iloc[i:j+1].ffill()
            x120 = (seg.iloc[-1] / e - 1) * 100 - (EWI.iloc[j] / EWI.iloc[i] - 1) * 100
            rows.append(dict(s=s, d=d, base=k - bi, res=res, x120=x120, surv=s in surv))
        if v > best: best, bi = v, k
R = pd.DataFrame(rows).dropna()
for lab, x in [('all (surv-free)', R), ('survivors', R[R.surv]), ('non-survivors', R[~R.surv])]:
    for b in (36, 60):
        y = x[x.base >= b]
        if len(y) == 0: continue
        print(f"{lab:16s} base>={b}m n{len(y):4d} B avg {y.res.mean():+.2f} hit20 {((y.res>19).mean()*100):.0f}% x120 {y.x120.mean():+.2f} (median {y.x120.median():+.2f})")
R.to_csv('/home/claude/market-data/study/research/r157_athbase_survfree/r157_signals.csv', index=False)
