# r126 (value chain, 2 Dec 2026: Hormuz tanker हमले, Brent ~$95). RULE WRITTEN BEFORE RESULTS:
# Signal: Brent 5-day close change >= +8% (first day it crosses; next signal only after 20 trading days) 2007-2026.
# Stocks: GESHIP, SCI (tanker/shipping = 'फ़ायदा' side), BPCL/HINDPETRO/IOC (OMC = नुकसान side, control), INDIGO (2016+).
# Outcome: excess vs Nifty from signal-day close (India date = first NSE day on/after Brent date): +1,+5,+20 days. Cost ignored (event study).
# Chance: same stock, all days random (bootstrap mean of 20d excess on 5000 random dates same count).
# Scenarios: era 2007-15 / 2016-26; Nifty above/below 200DMA; named Gulf tanker/attack dates (2019-05-13, 2019-06-13, 2019-09-16, 2024-01-12, 2025-06-13, 2026-11-27).
import numpy as np, pandas as pd
U='/home/claude/u500/u500/daily/'; R0='/home/claude/market-data'
B=pd.read_csv(R0+'/data/global/CMD_BRENT.csv',parse_dates=['date']).dropna(subset=['close']).drop_duplicates('date').set_index('date').close.sort_index()
N=pd.read_csv(R0+'/data/NIFTY.csv',parse_dates=[0]); N=N.set_index(N.columns[0]).sort_index()['Close' if 'Close' in N.columns else N.columns[4]]
d200=N>N.rolling(200).mean()
def load(s):
    x=pd.read_csv(U+s+'.csv.gz',parse_dates=['date']).set_index('date').sort_index()
    p=x.adj.where(x.adj>0,x.close); r=p.pct_change(); p=p[(r.abs()<0.4)|r.isna()]; return p
r5=B/B.shift(5)-1
sig=[];last=None
for d,v in r5.items():
    if v>=0.08 and (last is None or (d-last).days>28): sig.append(d); last=d
named=pd.to_datetime(['2019-05-13','2019-06-13','2019-09-16','2024-01-12','2025-06-13','2026-11-27'])
def ev(dates,p):
    out=[]
    idx=p.index.intersection(N.index)
    pp=p.reindex(idx); nn=N.reindex(idx)
    for d in dates:
        k=idx.searchsorted(d)
        if k+20>=len(idx): continue
        row={'date':idx[k]}
        for h in (1,5,20): row[h]=((pp.iloc[k+h]/pp.iloc[k])-(nn.iloc[k+h]/nn.iloc[k]))*100
        row['up200']=bool(d200.reindex([idx[k]]).iloc[0]); out.append(row)
    return pd.DataFrame(out)
rng=np.random.default_rng(3)
print('signals',len(sig),[str(x.date()) for x in sig])
for s in ['GESHIP','SCI','BPCL','HINDPETRO','IOC','INDIGO']:
    p=load(s); E=ev(sig,p)
    idx=p.index.intersection(N.index); pp=p.reindex(idx); nn=N.reindex(idx)
    ex20=((pp.shift(-20)/pp)-(nn.shift(-20)/nn)).dropna()*100
    ex20=ex20[ex20.index>='2007-08-01']
    boots=np.array([rng.choice(ex20.values,len(E)).mean() for _ in range(5000)])
    pv=np.mean(boots>=E[20].mean()) if E[20].mean()>ex20.mean() else np.mean(boots<=E[20].mean())
    e1=E[E.date<'2016-01-01']; e2=E[E.date>='2016-01-01']
    print(f"{s:10s} n{len(E)} +1 {E[1].mean():+.2f} +5 {E[5].mean():+.2f} +20 {E[20].mean():+.2f} (med {E[20].median():+.2f}, up% {(E[20]>0).mean()*100:.0f}) base20 {ex20.mean():+.2f} p{pv:.3f} | 2007-15 +20 {e1[20].mean():+.2f} n{len(e1)} | 2016-26 +20 {e2[20].mean():+.2f} n{len(e2)} | >200DMA {E[E.up200][20].mean():+.2f} <200 {E[~E.up200][20].mean():+.2f}")
    N2=ev(named,p)
    print('   named Gulf dates:',' '.join(f"{r.date.date()}:{r.a:+.1f}/{r.b:+.1f}/{r.c:+.1f}" for r in N2.rename(columns={1:"a",5:"b",20:"c"}).itertuples()) if len(N2) else '-')
