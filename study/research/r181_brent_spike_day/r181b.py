# r181b: (1) d0 reaction split into opening gap vs open->close (is there anything left to trade after 9:15?)
# (2) can we know BEFORE that Brent will reverse? predictors known at d0 close.
import pandas as pd, numpy as np
U='/home/claude/u500/u1000/daily/'; R='/home/claude/market-data/data/'
E=pd.read_csv('events.csv',parse_dates=['brent_date','d0'])
def raw(s):
    d=pd.read_csv(U+s+'.csv.gz',index_col='date',parse_dates=True); return d[~d.index.duplicated()].sort_index()
n=pd.read_csv(R+'NIFTY.csv',index_col='date',parse_dates=True); n=n[~n.index.duplicated()].sort_index()
G={'OMC':['BPCL','IOC','HINDPETRO'],'UPSTREAM':['ONGC','OIL'],'PAINTS':['ASIANPAINT','BERGEPAINT'],'AVIATION':['INDIGO']}
D={s:raw(s) for v in G.values() for s in v}
for g,v in G.items():
    gap=[];oc=[]
    for d in E.d0:
        if d not in n.index: gap.append(np.nan); oc.append(np.nan); continue
        i=n.index.get_loc(d); pv=n.index[i-1]
        ng=n.open.iloc[i]/n.close.iloc[i-1]-1; noc=n.close.iloc[i]/n.open.iloc[i]-1
        gg=[];oo=[]
        for s in v:
            x=D[s]
            if d in x.index and pv in x.index and x.close.loc[pv]>0 and x.open.loc[d]>0:
                f=x.adj.loc[pv]/x.close.loc[pv] if x.close.loc[pv]>0 else 1
                gg.append(x.open.loc[d]/x.close.loc[pv]-1); oo.append(x.close.loc[d]/x.open.loc[d]-1)
        gap.append((np.mean(gg)-ng)*100 if gg else np.nan); oc.append((np.mean(oo)-noc)*100 if oo else np.nan)
    gap=pd.Series(gap);oc=pd.Series(oc); m=gap.abs()<15
    print(f"{g}: d0 gap {gap[m].mean():+.2f}  open->close {oc[m].mean():+.2f} (win {(oc[m]>0).mean()*100:.0f}%, n{m.sum()})")
    E[g+'_oc']=oc
# reversal predictors
E['rev']=E.brent_next5<-2
b=pd.read_csv(R+'global/CMD_BRENT.csv',index_col='date',parse_dates=True).close
E['prev20up']=E.brent_prev20>0; E['big']=E.brent_ret>=5
E['b_dist200']=[ (b.loc[:t].iloc[-1]/b.loc[:t].iloc[-200:].mean()-1)*100 for t in E.brent_date]
E['far']=E.b_dist200>15
print('base reverse rate',round(E.rev.mean()*100))
for c in ['prev20up','big','nifty_200','far']:
    print(c, E.groupby(c).rev.agg(['mean','count']).round(2).to_dict())
# OMC 5d by far-from-200
print(E.groupby('far')[['OMC_5','OMC_10','AVIATION_10','PAINTS_5','UPSTREAM_5']].mean().round(2))
E.to_csv('events_b.csv',index=False)
