"""r295b: artifact check for LEF-22 — worst single-day return in 20d after event vs placebo; per-day path of mean excess."""
import sys, numpy as np, pandas as pd
sys.path.insert(0, '/home/claude/market-data/study')
from ni_common import load
P = load(); a = P['a']; c = P['c']
r1 = a.pct_change(fill_method=None)
mkt = r1.where(r1.abs() < .5).mean(axis=1)
SP = pd.read_csv('/home/claude/market-data/study/results/events_bonus_split.csv', parse_dates=['ex_date'])
rows = []; paths = []
for _, rw in SP.iterrows():
    if rw.symbol not in a.columns: continue
    i = a.index.searchsorted(rw.ex_date)
    if i < 2 or i + 21 >= len(a): continue
    rr = r1[rw.symbol].iloc[i:i + 20]; mm = mkt.iloc[i:i + 20]
    rows.append((rw.symbol, rw.ex_date.date(), rw.ratio, rr.min() * 100, rr.max() * 100, (rr.where(rr.abs()<.5).fillna(0) - mm.values).sum() * 100))
    paths.append((rr.where(rr.abs()<.5).fillna(0).values - mm.values) * 100)
T = pd.DataFrame(rows, columns=['sym', 'ex', 'ratio', 'worst', 'best', 'sumex'])
print('worst 1-day in 20d: share < -25%:', round((T.worst < -25).mean() * 100, 1), '% ; < -15%:', round((T.worst < -15).mean() * 100, 1))
cum = np.cumsum(np.nanmean(np.array(paths), axis=0)); print('cum mean excess by day:', np.round(cum[[0,1,2,4,9,14,19]], 2))
T2 = T[T.worst > -15]
print('excluding events with any <-15% day: n', len(T2), 'sum-excess 20d mean', round(T2.sumex.mean(), 2), 'median', round(T2.sumex.median(), 2))
print(T.sort_values('worst').head(8).to_string(index=False))
# compare ratio types
print(T.groupby(T.ratio.round(1)).sumex.agg(['count', 'mean', 'median']).query('count>=20').round(2))
