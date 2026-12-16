"""r276 (16 Dec 2026) i326: a new / returning central-bank gold buyer is announced -> gold (USD, INR) next 20/60/120 days.
RULE before results: event dates (announcement/first report, approx +-2 weeks): PBoC reveal 2009-04-24; RBI-IMF 200t 2009-11-03;
Mexico Banxico ~100t 2011-04-01; Bank of Korea first in 13y 2011-08-02; Poland NBP first since 1998 2018-08-28; Hungary 10x 2018-10-16;
Czech CNB starts 2023-04-20. (Bank of Korea Dec 2026 = live, not in sample.) Chance = 5000 random sets of 7 dates 2003-2026.
n=7 -> estimate only; overlapping 2009 / 2018 pairs noted."""
import numpy as np, pandas as pd
rng=np.random.default_rng(276)
g=pd.read_csv('/home/claude/market-data/data/global/CMD_GOLD.csv',parse_dates=['date']).set_index('date').close
fx=pd.read_csv('/home/claude/market-data/data/global/FX_USDINR.csv',parse_dates=['date']).set_index('date').close
gi=(g*fx.reindex(g.index).ffill()).dropna()
EV=['2009-04-24','2009-11-03','2011-04-01','2011-08-02','2018-08-28','2018-10-16','2023-04-20']
for nm,s in [('gold USD',g[g>0]),('gold INR',gi)]:
    s=s.loc['2003':]; ix=s.index
    for h in [20,60,120]:
        R=(s.shift(-h)/s-1)*100; ev=[ix.searchsorted(pd.Timestamp(d)) for d in EV]; x=R.iloc[ev]
        pool=R.dropna().values; sims=np.array([rng.choice(pool,len(x)).mean() for _ in range(5000)])
        print(f"{nm} {h}d: events {' '.join(f'{v:+.1f}' for v in x.values)} | mean {x.mean():+.2f} up {(x>0).mean()*100:.0f}% | normal {pool.mean():+.2f} p {(sims>=x.mean()).mean():.2f}")
# scenario: gold trend at event (above 200DMA?) and dollar 60d before
d=pd.read_csv('/home/claude/market-data/data/global/FX_DOLLAR_INDEX.csv',parse_dates=['date']).set_index('date').close
s=g[g>0]; m=s.rolling(200).mean()
for e in EV:
    i=s.index.searchsorted(pd.Timestamp(e)); t=s.index[i]
    print(e, 'gold>200DMA', bool(s.iloc[i]>m.iloc[i]), 'gold prior60', round((s.iloc[i]/s.iloc[i-60]-1)*100,1), 'DXY prior60', round((d.asof(t)/d.asof(s.index[i-60])-1)*100,1), 'next60', round((s.iloc[i+60]/s.iloc[i]-1)*100,1))
