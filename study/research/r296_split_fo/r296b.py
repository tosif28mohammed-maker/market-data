"""r296b: is r295 LEF-22 effect a small/non-F&O thing? Panel (adj close) 20d excess per yfinance event, split by: symbol ever in F&O, liquidity class, era.
Plus the same yfinance events measured on futures prices (glitch days zeroed)."""
import sys, glob, numpy as np, pandas as pd
sys.path.insert(0, '/home/claude/market-data/study')
from ni_common import load
P = load(); a = P['a']
r1 = a.pct_change(fill_method=None); r1 = r1.where(r1.abs() < .5)
mkt = r1.mean(axis=1)
fo = set(pd.concat([pd.read_csv(f, usecols=['symbol']) for f in glob.glob('/home/claude/nse_hist/fo/*.csv.gz')]).symbol)
liq = pd.read_csv('/home/claude/market-data/study/results/liq_all.csv').set_index('symbol').liquidity.astype(str).str[0]
SP = pd.read_csv('/home/claude/market-data/study/results/events_bonus_split.csv', parse_dates=['ex_date'])
rows = []
for _, rw in SP.iterrows():
    s = rw.symbol
    if s not in a.columns: continue
    i = a.index.searchsorted(rw.ex_date)
    if i < 2 or i + 61 >= len(a): continue
    rr = r1[s].iloc[i:i + 20].fillna(0); mm = mkt.iloc[i:i + 20]
    rr60 = r1[s].iloc[i:i + 60].fillna(0); mm60 = mkt.iloc[i:i + 60]
    rows.append(dict(sym=s, ex=rw.ex_date, fo=s in fo, liq=liq.get(s, '?'), ex20=(np.prod(1 + rr) - np.prod(1 + mm)) * 100, ex60=(np.prod(1 + rr60) - np.prod(1 + mm60)) * 100))
T = pd.DataFrame(rows)
T['era'] = pd.cut(T.ex.dt.year, [2002, 2009, 2014, 2019, 2026], labels=['03-09', '10-14', '15-19', '20-26'])
g = lambda x: pd.Series({'n': len(x), 'ex20': x.ex20.mean(), 'med20': x.ex20.median(), 'ex60': x.ex60.mean()})
print('by F&O:\n', T.groupby('fo').apply(g).round(2))
print('by liquidity:\n', T.groupby('liq').apply(g).round(2))
print('by era x F&O:\n', T.groupby(['era', 'fo']).apply(g).round(2))
T.to_csv('/home/claude/market-data/study/research/r296_split_fo/r296b_events.csv', index=False)
