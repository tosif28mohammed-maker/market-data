"""r277b: D PTJ200 (Nifty daily 2007-26) and E HA325 / E2 green-day (Nifty 1-min 2015-26 at 15:25). Rules in r277.py docstring."""
import numpy as np, pandas as pd
rng = np.random.default_rng(2771)
d = pd.read_csv('/home/claude/market-data/data/NIFTY.csv', parse_dates=['date']).set_index('date').sort_index()
d = d[~d.index.duplicated()]; c = d.close
r = c.pct_change().fillna(0)
sma = c.rolling(200).mean()
sig = (c > sma).astype(float).where(sma.notna())
pos = sig.shift(2)  # signal at close t, act at close t+1 -> earns from t+2 return
cash = 0.06/252
def stats(rr, nm):
    eq = (1+rr).cumprod(); yrs = len(rr)/252
    cagr = eq.iloc[-1]**(1/yrs)-1; dd = (eq/eq.cummax()-1).min(); sh = rr.mean()/rr.std()*np.sqrt(252)
    return f"{nm:10s} CAGR {cagr*100:5.1f}% maxDD {dd*100:6.1f}% Sharpe {sh:4.2f}"
v = pos.notna()
sw = pos.diff().abs().fillna(0)
strat = (pos*r + (1-pos)*cash - sw*0.001)[v]
bh = r[v]
for nm, s, e in [('ALL', '2008', '2026'), ('2008-12', '2008', '2012'), ('2013-20', '2013', '2020'), ('2021-26', '2021', '2026'), ('last2y', '2025-01', '2026'), ('last6m', '2026-06', '2026')]:
    a, b = strat[s:e], bh[s:e]
    print(nm, '|', stats(a, 'PTJ200'), '|', stats(b, 'buyhold'), '| switches', int(sw[v][s:e].sum()), '| %in', round(pos[v][s:e].mean()*100))
# placebo: same number of days out, random blocks (shuffle runs)
runs = []
p = pos[v].values; i = 0
while i < len(p):
    j = i
    while j < len(p) and p[j] == p[i]: j += 1
    runs.append((p[i], j-i)); i = j
cg = []
rv = r[v].values
for k in range(300):
    ins = [x for x in runs if x[0] == 1]; outs = [x for x in runs if x[0] == 0]
    rng.shuffle(ins); rng.shuffle(outs)
    seq = []
    for a_, b_ in zip(ins, outs): seq += [1]*a_[1] + [0]*b_[1]
    for x in ins[len(outs):]+outs[len(ins):]: seq += [x[0]]*x[1]
    pp = np.array(seq[:len(rv)], float)
    rr = pp*rv + (1-pp)*cash - np.abs(np.diff(pp, prepend=pp[0]))*0.001
    eq = np.cumprod(1+rr); cg.append(eq[-1]**(252/len(rr))-1)
eqs = (1+strat).cumprod(); real = eqs.iloc[-1]**(252/len(strat))-1
print(f"placebo (same in/out run lengths shuffled, 300): real CAGR {real*100:.1f}% pctile {np.mean(np.array(cg)<real)*100:.0f} (placebo median {np.median(cg)*100:.1f}%)")
# E
m = pd.read_csv('/home/claude/market-data/data/intraday_long/NIFTY50_1min_2015_2026.csv.gz', parse_dates=['date'])
m['day'] = m.date.dt.date; m['t'] = m.date.dt.strftime('%H:%M')
pre = m[m.t <= '15:25']
g = pre.groupby('day').agg(o=('open', 'first'), h=('high', 'max'), l=('low', 'min'))
p325 = m[m.t == '15:25'].groupby('day').close.last(); p930 = m[m.t == '09:30'].groupby('day').close.last()
g = g.join(p325.rename('c')).join(p930.rename('o930')).dropna()
g.index = pd.to_datetime(g.index)
hc = (g.o+g.h+g.l+g.c)/4; ho = hc.copy()
for i in range(1, len(g)): ho.iloc[i] = (ho.iloc[i-1]+hc.iloc[i-1])/2
col = np.sign(hc-ho)
flip = col.where(col != col.shift(1)).fillna(0)
nxt325 = g.c.shift(-1)-g.c; nxt930 = g.o930.shift(-1)-g.c
def ev(sgn, mv, nm):
    x = (sgn*mv).where(sgn != 0).dropna()-2
    sg = sgn[x.index]; base = mv[x.index]
    pl = [((rng.choice([-1, 1], len(x))*base).mean()-2) for _ in range(300)]
    out = [nm, f"n={len(x)} mean={x.mean():.1f}pts win={(x>0).mean()*100:.0f}% t={x.mean()/x.std()*np.sqrt(len(x)):.2f} pctile={np.mean(np.array(pl)<x.mean())*100:.0f}"]
    for a, b in [('2015-18', ('2015', '2018')), ('2019-22', ('2019', '2022')), ('2023-26', ('2023', '2026')), ('last6m', ('2026-06', '2026'))]:
        y = x[b[0]:b[1]]; out.append(f"{a}:{y.mean():.1f}(n{len(y)})")
    print(' | '.join(out))
ev(flip, nxt325, 'E_HAflip_to_next1525')
ev(flip, nxt930, 'E_HAflip_to_next0930')
ev(col, nxt325, 'E_HAcolour_all_next1525')
up = np.sign(g.c-g.c.shift(1))
nu = (g.c.shift(-1) > g.c)
print('E2 green day(15:25 vs prev 15:25) -> next green:', round(nu[up > 0].mean()*100, 1), '% vs after red', round(nu[up < 0].mean()*100, 1), '% base', round(nu.mean()*100, 1), '% n', int((up > 0).sum()))
ev(up, nxt325, 'E2_follow_direction')
