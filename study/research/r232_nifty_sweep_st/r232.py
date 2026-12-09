"""r232 Nifty intraday (Kaggle 1-min 2015-May 2026, cost 2 pts RT).
S AI-08DE88/707919/CF6A79/F8964E/B6F8F7: pehli 1h candle (9:15-10:15) high/low. Baad ki 1h candle jo high tode par andar close kare -> short close par (low tode, andar close -> long); SL = sweep candle extreme, cap 0.5%; target 2R; exit 15:15. Ek din me pehla sweep.
T AI-A6C3D2 15-min Supertrend(10,3): flip par trade, opposite flip / 15:15 exit; flat filter: ST line pichhle 4 bars me badla na ho (flat) to skip.  Control: sab flips.
U AI-84D087 UT Bot (key 1, ATR10) 5-min: close crosses ATR trailing stop -> trade, opposite signal / 15:15 exit."""
import numpy as np,pandas as pd
R='/home/claude/market-data'
m=pd.read_csv(f'{R}/data/intraday_long/NIFTY50_1min_2015_2026.csv.gz',parse_dates=['date']).rename(columns={'date':'time'})
m['d']=m.time.dt.normalize(); m['hm']=m.time.dt.hour*100+m.time.dt.minute; m=m[(m.hm>=915)&(m.hm<1530)]
def bars(freq):
    b=m.set_index('time').groupby('d').resample(freq,origin='start_day',offset='9h15min').agg({'open':'first','high':'max','low':'min','close':'last'}).dropna().reset_index()
    b['hm']=b.time.dt.hour*100+b.time.dt.minute; return b
H1=bars('60min'); out=[]
for d,z in H1.groupby('d'):
    z=z.reset_index(drop=True)
    if len(z)<6 or z.hm.iloc[0]!=915: continue
    fh,fl=z.high[0],z.low[0]
    mm=m[m.d==d]; MH,ML,MC,MHM=mm.high.values,mm.low.values,mm.close.values,mm.hm.values
    for i in range(1,len(z)-1):
        s=0
        if z.high[i]>fh and z.close[i]<fh: s=-1; ext=z.high[i]
        elif z.low[i]<fl and z.close[i]>fl: s=1; ext=z.low[i]
        if s==0: continue
        e=z.close[i]; risk=min(abs(ext-e),0.005*e)
        if risk<=0: break
        stop=e-s*risk; tp=e+s*2*risk; endhm=(z.time[i]+pd.Timedelta(minutes=60)).hour*100+(z.time[i]+pd.Timedelta(minutes=60)).minute
        r=None
        for k in np.where(MHM>=endhm)[0]:
            if (s==1 and ML[k]<=stop) or (s==-1 and MH[k]>=stop): r=-risk-2; break
            if (s==1 and MH[k]>=tp) or (s==-1 and ML[k]<=tp): r=2*risk-2; break
            if MHM[k]>=1515: r=s*(MC[k]-e)-2; break
        if r is not None: out.append(dict(d=d,s=s,pts=r,R=r/risk))
        break
S=pd.DataFrame(out); S['y']=S.d.dt.year
def summ(X,lab):
    w=X.pts[X.pts>0]; lo=X.pts[X.pts<=0]
    print(f"{lab:34s} n{len(X):4d} avg {X.pts.mean():+.1f} pts ({X.R.mean():+.3f}R) win {len(w)/len(X)*100:.0f}% ratio {w.mean()/-lo.mean():.2f} t {X.pts.mean()/X.pts.std()*np.sqrt(len(X)):.2f} | eras "+' '.join(f"{a}-{b}:{X.pts[(X.y>=a)&(X.y<=b)].mean():+.1f}" for a,b in ((2015,2018),(2019,2021),(2022,2024),(2025,2026))))
summ(S,'S 1h sweep reversal 2R')
# Supertrend 15m
def supertrend(b,n=10,k=3):
    hl2=(b.high+b.low)/2; tr=np.maximum(b.high-b.low,np.maximum((b.high-b.close.shift()).abs(),(b.low-b.close.shift()).abs()))
    atr=tr.ewm(alpha=1/n,adjust=False).mean(); up=(hl2-k*atr).values; dn=(hl2+k*atr).values; c=b.close.values
    st=np.zeros(len(b)); dirn=np.ones(len(b)); fu=up.copy(); fd=dn.copy()
    for i in range(1,len(b)):
        fu[i]=max(up[i],fu[i-1]) if c[i-1]>fu[i-1] else up[i]
        fd[i]=min(dn[i],fd[i-1]) if c[i-1]<fd[i-1] else dn[i]
        dirn[i]=1 if c[i]>fd[i-1] else (-1 if c[i]<fu[i-1] else dirn[i-1])
        st[i]=fu[i] if dirn[i]==1 else fd[i]
    return dirn,st
def flip_trades(b,flat_filter,lab,uts=False):
    if uts:
        c=b.close.values; tr=np.maximum(b.high-b.low,np.maximum((b.high-b.close.shift()).abs(),(b.low-b.close.shift()).abs())); atr=tr.ewm(alpha=1/10,adjust=False).mean().values
        ts=np.zeros(len(c)); ts[0]=c[0]
        for i in range(1,len(c)):
            nl=atr[i]
            if c[i]>ts[i-1] and c[i-1]>ts[i-1]: ts[i]=max(ts[i-1],c[i]-nl)
            elif c[i]<ts[i-1] and c[i-1]<ts[i-1]: ts[i]=min(ts[i-1],c[i]+nl)
            else: ts[i]=c[i]-nl if c[i]>ts[i-1] else c[i]+nl
        dirn=np.where(c>ts,1,-1); st=ts
    else: dirn,st=supertrend(b)
    b=b.assign(dir=dirn,st=st); res=[]
    for d,z in b.groupby('d'):
        z=z.reset_index(drop=True); pos=0; e=0
        for i in range(1,len(z)):
            hm=z.hm[i]
            if pos!=0 and (z.dir[i]!=pos or hm>=1515):
                res.append(dict(d=d,pts=pos*(z.close[i]-e)-2)); pos=0
            if pos==0 and hm<1500 and z.dir[i]!=z.dir[i-1]:
                if flat_filter and i>=4 and abs(z.st[i-1]-z.st[i-4])<1e-9: continue
                pos=z.dir[i]; e=z.close[i]
        if pos!=0: res.append(dict(d=d,pts=pos*(z.close.iloc[-1]-e)-2))
    X=pd.DataFrame(res); X['R']=X.pts/ (X.pts.abs().mean()); X['y']=X.d.dt.year; summ(X,lab)
M15=bars('15min'); M5=bars('5min')
flip_trades(M15,False,'T 15m Supertrend all flips'); flip_trades(M15,True,'T 15m Supertrend skip flat')
flip_trades(M5,False,'U 5m UT Bot (1,ATR10)',uts=True)
