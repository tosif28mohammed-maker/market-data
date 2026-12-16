"""r291 (16 Dec raat): r287 + r280 on REAL indices (survivorship-free): Nifty Smallcap 250 / Midcap 150 minus Nifty 50 in calendar windows,
2016-26 (written before results): W1 1 Dec-15 Jan, W2 16 Jan-27 Feb, W3 1-31 Mar, W4 1-30 Apr, and the rest of the year (per-day average x length as control)."""
import numpy as np, pandas as pd
d = pd.read_csv('/home/claude/market-data/data/indices/index_valuation.csv', parse_dates=['date'], low_memory=False)
X = d.pivot_table(index='date', columns='index', values='close', aggfunc='last').sort_index().ffill(limit=3)
r = X[['Nifty Smallcap 250', 'Nifty Midcap 150', 'Nifty 50']].pct_change()
rows = []
for y in range(2017, 2027):
    for nm, s, e in [('W1 1Dec-15Jan', f'{y-1}-12-01', f'{y}-01-15'), ('W2 16Jan-27Feb', f'{y}-01-16', f'{y}-02-27'), ('W3 Mar', f'{y}-03-01', f'{y}-03-31'), ('W4 Apr', f'{y}-04-01', f'{y}-04-30')]:
        seg = r.loc[s:e].dropna()
        if len(seg) < 10: continue
        cum = (1 + seg).prod() - 1
        for k in ['Nifty Smallcap 250', 'Nifty Midcap 150']:
            rows.append(dict(y=y, w=nm, idx=k.split()[1], rel=(cum[k] - cum['Nifty 50']) * 100, abs_=cum[k] * 100))
R = pd.DataFrame(rows)
allrel = {k.split()[1]: (r[k] - r['Nifty 50']).loc['2016-04-02':].mean() * 100 for k in ['Nifty Smallcap 250', 'Nifty Midcap 150']}
g = R.groupby(['idx', 'w']).agg(n=('rel', 'count'), rel_mean=('rel', 'mean'), rel_med=('rel', 'median'), up=('rel', lambda x: (x > 0).mean() * 100), t=('rel', lambda x: x.mean() / (x.std() / np.sqrt(len(x)))), abs_mean=('abs_', 'mean')).round(2)
print(g.to_string()); print('avg daily rel (bp/day) all days:', {k: round(v * 100, 2) for k, v in allrel.items()})
print(R.pivot_table(index='y', columns=['idx', 'w'], values='rel').round(1).to_string())
