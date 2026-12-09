"""r213: paper EQ_DIP exit test. Rule: close/EMA20-1 crosses below its own expanding 10% quantile (point-in-time, min 120 obs, from 2006) -> buy next open;
base exit: SL close-1.5ATR (daily low), target EMA20 of signal day (daily high), max 20 days. Universe: the Nifty-50 paper stocks (data/*.csv names) from u500 adj OHLC.
Variants: SL 1.5/3 ATR/none; target EMA20 / exit first close>=EMA20 (moving) / +5% / none(20d); max 10/40 days. Cost 0.25%. Excess vs EW of same stocks."""
import os,sys,numpy as np,pandas as pd
R='/home/claude/market-data'; sys.path.insert(0,R+'/study'); from ni_common import load
P=load()
names=[f[:-4] for f in os.listdir(R+'/data') if f.endswith('.csv') and f[:-4].isupper() and f[:-4] not in ('NIFTY','BANKNIFTY','INDIAVIX')]
names=[s for s in names if s in P['a'].columns]; print('stocks',len(names))
a=P['a'][names]; o=P['o'][names]; h=P['h'][names]; l=P['l'][names]
rows=[]
V={'base (1.5ATR, tgt EMA20 sig-day, 20d)':dict(),'3ATR':dict(k=3),'no stop':dict(k=None),'exit close>=EMA20 (moving)':dict(tg='move'),
   'tgt +5%':dict(tg='p5'),'no tgt 20d':dict(tg=None),'max 10d':dict(md=10),'max 40d':dict(md=40),'3ATR + close>=EMA20 moving, 40d':dict(k=3,tg='move',md=40)}
for s in names:
    c=a[s].dropna()
    if len(c)<400: continue
    O,H,L=o[s].reindex(c.index).values,h[s].reindex(c.index).values,l[s].reindex(c.index).values; C=c.values
    ema=c.ewm(span=20,adjust=False).mean().values; dist=C/ema-1
    tr=np.maximum.reduce([H-L,np.abs(H-np.r_[np.nan,C[:-1]]),np.abs(L-np.r_[np.nan,C[:-1]])]); atr=pd.Series(tr).rolling(14).mean().values
    thr=pd.Series(dist,index=c.index).where(c.index>='2006-01-01').expanding(min_periods=120).quantile(0.10).values
    for name,kw in V.items():
        busy=-1
        for i in range(1,len(C)-1):
            if i<=busy or np.isnan(thr[i]) or not(dist[i]<=thr[i] and dist[i-1]>thr[i]) or np.isnan(atr[i]): continue
            e=O[i+1]; k=kw.get('k',1.5); stop=C[i]-k*atr[i] if k else -1e18; tg=kw.get('tg','sig'); md=kw.get('md',20)
            tp={'sig':ema[i],'p5':e*1.05}.get(tg) if tg in ('sig','p5') else None; ex=None
            for j in range(i+1,min(i+1+md,len(C))):
                if L[j]<=stop: px=min(stop,O[j]); ex=(px/e-1,j); break
                if tp and H[j]>=tp and tp>e: px=max(tp,O[j]); ex=(px/e-1,j); break
                if tg=='move' and C[j]>=ema[j]: ex=(C[j]/e-1,j); break
            if ex is None: j=min(i+md,len(C)-1); ex=(C[j]/e-1,j)
            rows.append(dict(s=s,v=name,d=c.index[i],ret=ex[0]*100-0.25,days=ex[1]-i)); busy=ex[1]
D=pd.DataFrame(rows); D['era']=pd.cut(D.d.dt.year,[2005,2012,2020,2027],labels=['2006-12','2013-20','2021-26'])
def st(g):
    x=g.ret; w=x[x>0]; L_=x[x<=0]; return pd.Series(dict(n=len(x),avg=x.mean(),win=(x>0).mean()*100,ratio=w.mean()/-L_.mean(),days=g.days.mean()))
pd.set_option('display.width',220)
print(D.groupby('v').apply(st).round(2).to_string())
print(D.groupby(['v','era'],observed=True).ret.mean().round(2).unstack().to_string())
D.to_csv(f'{R}/study/research/r213_eqdip_exits/r213_trades.csv',index=False)
