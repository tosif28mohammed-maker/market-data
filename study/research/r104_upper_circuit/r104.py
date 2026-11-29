# ROBOT
# r104: DHAN Fat Tail Ep2 claim (UC-01): stock closing at upper band -> next day gaps up often,
# but next open->close negative on average. Plus: is it a buy (close) / sell signal for 1-20d?
# Proxy for band lock (no band history): day ret >= band-0.5% and close >= 0.997*high.
import sys, os, numpy as np, pandas as pd
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..'))
from ni_common import load, era_mask, COST
P = load(); a, o, h = P['a'], P['o'], P['h']
r1 = a.pct_change(fill_method=None) * 100
mkt = (r1.where(r1.abs() < 50)).mean(axis=1)
gap = (o.shift(-1) / a - 1) * 100            # next open vs today close
oc = (a.shift(-1) / o.shift(-1) - 1) * 100   # next open->close
def fwdx(start, n):  # excess % from price 'start' to close n days later
    f = (a.shift(-n) / start - 1) * 100
    cm = np.log1p(mkt.fillna(0) / 100).cumsum()
    return f, f
cmk = np.log1p(mkt.fillna(0) / 100).cumsum()
def exc_close(n):
    return ((a.shift(-n) / a - 1) * 100).sub(np.expm1(cmk.shift(-n) - cmk) * 100, axis=0)
def exc_open(n):  # buy next open, hold to close of day n
    return ((a.shift(-n) / o.shift(-1) - 1) * 100).sub(np.expm1(cmk.shift(-n) - cmk) * 100, axis=0)
atH = a >= 0.997 * h
groups = {
 'UC10 lock (+9.5..12%, close@high)': (r1 >= 9.5) & (r1 < 12) & atH,
 'UC5 lock (+4.7..5.3%, close@high)': (r1 >= 4.7) & (r1 < 5.3) & atH,
 'UC20 lock (+19.5..21%, close@high)': (r1 >= 19.5) & (r1 < 21) & atH,
 'CTRL +9.5..12% NOT at high': (r1 >= 9.5) & (r1 < 12) & (a < 0.98 * h),
 'CTRL +4.7..5.3% NOT at high': (r1 >= 4.7) & (r1 < 5.3) & (a < 0.98 * h),
 'PLACEBO all days': r1.notna(),
}
X = {'gap': gap, 'oc': oc, 'c1': exc_close(1), 'c5': exc_close(5), 'c20': exc_close(20),
     'o5': exc_open(5), 'o20': exc_open(20)}
idx = a.index
eras = era_mask(idx)
last = {'last6m': idx >= idx[-1] - pd.Timedelta(days=182), 'last4m': idx >= idx[-1] - pd.Timedelta(days=122),
        'last2m': idx >= idx[-1] - pd.Timedelta(days=61)}
eras.update(last)
print('data till', idx[-1].date(), 'stocks', a.shape[1])
for g, m in groups.items():
    print('\n==', g)
    for en, em in eras.items():
        mm = m.where(pd.Series(em, index=idx), False, axis=0) if False else m & pd.DataFrame(np.repeat(em[:, None], m.shape[1], 1), index=idx, columns=m.columns)
        n = int(mm.sum().sum())
        if n < 15: print(f'  {en:10s} n={n}'); continue
        row = f'  {en:10s} n={n:6d}'
        for k, v in X.items():
            vals = v[mm].stack()
            row += f' {k}={vals.mean():+.2f}'
        gp = (gap[mm].stack() > 0).mean() * 100
        hit = (exc_open(5)[mm].stack() - COST > 0).mean() * 100
        row += f' gap>0={gp:.0f}% o5hit_net={hit:.0f}%'
        print(row)
