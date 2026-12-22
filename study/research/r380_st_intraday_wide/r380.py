"""r380 (22 Dec 2026 source run): TradingQnA/AnaKiy (22 Dec) claim: on indices, intraday Supertrend (14,5) and (20,5)
were the only rules near profit factor 1.1 (134 days, 1-min, 0.1% cost). RULES WRITTEN BEFORE RESULTS:
 Supertrend(n,m) on 1-min and 5-min NIFTY / BANKNIFTY index (Kaggle 1-min 2015-2026, futures proxy).
 Intraday only: hold ST direction (long/short) from 09:20 to 15:15, flip on ST change, flat at 15:15.
 Cost 2 pts NIFTY / 5 pts BANKNIFTY per round trip; robustness = 1-bar delay + 2x cost. Also long-only.
 DEV = up to 2024-06-30 ONLY (holdout 2024-07+ opened only if DEV passes: PF>=1.1 after cost, t>=3, all eras +).
 Portfolio: daily pts / index close = 1x notional daily return -> CAGR, maxDD, worst year vs buy-hold index."""
import numpy as np,pandas as pd,sys
sys.path.insert(0,'/home/claude/market-data/study/research/r273_local_ai_intraday')
R='/home/claude/market-data/data/intraday_long/'
COST={'NIFTY':2.0,'BANKNIFTY':5.0}
FILES={'NIFTY':'NIFTY50_1min_2015_2026.csv.gz','BANKNIFTY':'BANKNIFTY_1min_2015_2026.csv.gz'}
DEV_END=pd.Timestamp('2024-06-30 23:59')
def supertrend(h,l,c,n,m):
    tr=np.maximum.reduce([h-l,np.abs(h-np.r_[c[0],c[:-1]]),np.abs(l-np.r_[c[0],c[:-1]])])
    atr=pd.Series(tr).ewm(alpha=1/n,adjust=False).mean().values; mid=(h+l)/2
    ub=mid+m*atr; lb=mid-m*atr; d=np.ones(len(c)); fu=ub.copy(); fl=lb.copy()
    for i in range(1,len(c)):
        fu[i]=ub[i] if (ub[i]<fu[i-1] or c[i-1]>fu[i-1]) else fu[i-1]
        fl[i]=lb[i] if (lb[i]>fl[i-1] or c[i-1]<fl[i-1]) else fl[i-1]
        d[i]=1 if c[i]>fu[i-1] else (-1 if c[i]<fl[i-1] else d[i-1])
    return d
def trades(C,idx,P,cost):
    out=[];start=None
    for i in range(1,len(P)):
        if P[i]!=P[i-1]:
            if start is not None and P[start]!=0: out.append((idx[start],P[start]*(C[i]-C[start])-cost,P[start],C[start]))
            start=i
    return pd.DataFrame(out,columns=['t','pts','dir','px'])
def era(t): return '2015-18' if t.year<=2018 else ('2019-22' if t.year<=2022 else '2023-24H1')
def port(tr,close_d):
    d=tr.groupby(tr.t.dt.normalize()).pts.sum()
    r=(d/close_d.reindex(d.index)).reindex(close_d.index).fillna(0)
    eq=(1+r).cumprod(); yrs=len(r)/250; cagr=eq.iloc[-1]**(1/yrs)-1; dd=(eq/eq.cummax()-1).min()
    yr=r.groupby(r.index.year).apply(lambda x:(1+x).prod()-1)
    return cagr,dd,yr.min()
for IDX,f in FILES.items():
    m=pd.read_csv(R+f,parse_dates=['date']); m['hm']=m.date.dt.hour*100+m.date.dt.minute
    m=m[(m.hm>=915)&(m.hm<1530)&(m.date<=DEV_END)].set_index('date')
    cd=m.close.resample('D').last().dropna()
    bh=cd.iloc[-1]/cd.iloc[0]; yrs=len(cd)/250; bdd=(cd/cd.cummax()-1).min()
    print(f"\n===== {IDX} DEV {m.index.min().date()} -> {m.index.max().date()} | buy-hold CAGR {100*(bh**(1/yrs)-1):.1f}% maxDD {100*bdd:.0f}% =====")
    for tf in ['1min','5min']:
        b=m if tf=='1min' else m[['open','high','low','close']].resample('5min').agg({'open':'first','high':'max','low':'min','close':'last'}).dropna()
        hm=(b.index.hour*100+b.index.minute).values; inday=(hm>=920)&(hm<1515)
        newday=np.r_[True,b.index.normalize()[1:]!=b.index.normalize()[:-1]]
        for n,mm in [(14,5),(20,5),(10,3)]:
            d=supertrend(b.high.values,b.low.values,b.close.values,n,mm)
            for lab,dl,cm,lo in [('base',0,1,False),('delay+2xcost',1,2,False),('long-only',0,1,True)]:
                dd_=np.r_[np.zeros(dl),d[:len(d)-dl]] if dl else d
                P=np.where(inday,dd_,0)
                if lo: P=np.where(P>0,1,0)
                tr=trades(b.close.values,b.index,P,cm*COST[IDX])
                x=tr.pts; w=x[x>0].sum(); l=-x[x<0].sum(); pf=w/l if l else np.nan
                t=x.mean()/x.std()*np.sqrt(len(x))
                e=tr.groupby(tr.t.map(era)).pts.mean()
                cg,mdd,wy=port(tr,cd)
                print(f" {tf} ST({n},{mm}) {lab:13s} n={len(tr):6d} net/tr={x.mean():6.2f}pts PF={pf:.2f} t={t:5.1f} win={100*(x>0).mean():.0f}% | eras "+' '.join(f"{k}:{v:.1f}" for k,v in e.items())+f" | port CAGR {100*cg:.1f}% maxDD {100*mdd:.0f}% worstYr {100*wy:.0f}%")
