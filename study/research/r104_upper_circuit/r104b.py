import sys,numpy as np,pandas as pd
sys.path.insert(0,'study'); from ni_common import load
P=load();a,o,h=P['a'],P['o'],P['h'];r1=a.pct_change(fill_method=None)*100
mkt=r1.where(r1.abs()<50).mean(axis=1);cm=np.log1p(mkt.fillna(0)/100).cumsum()
gap=(o.shift(-1)/a-1)*100;oc=(a.shift(-1)/o.shift(-1)-1)*100
o5=((a.shift(-5)/o.shift(-1)-1)*100).sub(np.expm1(cm.shift(-5)-cm)*100,axis=0)
c5=((a.shift(-5)/a-1)*100).sub(np.expm1(cm.shift(-5)-cm)*100,axis=0)
atH=a>=0.997*h
G={'UC10':(r1>=9.5)&(r1<12)&atH,'UC5':(r1>=4.7)&(r1<5.3)&atH,'UC20':(r1>=19.5)&(r1<21)&atH,'CTRL10':(r1>=9.5)&(r1<12)&(a<0.98*h)}
for g,m in G.items():
  for lab,since in [('ALL','2002'),('Nov23-now','2023-11-01')]:
    mm=m.loc[since:];
    gg=gap.loc[since:][mm].stack().dropna();oo=oc.loc[since:][mm].stack().dropna();f5=o5.loc[since:][mm].stack().dropna();k5=c5.loc[since:][mm].stack().dropna()
    print(g,lab,'n',len(gg),'gap>0 %.0f%%'%((gg>0).mean()*100),'oc<0 %.0f%%'%((oo<0).mean()*100),'buyOpen5 net hit %.0f%% avg %+.2f'%(((f5-0.25)>0).mean()*100,f5.mean()-0.25),'buyClose5 net hit %.0f%% avg %+.2f'%(((k5-0.25)>0).mean()*100,k5.mean()-0.25))
