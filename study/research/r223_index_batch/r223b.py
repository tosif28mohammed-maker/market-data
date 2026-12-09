"""r223b: Mar-Jun seasonality on u500 EW market 2003-26 (survivor-biased level, but month comparison) + Nifty; per-year Mar-Jun minus Jul-Feb monthly avg; t-test."""
import sys,numpy as np,pandas as pd
sys.path.insert(0,'/home/claude/market-data/study'); import ni_common as N
P=N.load(); F,mkt=N.fwd(P,(20,))
eq=(1+mkt.fillna(0)).cumprod(); mo=eq.resample('ME').last().pct_change().dropna()*100; mo=mo[mo.index>='2003-01-01']
mm=mo.index.month; a=mo[np.isin(mm,[3,4,5,6])]; b=mo[~np.isin(mm,[3,4,5,6])]
t=(a.mean()-b.mean())/np.sqrt(a.var()/len(a)+b.var()/len(b))
print(f"u500 EW 2003-26: Mar-Jun {a.mean():.2f} (n{len(a)}) vs Jul-Feb {b.mean():.2f} (n{len(b)}) t {t:.2f}")
yr=pd.DataFrame({'mj':a.groupby(a.index.year).mean(),'rest':b.groupby(b.index.year).mean()}); yr['d']=yr.mj-yr.rest
print('years Mar-Jun better:',int((yr.d>0).sum()),'/',len(yr)); print(yr.round(2).T.to_string())
print('by month avg:',mo.groupby(mm).mean().round(2).to_dict())
