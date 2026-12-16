"""r275e: per-stock trade for fertiliser makers: buy close T-30, sell close T-1, net 0.25%; absolute and excess; win%, avg win/avg loss; also T-20 entry; per era; chance = same trade on placebo dates (-250)."""
import sys, numpy as np, pandas as pd, os
os.environ['U500']='/home/claude/md_universe500'
sys.path.insert(0,'/home/claude/market-data/study'); import ni_common as N
from r275_dates import B
P=N.load(); a=P['a']; idx=a.index
s=[x for x in ['COROMANDEL','FACT','PARADEEP','CHAMBLFERT','RCF','GSFC','GNFC','NFL','DEEPAKFERT','MANGCHEFER','ZUARI','KHAITANLTD'] if x in a.columns]
TS=[idx.searchsorted(pd.Timestamp(d)) for d in B if d>='2003']
for lab,sel in [('budget',TS),('placebo-250',[i-250 for i in TS if i-250>=40])]:
  for e in [-30,-20]:
    r=[];yrs=[]
    for i in sel:
        v=((a[s].iloc[i-1]/a[s].iloc[i+e]-1)*100-0.25).dropna(); r+=list(v.values); yrs+=[idx[i].year]*len(v)
    r=np.array(r); yrs=np.array(yrs); w=r[r>0]; l=r[r<=0]
    print(f"{lab} T{e}->T-1 n{len(r)} mean {r.mean():+.2f} win {len(w)/len(r)*100:.0f}% avgwin {w.mean():+.2f} avgloss {l.mean():+.2f} ratio {abs(w.mean()/l.mean()):.2f} | 2003-12 {r[yrs<=2012].mean():+.2f} 2013-26 {r[yrs>=2013].mean():+.2f}")
