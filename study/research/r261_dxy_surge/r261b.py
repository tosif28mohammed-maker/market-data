"""r261b — side finding check (written before running): after DXY 60d surge (thresholds 4/5/6%, cooldown 120d, 1975+),
gold USD and gold INR (gold*USDINR) and silver next 60/120d vs chance (random days 1975+ same span). Hit = 120d > +5%.
Also: placebo 'DXY 60d fall <= -5%' to see if it is just 'gold rises anyway'. Count robust only if 4/5/6 all p<0.1 and both eras >chance."""
import pandas as pd, numpy as np
rng=np.random.default_rng(5); G='/home/claude/market-data/data/global/'
def load(n):
    d=pd.read_csv(G+n+'.csv',parse_dates=['date']); c=d['adj'].where(d['adj']>0,d['close'])
    s=pd.Series(c.values,index=d.date).dropna(); s=s[s>0]; s=s[~s.index.duplicated()].sort_index(); return s
dxy=load('FX_DOLLAR_INDEX'); g=load('CMD_GOLD'); sv=load('CMD_SILVER'); inr=load('FX_USDINR')
ix=g.index.intersection(inr.index); gi=(g.reindex(ix)*inr.reindex(ix)).dropna()
r60=dxy/dxy.shift(60)-1
def events(th,sign=1):
    ev=[];last=-10**9
    for k,(d,v) in enumerate(r60.items()):
        if sign*v>=th and k-last>=120 and d.year>=1975: ev.append(d); last=k
    return ev
def fwd(s,d,h):
    i=s.index.searchsorted(d)
    if i>=len(s) or (s.index[i]-d).days>7 or i+h>=len(s): return np.nan
    return (s.iloc[i+h]/s.iloc[i]-1)*100
for nm,s in [('GOLD',g),('GOLD_INR',gi),('SILVER',sv)]:
  for sign,lab in [(1,'DXY up'),(-1,'DXY down')]:
    for th in [.04,.05,.06]:
      ev=events(th,sign)
      for h in [60,120]:
        x=np.array([fwd(s,d,h) for d in ev]); dd=[d for d,v in zip(ev,x) if not np.isnan(v)]; x=x[~np.isnan(x)]
        if len(x)<4: continue
        idx=s.index[(s.index>=dd[0])&(s.index<=dd[-1])][::3]; pool=np.array([fwd(s,d,h) for d in idx]); pool=pool[~np.isnan(pool)]
        sims=np.array([rng.choice(pool,len(x)).mean() for _ in range(3000)]); p=(sims>=x.mean()).mean()
        e1=x[[d.year<=2005 for d in dd]]; e2=x[[d.year>2005 for d in dd]]
        print(f'{nm:8s} {lab:8s} th{th:.2f} h{h:3d} n{len(x):2d} mean{x.mean():+6.1f} chance{pool.mean():+5.1f} p_hi{p:.3f} hit{(x>5).mean():.0%} (chance {(pool>5).mean():.0%}) era<=05 {e1.mean() if len(e1) else np.nan:+.1f}(n{len(e1)}) era>05 {e2.mean() if len(e2) else np.nan:+.1f}(n{len(e2)})')
print('gold first date',g.index[0].date(),'dxy first',dxy.index[0].date())
