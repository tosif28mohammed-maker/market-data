# r125b side check (written before looking): paper TOP5(min2) split by Nifty above/below 200DMA (prev close) and by Nifty gap; halves; permutation.
import numpy as np, pandas as pd
R0='/home/claude/market-data'
T=pd.read_csv('h1_trades.csv',parse_dates=['day'])
N=pd.read_csv(R0+'/data/NIFTY.csv',parse_dates=[0]); N.columns=['date','open','high','low','close','adj','vol']; N=N.set_index('date').sort_index()
N['a200']=N.close.shift(1)>N.close.rolling(200).mean().shift(1); N['ngap']=(N.open/N.close.shift(1)-1)*100
T['a200']=T.day.map(N.a200); T['ngap']=T.day.map(N.ngap); T['half']=np.where(T.day<'2025-05-15','H1','H2')
T['rk']=T.groupby('day').gap.rank(ascending=False,method='first'); K=T[T.rk<=5].copy()
def perm(m,v,k=5000):
    rng=np.random.default_rng(11); real=v[m].mean()-v[~m].mean()
    sims=np.array([v[p].mean()-v[~p].mean() for p in (rng.permutation(m) for _ in range(k))]); return round(real,3), round(np.mean(np.abs(sims)>=abs(real)),4)
# day-level permutation (trades in same day are not independent)
D=K.groupby('day').agg(p1=('p1','mean'),p2=('p2','mean'),a200=('a200','first'),ngap=('ngap','first'),half=('half','first'))
for pc in ['p1','p2']:
    print('==',pc)
    print(D.groupby(['a200','half'])[pc].agg(['count','mean']).round(3).unstack().to_string())
    print(' day-level perm below200 vs above:',perm((~D.a200.astype(bool)).values,D[pc].values))
    D['nb']=pd.cut(D.ngap,[-99,-0.3,0.3,99],labels=['N<=-0.3','flat','N>+0.3'])
    print(D.groupby(['nb','half'],observed=True)[pc].agg(['count','mean']).round(3).unstack().to_string())
    print(' perm N>+0.3 vs rest:',perm((D.nb=='N>+0.3').values,D[pc].values))
# 5m exact (r107 trades.csv + Nifty 200DMA)
X=pd.read_csv(R0+'/study/research/r107_gapfade_rs/trades.csv',parse_dates=['d']); X=X[X.top5]
X['a200']=X.d.map(N.a200); print('5m exact top5 Aug-Nov26 by a200:',X.groupby('a200').pnl.agg(['count','mean']).round(3).to_dict())
print('Nifty below 200DMA days in 2023-11..2026-11:', int((~N.a200.loc['2023-11-20':'2026-11-02'].astype(bool)).sum()))
