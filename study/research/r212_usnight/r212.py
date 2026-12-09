"""r212: intra paper USNIGHT (f54) underlying check on Kaggle Nifty 1-min 2015-May 2026. S&P last close >= +1.0% -> Nifty SHORT 9:20 -> 12:15;
S&P <= -1.0% -> Nifty LONG 10:15 -> 15:10; stop 0.6% against. Underlying % (option = leveraged version minus theta/IV cost). Cost 0.01%. Variants: 9:15 entry, exit 15:15."""
import numpy as np,pandas as pd
R='/home/claude/market-data'
us=pd.read_csv(f'{R}/data/global/US_SP500.csv',parse_dates=['date']).dropna(subset=['close']).drop_duplicates('date').set_index('date').sort_index().close; mv=us.pct_change()
m=pd.read_csv(f'{R}/data/intraday_long/NIFTY50_1min_2015_2026.csv.gz',parse_dates=['date']).rename(columns={'date':'time'}); m['d']=m.time.dt.normalize(); m['hm']=m.time.dt.hour*100+m.time.dt.minute
rows=[]
for d,z in m.groupby('d'):
    p=mv[mv.index<d]
    if not len(p) or (d-p.index[-1]).days>4 or len(z)<300: continue
    x=p.iloc[-1]
    if abs(x)<0.01: continue
    HM,O,H,L,C=z.hm.values,z.open.values,z.high.values,z.low.values,z.close.values
    def sim(side,t_in,t_out,stop=0.006):
        i=np.where(HM>=t_in)[0]
        if not len(i): return np.nan
        i=i[0]; e=O[i]; sp=e*(1-side*stop) if stop else None
        for k in range(i,len(z)):
            if sp and ((side==1 and L[k]<=sp) or (side==-1 and H[k]>=sp)): return -stop*100-0.01
            if HM[k]>=t_out: return side*(C[k]/e-1)*100-0.01
        return side*(C[-1]/e-1)*100-0.01
    if x>=0.01: rows.append(dict(d=d,case='S&P up -> short 9:20-12:15',paper=sim(-1,920,1215),alt_915_1515=sim(-1,915,1515),nostop=sim(-1,920,1215,None)))
    else: rows.append(dict(d=d,case='S&P down -> long 10:15-15:10',paper=sim(1,1015,1510),alt_915_1515=sim(1,915,1515),nostop=sim(1,1015,1510,None)))
X=pd.DataFrame(rows); X['era']=pd.cut(X.d.dt.year,[2014,2020,2027],labels=['2015-20','2021-26'])
print(X.groupby('case')[['paper','alt_915_1515','nostop']].agg(['count','mean']).round(3).to_string())
print(X.groupby(['case','era'],observed=True).paper.agg(['count','mean',lambda x:(x>0).mean()*100]).round(3).to_string())
