# ROBOT
"""r115 — friend-Claude batch rules (1 Dec 2026).
CH-03b (Trading Chanakya jQ4CJVMOSXo, batch6 #179): MTF pullback reclaim. Daily EMA20 > weekly EMA20
  (weekly EMA20 of completed weekly closes, ffill). Close was below daily EMA20 yesterday, closes above today.
  Entry next open. Stop = lowest low of last 10 days (incl. signal day). Target 2R / 3R. Max 60 days.
TC-RSI (Trading Chanakya WQrmynQUFbM, batch4 #104-106,#111): RSI14 cross above 60 -> long, exit RSI cross below 40
  (variant T10: also exit at close of 10th day). Entry next open.
TC-SEL (#111): trade a stock only if its own past trades (last 1000 days, exited before entry) show n>=20,
  win>=57%, profit factor>=2  -> compare selected vs not (walk-forward, no look-ahead).
Universe: top 200 by 60d median turnover at signal date (current list -> survivorship). Costs 0.25% RT.
Control: random universe stock-days (3/day) with same entry/exit logic (CH-03b control: uptrend days EMA20d>EMA20w).
"""
import sys, os, numpy as np, pandas as pd
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from ni_common import load, COST, ERAS
P = load()
O, H, L, C, A, V = (P[k] for k in ['o', 'h', 'l', 'c', 'a', 'v'])
TV = (C * V).rolling(60, min_periods=40).median()
uni = TV.rank(axis=1, ascending=False) <= 200
C = A  # adjusted close (O/H/L are adj-scaled in ni_common)
dates = C.index; N = len(dates)
E20 = C.ewm(span=20, adjust=False, min_periods=20).mean()
wk = pd.Series(dates, index=dates).dt.to_period('W-FRI')
WC = C.groupby(wk.values).last()
WE = WC.ewm(span=20, adjust=False, min_periods=20).mean()
# value of weekly EMA known after week completes -> map to next week's days
WEd = WE.shift(1).reindex(wk.values); WEd.index = dates
upt = E20 > WEd
reclaim = (C.shift(1) < E20.shift(1)) & (C > E20) & upt & uni
LL10 = L.rolling(10).min()
d = C.diff(); g = d.clip(lower=0); l_ = (-d).clip(lower=0)
RSI = 100 - 100 / (1 + g.ewm(alpha=1 / 14, adjust=False).mean() / l_.ewm(alpha=1 / 14, adjust=False).mean())
rsi_x = (RSI.shift(1) < 60) & (RSI >= 60) & uni
On, Hn, Ln, Cn, Rn = O.values, H.values, L.values, C.values, RSI.values
cols = {s: j for j, s in enumerate(C.columns)}


def run_rr(j, i, R):
    """entry next open after signal day i; stop = LL10 at i; target R multiple."""
    if i + 1 >= N or np.isnan(On[i + 1, j]): return None
    ent = On[i + 1, j]; sl = LL10.iat[i, j]
    if not (sl > 0 and sl < ent * 0.995): return None
    risk = ent - sl
    if risk / ent > 0.15: return None
    tp = ent + R * risk
    for k in range(i + 1, min(i + 61, N)):
        if np.isnan(Ln[k, j]): continue
        o = On[k, j]
        if k > i + 1 and o <= sl: return (o / ent - 1) * 100 - COST, k - i, 0, k
        if Ln[k, j] <= sl: return (sl / ent - 1) * 100 - COST, k - i, 0, k
        if Hn[k, j] >= tp: return (max(tp, o if k > i + 1 else tp) / ent - 1) * 100 - COST, k - i, 1, k
    k = min(i + 60, N - 1)
    return (Cn[k, j] / ent - 1) * 100 - COST, k - i, 0, k


def run_rsi(j, i, tmax):
    if i + 1 >= N or np.isnan(On[i + 1, j]): return None
    ent = On[i + 1, j]
    for k in range(i + 1, min(i + 1 + tmax, N)):
        if np.isnan(Cn[k, j]): continue
        if Rn[k, j] < 40 and Rn[k - 1, j] >= 40: return (Cn[k, j] / ent - 1) * 100 - COST, k - i, 0, k
    k = min(i + tmax, N - 1)
    return (Cn[k, j] / ent - 1) * 100 - COST, k - i, 0, k


