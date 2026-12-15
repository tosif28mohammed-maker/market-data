"""r273 (15 Dec 2026): office-PC local-AI batch (14-15 Dec reads), testable claims on NIFTY/BANKNIFTY (Kaggle 1-min 2015-2026).
RULES WRITTEN BEFORE RESULTS:
 A HMA  [z2Lydo9p7N4]: Hull MA on 60-min close; long when close crosses above HMA, exit (and short in mirror test) on cross below. n=9/20/50 (period not given).
 B ST   [YMiNBYBZhzM]: Supertrend(11,2.9) on 60-min and daily; long while up, short while down (and long-only). Exit/flip at bar close.
 C MID  [i2HcxV92Bv8 Quantpedia, S&P]: short 11:00-12:00, long 12:00-14:00 (index level). Measure each window daily.
 D FC   [NxhzUWzXGKE]: first 15-min candle green -> long 9:30->15:15, red -> short.
Cost 2 pts NIFTY / 5 pts BANKNIFTY per round trip (futures proxy). Placebo: 300 sims, random direction same holds (A,B) / sign-shuffle (C,D).
Eras 2015-18 / 2019-22 / 2023-26 / last 6m. Bar: beat placebo 95pct, + all eras, net>0 after cost."""
import numpy as np,pandas as pd
R='/home/claude/market-data/data/intraday_long/'
rng=np.random.default_rng(273)
COST={'NIFTY':2.0,'BANKNIFTY':5.0}
FILES={'NIFTY':'NIFTY50_1min_2015_2026.csv.gz','BANKNIFTY':'BANKNIFTY_1min_2015_2026.csv.gz'}
def wma(s,n):
    w=np.arange(1,n+1); return s.rolling(n).apply(lambda x:(x*w).sum()/w.sum(),raw=True)
