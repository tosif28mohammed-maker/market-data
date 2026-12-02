# r132: test_queue daily swing rules (2003-26, u1000+u2000, liquidity D dropped, cost 0.25%, next-open / breakout entry)
# AI-318803 HA 50EMA breakout (+vol>1.5x MA20, RSI>50), exit close<EMA20
# AI-1DA31E 21EMA pullback: close>EMA21, red pullback candle closing >=EMA21, high break within 3 days; SL pullback low; 2R target; max 20d
# AI-FC849B HA+Stoch reversal: Stoch%K<20 in last 3d, HA doji then 2 green HA with no lower wick -> next open; SL 5d low; 2R; max 20d
# AI-71C658 mid/small (turnover rank 101-1000): Supertrend(10,3) red->green flip, then 5-day flat base (range<=8%) while green; close > base high -> buy close; SL base low; exits +10% (T1) / +20% / close<EMA23; max 120d
# controls: same universe random stock-days in uptrend (close>EMA50), same exit rule geometry (same % stop distance as median signal)
import sys, os, numpy as np, pandas as pd
sys.path.insert(0, '/home/claude/market-data/study')
from ni_common import load, COST
P = load(); O, H, L, C, A, V = (P[k] for k in ['o', 'h', 'l', 'c', 'a', 'v'])
C = A  # adjusted close (O/H/L adj-scaled)
dates = C.index; N = len(dates)
TV = (P['c'] * V).rolling(60, min_periods=40).median()
rk = TV.rank(axis=1, ascending=False)
ema = lambda x, n: x.ewm(span=n, adjust=False, min_periods=n).mean()
E20, E21, E23, E50 = ema(C, 20), ema(C, 21), ema(C, 23), ema(C, 50)
d = C.diff(); up = d.clip(lower=0).ewm(alpha=1/14, adjust=False).mean(); dn = (-d.clip(upper=0)).ewm(alpha=1/14, adjust=False).mean()
RSI = 100 - 100 / (1 + up / dn)
VMA = V.rolling(20).mean()
# Heikin Ashi
HAC = (O + H + L + C) / 4
hao = np.array(((O + C) / 2).values, dtype=float, copy=True); hac = np.asarray(HAC.values)
for i in range(1, N):
    prev = (hao[i-1] + hac[i-1]) / 2
    hao[i] = np.where(np.isnan(prev), hao[i], prev)
HAO = pd.DataFrame(hao, index=dates, columns=C.columns)
HAH = pd.concat([H, HAO, HAC]).groupby(level=0).max() if False else np.maximum(H, np.maximum(HAO, HAC))
HAL = np.minimum(L, np.minimum(HAO, HAC))
# stochastic 14,3
K = ((C - L.rolling(14).min()) / (H.rolling(14).max() - L.rolling(14).min()) * 100).rolling(3).mean()
# Supertrend 10,3
TR = np.maximum(H - L, np.maximum((H - C.shift()).abs(), (L - C.shift()).abs())); ATR10 = TR.ewm(alpha=1/10, adjust=False, min_periods=10).mean()
hl2 = (H + L) / 2; ub = (hl2 + 3 * ATR10).values; lb = (hl2 - 3 * ATR10).values; cv = C.values
ub = np.array(ub, dtype=float); lb = np.array(lb, dtype=float); cv = np.array(cv, dtype=float); fub, flb = ub.copy(), lb.copy(); dirn = np.ones_like(cv)
for i in range(1, N):
    fub[i] = np.where(np.isnan(fub[i-1]) | (ub[i] < fub[i-1]) | (cv[i-1] > fub[i-1]), ub[i], fub[i-1])
    flb[i] = np.where(np.isnan(flb[i-1]) | (lb[i] > flb[i-1]) | (cv[i-1] < flb[i-1]), lb[i], flb[i-1])
    dirn[i] = np.where(cv[i] > fub[i-1], 1, np.where(cv[i] < flb[i-1], -1, dirn[i-1]))
