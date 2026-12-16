"""r289 (16 Dec raat): AS-01 Varadi 'Inflation Compass', India version with NSE sector indices (2016-26), written before results.
Month-end states: growth UP = Nifty 500 > its 10-month MA; inflation UP = cyclical basket (Energy, Metal, Commodities, Infrastructure)
 beat defensive basket (FMCG, Pharma) over last 3 months.
Holdings (Varadi mapping, India proxies): G+I+ -> Nifty Commodities ; G+I- -> Nifty IT + Nifty Bank (growth/financial) ; G-I+ -> Nifty Energy + Nifty FMCG ;
 G-I- -> Nifty Pharma + Nifty FMCG (defensive). Monthly rebalance, 0.1% per switch.
Placebo: all 24 permutations of the 4 holding sets across the 4 states; rank of the chosen mapping. Benchmarks: Nifty 500 B&H, EW of the 4 sets."""
import itertools, numpy as np, pandas as pd
d = pd.read_csv('/home/claude/market-data/data/indices/index_valuation.csv', parse_dates=['date'], low_memory=False)
X = d.pivot_table(index='date', columns='index', values='close', aggfunc='last').sort_index().loc['2015-11-09':].ffill(limit=3)
M = X.resample('ME').last(); R = M.pct_change()
cyc = R[['Nifty Energy', 'Nifty Metal', 'Nifty Commodities', 'Nifty Infrastructure']].mean(axis=1); dfn = R[['Nifty FMCG', 'Nifty Pharma']].mean(axis=1)
c3 = (1 + cyc).rolling(3).apply(np.prod, raw=True); d3 = (1 + dfn).rolling(3).apply(np.prod, raw=True)
G = M['Nifty 500'] > M['Nifty 500'].rolling(10).mean(); I = c3 > d3
state = (G.astype(int) * 2 + I.astype(int))  # 3=G+I+, 2=G+I-, 1=G-I+, 0=G-I-
SETS = {3: ['Nifty Commodities'], 2: ['Nifty IT', 'Nifty Bank'], 1: ['Nifty Energy', 'Nifty FMCG'], 0: ['Nifty Pharma', 'Nifty FMCG']}
setret = pd.DataFrame({k: R[v].mean(axis=1) for k, v in SETS.items()})
def run(mapping):
    st = state.shift(1).iloc[11:]; rr = R.index[11:]
    out = []; prev = None
    for dt, s in zip(rr, st):
        if np.isnan(s): continue
        k = mapping[int(s)]; r = setret.loc[dt, k] - (0.001 if prev is not None and k != prev else 0); out.append((dt, r)); prev = k
    return pd.Series(dict(out))
cg = lambda s: ((1 + s).prod() ** (12 / len(s)) - 1) * 100
dd = lambda s: (((1 + s).cumprod() / (1 + s).cumprod().cummax()) - 1).min() * 100
base = run({0: 0, 1: 1, 2: 2, 3: 3}); n5 = R['Nifty 500'].loc[base.index]; ew = setret.mean(axis=1).loc[base.index]
print(f"months {len(base)} {base.index[0].date()}..{base.index[-1].date()} | Compass CAGR {cg(base):.1f} DD {dd(base):.0f} | Nifty500 {cg(n5):.1f} DD {dd(n5):.0f} | EW 4 sets {cg(ew):.1f} DD {dd(ew):.0f}")
print('state months:', state.iloc[11:].value_counts().sort_index().to_dict())
perms = []
for p in itertools.permutations([0, 1, 2, 3]):
    s = run(dict(zip([0, 1, 2, 3], p))); perms.append((p, cg(s)))
P = sorted(perms, key=lambda x: -x[1]); rank = [i for i, (p, _) in enumerate(P) if p == (0, 1, 2, 3)][0] + 1
print(f"Compass mapping rank {rank}/24 by CAGR; best {P[0]}, {P[0][1]:.1f}; median {np.median([x[1] for x in P]):.1f}")
for a, b in [('2016', '2019'), ('2020', '2022'), ('2023', '2026')]:
    print(f"  {a}-{b}: compass {cg(base.loc[a:b]):.1f} vs N500 {cg(n5.loc[a:b]):.1f}")
print('current state (last month-end):', state.index[-1].date(), int(state.iloc[-1]), 'G', bool(G.iloc[-1]), 'I', bool(I.iloc[-1]))
for k in ['Nifty Commodities', 'Nifty IT', 'Nifty Bank', 'Nifty Energy', 'Nifty FMCG', 'Nifty Pharma', 'Nifty Metal']:
    s = R[k].loc[base.index]; print(f"B&H {k}: CAGR {cg(s):.1f} DD {dd(s):.0f}")
# block-bootstrap-free check: 'Commodities when G up else Nifty500' (is it just trend + commodities?)
alt = pd.Series([R.loc[dt, 'Nifty Commodities'] if G.shift(1).loc[dt] else 0.06/12 for dt in base.index], index=base.index)
print(f"Commodities only when growth UP else cash: CAGR {cg(alt):.1f} DD {dd(alt):.0f}")
