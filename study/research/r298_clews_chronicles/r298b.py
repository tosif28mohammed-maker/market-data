"""r298b: CHRON-01 on real indices (survivorship-free): repo cut >=100bp over trailing 12m -> next 12m Midcap / Smallcap index minus Nifty 50."""
import pandas as pd, numpy as np
V = pd.read_csv('/home/claude/market-data/data/indices/index_valuation.csv', parse_dates=['date'])
names = V['index'].unique()
def ser(pat):
    for nm in names:
        if nm == pat: return V[V['index'] == nm].set_index('date').close.sort_index()
cands = [n for n in names if 'mid' in n.lower() or 'small' in n.lower()]
print('candidates', cands)
nif = pd.concat([ser('CNX Nifty'), ser('Nifty 50')]).sort_index(); nif = nif[~nif.index.duplicated()]
repo = pd.read_csv('/home/claude/market-data/data/macro/rbi_policy_rate_daily.csv', parse_dates=['date']).set_index('date').rate
for nm in cands:
    s = ser(nm).dropna()
    if len(s) < 500: continue
    idx = s.index.intersection(nif.index); s = s.loc[idx]; n = nif.loc[idx]
    if len(idx) < 500: continue
    rp = repo.reindex(idx, method='ffill'); d12 = rp - rp.shift(250)
    rel = ((s.shift(-250) / s) / (n.shift(-250) / n) - 1) * 100
    m = d12 <= -1.0
    yrs = sorted(set(m[m & rel.notna()].index.year))
    print(f'{nm} {idx[0].date()}..{idx[-1].date()}: cut>=100bp n{int((m&rel.notna()).sum())} yrs {yrs} next12m rel {rel[m].mean():+.1f} vs other {rel[~m & d12.notna()].mean():+.1f}')
