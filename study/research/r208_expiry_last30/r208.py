"""r208: AI-4E4CC8 'monthly expiry last 30-45 min: index jumps 50-75 pts (cash-settlement averaging) -> don't hold naked OTM shorts'.
Kaggle Nifty 1-min 2015-May 2026. Monthly expiry = last Thursday of month (till Aug 2025), last Tuesday from Sep 2025 (holiday -> previous trading day).
Measure |move| 14:45->15:29 and 15:00->15:29, max excursion after 15:00, vs all other days and weekly-expiry Thursdays."""
import numpy as np,pandas as pd
R='/home/claude/market-data'
m=pd.read_csv(f'{R}/data/intraday_long/NIFTY50_1min_2015_2026.csv.gz',parse_dates=['date']).rename(columns={'date':'time'})
m['d']=m.time.dt.normalize(); m['hm']=m.time.dt.hour*100+m.time.dt.minute
days=pd.DatetimeIndex(sorted(m.d.unique()))
def last_wd(y,mo,wd):
    ds=days[(days.year==y)&(days.month==mo)]
    if not len(ds): return None
    cal=pd.date_range(ds.min().replace(day=1),ds.min()+pd.offsets.MonthEnd(0)); c=cal[cal.weekday==wd][-1]
    ok=ds[ds<=c]; return ok[-1] if len(ok) else None
exp=set()
for y in range(2015,2027):
    for mo in range(1,13):
        wd=1 if (y,mo)>=(2025,9) else 3
        e=last_wd(y,mo,wd)
        if e is not None: exp.add(e)
rows=[]
for d,z in m.groupby('d'):
    z=z[(z.hm>=915)&(z.hm<=1529)]
    if len(z)<300: continue
    def px(t):
        x=z[z.hm<=t]; return x.close.iloc[-1]
    c=z.close.iloc[-1]; p1445=px(1445); p1500=px(1500); after=z[z.hm>1500]
    rows.append(dict(d=d,exp=d in exp,thu=d.weekday()==3,lvl=c,m1445=abs(c-p1445),m1500=abs(c-p1500),mx1500=max(after.high.max()-p1500,p1500-after.low.min()),
                     pct1500=abs(c/p1500-1)*100))
X=pd.DataFrame(rows); X['grp']=np.where(X.exp,'monthly expiry',np.where(X.thu,'other Thursday','other day'))
X['era']=pd.cut(X.d.dt.year,[2014,2018,2021,2024,2027],labels=['15-18','19-21','22-24','25-26'])
print(X.groupby('grp')[['m1445','m1500','mx1500','pct1500']].agg(['mean','median']).round(2).to_string())
print(X.groupby(['grp','era'],observed=True).pct1500.mean().round(3).unstack().to_string())
print('share of days |15:00->close| >= 50 pts:',X.groupby('grp').apply(lambda g:(g.m1500>=50).mean()*100).round(1).to_dict())
print('>=0.3% move share:',X.groupby('grp').apply(lambda g:(g.pct1500>=0.3).mean()*100).round(1).to_dict())
