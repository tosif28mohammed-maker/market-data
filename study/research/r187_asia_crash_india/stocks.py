"""r187 part B: all stocks (u1000+u2000, liquidity D removed). On Asia-crash days (KOSPI/TAIEX<=-4%),
stocks that themselves fell >=2% that day -> next-day / 5-day return vs same-size fallers on normal days.
Dates are the unit (average per date first). Cost 0.25% delivery round-trip, intraday-ish 0.1%."""
import sys; sys.path.insert(0,'study')
import ni_common as N, pandas as pd, numpy as np
P=N.load(); a=P['a']; r1=a.pct_change(fill_method=None)*100; r1=r1.where(r1.abs()<40)
idx=a.index
def L(p):
    d=pd.read_csv(p,parse_dates=['date']).set_index('date'); return d['close']
kr=L('data/global/KR_KOSPI.csv').pct_change().mul(100).reindex(idx); tr=L('data/global/TW_TAIEX.csv').pct_change().mul(100).reindex(idx)
ev=((kr<=-4)|(tr<=-4)).fillna(False)
f1=(a.shift(-1)/a-1)*100; f5=(a.shift(-5)/a-1)*100
mk1=f1.mean(axis=1)
fall=r1<=-2
res=[]
for lab,mask in [('asia_crash',ev),('normal',~ev)]:
    for h,F in [(1,f1),(5,f5)]:
        x=F.where(fall).loc[mask[mask].index]
        bd=x.mean(axis=1).dropna()
        for era,s,e in [('ALL','2002','2026'),('02-12','2002','2012'),('13-26','2013','2026'),('23-26','2023','2026')]:
            b=bd.loc[s:e]; v=x.loc[s:e].stack()
            res.append(dict(set=lab,h=h,era=era,dates=len(b),n=len(v),mean=round(b.mean(),2),win=round((v>0).mean()*100,1),t=round(b.mean()/b.std()*np.sqrt(len(b)),2)))
print(pd.DataFrame(res).to_string())
# shuffle: pick random non-event dates, same count as event dates, 2000x, for h=1 ALL
evd=[d for d in idx[ev.values] if fall.loc[d].sum()>0 and d<idx[-2]]
nd=f1.where(fall).mean(axis=1).dropna()
obs=nd.reindex(evd).mean(); pool=nd.drop(evd,errors='ignore').values
rng=np.random.default_rng(3); sims=np.array([rng.choice(pool,len(evd)).mean() for _ in range(3000)])
print('shuffle h1: obs',round(obs,2),'pool mean',round(pool.mean(),2),'p',(sims>=obs).mean())
# market-wide down days control: non-event dates where equal-weight market fell <= -1.5%
mret=r1.mean(axis=1)
for lab,m in [('asia&mkt<=-1.5',ev&(mret<=-1.5)),('noasia&mkt<=-1.5',(~ev)&(mret<=-1.5))]:
    b=f1.where(fall).mean(axis=1)[m].dropna(); print(lab,len(b),round(b.mean(),2),'dates win',round((b>0).mean()*100))
