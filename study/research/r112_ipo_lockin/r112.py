# ROBOT
"""r112 LOCK-01: IPO lock-in expiry (anchor 30d/90d, pre-IPO/promoter 6m, 1y) -> price weakness around unlock?
Listing date = first date in u500 daily (only listings 2010+). Excess vs equal-weight market. Costs 0.25 for trade rows.
Windows: pre (-10..0 trading days), post (0..+5, +10, +20). Placebo: calendar days 45/135/270 after listing."""
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))
import pandas as pd, numpy as np
from ni_common import load
R=os.path.dirname(os.path.abspath(__file__))
P=load(); a=P['a']; v=P['v']; c=P['c']
r1=a.pct_change(fill_method=None); r1=r1.where(r1.abs()<0.5); mkt=r1.mean(axis=1)
ex=r1.sub(mkt,axis=0)
lex=np.log1p(ex.fillna(0)).cumsum()
first=a.apply(lambda s:s.first_valid_index())
first=first[first>=pd.Timestamp('2010-01-01')]
idx=a.index
EV={'anchor30':30,'anchor90':90,'pre_ipo180':183,'1y365':365,'plc45':45,'plc135':135,'plc270':270}
rows=[]
for s,f0 in first.items():
    i0=idx.get_loc(f0)
    for nm,cd in EV.items():
        t=f0+pd.Timedelta(days=cd); j=idx.searchsorted(t)
        if j+20>=len(idx) or j-10<=i0: continue
        L=lex[s]
        def w(x,y): return (np.expm1(L.iloc[j+y]-L.iloc[j+x]))*100
        vol_pre=v[s].iloc[j-20:j].median(); vol_ev=v[s].iloc[j:j+3].mean()
        rows.append(dict(sym=s,list=f0,ev=nm,date=idx[j],pre10=w(-10,0),post5=w(0,5),post10=w(0,10),post20=w(0,20),
                         volx=vol_ev/vol_pre if vol_pre>0 else np.nan, ipo_run=(a[s].iloc[j-1]/a[s].iloc[i0]-1)*100))
d=pd.DataFrame(rows); d.to_csv(f'{R}/r112_events.csv',index=False)
o=open(f'{R}/r112_out.txt','w')
def pr(x): print(x); o.write(x+'\n')
pr(f"stocks listed 2010+: {len(first)}  events {len(d)}")
def summ(g,lab):
    pr(f"{lab:26s} n{len(g):4d} pre10 {g.pre10.mean():+5.2f} | post5 {g.post5.mean():+5.2f} (neg {100*(g.post5<0).mean():3.0f}%) post10 {g.post10.mean():+5.2f} post20 {g.post20.mean():+5.2f} med20 {g.post20.median():+5.2f} | volx med {g.volx.median():4.2f}")
for nm in EV: summ(d[d.ev==nm],nm)
pr('-- eras (post10 excess)')
for nm in ['anchor30','anchor90','pre_ipo180','plc45','plc135']:
    g=d[d.ev==nm]
    s=' '.join(f"{a_}:{g[(g.date>=a_+'-01-01')&(g.date<=b_+'-12-31')].post10.mean():+5.2f}(n{len(g[(g.date>=a_+'-01-01')&(g.date<=b_+'-12-31')])})" for a_,b_ in [('2010','2016'),('2017','2020'),('2021','2023'),('2024','2026')])
    pr(f"{nm:12s} {s}")
pr('-- by IPO run-up before event (anchor90 / pre_ipo180): winners vs losers since listing')
for nm in ['anchor30','anchor90','pre_ipo180']:
    g=d[d.ev==nm]
    for lab,m in [('runup>+50%',g.ipo_run>50),('0..50',(g.ipo_run>=0)&(g.ipo_run<=50)),('below listing',g.ipo_run<0)]:
        summ(g[m],f"{nm} {lab}")
pr('-- short-side trade view: sell/avoid = buy at event close, hold 10d net of cost (raw, not excess)')
for nm in ['anchor90','pre_ipo180','plc135']:
    g=d[d.ev==nm]; pr(f"{nm}: hit(excess>0) {100*(g.post10>0).mean():.1f}%  mean excess {g.post10.mean():+.2f}")
o.close()
