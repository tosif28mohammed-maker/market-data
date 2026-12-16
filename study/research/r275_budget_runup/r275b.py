"""r275b: deeper look — Feb-full vs interim/July budgets (seasonal control), per-year fertiliser/FMCG/railways,
entry-timing grid (T-40/-30/-20/-15/-10 -> T-1), pooled per-stock trade with 0.25% cost, placebo = same windows 1 year earlier date-shift (-250 tdays)."""
import sys, numpy as np, pandas as pd, os
os.environ['U500']='/home/claude/md_universe500'
sys.path.insert(0,'/home/claude/market-data/study'); import ni_common as N
from r275_dates import B, KIND
P=N.load(); a=P['a']; ret=a.pct_change(fill_method=None); ret=ret.where(ret.abs()<0.4); mk=ret.mean(axis=1)
info=pd.read_csv('/home/claude/market-data/data/fund/info.csv'); idx=a.index
G={'fertiliser':['Agricultural Inputs'],'fmcg':['Packaged Foods','Household & Personal Products','Confectioners','Tobacco'],
   'railways_logistics':['Railroads','Integrated Freight & Logistics'],'defence':['Aerospace & Defense'],'auto':['Auto Manufacturers','Auto Parts']}
TS=[(d,idx.searchsorted(pd.Timestamp(d))) for d in B if d>='2003']
cm=np.log1p(mk.fillna(0)).cumsum()
for g,inds in G.items():
    syms=[s for s in info[info.industry.isin(inds)].symbol if s in a.columns]
    c=np.log1p((ret[syms].mean(axis=1)-mk).fillna(0)).cumsum()
    def W(i,x,y): return (np.exp(c.iloc[i+y]-c.iloc[i+x])-1)*100 if i+y<len(c) and i+x>=0 else np.nan
    rows=[dict(budget=d,kind=KIND[d],n=int(ret[syms].iloc[i].notna().sum()),runup=W(i,-30,-1),r20=W(i,-20,-1),bday=W(i,-1,0),fade20=W(i,0,20),
               plc_runup=W(i-250,-30,-1),plc_bday=W(i-250,-1,0),plc_fade=W(i-250,0,20)) for d,i in TS]
    D=pd.DataFrame(rows)
    print(f'\n##### {g} ({len(syms)} stocks today)'); print(D.round(2).to_string())
    print(D.groupby('kind')[['runup','r20','bday','fade20']].agg(['mean','count']).round(2).to_string())
    print('placebo (same windows 250 tdays earlier):',D[['plc_runup','plc_bday','plc_fade']].mean().round(2).to_dict(),' real:',D[['runup','bday','fade20']].mean().round(2).to_dict())
    # entry grid, pooled per stock, net of 0.25% cost, excess vs EW
    for e in [-40,-30,-20,-15,-10]:
        xs=[]
        for d,i in TS:
            if i+e<0: continue
            r=(a[syms].iloc[i-1]/a[syms].iloc[i+e]-1)*100-(np.exp(cm.iloc[i-1]-cm.iloc[i+e])-1)*100
            xs+=list(r.dropna().values-0.25)
        xs=np.array(xs); print(f'  entry T{e}->T-1 pooled n{len(xs)} net excess mean {xs.mean():+.2f} med {np.median(xs):+.2f} win {(xs>0).mean()*100:.0f}%')
