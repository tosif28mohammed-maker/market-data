"""r202: Camarilla pivots on Nifty 5-min (Kaggle 1-min 2015-May 2026). Prev day H,L,C: H3=C+1.1(H-L)/4, H4=C+1.1(H-L)/2, L3, L4.
Only days opening between L3 and H3. Reversal: high>H3 then 5m close<H3 (high not >H4) -> short, stop H4, target L3 / 2R / 15:15. Mirror at L3.
Breakout: 5m close>H4 -> long, stop H3, target 2R / 15:15. Mirror. 9:20-14:30, one per type-side per day. Cost 2 pts."""
import numpy as np,pandas as pd
R='/home/claude/market-data'
n=pd.read_csv(f'{R}/data/intraday_long/NIFTY50_1min_2015_2026.csv.gz',parse_dates=['date']).rename(columns={'date':'time'})
n['d']=n.time.dt.normalize(); n['hm']=n.time.dt.hour*100+n.time.dt.minute; n=n[(n.hm>=915)&(n.hm<1530)]
dl=n.groupby('d').agg(H=('high','max'),L=('low','min'),C=('close','last'),O=('open','first')); p=dl.shift(1); rg=p.H-p.L
dl['H3']=p.C+1.1*rg/4; dl['H4']=p.C+1.1*rg/2; dl['L3']=p.C-1.1*rg/4; dl['L4']=p.C-1.1*rg/2
COST=2.0; rows=[]
def walk(s,e,stop,tp,H,L,C,HM,j0):
    for k in range(j0,len(H)):
        if (s==1 and L[k]<=stop) or (s==-1 and H[k]>=stop): return s*(stop-e)-COST
        if tp is not None and ((s==1 and H[k]>=tp) or (s==-1 and L[k]<=tp)): return abs(tp-e)-COST
        if HM[k]>=1515: return s*(C[k]-e)-COST
    return s*(C[-1]-e)-COST
for d,z in n.groupby('d'):
    q=dl.loc[d]
    if pd.isna(q.H3) or len(z)<300 or not (q.L3<q.O<q.H3): continue
    H,L,C,HM,M=z.high.values,z.low.values,z.close.values,z.hm.values,z.time.dt.minute.values
    done=set(); mx=-1e9; mn=1e9
    for j in range(len(z)):
        mx=max(mx,H[j]); mn=min(mn,L[j])
        if M[j]%5!=4 or HM[j]<919 or HM[j]>1430: continue
        c=C[j]
        sig=[]
        if 'rs' not in done and mx>q.H3 and mx<q.H4 and c<q.H3: sig.append(('reversal',-1,q.H4,q.L3,'rs'))
        if 'rl' not in done and mn<q.L3 and mn>q.L4 and c>q.L3: sig.append(('reversal',1,q.L4,q.H3,'rl'))
        if 'bl' not in done and c>q.H4: sig.append(('breakout',1,q.H3,None,'bl'))
        if 'bs' not in done and c<q.L4: sig.append(('breakout',-1,q.L3,None,'bs'))
        for typ,s,stop,lvl,key in sig:
            done.add(key); risk=abs(c-stop)
            if risk<=0: continue
            for ex,tp in (('2R',c+s*2*risk),('level',lvl),('15:15',None)):
                if ex=='level' and lvl is None: continue
                r=walk(s,c,stop,tp,H,L,C,HM,j+1); rows.append(dict(d=d,typ=typ,s=s,ex=ex,pts=r,R=r/risk,risk=risk))
X=pd.DataFrame(rows); X['era']=pd.cut(X.d.dt.year,[2014,2018,2021,2024,2027],labels=['15-18','19-21','22-24','25-26'])
g=X.groupby(['typ','ex']).agg(n=('R','size'),avgR=('R','mean'),pts=('pts','mean'),win=('R',lambda x:(x>0).mean()*100),avgwin=('pts',lambda x:x[x>0].mean()),avgloss=('pts',lambda x:x[x<=0].mean())).round(3)
g['ratio']=(g.avgwin/-g.avgloss).round(2); g['t']=X.groupby(['typ','ex']).pts.apply(lambda x:x.mean()/x.std()*np.sqrt(len(x))).round(2)
pd.set_option('display.width',200); print(g.to_string()); print(X.groupby(['typ','ex','era'],observed=True).pts.mean().round(2).unstack().to_string())
X.to_csv(f'{R}/study/research/r202_camarilla/r202_trades.csv',index=False)
