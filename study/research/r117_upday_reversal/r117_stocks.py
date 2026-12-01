"""r117 stock level (rule before results): liquid u1000+u2000 (no liquidity D), 2003-2026.
day0: stock return >= +5% AND excess vs EW market >= +4%; day1 scenario: DOWN (<=-2.5%), FLAT, UP (>=+2.5%).
Outcome: excess vs EW market from day1 close +5/+20/+60 days; cost 0.25% round trip noted (not deducted from excess).
One event per stock per 20 days. Splits: stock above own 200DMA; market (EW) prior 20d; eras; chance = all stock-days."""
import sys; sys.path.insert(0,'study')
import numpy as np, pandas as pd
from ni_common import load, fwd, ERAS
P=load(); a=P['a']
out,mkt=fwd(P,(5,20,60))
r=a.pct_change(fill_method=None)*100; r=r.where(r.abs()<40)
ex=r.sub(mkt*100,axis=0)
r1=r.shift(-1)
d0=(r>=5)&(ex>=4)
dma=a.rolling(200).mean(); above=(a>dma)
mk=(1+mkt.fillna(0)).cumprod(); mp20=(mk/mk.shift(20)-1)*100
rows=[]
for s in a.columns:
    idx=np.where(d0[s].values)[0]; last=-99
    for i in idx:
        if i-last<20 or i+1>=len(a): continue
        last=i; t1=a.index[i+1]; v=r1[s].iloc[i]
        if np.isnan(v): continue
        rows.append((s,a.index[i],v,above[s].iloc[i],mp20.iloc[i],*[out[h][1][s].iloc[i+1] for h in (5,20,60)]))
E=pd.DataFrame(rows,columns=['sym','d0','d1r','above200','mkt_p20','x5','x20','x60'])
E=E[E.d0>='2003-01-01']
E['sc']=np.where(E.d1r<=-2.5,'DOWN',np.where(E.d1r>=2.5,'UP','FLAT'))
base={h:out[h][1].loc['2003':].stack().mean() for h in (5,20,60)}
print('events',len(E),'base excess',{h:round(v,3) for h,v in base.items()})
def summ(g):
    return pd.Series({'n':len(g),**{f'x{h}':g[f'x{h}'].mean() for h in (5,20,60)},**{f'med{h}':g[f'x{h}'].median() for h in (20,)},'hit20':(g.x20>0).mean()*100})
print(E.groupby('sc').apply(summ).round(2).to_string())
for nm,st,en in ERAS:
    g=E[(E.d0>=st)&(E.d0<=en)]
    print(nm); print(g.groupby('sc').apply(summ).round(2).to_string())
print('by above200'); print(E.groupby(['above200','sc']).apply(summ).round(2).to_string())
E['mreg']=pd.cut(E.mkt_p20,[-99,-5,5,99],labels=['mkt_fell','mkt_normal','mkt_rallied'])
print('by market prior 20d'); print(E.groupby(['mreg','sc']).apply(summ).round(2).to_string())
# chance: shuffle DOWN-vs-FLAT labels
D=E[E.sc!='UP']; obs=D[D.sc=='DOWN'].x20.mean()-D[D.sc=='FLAT'].x20.mean(); rng=np.random.default_rng(1)
lab=(D.sc=='DOWN').values; x=D.x20.values; m=~np.isnan(x); lab,x=lab[m],x[m]
sims=[]
for _ in range(2000):
    p=rng.permutation(lab); sims.append(x[p].mean()-x[~p].mean())
print('DOWN-FLAT x20 diff',round(obs,2),'p_two', round((np.abs(sims)>=abs(obs)).mean(),3))
E.to_csv('study/research/r117_upday_reversal/stock_events.csv.gz',index=False)
