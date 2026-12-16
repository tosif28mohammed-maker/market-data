"""r300:
SSS-10 Butler (80% margin traders lose) / leverage ruin: Sensex 1997-26 and single stocks (survivor panel, liquid A): start on every month-start,
   leverage L in (1,2,3.3,5) on daily close, margin call when equity < half of initial margin (0.5/L of position) -> forced exit (loss locked). Horizon 1/3/5y: P(wipe >=75% equity), median CAGR.
CHRON-04 Francis topping sequence: index/stock up >=150% in 24m, then 10-15% below peak after >=20 sessions with no single -4% day -> P(further >=20% fall from peak within 6m) vs other 10-15% dips.
TSES-07 Crump: after crisis (Sensex dd>=30% then close>50DMA) buy top-quintile trailing dividend yield (adj-factor steps) vs EW panel, hold 24m.
"""
import sys, numpy as np, pandas as pd
sys.path.insert(0, '/home/claude/market-data/study')
from ni_common import load
out = []
def Pp(s): print(s); out.append(s)
S = pd.read_csv('/home/claude/market-data/data/global/IN_SENSEX.csv', parse_dates=['date']).set_index('date').close
S = S[S > 0]
def lev_paths(px, L, H):
    r = px.pct_change().fillna(0).values; n = len(r); starts = np.flatnonzero(pd.Series(px.index.month).diff().fillna(1).values != 0)
    res = []
    for s0 in starts:
        if s0 + H >= n: break
        eq = 1.0; dead = False
        for k in range(s0 + 1, s0 + H + 1):
            pos = eq * L
            eq = eq + pos * r[k]
            if eq <= 0: eq = 0; dead = True; break
            if eq / (pos * (1 + r[k])) < 0.5 / L and L > 1:  # margin call: equity below half the initial margin -> forced exit
                dead = True; break
            # daily rebalance to constant leverage (as margin trader topping up / reducing)
        res.append((eq, dead))
    return np.array([x[0] for x in res]), np.array([x[1] for x in res])
for H, lab in [(250, '1y'), (750, '3y'), (1250, '5y')]:
    line = f'SSS-10 Sensex {lab}:'
    for L in (1, 2, 3.3, 5):
        eq, dead = lev_paths(S, L, H)
        cagr = np.median(np.maximum(eq, 1e-9) ** (250 / H) - 1) * 100
        line += f' | L{L}: P(lose>=75%) {(eq<=0.25).mean()*100:.0f}% P(margin-call) {dead.mean()*100:.0f}% median CAGR {cagr:+.1f}% P(loss) {(eq<1).mean()*100:.0f}%'
    Pp(line)
P = load(); a = P['a']
liq = pd.read_csv('/home/claude/market-data/study/results/liq_all.csv').set_index('symbol').liquidity.astype(str).str[0]
symsA = [s for s in a.columns if liq.get(s) == 'A']
rng = np.random.default_rng(5); pick = rng.choice(symsA, 60, replace=False)
for H, lab in [(250, '1y'), (750, '3y')]:
    line = f'SSS-10 single liquid-A stocks (60 random) {lab}:'
    for L in (1, 2, 3.3, 5):
        E = []; D = []
        for s in pick:
            px = a[s].dropna()
            if len(px) < H + 300: continue
            e, d = lev_paths(px, L, H); E.append(e); D.append(d)
        E = np.concatenate(E); D = np.concatenate(D)
        line += f' | L{L}: P(lose>=75%) {(E<=0.25).mean()*100:.0f}% P(call) {D.mean()*100:.0f}% P(loss) {(E<1).mean()*100:.0f}%'
    Pp(line)
# CHRON-04
def chron04(px, name):
    pk = px.cummax(); up = px / px.shift(500) >= 2.5
    rows = []; i = 520; n = len(px); v = px.values; pkv = pk.values
    r1 = px.pct_change().values
    last = -999
    while i < n - 126:
        dd = v[i] / pkv[i] - 1
        if -0.15 <= dd <= -0.10 and i - last > 126:
            pi = i - np.argmax(v[i::-1] >= pkv[i])  # peak index
            slow = (i - pi >= 20) and np.nanmin(r1[pi + 1:i + 1]) > -0.04
            boom = (v[pi] / v[max(0, pi - 500)] >= 2.5)
            fut = v[i:i + 127]; further = (fut.min() / pkv[i] - 1) <= -0.20
            rows.append((px.index[i], boom, slow, further)); last = i
        i += 1
    return pd.DataFrame(rows, columns=['d', 'boom', 'slow', 'further'])
T = chron04(S, 'SENSEX')
Pp(f'\nCHRON-04 Sensex 10-15% dips: n{len(T)} P(>=20% from peak in 6m) all {T.further.mean()*100:.0f}% | boom+slow {T[T.boom&T.slow].further.mean()*100 if (T.boom&T.slow).any() else float("nan"):.0f}% (n{int((T.boom&T.slow).sum())}) | boom only {T[T.boom].further.mean()*100 if T.boom.any() else float("nan"):.0f}% (n{int(T.boom.sum())})')
rows = []
for s in a.columns:
    px = a[s].dropna()
    if len(px) < 800: continue
    t = chron04(px, s)
    if len(t): t['sym'] = s; rows.append(t)
T = pd.concat(rows)
for lab, m in [('all', T.index == T.index), ('boom(>=2.5x/24m)', T.boom), ('boom+slow', T.boom & T.slow), ('not boom', ~T.boom)]:
    x = T[m]
    Pp(f'  stocks {lab}: n{len(x)} P(>=20% further from peak in 6m) {x.further.mean()*100:.0f}%')
# TSES-07
c = P['c']; ratio = a / c; step = ratio / ratio.shift(1)
divamt = ((step - 1) * c.shift(1)).where((step > 1.002) & (step < 1.2)).fillna(0)
ttm = divamt.rolling(250, min_periods=1).sum(); dy = (ttm / c * 100).where(c.notna())
Sx = S.reindex(a.index).ffill(); dd = Sx / Sx.cummax() - 1
trig = []; armed = False
for i in range(len(Sx)):
    if dd.iloc[i] <= -0.30: armed = True
    if armed and Sx.iloc[i] > Sx.iloc[max(0, i - 50):i + 1].mean() and dd.iloc[i] > -0.30 + 0.0:
        trig.append(a.index[i]); armed = False
Pp(f'\nTSES-07 post-crisis triggers: {[d.date() for d in trig]}')
r1 = a.pct_change(fill_method=None); r1 = r1.where(r1.abs() < .5)
for d in trig:
    i = a.index.get_loc(d)
    if i + 500 >= len(a): end = len(a) - 1
    else: end = i + 500
    y = dy.iloc[i]; ok = y.notna() & a.iloc[i].notna() & (y > 0)
    q = y[ok]; top = q[q >= q.quantile(.8)].index
    gr = (1 + r1.iloc[i + 1:end + 1].fillna(0)).prod() - 1
    alive = a.iloc[i].notna()
    Pp(f'  {d.date()} -> {a.index[end].date()}: top-yield quintile (n{len(top)}) {gr[top].mean()*100:+.1f}% vs EW all {gr[alive].mean()*100:+.1f}% vs payers {gr[q.index].mean()*100:+.1f}% vs Sensex {(Sx.iloc[end]/Sx.iloc[i]-1)*100:+.1f}%')
open('/home/claude/market-data/study/research/r300_leverage_topping/r300_out.txt', 'w').write('\n'.join(out))
