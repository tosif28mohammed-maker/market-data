"""r296c: same yfinance events (F&O stocks, 2010-26): 20d return from close before ex-date on (a) yfinance adj close (b) NSE near-futures close (split day zeroed). Raw returns, no market adj, to see if price sources disagree."""
import sys, glob, numpy as np, pandas as pd
sys.path.insert(0, '/home/claude/market-data/study')
from ni_common import load
P = load(); a = P['a']
F = pd.concat([pd.read_csv(f) for f in sorted(glob.glob('/home/claude/nse_hist/fo/*.csv.gz'))]); F['date'] = pd.to_datetime(F.date)
PX = F.pivot_table(index='date', columns='symbol', values='fut_close', aggfunc='last').sort_index()
T = pd.read_csv('/home/claude/market-data/study/research/r296_split_fo/r296b_events.csv', parse_dates=['ex'])
T = T[T.fo & (T.ex >= '2010-02-01') & (T.ex <= '2026-09-30')]
rows = []
for _, rw in T.iterrows():
    s = rw.sym
    if s not in PX.columns: continue
    i = PX.index.searchsorted(rw.ex); j = a.index.searchsorted(rw.ex)
    p = PX[s].iloc[i - 1:i + 21]
    if p.isna().sum() > 3: continue
    q = p / p.shift(1); q[(q - 1).abs() > 0.25] = 1.0
    fut20 = (q.iloc[1:].prod() - 1) * 100
    pan20 = (a[s].iloc[j + 19] / a[s].iloc[j - 1] - 1) * 100
    rows.append((s, rw.ex.date(), round(fut20, 2), round(pan20, 2), round(rw.ex20, 2)))
D = pd.DataFrame(rows, columns=['sym', 'ex', 'fut20', 'panel20', 'panel_ex20'])
print('n', len(D), 'mean fut20', round(D.fut20.mean(), 2), 'panel20', round(D.panel20.mean(), 2), 'corr', round(D.fut20.corr(D.panel20), 2))
D['diff'] = D.panel20 - D.fut20
print(D.sort_values('diff').head(6).to_string(index=False)); print(D.sort_values('diff').tail(6).to_string(index=False))
print('median diff', D['diff'].median())
