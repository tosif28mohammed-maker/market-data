# ROBOT
"""r116 AI-5683C0 / AI-AEAD66 (1AH3jnUBRMo): MTF trap. Daily proxy (15-min swing not available for history).
LONG: day t low < previous-week low (PWL) and close > PWL. Entry: within next 3 days, high > high_t -> buy at max(open, high_t).
  SL = lowest low since t (low_t). T1 = 1R (book 50%), rest: T2 = previous-week high (PWH) if > T1 else 2R; rest SL -> entry after T1.
  Max 14 trading days. SHORT mirror with PWH/PWL (delivery-short not possible in cash: F&O futures proxy).
Universe top 200 by 60d median turnover (F&O proxy, current list -> survivorship). Costs 0.25% RT (0.1% for short as futures proxy).
Control: random universe stock-days (3/day), same entry/exit mechanics on that day's candle.
"""
import sys, os, numpy as np, pandas as pd
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from ni_common import load, COST, ERAS
P = load()
O, H, L, A, V = (P[k] for k in ['o', 'h', 'l', 'a', 'v'])
TV = (P['c'] * V).rolling(60, min_periods=40).median()
uni = TV.rank(axis=1, ascending=False) <= 200
C = A
dates = C.index; N = len(dates)
wk = pd.Series(dates, index=dates).dt.to_period('W-FRI')
WH = H.groupby(wk.values).max(); WL = L.groupby(wk.values).min()
PWH = WH.shift(1).reindex(wk.values); PWH.index = dates
PWL = WL.shift(1).reindex(wk.values); PWL.index = dates
long_sig = (L < PWL) & (C > PWL) & uni
short_sig = (H > PWH) & (C < PWH) & uni
On, Hn, Ln, Cn, PWHn, PWLn = O.values, H.values, L.values, C.values, PWH.values, PWL.values
cols = {s: j for j, s in enumerate(C.columns)}


def trade(j, i, side):
    """side +1 long, -1 short. returns (entry_date, ret%, days, t1hit)"""
    trig = Hn[i, j] if side > 0 else Ln[i, j]
    stop = Ln[i, j] if side > 0 else Hn[i, j]
    if not (np.isfinite(trig) and np.isfinite(stop)) or trig == stop: return None
    ent = ei = None
    for k in range(i + 1, min(i + 4, N)):
        if not np.isfinite(Hn[k, j]): continue
        if side > 0 and Hn[k, j] > trig: ent, ei = max(On[k, j], trig), k; break
        if side < 0 and Ln[k, j] < trig: ent, ei = min(On[k, j], trig), k; break
    if ent is None: return None
    R = abs(ent - stop)
    if R / ent > 0.12 or R / ent < 0.003: return None
    t1 = ent + side * R
    t2 = PWHn[i, j] if side > 0 else PWLn[i, j]
    if not np.isfinite(t2) or side * (t2 - t1) <= 0: t2 = ent + side * 2 * R
    half = 0.0; sl = stop; got1 = 0
    cost = COST if side > 0 else 0.10
    for k in range(ei, min(ei + 14, N)):
        if not np.isfinite(Ln[k, j]): continue
        adv = Ln[k, j] if side > 0 else Hn[k, j]
        fav = Hn[k, j] if side > 0 else Ln[k, j]
        if side * (adv - sl) <= 0:  # stop
            px = sl if k == ei or side * (On[k, j] - sl) > 0 else On[k, j]
            r = side * (px / ent - 1) * 100
            tot = (half + r / 2) if got1 else r
            return dates[ei], tot - cost, k - ei, got1
        if not got1 and side * (fav - t1) >= 0:
            got1 = 1; half = side * (t1 / ent - 1) * 100; sl = ent
        if got1 and side * (fav - t2) >= 0:
            return dates[ei], half / 1 * 0.5 + 0.5 * side * (t2 / ent - 1) * 100 - cost, k - ei, 1 if False else 2
    k = min(ei + 13, N - 1)
    r = side * (Cn[k, j] / ent - 1) * 100
    return dates[ei], ((half + r) / 2 if got1 else r) - cost, k - ei, got1


rng = np.random.default_rng(5)
rows = []
for i in range(300, N - 2):
    u = uni.iloc[i]; pool = u.index[u.values]
    if len(pool) == 0: continue
    for side, sg, lab in ((1, long_sig, 'LONG'), (-1, short_sig, 'SHORT')):
        row = sg.iloc[i]; sy = row.index[row.values]
        for s in sy:
            r = trade(cols[s], i, side)
            if r: rows.append((lab, 'sig', s) + r)
        for s in rng.choice(pool, min(3, len(pool)), replace=False):
            if row[s]: continue
            r = trade(cols[s], i, side)
            if r: rows.append((lab, 'ctl', s) + r)
R_ = pd.DataFrame(rows, columns=['side', 'grp', 'sym', 'entry', 'ret', 'days', 'hit'])
last = R_.entry.max()
per = [(e, a, b) for e, a, b in ERAS] + [('last6m', str((last - pd.Timedelta(days=183)).date()), '2100'),
                                         ('last4m', str((last - pd.Timedelta(days=122)).date()), '2100'),
                                         ('last2m', str((last - pd.Timedelta(days=61)).date()), '2100'),
                                         ('ALL', '2000', '2100')]
out = []
for (sd, g), x in R_.groupby(['side', 'grp']):
    for e, a, b in per:
        y = x[(x.entry >= a) & (x.entry <= b)]
        if len(y) < 5: continue
        out.append(dict(side=sd, grp=g, era=e, n=len(y), win=round((y.ret > 0).mean() * 100, 1),
                        t1_hit=round((y.hit >= 1).mean() * 100, 1), t2_hit=round((y.hit == 2).mean() * 100, 1),
                        avg=round(y.ret.mean(), 2), med=round(y.ret.median(), 2),
                        avgwin=round(y.ret[y.ret > 0].mean(), 2), avgloss=round(y.ret[y.ret <= 0].mean(), 2),
                        days=round(y.days.mean(), 1)))
T = pd.DataFrame(out)
pd.set_option('display.width', 250); pd.set_option('display.max_rows', 500)
print(T.to_string(index=False))
T.to_csv(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'pwl_pwh_trap_summary.csv'), index=False)
