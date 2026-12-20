"""r356 (20 Dec 2026) - silver/gold: does January index-rebalancing buying help after a DOWN year?
News (JPMorgan via ad-hoc-news, 19 Dec 2026, one source): index funds may buy ~9,500 COMEX silver contracts in Jan 2027.
RULE (written before running): years whose prior-calendar-year metal return < 0 ("pita saal") vs > 0.
 W1 = close of business day 5 -> close of business day 10 of January (BCOM/GSCI roll days 6-10).
 W2 = last close on/before 18 Dec -> close of business day 10 of January (front-run).
 Chance = every same-length window in the same era (and 5000 random draws of n windows for p). Eras Jan 2001-14 / 2015-26. USD, INR, KWD.
 Also silver minus gold. KAAM KA only if down-year mean beats chance in BOTH eras with p<0.05 pooled and USD/INR/KWD agree."""
import pandas as pd, numpy as np
R='/home/claude/market-data/data/global/'
g=lambda f: pd.read_csv(R+f+'.csv',parse_dates=['date']).drop_duplicates('date').set_index('date').sort_index().close.astype(float)
G,S,I,K,X,Y=[g(f) for f in ('CMD_GOLD','CMD_SILVER','FX_USDINR','FX_USDKWD','FX_DOLLAR_INDEX','US_10Y')]
rng=np.random.default_rng(356)
def ser(s,fx): return s if fx is None else (s*fx.reindex(s.index).ffill()).dropna()
def rows(s):
    o=[]
    for y in range(2001,2027):
        i=s.index.searchsorted(pd.Timestamp(y,1,1)); a=s.index.searchsorted(pd.Timestamp(y-1,12,19))-1
        j=s.index.searchsorted(pd.Timestamp(y-1,1,10))
        if a<0 or j>=len(s) or s.index[0]>pd.Timestamp(y-1,1,10): continue
        k=s.index.searchsorted(pd.Timestamp(y-1,1,1))
        o.append((y,(s.iloc[i-1]/s.iloc[max(k-1,0)]-1)*100,(s.iloc[i+9]/s.iloc[i+4]-1)*100,(s.iloc[i+9]/s.iloc[a]-1)*100,i+9-a))
    return pd.DataFrame(o,columns=['y','py','W1','W2','n2']).set_index('y')
res={}
for nm,s in (('SILVER',S),('GOLD',G)):
    for cn,fx in (('USD',None),('INR',I),('KWD',K)):
        z=ser(s,fx); T=rows(z)
        if cn=='USD': sg=T.py; res[nm]=T; print(nm,'down years:',{y:(round(r.py,1),round(r.W1,1),round(r.W2,1)) for y,r in T[T.py<0].iterrows()})
        T['sg']=sg.reindex(T.index)
        for w,h in (('W1',5),('W2',int(T.n2.median()))):
            f=(z.shift(-h)/z-1)*100
            for e,lo,hi in (('2001-14',2001,2014),('2015-26',2015,2026),('ALL',2001,2026)):
                t=T.loc[lo:hi]; c=f[str(lo):str(hi)].dropna(); d=t[t.sg<0][w]; u=t[t.sg>0][w]
                if len(d)==0: continue
                p=(rng.choice(c.values,(5000,len(d))).mean(1)>=d.mean()).mean()
                print(f'{nm:6} {cn} {w} {e:8} DOWN n{len(d):2} {d.mean():+5.1f} up{100*(d>0).mean():3.0f}% | UP-yr n{len(u):2} {u.mean():+5.1f} | chance {c.mean():+4.1f} p {p:.3f}')
d=(res['SILVER'].W1-res['GOLD'].W1); sg=res['SILVER'].py<0
print('silver-gold W1 after silver down-year: ',round(d[sg].mean(),2),'else',round(d[~sg].mean(),2))
print('\nAAJ'); 
for nm,s in (('GOLD',G),('SILVER',S)):
    w=s.resample('W-FRI').last(); print(nm,s.index[-1].date(),s.iloc[-1],'20d close low',s.iloc[-20:].min(),'50DMA',round(s.iloc[-50:].mean(),1),'200DMA',round(s.iloc[-200:].mean(),1),'peak%',round((s.iloc[-1]/s.max()-1)*100,1),'wk%',round((w.iloc[-1]/w.iloc[-2]-1)*100,2),'YTD%',round((s.iloc[-1]/s[:'2025-12-31'].iloc[-1]-1)*100,1))
print('DXY wk',X.iloc[-1],'10y',Y.iloc[-1])
