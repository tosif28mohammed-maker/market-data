"""r274: Dollar at a new 1-year high while gold/silver are deep below their 52-week high (like 15 Dec 2026: DXY ~106, 21-month high;
gold ~-30%, silver ~-55% from peak).
RULE WRITTEN BEFORE RESULTS: daily closes. Event = DXY close is the highest of the last 250 trading days AND metal close >= 25% below
its 250-day high. Cooldown 20 trading days. Forward 20 and 60 trading days.
Chance = all days in the same deep-fall context (metal >= 25% below 250d high), 3000 random draws, two-sided p.
Eras 2000-14 / 2015-26. Currencies USD, INR (x USDINR), KWD (x USDKWD). Scenario: US 10y 20-day change up vs down. Study only."""
import pandas as pd,numpy as np
G='data/global/'
def g(f): d=pd.read_csv(G+f+'.csv',parse_dates=['date']).set_index('date'); return d['adj'].where(d['adj']>0,d['close'])
inr=g('FX_USDINR'); kwd=g('FX_USDKWD'); dxy=g('FX_DOLLAR_INDEX'); ty=g('US_10Y')
rng=np.random.default_rng(274)
for name in ['CMD_GOLD','CMD_SILVER']:
    base=g(name).dropna(); base=base[base.index>='1999-01-01']
    for cur in ['USD','INR','KWD']:
        p=base if cur=='USD' else base*(inr if cur=='INR' else kwd).reindex(base.index).ffill()
        p=p.dropna(); d=dxy.reindex(p.index).ffill(); t=ty.reindex(p.index).ffill()
        dxyhi=d>=d.rolling(250,min_periods=200).max()
        dd=(p/p.rolling(250,min_periods=200).max()-1)*100; ctx=dd<=-25
        f={h:(p.shift(-h)/p-1)*100 for h in [20,60]}
        ev=[];last=-99
        for i,dt in enumerate(p.index):
            if dt.year<2000: continue
            if dxyhi.iloc[i] and ctx.iloc[i] and i-last>=20: ev.append(dt); last=i
        print(f'\n=== {name} {cur}: events n{len(ev)} (last: {[str(e.date()) for e in ev[-4:]]})')
        for era,(a,b) in {'2000-14':('2000','2014'),'2015-26':('2015','2026')}.items():
            E=[e for e in ev if a<=str(e.year)<=b]
            for h in [20,60]:
                x=f[h].loc[E].dropna(); bs=f[h][ctx].loc[a:b].dropna()
                if len(x)==0 or len(bs)==0: print(f'  {era} {h}d: n{len(x)} (ctx n{len(bs)})'); continue
                sims=np.array([bs.sample(len(x),replace=True,random_state=int(rng.integers(1e9))).mean() for _ in range(3000)])
                pv=(np.abs(sims-sims.mean())>=abs(x.mean()-sims.mean())).mean()
                print(f'  {era} {h:>2}d: n{len(x)} mean {x.mean():+.2f} up {(x>0).mean()*100:.0f}% | chance {bs.mean():+.2f} up {(bs>0).mean()*100:.0f}% p {pv:.2f}')
        if cur=='USD':
            D=pd.DataFrame({'f20':f[20].loc[ev],'f60':f[60].loc[ev],'y10up':(t.diff(20)>0).loc[ev]}).dropna()
            print(' scenario 10y 20d up?'); print(D.groupby('y10up')[['f20','f60']].agg(['mean','count']).round(2).to_string())
            print(D.round(1).to_string())
