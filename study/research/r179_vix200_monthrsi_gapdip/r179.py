# r179 (6 Dec 2026, rules written before results). test_queue items:
# A) "India VIX daily close < its 200DMA -> no severe crash" : P(next 20d max drawdown from close <= -7%) VIX<200DMA vs >=.
# B) "Nifty monthly RSI(14) < 40 -> suspend fresh longs": next 1/3/6m Nifty return after month-ends with RSI<40 vs others.
# C) "After multi-week rally, FIRST big gap-down (<= -0.6%) -> buy first dip": buy open, exit close d1/d5/d10; vs other gap-downs.
# D) "Monthly RSI 60-65 stocks; enter next month if month high broken" (u500 panel, survivorship caveat) vs all stocks that break month high.
# costs 0.25% delivery for D, 0.05% index fut for C. Eras 2008-12/2013-20/2021-26 + last 2/4/6 months.
import numpy as np, pandas as pd, sys, os
R='/home/claude/market-data'
N=pd.read_csv(R+'/data/NIFTY.csv',parse_dates=['date']).set_index('date'); N=N[N.close>0]
V=pd.read_csv(R+'/data/INDIAVIX.csv',parse_dates=['date']).set_index('date'); V=V[V.close>0]
def era(d): y=d.year; return '2008-12' if y<=2012 else ('2013-20' if y<=2020 else '2021-26')
out=[]; P=lambda *a: out.append(' '.join(str(x) for x in a))
# A
c=N.close; v=V.close.reindex(c.index).ffill()
v200=v.rolling(200).mean()
fmin=pd.concat([c.shift(-k) for k in range(1,21)],axis=1).min(axis=1)/c-1
df=pd.DataFrame({'below':v<v200,'dd':fmin*100,'f20':(c.shift(-20)/c-1)*100}).dropna()
df=df[v200.reindex(df.index).notna()]
P('## A VIX vs 200DMA: P(20d maxDD<=-7%), P(<=-10%), mean f20')
for e,g in df.groupby(df.index.map(era)):
  for b,x in g.groupby('below'): P(f'  {e} VIXbelow200={b} n{len(x)} P7={np.mean(x.dd<=-7)*100:.1f}% P10={np.mean(x.dd<=-10)*100:.1f}% f20={x.f20.mean():+.2f}')
for b,x in df.groupby('below'): P(f'  ALL below={b} n{len(x)} P7={np.mean(x.dd<=-7)*100:.1f}% P10={np.mean(x.dd<=-10)*100:.1f}%')
# crashes: days where 20d DD<=-10: what fraction started with VIX below 200?
cr=df[df.dd<=-10]; P('  crash-start days (dd<=-10) with VIX<200DMA:',f'{cr.below.mean()*100:.1f}% of {len(cr)} (base {df.below.mean()*100:.1f}%)')
P('  today VIX',round(v.iloc[-1],2),'200DMA',round(v200.iloc[-1],2))
# B
m=c.resample('ME').last()
def rsi(s,n=14):
  d=s.diff(); u=d.clip(lower=0).ewm(alpha=1/n,adjust=False).mean(); w=(-d.clip(upper=0)).ewm(alpha=1/n,adjust=False).mean(); return 100-100/(1+u/w)
mr=rsi(m)
B=pd.DataFrame({'rsi':mr,'f1':m.shift(-1)/m*100-100,'f3':m.shift(-3)/m*100-100,'f6':m.shift(-6)/m*100-100}).iloc[14:]
P('\n## B Nifty monthly RSI14 (data since 2007-09, RSI from 2008-11)')
for nm,mask in [('RSI<40',B.rsi<40),('40-60',(B.rsi>=40)&(B.rsi<60)),('>=60',B.rsi>=60)]:
  x=B[mask]; P(f'  {nm} n{len(x)} f1 {x.f1.mean():+.2f} f3 {x.f3.mean():+.2f} ({np.mean(x.f3.dropna()>0)*100:.0f}% up) f6 {x.f6.mean():+.2f}','months:',[d.strftime('%Y-%m') for d in x.index][:25] if nm=='RSI<40' else '')
P('  latest monthly RSI',round(mr.iloc[-1],1))
# C
o=N.open; pc=c.shift(1); gap=(o/pc-1)*100
r15=(pc/c.shift(16)-1)*100  # ~3 week rally before
hi=c.rolling(60).max().shift(1)
near=pc>=0.97*hi
gd=gap<=-0.6
# first big gap-down after rally: no gap<=-0.6 in previous 15 sessions
prev=gd.shift(1).rolling(15).sum()==0
ev=gd&(r15>=4)&near&prev
oth=gd&~ev
def leg(mask,k):
  ex=c.shift(-(k-1)) ; r=(ex/o-1)*100-0.05; return r[mask].dropna()
P('\n## C gap-down<=-0.6% buy at open; exit close day k')
for k in (1,5,10):
  a=leg(ev,k); b=leg(oth,k); allo=leg(o>0,k)
  P(f'  k={k} FIRST-after-rally n{len(a)} mean{a.mean():+.2f} win{np.mean(a>0)*100:.0f}% | other gapdowns n{len(b)} {b.mean():+.2f} win{np.mean(b>0)*100:.0f}% | any day {allo.mean():+.2f}')
  P('     by era first:',{e:(len(x),round(x.mean(),2)) for e,x in a.groupby(a.index.map(era))})
P('  events:',[d.strftime('%Y-%m-%d') for d in ev[ev].index])
# relax rally to >=3
ev3=gd&(r15>=3)&near&prev; a=leg(ev3,5); P(f'  robustness r15>=3 k5 n{len(a)} {a.mean():+.2f} win{np.mean(a>0)*100:.0f}%')
open(os.path.dirname(os.path.abspath(__file__))+'/r179_out.txt','w').write('\n'.join(out)); print('\n'.join(out))
