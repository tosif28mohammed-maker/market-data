"""r209: test_queue daily batch.
A AI-3B4081 new monthly F&O series day-1 (first trading day after monthly expiry) Nifty/BankNifty positive ~90%? (2008-26; expiry last Thu, last Tue from Sep-2025)
B AI-86B920 Silver weekly 10/20 EMA crossover long/flat (and long/short) vs buy&hold (CMD_SILVER 2000-26)
C FC-21ADA4 'no Nifty short while close > EMA10': next 1/5/10d Nifty return when close>EMA10 vs <EMA10
D AI-D8C5D0 stocks that held (>= -2%) during Nifty >=15% fall -> buy when Nifty bounces 10% from low; 60/120d excess vs all stocks (u500, survivorship)
E AI-E61426 Fibonacci 0.618 pullback in uptrend (u500): swing (60d) low->high >=25%, price close <= high-0.618*(high-low) first time with close>200DMA -> buy close, 20/60d excess vs placebo (all uptrend days)."""
import sys,numpy as np,pandas as pd
R='/home/claude/market-data'; sys.path.insert(0,R+'/study')
def ld(f): return pd.read_csv(f,parse_dates=['date']).dropna(subset=['close']).drop_duplicates('date').set_index('date').sort_index()
N=ld(f'{R}/data/NIFTY.csv'); BN=ld(f'{R}/data/BANKNIFTY.csv')
# A
days=N.index
def last_wd(y,mo,wd):
    ds=days[(days.year==y)&(days.month==mo)]
    if not len(ds): return None
    cal=pd.date_range(ds.min().replace(day=1),ds.min()+pd.offsets.MonthEnd(0)); c=cal[cal.weekday==wd][-1]; ok=ds[ds<=c]; return ok[-1] if len(ok) else None
exp=[e for y in range(2008,2027) for mo in range(1,13) for e in [last_wd(y,mo,1 if (y,mo)>=(2025,9) else 3)] if e is not None]
print('== A series day-1')
for nm,X in (('NIFTY',N),('BANKNIFTY',BN)):
    r=X.close.pct_change()*100; oc=(X.close/X.open-1)*100
    d1=[X.index[X.index.get_loc(e)+1] for e in exp if e in X.index and X.index.get_loc(e)+1<len(X)]
    s=pd.Series(r.reindex(d1).values,index=d1)
    for lab,(a,b) in {'2008-26':('2008','2026'),'2015-20':('2015','2020'),'2021-26':('2021','2026'),'last 12':(None,None)}.items():
        x=s.iloc[-12:] if lab=='last 12' else s.loc[a:b]
        print(f"{nm} {lab}: n{len(x)} up {(x>0).mean()*100:.0f}% avg {x.mean():+.2f} | all days up {(r.loc[a:b]>0).mean()*100 if a else (r>0).mean()*100:.0f}% avg {r.loc[a:b].mean() if a else r.mean():+.3f}")
# B silver
print('== B silver weekly 10/20 EMA')
S=ld(f'{R}/data/global/CMD_SILVER.csv').close.resample('W-FRI').last().dropna()
e10=S.ewm(span=10,adjust=False).mean(); e20=S.ewm(span=20,adjust=False).mean(); sig=(e10>e20).shift(1); wr=S.pct_change()
for lab,(a,b) in {'ALL':(None,None),'2000-12':('2000','2012'),'2013-20':('2013','2020'),'2021-26':('2021','2026')}.items():
    w=wr.loc[a:b].dropna(); g=sig.loc[w.index].astype(bool)
    lf=(1+w.where(g,0)).prod()-1; ls=(1+w.where(g,-w)).prod()-1; bh=(1+w).prod()-1
    yrs=len(w)/52; cg=lambda x:((1+x)**(1/yrs)-1)*100
    eqlf=(1+w.where(g,0)).cumprod(); eqbh=(1+w).cumprod()
    print(f"{lab}: long/flat CAGR {cg(lf):.1f} DD {(eqlf/eqlf.cummax()-1).min()*100:.0f} | long/short {cg(ls):.1f} | B&H {cg(bh):.1f} DD {(eqbh/eqbh.cummax()-1).min()*100:.0f} | in-market {g.mean()*100:.0f}%")
# C
print('== C Nifty close vs EMA10')
e=N.close.ewm(span=10,adjust=False).mean(); ab=N.close>e
for h in (1,5,10):
    f=(N.close.shift(-h)/N.close-1)*100
    for lab,(a,b) in {'2008-15':('2008','2015'),'2016-20':('2016','2020'),'2021-26':('2021','2026')}.items():
        x=f.loc[a:b]; m=ab.loc[a:b]
        print(f"h{h} {lab}: above EMA10 avg {x[m].mean():+.3f} down {(x[m]<0).mean()*100:.0f}% | below {x[~m].mean():+.3f} down {(x[~m]<0).mean()*100:.0f}%")
# D, E u500
from ni_common import load, fwd
P=load(); a=P['a']; F,mkt=fwd(P,(20,60,120))
print('== D held-up stocks in 15% Nifty fall, buy at 10% bounce')
nc=N.close; pk=None; events=[]; i=0; c=nc.values; idx=nc.index; state='up'; peak=c[0]; pki=0; low=None
for k in range(1,len(c)):
    if state=='up':
        if c[k]>peak: peak=c[k]; pki=k
        if c[k]<=peak*0.85: state='down'; low=c[k]; lowi=k
    else:
        if c[k]<low: low=c[k]; lowi=k
        if c[k]>=low*1.10: events.append((idx[pki],idx[lowi],idx[k])); state='up'; peak=c[k]; pki=k
print('events',[(str(x[0].date()),str(x[1].date()),str(x[2].date())) for x in events])
rows=[]
for p0,l0,b0 in events:
    if p0 not in a.index or b0 not in a.index: continue
    chg=(a.loc[l0]/a.loc[p0]-1)*100; ok=a.loc[p0].notna()&a.loc[b0].notna()
    held=chg[ok]>=-2
    for h in (60,120):
        ex=F[h][1].loc[b0]
        rows.append(dict(event=str(b0.date()),h=h,n_held=int(held.sum()),held_ex=ex[held[held].index].mean(),others_ex=ex[held[~held].index].mean()))
print(pd.DataFrame(rows).round(2).to_string(index=False))
print('== E Fib 0.618 pullback')
hi60=a.rolling(60).max(); lo60=a.rolling(60).min(); ma200=a.rolling(200).mean()
lvl=hi60-0.618*(hi60-lo60); up=(hi60/lo60>=1.25)&(a>ma200)&(hi60.index.to_series().notna().values[:,None])
hit=(a<=lvl)&up; ev=hit&~hit.shift(1,fill_value=False)
ev20=ev.rolling(20).sum().shift(1)  # thin repeats
ev=ev&(ev20==0)
to=(P['c']*P['v']).rolling(20).mean()/1e7; ev=ev&(to>=2); base=up&(to>=2)
for h in (20,60):
    x=F[h][1].where(ev); y=F[h][1].where(base)
    for lab,(s0,e0) in {'2004-12':('2004','2012'),'2013-20':('2013','2020'),'2021-26':('2021','2026')}.items():
        xx=x.loc[s0:e0].stack(); yy=y.loc[s0:e0].stack()
        print(f"h{h} {lab}: fib n{len(xx)} excess {xx.mean():+.2f} (win {(xx>0).mean()*100:.0f}%) | all uptrend days {yy.mean():+.2f}")
