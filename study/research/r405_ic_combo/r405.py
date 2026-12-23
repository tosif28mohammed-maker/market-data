"""r405 (23 Dec 2026 deep): HEDGE_IC (poora hafta, r402: 1.0σ/wing150/stop) + WEEKLY_IC (ek din, r404: 1.0σ/2%) saath — hafta-war P&L, rishta, sabse bura hafta, girawat (pt), saal-war. Dono ek hi expiry par khatam -> expiry din dohra jokhim."""
import pandas as pd,numpy as np
H=pd.read_csv('../r402_hedge_ic_plateau/r402_trades.csv',parse_dates=['e']);H=H[(H.vix>=11)&(H.vix<=22)&(H['cr1.0']<=2.5*H['cr1.0'].median())][['e','s1.0_150']].rename(columns={'s1.0_150':'H'})
W=pd.read_csv('../r404_weekly_ic_plateau/r404_trades.csv',parse_dates=['e'])[['e','1.0_0.02']].rename(columns={'1.0_0.02':'W'})
Z=H.merge(W,on='e',how='outer').sort_values('e').set_index('e').fillna(0);Z['dono']=Z.H+Z.W
both=(Z.H!=0)&(Z.W!=0);print('hafte',len(Z),'dono saath',int(both.sum()),'| rishta (dono wale hafte)',round(Z[both].H.corr(Z[both].W),2))
for c in ('H','W','dono'):
    x=Z[c];eq=x.cumsum();dd=(eq-eq.cummax()).min()
    print(f"{c:5s} ausat {x.mean():+.1f}pt/hafta, sabse bura {x.min():+.0f}, 5% bure hafte ausat {x[x<=x.quantile(.05)].mean():+.0f}, girawat {dd:+.0f}pt | saal {x.groupby(x.index.year).sum().round(0).to_dict()}")
print('1 lot = 65; sabse badi girawat (dono) Rs',round((Z.dono.cumsum()-Z.dono.cumsum().cummax()).min()*65))
