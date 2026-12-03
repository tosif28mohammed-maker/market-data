# r168b: does 5x volume add anything to a 250d-high breakout day? control = 250d high & chg>1 & rel vol 1-2 / 2-5
import sys; sys.path.insert(0, '/home/claude/market-data/study')
import pandas as pd, ni_common as N
P = N.load(); F, mkt = N.fwd(P)
c, v, a = P['c'], P['v'], P['a']
v30 = v.rolling(30, min_periods=25).mean().shift(1); v10 = v.rolling(10, min_periods=8).mean().shift(1)
rv = v / v30; chg = a.pct_change(fill_method=None) * 100
liq = (v10 > 1e5) & (v30 > 1e5) & (c > 20); hi = c >= c.rolling(250, min_periods=200).max()
rows = []
for k, e in {'250dH rv>=5': hi & (rv >= 5) & (chg > 1) & liq, '250dH rv 2-5': hi & (rv >= 2) & (rv < 5) & (chg > 1) & liq,
             '250dH rv 1-2': hi & (rv >= 1) & (rv < 2) & (chg > 1) & liq}.items():
    rows += N.evaluate(N.thin(e.fillna(False), 20), F, k, hs=(20, 60))
R = pd.DataFrame(rows); R.to_csv('r168b_table.csv', index=False)
print(R[R.era.isin(['ALL', '2003-12', '2013-20', '2021-26', 'Nov23-now'])][['study', 'h', 'era', 'n', 'excess', 'excess_med', 'win_vs_mkt', 'raw_net', 'raw_win', 't_dates']].to_string(index=False))
