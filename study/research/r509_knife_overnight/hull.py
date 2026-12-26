# ROBOT
"""r509 T3 (AI-FB5154/40840D Trading Chanakya): Hull Suite 55 daily long signal -> long, short signal -> exit; optional weekly Hull55 same direction.
Nifty index (data/NIFTY.csv 2007-26). Signal at close, trade next open; cost 0.1%/switch (ETF), cash 0. Parameter plateau 35..89.
Dev 2008..2024-06, holdout 2024-07+."""
import os, numpy as np, pandas as pd
R = os.path.join(os.path.dirname(__file__), '..', '..', '..')
d = pd.read_csv(os.path.join(R, 'data/NIFTY.csv'), parse_dates=['date']).set_index('date')
d = d[~d.index.duplicated()].dropna(subset=['close'])
def wma(s, n):
    w = np.arange(1, n + 1); return s.rolling(n).apply(lambda x: (x * w).sum() / w.sum(), raw=True)
def hma(s, n):
    return wma(2 * wma(s, n // 2) - wma(s, n), int(np.sqrt(n)))
c, o = d.close, d.open
r_oo = o.shift(-1) / o - 1   # held from next open to following open
def run(n, weekly=False):
    h = hma(c, n); up = h > h.shift(2)   # Hull Suite colour: hull vs 2 bars ago
    if weekly:
        wc = c.resample('W-FRI').last(); wh = hma(wc, n); wup = (wh > wh.shift(2)).reindex(c.index, method='ffill').shift(1)  # last completed week
        up = up & wup.fillna(False).astype(bool)
    pos = up.astype(float).shift(1)   # decided at close t, enter open t+1 -> earns open t+1..t+2
    ret = (pos * r_oo.shift(0)).fillna(0) - pos.diff().abs().fillna(0) * 0.001
    return ret, pos
def st(r, bh):
    yrs = len(r) / 248; eq = (1 + r).cumprod(); b = (1 + bh).cumprod()
    f = lambda e: (e.iloc[-1] ** (1 / yrs) - 1) * 100
    g = lambda e: (e / e.cummax() - 1).min() * 100
    return f'CAGR {f(eq):5.1f} DD {g(eq):6.1f} | BH {f(b):5.1f} DD {g(b):6.1f}'
bh = r_oo.fillna(0)
for nm, s, e in [('DEV 2008-24H1', '2008', '2024-06-30'), ('2008-15', '2008', '2015-12-31'), ('2016-24H1', '2016', '2024-06-30'), ('HOLD 2024H2+', '2024-07-01', '2027')]:
    print('==', nm)
    for n in (35, 45, 55, 70, 89):
        for wk in (False, True):
            r, pos = run(n, wk)
            x = r.loc[s:e]; print(f'  n{n:3d} weekly={wk!s:5}  {st(x, bh.loc[s:e])}  in-mkt {pos.loc[s:e].mean()*100:4.0f}%  switches/yr {pos.loc[s:e].diff().abs().sum()/ (len(x)/248):4.1f}')
