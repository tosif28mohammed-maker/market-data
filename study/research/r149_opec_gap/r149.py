# r149: i166 — OPEC+ decision first Indian session: how much of OMC/upstream d0 excess comes in the opening gap vs open->close (tradeable intraday)?
import sys, numpy as np, pandas as pd
sys.path.insert(0, '/home/claude/market-data/study')
from ni_common import load
P = load(); A, O = P['a'], P['o']
R = pd.read_csv('/home/claude/market-data/study/research/r108_opec_day/r108_rows.csv', parse_dates=['date'])
nf = pd.read_csv('/home/claude/market-data/data/NIFTY.csv', parse_dates=['date']).set_index('date')
rows = []
for _, r in R.iterrows():
    s = r.sym
    if s not in A.columns: continue
    idx = A.index; i = idx.searchsorted(r.date + pd.Timedelta(days=1)) if r.date in idx else idx.searchsorted(r.date)
    # first Indian session AFTER the decision (decisions mostly evening/weekend IST)
    if i >= len(idx): continue
    d = idx[i]; p = idx[i-1]
    gap = (O.at[d, s] / A.at[p, s] - 1) * 100; oc = (A.at[d, s] / O.at[d, s] - 1) * 100
    ng = (nf.open.asof(d) / nf.close.asof(p) - 1) * 100; noc = (nf.close.asof(d) / nf.open.asof(d) - 1) * 100
    rows.append(dict(date=r.date, d=d, type=r.type, bre=r.bre, grp=r.grp, sym=s, gap_x=gap - ng, oc_x=oc - noc))
X = pd.DataFrame(rows).dropna()
pd.set_option('display.width', 200)
t = X.groupby(['bre', 'grp']).agg(n=('gap_x', 'size'), gap_x=('gap_x', 'mean'), oc_x=('oc_x', 'mean'), oc_pos=('oc_x', lambda v: (v > 0).mean() * 100)).round(2)
print(t.to_string())
print('\nOMC open->close excess when Brent fell (sell signal?) by event:')
print(X[(X.grp == 'OMC') & (X.bre == 'Brent<-1')].groupby('d').oc_x.mean().round(2).to_string())
X.to_csv('/home/claude/market-data/study/research/r149_opec_gap/r149_rows.csv', index=False)
