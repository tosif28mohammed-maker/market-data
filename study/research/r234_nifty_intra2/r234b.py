"""r234 Nifty intraday batch 2 (1-min 2015-May 2026, cost 2 pts).
A AI-4A9E44 1h triple EMA 30>50>100 (continuous hourly series) + break of structure: hourly close > prior 10-bar swing high -> long next bar open-ish (close), SL = 10-bar swing low, target 2R, max 5 days (positional on hourly).  Shorts mirror.
B AI-E3C8F0 9:15-9:30 me fresh long mat lo: long entry at 9:16 vs 9:31 -> close 15:15 (pts); plus average 'entry slippage' (price at 9:31 minus 9:16).
C AI-A3F99C prev-day low (support) break: first 5m close below PDL (9:20-14:00) -> short, SL = breakout candle high, target 45 pts, 15:15."""
import numpy as np,pandas as pd
rng=np.random.default_rng(7)
R='/home/claude/market-data'
m=pd.read_csv(f'{R}/data/intraday_long/NIFTY50_1min_2015_2026.csv.gz',parse_dates=['date']).rename(columns={'date':'time'})
m['d']=m.time.dt.normalize(); m['hm']=m.time.dt.hour*100+m.time.dt.minute; m=m[(m.hm>=915)&(m.hm<1530)].reset_index(drop=True)
def bars(freq):
    b=m.set_index('time').groupby('d').resample(freq,origin='start_day',offset='9h15min').agg({'open':'first','high':'max','low':'min','close':'last'}).dropna().reset_index()
    b['hm']=b.time.dt.hour*100+b.time.dt.minute; return b
def summ(x,lab,risk=None):
    x=pd.Series(x).dropna(); w=x[x>0]; lo=x[x<=0]
    print(f"{lab:40s} n{len(x):5d} avg {x.mean():+.2f} win {len(w)/len(x)*100:.0f}% ratio {w.mean()/-lo.mean():.2f} t {x.mean()/x.std()*np.sqrt(len(x)):.2f}")
H=bars('60min').reset_index(drop=True)
c=H.close; e30,e50,e100=[c.ewm(span=s,adjust=False).mean() for s in (30,50,100)]
sh=H.high.rolling(10).max().shift(1); sl=H.low.rolling(10).min().shift(1)
HH,LL,CC=H.high.values,H.low.values,c.values; res=[];yrs=[]; i=110
while i<len(H)-1:
    s=0
    if e30[i]>e50[i]>e100[i] and CC[i]>sh[i]: s=1; stop=sl[i]
    elif e30[i]<e50[i]<e100[i] and CC[i]<sl[i]: s=-1; stop=sh[i]
    if s==0: i+=1; continue
    e=CC[i]; risk=abs(e-stop)
    if risk<=0 or risk/e>0.03: i+=1; continue
    def sim(s):
        st=e-s*risk; tp=e+s*2*risk
        for k in range(i+1,min(i+36,len(H))):
            if (s==1 and LL[k]<=st) or (s==-1 and HH[k]>=st): return -1-2/risk,k
            if (s==1 and HH[k]>=tp) or (s==-1 and LL[k]<=tp): return 2-2/risk,k
        k=min(i+35,len(H)-1); return s*(CC[k]-e)/risk-2/risk,k
    r,k=sim(s); ro,_=sim(-s); rr,_=sim(int(rng.choice([1,-1])))
    res.append((r,ro,rr)); yrs.append(H.time[i].year); i=k+1
X=pd.DataFrame(res,columns=['real','opp','rnd'])
for c in X: print(f"r234b {c:5s} n{len(X)} avg {X[c].mean():+.3f}R t {X[c].mean()/X[c].std()*np.sqrt(len(X)):.2f}")
