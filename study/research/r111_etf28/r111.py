# ROBOT
"""r111 ETF-28 (FIRE in India): index/ETF buy after 2 closes above SMA28; exit after 2 closes below
ONLY if profit>=3.14% (else hold), average (add 1 unit) when 2-close-above signal comes again while in loss.
Variants: avg vs no-avg, plain 2-close in/out, SMA 20/50/100, buy&hold. Cost 0.25% round trip per unit."""
import pandas as pd, numpy as np, os
R=os.path.dirname(os.path.abspath(__file__)); REPO=R.split('/study/')[0]
COST=0.25
def run(c, n=28, minp=3.14, avg=True, plain=False):
    s=c.rolling(n).mean(); above=(c>s); ab1=above.shift(1,fill_value=False); bel=(c<s); be1=bel.shift(1,fill_value=False); a2=above&ab1; b2=bel&be1
    units=[]; trades=[]; eq=[]; cash=0.0  # pnl in index points per unit, normalised later
    ret=c.pct_change().fillna(0); pos_days=0; hold_start=None; holds=[]
    inpos=False; d=c.index
    daily=pd.Series(0.0,index=d); nunits=pd.Series(0,index=d)
    for i in range(n+1,len(c)):
        px=c.iloc[i]
        if inpos:
            avgpx=np.mean(units); pr=(px/avgpx-1)*100
            if b2.iloc[i] and (plain or pr>=minp):
                for u in units: trades.append((d[i],(px/u-1)*100-COST))
                holds.append((d[i]-hold_start).days); units=[]; inpos=False
            elif avg and not plain and a2.iloc[i] and not a2.iloc[i-1] and pr<0 and len(units)<5:
                units.append(px)
        else:
            if a2.iloc[i] and not a2.iloc[i-1]:
                units=[px]; inpos=True; hold_start=d[i]
        nunits.iloc[i]=len(units)
    # equity: each unit = 1 fixed money chunk; daily pnl = units held prev day * ret
    pnl=(nunits.shift(1).fillna(0)*ret)
    t=pd.DataFrame(trades,columns=['date','net'])
    return t, holds, nunits, pnl
def stats(t,holds,nunits,pnl,c,lab,f):
    if len(t)==0: return
    yrs=(c.index[-1]-c.index[0]).days/365.25
    cap=max(1,nunits.max())
    eq=(1+pnl/cap).cumprod(); cagr=(eq.iloc[-1]**(1/yrs)-1)*100; dd=((eq/eq.cummax())-1).min()*100
    bh=((c.iloc[-1]/c.iloc[0])**(1/yrs)-1)*100
    line=f"{lab:34s} trades {len(t):4d} hit {100*(t.net>0).mean():5.1f}% avg {t.net.mean():+6.2f} med {t.net.median():+6.2f} worst {t.net.min():+7.2f} | open_units_now {int(nunits.iloc[-1])} maxunits {int(nunits.max())} in_mkt {100*(nunits>0).mean():4.0f}% | CAGR(cap {cap}u) {cagr:5.2f} DD {dd:6.1f} | B&H CAGR {bh:5.2f} | hold med {np.median(holds) if holds else 0:.0f}d max {max(holds) if holds else 0}d"
    print(line); f.write(line+'\n')
    for nm,a,b in [('2007-12','2007','2012'),('2013-20','2013','2020'),('2021-26','2021','2026'),('last6m','2026-06','2026'),('last4m','2026-08','2026'),('last2m','2026-10','2026')]:
        x=t[(t.date>=a)&(t.date<=b+'-12-31')]
        if len(x): s=f"    {nm:8s} n{len(x):3d} hit {100*(x.net>0).mean():5.1f} avg {x.net.mean():+6.2f}"; print(s); f.write(s+'\n')
f=open(f'{R}/r111_out.txt','w')
for sym in ['NIFTY','BANKNIFTY']:
    c=pd.read_csv(f'{REPO}/data/{sym}.csv',parse_dates=['date']).set_index('date').close.dropna()
    print('==',sym,c.index[0].date(),c.index[-1].date()); f.write(f'== {sym}\n')
    for lab,kw in [('ETF-28 avg (original)',dict()),('ETF-28 no-average',dict(avg=False)),('plain 2-close SMA28',dict(plain=True)),
                   ('ETF-20 avg',dict(n=20)),('ETF-50 avg',dict(n=50)),('ETF-100 avg',dict(n=100)),
                   ('plain 2-close SMA50',dict(n=50,plain=True)),('plain 2-close SMA100',dict(n=100,plain=True)),('ETF-28 minp 0 (=plain+avg)',dict(minp=-99))]:
        stats(*run(c,**kw),c,lab,f)
f.close()
