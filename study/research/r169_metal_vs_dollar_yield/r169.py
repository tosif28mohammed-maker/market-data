"""r169 (3 Dec 2026, gold daily task): metals rally WHILE dollar and US 10y yield both rise ("ulti chaal" / relative strength).
Today: 2 Dec gold +1.6%, silver +4.5% while DXY 104.85 (20-month high) and 10y 5.08% (new 20d high).
RULE WRITTEN FIRST: signal day = metal 3-day return >= +2% (gold) / >= +4% (silver) AND DXY 3-day change > 0 AND US10Y 3-day change > 0
 AND DXY at a 20-day closing high on that day. First signal per 20 trading days. Forward 5/20/60 days.
 Chance = all days (same era) and also all days with the same 'deep drawdown' state (>=20% gold / >=35% silver below running peak).
 Eras: A 2000-2014, B 2015-2026. Currencies: USD, INR (x USDINR), KWD (x USDKWD). Bootstrap p (5000 random picks of n days).
 PASS bar: both eras beat chance, p<0.1 in B, hit >= 40% for +5% target in 60d and avg win/avg loss >= 1.8.
"""
import numpy as np, pandas as pd
R='/home/claude/market-data'
def g(f):
    s=pd.read_csv(f'{R}/data/global/{f}.csv',parse_dates=['date']).set_index('date').close
    s=s[~s.index.duplicated()].dropna(); return s[s>0]
G,S,D,Y,I,K=[g(x) for x in ('CMD_GOLD','CMD_SILVER','FX_DOLLAR_INDEX','US_10Y','FX_USDINR','FX_USDKWD')]
rng=np.random.default_rng(169)
out=[]
def run(name,P,th,ddth):
    idx=P.index; d=D.reindex(idx).ffill(); y=Y.reindex(idx).ffill()
    r3=P/P.shift(3)-1; sig=(r3>=th)&(d-d.shift(3)>0)&(y-y.shift(3)>0)&(d>=d.rolling(20).max()-1e-9)
    ddp=P/P.cummax()-1; deep=ddp<=-ddth
    live=bool(sig.iloc[-1]) or bool(sig.iloc[-2])
    ev=[];last=-999
    for i,(dt,v) in enumerate(sig.items()):
        if v and i-last>20: ev.append(i); last=i
    print(f'\n== {name}: signals {len(ev)}; live last 2 bars: {live}; last={P.index[-1].date()} r3={r3.iloc[-1]*100:.1f}% dd={ddp.iloc[-1]*100:.0f}%')
    for cur,FX in (('USD',None),('INR',I),('KWD',K)):
        Q=P if FX is None else (P*FX.reindex(idx).ffill()).dropna()
        for h in (5,20,60):
            f=(Q.shift(-h)/Q-1)*100; f=f.reindex(idx)
            for era,(a,b) in (('A',('2000','2014')),('B',('2015','2026'))):
                e=[idx[i] for i in ev if a<=str(idx[i].year)<=b and not np.isnan(f.iloc[i])]
                if len(e)<3: continue
                v=f.loc[e]; base=f.loc[a:b].dropna(); based=f[deep].loc[a:b].dropna()
                bs=np.array([rng.choice(base.values,len(v)).mean() for _ in range(3000)])
                p=(bs>=v.mean()).mean()
                hit=(v>=5).mean()*100 if h==60 else np.nan
                w=v[v>0].mean() if (v>0).any() else 0; l=-v[v<0].mean() if (v<0).any() else np.nan
                row=dict(m=name,cur=cur,h=h,era=era,n=len(v),avg=round(v.mean(),2),chance=round(base.mean(),2),
                    chance_deep=round(based.mean(),2) if len(based) else np.nan,p_up=round(p,3),up=round((v>0).mean()*100),hit5=round(hit) if h==60 else '',wl=round(w/l,2) if l==l and l>0 else np.nan)
                out.append(row)
    # list deep-drawdown events
    for i in ev:
        if deep.iloc[i]:
            f60=(P.iloc[min(i+60,len(P)-1)]/P.iloc[i]-1)*100
            print('  deep event',P.index[i].date(),f'dd {ddp.iloc[i]*100:.0f}%  60d {f60:+.1f}%')
run('GOLD',G,0.02,0.20); run('SILVER',S,0.04,0.35)
df=pd.DataFrame(out); pd.set_option('display.width',200); print(df.to_string(index=False))
df.to_csv(f'{R}/study/research/r169_metal_vs_dollar_yield/r169.csv',index=False)
