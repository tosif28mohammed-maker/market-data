# r191 (8 Dec 2026) Gold/Silver ratio 10 din me >=5% gira (silver aage) -> gold/silver aage kya?
# Rule (pehle likha): event = din jab ratio(gold/silver) 10 trading din me <= -5% badla; agle 20 din naya event nahi.
# Outcome: gold & silver 20d / 60d aage return (USD, INR, KWD). Chance = sab din ka avg (usi daur).
# Daur: 2000-14 vs 2015-26. Bant: metal 52w peak se 20%+ neeche (abhi jaisa) ya nahi.
import pandas as pd, numpy as np
from scipy import stats
G='data/global/'
def s(f): d=pd.read_csv(G+f+'.csv',parse_dates=['date'],index_col='date')['close']; return d[~d.index.duplicated()]
g,sv=s('CMD_GOLD'),s('CMD_SILVER'); inr,kwd=s('FX_USDINR'),s('FX_USDKWD')
df=pd.concat({'g':g,'s':sv,'inr':inr,'kwd':kwd},axis=1).sort_index().ffill().dropna(subset=['g','s'])
df=df[(df.g>0)&(df.s>0)]
r=df.g/df.s; ch=r/r.shift(10)-1
raw=ch<=-0.05
ev=[];last=None
for d in df.index[raw.fillna(False).values]:
    if last is None or df.index.get_loc(d)-df.index.get_loc(last)>=20: ev.append(d); last=d
out=[]
for cur in ['USD','INR','KWD']:
  for m in ['g','s']:
    p=df[m]*(1 if cur=='USD' else df['inr' if cur=='INR' else 'kwd'])
    p=p.dropna()
    for h in [20,60]:
      fw=(p.shift(-h)/p-1)*100
      dd=p/p.rolling(252,min_periods=100).max()-1
      for era,(a,b) in {'2000-14':('2000','2014'),'2015-26':('2015','2026')}.items():
        base=fw[a:b].dropna(); e=[x for x in ev if a<=str(x.year)<=b and x in fw.index and not np.isnan(fw[x])]
        v=fw[e]; 
        if len(v)<3: continue
        t,pv=stats.ttest_1samp(v,base.mean())
        deep=[x for x in e if dd.get(x,0)<=-0.2]
        out.append(dict(cur=cur,metal='GOLD' if m=='g' else 'SILVER',h=h,era=era,n=len(v),avg=round(v.mean(),2),chance=round(base.mean(),2),up=round((v>0).mean()*100),p=round(pv,2),
          n_deep=len(deep),avg_deep=round(fw[deep].mean(),2) if deep else None))
o=pd.DataFrame(out); print(o.to_string()); o.to_csv('study/research/r191_ratio_drop/result.csv',index=False)
print('last events',[str(x.date()) for x in ev[-6:]], 'ratio now',round(r.iloc[-1],1),'10d ch',round(ch.iloc[-1]*100,1),'min 10d ch last 8d',round(ch.iloc[-8:].min()*100,1))
