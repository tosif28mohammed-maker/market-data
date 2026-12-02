# r141: YouTube 1wDAhDZUP3k rules (Gemini test_queue): Morning Star (AI-AD4AF0), Inverse H&S (AI-3E7923), Fibonacci pivot R1 breakout (AI-A2C442),
# RSI 60->80 swing (AI-B67AA6), Confluence RSI60 + 5d volume high + pivot R1 (AI-CCB9CC). Daily u1000+u2000 (liquidity D dropped), top-1000 turnover, 2003-26.
import sys, os, numpy as np, pandas as pd
sys.path.insert(0, '/home/claude/market-data/study')
from ni_common import load, COST
P = load(); O, H, L, A, V = P['o'], P['h'], P['l'], P['a'], P['v']
C = A; dates = A.index; N = len(dates)
TV = (P['c'] * V).rolling(60, min_periods=40).median(); RK = TV.rank(axis=1, ascending=False)
liq = (RK <= 1000).values
E20, E50 = C.ewm(span=20, adjust=False).mean(), C.ewm(span=50, adjust=False).mean()
d = C.diff(); up = d.clip(lower=0).ewm(alpha=1/14, adjust=False).mean(); dn = (-d.clip(upper=0)).ewm(alpha=1/14, adjust=False).mean(); RSI = 100 - 100 / (1 + up / dn)
TR = np.maximum(H - L, np.maximum((H - C.shift()).abs(), (L - C.shift()).abs())); ATR = TR.rolling(14).mean()
On, Hn, Ln, Cn, Rn = O.values, H.values, L.values, C.values, RSI.values
rng = np.random.default_rng(3); rows = []
def sim(j, ei, ent, sl, tp, maxd=20, rsi_exit=None, close_stop=None, from_next=True):
    if not (ent > 0) or not (sl < ent): return None
    k0 = ei + 1 if from_next else ei
    for k in range(k0, min(ei + 1 + maxd, N)):
        if np.isnan(Ln[k, j]): continue
        o = On[k, j]
        if o <= sl: return (o / ent - 1) * 100 - COST, k - ei, 0
        if Ln[k, j] <= sl: return (sl / ent - 1) * 100 - COST, k - ei, 0
        if tp is not None and Hn[k, j] >= tp: return (max(tp, o) / ent - 1) * 100 - COST, k - ei, 1
        if rsi_exit is not None and Rn[k, j] >= rsi_exit: return (Cn[k, j] / ent - 1) * 100 - COST, k - ei, 1
        if close_stop is not None and Cn[k, j] < close_stop(k): return (Cn[k, j] / ent - 1) * 100 - COST, k - ei, 0
    k = min(ei + maxd, N - 1)
    while k > ei and np.isnan(Cn[k, j]): k -= 1
    return (Cn[k, j] / ent - 1) * 100 - COST, k - ei, 0
def ctl(name, sl_pct, tp_mult, maxd, n=5000, rsi_exit=None, rsi60=False):
    m = liq & (C > E50).values
    ii, jj = np.nonzero(m[:-2]); sel = rng.choice(len(ii), min(n, len(ii)), replace=False)
    for t in sel:
        i, j = ii[t], jj[t]; ent = Cn[i, j]; sl = ent * (1 - sl_pct / 100); tp = ent * (1 + tp_mult * sl_pct / 100) if tp_mult else None
        cs = (lambda k, j=j: -np.inf)
        if rsi60: cs = (lambda k, j=j: Cn[k, j] + 1 if Rn[k, j] < 60 else -np.inf)
        r = sim(j, i, ent, sl, tp, maxd, rsi_exit, cs)
        if r: rows.append((name + '_CTL', dates[i], C.columns[j]) + r)
# 1) Morning star
body = (C - O).abs(); rngc = (H - L)
down = (C < E20) & (C / C.shift(10) - 1 < -0.05)
c1 = (C < O) & (body >= 0.6 * rngc) & (C / C.shift() - 1 <= -0.02)
c2s = body <= 0.3 * body.shift()
c3 = (C > O) & (C > O.shift(2)) & (body >= 0.6 * rngc)
MS = down.shift(2) & c1.shift(2) & c2s.shift(1) & c3 & (RK <= 1000)
ii, jj = np.nonzero(MS.fillna(False).values[:-1]); st = []
for i, j in zip(ii, jj):
    ent = Cn[i, j]; sl = Ln[i-1, j]; r = sim(j, i, ent, sl, ent + 2 * (ent - sl), 20)
    if r: rows.append(('MORNSTAR_2R', dates[i], C.columns[j]) + r); st.append((ent - sl) / ent * 100)
