# r181c: OMC/paints/aviation open->close excess on reaction day d0 — by era and vs chance (random days)
import pandas as pd, numpy as np
U='/home/claude/u500/u1000/daily/'; R='/home/claude/market-data/data/'
E=pd.read_csv('events_b.csv',parse_dates=['brent_date','d0'])
n=pd.read_csv(R+'NIFTY.csv',index_col='date',parse_dates=True); n=n[~n.index.duplicated()].sort_index()
def raw(s):
    d=pd.read_csv(U+s+'.csv.gz',index_col='date',parse_dates=True); return d[~d.index.duplicated()].sort_index()
G={'OMC':['BPCL','IOC','HINDPETRO'],'PAINTS':['ASIANPAINT','BERGEPAINT'],'AVIATION':['INDIGO'],'UPSTREAM':['ONGC','OIL']}
nocs=(n.close/n.open-1)
for g,v in G.items():
    oc=pd.concat([(raw(s).close/raw(s).open-1).rename(s) for s in v],axis=1).reindex(n.index)
    oc=oc.where(oc.abs()<0.25).mean(axis=1)-nocs
    oc=oc*100; oc=oc[(n.index<='2026-11-26')&oc.notna()]
    ev=oc.reindex(E.d0).dropna()
    rng=np.random.default_rng(1); sims=np.array([rng.choice(oc.values,len(ev)).mean() for _ in range(3000)])
    p=(sims<=ev.mean()).mean() if ev.mean()<0 else (sims>=ev.mean()).mean()
    yrs=pd.Series(ev.index.year,index=ev.index)
    era=ev.groupby(pd.cut(yrs,[2006,2012,2019,2027],labels=['07-12','13-19','20-26']),observed=True).agg(['mean','count',lambda x:(x<0).mean()]).round(2)
    print(f"{g}: event oc {ev.mean():+.2f} vs all days {oc.mean():+.2f}, p(one-sided) {p:.3f}, short-wins {(ev<0).mean()*100:.0f}%, net after 0.15% {abs(ev.mean())-0.15:+.2f}")
    print(era.to_string())
    # last 2 years
    print('  2024-26:',round(ev[ev.index>='2024-01-01'].mean(),2),'n',(ev.index>='2024-01-01').sum())
