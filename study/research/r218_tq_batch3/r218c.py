"""r218c: C AI-0C87BC India VIX 14 se upar nikal 15.5+ spike -> longs se bacho (Nifty next 5/10/20d).
D AI-C8A85B dry powder: 75% Nifty + 25% cash(6%); Nifty ATH se >=15% (ya 20%) neeche -> poora cash lagao; naye ATH par wapas 25% cash. vs 100% Nifty. (price index, dividend nahi; next-day close execution)"""
import numpy as np,pandas as pd
R='/home/claude/market-data/data/'
n=pd.read_csv(R+'NIFTY.csv',parse_dates=['date']).set_index('date').close
vx=pd.read_csv(R+'INDIAVIX.csv',parse_dates=['date']).set_index('date').close
df=pd.concat([n.rename('n'),vx.rename('v')],axis=1).dropna()
for h in (5,10,20): df[f'f{h}']=(df.n.shift(-h)/df.n-1)*100
lo=(df.v.rolling(10).min().shift(1)<14)
ev=(df.v>=15.5)&(df.v.shift(1)<15.5)&lo
# thin 10d
idx=np.flatnonzero(ev.values); keep=[]; last=-99
for i in idx:
    if i-last>=10: keep.append(i); last=i
E=df.iloc[keep]
print('C events',len(E))
for lab,X in (('event',E),('all days',df),('VIX>=15.5 any',df[df.v>=15.5])):
    print(f"{lab:14s} n{len(X):5d} "+' '.join(f"f{h} {X[f'f{h}'].mean():+.2f} up{(X[f'f{h}']>0).mean()*100:.0f}%" for h in (5,10,20)))
E2=E.copy(); E2['era']=pd.cut(E2.index.year,[2007,2014,2020,2027],labels=['08-14','15-20','21-26'])
print(E2.groupby('era',observed=True)[['f5','f20']].agg(['count','mean']).round(2))
# D
cash_r=(1.06)**(1/250)-1
def sim(th):
    nr=df.n.pct_change().fillna(0).values; ath=df.n.cummax().values; px=df.n.values
    eq=1.0; w=0.75; out=[]
    for i in range(len(px)):
        eq*= 1+w*nr[i]+(1-w)*cash_r
        out.append(eq)
        dd=px[i]/ath[i]-1
        if dd<=-th: w=1.0
        elif px[i]>=ath[i] and w==1.0: w=0.75
    s=pd.Series(out,index=df.index); yrs=len(s)/250
    return s.iloc[-1]**(1/yrs)-1,(s/s.cummax()-1).min()
bh=df.n/df.n.iloc[0]; yrs=len(bh)/250
print(f"D 100% Nifty CAGR {(bh.iloc[-1]**(1/yrs)-1)*100:.2f}% maxDD {(bh/bh.cummax()-1).min()*100:.1f}%")
for th in (0.15,0.20):
    c,d=sim(th); print(f"D 75/25 deploy at -{th*100:.0f}% CAGR {c*100:.2f}% maxDD {d*100:.1f}%")
# static 75/25 rebalanced daily
s=(1+0.75*df.n.pct_change().fillna(0)+0.25*cash_r).cumprod(); print(f"D static 75/25 CAGR {(s.iloc[-1]**(1/yrs)-1)*100:.2f}% maxDD {(s/s.cummax()-1).min()*100:.1f}%")
print('period',df.index[0].date(),df.index[-1].date())
print('--- start-year robustness (dividend ~1.2%/yr add to equity part)')
full=df.copy()
for y in (2008,2010,2012,2014,2016,2018,2020):
    df=full.loc[str(y):].copy(); dv=(1.012)**(1/250)-1
    nr=df.n.pct_change().fillna(0).values+dv; ath=df.n.cummax().values; px=df.n.values
    yrs=len(df)/250; bh=np.prod(1+nr)**(1/yrs)-1
    res=[]
    for th in (0.15,0.20):
        eq=1;w=0.75
        for i in range(len(px)):
            eq*=1+w*nr[i]+(1-w)*cash_r
            dd=px[i]/ath[i]-1
            if dd<=-th: w=1.0
            elif px[i]>=ath[i] and w==1.0: w=0.75
        res.append(eq**(1/yrs)-1)
    print(y,f"B&H {bh*100:.2f}  dp15 {res[0]*100:.2f}  dp20 {res[1]*100:.2f}")
