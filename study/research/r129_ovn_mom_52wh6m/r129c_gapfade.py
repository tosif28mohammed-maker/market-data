# r129c: within gap-up stocks (today open >= +2% vs prev close), does trailing 63d overnight rank predict bigger intraday fade? (GAPFADE refinement)
import glob, os, numpy as np, pandas as pd
exec(open('r129b_h1.py').read().split("res = []")[0])
sc = np.log1p(ovn.fillna(0)).rolling(63, min_periods=50).sum().shift(1)
pr = sc.rank(axis=1, pct=True)
rows = []
for d in O.index[70:]:
    l = liq.loc[d].dropna(); u = l[l >= 2e8].index
    g = ovn.loc[d, u]; g = g[(g >= 0.02) & (g <= 0.08)]
    for s in g.index:
        if np.isnan(intr.loc[d, s]) or np.isnan(pr.loc[d, s]): continue
        rows.append(dict(d=d, s=s, gap=g[s]*100, pr=pr.loc[d, s], intr=intr.loc[d, s]*100))
X = pd.DataFrame(rows); X['short_net'] = -X.intr - 0.06; X['yr'] = X.d.dt.year
X['bucket'] = pd.cut(X.pr, [0, 1/3, 2/3, 1], labels=['low OVN', 'mid', 'high OVN'])
t = X.groupby(['bucket'], observed=True).agg(n=('short_net', 'size'), short_net=('short_net', 'mean'), win=('short_net', lambda x: (x > 0).mean()*100), avgW=('short_net', lambda x: x[x > 0].mean()), avgL=('short_net', lambda x: x[x <= 0].mean())).round(3)
print(t)
print(X.groupby(['yr', 'bucket'], observed=True).short_net.agg(['size', 'mean']).round(3).unstack())
h = X[X.bucket == 'high OVN'].short_net; l = X[X.bucket == 'low OVN'].short_net
from scipy import stats
print('high vs low t-test', stats.ttest_ind(h, l, equal_var=False))
last = X[X.d >= X.d.max() - pd.Timedelta(days=182)]
print('last6m', last.groupby('bucket', observed=True).short_net.agg(['size', 'mean']).round(3))
X.to_csv('r129c_gapups.csv', index=False)
