# r092 (28 Nov): RBI hike DECISION days (dates/sizes from memory, standard RBI history; off-cycle marked) -> Nifty/BankNifty
# -5..0 (run-up) and day0 close -> +1/+5/+10/+20. RULE before results: compare >=50bp vs <50bp, off-cycle (surprise) vs scheduled;
# baseline = all days; chance = 2000 random date sets of same size.
import pandas as pd,numpy as np
H=[('2008-06-11',25,1),('2008-06-24',50,1),('2008-07-29',50,0),('2010-03-19',25,1),('2010-04-20',25,0),('2010-07-02',25,1),('2010-07-27',25,0),
('2010-09-16',25,0),('2010-11-02',25,0),('2011-01-25',25,0),('2011-03-17',25,0),('2011-05-03',50,0),('2011-06-16',25,0),('2011-07-26',50,0),
('2011-09-16',25,0),('2011-10-25',25,0),('2013-09-20',25,0),('2013-10-29',25,0),('2014-01-28',25,0),('2018-06-06',25,0),('2018-08-01',25,0),
('2022-05-04',40,1),('2022-06-08',50,0),('2022-08-05',50,0),('2022-09-30',50,0),('2022-12-07',35,0),('2023-02-08',25,0)]
def px(n):
    d=pd.read_csv(f'data/{n}.csv',parse_dates=['date']).set_index('date'); c=d['adj'].where(d['adj']>0,d['close']); return c[~c.index.duplicated()].sort_index()
out=[]
for nm in ['NIFTY','BANKNIFTY']:
    c=px(nm); ix=c.index
    def win(d0,a,b):
        i=ix.searchsorted(pd.Timestamp(d0)); 
        return (c.iloc[i+b]/c.iloc[i+a]-1)*100 if i+b<len(ix) and i+a>=0 else np.nan
    W={'pre5':(-6,-1),'d0':(-1,0),'+1':(0,1),'+5':(0,5),'+10':(0,10),'+20':(0,20)}
    rows=[]
    for d,s,off in H: rows.append(dict(d=d,size=s,off=off,**{k:win(d,*v) for k,v in W.items()}))
    T=pd.DataFrame(rows)
    base={k:np.nanmean([win(ix[i],*v) for i in range(30,len(ix)-25,3)]) for k,v in W.items()}
    rng=np.random.default_rng(0); sims={k:[] for k in W}
    cand=ix[30:len(ix)-25]
    for _ in range(2000):
        pick=rng.choice(cand,len(H),replace=False)
        for k,v in W.items(): sims[k].append(np.nanmean([win(p,*v) for p in pick]))
    print(f'\n== {nm} N{len(T)}')
    print(' ALL      ', {k:round(T[k].mean(),2) for k in W})
    print(' >=50bp   ', {k:round(T[T['size']>=50][k].mean(),2) for k in W}, 'N',(T['size']>=50).sum())
    print(' <50bp    ', {k:round(T[T['size']<50][k].mean(),2) for k in W})
    print(' off-cycle', {k:round(T[T.off==1][k].mean(),2) for k in W}, 'N',T.off.sum())
    print(' 2022-23  ', {k:round(T[T.d>='2022'][k].mean(),2) for k in W})
    print(' base     ', {k:round(v,2) for k,v in base.items()})
    print(' p(random>=ALL)', {k:round((np.array(sims[k])>=T[k].mean()).mean(),3) for k in W})
    print(' hit% +5 >0:', round((T['+5']>0).mean()*100), ' +20>0:', round((T['+20']>0).mean()*100))
    T['idx']=nm; out.append(T)
pd.concat(out).round(2).to_csv('study/research/r092_rbi_hike_days/events.csv',index=False)
print(pd.concat(out)[lambda x:x.idx=='BANKNIFTY'].round(1).to_string())
