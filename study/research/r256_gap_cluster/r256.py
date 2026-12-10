# r256 (i235): ek hi sector ke >=3 shares ek din gap-up (>=3%) -> gap-up wale share open->close aur agle 1/5 din
# Rule pehle likha: cluster gap-up vs akela gap-up; GAPFADE short (open par short, close par cover) cluster me bura?
# u1000 daily 2005-2026, liquidity: 60d median turnover >= Rs 5 cr (class D bahar), adj factor se open bhi adjust.
import pandas as pd, numpy as np, gzip, os
U='/home/claude/u500/u1000/daily/'
L=pd.read_csv('/home/claude/u500/u1000/list1000.csv').set_index('symbol')
nif=pd.read_csv('/home/claude/market-data/data/NIFTY.csv',parse_dates=['date']).set_index('date')
ng=(nif.open/nif.close.shift()-1)*100
rows=[]
for s in L.index:
    f=U+s+'.csv.gz'
    if not os.path.exists(f): continue
    d=pd.read_csv(gzip.open(f),parse_dates=['date']).set_index('date')
    d=d[d.date>= '2005-01-01'] if 'date' in d else d[d.index>='2005-01-01']
    if len(d)<300: continue
    fac=(d.adj/d.close).where(d.adj>0)
    o=d.open*fac; c=d.close*fac
    pc=c.shift(); gap=(o/pc-1)*100
    to=(d.close*d.volume/1e7).rolling(60).median().shift()
    oc=(c/o-1)*100; n1=(c.shift(-1)/c-1)*100; n5=(c.shift(-5)/c-1)*100
    ok=(gap>=3)&(gap<20)&(to>=5)&(pc>0)
    for dt in d.index[ok.fillna(False)]:
        rows.append((dt,s,L.loc[s,'industry'],gap[dt],oc[dt],n1[dt],n5[dt]))
E=pd.DataFrame(rows,columns=['date','sym','ind','gap','oc','n1','n5'])
E=E[(E.oc.abs()<30)]
cnt=E.groupby(['date','ind']).sym.transform('count'); E['cl']=np.where(cnt>=3,'cluster3+',np.where(cnt==2,'pair','alone'))
E['ngap']=ng.reindex(E.date).values
E['nret']=((nif.close/nif.open-1)*100).reindex(E.date).values
E['n5x']=E.n5-((nif.close.shift(-5)/nif.close-1)*100).reindex(E.date).values
E['era']=pd.cut(E.date.dt.year,[2004,2012,2019,2026],labels=['2005-12','2013-19','2020-26'])
print('events',len(E),'days',E.date.nunique())
g=E.groupby('cl')
print(g[['gap','oc','n1','n5x']].agg(['mean','count']).round(2))
print('short open->close win% (oc<0):',g.apply(lambda x:(x.oc<0).mean()).round(2).to_dict())
print('\nby era:'); print(E.pivot_table(index='era',columns='cl',values='oc',aggfunc='mean',observed=True).round(2))
E['nifty_gap']=pd.cut(E.ngap,[-99,-0.3,0.3,0.8,99],labels=['down','flat','up','bigup'])
print('\nby Nifty gap:'); print(E.pivot_table(index='nifty_gap',columns='cl',values='oc',aggfunc=['mean','count'],observed=True).round(2))
# day-cluster bootstrap for cluster - alone (oc), equal weight per day
dm=E.groupby(['date','cl']).oc.mean().unstack()
rng=np.random.default_rng(1)
a=dm['alone'].dropna(); b=dm['cluster3+'].dropna()
obs=b.mean()-a.mean()
pool=pd.concat([a,b]).values.copy(); sims=[]
for _ in range(5000):
    rng.shuffle(pool); sims.append(pool[:len(b)].mean()-pool[len(b):].mean())
print(f"\nday-level: cluster {b.mean():.2f} (days {len(b)}) vs alone {a.mean():.2f} (days {len(a)}); diff {obs:.2f}; shuffle p(|d|>=) {np.mean(np.abs(sims)>=abs(obs)):.3f}")
# within cluster: market-wide days (Nifty bigup) vs sector-only
print('\ncluster days: share of gappers that close below open:')
print(E[E.cl=='cluster3+'].groupby('nifty_gap',observed=True).oc.apply(lambda x:((x<0).mean()).round(2)))
# cluster size and gap size
E['gapb']=pd.cut(E.gap,[3,5,8,20])
print(E.pivot_table(index='gapb',columns='cl',values='oc',aggfunc='mean',observed=True).round(2))
# GAPFADE short P&L after cost 0.1% (short open, cover close), per trade
E['short']=-E.oc-0.1
print('\nshort P&L mean by cl:',E.groupby('cl').short.mean().round(3).to_dict())
E.to_csv('/home/claude/market-data/study/research/r256_gap_cluster/events.csv.gz',index=False)
print('\nFLAT-Nifty days (sector-only cluster) by era:')
F=E[E.nifty_gap=='flat']
print(F.pivot_table(index='era',columns='cl',values=['oc','n5x'],aggfunc='mean',observed=True).round(2))
print(F.pivot_table(index='era',columns='cl',values='oc',aggfunc='count',observed=True))
dmf=F.groupby(['date','cl']).oc.mean().unstack(); a=dmf['alone'].dropna(); b=dmf['cluster3+'].dropna(); obs=b.mean()-a.mean()
pool=pd.concat([a,b]).values.copy(); sims=[]
for _ in range(5000):
    rng.shuffle(pool); sims.append(pool[:len(b)].mean()-pool[len(b):].mean())
print(f"flat days: cluster {b.mean():.2f} ({len(b)} days) vs alone {a.mean():.2f}; diff {obs:.2f} p {np.mean(np.abs(sims)>=abs(obs)):.3f}")
for era in ['2013-19','2020-26']:
    x=F[F.era==era]; dd=x.groupby(['date','cl']).oc.mean().unstack()
    print(era,'cluster',round(dd['cluster3+'].mean(),2),'alone',round(dd['alone'].mean(),2),'days',dd['cluster3+'].notna().sum())
# winners vs losers inside flat clusters: which circumstance? gap size, prior 20d move