print('MORNSTAR', len(st), np.median(st)); ctl('MORNSTAR_2R', np.median(st), 2, 20)
# 2) Inverse H&S via zigzag 8% on daily H/L (no look-ahead: pivots confirmed)
def zig(h, l, th=0.08):
    piv = []; trend = 0; hi_p = lo_p = np.nan; hi_i = lo_i = 0
    for i in range(len(h)):
        if np.isnan(h[i]): continue
        if np.isnan(hi_p): hi_p, hi_i, lo_p, lo_i = h[i], i, l[i], i; continue
        if trend >= 0:
            if h[i] > hi_p: hi_p, hi_i = h[i], i
            if l[i] < hi_p * (1 - th) and (trend == 1 or hi_i > lo_i):
                piv.append(('H', hi_i, hi_p, i)); trend = -1; lo_p, lo_i = l[i], i; continue
        if trend <= 0:
            if l[i] < lo_p: lo_p, lo_i = l[i], i
            if h[i] > lo_p * (1 + th) and (trend == -1 or lo_i > hi_i):
                piv.append(('L', lo_i, lo_p, i)); trend = 1; hi_p, hi_i = h[i], i; continue
    return piv
st = []
for j, s in enumerate(C.columns):
    pv = zig(Hn[:, j], Ln[:, j])
    for k in range(4, len(pv)):
        ls, h1, hd, h2, rs = pv[k-4], pv[k-3], pv[k-2], pv[k-1], pv[k]
        if [x[0] for x in (ls, h1, hd, h2, rs)] != ['L', 'H', 'L', 'H', 'L']: continue
        if not (hd[2] < ls[2] and hd[2] < rs[2]): continue
        if abs(ls[2] / rs[2] - 1) > 0.08: continue
        if (rs[1] - ls[1]) > 250: continue
        neck = max(h1[2], h2[2]); ci = rs[3]
        for i in range(ci, min(ci + 40, N)):
            if np.isnan(Cn[i, j]): continue
            if Ln[i, j] < rs[2]: break
            if Cn[i, j] > neck:
                if not liq[i, j]: break
                ent = Cn[i, j]; sl = rs[2]; tp = neck + (neck - hd[2])
                r = sim(j, i, ent, sl, tp, 120)
                if r: rows.append(('INVHS', dates[i], s) + r); st.append(((ent - sl) / ent * 100, (tp - ent) / (ent - sl)))
                break
st = np.array(st); print('INVHS', len(st), np.median(st[:, 0]), np.median(st[:, 1]))
ctl('INVHS', np.median(st[:, 0]), np.median(st[:, 1]), 120)
# 3) Fibonacci pivot R1 breakout (intraday on daily bars, cost 0.06, conservative: stop if day low <= P)
Pp = (H + L + C).shift() / 3; Rg = (H - L).shift(); R1 = Pp + 0.382 * Rg; R2 = Pp + 0.618 * Rg; R3 = Pp + Rg
sig = (O >= Pp) & (O < R1) & (H > R1) & (V > 1.5 * V.shift()) & (RK <= 1000)
Pv, R1v, R2v, R3v = Pp.values, R1.values, R2.values, R3.values
fr = []
for i, j in zip(*np.nonzero(sig.fillna(False).values)):
    ent = R1v[i, j]; o, h, l, c = On[i, j], Hn[i, j], Ln[i, j], Cn[i, j]
    for tn, tp in (('R2', R2v[i, j]), ('R3', R3v[i, j])):
        if l <= Pv[i, j]: r = (Pv[i, j] / ent - 1) * 100 - 0.06; hit = 0
        elif h >= tp: r = (tp / ent - 1) * 100 - 0.06; hit = 1
        else: r = (c / ent - 1) * 100 - 0.06; hit = 0
        fr.append(('FIBPIV_' + tn, dates[i], C.columns[j], r, 0, hit))
