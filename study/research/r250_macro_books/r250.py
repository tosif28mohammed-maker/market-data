"""r250: Gibson/Selden macro + event rules.
GIB-01/SEL-16 Sensex peak leads IIP (industrial output) peak? (Sensex 1997-2026, IIP 1994-2023 monthly, 12m smoothed YoY)
GIB-09 IIP all-time high & YoY at 3y high -> Sensex next 12m vs average
GIB-10 10y G-sec yield fall over 3m -> Nifty next 3/6m (2012-26)
GIB-18 Lok Sabha results: Sensex 3m before (2004, 2009, 2014, 2019, 2024) vs all 3m windows
SEL-14 Budget (data/events_friend/budget.csv) & election: T-20..T vs T..T+20"""
import numpy as np,pandas as pd
R='/home/claude/market-data/data/'
sx=pd.read_csv(R+'global/IN_SENSEX.csv',parse_dates=['date']).set_index('date').close
nf=pd.read_csv(R+'NIFTY.csv',parse_dates=['date']).set_index('date').close
iip=pd.read_csv(R+'macro/india_iip_index.csv',parse_dates=[0]).set_index('observation_date').iloc[:,0]
g=pd.read_csv(R+'macro/india_10y_gsec_pct.csv',parse_dates=[0]).set_index('observation_date').iloc[:,0]
sm=sx.resample('ME').last(); iip.index=iip.index+pd.offsets.MonthEnd(0)
f12=(sm.shift(-12)/sm-1)*100
print('=== GIB-01 lead/lag: corr(Sensex 12m return at t, IIP YoY at t+k)')
iy=(iip.rolling(3).mean()/iip.rolling(3).mean().shift(12)-1)*100
sr=(sm/sm.shift(12)-1)*100
X=pd.concat([sr.rename('s'),iy.rename('i')],axis=1,sort=True).dropna()
print(' '.join(f"k{k:+d}:{X.s.corr(X.i.shift(-k)):+.2f}" for k in (-12,-6,-3,0,3,6,9,12,18)))
print(' (k>0 = Sensex leads IIP by k months)')
# peaks
for a0,b0 in (('2007-06','2008-12'),('2010-06','2012-06'),('2017-06','2020-03')):
    print(f"  window {a0}..{b0}: Sensex peak {sm[a0:b0].idxmax().date()}, IIP-YoY peak {iy[pd.Timestamp(a0)-pd.DateOffset(months=12):b0].idxmax().date()}")
print('\n=== GIB-09 IIP all-time high & YoY at 3y high -> Sensex next 12m')
ath=iip>=iip.cummax(); y3=iy>=iy.rolling(36).max()
k=(ath&y3).reindex(f12.index).fillna(False).astype(bool)
print(f"signal months {k.sum()} -> 12m {f12[k].mean():+.1f}% (up {(f12[k]>0).mean()*100:.0f}%) vs all {f12.dropna().mean():+.1f}% ; years {sorted(set(f12[k].dropna().index.year))}")
print('\n=== GIB-10 10y G-sec 3m change -> Nifty next 3/6m (monthly, 2012-26)')
gm=g.resample('ME').last(); nm=nf.resample('ME').last()
d3=gm-gm.shift(3); f3=(nm.shift(-3)/nm-1)*100; f6=(nm.shift(-6)/nm-1)*100
Y=pd.concat([d3.rename('d'),f3.rename('f3'),f6.rename('f6')],axis=1,sort=True).dropna()
for lab,kk in (('yield fell >=0.25pp',Y.d<=-0.25),('yield flat',Y.d.abs()<0.25),('yield rose >=0.25pp',Y.d>=0.25)):
    print(f"{lab:20s} n{kk.sum():3d} Nifty next 3m {Y.f3[kk].mean():+.2f} next 6m {Y.f6[kk].mean():+.2f}")
print(f"corr(d3, f6) {Y.d.corr(Y.f6):+.2f}")
print('\n=== GIB-18 / SEL-14 election results day T (Sensex)')
el=pd.to_datetime(['2004-05-13','2009-05-16','2014-05-16','2019-05-23','2024-06-04'])
def at(s,t,off):
    i=s.index.searchsorted(t); i=min(max(i+off,0),len(s)-1); return s.iloc[i]
rows=[]
for t in el:
    rows.append((t.date(),round((at(sx,t,-1)/at(sx,t,-63)-1)*100,1),round((at(sx,t,-1)/at(sx,t,-21)-1)*100,1),round((at(sx,t,20)/at(sx,t,-1)-1)*100,1)))
print(pd.DataFrame(rows,columns=['result','3m before','T-20..T-1','T-1..T+20']).to_string(index=False))
r63=(sx/sx.shift(63)-1).dropna()*100; print(f"all 3m windows mean {r63.mean():+.1f}% up {(r63>0).mean()*100:.0f}%")
print('\n=== SEL-14 budget days (full budgets): Nifty T-20..T-1 vs T-1..T+20')
bd=pd.read_csv(R+'events_friend/budget.csv',parse_dates=['date'])
bd=bd[bd['type'].astype(str).str.contains('full')]
rows=[]
for t in bd.date:
    if t<nf.index[0] or t>nf.index[-1]-pd.Timedelta(days=40): continue
    rows.append(((at(nf,t,-1)/at(nf,t,-21)-1)*100,(at(nf,t,20)/at(nf,t,-1)-1)*100))
B=pd.DataFrame(rows,columns=['pre','post'])
r20=(nf/nf.shift(20)-1).dropna()*100
print(f"n{len(B)} pre-20d {B.pre.mean():+.2f} (up {(B.pre>0).mean()*100:.0f}%) post-20d {B.post.mean():+.2f} (up {(B.post>0).mean()*100:.0f}%) | all 20d {r20.mean():+.2f}")
