"""r211: intra paper TRENDDAY (f71) on h1 3 years (Nov 2023-Nov 2026): at 10:15 (first hour done) Nifty >= +0.5% from open and >=70% core stocks above
their open -> buy strongest core stock (first-hour ret <= 4%) at 10:15 open; mirror short (<= -0.5%, <=30%). Stop 1% (paper uses min(1%, VWAP) capped 2%),
exit day close (paper 15:10). Cost 0.1%. Variants: stop 1/2%/none; pick strongest vs weakest-same-side vs median; Nifty future proxy instead of stock."""
import os,sys,numpy as np,pandas as pd
R='/home/claude/market-data'; sys.path.insert(0,R+'/scripts')
from fetch_list import TICKERS
core=[k for k,v in TICKERS.items() if k not in ('NIFTY','INDIAVIX','BANKNIFTY') and v.endswith('.NS')]
H='/home/claude/ih/intra/h1'
def ld(s):
    f=f'{H}/{s}.csv.gz'
    if not os.path.exists(f): return None
    z=pd.read_csv(f,parse_dates=[0]); z.columns=['time','open','high','low','close','vol']; z=z.dropna(); z['d']=z.time.dt.normalize(); return z
N=ld('NIFTY'); S={s:ld(s) for s in core}; S={k:v for k,v in S.items() if v is not None}; print('core with h1',len(S))
G={s:dict(tuple(z.groupby('d'))) for s,z in S.items()}
rows=[]
for d,n in N.groupby('d'):
    if len(n)<6 or n.time.iloc[0].strftime('%H:%M')!='09:15': continue
    nm=(n.close.iloc[0]/n.open.iloc[0]-1)*100; nside=1 if nm>=0.5 else (-1 if nm<=-0.5 else 0)
    if not nside: continue
    rets={}
    for s,g in G.items():
        b=g.get(d)
        if b is None or len(b)<6 or b.time.iloc[0].strftime('%H:%M')!='09:15': continue
        rets[s]=(b.close.iloc[0]/b.open.iloc[0]-1)*100
    if len(rets)<30: continue
    up=np.mean([v>0 for v in rets.values()])*100
    if not ((nside==1 and up>=70) or (nside==-1 and up<=30)): continue
    side=nside
    cand=sorted([(v*side,s) for s,v in rets.items() if v*side<=4])
    def res(s,stop):
        b=G[s][d]; e=b.open.iloc[1]; sp=e*(1-side*stop) if stop else None
        for h,l in zip(b.high.values[1:],b.low.values[1:]):
            if sp and ((side==1 and l<=sp) or (side==-1 and h>=sp)): return -stop*100-0.1
        return side*(b.close.iloc[-1]/e-1)*100-0.1
    strong=cand[-1][1]; weak=cand[0][1]; med=cand[len(cand)//2][1]
    ne=n.open.iloc[1]; nif=side*(n.close.iloc[-1]/ne-1)*100-0.01
    rows.append(dict(d=d,side=side,strong1=res(strong,0.01),strong2=res(strong,0.02),strongN=res(strong,None),weak1=res(weak,0.01),med1=res(med,0.01),nifty=nif))
X=pd.DataFrame(rows); X['half']=np.where(X.d<'2025-05-15','H1','H2')
for c in ['strong1','strong2','strongN','weak1','med1','nifty']:
    x=X[c]; w=x[x>0]; l=x[x<=0]
    print(f"{c:8s} n{len(x)} avg {x.mean():+.3f} win {(x>0).mean()*100:.0f}% ratio {w.mean()/-l.mean():.2f} | H1 {X[X.half=='H1'][c].mean():+.3f} H2 {X[X.half=='H2'][c].mean():+.3f} | long {X[X.side==1][c].mean():+.3f} short {X[X.side==-1][c].mean():+.3f}")
X.to_csv(f'{R}/study/research/r211_trendday/r211_trades.csv',index=False)