def hma(s,n): return wma(2*wma(s,n//2)-wma(s,n),int(np.sqrt(n)))
def supertrend(h,l,c,n,m):
    tr=pd.concat([h-l,(h-c.shift()).abs(),(l-c.shift()).abs()],axis=1).max(axis=1)
    atr=tr.ewm(alpha=1/n,adjust=False).mean(); mid=(h+l)/2
    ub=(mid+m*atr).values; lb=(mid-m*atr).values; C=c.values; d=np.ones(len(c)); fu=ub.copy(); fl=lb.copy()
    for i in range(1,len(c)):
        fu[i]=ub[i] if (ub[i]<fu[i-1] or C[i-1]>fu[i-1]) else fu[i-1]
        fl[i]=lb[i] if (lb[i]>fl[i-1] or C[i-1]<fl[i-1]) else fl[i-1]
        d[i]=1 if C[i]>fu[i-1] else (-1 if C[i]<fl[i-1] else d[i-1])
    return pd.Series(d,index=c.index)
def era(t):
    y=t.year; return '2015-18' if y<=2018 else ('2019-22' if y<=2022 else '2023-26')
def pos_trades(C,idx,pos,cost,longonly=False):
    """pos series (+1/-1) at bar close; trade from change to next change."""
    P=pos.values.copy()
    if longonly: P=np.where(P>0,1,0)
    out=[];start=None
    for i in range(1,len(P)):
        if P[i]!=P[i-1]:
            if start is not None and P[start]!=0:
                out.append((idx[start],P[start]*(C[i]-C[start])-cost,i-start,P[start]))
            start=i
    return pd.DataFrame(out,columns=['t','pts','bars','dir'])
def report(name,tr,C,cost,last):
    if len(tr)==0: print(name,'no trades'); return
    sims=[]
    holds=tr.bars.values; n=len(C)
    for _ in range(300):
        st=rng.integers(0,n-holds.max()-1,len(holds)); dr=rng.choice([-1,1],len(holds)) if (tr.dir<0).any() else np.ones(len(holds))
        sims.append(np.mean(dr*(C[st+holds]-C[st])-cost))
    sims=np.array(sims); m=tr.pts.mean()
    e=tr.groupby(tr.t.map(era)).pts.agg(['count','mean'])
    l6=tr[tr.t>=last-pd.DateOffset(months=6)].pts
    print(f" {name}: n={len(tr)} net/trade={m:.1f}pts sum={tr.pts.sum():.0f} win={100*(tr.pts>0).mean():.0f}% bars={tr.bars.mean():.1f} | placebo avg {sims.mean():.1f} 95pct {np.percentile(sims,95):.1f} pctile {100*(sims<m).mean():.0f}")
    print('   eras:',' '.join(f"{k}:{int(r['count'])}/{r['mean']:.1f}" for k,r in e.iterrows()),f"| last6m {len(l6)}/{l6.mean() if len(l6) else float('nan'):.1f}")
for IDX,f in FILES.items():
    m=pd.read_csv(R+f,parse_dates=['date']); m['hm']=m.date.dt.hour*100+m.date.dt.minute; m=m[(m.hm>=915)&(m.hm<1530)].set_index('date')
    cost=COST[IDX]; last=m.index.max()
    print(f"\n===== {IDX} {m.index.min().date()} -> {last.date()} =====")
    h1=m[['open','high','low','close']].resample('60min',offset='15min').agg({'open':'first','high':'max','low':'min','close':'last'}).dropna()
    C=h1.close.values; idx=h1.index
    bh=(C[-1]-C[0])/len(h1)
    print(f" (buy-hold drift per 60m bar {bh:.2f} pts)")
    for n in [9,20,50]:
        hm=hma(h1.close,n); pos=pd.Series(np.where(h1.close>hm,1,-1),index=idx); pos[hm.isna()]=0
        report(f'A HMA{n} long/short',pos_trades(C,idx,pos,cost),C,cost,last)
        report(f'A HMA{n} long-only ',pos_trades(C,idx,pos,cost,True),C,cost,last)
    st=supertrend(h1.high,h1.low,h1.close,11,2.9)
    report('B ST(11,2.9) 60m L/S',pos_trades(C,idx,st,cost),C,cost,last)
    report('B ST(11,2.9) 60m long',pos_trades(C,idx,st,cost,True),C,cost,last)
    d1=m[['open','high','low','close']].resample('D').agg({'open':'first','high':'max','low':'min','close':'last'}).dropna()
    std=supertrend(d1.high,d1.low,d1.close,11,2.9)
    report('B ST(11,2.9) daily L/S',pos_trades(d1.close.values,d1.index,std,cost),d1.close.values,cost,last)
    report('B ST(11,2.9) daily long',pos_trades(d1.close.values,d1.index,std,cost,True),d1.close.values,cost,last)
    # C, D windows
    g=m.groupby(m.index.normalize())
    def at(hhmm):
        s=m[m.hm==hhmm].close; s.index=s.index.normalize(); return s
    w=pd.DataFrame({'c1100':at(1059),'c1200':at(1159),'c1400':at(1359),'c930':at(929),'o':g.open.first(),'c1515':at(1514)}).dropna()
    w['short11_12']=-(w.c1200-w.c1100); w['long12_14']=w.c1400-w.c1200
    w['fc']=np.sign(w.c930-w.o)*(w.c1515-w.c930)
    for col,lab in [('short11_12','C short 11-12'),('long12_14','C long 12-14'),('fc','D 1st15m dir 9:30->15:15')]:
        x=w[col]; net=x-cost
        sims=[np.mean(rng.choice([-1,1],len(x))*x.values) for _ in range(300)]
        ee=x.groupby(x.index.map(era)).mean()
        l6=x[x.index>=last-pd.DateOffset(months=6)]
        print(f" {lab}: days={len(x)} gross={x.mean():.2f} net={net.mean():.2f} t={x.mean()/x.std()*np.sqrt(len(x)):.1f} up%={100*(x>0).mean():.0f} | signshuffle 95pct {np.percentile(sims,95):.2f} | eras "+' '.join(f"{k}:{v:.2f}" for k,v in ee.items())+f" | last6m {l6.mean():.2f}")
