# r182 (i213, 7 Dec 2026): Is "RBI hike day = banks UP" a new (post-2022) pattern?  Data: r170 events.csv (30 hikes 2007-2026)
# + base-rate check: PSU bank (SBIN,BANKBARODA,PNB,CANBK) daily excess vs Nifty in each era (bull-run confound).
# Rule written before: compare hike-day excess minus that era's average daily excess; permutation p; n small -> UNCLEAR max.
import pandas as pd, numpy as np
U='/home/claude/u500/u1000/daily/'
def st(s):
    d=pd.read_csv(U+s+'.csv.gz',index_col='date',parse_dates=True); d=d[~d.index.duplicated()].sort_index(); return d.adj.where(d.adj>0)
n=pd.read_csv('/home/claude/market-data/data/NIFTY.csv',index_col='date',parse_dates=True).close; n=n[~n.index.duplicated()].sort_index()
P=pd.DataFrame({s:st(s) for s in ['SBIN','BANKBARODA','PNB','CANBK']}).reindex(n.index)
ex=(P.pct_change(fill_method=None).mean(axis=1)-n.pct_change())*100
print('PSU daily base excess 2007-21 %.3f | 2022-26 %.3f | 2022-23 %.3f'%(ex[:'2021'].mean(),ex['2022':].mean(),ex['2022':'2023'].mean()))
e=pd.read_csv('../r170_rbi_surprise_sectors/events.csv',parse_dates=['date'])
e['own']=[ex.get(d,np.nan) for d in e.date]
e['post']=e.date>='2022-01-01'
# add 4 Dec 2026 (EXP? = SURPRISE 50bp) if data exists
print(e.groupby(['post','type'])['own'].agg(['mean','count']).round(2))
for post,g in e.groupby('post'):
    base=ex['2022':] if post else ex['2007':'2021']
    rng=np.random.default_rng(1); sims=np.array([rng.choice(base.dropna().values,len(g)).mean() for _ in range(5000)])
    print('post' if post else 'pre', 'hike-day PSU excess %.2f, base %.2f, p_high %.3f, p_low %.3f'%(g.own.mean(),base.mean(),(sims>=g.own.mean()).mean(),(sims<=g.own.mean()).mean()))
