"""r326 / i378 — disha nahi, CHAAL (volatility) ka model: agle 5 din ki asli chaal ka andaza (HAR: 1/5/22 din Parkinson+gap vol, VIX, VIX 5d badlaav, US VIX) vs VIX.
NIYAM PEHLE: ridge log-vol, har saal pichhle data par, 2012 se test. edge = VIX / andaza vol. Sauda: 5 din ka iron condor (short 1 SD, wing +2%), MODEL bhaav (BS+VIX skew, purani vrp_condor script wala), kharch Rs160+3% premium, lot 65.
Sirf tab becho jab edge apne pichhle 250 din ke median se upar. Tulna: sab din; seedha VIX/20d-vol filter; ulta (median se neeche).
PASS: dev risk-par return filter > sab teeno daur me, farq t>=3 (5 phase ausat, haftewar), aur filter wale ka t>=2. IC (andaza vs asli) alag se."""
import numpy as np,pandas as pd,re,os
from sklearn.linear_model import Ridge
RT=os.path.dirname(os.path.abspath(__file__))+'/../../../';src=open(RT+'study/vrp_condor_walkforward.py').read()
exec(src[src.index('import pandas'):src.index('rd=lambda')])
rd=lambda p:pd.read_csv(RT+'data/'+p,parse_dates=['date']).drop_duplicates('date').set_index('date').sort_index()
d=rd('NIFTY.csv');d=d[(d.low>0)&(d.index>='2009-01-01')];v=rd('INDIAVIX.csv').close.reindex(d.index).ffill();uv=rd('global/US_VIX.csv').close
pv=np.log(d.high/d.low)**2/(4*np.log(2))+np.log(d.open/d.close.shift())**2;ret=np.log(d.close).diff()**2
var=np.maximum(pv,ret*.5).clip(lower=1e-7);a=lambda n:np.log(np.sqrt(var.rolling(n).mean()*252)*100)
X=pd.DataFrame({'v1':a(1),'v5':a(5),'v22':a(22),'vix':np.log(v),'dvix':np.log(v/v.shift(5)),'uv':np.log(uv.reindex(d.index,method='ffill').shift(1)),'r5':d.close.pct_change(5)})
y=np.log(np.sqrt((ret.rolling(5).mean()*252).shift(-5).clip(lower=1e-6))*100);ok=X.notna().all(axis=1);P=pd.Series(np.nan,index=d.index)
for yr in range(2012,2025):
    cut=pd.Timestamp(f'{yr}-01-01');tr=ok&y.notna()&(X.index<cut-pd.Timedelta(days=10));te=ok&(X.index.year==yr)&(X.index<'2024-07-01');mu,sd=X[tr].mean(),X[tr].std()
    m=Ridge(alpha=10).fit((X[tr]-mu)/sd,y[tr]);P[te]=m.predict((X[te]-mu)/sd)
t=P.notna()&y.notna();print('IC 5-din vol: model %.3f | VIX akela %.3f | 22d vol %.3f'%tuple(np.corrcoef(q[t],y[t])[0,1] for q in (P,X.vix,X.v22)))
c=d.close;rows=[];E1=(np.log(v)-P);E2=(np.log(v)-X.v22);q=lambda e:e>e.rolling(250,min_periods=120).median()
f1,f2=q(E1),q(E2);T=5/252
for i in range(len(d)-5):
    if not t.iloc[i]: continue
    S=c.iloc[i];vx=v.iloc[i];ST=c.iloc[i+5];sg=S*vx/100*sqrt(T);kc=round((S+sg)/50)*50;kp=round((S-sg)/50)*50;w=round(S*.02/50)*50;wc=kc+w;wp=kp-w
    cr=bs(S,kc,T,iv(vx,S,kc),'C')+bs(S,kp,T,iv(vx,S,kp),'P')-bs(S,wc,T,iv(vx,S,wc),'C')-bs(S,wp,T,iv(vx,S,wp),'P')
    pay=max(0,ST-kc)-max(0,ST-wc)+max(0,kp-ST)-max(0,wp-ST);rows.append((d.index[i],i%5,f1.iloc[i],f2.iloc[i],((cr-pay)*65-160-.03*cr*65)/((w-cr)*65)*100))
Z=pd.DataFrame(rows,columns=['d','ph','f1','f2','r']).set_index('d')
def tt(x): z=x.groupby([x.index.to_period('W')]).mean();return round(z.mean()/z.std()*len(z)**.5,2)
def diff(f,z): 
    a,b=z.r[z[f]],z.r[~z[f]];A,B=[x.groupby(x.index.to_period('W')).mean() for x in (a,b)];return round((A.mean()-B.mean())/np.sqrt(A.var()/len(A)+B.var()/len(B)),2)
for l,a0,b0 in [('DEV','2012','2025'),('12-15','2012','2016'),('16-19','2016','2020'),('20-24H1','2020','2025')]:
    z=Z[(Z.index>=a0)&(Z.index<b0)];print(l,'sab %.1f%% t%s jeet %.0f'%(z.r.mean(),tt(z.r),(z.r>0).mean()*100),*['| %s: haan %.1f t%s n%d, nahi %.1f, farq t%s'%(n,z.r[z[f]].mean(),tt(z.r[z[f]]),z[f].sum(),z.r[~z[f]].mean(),diff(f,z)) for n,f in (('MODEL','f1'),('VIX/22d','f2'))])
