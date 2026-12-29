# r519: Does S1 ("knife falling" = new 20-day closing low AND dollar index up that day) predict further fall?
# Rule (written first): signal day t = close < min(prior 20 closes) and DXY close up vs prior day.
# Outcome: forward 5d / 20d % return; compare vs all-days chance (same era), bootstrap p (one-sided, lower).
# Eras: 2000-14 discovery, 2015-26 holdout. Series GOLD/SILVER USD, and INR/KWD (x FX).
import pandas as pd, numpy as np
R='/home/claude/market-data'
def g(f): return pd.read_csv(f'{R}/data/global/{f}.csv',parse_dates=['date']).set_index('date').close
dx=g('FX_DOLLAR_INDEX'); inr=g('FX_USDINR'); kwd=g('FX_USDKWD')
rng=np.random.default_rng(7); out=[]
for m in ['GOLD','SILVER']:
    u=g('CMD_'+m)
    for cur,s in [('USD',u),('INR',(u*inr).dropna()),('KWD',(u*kwd).dropna())]:
        d=pd.concat([s,dx],axis=1,keys=['p','dx']).dropna()
        low=d.p<d.p.shift(1).rolling(20).min(); dup=d.dx>d.dx.shift(1)
        sig=low&dup
        for h in [5,20]:
            fw=(d.p.shift(-h)/d.p-1)*100
            for era,(a,b) in {'2000-14':('2000','2014'),'2015-26':('2015','2026')}.items():
                f=fw[a:b].dropna(); sg=sig[a:b].reindex(f.index).fillna(False)
                x=f[sg]
                # thin out: keep signals >=5 days apart
                idx=[];last=None
                for t in x.index:
                    if last is None or (t-last).days>=7: idx.append(t); last=t
                x=f.loc[idx]
                if len(x)<5: continue
                boot=np.array([rng.choice(f.values,len(x)).mean() for _ in range(2000)])
                p=(boot<=x.mean()).mean()
                out.append(dict(metal=m,cur=cur,h=h,era=era,n=len(x),sig=round(x.mean(),2),chance=round(f.mean(),2),p_lower=round(p,2),hit_down=round((x<0).mean()*100)))
T=pd.DataFrame(out); print(T.to_string(index=False)); T.to_csv(f'{R}/study/research/r519_s1_validity/r519.csv',index=False)
for m in ['GOLD','SILVER']:
    u=g('CMD_'+m); d=pd.concat([u,dx],axis=1,keys=['p','dx']).dropna().iloc[-4:]
    lo=pd.concat([u,dx],axis=1,keys=['p','dx']).dropna().p.shift(1).rolling(20).min().iloc[-4:]
    print(m); print(pd.concat([d,lo.rename('prior20low')],axis=1))
