"""r200e: coin-flip control for zone breakout (Nifty): same signal time & same stop distance, random direction (no lookahead). Also opposite direction."""
import numpy as np,pandas as pd
R='/home/claude/market-data'
n=pd.read_csv(f'{R}/data/intraday_long/NIFTY50_1min_2015_2026.csv.gz',parse_dates=['date']).rename(columns={'date':'time'})
n['d']=n.time.dt.normalize(); n['hm']=n.time.dt.hour*100+n.time.dt.minute; n=n[(n.hm>=915)&(n.hm<1530)]
dl=n.groupby('d').agg(H=('high','max'),L=('low','min'),C=('close','last')); p=dl.shift(1); pv=(p.H+p.L+p.C)/3; dl['R1']=2*pv-p.L; dl['S1']=2*pv-p.H; dl['PH']=p.H; dl['PL']=p.L
rng=np.random.default_rng(11); rows=[]
def walk(s,e,risk,H,L,C,HM,j0):
    stop=e-s*risk
    for k in range(j0,len(H)):
        if (s==1 and L[k]<=stop) or (s==-1 and H[k]>=stop): return -risk-2
        if HM[k]>=1515: return s*(C[k]-e)-2
    return s*(C[-1]-e)-2
for d,z in n.groupby('d'):
    q=dl.loc[d]
    if pd.isna(q.R1) or len(z)<300: continue
    H,L,C,HM,M=z.high.values,z.low.values,z.close.values,z.hm.values,z.time.dt.minute.values
    ut,ub,lb,lt=max(q.R1,q.PH),min(q.R1,q.PH),min(q.S1,q.PL),max(q.S1,q.PL); done=set()
    for j in range(len(z)):
        if M[j]%5!=4 or HM[j]<919 or HM[j]>1430: continue
        c=C[j]
        for s,cond,stop in ((1,c>ut,ub),(-1,c<lb,lt)):
            if s in done or not cond: continue
            done.add(s); risk=abs(c-stop)
            rows.append(dict(d=d,rule=walk(s,c,risk,H,L,C,HM,j+1),opp=walk(-s,c,risk,H,L,C,HM,j+1),coin=walk(rng.choice([1,-1]),c,risk,H,L,C,HM,j+1)))
X=pd.DataFrame(rows)
for c in ('rule','opp','coin'): x=X[c]; print(c,len(x),round(x.mean(),2),'t',round(x.mean()/x.std()*np.sqrt(len(x)),2),'win',round((x>0).mean()*100,1))
