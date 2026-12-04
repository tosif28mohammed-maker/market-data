# r171 (4 Dec 2026, idea i188): US tariff news on India -> US-exposed exporter baskets (jugaad, small n)
# RULE (written before results): reaction day d0 (first NSE session after news). Basket EW minus EW of all u1000 (liq D out).
#  d0 = close(d0-1)->close(d0); f1/f5/f20 from d0 close (tradable). NEG = tariff raised/threatened, POS = relief/deal.
#  dates from memory + Feb 2026 deal confirmed by WebSearch (Bloomberg/White House 3 Feb 2026). n tiny -> only direction/size, no trade rule.
import pandas as pd, numpy as np, glob, os, json
OUT=os.path.dirname(os.path.abspath(__file__))
liq=pd.read_csv('/home/claude/market-data/study/results/liq_all.csv').set_index('symbol').liquidity.str[0]
def load(f):
    d=pd.read_csv(f,usecols=['date','adj'],index_col='date',parse_dates=True); d=d[~d.index.duplicated()]
    return d.adj.where(d.adj>0)
A={}
for f in glob.glob('/home/claude/u500/u1000/daily/*.csv.gz'):
    s=os.path.basename(f)[:-7]
    if liq.get(s,'A')=='D': continue
    a=load(f); a=a[a.index>='2024-06-01']
    if len(a)>100: A[s]=a
A=pd.DataFrame(A).sort_index(); R=A.pct_change(fill_method=None); R=R.where(R.abs()<0.4); EW=R.mean(axis=1)
B={'Textile':['WELSPUNLIV','GOKEX','KPRMILL','TRIDENT','ARVIND','VTL','SIYSIL'],'Seafood':['AVANTIFEED','APEX','COASTCORP'],
   'AutoParts':['BHARATFORG','SONACOMS','MOTHERSON','SUPRAJIT','SFL'],'Gems':['GOLDIAM','VAIBHAVGBL']}
X={}
for b,m in B.items():
    rs=[]
    for s in m:
        f=f'/home/claude/u500/u1000/daily/{s}.csv.gz'
        if not os.path.exists(f): f=f'/home/claude/u500/u2000/daily/{s}.csv.gz'
        if not os.path.exists(f) or liq.get(s,'A')=='D': continue
        r=load(f).reindex(A.index).pct_change(fill_method=None); rs.append(r.where(r.abs()<0.4))
    X[b]=pd.concat(rs,axis=1).mean(axis=1)-EW
X=pd.DataFrame(X); X['ALL4']=X.mean(axis=1)
EV=[('2025-04-03','NEG','US 26% reciprocal (2 Apr)'),('2025-04-11','POS','90-din pause'),('2025-07-31','NEG','25% + penalty (30 Jul)'),
    ('2025-08-07','NEG','extra 25% -> 50% (6 Aug)'),('2025-08-27','NEG','50% lagu (pehle se pata)'),('2025-09-10','POS','Trump: baat-cheet jaari (9 Sep)'),
    ('2026-02-03','POS','Deal: tariff 18% (2 Feb)')]
def fwd(x,k): return (1+x.fillna(0)).rolling(k).apply(np.prod,raw=True).shift(-k)-1
rows=[]
for d,t,w in EV:
    d=A.index[A.index.searchsorted(pd.Timestamp(d))]
    r=dict(date=str(d.date()),type=t,what=w)
    for b in X:
        r[b+'_d0']=round(X[b][d]*100,2); 
        for k in (5,20): v=fwd(X[b],k)[d]; r[f'{b}_f{k}']=round(v*100,2) if pd.notna(v) else None
    rows.append(r)
T=pd.DataFrame(rows); T.to_csv(f'{OUT}/events.csv',index=False)
pd.set_option('display.width',250); print(T[['date','type']+[c for c in T if c.startswith('ALL4') or c.endswith('_d0')]].to_string())
print(T.groupby('type')[[c for c in T if c.startswith('ALL4') or c.endswith('_f20')]].mean().round(2).to_string())
# chance: random-day ALL4 |d0| distribution
base=X['ALL4'].dropna(); print('ALL4 daily sd',round(base.std()*100,2),' 20d fwd sd',round(fwd(X['ALL4'],20).dropna().std()*100,2))
