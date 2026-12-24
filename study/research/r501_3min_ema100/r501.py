# ROBOT — r501: Dhan JchD2CK6dM0: Nifty 3-min, close crosses above EMA100 -> long, below -> short; target 10 pts, stop = opposite cross; EOD exit 15:15.
# Cost 6 pts round trip (futures brokerage+STT+slippage ~0.025%). Also cost 3 (optimistic) shown.
import pandas as pd, numpy as np, sys
REPO=sys.argv[1] if len(sys.argv)>1 else '.'
d=pd.read_csv(f'{REPO}/data/intraday_long/NIFTY50_1min_2015_2026.csv.gz')
d.columns=[c.lower() for c in d.columns]
tc=[c for c in d.columns if 'date' in c or 'time' in c][0]
d['dt']=pd.to_datetime(d[tc]); d=d.set_index('dt').sort_index()
b=d.resample('3min',label='right',closed='right').agg({'open':'first','high':'max','low':'min','close':'last'}).dropna()
b=b.between_time('09:18','15:30')
b['ema']=b.close.ewm(span=100,adjust=False).mean()
trades=[]
for day,g in b.groupby(b.index.date):
    o=g.open.values;h=g.high.values;l=g.low.values;c=g.close.values;e=g.ema.values;t=g.index
    pos=0;ent=0
    for i in range(1,len(g)):
        if pos!=0:
            if pos==1 and h[i]>=ent+10: trades.append((t[i],10)); pos=0
            elif pos==-1 and l[i]<=ent-10: trades.append((t[i],10)); pos=0
            elif (pos==1 and c[i]<e[i]) or (pos==-1 and c[i]>e[i]): trades.append((t[i],pos*(c[i]-ent))); pos=0
            elif t[i].time()>=pd.Timestamp('15:15').time(): trades.append((t[i],pos*(c[i]-ent))); pos=0; break
        if pos==0 and t[i].time()<pd.Timestamp('15:00').time():
            if c[i]>e[i] and c[i-1]<=e[i-1]: pos=1;ent=c[i]
            elif c[i]<e[i] and c[i-1]>=e[i-1]: pos=-1;ent=c[i]
T=pd.DataFrame(trades,columns=['t','pts']).set_index('t')
for cost in (6,3):
    T['net']=T.pts-cost
    for k,(a,z) in {'2015-19':('2015','2019'),'2020-24H1 DEV':('2020','2024-06-30'),'HOLDOUT 2024-07+':('2024-07-01','2030'),'last4m':(str((T.index[-1]-pd.Timedelta(days=122)).date()),'2030')}.items():
        x=T.loc[a:z]
        if len(x)<20: continue
        dly=x.net.groupby(x.index.date).sum()
        print(f'cost{cost} {k:17s} n{len(x):6d} target-hit {(x.pts>=10).mean()*100:4.0f}% avg {x.net.mean():6.2f}pt t {x.net.mean()/x.net.std()*np.sqrt(len(x)):5.1f}  pts/yr {dly.sum()/max(1,(x.index[-1]-x.index[0]).days/365):7.0f}')
