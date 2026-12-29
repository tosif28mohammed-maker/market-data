# r518b: momentum-matched control for T2 (F&O inclusion run-up). For each event E: non-F&O u1000/u2000 stocks (liq not D) on same date
# in same prior-momentum quintile (return E-142..E-22) -> their E-22..E-1 and E-6..E-1 excess. Signal minus control.
import glob, os, numpy as np, pandas as pd
R='/home/claude/market-data/'; U='/home/claude/u500'; HO=pd.Timestamp('2024-07-01')
ev=pd.read_csv(R+'study/research/r518_etfmom_fno_bankstreak/fno_inclusion_events.csv',parse_dates=['E'])
F=pd.concat([pd.read_csv(f,usecols=['symbol','date']) for f in sorted(glob.glob('/home/claude/nseh/fo/*.csv.gz'))]); F['date']=pd.to_datetime(F.date)
infno=F.groupby('date').symbol.apply(set)
liq=pd.read_csv(R+'study/results/liq_all.csv'); bad=set(liq.loc[liq.liquidity.astype(str).str.startswith('D'),'symbol'])
A={}
for d in ('u1000','u2000'):
    for f in glob.glob(f'{U}/{d}/daily/*.csv.gz'):
        s=os.path.basename(f)[:-7]
        if s in bad or s in A: continue
        A[s]=pd.read_csv(f,parse_dates=['date'],usecols=['date','adj']).drop_duplicates('date').set_index('date').adj
PX=pd.DataFrame(A).loc['2009':].ffill(limit=3); idx=PX.index
N=pd.read_csv(R+'data/NIFTY.csv',parse_dates=['date']).drop_duplicates('date').set_index('date').close.reindex(idx).ffill()
out=[]
for _,e in ev.iterrows():
    if e.E not in idx: continue
    i=idx.get_loc(e.E); fn=infno.get(e.E,set())
    mom=PX.iloc[i-22]/PX.iloc[i-142]-1; mom=mom.dropna()
    if e.sym not in mom: continue
    q=pd.qcut(mom.rank(method='first'),5,labels=False); qs=q[e.sym]
    ctl=[s for s in q.index[q==qs] if s not in fn and s!=e.sym]
    nr=lambda p,k:N.iloc[i+k]/N.iloc[i+p]-1
    c22=(PX.iloc[i-1][ctl]/PX.iloc[i-22][ctl]-1).mean()-nr(-22,-1); c5=(PX.iloc[i-1][ctl]/PX.iloc[i-6][ctl]-1).mean()-nr(-6,-1)
    out.append(dict(E=e.E,sym=e.sym,q=qs,d22=e.pre-c22,d5=e.pre5-c5,nctl=len(ctl)))
o=pd.DataFrame(out); L=[f"T2 matched events {len(o)} (median controls {o.nctl.median():.0f}); mom quintile of included: {o.q.value_counts().sort_index().to_dict()}"]
for col in ('d22','d5'):
    for nm,m in [('DEV',o.E<HO),('HOLD',o.E>=HO)]:
        x=o[m][col]; L.append(f"  {col} {nm}: signal-minus-matched {x.mean()*100:+.2f}% t {x.mean()/x.std()*np.sqrt(len(x)):.1f} n{len(x)} hit {(x>0).mean()*100:.0f}%")
open(R+'study/research/r518_etfmom_fno_bankstreak/r518b_out.txt','w').write('\n'.join(L)); print('\n'.join(L))
