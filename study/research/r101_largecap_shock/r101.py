"""r101 (29 Nov 2026) HOT-TOPIC event type: large-cap stock-specific shock DOWN (Tata Steel -7.9% week on APL Apollo stake deal;
Shriram Fin -4/-5% on RBI-audit rumour denied). Does a large-cap 'news drop' bounce (rumour/deal-fade) in 1-10 days?
RULES WRITTEN BEFORE RESULTS:
 Large cap = top 100 by trailing 120-day median traded value (close*volume) at that date. Panel u1000+u2000, liq D dropped.
 Event: day excess vs EW market <= -5% AND market |ret| <= 1.5% (stock-specific). One event per stock per 20 days.
 Also 2-day version: 2-day excess <= -7%.
 Entry day0 close (and alt: day1 open proxy not available -> day1 close). Outcome excess vs EW market at +1/+5/+10/+20 days; cost 0.25%.
 Placebo: all large-cap stock-days (same dates universe) mean excess at same horizons.
 Split: inside results window (15-60 days after quarter end) vs outside; volume >=3x 50d median vs not; stock above/below 200DMA;
  Nifty above/below 200DMA (market mood). Eras 2003-12 / 2013-20 / 2021-26, last 6 months.
 Trade view (Tosif bar): long day0 close, stop = -5% , target +10% (2:1), max 20 days -> hit%, avg win/loss.
"""
import sys, numpy as np, pandas as pd
sys.path.insert(0,'/home/claude/market-data/study'); from ni_common import load
P=load(); a=P['a']; c=P['c']; v=P['v']; lo=P['l']; hi=P['h']
r=a.pct_change(fill_method=None); r=r.where(r.abs()<0.5); m=r.mean(axis=1)
ex=r.sub(m,axis=0)
tv=(c*v).rolling(120,min_periods=60).median()
rank=tv.rank(axis=1,ascending=False); big=rank<=100
lr=np.log1p(r.fillna(0)); cl=lr.cumsum(); cm=np.log1p(m.fillna(0)).cumsum()
F={h:(np.expm1(cl.shift(-h)-cl)-np.expm1(cm.shift(-h)-cm).values[:,None])*100 for h in (1,5,10,20)}
for h in F: F[h]=F[h].where(a.shift(-h).notna())
vol3=v>=3*v.rolling(50,min_periods=30).median().shift(1)
d200=a>a.rolling(200,min_periods=150).mean()
N=pd.read_csv('/home/claude/market-data/data/NIFTY.csv',parse_dates=['date']).drop_duplicates('date').set_index('date').close.sort_index().reindex(a.index).ffill()
n200=(N>N.rolling(200).mean())
idx=a.index; dq=(idx.to_period('Q').start_time - pd.Timedelta(days=1))
days_after=(idx-dq).days; resw=pd.Series((days_after>=15)&(days_after<=60),index=idx)
def events(sig):
    ev=[]
    for s in sig.columns:
        dd=sig.index[sig[s].values]; last=None
        for d in dd:
            if last is None or (idx.get_loc(d)-idx.get_loc(last))>=20: ev.append((d,s)); last=d
    return ev
sig1=(ex<=-0.05)&(m.abs()<=0.015).values[:,None]&big
ex2=ex.rolling(2).sum(); sig2=(ex2<=-0.07)&(m.abs()<=0.015).values[:,None]&big&~sig1
base={h:F[h][big].stack().mean() for h in F}
print('placebo all large-cap days excess:',{h:round(base[h],2) for h in base})
# trade sim
def trade(d,s):
    i=idx.get_loc(d); e=a[s].iloc[i]
    for k in range(1,21):
        if i+k>=len(idx): return np.nan
        L=lo[s].iloc[i+k]; Hh=hi[s].iloc[i+k]  # OHLC already adj-scaled in ni_common (bug fixed)
        if L<=e*0.95: return -5-0.25
        if Hh>=e*1.10: return 10-0.25
    return (a[s].iloc[i+20]/e-1)*100-0.25
for lab,sig in [('1-day <=-5%',sig1),('2-day <=-7%',sig2)]:
    E=pd.DataFrame(events(sig),columns=['d','s'])
    for h in F: E[f'x{h}']=[F[h].at[d,s] for d,s in zip(E.d,E.s)]
    E['res']=resw.reindex(E.d).values; E['vol3']=[bool(vol3.at[d,s]) for d,s in zip(E.d,E.s)]
    E['d200']=[bool(d200.at[d,s]) for d,s in zip(E.d,E.s)]; E['n200']=n200.reindex(E.d).values
    E['tr']=[trade(d,s) for d,s in zip(E.d,E.s)]
    print(f'\n=== {lab} N{len(E)}')
    def row(x,nm):
        if len(x)<15: print(f'  {nm:22s} n{len(x)}'); return
        t=x.tr.dropna(); w=t[t>0]
        print(f'  {nm:22s} n{len(x):4d} x1 {x.x1.mean():+.2f} x5 {x.x5.mean():+.2f} x10 {x.x10.mean():+.2f} x20 {x.x20.mean():+.2f} | 2:1 trade hit {len(w)/len(t)*100:4.1f}% avg {t.mean():+.2f}')
    row(E,'all')
    for a_,b_ in [('2003','2012'),('2013','2020'),('2021','2026')]: row(E[(E.d>=a_)&(E.d<=b_+'-12-31')],f'era {a_}-{b_}')
    row(E[E.d>='2026-05-29'],'last 6m')
    for k in ['res','vol3','d200','n200']:
        row(E[E[k]==True],f'{k}=Y'); row(E[E[k]==False],f'{k}=N')
    E.to_csv(f'r101_{lab[0]}.csv',index=False)
# era placebo (added after main results, same definition)
for a_,b_ in [('2003','2012'),('2013','2020'),('2021','2026'),('2026-05-29','2026')]:
    print('placebo',a_,b_,{h:round(F[h].loc[a_:b_][big.loc[a_:b_]].stack().mean(),2) for h in (5,20)})
