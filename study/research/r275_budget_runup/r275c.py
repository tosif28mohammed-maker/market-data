"""r275c: budget-day (T-1 close -> T close) excess per stock for fertiliser & defence; scenario by group run-up; chance = 3000 random date sets."""
import sys, numpy as np, pandas as pd, os
os.environ['U500']='/home/claude/md_universe500'
sys.path.insert(0,'/home/claude/market-data/study'); import ni_common as N
from r275_dates import B, KIND
rng=np.random.default_rng(7)
P=N.load(); a=P['a']; ret=a.pct_change(fill_method=None); ret=ret.where(ret.abs()<0.4); mk=ret.mean(axis=1)
info=pd.read_csv('/home/claude/market-data/data/fund/info.csv'); idx=a.index
ex=ret.sub(mk,axis=0)*100
TS=[idx.searchsorted(pd.Timestamp(d)) for d in B if d>='2003']
for g,inds in {'fertiliser':['Agricultural Inputs'],'defence':['Aerospace & Defense'],'EWall':None}.items():
    syms=[s for s in info[info.industry.isin(inds)].symbol if s in a.columns] if inds else list(a.columns)
    X=ex[syms] if inds else (ret*100)
    v=np.concatenate([X.iloc[i].dropna().values for i in TS]); 
    gm=X.mean(axis=1); real=gm.iloc[TS].mean()
    sims=np.array([gm.iloc[rng.choice(np.arange(250,len(gm)),len(TS),replace=False)].mean() for _ in range(3000)])
    print(f"{g}: pooled stock-days n{len(v)} mean {v.mean():+.2f} neg {(v<0).mean()*100:.0f}% | group-day mean {real:+.2f} chance mean {sims.mean():+.2f} p {(sims<=real).mean():.3f} | down years {(gm.iloc[TS]<0).sum()}/{len(TS)}")
    # scenario: group run-up T-30..T-1 above/below median
    c=np.log1p((X.mean(axis=1)/100).fillna(0)).cumsum()
    ru=np.array([(np.exp(c.iloc[i-1]-c.iloc[i-30])-1)*100 for i in TS]); bd=gm.iloc[TS].values
    hi=ru>np.median(ru); print(f"   run-up high half: bday {bd[hi].mean():+.2f} (n{hi.sum()}), low half: {bd[~hi].mean():+.2f}; T+1 next day {gm.iloc[[i+1 for i in TS]].mean():+.2f}")
    # 2018+
    m=[i for i in TS if idx[i].year>=2018]; print(f"   2018-26 bday {gm.iloc[m].mean():+.2f} down {(gm.iloc[m]<0).sum()}/{len(m)}; T+1 {gm.iloc[[i+1 for i in m]].mean():+.2f}")
