import numpy as np,pandas as pd
src=open('/home/claude/market-data/study/research/r210_gapbounce/r210.py').read().split("print('5m candidates'")[0]
exec(src)
def sim(e,stop,tp,H,L,C,be=None):
    for h,l,c in zip(H,L,C):
        if l<=stop: return (stop/e-1)*100-COST
    return (C[-1]/e-1)*100-COST
import os
# need first bar too: reload quickly from gapday
res=[]
for fn in sorted(f for f in os.listdir(GD) if f.endswith('.csv.gz')):
    d=pd.Timestamp(fn[:10]); X=pd.read_csv(f'{GD}/{fn}',parse_dates=['time']); c=[]
    for s,z in X.groupby('symbol'):
        if s in AV or s not in GU.index: continue
        z=z.sort_values('time'); z=z[z.time.dt.strftime('%H:%M')<='15:15'].reset_index(drop=True)
        if len(z)<60 or z.time.iloc[0].strftime('%H:%M')!='09:15': continue
        g=z.open.iloc[0]/z.prev_close.iloc[0]-1
        if -0.08<=g<=-0.02: c.append((g,s,z))
    c.sort(key=lambda x:x[0])
    for g,s,z in c[:5]:
        e=z.open.iloc[0]; r=sim(e,e*0.98,None,z.high.values,z.low.values,z.close.values)
        r5=(z.close.iloc[0]/e-1)*100
        res.append(dict(d=d,liq=GU.loc[s,'liq'],r=r,first5=r5))
R_=pd.DataFrame(res); print('5m open entry stop2 15:15: n',len(R_),'avg',R_.r.mean().round(2),'win',(R_.r>0).mean().round(2),'| first 5-min move avg',R_.first5.mean().round(2))
print(R_.groupby('liq')[['r','first5']].mean().round(2)); print(R_.groupby(R_.d<'2026-10-29')[['r']].mean().round(2))
