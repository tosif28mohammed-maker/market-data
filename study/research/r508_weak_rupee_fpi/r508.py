"""r508 (26 Dec 2026) i438 — NIYAM PEHLE: mahine ke ant USDINR apne 250-din high ke 0.5% andar (record kamzor rupaya).
 A: usi mahine FPI net > 0 (videshi sasta Bharat khareed rahe)  B: FPI net < 0.  Agle 3/6 mahine Nifty (price) vs sab mahine.
 Chance: utne hi random mahine 5000x. Dev ..2024-06, holdout 2024-07+. Kaaran: currency risk premium (sasta rupaya = videshi ke liye discount)."""
import pandas as pd,numpy as np
R='/home/claude/market-data'
rd=lambda p:pd.read_csv(f'{R}/{p}',parse_dates=['date']).drop_duplicates('date').set_index('date').sort_index().close
fx=rd('data/global/FX_USDINR.csv');nf=rd('data/NIFTY.csv')
hi=fx.rolling(250).max();rec=(fx>=hi*0.995).resample('ME').last()
f=pd.read_csv(f'{R}/data/fii/fii_monthly_tapetide.csv');f.index=pd.PeriodIndex(f.month,freq='M').to_timestamp('M');fpi=f.fii_net_cr
nm=nf.resample('ME').last();f3=nm.shift(-3)/nm-1;f6=nm.shift(-6)/nm-1
D=pd.DataFrame({'rec':rec,'fpi':fpi,'f3':f3*100,'f6':f6*100}).dropna(subset=['fpi','rec'])
D['rec']=D.rec.astype(bool);rng=np.random.default_rng(0);HO=pd.Timestamp('2024-07-01')
print('mahine',len(D),D.index[0].date(),D.index[-1].date(),'| record-kamzor',int(D.rec.sum()))
for nm_,m in [('A rec+FPI kharid',D.rec&(D.fpi>0)),('B rec+FPI bikri',D.rec&(D.fpi<0)),('rec sab',D.rec)]:
    for h in ['f3','f6']:
        x=D[h];ok=x.notna();s=m&ok
        pl=np.array([x[ok].sample(int(s.sum()),random_state=int(k)).mean() for k in rng.integers(0,1e9,3000)]) if s.sum() else []
        dv=x[s&(D.index<HO)];hv=x[s&(D.index>=HO)]
        print(f'{nm_} {h}: n{int(s.sum())} avg {x[s].mean():+.2f} (sab {x[ok].mean():+.2f}) jeet {(x[s]>0).mean()*100:.0f}% chance-pctile {(pl<x[s].mean()).mean():.2f} | dev n{len(dv)} {dv.mean():+.2f} hold n{len(hv)} {hv.mean():+.2f}')
print(D[D.rec].assign(fpi=lambda z:z.fpi.round(0)).round(1).to_string())