DIR = pd.DataFrame(dirn, index=dates, columns=C.columns).where(C.notna())
On, Hn, Ln, Cn = O.values, H.values, L.values, C.values
def sim(j, ei, ent, sl, tp, exit_below=None, maxd=20):
    if not (ent > 0) or not (sl < ent): return None
    for k in range(ei, min(ei + maxd, N)):
        if np.isnan(Ln[k, j]): continue
        o = On[k, j]
        if k > ei and o <= sl: return (o / ent - 1) * 100 - COST, k - ei, 0
        if Ln[k, j] <= sl: return (sl / ent - 1) * 100 - COST, k - ei, 0
        if tp is not None and Hn[k, j] >= tp: return (max(tp, o if k > ei else tp) / ent - 1) * 100 - COST, k - ei, 1
        if exit_below is not None and Cn[k, j] < exit_below[k, j]: return (Cn[k, j] / ent - 1) * 100 - COST, k - ei, 0
    k = min(ei + maxd - 1, N - 1)
    while k > ei and np.isnan(Cn[k, j]): k -= 1
    return (Cn[k, j] / ent - 1) * 100 - COST, k - ei, int(tp is not None and Cn[k, j] >= tp)
rng = np.random.default_rng(5)
uni1000 = (rk <= 1000).values; uptr = (C > E50).values
rows = []
def control(name, sl_pct, tp_mult, exit_below, maxd, mask_extra=None, n=4000):
    m = uni1000 & uptr
    if mask_extra is not None: m = m & mask_extra
    ii, jj = np.nonzero(m[:-2])
    sel = rng.choice(len(ii), min(n, len(ii)), replace=False)
    for t in sel:
        i, j = ii[t], jj[t]
        ent = On[i+1, j]; sl = ent * (1 - sl_pct / 100); tp = ent * (1 + tp_mult * sl_pct / 100) if tp_mult else None
        r = sim(j, i+1, ent, sl, tp, exit_below, maxd)
        if r: rows.append((name + '_CTL', dates[i+1], C.columns[j]) + r)
# 1) HA 50EMA breakout
s1 = (HAC > E50) & (HAC.shift() <= E50.shift()) & (V > 1.5 * VMA) & (RSI > 50) & (rk <= 1000)
ii, jj = np.nonzero(s1.values[:-1]); stops = []
e20 = E20.values
for i, j in zip(ii, jj):
    ent = On[i+1, j]; sl = Ln[max(0, i-4):i+1, j].min()  # swing low 5d as hard stop
    r = sim(j, i+1, ent, sl, None, e20, 120)
    if r: rows.append(('HA50', dates[i+1], C.columns[j]) + r); stops.append((ent - sl) / ent * 100)
print('HA50 signals', len(stops), 'median stop %', np.median(stops)); control('HA50', np.median(stops), None, e20, 120)
# 2) 21EMA pullback
red = (C < O); e21 = E21.values
cond = (C.shift() > E21.shift()) & red & (C >= E21) & (rk <= 1000)
ii, jj = np.nonzero(cond.values[:-3]); stops = []; nsig = 0
for i, j in zip(ii, jj):
    lvl = Hn[i, j]; sl = Ln[i, j]
    for k in range(i+1, min(i+4, N)):
        if np.isnan(Hn[k, j]): continue
        if Hn[k, j] > lvl:
            ent = max(On[k, j], lvl); risk = ent - sl
            r = sim(j, k, ent, sl, ent + 2 * risk, None, 20)
            if r: rows.append(('EMA21PB', dates[k], C.columns[j]) + r); stops.append(risk / ent * 100)
            break
