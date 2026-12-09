"""r241 Nifty intraday batch 3 (1-min 2015-May 2026, cost 2 pts).
A AI-FCF3DC 15-min opening candle sweep: 5m candle breaks OR high then closes back inside -> short (SL sweep high), target OR low, 15:15; mirror.
B AI-4782D0/1D0466 first 30-min candle (9:15-9:45) 0.5 fib bias: close > mid -> long at 9:45 (SL 30m low), else short (SL 30m high); exit 15:15.
C AI-E4AF33 5-min 9/21 EMA re-entry: 9>21 & red candle -> buy when next candle breaks its high (SL red low), exit 9<21 cross or 15:15; mirror short.
D AI-2178D8 weekday filter: best weekday by open->close in 2015-2020 -> does it stay best 2021-26?"""
import numpy as np,pandas as pd
R='/home/claude/market-data'
m=pd.read_csv(f'{R}/data/intraday_long/NIFTY50_1min_2015_2026.csv.gz',parse_dates=['date']).rename(columns={'date':'time'})
m['d']=m.time.dt.normalize(); m['hm']=m.time.dt.hour*100+m.time.dt.minute; m=m[(m.hm>=915)&(m.hm<1530)]
def summ(x,lab):
    x=pd.DataFrame(x); p=x.pts; w=p[p>0]; lo=p[p<=0]; y=x.y
    print(f"{lab:38s} n{len(p):5d} avg {p.mean():+.2f} win {len(w)/len(p)*100:.0f}% ratio {w.mean()/-lo.mean():.2f} t {p.mean()/p.std()*np.sqrt(len(p)):.2f} | "+' '.join(f"{a}-{b}:{p[(y>=a)&(y<=b)].mean():+.1f}" for a,b in ((2015,2018),(2019,2021),(2022,2024),(2025,2026))))
A=[];B=[];C=[];D=[]
for d,z in m.groupby('d'):
    if len(z)<300 or z.hm.iloc[0]!=915: continue
    y=d.year; zh,zl,zc,zhm=z.high.values,z.low.values,z.close.values,z.hm.values
    def walk(s,e,stop,tp,k0):
        for k in range(k0,len(zc)):
            if (s==1 and zl[k]<=stop) or (s==-1 and zh[k]>=stop): return s*(stop-e)-2
            if tp is not None and ((s==1 and zh[k]>=tp) or (s==-1 and zl[k]<=tp)): return abs(tp-e)-2
            if zhm[k]>=1515: return s*(zc[k]-e)-2
        return np.nan
    D.append(dict(y=y,wd=d.weekday(),pts=zc[min(zhm.searchsorted(1515),len(zc)-1)]-z.open.iloc[0]))
    o=zhm<930; H,L=zh[o].max(),zl[o].min()
    z5=z.set_index('time').resample('5min',origin='start_day',offset='9h15min').agg({'open':'first','high':'max','low':'min','close':'last'}).dropna()
    h5=(z5.index.hour*100+z5.index.minute).values; O5,H5,L5,C5=z5.open.values,z5.high.values,z5.low.values,z5.close.values; t5=z5.index.values
    for i in range(len(C5)):
        if h5[i]<930 or h5[i]>1300: continue
        k0=np.searchsorted(z.time.values,t5[i]+np.timedelta64(5,'m'))
        if H5[i]>H and C5[i]<H: A.append(dict(y=y,pts=walk(-1,C5[i],H5[i],L,k0))); break
        if L5[i]<L and C5[i]>L: A.append(dict(y=y,pts=walk(1,C5[i],L5[i],H,k0))); break
    o=zhm<945; h30,l30=zh[o].max(),zl[o].min(); c945=zc[zhm.searchsorted(945)-1]; k0=zhm.searchsorted(945)
    s=1 if c945>(h30+l30)/2 else -1; B.append(dict(y=y,pts=walk(s,c945,l30 if s==1 else h30,None,k0)))
    e9=pd.Series(C5).ewm(span=9,adjust=False).mean().values; e21=pd.Series(C5).ewm(span=21,adjust=False).mean().values
    pos=0
    for i in range(22,len(C5)-1):
        if h5[i]>=1500: break
        if pos==0:
            if e9[i]>e21[i] and C5[i]<O5[i] and H5[i+1]>H5[i]:
                e=H5[i]; st=L5[i]; pos=1; ent=i+1
            elif e9[i]<e21[i] and C5[i]>O5[i] and L5[i+1]<L5[i]:
                e=L5[i]; st=H5[i]; pos=-1; ent=i+1
            if pos!=0:
                res=None
                for j in range(ent,len(C5)):
                    if (pos==1 and L5[j]<=st) or (pos==-1 and H5[j]>=st): res=pos*(st-e)-2; break
                    if (pos==1 and e9[j]<e21[j]) or (pos==-1 and e9[j]>e21[j]) or h5[j]>=1515: res=pos*(C5[j]-e)-2; break
                if res is not None: C.append(dict(y=y,pts=res))
                pos=0
summ(A,'A 15m opening sweep reversal'); summ(B,'B 30m 0.5-fib bias 9:45 -> 15:15'); summ(C,'C 5m 9/21 EMA re-entry')
Dd=pd.DataFrame(D); ins=Dd[Dd.y<=2020].groupby('wd').pts.mean(); oos=Dd[Dd.y>=2021].groupby('wd').pts.mean()
print('D weekday open->15:15 pts in-sample 2015-20:',ins.round(1).to_dict(),'| OOS 2021-26:',oos.round(1).to_dict(),'| best IS',ins.idxmax(),'OOS rank',int(oos.rank(ascending=False)[ins.idxmax()]))