rows += fr; print('FIBPIV', len(fr) // 2)
# placebo for pivot: same days, all stocks with open between P and R1 that DIDN'T have volume surge but broke R1
sig2 = (O >= Pp) & (O < R1) & (H > R1) & (V <= V.shift()) & (RK <= 1000)
ii, jj = np.nonzero(sig2.fillna(False).values); sel = rng.choice(len(ii), min(30000, len(ii)), replace=False)
for t in sel:
    i, j = ii[t], jj[t]; ent = R1v[i, j]; l, h, c = Ln[i, j], Hn[i, j], Cn[i, j]; tp = R2v[i, j]
    if l <= Pv[i, j]: r = (Pv[i, j] / ent - 1) * 100 - 0.06; hit = 0
    elif h >= tp: r = (tp / ent - 1) * 100 - 0.06; hit = 1
    else: r = (c / ent - 1) * 100 - 0.06; hit = 0
    rows.append(('FIBPIV_R2_lowvol_CTL', dates[i], C.columns[j], r, 0, hit))
# 4) RSI 60 cross -> exit RSI>=80 (target) or RSI back below 60 (close) or swing low (10d low) stop, max 60d
x60 = (RSI > 60) & (RSI.shift() <= 60) & (RK <= 1000)
ii, jj = np.nonzero(x60.fillna(False).values[:-1]); st = []
for i, j in zip(ii, jj):
    ent = Cn[i, j]; sl = np.nanmin(Ln[max(0, i-9):i+1, j])
    r = sim(j, i, ent, sl, None, 60, 80, lambda k, j=j: Cn[k, j] + 1 if Rn[k, j] < 60 else -np.inf)
    if r: rows.append(('RSI60_80', dates[i], C.columns[j]) + r); st.append((ent - sl) / ent * 100)
print('RSI60', len(st), np.median(st)); ctl('RSI60_80', np.median(st), None, 60, rsi_exit=80, rsi60=True)
# 5) Confluence: RSI cross 60 + volume > max prev 5d + close > R1 (classic pivot) -> buy close, stop close < P (entry day pivot), exit RSI>=80, max 60d
Pc = (H + L + C).shift() / 3; R1c = 2 * Pc - L.shift()
conf = x60 & (V > V.shift().rolling(5).max()) & (C > R1c)
ii, jj = np.nonzero(conf.fillna(False).values[:-1]); st = []; Pcv = Pc.values
for i, j in zip(ii, jj):
    ent = Cn[i, j]; pv_ = Pcv[i, j]
    if not (pv_ < ent): continue
    r = sim(j, i, ent, pv_ * 0.97, None, 60, 80, lambda k, pv_=pv_: pv_)
    if r: rows.append(('CONFLUENCE', dates[i], C.columns[j]) + r); st.append((ent - pv_) / ent * 100)
print('CONF', len(st), np.median(st))
R = pd.DataFrame(rows, columns=['strat', 'entry', 'sym', 'ret', 'days', 'tp'])
R.to_csv(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'r141_trades.csv.gz'), index=False)
last = R.entry.max()
per = [('2003-12', '2003', '2012-12-31'), ('2013-20', '2013', '2020-12-31'), ('2021-26', '2021', '2100'), ('Nov23+', '2023-11-01', '2100'), ('last6m', str((last - pd.Timedelta(days=183)).date()), '2100'), ('ALL', '2000', '2100')]
out = []
for s, x in R.groupby('strat'):
    for e, a, b in per:
        y = x[(x.entry >= a) & (x.entry <= b)]
        if len(y) == 0: continue
        w = y.ret[y.ret > 0]; l = y.ret[y.ret <= 0]
        out.append(dict(strat=s, era=e, n=len(y), tp_hit=round(y.tp.mean()*100, 1), win=round((y.ret > 0).mean()*100, 1), avg=round(y.ret.mean(), 2), avgW=round(w.mean(), 2), avgL=round(l.mean(), 2), days=round(y.days.mean(), 1)))
T = pd.DataFrame(out); pd.set_option('display.width', 200); print(T.to_string(index=False))
T.to_csv(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'r141_summary.csv'), index=False)
