# ROBOT — r500: Nifty timing (a) monthly Heikin-Ashi colour (Quantified Strategies sG6Gsxf0I5o)
# (b) close>20DMA long else cash (Market Gurukul Kuo3Fb2A-_k). Portfolio level vs buy-hold.
# Cash yield 6%/yr, switch cost 0.10% per side (ETF/futures), price index (no dividend both sides).
import pandas as pd, numpy as np, sys
REPO=sys.argv[1] if len(sys.argv)>1 else '.'
d=pd.read_csv(f'{REPO}/data/NIFTY.csv'); d.columns=[c.lower() for c in d.columns]
d['date']=pd.to_datetime(d['date']); d=d.dropna(subset=['close']).sort_values('date').drop_duplicates('date').set_index('date')
c=d['close']; r=c.pct_change().fillna(0)
CASH=0.06/252; COST=0.001
def sim(pos):  # pos: exposure decided at close t, earns r at t+1
    p=pos.shift(1).fillna(0)
    sw=p.diff().abs().fillna(0)
    ret=p*r+(1-p)*CASH-sw*COST
    return ret
# (a) monthly HA
m=d.resample('ME').agg({'open':'first','high':'max','low':'min','close':'last'}).dropna()
hac=(m.open+m.high+m.low+m.close)/4
hao=hac.copy(); hao.iloc[0]=(m.open.iloc[0]+m.close.iloc[0])/2
for i in range(1,len(m)): hao.iloc[i]=(hao.iloc[i-1]+hac.iloc[i-1])/2
mpos=(hac>hao).astype(float)
posA=mpos.reindex(c.index,method='ffill')
# month signal known only at month-end close -> use value at last trading day; reindex ffill from month-end label: shift so month M's signal applies after M's last day
lastday=c.groupby(c.index.to_period('M')).apply(lambda s:s.index[-1])
s=pd.Series(mpos.values,index=lastday.reindex(mpos.index.to_period('M')).values)
posA=s.reindex(c.index).ffill().fillna(0)
posB=(c>c.rolling(20).mean()).astype(float)
posC=(c>c.rolling(200).mean()).astype(float)
res={'BUYHOLD':r,'HA_MONTHLY':sim(posA),'DMA20':sim(posB),'DMA200_ref':sim(posC)}
def stats(x):
    eq=(1+x).cumprod(); yrs=len(x)/252
    cagr=eq.iloc[-1]**(1/yrs)-1; dd=(eq/eq.cummax()-1).min()
    yr=(1+x).groupby(x.index.year).prod()-1
    return cagr*100,dd*100,yr.min()*100,x.mean()/x.std()*np.sqrt(252)
eras={'2008-15':('2008-01-01','2015-12-31'),'2016-24H1(DEV)':('2016-01-01','2024-06-30'),'HOLDOUT 2024-07+':('2024-07-01','2030'),'last6m':(str((c.index[-1]-pd.Timedelta(days=182)).date()),'2030')}
print('data',c.index[0].date(),c.index[-1].date())
for k,(a,b) in eras.items():
    print('==',k)
    for n,x in res.items():
        xx=x[a:b]
        if len(xx)<60: continue
        cg,dd,wy,sh=stats(xx); print(f'{n:12s} CAGR {cg:6.1f}  maxDD {dd:6.1f}  worstYr {wy:6.1f}  Sharpe {sh:4.2f}')
for n,p in [('HA',posA),('DMA20',posB)]:
    print(n,'switches/yr',round(p.diff().abs().sum()/ (len(p)/252),1),'time-in',round(p.mean()*100))
# placebo: random monthly position with same time-in for HA
rng=np.random.default_rng(0); dev=slice('2008-01-01','2024-06-30'); sh=[]
for k in range(300):
    rp=pd.Series(rng.random(len(mpos))<mpos.mean(),index=s.index).astype(float).reindex(c.index).ffill().fillna(0)
    sh.append(stats(sim(rp)[dev])[0])
print('HA DEV CAGR pctile vs random monthly:',round((np.array(sh)<stats(sim(posA)[dev])[0]).mean()*100))
# tax approx for DMA20: 20% STCG on positive yearly net trading P&L (in-market days only), deducted year-end
x=res['DMA20']; inm=posB.shift(1).fillna(0)
g=(x*inm).groupby(x.index.year).sum()
tax=(0.20*g.clip(lower=0))
xt=x.copy()
for y,t in tax.items(): xt.loc[xt.index[xt.index.year==y][-1]]-=t
for k,(a,b) in eras.items():
    if k=='last6m': continue
    cg,dd,wy,sh=stats(xt[a:b]); cb,_,_,_=stats(r[a:b]); print(f'DMA20 after-tax {k}: CAGR {cg:.1f} DD {dd:.1f} worstYr {wy:.1f} Sharpe {sh:.2f} | BH {cb:.1f}')
