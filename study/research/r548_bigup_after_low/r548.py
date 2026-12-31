"""r548 (31 Dec 2026): BIG UP-DAY right after a fresh 20-day closing low, inside a deep drawdown.
RULE WRITTEN BEFORE RESULTS:
 event SILVER: day return >= +5% AND one of the previous 3 closes was a 20-day closing low AND close >= 30% below 252d high.
 event GOLD:   day return >= +1.5% AND same 20d-low condition AND close >= 15% below 252d high.
 dedup: next event only after 10 trading days.
 outcome: forward 5/20/60-day return from event close. chance = all days meeting the same drawdown condition.
 p = share of 5000 random same-size draws from chance pool whose mean >= event mean.
 eras 2000-14 vs 2015-26; USD, INR (x FX_USDINR), KWD (x FX_USDKWD, 2003-12+). Live check on last bar.
"""
import numpy as np, pandas as pd
R='/home/claude/market-data'
def g(f):
    s=pd.read_csv(f'{R}/data/global/{f}.csv',parse_dates=['date']).set_index('date').close
    s=s[~s.index.duplicated()].dropna(); return s[s>0]
G,S,I,K=g('CMD_GOLD'),g('CMD_SILVER'),g('FX_USDINR'),g('FX_USDKWD')
rng=np.random.default_rng(548)
def run(s,up,dd,lab):
    r=s.pct_change(); low20=s.rolling(20).min(); islow=(s<=low20)
    near=islow.shift(1).rolling(3).max().fillna(0).astype(bool)
    hi=s.rolling(252).max(); deep=s<=hi*(1-dd)
    ev_raw=(r>=up)&near&deep
    ev=[];last=-99
    for i,(d,v) in enumerate(ev_raw.items()):
        if v and i-last>10: ev.append(d); last=i
    out=[]
    for era,(a,b) in {'2000-14':('2000','2014'),'2015-26':('2015','2026')}.items():
        for h in (5,20,60):
            f=(s.shift(-h)/s-1)*100
            pool=f[deep&f.notna()].loc[a:b]
            e=f.reindex([d for d in ev if a<=str(d.year)<=b]).dropna()
            if len(e)==0: out.append((lab,era,h,0,np.nan,round(pool.mean(),2),np.nan,np.nan));continue
            sims=np.array([rng.choice(pool.values,len(e)).mean() for _ in range(5000)])
            out.append((lab,era,h,len(e),round(e.mean(),2),round(pool.mean(),2),round((e>0).mean()*100),round((sims>=e.mean()).mean(),3)))
    live=bool(ev_raw.iloc[-1]); return out,ev,live
rows=[];evs={}
for nm,s,up,dd in [('GOLD',G,0.015,0.15),('SILVER',S,0.05,0.30)]:
    for cur,fx in [('USD',None),('INR',I),('KWD',K)]:
        x=s if fx is None else (s*fx.reindex(s.index).ffill()).dropna()
        o,ev,live=run(x,up,dd,f'{nm}_{cur}'); rows+=o; evs[f'{nm}_{cur}']=(ev,live)
df=pd.DataFrame(rows,columns=['series','era','h','n','event_mean','chance_mean','win%','p'])
print(df.to_string(index=False))
for k,(ev,live) in evs.items():
    print(k,'events',len(ev),'last5',[str(d.date()) for d in ev[-5:]],'LIVE today:',live)
df.to_csv('r548_results.csv',index=False)
