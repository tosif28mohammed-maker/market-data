"""r329b — r329 ka doosra kona: dev-only. 5 hisse (quintile) ka agla-mahina excess (EW se, bina kharch), daur, bazaar ki haalat, rank-shuffle; aur coverage saal-war."""
import sys;sys.argv=['x']
from r329 import *
res=pd.read_pickle('/tmp/r329.pkl');n2=pd.read_csv(RT+'/data/NIFTY.csv',parse_dates=['date']).drop_duplicates('date').set_index('date').sort_index().close;up=(n2>n2.rolling(200).mean()).reindex(D).ffill()
print('RELIANCE',feat('RELIANCE',pd.Timestamp('2023-12-29')),'TCS',feat('TCS',pd.Timestamp('2023-12-29')),'SBIN',feat('SBIN',pd.Timestamp('2020-02-28')))
for lab,(N,ew,NB_,S) in res.items():
    T={q:[] for q in ('EY','STAB','GROW','QV','COMBO','COMBO+QV')};ix=[];cv={}
    for i in S:
        j=min(i+22,len(D)-1)
        if D[j]>=HO: continue
        c=S[i]['EY'].index;fr=(If.iloc[j][c]/If.iloc[i+1][c]-1);ix.append(i);cv.setdefault(D[i].year,[]).append(len(c))
        for q in T: z=S[i][q];z=z[z.index.isin(fr.dropna().index)];b=pd.qcut(z.rank(method='first'),5,labels=False);x=fr[z.index];T[q].append((x.groupby(b).mean()-x.mean()).values*100)
    u=up.iloc[ix].values.astype(bool);y=D[ix].year;print('\n',lab,'share/saal',{k:int(np.mean(v)) for k,v in cv.items()})
    t=lambda v:f"{v.mean():+.2f}(t{v.mean()/v.std()*len(v)**.5:.1f})"
    for q,v in T.items(): v=np.array(v);ls=v[:,4]-v[:,0];print(f"{q:9s} Q1..Q5 {v.mean(0).round(2)} | Q1 {t(v[:,0])} Q5 {t(v[:,4])} Q5-Q1 {t(ls)} | 17-19 {t(ls[y<2020])} 20-21 {t(ls[(y>=2020)&(y<2022)])} 22-24 {t(ls[y>=2022])} | Nifty>200 {t(ls[u])} <200 {t(ls[~u])}")
