# r139: afwah (rumour) cases I01-I32 (dost-Claude 28N-P12): share move on denial day and 5/20 days after denial, excess vs Nifty; split by eventual outcome (TRUE/FALSE)
import pandas as pd, numpy as np, gzip, os
U = '/home/claude/u500'
M = [('I01', 'ZEEL', '2024-01-09'), ('I03', 'JIOFIN', '2024-02-05'), ('I03', 'PAYTM', '2024-02-05'), ('I04', 'PAYTM', '2024-05-29'),
     ('I05', 'ADANIENT', '2021-06-14'), ('I05', 'ADANIPORTS', '2021-06-14'), ('I06', 'TATAMOTORS', '2019-03-01'), ('I07', 'TATAMOTORS', '2020-08-17'),
     ('I08', 'TATAMOTORS', '2020-08-05'), ('I09', 'IDEA', '2020-05-29'), ('I10', 'YESBANK', '2020-03-05'), ('I11', 'JETAIRWAYS', '2018-11-13'),
     ('I24', 'TATACONSUM', '2022-11-24'), ('I25', 'PAYTM', '2024-02-05'), ('I26', 'ZOMATO', '2023-12-21'), ('I26', 'ETERNAL', '2023-12-21'),
     ('I28', 'BHARTIARTL', '2021-08-31'), ('I29', 'VEDL', '2023-03-23'), ('I30', 'INFY', '2017-06-09'), ('I31', 'RADICO', '2017-02-21'),
     ('I32', 'LICI', '2025-10-25'), ('I32', 'ADANIENT', '2025-10-25'), ('I02', 'NIFTY_SKIP', '2021-10-01')]
sc = pd.read_csv('/home/claude/market-data/study/experts/friend_claude/2026-11-28_28N-P12_rumour_scorecard.csv').set_index('id')
nf = pd.read_csv('/home/claude/market-data/data/NIFTY.csv', parse_dates=['date']).set_index('date').close
def px(s):
    for d in ('u1000', 'u2000'):
        f = f'{U}/{d}/daily/{s}.csv.gz'
        if os.path.exists(f): return pd.read_csv(f, parse_dates=['date']).set_index('date').adj.dropna()
    f = f'/home/claude/market-data/data/{s}.csv'
    if os.path.exists(f): return pd.read_csv(f, parse_dates=['date']).set_index('date').adj.dropna()
    return None
rows = []
for cid, s, dd in M:
    p = px(s)
    if p is None: rows.append(dict(id=cid, sym=s, note='no data')); continue
    d = pd.Timestamp(dd); i = p.index.searchsorted(d)
    if i >= len(p) or i < 1: rows.append(dict(id=cid, sym=s, note='out of range')); continue
    d0 = p.index[i]
    n = nf.reindex(p.index).ffill()
    def ex(k):
        if i + k >= len(p): return np.nan
        return round((p.iloc[i+k] / p.iloc[i] - 1) * 100 - (n.iloc[i+k] / n.iloc[i] - 1) * 100, 2)
    rows.append(dict(id=cid, sym=s, denial_day=d0.date(), outcome=sc.loc[cid, 'outcome'], d0=round((p.iloc[i] / p.iloc[i-1] - 1) * 100 - (n.iloc[i] / n.iloc[i-1] - 1) * 100, 2),
                     x5=ex(5), x20=ex(20), company=sc.loc[cid, 'company_or_policy']))
R = pd.DataFrame(rows); pd.set_option('display.width', 200)
print(R.to_string())
X = R.dropna(subset=['x5'])
print(X.groupby('outcome')[['d0', 'x5', 'x20']].agg(['count', 'mean', 'median']).round(2).to_string())
R.to_csv('/home/claude/market-data/study/research/r139_afwah_denial/r139_cases.csv', index=False)
