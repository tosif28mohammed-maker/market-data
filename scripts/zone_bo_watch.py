"""ZONE_BO forward watch (r200/r202, research paper-watch only, no orders): Nifty/BankNifty 5-min.
Zones from previous day H/L/C (from the 5-min file itself): upper=[min(R1,PDH),max(R1,PDH)], lower=[min(S1,PDL),max(S1,PDL)].
First 5-min close above upper top -> long, stop upper bottom; below lower bottom -> short, stop lower top; exit 15:15 (no target). One per side per day, 9:20-14:30.
Cost 0.01%. Output: data/zone_bo_watch.md (+ csv). Usage: python scripts/zone_bo_watch.py"""
import os,numpy as np,pandas as pd
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
out=[]
for sym in ('NIFTY','BANKNIFTY'):
    f=f'{R}/data/intraday/{sym}_5m.csv'
    if not os.path.exists(f): continue
    z=pd.read_csv(f,parse_dates=['time']).dropna(subset=['close']).drop_duplicates('time').sort_values('time')
    z['d']=z.time.dt.normalize(); z['hm']=z.time.dt.hour*100+z.time.dt.minute; z=z[(z.hm>=915)&(z.hm<1530)]
    dl=z.groupby('d').agg(H=('high','max'),L=('low','min'),C=('close','last'),n=('close','size'))
    pv=(dl.H+dl.L+dl.C)/3; dl['R1']=2*pv-dl.L; dl['S1']=2*pv-dl.H; p=dl.shift(1)
    for d,b in z.groupby('d'):
        if d not in p.index or pd.isna(p.loc[d,'R1']) or p.loc[d,'n']<60 or len(b)<60: continue
        q=p.loc[d]; ut,ub=max(q.R1,q.H),min(q.R1,q.H); lb,lt=min(q.S1,q.L),max(q.S1,q.L)
        H,L,C,HM=b.high.values,b.low.values,b.close.values,b.hm.values; done=set()
        for j in range(len(b)):
            if HM[j]<920 or HM[j]>1430: continue
            for s,cond,stop in ((1,C[j]>ut,ub),(-1,C[j]<lb,lt)):
                if s in done or not cond: continue
                done.add(s); e=C[j]; ex=None; why='15:15'
                for k in range(j+1,len(b)):
                    if (s==1 and L[k]<=stop) or (s==-1 and H[k]>=stop): ex=stop; why='SL'; break
                    if HM[k]>=1515: ex=C[k]; break
                if ex is None: ex=C[-1]; why='open/last'
                out.append(dict(sym=sym,date=str(d.date()),side='Long' if s==1 else 'Short',time=f"{HM[j]//100}:{HM[j]%100:02d}",entry=round(e,2),stop=round(stop,2),exit=round(ex,2),
                                why=why,pts=round(s*(ex-e)-e*0.0001,2),pct=round((s*(ex-e)/e-0.0001)*100,3),R=round((s*(ex-e)-e*0.0001)/abs(e-stop),2)))
X=pd.DataFrame(out); X.to_csv(f'{R}/data/zone_bo_watch.csv',index=False)
L=['# ZONE_BO forward watch (paper-watch, r200/r202) — study only, no orders','',f'Rows: {len(X)}; data: data/intraday/<sym>_5m.csv (Yahoo 5-min).','']
if len(X):
    g=X.groupby('sym').agg(n=('pct','size'),avg_pct=('pct','mean'),avg_R=('R','mean'),win=('pct',lambda x:(x>0).mean()*100),total_pts=('pts','sum')).round(3)
    L+=['```',g.to_string(),'```','','Last 15:','```',X.tail(15).to_string(index=False),'```']
open(f'{R}/data/zone_bo_watch.md','w').write('\n'.join(L)); print('\n'.join(L))
