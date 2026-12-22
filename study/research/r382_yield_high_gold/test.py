"""r382 (22 Dec 2026) RULE WRITTEN BEFORE RESULTS.
Event: metal (GOLD / SILVER, USD) closes down 3 days in a row AND US 10y close = highest of last 60 trading days
(also gives 'first close >= 5%' style yield-breakout). One event per 10 trading days (de-cluster).
Outcome: forward 5d and 20d return of the metal; compare with chance = mean of all days in same era.
Eras: 2000-14 discovery, 2015-26 holdout. Also INR (x USDINR) and KWD (x USDKWD). p = share of 2000 random same-size samples >= event mean.
Also split: dollar index 20d change up vs down at event.
"""
import pandas as pd, numpy as np
R='/home/claude/market-data'
def g(f): return pd.read_csv(f'{R}/data/global/{f}.csv',parse_dates=['date']).set_index('date').close
G,S,I,K,D,Y=[g(x) for x in ['CMD_GOLD','CMD_SILVER','FX_USDINR','FX_USDKWD','FX_DOLLAR_INDEX','US_10Y']]
rng=np.random.default_rng(1)
out=[]
for nm,M in [('GOLD',G),('SILVER',S)]:
    for cur,fx in [('USD',None),('INR',I),('KWD',K)]:
        px=M if fx is None else (M*fx.reindex(M.index).ffill()).dropna()
        df=pd.DataFrame({'p':px}).join(Y.rename('y'),how='left').join(D.rename('d'),how='left').ffill().dropna()
        df=df[df.index>='2000-09-01']
        dn=(df.p.diff()<0)
        ev=dn&dn.shift(1)&dn.shift(2)&(df.y>=df.y.rolling(60).max())
        idx=[];last=-99
        for i,v in enumerate(ev.values):
            if v and i-last>=10: idx.append(i); last=i
        for h in (5,20):
            f=(df.p.shift(-h)/df.p-1)*100
            for era,a,b in [('2000-14','2000','2014'),('2015-26','2015','2026')]:
                sub=f[a:b].dropna(); e=f.iloc[idx][a:b].dropna()
                if len(e)==0: continue
                sims=np.array([rng.choice(sub.values,len(e)).mean() for _ in range(2000)])
                du=(df.d.pct_change(20).iloc[idx][a:b]>0).reindex(e.index)
                out.append(dict(metal=nm,cur=cur,h=h,era=era,n=len(e),ev=round(e.mean(),2),chance=round(sub.mean(),2),
                    up=round((e>0).mean()*100),p=round((sims>=e.mean()).mean(),3),
                    dxyup=f"{round(e[du].mean(),2)} n{int(du.sum())}",dxydn=f"{round(e[~du].mean(),2)} n{int((~du).sum())}"))
        if cur=='USD': print(nm,'last events:',[df.index[i].date().isoformat() for i in idx[-5:]])
r=pd.DataFrame(out); r.to_csv(f'{R}/study/research/r382_yield_high_gold/result.csv',index=False)
print(r.to_string(index=False))
