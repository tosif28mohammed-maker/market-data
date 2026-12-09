"""r207: VIX200 (r179) as position-size flag: hold Nifty (index, TR proxy = price) with exposure 100% when IndiaVIX <= its 200DMA, x% when above (decided at prior close).
Compare CAGR, vol, maxDD, Sharpe(cash 6%) vs buy&hold; eras. Also for a swing book proxy (EW of u500 top-300 turnover) ."""
import numpy as np,pandas as pd
R='/home/claude/market-data'
n=pd.read_csv(f'{R}/data/NIFTY.csv',parse_dates=['date']).drop_duplicates('date').set_index('date').close
v=pd.read_csv(f'{R}/data/INDIAVIX.csv',parse_dates=['date']).drop_duplicates('date').set_index('date').close
D=pd.concat([n.rename('n'),v.rename('v')],axis=1).dropna(); D['r']=D.n.pct_change(); D['flag']=(D.v>D.v.rolling(200).mean()).shift(1)
D=D.dropna(); cash=0.06/252
def stats(r):
    eq=(1+r).cumprod(); yrs=len(r)/252; cagr=eq.iloc[-1]**(1/yrs)-1; dd=(eq/eq.cummax()-1).min(); vol=r.std()*np.sqrt(252)
    return dict(CAGR=round(cagr*100,2),vol=round(vol*100,1),maxDD=round(dd*100,1),sharpe=round((r.mean()-cash)/r.std()*np.sqrt(252),2))
rows=[]
for era,(a,b) in {'ALL':('2009','2026'),'2009-14':('2009','2014'),'2015-20':('2015','2020'),'2021-26':('2021','2026')}.items():
    X=D.loc[a:b]
    for w in (1.0,0.75,0.5,0.0):
        r=np.where(X.flag,w*X.r+(1-w)*cash,X.r); s=stats(pd.Series(r,index=X.index)); s.update(era=era,above_weight=w,pct_flag=round(X.flag.mean()*100)); rows.append(s)
S=pd.DataFrame(rows); print(S.to_string(index=False))
S.to_csv(f'{R}/study/research/r207_vix200_size/r207.csv',index=False)
