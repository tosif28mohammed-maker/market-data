"""r381 (22 Dec 2026): AI-09B7B1 (YouTube, Growth...): 'Buy Nifty when PE ~19, sell/book when PE reaches 21-24'.
RULES BEFORE RESULTS: daily Nifty 50 PE (NSE, data/indices/index_valuation.csv, 2013-02 ->). In market (Nifty TRI proxy = price + DY/250 daily)
after PE<=buy, exit to cash (6%/yr) when PE>=sell. Grid buy 18/19/20 x sell 21/22/23/24. Cost 0.25% per round trip.
DEV only to 2024-06-30. Compare CAGR / maxDD / worst year vs buy-hold. NOTE: NSE switched PE to consolidated EPS ~Apr 2021 (level break)."""
import pandas as pd,numpy as np
d=pd.read_csv('/home/claude/market-data/data/indices/index_valuation.csv',low_memory=False)
d=d[d['index'].isin(['Nifty 50','CNX Nifty'])].copy(); d['date']=pd.to_datetime(d.date,errors='coerce')
for c in ['close','pe','dy']: d[c]=pd.to_numeric(d[c],errors='coerce')
d=d.dropna(subset=['date','close','pe']).sort_values('date').drop_duplicates('date').set_index('date')
d=d[d.index<='2024-06-30']; d['dy']=d.dy.ffill().fillna(1.3)
r=d.close.pct_change().fillna(0)+d.dy/100/250
print('days',len(d),d.index.min().date(),d.index.max().date(),'PE min/med/max',d.pe.min(),d.pe.median(),d.pe.max())
print('PE yearly median:',d.pe.groupby(d.index.year).median().round(1).to_dict())
def stats(x):
    eq=(1+x).cumprod(); y=len(x)/250
    return 100*(eq.iloc[-1]**(1/y)-1),100*(eq/eq.cummax()-1).min(),100*x.groupby(x.index.year).apply(lambda z:(1+z).prod()-1).min()
print('buy-hold   CAGR %.1f maxDD %.0f worstYr %.0f'%stats(r))
cash=0.06/250
for b in [18,19,20]:
    for s in [21,22,23,24]:
        pos=np.zeros(len(d)); p=0
        for i,pe in enumerate(d.pe.values):
            if p==0 and pe<=b: p=1
            elif p==1 and pe>=s: p=0
            pos[i]=p
        P=pd.Series(pos,index=d.index).shift(1).fillna(0)
        x=P*r+(1-P)*cash-P.diff().abs().fillna(0)*0.00125
        c,m,w=stats(x); print(f'buy<={b} sell>={s}: in-market {100*P.mean():.0f} pct, switches {int(P.diff().abs().sum())}, CAGR {c:.1f} maxDD {m:.0f} worstYr {w:.0f}')
