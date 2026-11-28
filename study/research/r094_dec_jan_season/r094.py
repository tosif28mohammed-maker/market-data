"""r094 (28 Nov 2026, gold watch daily test): Dec-Jan seasonality — known claim 'gold/silver strong from end-Nov to end-Jan'
(Chinese New Year + Indian wedding season buying, year-end fund flows). Useful for 29 Nov decision day.
RULES WRITTEN BEFORE RESULTS (data/global CMD_GOLD/CMD_SILVER futures; INR = x FX_USDINR, KWD = x FX_USDKWD):
 Event: last trading day of November each year -> outcome: return to last trading day of Dec (1m) and of Jan (2m).
 Scenario split: (a) all years; (b) 'deep fall' years = Nov close >=20% (gold) / 35% (silver) below running peak;
   (c) dollar up in Nov (DXY Nov change > 0) vs down.
 Chance: all 21/42-trading-day windows starting any day of the same era (same asset). Eras 2000-14 vs 2015-25.
 Verdict: PASS only if both eras beat chance (p<=0.1 each) and INR/KWD agree.
"""
import numpy as np, pandas as pd
R='/home/claude/market-data'
def g(f):
    s=pd.read_csv(f'{R}/data/global/{f}.csv',parse_dates=['date']).set_index('date').close
    s=s[~s.index.duplicated()].dropna(); return s[s>0]
G,S,I,K,D=g('CMD_GOLD'),g('CMD_SILVER'),g('FX_USDINR'),g('FX_USDKWD'),g('FX_DOLLAR_INDEX')
rng=np.random.default_rng(94)
ser={'GOLD_USD':(G,.20),'SILVER_USD':(S,.35),'GOLD_INR':((G*I.reindex(G.index).ffill()).dropna(),.15),
     'SILVER_INR':((S*I.reindex(S.index).ffill()).dropna(),.30),'GOLD_KWD':((G*K.reindex(G.index).ffill()).dropna(),.20),
     'SILVER_KWD':((S*K.reindex(S.index).ffill()).dropna(),.35)}
Dm=D.resample('ME').last(); dnov={d.year:(Dm.loc[d]/Dm.shift(1).loc[d]-1) for d in Dm.index if d.month==11}
rows=[]
for nm,(s,th) in ser.items():
    me=s.resample('ME').last().dropna(); pk=s.cummax().resample('ME').last()
    for y in range(2000,2026):
        try:
            n=me[(me.index.year==y)&(me.index.month==11)].iloc[0]; d=me[(me.index.year==y)&(me.index.month==12)].iloc[0]
            j=me[(me.index.year==y+1)&(me.index.month==1)].iloc[0]; p=pk[(pk.index.year==y)&(pk.index.month==11)].iloc[0]
        except IndexError: continue
        rows.append({'series':nm,'year':y,'m1':(d/n-1)*100,'m2':(j/n-1)*100,'deep':n<=p*(1-th),'dxy_up':dnov.get(y,np.nan)>0})
df=pd.DataFrame(rows); df.to_csv('r094.csv',index=False)
for nm,(s,th) in ser.items():
    print(f'\n== {nm}')
    for era,(a,b) in {'2000-14':(2000,2014),'2015-25':(2015,2025)}.items():
        ss=s[(s.index.year>=a)&(s.index.year<=b+1)]
        for h,col in ((21,'m1'),(42,'m2')):
            c=((ss.shift(-h)/ss-1)*100).dropna()
            for sp in ('all','deep','dxy_up','dxy_down'):
                x=df[(df.series==nm)&(df.year>=a)&(df.year<=b)]
                if sp=='deep': x=x[x.deep]
                if sp=='dxy_up': x=x[x.dxy_up]
                if sp=='dxy_down': x=x[~x.dxy_up]
                x=x[col]
                if len(x)==0: continue
                sims=np.array([rng.choice(c.values,len(x)).mean() for _ in range(3000)])
                print(f'{era} {col} {sp:8s} n{len(x):2d} avg {x.mean():+6.2f} up {100*(x>0).mean():3.0f}% | chance {c.mean():+5.2f} up {100*(c>0).mean():3.0f}% p {(sims>=x.mean()).mean():.2f}')
print('\nDeep-fall years detail:'); print(df[df.deep].round(1).to_string(index=False))
