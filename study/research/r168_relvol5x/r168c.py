# r168c (9 Dec night): 250dH + rv>=5 (r168b analysis) -> B rule: buy event close, stop -10% / target +20% (close basis next days, gap-aware on daily low/high), max 250d; vs rv 1-2 control.
# Also excludes circuit-like days (close>=high*0.998) per r193 lesson. Eras. u500 (survivorship bias).
import sys, os, numpy as np, pandas as pd
sys.path.insert(0, '/home/claude/market-data/study'); from ni_common import load
P = load(); a, c, v, h, l = P['a'], P['c'], P['v'], P['h'], P['l']
r = a / c; H = h; L = l   # h,l already adj-scaled in loader
v30 = v.rolling(30).mean().shift(1); v10 = v.rolling(10).mean(); rv = v / v30; chg = a.pct_change(fill_method=None) * 100
liq = (v10 > 1e5) & (v30 > 1e5) & (c > 20); hi = a >= a.rolling(250, min_periods=200).max()
nocirc = a < H * 0.998
ev = {'250dH rv>=5': hi & (rv >= 5) & (chg > 1) & liq & nocirc, '250dH rv 1-2 (control)': hi & (rv >= 1) & (rv < 2) & (chg > 1) & liq & nocirc}
A, HH, LL = a.values, H.values, L.values; idx = a.index
for k, E in ev.items():
    rows = []
    ii, jj = np.where(E.fillna(False).values)
    last = {}
    for i, j in zip(ii, jj):
        if last.get(j, -999) > i - 20: continue
        last[j] = i; e = A[i, j]; res = None
        for t in range(i + 1, min(i + 251, len(idx))):
            if np.isnan(A[t, j]): break
            if LL[t, j] <= e * 0.9: res = -10.25; break
            if HH[t, j] >= e * 1.2: res = 19.75; break
        if res is None:
            t = min(i + 250, len(idx) - 1)
            if np.isnan(A[t, j]): continue
            res = (A[t, j] / e - 1) * 100 - 0.25
        rows.append((idx[i], res))
    R = pd.DataFrame(rows, columns=['d', 'res']); R['era'] = pd.cut(R.d.dt.year, [2002, 2012, 2020, 2027], labels=['2003-12', '2013-20', '2021-26'])
    g = R.groupby('era', observed=True).res.agg(['count', 'mean', lambda x: (x > 19).mean() * 100]).round(2)
    print(k, 'n', len(R), 'avg', round(R.res.mean(), 2), 'hit20', round((R.res > 19).mean() * 100, 1)); print(g.to_string())
