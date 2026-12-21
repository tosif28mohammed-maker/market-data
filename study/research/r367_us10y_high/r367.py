"""r367 (21 Dec 2026) — US 10-saal yield 4.98-5.0% (kai saal ka shikhar), usi din FII -9,430 cr. Kya aise shikhar ke baad India girta hai?
Arthik karan: US yield oonchi -> foreign paisa ghar lautta, discount rate badhta. PEHLE LIKHA:
 E1 = US10Y 3 saal ka naya high (close), pichhle 60 satra me pehla. E2 = US10Y 20 din me >= +0.40 ank, 60 din me pehla.
 Aage 20/60/120 din: SENSEX 1997+, SMALL (NSE rank 501-1000 EW, survfree 2007+), PSU/bank=BANKNIFTY, GOLD INR, Sensex USD me. Farq = ghatna - usi maal ka sab-din ausat. Dev ..2024-06, holdout band.
 14x3 jaanch -> PASS sirf |t|>=3 aur shuffle (2000 baar, utni hi ghatna, 60 din door) p<0.005 aur dono daur (..2010, 2011..) ek disha."""
import pandas as pd,numpy as np,pickle,os
R='/home/claude/market-data/';rd=lambda p:pd.read_csv(R+p,parse_dates=['date']).dropna(subset=['close']).drop_duplicates('date').set_index('date').sort_index().close
y=rd('data/global/US_10Y.csv');Y=y[y.index>='1994'];sx=rd('data/global/IN_SENSEX.csv');fx=rd('data/global/FX_USDINR.csv');g=rd('data/global/CMD_GOLD.csv');bn=rd('data/BANKNIFTY.csv')
A={'SENSEX':sx,'SENSEX_USD':(sx/fx.reindex(sx.index).ffill()).dropna(),'BANKNIFTY':bn,'GOLD_INR':(g*fx.reindex(g.index).ffill()).dropna(),'S&P':rd('data/global/US_SP500.csv')}
def first(s,gap=60):
    o=[];l=-999
    for i in np.flatnonzero(s.values):
        if i-l>gap: o.append(s.index[i])
        l=i
    return o
E={'E1 3-saal high':first(Y>=Y.rolling(750).max()),'E2 +40bp/20d':first(Y-Y.shift(20)>=.4)}
rng=np.random.default_rng(367);END=pd.Timestamp('2024-07-01')
for en,ev in E.items():
    print('\n',en,'n',len([e for e in ev if e<END]),'aakhri',[str(e.date()) for e in ev[-6:]])
    for a,s in A.items():
        s=s[s.index<END]
        for h in (20,60,120):
            f=(s.shift(-h)/s-1).shift(-1).dropna()*100;ix=[f.index.searchsorted(e) for e in ev if f.index[0]<=e<=f.index[-1]];v=f.values[ix]
            if len(v)<8: continue
            m=f.mean();d=v-m;pl=np.array([f.values[rng.integers(0,len(f),len(v))].mean() for _ in range(2000)])-m;t=pd.DatetimeIndex(f.index[ix]).year
            print(f"  {a:10s} {h:3d}d n{len(v)} farq {d.mean():+.2f} (aam {m:+.2f}) t {d.mean()/d.std(ddof=1)*len(d)**.5:+.1f} p {np.mean(np.abs(pl)>=abs(d.mean())):.3f} oopar {np.mean(v>0):.0%} | ..2010 {d[t<=2010].mean():+.1f} 2011.. {d[t>2010].mean():+.1f}")
