"""r258 (10 Dec 2026): 'failed rally' reversal day — big up-day then next day gives it back (like Fed-day +2% then CPI-day selloff).
RULE WRITTEN FIRST: event = day t where ret(t-1) >= +1.5% (gold) / +3% (silver) and ret(t) <= -1% (gold) / -2% (silver);
no new event within 10 days. Forward return t -> t+5 / t+20 (closes). Chance = all days same era.
Eras 2000-14 / 2015-26. Series USD, INR (x USDINR), KWD (x USDKWD). Split: dollar index 20d up vs down at t.
PASS (long or short) = both eras same direction vs chance with p<0.1 and INR/KWD agree. Hit = 20d return > +3% (gold)/+6% (silver)."""
import numpy as np, pandas as pd
R='/home/claude/market-data'
def g(f):
    s=pd.read_csv(f'{R}/data/global/{f}.csv',parse_dates=['date']).set_index('date').close
    s=s[~s.index.duplicated()].dropna(); return s[s>0]
G,S,I,K,D=g('CMD_GOLD'),g('CMD_SILVER'),g('FX_USDINR'),g('FX_USDKWD'),g('FX_DOLLAR_INDEX')
d20=(D/D.shift(20)-1).reindex(G.index).ffill()
rng=np.random.default_rng(258)
def run(name,s,up,dn,hitlvl):
    r=s.pct_change()
    ev=[];last=None
    for t in range(2,len(s)):
        if r.iloc[t-1]>=up and r.iloc[t]<=dn and (last is None or t-last>10): ev.append(t);last=t
    out=[]
    for cur in ['USD','INR','KWD']:
        x=s if cur=='USD' else (s*(I if cur=='INR' else K).reindex(s.index).ffill()).dropna()
        for h in (5,20):
            f=(x.shift(-h)/x-1)*100
            for era,(a,b) in {'2000-14':('2000','2014'),'2015-26':('2015','2026')}.items():
                idx=[s.index[t] for t in ev if a<=str(s.index[t].year)<=b and s.index[t] in f.index]
                v=f.reindex(idx).dropna(); allv=f[a:b].dropna()
                if len(v)<3: out.append((name,cur,h,era,len(v),None,None,None,None));continue
                sims=np.array([rng.choice(allv.values,len(v)).mean() for _ in range(2000)])
                p=2*min((sims>=v.mean()).mean(),(sims<=v.mean()).mean())
                hit=(v>hitlvl).mean()*100 if h==20 else np.nan
                out.append((name,cur,h,era,len(v),round(v.mean(),2),round(allv.mean(),2),round(p,2),round(hit,0)))
    # dollar split USD 20d
    f=(s.shift(-20)/s-1)*100
    for era,(a,b) in {'2000-14':('2000','2014'),'2015-26':('2015','2026')}.items():
        for lab,cond in [('DXYup',lambda z:z>0),('DXYdn',lambda z:z<=0)]:
            idx=[s.index[t] for t in ev if a<=str(s.index[t].year)<=b and cond(d20.get(s.index[t],np.nan))]
            v=f.reindex(idx).dropna()
            out.append((name,'USD-'+lab,20,era,len(v),round(v.mean(),2) if len(v) else None,None,None,round((v>hitlvl).mean()*100) if len(v) else None))
    live=s.index[ev[-1]] if ev else None
    return out,live,r.iloc[-2:]
res=[]
for nm,s,up,dn,hl in [('GOLD',G,.015,-.01,3),('SILVER',S,.03,-.02,6)]:
    o,live,last=run(nm,s,up,dn,hl);res+=o
    print(nm,'last event',live,'last2 ret',(last*100).round(2).tolist())
df=pd.DataFrame(res,columns=['metal','cur','h','era','n','mean','chance','p','hit%'])
print(df.to_string(index=False)); df.to_csv('r258_out.csv',index=False)
