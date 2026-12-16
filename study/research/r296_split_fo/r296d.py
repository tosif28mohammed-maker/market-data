"""r296d: f71 run-up part (buy ~10 trading days before ex, sell on cum day) — survivor panel (yfinance events) by liquidity / F&O,
and survivorship-free F&O futures-detected events. Excess vs EW."""
import sys, glob, os, numpy as np, pandas as pd
sys.path.insert(0, '/home/claude/market-data/study')
from ni_common import load
P = load(); a = P['a']; r1 = a.pct_change(fill_method=None); r1 = r1.where(r1.abs() < .5); mkt = r1.mean(axis=1)
T = pd.read_csv('/home/claude/market-data/study/research/r296_split_fo/r296b_events.csv', parse_dates=['ex'])
pre = []
for _, rw in T.iterrows():
    i = a.index.searchsorted(rw.ex)
    rr = r1[rw.sym].iloc[i - 10:i].fillna(0); mm = mkt.iloc[i - 10:i]
    pre.append((np.prod(1 + rr) - np.prod(1 + mm)) * 100)
T['pre10'] = pre
print('panel pre10 (t-11 close -> cum-day close) excess: all', round(T.pre10.mean(), 2), 'med', round(T.pre10.median(), 2), 'win', round((T.pre10 > 0).mean() * 100), '%')
print(T.groupby('liq').pre10.agg(['count', 'mean', 'median']).round(2)); print(T.groupby('fo').pre10.agg(['count', 'mean', 'median']).round(2))
print(T.groupby(T.ex.dt.year // 5 * 5).pre10.agg(['count', 'mean', 'median']).round(2))
F = pd.concat([pd.read_csv(f) for f in sorted(glob.glob('/home/claude/nse_hist/fo/*.csv.gz'))]); F['date'] = pd.to_datetime(F.date)
PX = F.pivot_table(index='date', columns='symbol', values='fut_close', aggfunc='last').sort_index()
q = PX / PX.shift(1); split = pd.DataFrame(False, index=PX.index, columns=PX.columns)
for k in (1.5, 2, 3, 4, 5, 10): split |= ((q * k - 1).abs() <= 0.04)
r = PX.pct_change(fill_method=None); r = r.where(~split & ((r.abs() <= 0.25) | r.isna()), 0.0)
m = r.where(PX.notna()).mean(axis=1)
vals = []
for j, s in enumerate(PX.columns):
    for i in np.flatnonzero(split[s].values):
        if i < 12: continue
        rr = r[s].iloc[i - 10:i].fillna(0); mm = m.iloc[i - 10:i]
        vals.append((PX.index[i], s, (np.prod(1 + rr) - np.prod(1 + mm)) * 100))
V = pd.DataFrame(vals, columns=['d', 'sym', 'pre10'])
surv = set(os.path.basename(f)[:-7] for d in ('u1000', 'u2000') for f in glob.glob(f'/home/claude/u500/{d}/daily/*.csv.gz'))
V['surv'] = V.sym.isin(surv)
print('F&O futures-detected (survivorship-free) pre10 excess: n', len(V), 'mean', round(V.pre10.mean(), 2), 'med', round(V.pre10.median(), 2), 'win', round((V.pre10 > 0).mean() * 100), '%')
print(V.groupby('surv').pre10.agg(['count', 'mean', 'median']).round(2))
