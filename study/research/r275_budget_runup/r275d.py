"""r275d: split Agricultural Inputs into fertiliser makers (subsidy-linked) vs agrochemicals; defence PSU vs private; budget day & T+1 excess."""
import sys, numpy as np, pandas as pd, os
os.environ['U500']='/home/claude/md_universe500'
sys.path.insert(0,'/home/claude/market-data/study'); import ni_common as N
from r275_dates import B
P=N.load(); a=P['a']; ret=a.pct_change(fill_method=None); ret=ret.where(ret.abs()<0.4); mk=ret.mean(axis=1); idx=a.index
ex=ret.sub(mk,axis=0)*100
TS=[idx.searchsorted(pd.Timestamp(d)) for d in B if d>='2003']
S={'fert_makers':['COROMANDEL','FACT','PARADEEP','CHAMBLFERT','RCF','GSFC','GNFC','NFL','DEEPAKFERT','MANGCHEFER','ZUARI','KHAITANLTD'],
   'agrochem':['UPL','PIIND','SUMICHEM','BAYERCROP','DHANUKA','SHARDACROP','RALLIS','INSECTICID','BHARATRAS'],
   'defence_psu':['HAL','BEL','BDL','MAZDOCK','GRSE','COCHINSHIP','BEML','MIDHANI'],'defence_pvt':['DATAPATTNS','PARAS','ZENTEC','APOLLO','IDEAFORGE','ASTRAMICRO','SOLARINDS']}
for g,s in S.items():
    s=[x for x in s if x in a.columns]; X=ex[s]
    bd=[X.iloc[i].mean() for i in TS]; t1=[X.iloc[i+1].mean() for i in TS]; n=[X.iloc[i].notna().sum() for i in TS]
    D=pd.DataFrame({'d':[idx[i].date() for i in TS],'n':n,'bd':bd,'t1':t1}).dropna()
    r=D[D.n>=2]
    print(f"{g} ({len(s)} in panel): events n{len(r)} bday {r.bd.mean():+.2f} down {(r.bd<0).sum()}/{len(r)} | T+1 {r.t1.mean():+.2f} | 2018+ bday {r[r.d>=pd.Timestamp('2018-01-01').date()].bd.mean():+.2f}")
print('--- fert_makers windows (group excess, compounded)')
s=[x for x in S['fert_makers'] if x in a.columns]; c=np.log1p((ex[s].mean(axis=1)/100).fillna(0)).cumsum()
for nm,(x,y) in {'T-30..T-1':(-30,-1),'T-10..T-1':(-10,-1),'T-1..T+1 (2 days)':(-1,1),'T+1..T+20':(1,20)}.items():
    v=np.array([(np.exp(c.iloc[i+y]-c.iloc[i+x])-1)*100 for i in TS]); e2=v[[idx[i].year>=2013 for i in TS]]
    print(f"{nm}: mean {v.mean():+.2f} up {(v>0).mean()*100:.0f}% | 2003-12 {v[:len(v)-len(e2)].mean():+.2f} 2013-26 {e2.mean():+.2f}")
from r275_dates import KIND
print('--- fert_makers: interim/July vs Feb, and placebo 250 tdays earlier')
BB=[d for d in B if d>='2003']
for lab,sel in [('feb-full',[k for k,d in zip(TS,BB) if KIND[d]=='feb-full']),('interim/july',[k for k,d in zip(TS,BB) if KIND[d]!='feb-full']),('placebo -250',[k-250 for k in TS if k-250>=30])]:
    for nm,(x,y) in {'T-30..T-1':(-30,-1),'T-1..T+1':(-1,1),'T+1..T+20':(1,20)}.items():
        v=np.array([(np.exp(c.iloc[i+y]-c.iloc[i+x])-1)*100 for i in sel])
        print(f"  {lab:13s} {nm}: n{len(v)} mean {v.mean():+.2f} up {(v>0).mean()*100:.0f}%")
