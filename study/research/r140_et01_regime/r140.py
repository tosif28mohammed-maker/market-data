# r140: ET-01 (weekly top-10 gainers) aage — split by market regime (EW 200DMA) and breadth (% stocks above own 50DMA: <40 / 40-60 / >60). forward 20/60d excess and raw net
import sys, numpy as np, pandas as pd
sys.path.insert(0, '/home/claude/market-data/study')
from ni_common import load, fwd, COST
P = load(); a = P['a']
F, mkt = fwd(P, (20, 60))
r5 = (a.pct_change(5, fill_method=None) * 100).where(lambda x: x.abs() < 80)
wk = pd.Series(a.index, index=a.index).groupby(a.index.to_period('W')).max().values
ret = a.pct_change(fill_method=None).where(lambda x: x.abs() < 0.5); ew = (1 + ret.mean(axis=1).fillna(0)).cumprod()
up = ew > ew.rolling(200).mean()
br = (a > a.rolling(50).mean()).where(a.notna()).mean(axis=1) * 100
rows = []
for d in wk:
    x = r5.loc[d].dropna()
    if len(x) < 200: continue
    top = x.nlargest(10).index
    for s in top:
        rows.append(dict(d=d, s=s, up=bool(up.loc[d]), br=br.loc[d], x20=F[20][1].at[d, s], x60=F[60][1].at[d, s], r20=F[20][0].at[d, s], r60=F[60][0].at[d, s]))
R = pd.DataFrame(rows).dropna(subset=['x20'])
R['era'] = np.select([R.d < '2013', R.d < '2021'], ['2003-12', '2013-20'], '2021-26')
R['brb'] = pd.cut(R.br, [0, 40, 60, 100], labels=['br<40', 'br40-60', 'br>60'])
pd.set_option('display.width', 200)
for key in ['up', 'brb']:
    t = R.groupby([key, 'era'], observed=True).agg(n=('x20', 'size'), x20=('x20', 'mean'), x60=('x60', 'mean'), net60=('r60', lambda v: v.mean() - COST), win60=('r60', lambda v: (v > COST).mean() * 100)).round(2)
    print('==', key); print(t.to_string())
z = R[R.d >= '2023-11-01']; print('Nov23+'); print(z.groupby('brb', observed=True).agg(n=('x20', 'size'), x20=('x20', 'mean'), x60=('x60', 'mean')).round(2).to_string())
print('median x60 by up/era'); print(R.groupby(['up', 'era']).x60.median().round(2).to_string())
for a0 in ['2023-11-01', '2025-06-01']:
    z = R[R.d >= a0]; print(a0, z.groupby('up').agg(n=('x60', 'size'), x20=('x20', 'mean'), x60=('x60', 'mean'), med60=('x60', 'median')).round(2).to_string())
R.to_csv('r140_trades.csv', index=False)