print('EMA21PB trades', len(stops), 'median stop %', np.median(stops)); control('EMA21PB', np.median(stops), 2, None, 20)
# 3) HA + Stoch
body = (HAC - HAO).abs(); rngHA = (HAH - HAL)
doji = body <= 0.1 * rngHA
green_nolw = (HAC > HAO) & ((np.minimum(HAO, HAC) - HAL) <= 1e-9 * HAC + 0)
s3 = green_nolw & green_nolw.shift(1) & doji.shift(2) & (K.rolling(3).min().shift(2) < 20) & (C < E50) & (rk <= 1000)
ii, jj = np.nonzero(s3.values[:-1]); stops = []
for i, j in zip(ii, jj):
    ent = On[i+1, j]; sl = Ln[max(0, i-4):i+1, j].min(); risk = ent - sl
    r = sim(j, i+1, ent, sl, ent + 2 * risk, None, 20)
    if r: rows.append(('HASTOCH', dates[i+1], C.columns[j]) + r); stops.append(risk / ent * 100)
print('HASTOCH trades', len(stops), 'median stop %', np.median(stops) if stops else None)
if stops: control('HASTOCH', np.median(stops), 2, None, 20, mask_extra=(C < E50).values & ~uptr | True)
# 4) Supertrend flat base mid/small
e23 = E23.values; Dv = DIR.values; mid = ((rk > 100) & (rk <= 1000)).values
stops = []
for j in range(C.shape[1]):
    flips = np.nonzero((Dv[1:, j] == 1) & (Dv[:-1, j] == -1))[0] + 1
    for f in flips:
        # base = first 5 days after flip, all green, range <= 8%
        b0, b1 = f + 1, f + 6
        if b1 + 1 >= N or not mid[f, j]: continue
        if np.any(Dv[b0:b1, j] != 1): continue
        bh, bl = np.nanmax(Hn[b0:b1, j]), np.nanmin(Ln[b0:b1, j])
        if not (bh > 0) or (bh - bl) / bl > 0.08: continue
        for k in range(b1, min(b1 + 20, N)):
            if np.isnan(Cn[k, j]): continue
            if Dv[k, j] != 1: break
            if Cn[k, j] > bh:
                ent = Cn[k, j]
                if k + 1 >= N: break
                r10 = sim(j, k+1, ent, bl, ent * 1.10, e23, 120)
                r20 = sim(j, k+1, ent, bl, ent * 1.20, e23, 120)
                if r10: rows.append(('ST23_T10', dates[k], C.columns[j]) + r10); stops.append((ent - bl) / ent * 100)
                if r20: rows.append(('ST23_T20', dates[k], C.columns[j]) + r20)
                break
print('ST23 trades', len(stops), 'median stop %', np.median(stops) if stops else None)
if stops:
    ms = np.median(stops)
    control('ST23_T10', ms, 10 / ms, e23, 120, mask_extra=mid); control('ST23_T20', ms, 20 / ms, e23, 120, mask_extra=mid)
R = pd.DataFrame(rows, columns=['strat', 'entry', 'sym', 'ret', 'days', 'tp'])
R.to_csv(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'r132_trades.csv.gz'), index=False)
last = R.entry.max()
per = [('2003-12', '2003', '2012-12-31'), ('2013-20', '2013', '2020-12-31'), ('2021-26', '2021', '2100'), ('Nov23+', '2023-11-01', '2100'),
       ('last6m', str((last - pd.Timedelta(days=183)).date()), '2100'), ('ALL', '2000', '2100')]
out = []
for s, x in R.groupby('strat'):
    for e, a, b in per:
        y = x[(x.entry >= a) & (x.entry <= b)]
        if len(y) == 0: continue
        w = y.ret[y.ret > 0]; l = y.ret[y.ret <= 0]
        out.append(dict(strat=s, era=e, n=len(y), tp_hit=round(y.tp.mean()*100, 1), win=round((y.ret > 0).mean()*100, 1), avg=round(y.ret.mean(), 2),
                        avgW=round(w.mean(), 2), avgL=round(l.mean(), 2), days=round(y.days.mean(), 1), per_day=round(y.ret.mean() / max(y.days.mean(), 1), 3)))
T = pd.DataFrame(out); pd.set_option('display.width', 220)
print(T.to_string(index=False))
T.to_csv(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'r132_summary.csv'), index=False)
