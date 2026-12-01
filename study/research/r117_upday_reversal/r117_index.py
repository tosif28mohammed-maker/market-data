"""r117 (rule written before results, 1 Dec 2026):
Index: day0 close-to-close >= +1.5%; scenario by day1: DOWN (<= -0.5%), FLAT, UP (>= +0.5%).
Outcome: index return from day1 close to +5/+20/+60 days. Non-overlapping events (skip 10 days).
Compare with all days (base) and shuffle chance (random day1 dates, 5000x).
Circumstances: above/below 200DMA at day0, prior 20d return (bounce after fall <=-5% or not), VIX level (Nifty only).
Data: IN_SENSEX (2000-) and NIFTY (2007-)."""
import pandas as pd, numpy as np
rng=np.random.default_rng(7)
def load(p):
    d=pd.read_csv(p,parse_dates=['date']).set_index('date')
    s=d['close']; s=s[s>0]; return s[~s.index.duplicated()]
vix=load('data/INDIAVIX.csv')
for name,p in [('SENSEX','data/global/IN_SENSEX.csv'),('NIFTY','data/NIFTY.csv')]:
    s=load(p); r=s.pct_change()*100; r=r[r.abs()<20]; s=s.loc[r.index]
    dma=s.rolling(200).mean(); p20=(s/s.shift(20)-1)*100
    f={h:(s.shift(-h)/s-1)*100 for h in (5,20,60)}
    idx=list(s.index); ev=[]; last=-99
    for i in range(201,len(idx)-1):
        if r.iloc[i]>=1.5 and i-last>10:
            last=i; d1=r.iloc[i+1]
            sc='DOWN' if d1<=-0.5 else ('UP' if d1>=0.5 else 'FLAT')
            t=idx[i+1]
            ev.append(dict(d0=idx[i],d0r=r.iloc[i],d1r=d1,sc=sc,above200=s.iloc[i]>dma.iloc[i],p20=p20.iloc[i],
                vix=vix.get(idx[i],np.nan),**{f'f{h}':f[h].get(t,np.nan) for h in (5,20,60)}))
    E=pd.DataFrame(ev); print(f'\n===== {name} events {len(E)} ({E.d0.min().date()}..{E.d0.max().date()})')
    base={h:f[h].dropna().mean() for h in (5,20,60)}
    print('base all days', {h:round(v,2) for h,v in base.items()})
    allf={h:f[h].dropna() for h in (5,20,60)}
    def chance(n,h,obs):
        pool=allf[h].values; m=np.array([rng.choice(pool,n).mean() for _ in range(5000)])
        return (m>=obs).mean()
    for sc,g in E.groupby('sc'):
        line=f'{sc:5} n{len(g):3}'
        for h in (5,20,60):
            v=g[f'f{h}'].dropna(); line+=f' | f{h} {v.mean():+.2f} up%{(v>0).mean()*100:.0f} p_hi {chance(len(v),h,v.mean()):.2f}'
        print(line)
    E['era']=np.where(E.d0<'2013-01-01','2000-12','2013-26')
    print(E.groupby(['era','sc'])[['f5','f20','f60']].agg(['mean','count']).round(2).to_string())
    D=E[E.sc=='DOWN']
    print('DOWN split above200:'); print(D.groupby('above200')[['f5','f20','f60']].agg(['mean','count']).round(2).to_string())
    D=D.assign(bounce=D.p20<=-5)
    print('DOWN split bounce (prior20<=-5):'); print(D.groupby('bounce')[['f5','f20','f60']].agg(['mean','count']).round(2).to_string())
    if name=='NIFTY':
        D=D.assign(vixhi=D.vix>=18); print('DOWN split vix>=18:'); print(D.groupby('vixhi')[['f5','f20','f60']].agg(['mean','count']).round(2).to_string())
    print('last DOWN events:'); print(E[E.sc=='DOWN'].tail(8)[['d0','d0r','d1r','above200','p20','f5','f20','f60']].round(2).to_string())
    E.to_csv(f'study/research/r117_upday_reversal/{name}_events.csv',index=False)
