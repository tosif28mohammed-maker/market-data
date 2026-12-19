import sys;sys.argv=['x'];sys.path.insert(0,'/home/claude/market-data/study/research/r329_quality_value')
from r329 import *
res=pd.read_pickle('/tmp/r329.pkl');S=res['101-500'][3];o=[]
for i in S:
    if i+22>=len(D) or D[i+22]>=HO: continue
    z=S[i]['GROW'];fr=(If.iloc[i+22][z.index]/If.iloc[i+1][z.index]-1).dropna()*100;z=z[fr.index];b=z.rank(pct=True);q=fr[b<=.2];o.append((D[i].year,q.mean()-fr.mean(),q.median()-fr.median(),z[b<=.2].max()*100,(q>fr.median()).mean()))
o=pd.DataFrame(o,columns=['y','mean','med','seema','jeet']);o['era']=np.where(o.y<2020,'17-19',np.where(o.y<2022,'20-21','22-24'))
print(o.groupby('era')[['mean','med','seema','jeet']].mean().round(2));t=lambda v:(v.mean(),v.mean()/v.std()*len(v)**.5);print('mean',t(o['mean']),'median',t(o['med']),'mahine <0:',(o['mean']<0).mean(),len(o),o.seema.median(),o.jeet.mean())
j=pd.read_csv(RT+'/paper/journal.csv',names=['id','st','sym','side','qty','ed','ep','sl','tg','note','xd','xp','xr','pnl','mode','a','b','c','d','e'],skiprows=1,index_col=False);j['pnl']=pd.to_numeric(j.pnl,errors='coerce');g=j[j.st=='INTRA_GAPFADE'];g=g.assign(m=g.xd.str[:7],r=np.where(g.side=='Short',(g.ep/g.xp-1),0)*100,slh=g.xr.str.startswith('SL'));print(g.groupby(['mode','m']).agg(n=('pnl','size'),rs=('pnl','sum'),avg=('r','mean'),win=('pnl',lambda x:(x>0).mean()),sl=('slh','mean')).round(2).tail(8))