rng = np.random.default_rng(11)
rows = []
upt_u = upt & uni
for i in range(300, N - 2):
    dt = dates[i]
    for name, sigrow, pool_row in (('CH03b', reclaim.iloc[i], upt_u.iloc[i]), ('RSI60', rsi_x.iloc[i], uni.iloc[i])):
        sy = sigrow.index[sigrow.values]
        pool = pool_row.index[pool_row.values & ~sigrow.values]
        ctl = rng.choice(pool, min(3, len(pool)), replace=False) if len(pool) else []
        for grp, lst in (('sig', sy), ('ctl', ctl)):
            for s in lst:
                j = cols[s]
                if name == 'CH03b':
                    for R in (2, 3):
                        r = run_rr(j, i, R)
                        if r: rows.append((f'CH03b_{R}R', grp, s, dt, dates[r[3]]) + r[:3])
                else:
                    for tm, lab in ((250, 'RSI60_40'), (10, 'RSI60_T10')):
                        r = run_rsi(j, i, tm)
                        if r: rows.append((lab, grp, s, dt, dates[r[3]]) + r[:3])
R_ = pd.DataFrame(rows, columns=['rule', 'grp', 'sym', 'entry', 'exit', 'ret', 'days', 'tp'])

# TC-SEL walk-forward selection on signal trades
sel = []
for (rule, s), x in R_[R_.grp == 'sig'].groupby(['rule', 'sym']):
    x = x.sort_values('entry')
    en, ex, rt = x.entry.values, x.exit.values, x.ret.values
    for t in range(len(x)):
        m = (ex < en[t]) & (en >= en[t] - np.timedelta64(1450, 'D'))
        pr = rt[m]
        if len(pr) >= 20:
            pf = pr[pr > 0].sum() / max(-pr[pr <= 0].sum(), 1e-9)
            ok = ((pr > 0).mean() >= 0.57) and pf >= 2
            sel.append((x.index[t], 'SEL' if ok else 'NOSEL'))
        else:
            sel.append((x.index[t], 'FEW'))
S = pd.Series(dict(sel))
R_['selgrp'] = R_.grp
R_.loc[S.index, 'selgrp'] = S.values

last = R_.entry.max()
per = [(e, a, b) for e, a, b in ERAS] + [('last6m', str((last - pd.Timedelta(days=183)).date()), '2100'),
                                         ('last4m', str((last - pd.Timedelta(days=122)).date()), '2100'),
                                         ('last2m', str((last - pd.Timedelta(days=61)).date()), '2100'),
                                         ('ALL', '2000', '2100')]
out = []
for (rule, g), x in R_.groupby(['rule', 'selgrp']):
    for e, a, b in per:
        y = x[(x.entry >= a) & (x.entry <= b)]
        if len(y) < 5: continue
        w_ = y.ret[y.ret > 0]; l2 = y.ret[y.ret <= 0]
        out.append(dict(rule=rule, grp=g, era=e, n=len(y), win=round((y.ret > 0).mean() * 100, 1),
                        tp_hit=round(y.tp.mean() * 100, 1), avg=round(y.ret.mean(), 2), med=round(y.ret.median(), 2),
                        avgwin=round(w_.mean(), 2), avgloss=round(l2.mean(), 2), days=round(y.days.mean(), 1),
                        per_day=round(y.ret.mean() / max(y.days.mean(), 1), 3)))
T = pd.DataFrame(out)
# also plain sig (all) rows
for rule, x in R_[R_.grp == 'sig'].groupby('rule'):
    for e, a, b in per:
        y = x[(x.entry >= a) & (x.entry <= b)]
        if len(y) < 5: continue
        T.loc[len(T)] = dict(rule=rule, grp='sigALL', era=e, n=len(y), win=round((y.ret > 0).mean() * 100, 1),
                             tp_hit=round(y.tp.mean() * 100, 1), avg=round(y.ret.mean(), 2), med=round(y.ret.median(), 2),
                             avgwin=round(y.ret[y.ret > 0].mean(), 2), avgloss=round(y.ret[y.ret <= 0].mean(), 2),
                             days=round(y.days.mean(), 1), per_day=round(y.ret.mean() / max(y.days.mean(), 1), 3))
T = T.sort_values(['rule', 'grp', 'era'])
pd.set_option('display.width', 250); pd.set_option('display.max_rows', 500)
print(T.to_string(index=False))
here = os.path.dirname(os.path.abspath(__file__))
T.to_csv(os.path.join(here, 'mtf_reclaim_rsi6040_summary.csv'), index=False)
