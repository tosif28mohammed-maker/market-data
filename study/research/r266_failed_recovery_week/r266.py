"""r266: 'Failed recovery week' (like week to 11 Dec 2026: gold -1.7%, silver -5.6% after 2 up-weeks).
RULE WRITTEN BEFORE RESULTS: weekly (Fri) closes. Event = this week <= -X% AND the previous 2 weeks together >= +Y%
AND price >= 20% below its 52-week high (deep-fall context). Gold X=1.5 Y=5; silver X=5 Y=8. Cooldown 4 weeks.
Forward 4 and 13 weeks. Chance = all weeks in the same deep-fall context (20%+ below 52w high), 3000 random draws, two-sided p.
Eras 2000-14 / 2015-26. Currencies USD, INR (x USDINR), KWD (x USDKWD). Scenario: DXY week up vs down. Study only."""
import pandas as pd,numpy as np
G='data/global/'
def g(f): d=pd.read_csv(G+f+'.csv',parse_dates=['date']).set_index('date'); return d['adj'].where(d['adj']>0,d['close'])
inr=g('FX_USDINR'); kwd=g('FX_USDKWD'); dxy=g('FX_DOLLAR_INDEX')
rng=np.random.default_rng(266)
for name,X,Y in [('CMD_GOLD',1.5,5),('CMD_SILVER',5,8)]:
    base=g(name).dropna(); base=base[base.index>='2000-01-01']
    for cur in ['USD','INR','KWD']:
        p=base if cur=='USD' else base*(inr if cur=='INR' else kwd).reindex(base.index).ffill()
        w=p.resample('W-FRI').last().dropna(); d=dxy.resample('W-FRI').last().reindex(w.index).ffill()
        r=w.pct_change()*100; prev2=(w.shift(1)/w.shift(3)-1)*100; dd=(w/w.rolling(52,min_periods=26).max()-1)*100
        f={h:(w.shift(-h)/w-1)*100 for h in [4,13]}
        ctx=dd<=-20
        ev=[];last=-99
        for i,dt in enumerate(w.index):
            if r.iloc[i]<=-X and prev2.iloc[i]>=Y and ctx.iloc[i] and i-last>=4: ev.append(dt); last=i
        print(f'\n=== {name} {cur}: events n{len(ev)} (last: {[str(e.date()) for e in ev[-3:]]})')
        for era,(a,b) in {'2000-14':('2000','2014'),'2015-26':('2015','2026')}.items():
            E=[e for e in ev if a<=str(e.year)<=b]
            for h in [4,13]:
                x=f[h].loc[E].dropna(); bs=f[h][ctx].loc[a:b].dropna()
                if len(x)==0: print(f'  {era} {h}w: n0'); continue
                sims=np.array([bs.sample(len(x),random_state=int(rng.integers(1e9))).mean() for _ in range(3000)])
                pv=(np.abs(sims-sims.mean())>=abs(x.mean()-sims.mean())).mean()
                print(f'  {era} {h:>2}w: n{len(x)} mean {x.mean():+.2f} up {(x>0).mean()*100:.0f}% | chance {bs.mean():+.2f} up {(bs>0).mean()*100:.0f}% p {pv:.2f}')
        if cur=='USD':
            D=pd.DataFrame({'f4':f[4].loc[ev],'f13':f[13].loc[ev],'dxyup':(d.pct_change()>0).loc[ev]}).dropna()
            print(' scenario DXY week up?'); print(D.groupby('dxyup')[['f4','f13']].agg(['mean','count']).round(2).to_string())
            print(D.round(1).to_string())
