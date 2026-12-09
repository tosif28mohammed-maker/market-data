"""r236 Nifty/BankNifty intraday (1-min 2015-May 2026; cost Nifty 2 / BN 4 pts).
A AI-D8E7E0 9:45 strategy: 9:30-9:45 candle H/L; first 3-min close above H -> long / below L -> short (9:48-13:00), SL other side, exit 15:15.
B AI-C73554 same + 20 SMA (3-min) alignment filter (long only if close>SMA20, short if <).
C AI-36EEDA 5-min close cross 20 SMA -> trade, opposite cross / 15:15; D AI-F347D8 same but ignore 9:15-9:30 signals & no entry after 14:30.
E AI-4C54C5 'opening direction (first 15 min) fails ~70%': P(sign(9:30-15:15) != sign(9:15-9:30))."""
import numpy as np,pandas as pd
R='/home/claude/market-data'
def summ(x,lab):
    x=pd.DataFrame(x); p=x.pts; w=p[p>0]; lo=p[p<=0]; y=x.y
    print(f"{lab:44s} n{len(p):5d} avg {p.mean():+.2f} win {len(w)/len(p)*100:.0f}% ratio {w.mean()/-lo.mean():.2f} t {p.mean()/p.std()*np.sqrt(len(p)):.2f} | "+' '.join(f"{a}-{b}:{p[(y>=a)&(y<=b)].mean():+.1f}" for a,b in ((2015,2018),(2019,2021),(2022,2024),(2025,2026))))
for nm,cost in (('NIFTY50',2),('BANKNIFTY',4)):
    m=pd.read_csv(f'{R}/data/intraday_long/{nm}_1min_2015_2026.csv.gz',parse_dates=['date']).rename(columns={'date':'time'})
    m['d']=m.time.dt.normalize(); m['hm']=m.time.dt.hour*100+m.time.dt.minute; m=m[(m.hm>=915)&(m.hm<1530)]
    A=[];B=[];C=[];D=[];fail=[]
    for d,z in m.groupby('d'):
        if len(z)<300 or z.hm.iloc[0]!=915: continue
        z=z.set_index('time'); y=d.year
        hm=z.hm.values; cl=z.close.values
        o30=cl[hm.searchsorted(930)-1]; o=z.open.iloc[0]; c1515=cl[min(hm.searchsorted(1515),len(cl)-1)]
        fail.append(np.sign(o30-o)!=np.sign(c1515-o30))
        w=z[(z.hm>=930)&(z.hm<945)]; H,L=w.high.max(),w.low.min()
        m3=z.resample('3min',origin='start_day',offset='9h15min').agg({'high':'max','low':'min','close':'last'}).dropna(); m3['hm']=m3.index.hour*100+m3.index.minute
        m3['sma']=m3.close.rolling(20,min_periods=20).mean()
        zh,zl,zc,zhm=z.high.values,z.low.values,z.close.values,z.hm.values; zt=z.index.values
        m3c,m3h,m3s,m3t=m3.close.values,m3.hm.values,m3.sma.values,m3.index.values
        for filt,out in ((False,A),(True,B)):
            for i in range(len(m3c)):
                if m3h[i]<948 or m3h[i]>1300: continue
                cc=m3c[i]; s=1 if cc>H else (-1 if cc<L else 0)
                if s==0: continue
                if filt and not np.isnan(m3s[i]) and ((s==1 and cc<m3s[i]) or (s==-1 and cc>m3s[i])): break
                e=cc; stop=L if s==1 else H; res=None
                k0=np.searchsorted(zt,m3t[i]+np.timedelta64(3,'m'))
                for k in range(k0,len(zc)):
                    if (s==1 and zl[k]<=stop) or (s==-1 and zh[k]>=stop): res=s*(stop-e)-cost; break
                    if zhm[k]>=1515: res=s*(zc[k]-e)-cost; break
                if res is not None: out.append(dict(y=y,pts=res))
                break
        m5=z.resample('5min',origin='start_day',offset='9h15min').agg({'close':'last'}).dropna(); m5['hm']=m5.index.hour*100+m5.index.minute
        cs=pd.concat([m5.close]); 
        for filt,out in ((False,C),(True,D)):
            sma=m5.close.rolling(20,min_periods=20).mean().values; c5=m5.close.values; h5=m5.hm.values; pos=0; e=0
            for i in range(1,len(c5)):
                if np.isnan(sma[i]) or np.isnan(sma[i-1]): continue
                sig=1 if (c5[i]>sma[i] and c5[i-1]<=sma[i-1]) else (-1 if (c5[i]<sma[i] and c5[i-1]>=sma[i-1]) else 0)
                if pos!=0 and (sig==-pos or h5[i]>=1515): out.append(dict(y=y,pts=pos*(c5[i]-e)-cost)); pos=0
                if pos==0 and sig!=0 and h5[i]<1515:
                    if filt and (h5[i]<930 or h5[i]>1430): continue
                    pos=sig; e=c5[i]
            if pos!=0: out.append(dict(y=y,pts=pos*(c5[-1]-e)-cost))
    print(nm)
    summ(A,' A 9:45 candle breakout'); summ(B,' B + 20SMA filter'); summ(C,' C 5m 20SMA cross (prior-day SMA carry no)'); summ(D,' D + time filter 9:30-14:30')
    print(f" E opening 15-min direction fails (rest of day opposite): {np.mean(fail)*100:.0f}% of {len(fail)} days")
