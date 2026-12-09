"""r200d: zone breakout (R1+PDH / S1+PDL) and Camarilla H4/L4 breakout, 15:15 exit, on BANKNIFTY and FINNIFTY 1-min (cross-index check). Cost = 0.01% of price."""
import numpy as np,pandas as pd,sys
R='/home/claude/market-data'
for f in ('BANKNIFTY_1min_2015_2026.csv.gz','FINNIFTY_1min_2015_2026.csv.gz','NIFTY50_1min_2015_2026.csv.gz'):
    n=pd.read_csv(f'{R}/data/intraday_long/{f}',parse_dates=['date']).rename(columns={'date':'time'})
    n['d']=n.time.dt.normalize(); n['hm']=n.time.dt.hour*100+n.time.dt.minute; n=n[(n.hm>=915)&(n.hm<1530)]
    dl=n.groupby('d').agg(H=('high','max'),L=('low','min'),C=('close','last'),O=('open','first')); p=dl.shift(1); rg=p.H-p.L; pv=(p.H+p.L+p.C)/3
    dl['R1']=2*pv-p.L; dl['S1']=2*pv-p.H; dl['H3']=p.C+1.1*rg/4; dl['H4']=p.C+1.1*rg/2; dl['L3']=p.C-1.1*rg/4; dl['L4']=p.C-1.1*rg/2; dl['PH']=p.H; dl['PL']=p.L
    rows=[]
    for d,z in n.groupby('d'):
        q=dl.loc[d]
        if pd.isna(q.H3) or len(z)<300: continue
        H,L,C,HM,M=z.high.values,z.low.values,z.close.values,z.hm.values,z.time.dt.minute.values; cost=C[0]*0.0001
        defs={'zone':(max(q.R1,q.PH),min(q.R1,q.PH),min(q.S1,q.PL),max(q.S1,q.PL))}
        if q.L3<q.O<q.H3: defs['camarilla']=(q.H4,q.H3,q.L4,q.L3)
        for nm,(ut,ub,lb,lt) in defs.items():
            done=set()
            for j in range(len(z)):
                if M[j]%5!=4 or HM[j]<919 or HM[j]>1430: continue
                c=C[j]
                for s,cond,stop in ((1,c>ut,ub),(-1,c<lb,lt)):
                    if s in done or not cond: continue
                    done.add(s); res=None
                    for k in range(j+1,len(z)):
                        if (s==1 and L[k]<=stop) or (s==-1 and H[k]>=stop): res=s*(stop-c); break
                        if HM[k]>=1515: res=s*(C[k]-c); break
                    if res is None: res=s*(C[-1]-c)
                    res-=cost; rows.append(dict(d=d,kind=nm,pct=res/c*100,R=res/abs(c-stop) if c!=stop else np.nan))
    X=pd.DataFrame(rows); X['era']=pd.cut(X.d.dt.year,[2014,2018,2021,2024,2027],labels=['15-18','19-21','22-24','25-26'])
    g=X.groupby('kind').agg(n=('pct','size'),avg_pct=('pct','mean'),avgR=('R','mean'),win=('pct',lambda x:(x>0).mean()*100),t=('pct',lambda x:x.mean()/x.std()*np.sqrt(len(x)))).round(3)
    print(f, X.d.min().date(), X.d.max().date()); print(g.to_string()); print(X.groupby(['kind','era'],observed=True).pct.mean().round(3).unstack().to_string())
