# r129d: paper INTRA_GAPFADE trades (Aug-Nov 2026) split by trailing 63d overnight rank (daily u500 panel, known before entry day)
import sys, os, numpy as np, pandas as pd
sys.path.insert(0, '/home/claude/market-data/study')
from ni_common import load
P = load(); A = P['a'].ffill(limit=5); O = P['o']; C = P['c']; V = P['v']
ovn = (O / A.shift(1) - 1).where(lambda x: x.abs() < 0.2).where(O > 0)
sc = np.log1p(ovn.fillna(0)).rolling(63, min_periods=50).sum().shift(1)
tov = (C * V).rolling(60, min_periods=40).median().shift(1)
J = pd.read_csv('/home/claude/market-data/paper/journal.csv')
J = J[J.strategy == 'INTRA_GAPFADE'].copy(); J['entry_date'] = pd.to_datetime(J.entry_date)
J['ret'] = (J.entry_price - J.exit_price) / J.entry_price * 100
pr = []
for _, r in J.iterrows():
    d = r.entry_date
    if d not in sc.index or r.symbol not in sc.columns: pr.append(np.nan); continue
    t = tov.loc[d].dropna(); u = t.nlargest(1000).index
    s = sc.loc[d, u].dropna()
    pr.append((s < sc.loc[d, r.symbol]).mean() if not np.isnan(sc.loc[d, r.symbol]) else np.nan)
J['ovn_pr'] = pr
K = J.dropna(subset=['ovn_pr']).copy()
K['bucket'] = pd.cut(K.ovn_pr, [0, 1/3, 2/3, 1.0001], labels=['low', 'mid', 'high'], include_lowest=True)
print('paper GAPFADE trades', len(J), 'with rank', len(K), K.entry_date.min().date(), K.entry_date.max().date())
g = K.groupby('bucket', observed=True).agg(n=('ret', 'size'), ret=('ret', 'mean'), pnl=('pnl_rs', 'sum'), win=('pnl_rs', lambda x: (x > 0).mean()*100), sl=('exit_reason', lambda x: x.astype(str).str.startswith('SL').mean()*100)).round(2)
print(g)
K['m'] = K.entry_date.dt.to_period('M')
print(K.groupby(['m', 'bucket'], observed=True).ret.mean().round(2).unstack())
print('mode split'); print(K.groupby(['mode', 'bucket'], observed=True).ret.agg(['size', 'mean']).round(2))
K.to_csv('r129d_paper_trades.csv', index=False)
