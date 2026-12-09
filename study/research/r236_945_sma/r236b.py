"""r236b: 9:45 breakout (Nifty) direction control: same entry time/price & stop distance, (a) opposite direction, (b) random direction (seed 7). 15:15 exit, cost 2."""
import numpy as np,pandas as pd
R='/home/claude/market-data'; rng=np.random.default_rng(7)
m=pd.read_csv(f'{R}/data/intraday_long/NIFTY50_1min_2015_2026.csv.gz',parse_dates=['date']).rename(columns={'date':'time'})
m['d']=m.time.dt.normalize(); m['hm']=m.time.dt.hour*100+m.time.dt.minute; m=m[(m.hm>=915)&(m.hm<1530)]
def walk(s,e,stop,zh,zl,zc,zhm,k0):
    for k in range(k0,len(zc)):
        if (s==1 and zl[k]<=stop) or (s==-1 and zh[k]>=stop): return s*(stop-e)-2
        if zhm[k]>=1515: return s*(zc[k]-e)-2
    return np.nan
out=[]
for d,z in m.groupby('d'):
    if len(z)<300 or z.hm.iloc[0]!=915: continue
    z=z.set_index('time'); zh,zl,zc,zhm=z.high.values,z.low.values,z.close.values,z.hm.values; zt=z.index.values
    w=z[(z.hm>=930)&(z.hm<945)]; H,L=w.high.max(),w.low.min()
    m3=z.resample('3min',origin='start_day',offset='9h15min').agg({'close':'last'}).dropna(); m3h=m3.index.hour*100+m3.index.minute
    for i in range(len(m3)):
        if m3h[i]<948 or m3h[i]>1300: continue
        cc=m3.close.iloc[i]; s=1 if cc>H else (-1 if cc<L else 0)
        if s==0: continue
        dist=abs(cc-(L if s==1 else H)); k0=np.searchsorted(zt,m3.index.values[i]+np.timedelta64(3,'m'))
        rr=int(rng.choice([1,-1]))
        out.append(dict(y=d.year,real=walk(s,cc,cc-s*dist,zh,zl,zc,zhm,k0),opp=walk(-s,cc,cc+s*dist,zh,zl,zc,zhm,k0),rnd=walk(rr,cc,cc-rr*dist,zh,zl,zc,zhm,k0)))
        break
X=pd.DataFrame(out).dropna()
for c in ('real','opp','rnd'): print(f"{c:5s} n{len(X)} avg {X[c].mean():+.2f} pts t {X[c].mean()/X[c].std()*np.sqrt(len(X)):.2f}")
