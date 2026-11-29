"""r103 (29 Nov 2026, decision day): after a deep crash, the FIRST up-week (gold >= +3% / silver >= +6%) after >= 2 straight
down weeks, while the dollar rose (DXY 20d > 0) -- what happens in the next 13 weeks? Three scenarios (Tosif's ask):
 A falls further = makes a new low below the post-crash low within 13 weeks AND 13w return < 0
 B flat = 13w return within -5..+5 (and not A)
 C bounces = 13w return > +5 (and not A)
RULE WRITTEN FIRST. Condition: drawdown from running peak >= 20% gold / >= 40% silver. Chance = all Fridays with the same
drawdown condition (placebo). Eras 2000-14 vs 2015-26, USD and INR (x FX_USDINR) and KWD (x FX_USDKWD).
Also: dollar up vs down split, and tranche plan check (buy 1/3 now, 1/3 if -5%, 1/3 if +8% close) vs lump sum.
"""
import numpy as np, pandas as pd
R='/home/claude/market-data'
def g(f):
    s=pd.read_csv(f'{R}/data/global/{f}.csv',parse_dates=['date']).set_index('date').close
    s=s[~s.index.duplicated()].dropna(); return s[s>0]
G,S,I,K,D=g('CMD_GOLD'),g('CMD_SILVER'),g('FX_USDINR'),g('FX_USDKWD'),g('FX_DOLLAR_INDEX')
d20=D/D.shift(20)-1
def conv(s,fx): return (s*fx.reindex(s.index).ffill()).dropna()
def run(s,up,ddth,lab):
    w=s.resample('W-FRI').last().dropna(); wr=w.pct_change(); pk=w.cummax(); dd=w/pk-1
    ev=[];base=[]
    for i in range(3,len(w)-13):
        if dd.iloc[i]> -ddth: continue
        f13=(w.iloc[i+13]/w.iloc[i]-1)*100
        low_before=w.iloc[max(0,i-8):i+1].min(); newlow=w.iloc[i+1:i+14].min()<low_before
        sc='A' if (newlow and f13<0) else ('B' if abs(f13)<=5 else 'C')
        rec=dict(d=w.index[i],f13=f13,sc=sc,dup=bool(d20.asof(w.index[i])>0))
        base.append(rec)
        if wr.iloc[i]>=up and wr.iloc[i-1]<0 and wr.iloc[i-2]<0: ev.append(rec)
    E=pd.DataFrame(ev);B=pd.DataFrame(base)
    out=[]
    for era,a,b in (('2000-14','2000','2014'),('2015-26','2015','2026')):
        e=E[(E.d>=a)&(E.d<=b+'-12-31')] if len(E) else E; bb=B[(B.d>=a)&(B.d<=b+'-12-31')]
        def fm(x): 
            if len(x)==0: return 'n0'
            return f"n{len(x)} f13 {x.f13.mean():+.1f} A{(x.sc=='A').mean()*100:.0f}/B{(x.sc=='B').mean()*100:.0f}/C{(x.sc=='C').mean()*100:.0f}"
        out.append(f"{lab} {era}: event {fm(e)} | dollar-up {fm(e[e.dup]) if len(e) else 'n0'} | chance {fm(bb)}")
    return out,E
for s,up,th,lab in ((G,0.03,0.20,'GOLD_USD'),(conv(G,I),0.03,0.20,'GOLD_INR'),(conv(G,K),0.03,0.20,'GOLD_KWD'),
                    (S,0.06,0.40,'SILVER_USD'),(conv(S,I),0.06,0.40,'SILVER_INR'),(conv(S,K),0.06,0.40,'SILVER_KWD')):
    o,E=run(s,up,th,lab); print('\n'.join(o))
    if lab.endswith('USD') and len(E): print('  events:',', '.join(f"{r.d:%Y-%m-%d}:{r.sc}{r.f13:+.0f}" for r in E.itertuples()))
# tranche plan vs lump sum, all chance Fridays in deep drawdown (gold USD / silver USD), 13 weeks
def tr(s,ddth,lab):
    w=s.resample('W-FRI').last().dropna(); dd=w/w.cummax()-1; res=[]
    for i in range(len(w)-13):
        if dd.iloc[i]>-ddth: continue
        p0=w.iloc[i]; fut=w.iloc[i+1:i+14]; end=w.iloc[i+13]
        buys=[p0]
        lo=fut[fut<=p0*0.95]; buys.append(lo.iloc[0] if len(lo) else end)
        hi=fut[fut>=p0*1.08]; buys.append(hi.iloc[0] if len(hi) else end)
        trr=np.mean([end/b-1 for b in buys])*100; lump=(end/p0-1)*100
        worst_t=min((fut.min()/b-1) for b in buys)*100
        res.append((trr,lump,(fut.min()/p0-1)*100))
    r=np.array(res); print(f"{lab} tranche 13w avg {r[:,0].mean():+.1f} vs lump {r[:,1].mean():+.1f}; lump worst-dip median {np.median(r[:,2]):.1f}, p10 {np.percentile(r[:,2],10):.1f}; tranche beats lump {np.mean(r[:,0]>r[:,1])*100:.0f}%")
tr(G,0.20,'GOLD'); tr(S,0.40,'SILVER')
print('LIVE', G.index[-1].date(), 'gold', G.iloc[-1], 'dd', round((G.iloc[-1]/G.max()-1)*100,1), '| silver', S.iloc[-1], 'dd', round((S.iloc[-1]/S.max()-1)*100,1), '| DXY20d', round(d20.iloc[-1]*100,2))
