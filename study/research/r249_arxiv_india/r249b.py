"""r249b: EF2-01 realistic execution check. Index close is a 30-min average (stale) -> lag-1 ACF partly fake.
Using 1-min data 2015-26: signal = sign(15:20 price today / 15:20 price yesterday - 1); enter at 15:20 today, exit 15:20 next day.
Also signal from official close (sign of close-to-close) but executed next day 9:20 -> 15:20 (next-open style). Cost 0.03% per side (futures)."""
import numpy as np,pandas as pd
R='/home/claude/market-data/data/intraday_long/'
for nm,f in (('Nifty','NIFTY50_1min_2015_2026.csv.gz'),('BankNifty','BANKNIFTY_1min_2015_2026.csv.gz')):
    m=pd.read_csv(R+f,parse_dates=['date']); m['hm']=m.date.dt.hour*100+m.date.dt.minute; m['d']=m.date.dt.normalize()
    p1520=m[m.hm<=1520].groupby('d').close.last(); p920=m[m.hm<=920].groupby('d').close.last(); cl=m.groupby('d').close.last()
    r=p1520.pct_change(); pos=np.sign(r)
    nxt=p1520.shift(-1)/p1520-1
    flip=(pos!=pos.shift(1)).astype(float)
    g=(pos*nxt).dropna(); net=g-0.0006*flip.reindex(g.index)
    cc=cl.pct_change(); pos2=np.sign(cc); intr=(p1520.shift(-1)/p920.shift(-1)-1); g2=(pos2*intr).dropna()-0.0006
    for lab,s in (('15:20->15:20 (signal 15:20)',net),('close-signal, next 9:20->15:20',g2)):
        y=s.groupby(s.index.year).sum()*100
        print(f"{nm:9s} {lab:32s} {s.mean()*100*250:+.1f}%/yr net, t {s.mean()/s.std()*np.sqrt(len(s)):+.2f} | "+' '.join(f"{k}:{v:+.0f}" for k,v in y.items()))
    print(f"{nm} lag1 ACF: official close {cc.autocorr(1):+.3f} vs 15:20 price {r.autocorr(1):+.3f}")
