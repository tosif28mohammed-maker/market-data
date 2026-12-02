# r134: DHAN-12 Harmonic patterns (bullish Gartley / Bat) on daily u1000+u2000 (2003-26), no look-ahead zigzag.
# Zigzag on adj H/L with threshold th (5%, 8%): pivot confirmed when price reverses th from extreme; confirm day recorded.
# Pattern X(low) A(high) B(low) C(high), all confirmed by C-confirm day. Gartley: AB/XA 0.618±0.05, BC/AB 0.382-0.886, D = A - 0.786 XA, CD/BC 1.13-1.618.
# Bat: AB/XA 0.382-0.50, BC/AB 0.382-0.886, D = A - 0.886 XA, CD/BC 1.618-2.618.
# Entry: after C confirmed, first day low <= D (limit buy at min(open, D)); cancel if high > C first or 60 days. SL: X - 1% (Gartley) / X - 1% (Bat). T1 = D + 0.382*(A-D)... use C-D? standard: T1 = 0.382 of AD, T2 = 0.618 AD. Max 60 days.
# Control: same X-A-B-C structures that FAIL the harmonic ratio windows, same entry rule at 0.786/0.886 level -> does harmonic geometry add anything?
import sys, os, numpy as np, pandas as pd
sys.path.insert(0, '/home/claude/market-data/study')
from ni_common import load, COST
P = load(); O, H, L, A = P['o'], P['h'], P['l'], P['a']
TV = (P['c'] * P['v']).rolling(60, min_periods=40).median(); RK = TV.rank(axis=1, ascending=False)
dates = A.index; N = len(dates)
def zigzag(h, l, th):
    piv = []  # (type, idx, price, confirm_idx)
    trend = 0; ext_i = 0; ext_p = np.nan
    for i in range(len(h)):
        if np.isnan(h[i]): continue
        if np.isnan(ext_p): ext_p, ext_i, lo_p, lo_i = h[i], i, l[i], i; hi_p, hi_i = h[i], i; trend = 0; continue
        if trend >= 0:
            if h[i] > hi_p: hi_p, hi_i = h[i], i
            if l[i] < hi_p * (1 - th) and (trend == 1 or True):
                if trend == 1 or (trend == 0 and hi_i > lo_i):
                    piv.append(('H', hi_i, hi_p, i)); trend = -1; lo_p, lo_i = l[i], i; continue
        if trend <= 0:
            if l[i] < lo_p: lo_p, lo_i = l[i], i
            if h[i] > lo_p * (1 + th):
                if trend == -1 or (trend == 0 and lo_i > hi_i):
                    piv.append(('L', lo_i, lo_p, i)); trend = 1; hi_p, hi_i = h[i], i; continue
    return piv
def classify(X, A_, B, C):
    xa = A_ - X; ab = A_ - B; bc = C - B
    if xa <= 0 or ab <= 0 or bc <= 0: return None, None
    r1 = ab / xa; r2 = bc / ab
    if not (0.382 <= r2 <= 0.886): return 'ctl', None
    for name, lo, hi, dr, cdlo, cdhi in [('GARTLEY', 0.568, 0.668, 0.786, 1.13, 1.618), ('BAT', 0.382, 0.50, 0.886, 1.618, 2.618)]:
        if lo <= r1 <= hi:
            D = A_ - dr * xa; cd = (C - D) / bc
            if cdlo <= cd <= cdhi: return name, D
            return 'ctl', None
    return 'ctl', None
rows = []
for th in (0.05, 0.08):
    for j, s in enumerate(A.columns):
        h, l, o = H[s].values, L[s].values, O[s].values
        pv = zigzag(h, l, th)
        for k in range(3, len(pv)):
            x, a, b, c = pv[k-3], pv[k-2], pv[k-1], pv[k]
            if not (x[0] == 'L' and a[0] == 'H' and b[0] == 'L' and c[0] == 'H'): continue
            if not (b[2] > x[2] and c[2] < a[2]): continue
            name, D = classify(x[2], a[2], b[2], c[2])
            if name is None: continue
            if name == 'ctl':  # control: entry at 0.786 retrace (same mechanics)
                D = a[2] - 0.786 * (a[2] - x[2])
            if not (D > x[2]) or c[3] + 1 >= N: continue
            ci = c[3]
            if np.isnan(RK[s].iat[ci]) or RK[s].iat[ci] > 500: continue
            ent = None
            for i in range(ci + 1, min(ci + 61, N)):
                if np.isnan(l[i]): continue
                if h[i] > c[2] and l[i] > D: break
                if l[i] <= D:
                    if o[i] < x[2]: break  # gapped below X: invalid
                    ent, ei = min(o[i], D), i; break
            if ent is None: continue
            sl = x[2] * 0.99; t1 = ent + 0.382 * (a[2] - ent); t2 = ent + 0.618 * (a[2] - ent)
            if not sl < ent: continue
            res = {}
            for tn, tp in [('T1', t1), ('T2', t2)]:
                out = None
                for i in range(ei, min(ei + 60, N)):
                    if np.isnan(l[i]): continue
                    if i > ei and o[i] <= sl: out = ((o[i] / ent - 1) * 100 - COST, 0, i - ei); break
                    if l[i] <= sl: out = ((sl / ent - 1) * 100 - COST, 0, i - ei); break
                    if h[i] >= tp and not (i == ei and l[i] <= D and h[i] >= tp and o[i] >= tp):  # same-day: assume D first then target only if open below target
                        out = ((tp / ent - 1) * 100 - COST, 1, i - ei); break
                if out is None:
                    i = min(ei + 59, N - 1)
                    while i > ei and np.isnan(A[s].iat[i]): i -= 1
                    out = ((A[s].iat[i] / A[s].iat[ei] * (A[s].iat[ei] / ent if False else 1) - 1) * 100 - COST, 0, i - ei)
                res[tn] = out
            rows.append(dict(th=th, pat=name, sym=s, entry=dates[ei], risk=round((ent - sl) / ent * 100, 2),
                             t1=res['T1'][0], h1=res['T1'][1], t2=res['T2'][0], h2=res['T2'][1], rr1=(t1 - ent) / (ent - sl)))
R = pd.DataFrame(rows)
R.to_csv(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'r134_trades.csv.gz'), index=False)
R['era'] = np.select([R.entry < '2013', R.entry < '2021'], ['2003-12', '2013-20'], '2021-26')
pd.set_option('display.width', 220)
def summ(x):
    return pd.Series(dict(n=len(x), risk=round(x.risk.median(), 1), rr1=round(x.rr1.median(), 2), hit1=round(x.h1.mean()*100, 1), avg1=round(x.t1.mean(), 2),
                          hit2=round(x.h2.mean()*100, 1), avg2=round(x.t2.mean(), 2)))
print(R.groupby(['th', 'pat', 'era']).apply(summ, include_groups=False).to_string())
print(R.groupby(['th', 'pat']).apply(summ, include_groups=False).to_string())
for th in (0.05, 0.08):
    z = R[(R.th == th) & (R.entry >= '2023-11-01')]
    print('Nov23+', th, z.groupby('pat').apply(summ, include_groups=False).to_string())
