"""r180 (6 Dec 2026): S2 WEEKLY CONFIRMATION after a deep crash -- buy now, or wait for a pullback?
RULE WRITTEN FIRST (before looking at results):
 Event = first Friday close >= 8% above the lowest Friday close of the last 13 weeks, while the metal is still
 >= 20% (gold) / >= 40% (silver) below its running peak, and the PREVIOUS Friday was not already >= 8% above that low.
 Split: dollar week UP (DXY weekly change > 0, like now: 104.0 -> 104.9) vs DOWN. Also 2 straight up-weeks (like now).
 Measures: forward 4/13/26 weeks; % of events where price came back to <= trigger close -3% within 8 weeks (pullback entry);
 pullback entry (buy at trigger*0.97 if touched within 8w else at week-8 close) vs buy at trigger, 26w.
 Chance = all Fridays with the same drawdown condition. Eras 2000-14 vs 2015-26. USD, INR (xUSDINR), KWD (xUSDKWD).
 Bar: 26w up >= ~60% AND mean beats chance with p<0.1 in BOTH eras to call it PASS.
"""
import numpy as np, pandas as pd
R='/home/claude/market-data'
def g(f):
    s=pd.read_csv(f'{R}/data/global/{f}.csv',parse_dates=['date']).set_index('date').close
    s=s[~s.index.duplicated()].dropna(); return s[s>0]
G,S,I,K,D=g('CMD_GOLD'),g('CMD_SILVER'),g('FX_USDINR'),g('FX_USDKWD'),g('FX_DOLLAR_INDEX')
Dw=D.resample('W-FRI').last().pct_change()
def conv(s,fx): return (s*fx.reindex(s.index).ffill()).dropna()
rng=np.random.default_rng(7)
def pval(ev,base,n=4000):
    if len(ev)<2: return np.nan
    m=np.mean(ev); bs=[np.mean(rng.choice(base,len(ev))) for _ in range(n)]
    return np.mean(np.array(bs)>=m)
def run(s,ddth,lab):
    w=s.resample('W-FRI').last().dropna(); dd=w/w.cummax()-1; wr=w.pct_change()
    lo13=w.rolling(13).min(); above=(w/lo13-1)>=0.08
    rows=[]
    for i in range(14,len(w)-26):
        if dd.iloc[i]>-ddth: continue
        p=w.iloc[i]; f=lambda h:(w.iloc[i+h]/p-1)*100
        fut8=w.iloc[i+1:i+9]; pb=fut8[fut8<=p*0.97]; touched=len(pb)>0
        entry=p*0.97 if touched else w.iloc[i+8]
        rows.append(dict(d=w.index[i],ev=bool(above.iloc[i] and not above.iloc[i-1]),f4=f(4),f13=f(13),f26=f(26),
            touched=touched,pb26=(w.iloc[i+26]/entry-1)*100,dup=bool(Dw.asof(w.index[i])>0),
            two=bool(wr.iloc[i]>0 and wr.iloc[i-1]>0)))
    A=pd.DataFrame(rows); out=[]
    for era,a,b in (('2000-14','2000','2014-12-31'),('2015-26','2015','2026-12-31')):
        x=A[(A.d>=a)&(A.d<=b)]; e=x[x.ev]
        def fm(z):
            if len(z)==0: return 'n0'
            return (f"n{len(z)} 4w {z.f4.mean():+.1f} 13w {z.f13.mean():+.1f} 26w {z.f26.mean():+.1f} ({(z.f26>0).mean()*100:.0f}% up, "
                    f"p {pval(z.f26.values,x.f26.values):.2f}) pullback-3% {z.touched.mean()*100:.0f}% | pb-entry26 {z.pb26.mean():+.1f}")
        out.append(f"{lab} {era}: S2 {fm(e)}\n    dollar-up {fm(e[e.dup])}\n    dollar-down {fm(e[~e.dup])}\n    2 up-weeks {fm(e[e.two])}\n    chance n{len(x)} 4w {x.f4.mean():+.1f} 13w {x.f13.mean():+.1f} 26w {x.f26.mean():+.1f} ({(x.f26>0).mean()*100:.0f}% up) pullback {x.touched.mean()*100:.0f}%")
    return out,A[A.ev]
for s,th,lab in ((G,0.20,'GOLD_USD'),(conv(G,I),0.20,'GOLD_INR'),(conv(G,K),0.20,'GOLD_KWD'),
                 (S,0.40,'SILVER_USD'),(conv(S,I),0.40,'SILVER_INR'),(conv(S,K),0.40,'SILVER_KWD')):
    o,E=run(s,th,lab); print('\n'.join(o))
    if lab.endswith('USD'):
        print('  events:',', '.join(f"{r.d:%Y-%m-%d}{'$up' if r.dup else '$dn'}:{r.f26:+.0f}{'(pb)' if r.touched else ''}" for r in E.itertuples()))
# live check
for s,th,lab in ((G,0.20,'GOLD'),(S,0.40,'SILVER')):
    w=s.resample('W-FRI').last().dropna(); lo=w.rolling(13).min()
    print('LIVE',lab,w.index[-1].date(),round(w.iloc[-1],2),'13w low',round(lo.iloc[-1],2),'above low %',round((w.iloc[-1]/lo.iloc[-1]-1)*100,1),
          'prev %',round((w.iloc[-2]/lo.iloc[-2]-1)*100,1),'dd',round((w.iloc[-1]/w.cummax().iloc[-1]-1)*100,1),'DXY wk',round(Dw.iloc[-1]*100,2))
