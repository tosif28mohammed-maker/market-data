# r168: AI-1F6188 (TradingView screener 848X_rsinkA): relative volume >= 5x (vs 30d avg), day change > +1%,
# avg vol 10d & 30d > 100k shares -> buy at close, hold 5/20/60d. u1000+u2000 daily 2003-26 (liquidity D out), cost 0.25%.
# Controls: same +1% day with rel vol 1-2x (placebo); rel vol >=5x but day change <= 0 (volume alone); 10x variant.
# Also AI-36083C-like: rel vol >=5x AND close at 250d high (ATH/base breakout proxy).
import sys; sys.path.insert(0, '/home/claude/market-data/study')
import numpy as np, pandas as pd, ni_common as N
P = N.load(); F, mkt = N.fwd(P)
c, v, a = P['c'], P['v'], P['a']
v30 = v.rolling(30, min_periods=25).mean().shift(1); v10 = v.rolling(10, min_periods=8).mean().shift(1)
rv = v / v30; chg = a.pct_change(fill_method=None) * 100
liq = (v10 > 1e5) & (v30 > 1e5) & (c > 20)
hi250 = c >= c.rolling(250, min_periods=200).max()
ev = {
 'CLAIM rv>=5 & chg>1': (rv >= 5) & (chg > 1) & liq,
 'rv>=10 & chg>1': (rv >= 10) & (chg > 1) & liq,
 'rv>=5 & chg>1 & 250d high': (rv >= 5) & (chg > 1) & liq & hi250,
 'rv>=5 & chg>1 & chg<5 (not huge)': (rv >= 5) & (chg > 1) & (chg < 5) & liq,
 'rv>=5 & chg<=0 (volume alone, red)': (rv >= 5) & (chg <= 0) & liq,
 'PLACEBO chg>1 & rv 1-2': (rv >= 1) & (rv < 2) & (chg > 1) & liq,
}
rows = []
for k, e in ev.items():
    e = N.thin(e.fillna(False), 20)
    rows += N.evaluate(e, F, k)
R = pd.DataFrame(rows)
pd.set_option('display.width', 250); pd.set_option('display.max_rows', 300)
R.to_csv('r168_table.csv', index=False)
print(R[R.era.isin(['ALL', '2003-12', '2013-20', '2021-26', 'Nov23-now', 'ex-crisis'])][['study', 'h', 'era', 'n', 'excess', 'excess_med', 'win_vs_mkt', 'raw_net', 'raw_win', 't_dates']].to_string(index=False))
# recent windows (last 2/4/6 months of events with 20d forward known)
ex20 = F[20][1]
last = ex20.dropna(how='all').index.max()
for k in ['CLAIM rv>=5 & chg>1', 'PLACEBO chg>1 & rv 1-2']:
    e = N.thin(ev[k].fillna(False), 20)
    for m in (2, 4, 6):
        s = e.loc[last - pd.DateOffset(months=m):last]
        x = ex20.where(s).stack().dropna()
        print(f'{k:28s} last {m}m: n={len(x)} 20d excess {x.mean():+.2f} med {x.median():+.2f} win {(x>0).mean()*100:.0f}%')
print('MFE/MAE 20d claim:', N.mfe_mae(P, N.thin(ev['CLAIM rv>=5 & chg>1'].fillna(False), 20)))
