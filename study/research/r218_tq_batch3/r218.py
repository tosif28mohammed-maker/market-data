"""r218: test_queue batch 3 (daily data).
A AI-D59A4B naye listed share turant mat khareedo: u500 stocks whose data starts >=2005-06 (listing proxy); entry close day1/day5/day20 -> excess 20/60/120/250 vs EW; control = same stock entry day 260.
B AI-EC9243 long-term uptrend filter: every year higher (a>a-250>a-500>a-750>a-1000), monthly check, vs liquid non-uptrend same dates.
(survivorship: u500 = aaj ki list; IPO wale A me bahut bada bias -- fail hue IPO gayab.)"""
import sys,numpy as np,pandas as pd
sys.path.insert(0,'/home/claude/market-data/study'); import ni_common as N
P=N.load(); a=P['a']; c=P['c']; v=P['v']
F,mkt=N.fwd(P,(20,60,120,250))
liq=((c*v).rolling(20,min_periods=5).mean()>2e7)
first=a.apply(lambda s:s.first_valid_index())
new=first[first>=pd.Timestamp('2005-06-01')]
print('IPO-proxy stocks',len(new))
rows=[]
for k in (0,4,19,259):
    ev=pd.DataFrame(False,index=a.index,columns=a.columns)
    for s,d in new.items():
        i=a.index.get_loc(d)+k
        if i<len(a.index): ev.iat[i,a.columns.get_loc(s)]=True
    for h in (20,60,120,250):
        raw,ex=F[h]; e=ex.where(ev).stack().dropna()
        yrs=e.index.get_level_values(0).year
        rows.append(dict(entry=f'day{k+1}',h=h,n=len(e),excess_mean=round(e.mean(),2),excess_median=round(e.median(),2),beat=round((e>0).mean()*100,1),
            ex_05_12=round(e[(yrs<=2012)].mean(),2),ex_13_20=round(e[(yrs>=2013)&(yrs<=2020)].mean(),2),ex_21_26=round(e[yrs>=2021].mean(),2)))
A=pd.DataFrame(rows); print(A.to_string(index=False)); A.to_csv('r218A_ipo.csv',index=False)
# B
up=(a>a.shift(250))&(a.shift(250)>a.shift(500))&(a.shift(500)>a.shift(750))&(a.shift(750)>a.shift(1000))&liq
mstart=pd.Series(a.index.to_period('M'),index=a.index); fm=mstart!=mstart.shift(1)
B=up&fm.values[:,None]; Bp=(~up)&liq&a.shift(1000).notna()&fm.values[:,None]
import sys as _s
if len(_s.argv)>1: raise SystemExit
R=pd.DataFrame(N.evaluate(B,F,'B every-year-higher uptrend',hs=(60,250),placebo=Bp))
R=R[R.era.isin(['2003-12','2013-20','2021-26','ALL'])]
pd.set_option('display.width',250); print(R[['study','h','era','n','excess','placebo_excess','vs_placebo','win_vs_mkt','t_dates']].to_string(index=False))
R.to_csv('r218B_uptrend.csv',index=False)
