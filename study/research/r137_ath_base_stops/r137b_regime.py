import sys, numpy as np, pandas as pd
sys.path.insert(0, '/home/claude/market-data/study')
from ni_common import load
P = load(); A = P['a']
ret = A.pct_change(fill_method=None).where(lambda x: x.abs() < 0.5); ew = (1 + ret.mean(axis=1).fillna(0)).cumprod(); up = ew > ew.rolling(200).mean()
nf = pd.read_csv('/home/claude/market-data/data/NIFTY.csv', parse_dates=['date']).set_index('date').close; nup = nf > nf.rolling(200).mean()
R = pd.read_csv('r137_trades.csv', parse_dates=['date'])
R['ew_up'] = R.date.map(up); R['n_up'] = R.date.map(lambda d: nup.asof(d) if d >= nup.index[199] else np.nan)
for reg in ['ew_up', 'n_up']:
    X = R.dropna(subset=[reg])
    t = X.groupby(['grp', X[reg].astype(bool), 'era']).agg(n=('B_10_20', 'size'), hitB=('B_10_20_o', lambda o: round((o == 'tgt').mean()*100, 1)), avgB=('B_10_20', 'mean'), hitA=('A_2ATR_2R_o', lambda o: round((o == 'tgt').mean()*100, 1)), avgA=('A_2ATR_2R', 'mean')).round(2)
    print('==', reg); print(t.to_string())
    z = X[X.date >= '2023-11-01']; print('Nov23+'); print(z.groupby(['grp', z[reg].astype(bool)]).agg(n=('B_10_20', 'size'), hitB=('B_10_20_o', lambda o: round((o == 'tgt').mean()*100, 1)), avgB=('B_10_20', 'mean')).round(2).to_string())
