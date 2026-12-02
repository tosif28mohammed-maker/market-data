# ROBOT
"""AI-170144 / AI-7C69F9 / IPO-01: big IPO -> don't buy day 1; buy only after first-year 30-50% drawdown.
Listing proxy = first date in u1000/u2000 daily (2010+). 'Big' = first-20-day median traded value top third.
Entry A = listing-day close (control). Entry B = day 20 close (AI-7C69F9 wait 2-4 weeks).
Entry C = first close <= 70% of max(close since listing) within 250d (claim, 30% drawdown). D = 50% drawdown.
Placebo = random day in first year. Excess vs EW market, cost 0.25. Survivorship: only stocks present today."""
import sys, os, numpy as np, pandas as pd
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from ni_common import load, fwd, COST
P = load(); a = P['a']; c = P['c']; v = P['v']
F, mkt = fwd(P, hs=(60, 120, 250))
idx = a.index
first = a.apply(lambda s: s.first_valid_index())
first = first[first >= pd.Timestamp('2010-01-01')]
rng = np.random.default_rng(7)
rows = []
for s, f0 in first.items():
    i0 = idx.get_loc(f0)
    if i0 + 260 >= len(idx):
        continue
    tv = (c[s] * v[s]).iloc[i0:i0 + 20].median()
    seg = a[s].iloc[i0:i0 + 250]
    peak = seg.cummax(); dd = seg / peak - 1
    ent = {'A_day1': idx[i0], 'B_day20': idx[i0 + 20], 'P_random': idx[i0 + int(rng.integers(5, 250))]}
    for nm, th in (('C_dd30', -0.30), ('D_dd50', -0.50)):
        hit = dd[dd <= th]
        if len(hit):
            ent[nm] = hit.index[0]
    for nm, d0 in ent.items():
        r = {'sym': s, 'list': f0, 'ent': nm, 'date': d0, 'tv': tv}
        for hz in (60, 120, 250):
            r[f'x{hz}'] = F[hz][1].at[d0, s] - COST
            r[f'r{hz}'] = F[hz][0].at[d0, s] - COST
        rows.append(r)
d = pd.DataFrame(rows)
d['big'] = d.groupby(d.list.dt.year).tv.transform(lambda x: x >= x.quantile(2 / 3))
R = os.path.dirname(os.path.abspath(__file__))
d.to_csv(f'{R}/ipo_seasoning_dd.csv', index=False)
n_ipo = d.sym.nunique()
print('IPOs (listing 2010+ with 260d data):', n_ipo, ' big:', d[d.big].sym.nunique())
for grp, m in (('ALL', d.big | ~d.big), ('BIG', d.big)):
    g0 = d[m]
    print(f'\n== {grp}')
    for nm in ('A_day1', 'B_day20', 'P_random', 'C_dd30', 'D_dd50'):
        g = g0[g0.ent == nm]
        print(f'{nm:9s} n{len(g):4d} x60 {g.x60.mean():+6.2f} x120 {g.x120.mean():+6.2f} x250 {g.x250.mean():+6.2f} '
              f'med250 {g.x250.median():+6.2f} raw250 {g.r250.mean():+6.2f} win250(x>0) {100*(g.x250>0).mean():4.1f}%')
    print('share of IPOs hitting 30% dd in yr1:', round(100 * g0[g0.ent == 'C_dd30'].sym.nunique() / g0.sym.nunique(), 1),
          '50%:', round(100 * g0[g0.ent == 'D_dd50'].sym.nunique() / g0.sym.nunique(), 1))
    for a_, b_ in (('2010', '2016'), ('2017', '2020'), ('2021', '2026')):
        e = g0[(g0.list >= a_ + '-01-01') & (g0.list <= b_ + '-12-31')]
        s_ = ' '.join(f"{nm}:{e[e.ent==nm].x250.mean():+.1f}(n{(e.ent==nm).sum()})" for nm in ('A_day1', 'B_day20', 'P_random', 'C_dd30', 'D_dd50'))
        print(f'  {a_}-{b_} x250 {s_}')
