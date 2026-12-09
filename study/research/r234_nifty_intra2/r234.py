"""r234 Nifty intraday batch 2 (1-min 2015-May 2026, cost 2 pts).
A AI-4A9E44 1h triple EMA 30>50>100 (continuous hourly series) + break of structure: hourly close > prior 10-bar swing high -> long next bar open-ish (close), SL = 10-bar swing low, target 2R, max 5 days (positional on hourly).  Shorts mirror.
B AI-E3C8F0 9:15-9:30 me fresh long mat lo: long entry at 9:16 vs 9:31 -> close 15:15 (pts); plus average 'entry slippage' (price at 9:31 minus 9:16).
C AI-A3F99C prev-day low (support) break: first 5m close below PDL (9:20-14:00) -> short, SL = breakout candle high, target 45 pts, 15:15."""
import numpy as np,pandas as pd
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
    tp=e+s*2*risk; r=None
    for k in range(i+1,min(i+36,len(H))):
        if (s==1 and LL[k]<=stop) or (s==-1 and HH[k]>=stop): r=-1-2/risk; break
        if (s==1 and HH[k]>=tp) or (s==-1 and LL[k]<=tp): r=2-2/risk; break
    if r is None: k=min(i+35,len(H)-1); r=s*(CC[k]-e)/risk-2/risk
    res.append(r); yrs.append(H.time[i].year); i=k+1
X=pd.Series(res); Y=pd.Series(yrs)
summ(X,'A 1h triple EMA + BOS (R units)')
print('   eras R:',{f'{a}-{b}':round(X[(Y>=a)&(Y<=b)].mean(),3) for a,b in ((2015,2018),(2019,2021),(2022,2024),(2025,2026))})
B1=[];B2=[];SL=[]
pdl=m.groupby('d').low.min().shift(1)
C=[]
for d,z in m.groupby('d'):
    if len(z)<300 or z.hm.iloc[0]!=915: continue
    hm=z.hm.values; cl=z.close.values; hi=z.high.values; lo=z.low.values
    def at(t): return cl[min(hm.searchsorted(t),len(cl)-1)]
    ex=at(1515); B1.append(ex-at(916)-2); B2.append(ex-at(931)-2); SL.append(at(931)-at(916))
    p=pdl.get(d)
    if p is None or np.isnan(p): continue
    z5=z.set_index('time').resample('5min',origin='start_day',offset='9h15min').agg({'high':'max','low':'min','close':'last'}).dropna()
    z5['hm']=z5.index.hour*100+z5.index.minute
    for t,row in z5.iterrows():
        if row.hm<920 or row.hm>1400: continue
        if row.close<p:
            e=row.close; stop=row.high; tp=e-45; k0=np.searchsorted(hm,row.hm+5 if (row.hm%100)<55 else row.hm+45); r=None
            for k in range(k0,len(cl)):
                if hi[k]>=stop: r=e-stop-2; break
                if lo[k]<=tp: r=45-2; break
                if hm[k]>=1515: r=e-cl[k]-2; break
            if r is not None: C.append(r)
            break
summ(B1,'B long 9:16 -> 15:15 (pts)'); summ(B2,'B long 9:31 -> 15:15 (pts)'); print(f"   avg (9:31 - 9:16) price {np.mean(SL):+.2f} pts")
summ(C,'C PDL break short, SL candle high, tgt 45')
