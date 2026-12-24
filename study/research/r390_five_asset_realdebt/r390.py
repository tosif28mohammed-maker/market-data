# r390 (24 Dec 2026): r175 ko ASLI debt se dohraya — NIFTY GS 10YR total-return index (HF daily, 2001-Nov 2026; data-kami G-GSEC band, RBI ke bina). Baaki niyam same.
# r175 (expert claim, data/news 5 Dec 2026, Livemint: "Split your money equally across 5 assets and rebalance yearly").
# RULE WRITTEN BEFORE RESULTS (5 Dec 2026):
# Portfolio EQ5 = 20% each, rebalanced on the first trading day of each calendar year, in INR:
#   Nifty 50 (price index, no dividends -> understates equity ~1.2%/yr), S&P500 x USDINR, Gold x USDINR,
#   Indian debt proxy = 7.0%/yr fixed accrual (ASSUMPTION, no bond index in repo), Cash = 5.5%/yr fixed (ASSUMPTION).
# Variant EQ5b = Nifty, Nasdaq(INR), Gold(INR), Silver(INR), Debt7.
# Compare with 100% Nifty and 60/40 (Nifty/Debt7), yearly rebalanced. Metrics: CAGR, max drawdown (monthly), worst
# calendar year, % of rolling 5-yr windows where EQ5 beats Nifty, and eras 2001-12 / 2013-26. No costs (yearly rebal tiny; tax ignored).
# Bucket: काम का if EQ5 CAGR within ~1.5pp of Nifty with DD at least 1/3 smaller in both eras; बेकार if far worse.
import pandas as pd, numpy as np, os
R0='/home/claude/market-data/data/'; OUT=os.path.dirname(os.path.abspath(__file__))
def ld(p):
    z=pd.read_csv(p,parse_dates=[0]); z=z.iloc[:,[0,4]]; z.columns=['date','c']; return z.set_index('date').c.sort_index()
nifty=ld(R0+'NIFTY.csv'); inr=ld(R0+'global/FX_USDINR.csv')
sp=ld(R0+'global/US_SP500.csv'); nq=ld(R0+'global/US_NASDAQ.csv'); au=ld(R0+'global/CMD_GOLD.csv'); ag=ld(R0+'global/CMD_SILVER.csv')
D=pd.concat(dict(nifty=nifty,inr=inr,sp=sp,nq=nq,au=au,ag=ag),axis=1).ffill().dropna()
D=D[D.index>='2001-01-01'].resample('ME').last()
D['spI']=D.sp*D.inr; D['nqI']=D.nq*D.inr; D['auI']=D.au*D.inr; D['agI']=D.ag*D.inr
t=np.arange(len(D))/12.0
import pandas as _p
_g=_p.read_parquet('/home/claude/hf/day.parquet',columns=['symbol','date','close']);_g=_g[_g.symbol=='NIFTY GS 10YR'];_g['date']=_p.to_datetime(_g.date).dt.tz_localize(None);_g=_g.set_index('date').close.sort_index();_r=_g.pct_change().fillna(0);_r[_r.abs()>0.10]=0;_g=(1+_r).cumprod().resample('ME').last()   # 2015-11/12 ke 2 galat din (−67%/+203%) hataye
D=D[D.index<=_g.index[-1]]
D['debt']=_g.reindex(D.index).ffill().values;D['debt7']=1.07**t[:len(D)]; D['cash']=1.055**t[:len(D)]
def port(cols,w):
    v=1.0; vals=[]; hold=None
    for i,(d,row) in enumerate(D.iterrows()):
        if i==0 or d.year!=D.index[i-1].year:
            if hold is not None: v=sum(hold[c]*row[c] for c in cols)
            hold={c:v*wi/row[c] for c,wi in zip(cols,w)}
        vals.append(sum(hold[c]*row[c] for c in cols))
    return pd.Series(vals,index=D.index)
P={'NIFTY':port(['nifty'],[1]),'60/40':port(['nifty','debt'],[.6,.4]),
   'EQ5':port(['nifty','spI','auI','debt','cash'],[.2]*5),'EQ5b':port(['nifty','nqI','auI','agI','debt'],[.2]*5)}
def stats(s):
    yrs=(s.index[-1]-s.index[0]).days/365.25; cagr=(s.iloc[-1]/s.iloc[0])**(1/yrs)-1
    dd=(s/s.cummax()-1).min(); y=s.resample('YE').last().pct_change().dropna()
    return f"CAGR {cagr*100:5.1f}%  maxDD {dd*100:6.1f}%  worstYr {y.min()*100:6.1f}%  vol {s.pct_change().std()*np.sqrt(12)*100:4.1f}%"
out=[f"months {len(D)} {D.index[0].date()} -> {D.index[-1].date()}"]
for era,(a,b) in {'ALL':('2001','2026'),'2001-12':('2001','2012'),'2013-26':('2013','2026')}.items():
    out.append(f"\n== {era}")
    for k,s in P.items():
        x=s[a:b]; out.append(f"  {k:6s} {stats(x/x.iloc[0])}")
for k in ['EQ5','EQ5b','60/40']:
    r5=(P[k].pct_change(60)-P['NIFTY'].pct_change(60)).dropna()
    out.append(f"rolling 5y {k} beats NIFTY {np.mean(r5>0)*100:.0f}% of {len(r5)} windows; median diff {r5.median()*100:+.1f}pp (5y total)")
for k in P: 
    y=P[k].resample('YE').last().pct_change().dropna(); out.append(f"{k} last 3 yrs: "+', '.join(f"{d.year}:{v*100:+.1f}" for d,v in y.tail(3).items()))
open(OUT+'/r390_out.txt','w').write('\n'.join(out)); print('\n'.join(out))
