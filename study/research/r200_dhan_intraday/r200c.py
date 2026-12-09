"""r200c: DHAN-06 breakout (15:15 exit) in points + controls: PDH/PDL-only breakout, R1/S1-only breakout, random-time same direction."""
import numpy as np,pandas as pd
R='/home/claude/market-data'
n=pd.read_csv(f'{R}/data/intraday_long/NIFTY50_1min_2015_2026.csv.gz',parse_dates=['date']).rename(columns={'date':'time'})
n['d']=n.time.dt.normalize(); n['hm']=n.time.dt.hour*100+n.time.dt.minute; n=n[(n.hm>=915)&(n.hm<1530)]
dly=n.groupby('d').agg(H=('high','max'),L=('low','min'),C=('close','last')); pv=(dly.H+dly.L+dly.C)/3; dly['R1']=2*pv-dly.L; dly['S1']=2*pv-dly.H; prev=dly.shift(1)
COST=2.0; rng=np.random.default_rng(3); rows=[]
def walk(s,e,stop,H,L,C,HM,j0):
    for k in range(j0,len(H)):
        if (s==1 and L[k]<=stop) or (s==-1 and H[k]>=stop): return s*(stop-e)-COST
        if HM[k]>=1515: return s*(C[k]-e)-COST
    return s*(C[-1]-e)-COST
for d,z in n.groupby('d'):
    if d not in prev.index or pd.isna(prev.loc[d,'R1']) or len(z)<300: continue
    p=prev.loc[d]; H,L,C,HM=z.high.values,z.low.values,z.close.values,z.hm.values; M=z.time.dt.minute.values
    defs={'zone':(max(p.R1,p.H),min(p.R1,p.H),min(p.S1,p.L),max(p.S1,p.L)),'PDH/PDL':(p.H,p.H-(p.H-p.L)*0.1,p.L,p.L+(p.H-p.L)*0.1),'R1/S1':(p.R1,p.R1-(p.R1-p.S1)*0.05,p.S1,p.S1+(p.R1-p.S1)*0.05)}
    for nm,(ut,ub,lb,lt) in defs.items():
        done=set()
        for j in range(len(z)):
            if M[j]%5!=4 or HM[j]<919 or HM[j]>1430: continue
            c=C[j]
            for s,cond,stop in ((1,c>ut,ub),(-1,c<lb,lt)):
                if s in done or not cond: continue
                done.add(s); r=walk(s,c,stop,H,L,C,HM,j+1); risk=abs(c-stop)
                rows.append(dict(d=d,kind=nm,s=s,pts=r,risk=risk,R=r/risk if risk>0 else np.nan,hm=HM[j]))
                if nm=='zone':   # random-time placebo same side same risk
                    q=rng.integers(0,len(z)-60); q=q if 919<=HM[q]<=1430 else j
                    rows.append(dict(d=d,kind='random same side',s=s,pts=walk(s,C[q],C[q]-s*risk,H,L,C,HM,q+1),risk=risk,R=np.nan,hm=HM[q]))
X=pd.DataFrame(rows); X['era']=pd.cut(X.d.dt.year,[2014,2018,2021,2024,2027],labels=['15-18','19-21','22-24','25-26'])
pd.set_option('display.width',200)
g=X.groupby(['kind','era'],observed=True).agg(n=('pts','size'),pts=('pts','mean'),win=('pts',lambda x:(x>0).mean()*100),risk=('risk','median')).round(2).unstack()
print(g.to_string())
a=X.groupby('kind').agg(n=('pts','size'),pts=('pts','mean'),win=('pts',lambda x:(x>0).mean()*100),avgwin=('pts',lambda x:x[x>0].mean()),avgloss=('pts',lambda x:x[x<=0].mean()),R=('R','mean')).round(2)
a['ratio']=(a.avgwin/-a.avgloss).round(2); a['t']=X.groupby('kind').pts.apply(lambda x:x.mean()/x.std()*np.sqrt(len(x))).round(2); print(a.to_string())
print(X[X.kind=='zone'].groupby(['s','era'],observed=True).pts.mean().round(1).unstack().to_string())
X.to_csv(f'{R}/study/research/r200_dhan_intraday/r200c_trades.csv',index=False)
