"""r290 (16 Dec raat): AS-02 / i68 — does picking 'strategies' by RECENT performance beat holding all? India test with NSE index 'strategies'
(17 sectors + factor/strategy indices: Alpha 50, Low Vol 50, High Beta 50, Dividend Opp 50, Nifty50 Value 20, Nifty100 EW, Midcap 50, Next 50, Growth Sectors 15, MNC),
2016-26 monthly. Written before results: each month pick top-3 by trailing Sharpe (lookback 3/6/12/24/36 m) and also by trailing return; hold 1 month EW;
compare to EW of all and to placebo (random 3, 300 runs). Bar: beat EW and placebo 95pct in all 3 eras."""
import numpy as np, pandas as pd
d = pd.read_csv('/home/claude/market-data/data/indices/index_valuation.csv', parse_dates=['date'], low_memory=False)
X = d.pivot_table(index='date', columns='index', values='close', aggfunc='last').sort_index().loc['2015-11-09':].ffill(limit=3)
U = ['Nifty Auto', 'Nifty Bank', 'Nifty Energy', 'Nifty FMCG', 'Nifty IT', 'Nifty Media', 'Nifty Metal', 'Nifty Pharma', 'Nifty PSU Bank', 'Nifty Realty',
     'Nifty Financial Services', 'Nifty India Consumption', 'Nifty Infrastructure', 'Nifty Commodities', 'Nifty MNC', 'Nifty Services Sector', 'Nifty CPSE',
     'Nifty Alpha 50', 'Nifty Low Volatility 50', 'Nifty High Beta 50', 'Nifty Dividend Opportunities 50', 'Nifty50 Value 20', 'Nifty100 Equal Weight', 'Nifty Midcap 50', 'Nifty Next 50', 'Nifty Growth Sectors 15']
R = X[U].resample('ME').last().pct_change().iloc[1:-1]  # drop partial Dec 2026
rng = np.random.default_rng(290)
cg = lambda s: ((1 + s).prod() ** (12 / len(s)) - 1) * 100
res = []
for lb in (3, 6, 12, 24, 36):
    for how in ('sharpe', 'ret'):
        out = []; sims = []
        for i in range(36, len(R)):
            hist = R.iloc[i-lb:i]
            sc = hist.mean() / hist.std() if how == 'sharpe' else (1 + hist).prod()
            pick = sc.dropna().nlargest(3).index
            out.append((R.index[i], R.iloc[i][pick].mean() - 0.002 / 3, R.iloc[i].mean()))
        O = pd.DataFrame(out, columns=['d', 'p', 'ew']).set_index('d')
        row = dict(lookback=lb, by=how, cagr=round(cg(O.p), 1), ew=round(cg(O.ew), 1), diff_m=round((O.p - O.ew).mean() * 100, 2),
                   t=round((O.p - O.ew).mean() / ((O.p - O.ew).std() / np.sqrt(len(O))), 2))
        for a, b in [('2018', '2020'), ('2021', '2023'), ('2024', '2026')]:
            x = O.loc[a:b]; row[f'{a}-{b}'] = round((x.p - x.ew).mean() * 100, 2)
        res.append(row)
S = []
for _ in range(300):
    vals = [R.iloc[i].iloc[rng.choice(len(U), 3, replace=False)].mean() - R.iloc[i].mean() for i in range(36, len(R))]
    S.append(np.nanmean(vals) * 100)
T = pd.DataFrame(res); print(T.to_string(index=False))
print(f"placebo random-3 diff/month: mean {np.mean(S):.2f}, 95pct {np.percentile(S, 95):.2f}; months {len(R) - 36} ({R.index[36].date()}..{R.index[-1].date()})")
