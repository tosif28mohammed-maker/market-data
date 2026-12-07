# r186 (7 Dec 2026): AI-402474 "jab FII net selling ruk jaye (FI net >= 0) to financials me pehle paisa aata hai".
# FII monthly net (tapetide 2014-01..2026-11). Signal month m: net>=0 and m-1 net<0 (and stricter: prior 2-3 months <0).
# Known only at month end -> financials basket (Banks - Regional/Diversified + Credit Services, today's list) excess vs EW market in m+1 and m+1..m+3.
# Control: all months; months where FII stays + ; months where FII stays -.
import sys, numpy as np, pandas as pd
sys.path.insert(0,'/home/claude/market-data/study'); import ni_common as N
P=N.load(); a=P['a']; info=pd.read_csv('/home/claude/market-data/data/fund/info.csv')
fin=[s for s in info[info.industry.isin(['Banks - Regional','Banks - Diversified','Credit Services'])].symbol if s in a.columns]
m=a.resample('ME').last(); r=m.pct_change(fill_method=None); r=r.where(r.abs()<1)
mk=r.mean(axis=1); fx=(r[fin].mean(axis=1)-mk)*100
f=pd.read_csv('/home/claude/market-data/data/fii/fii_monthly_tapetide.csv'); f.index=pd.to_datetime(f.month)+pd.offsets.MonthEnd(0); f=f.fii_net_cr
D=pd.DataFrame({'fii':f,'x1':fx.shift(-1),'x3':fx.shift(-1).rolling(3).sum().shift(-2),'x0':fx}).dropna(subset=['fii'])
D['turn']=(D.fii>=0)&(D.fii.shift(1)<0); D['turn2']=D.turn&(D.fii.shift(2)<0); D['stayP']=(D.fii>=0)&(D.fii.shift(1)>=0); D['stayN']=(D.fii<0)
print('fin stocks',len(fin))
for k in ['turn','turn2','stayP','stayN']:
    d=D[D[k]]; print(f"{k:6s} n{len(d):3d} same-month x0 {d.x0.mean():+.2f} | next month x1 {d.x1.mean():+.2f} up {(d.x1>0).mean()*100:.0f}% | next 3m x3 {d.x3.mean():+.2f}")
d=D; print(f"ALL    n{len(d):3d} x0 {d.x0.mean():+.2f} x1 {d.x1.mean():+.2f} x3 {d.x3.mean():+.2f}")
t=D[D.turn]; print(t[['fii','x0','x1','x3']].round(2).to_string())
