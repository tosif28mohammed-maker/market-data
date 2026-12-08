"""r188 (8 Dec 2026) idea i49: record-size IPO listing = market top?
RULE before results: listing date of an IPO that was the largest ever (in its market at that time).
India list -> Sensex; global list -> S&P500. Fwd 60/120/250 trading days vs all-day baseline, shuffle 5000x
(same n random dates, 1998+), max drawdown within 250d vs baseline. Dates are well-known history (listing day),
India: Reliance Power 2008-02-11, Coal India 2010-11-04, Paytm 2021-11-18, LIC 2022-05-17, Hyundai India 2024-10-22.
Global: ICBC 2006-10-27, Visa 2008-03-19, AgBank 2010-07-15, GM 2010-11-18, Alibaba 2014-09-19, Aramco 2019-12-11.
Anthropic 2026-11-19 (too recent, live only). n is tiny -> at best 'analysis'."""
import pandas as pd, numpy as np
def L(p):
    d=pd.read_csv(p,parse_dates=['date']).set_index('date'); return d['close']
rng=np.random.default_rng(11)
def study(s,dates,name):
    idx=s.index; rows=[]
    f={h:(s.shift(-h)/s-1)*100 for h in (60,120,250)}
    mdd=pd.Series([ (s.iloc[i:i+251].min()/s.iloc[i]-1)*100 if i+250<len(s) else np.nan for i in range(len(s))],index=idx)
    pos=[idx.searchsorted(pd.Timestamp(d)) for d in dates]
    for d,p in zip(dates,pos):
        rows.append(dict(date=d,**{f'f{h}':round(f[h].iloc[p],1) for h in f},mdd250=round(mdd.iloc[p],1)))
    R=pd.DataFrame(rows); print(name); print(R.to_string())
    for h in (60,120,250):
        b=f[h].loc['1998':].dropna(); o=R[f'f{h}'].dropna()
        sims=np.array([rng.choice(b.values,len(o)).mean() for _ in range(5000)])
        print(f' f{h}: event {o.mean():.1f} (down {int((o<0).sum())}/{len(o)}) base {b.mean():.1f}  base down% {(b<0).mean()*100:.0f}  p(lower)={(sims<=o.mean()).mean():.3f}')
    b=mdd.loc['1998':].dropna(); o=R.mdd250.dropna()
    sims=np.array([rng.choice(b.values,len(o)).mean() for _ in range(5000)])
    print(f' maxDD250: event {o.mean():.1f} base {b.mean():.1f} p(worse)={(sims<=o.mean()).mean():.3f}')
study(L('data/global/IN_SENSEX.csv'),['2008-02-11','2010-11-04','2021-11-18','2022-05-17','2024-10-22'],'INDIA record IPO -> Sensex')
study(L('data/global/US_SP500.csv'),['2006-10-27','2008-03-19','2010-07-15','2010-11-18','2014-09-19','2019-12-11'],'GLOBAL record IPO -> S&P500')
