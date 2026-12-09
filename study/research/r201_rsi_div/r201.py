"""r201: DHAN-15 RSI divergence scalping on Nifty 2-min (Kaggle 1-min resampled), 2015-May 2026.
Pivot low = bar low lowest of +-3 bars (known 3 bars later). Bull div: new pivot low < previous pivot low (5-40 bars apart), RSI14 at new pivot > RSI at old, RSI(new)<40.
Entry: first 2-min close above pivot-bar high within 5 bars after confirmation; stop = pivot low - 1pt; target 1R/1.5R/2R or 15:15. Mirror for bear (RSI>60).
Window 9:30-14:45. Cost 2 pts. Also same-bar control: no-divergence pivot (lower low with lower RSI)."""
import numpy as np,pandas as pd
R='/home/claude/market-data'
m=pd.read_csv(f'{R}/data/intraday_long/NIFTY50_1min_2015_2026.csv.gz',parse_dates=['date']).rename(columns={'date':'time'})
m=m.set_index('time'); m=m[(m.index.hour*100+m.index.minute>=915)&(m.index.hour*100+m.index.minute<1530)]
b=m.resample('2min',origin='start_day',offset='15min').agg({'open':'first','high':'max','low':'min','close':'last'}).dropna().reset_index()
b['d']=b.time.dt.normalize(); b['hm']=b.time.dt.hour*100+b.time.dt.minute
def rsi(c,n=14):
    d=c.diff(); u=d.clip(lower=0).ewm(alpha=1/n,adjust=False).mean(); v=(-d.clip(upper=0)).ewm(alpha=1/n,adjust=False).mean(); return 100-100/(1+u/v)
b['rsi']=rsi(b.close)
COST=2.0; rows=[]
for d,z in b.groupby('d'):
    z=z.reset_index(drop=True)
    if len(z)<150: continue
    H,L,C,HM,RS=z.high.values,z.low.values,z.close.values,z.hm.values,z.rsi.values
    pl=[];ph=[]; busy=-1
    for i in range(3,len(z)-3):
        conf=i+3
        if L[i]==L[i-3:i+4].min(): 
            for kind,cond in (('div',lambda o: L[i]<L[o] and RS[i]>RS[o] and RS[i]<40),('nodiv',lambda o: L[i]<L[o] and RS[i]<=RS[o] and RS[i]<40)):
                old=[o for o in pl if 5<=i-o<=40]
                if old and cond(old[-1]) and conf>busy and 930<=HM[conf]<=1445:
                    for q in range(conf,min(conf+5,len(z)-1)):
                        if C[q]>H[i]:
                            e=C[q]; stop=L[i]-1; risk=e-stop
                            for tg in (1,1.5,2,None):
                                tp=e+tg*risk if tg else None; res=None
                                for k in range(q+1,len(z)):
                                    if L[k]<=stop: res=-risk-COST; break
                                    if tp and H[k]>=tp: res=tg*risk-COST; break
                                    if HM[k]>=1515: res=C[k]-e-COST; break
                                if res is None: res=C[-1]-e-COST
                                rows.append(dict(d=d,kind=kind,s=1,tg=str(tg),pts=res,R=res/risk,risk=risk))
                            if kind=='div': busy=q+10
                            break
            pl.append(i)
        if H[i]==H[i-3:i+4].max():
            for kind,cond in (('div',lambda o: H[i]>H[o] and RS[i]<RS[o] and RS[i]>60),('nodiv',lambda o: H[i]>H[o] and RS[i]>=RS[o] and RS[i]>60)):
                old=[o for o in ph if 5<=i-o<=40]
                if old and cond(old[-1]) and conf>busy and 930<=HM[conf]<=1445:
                    for q in range(conf,min(conf+5,len(z)-1)):
                        if C[q]<L[i]:
                            e=C[q]; stop=H[i]+1; risk=stop-e
                            for tg in (1,1.5,2,None):
                                tp=e-tg*risk if tg else None; res=None
                                for k in range(q+1,len(z)):
                                    if H[k]>=stop: res=-risk-COST; break
                                    if tp and L[k]<=tp: res=tg*risk-COST; break
                                    if HM[k]>=1515: res=e-C[k]-COST; break
                                if res is None: res=e-C[-1]-COST
                                rows.append(dict(d=d,kind=kind,s=-1,tg=str(tg),pts=res,R=res/risk,risk=risk))
                            if kind=='div': busy=q+10
                            break
            ph.append(i)
X=pd.DataFrame(rows); X['era']=pd.cut(X.d.dt.year,[2014,2018,2021,2024,2027],labels=['15-18','19-21','22-24','25-26'])
g=X.groupby(['kind','tg']).agg(n=('R','size'),avgR=('R','mean'),pts=('pts','mean'),win=('R',lambda x:(x>0).mean()*100),risk=('risk','median')).round(3)
print(g.to_string()); print(X.groupby(['kind','tg','era'],observed=True).R.mean().round(3).unstack().to_string())
X.to_csv(f'{R}/study/research/r201_rsi_div/r201_trades.csv',index=False)
