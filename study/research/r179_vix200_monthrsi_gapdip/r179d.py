# r179d: monthly RSI14 in [60,65] at month-end; next month buy when price breaks that month's high (entry=max(open,high_prev)); hold to next month-end +2 months; vs ALL stocks breaking prior month high (control) and vs RSI>=70 and RSI 40-60 breakouts. u500 panel (survivor caveat), liquidity D removed, cost 0.25%.
import sys; sys.path.insert(0,'/home/claude/market-data/study')
import numpy as np, pandas as pd
from ni_common import load
P=load(); a=P['a']; h=P['h']; o=P['o']
ma=a.resample('ME').last(); mh=h.resample('ME').max()
d=ma.diff(); u=d.clip(lower=0).ewm(alpha=1/14,adjust=False,min_periods=14).mean(); w=(-d.clip(upper=0)).ewm(alpha=1/14,adjust=False,min_periods=14).mean()
rsi=100-100/(1+u/w)
rows=[]
months=ma.index
for i in range(15,len(months)-3):
  m0=months[i]; m1=months[i+1]
  dd=a.loc[(a.index>m0)&(a.index<=m1)]
  if dd.empty: continue
  hh=h.loc[dd.index]; oo=o.loc[dd.index]
  lvl=mh.iloc[i]
  brk=hh.gt(lvl,axis=1)
  first=brk.idxmax().where(brk.any())
  for s,dt in first.dropna().items():
    r=rsi.iloc[i].get(s)
    if pd.isna(r): continue
    ent=max(oo.at[dt,s],lvl[s])
    # entry price on adj scale: o,h are adj-scaled already
    for k,lab in [(1,'f1'),(3,'f3')]:
      pass
    ex1=ma.iloc[i+1][s]; ex3=ma.iloc[min(i+3,len(months)-1)][s]
    rows.append((m0,s,r,(ex1/ent-1)*100-0.25,(ex3/ent-1)*100-0.25))
D=pd.DataFrame(rows,columns=['m','s','rsi','r1','r3']).dropna()
D['era']=D.m.dt.year.map(lambda y:'2003-12' if y<=2012 else ('2013-20' if y<=2020 else '2021-26'))
def b(r): return '60-65' if 60<=r<=65 else ('>=70' if r>=70 else ('40-60' if 40<=r<60 else ('65-70' if 65<r<70 else '<40')))
D['bk']=D.rsi.map(b)
out=[]
# excess vs all breakouts same month
D['x1']=D.r1-D.groupby('m').r1.transform('mean'); D['x3']=D.r3-D.groupby('m').r3.transform('mean')
for e,g in list(D.groupby('era'))+[('ALL',D),('last6m',D[D.m>='2026-05-01']),('last12m',D[D.m>='2025-11-01'])]:
  out.append(f'## {e}')
  for k,x in g.groupby('bk'):
    out.append(f'  {k:6s} n{len(x):6d} r1 {x.r1.mean():+.2f} win{np.mean(x.r1>0)*100:.0f}% r3 {x.r3.mean():+.2f} | excess vs all-breakouts x1 {x.x1.mean():+.2f} x3 {x.x3.mean():+.2f}')
open('r179d_out.txt','w').write('\n'.join(out)); print('\n'.join(out))
