"""r282 (16 Dec raat): test_queue daily candle rules on shares (u1000+u2000, liq D out), written before results.
 A FC-B7E02A Open=Low (open <= low*1.001) and close in top 10% of day range, day up >= 1% -> buy NEXT OPEN, hold 5/20d.
   Placebo: same-size green days (>=1%, close top 10%) where open != low.
 B AI-7B2174 bullish marubozu (body >= 85% of range, up day >=2%) closing at a new 52w high with volume > 1.5x 20d avg
   -> buy close, 20/60d. Placebo: 52wH breakouts with volume>1.5x that are NOT marubozu (momentum baseline).
 C FC-F0B774 marubozu (same) + delivery qty > 20d avg delivery qty (nse_hist deliv, 2008+) near 5-month (100d) low zone
   (close within 5% of 100d low = 'support') -> buy close 20d. Placebo: marubozu near 100d low without high delivery.
Excess vs EW, cost 0.25. Next-open entry for A uses open->close(h) returns."""
import sys, glob, numpy as np, pandas as pd
sys.path.insert(0, '/home/claude/market-data/study')
from ni_common import load, fwd, evaluate, thin, mfe_mae
P = load(); c = P['a']; O, H, L, V = P['o'], P['h'], P['l'], P['v']
F, mkt = fwd(P, hs=(5, 20, 60))
rng_ = (H - L); r1 = c.pct_change(fill_method=None)
toprng = (c - L) >= 0.9 * rng_
ol = O <= L * 1.001
baseA = (r1 >= 0.01) & toprng & (rng_ > 0)
evA = thin(baseA & ol, 10); plA = thin(baseA & ~ol, 10)
# next-open entry: forward from next open to close h days later, excess vs mkt same span (approx: mkt from close d)
a = c; nopen = O.shift(-1)
rows = []
for h in (5, 20):
    raw = (a.shift(-h) / nopen - 1) * 100
    mk = (1 + mkt.fillna(0)).cumprod(); mret = (mk.shift(-h) / mk - 1) * 100
    ex = raw.sub(mret, axis=0)
    for nm, e in [('A_openlow_nextopen', evA), ('A_placebo', plA)]:
        v = ex.where(e).stack().dropna(); rv = raw.where(e).stack().dropna() - 0.25
        rows.append(dict(study=nm, h=h, n=len(v), excess=round(v.mean(), 2), med=round(v.median(), 2), raw_net=round(rv.mean(), 2), win=round((rv > 0).mean()*100, 1),
                         w_l=round(rv[rv > 0].mean() / -rv[rv <= 0].mean(), 2), e2021=round(ex.loc['2021':].where(e.loc['2021':]).stack().mean(), 2)))
print(pd.DataFrame(rows).to_string(index=False))
body = (c - O).abs(); maru = (c > O) & (body >= 0.85 * rng_) & (r1 >= 0.02) & (rng_ > 0)
hi250 = c.rolling(250, min_periods=200).max(); newhi = (c >= hi250) & (c.shift(1) < hi250.shift(1))
vol15 = V > 1.5 * V.rolling(20).mean()
evB = thin(maru & newhi & vol15, 20); plB = thin(~maru & newhi & vol15, 20)
R = evaluate(evB, F, 'B_marubozu_52wH_vol', hs=(20, 60), placebo=plB)
D = pd.concat([pd.read_csv(f, usecols=['date', 'symbol', 'series', 'deliv_qty']) for f in sorted(glob.glob('/home/claude/nse_hist/deliv/*.csv.gz'))])
D = D[D.series == 'EQ']; D['date'] = pd.to_datetime(D.date)
DQ = D.pivot_table(index='date', columns='symbol', values='deliv_qty', aggfunc='last').reindex(index=c.index, columns=c.columns)
hd = DQ > DQ.rolling(20, min_periods=15).mean()
lo100 = c.rolling(100).min(); sup = c <= 1.05 * lo100.shift(1)
evC = thin(maru & sup & hd, 20); plC = thin(maru & sup & ~hd & DQ.notna(), 20)
R += evaluate(evC, F, 'C_maru_support_highdeliv', hs=(20, 60), placebo=plC)
R += evaluate(thin(maru & sup, 20), F, 'C2_maru_support_any', hs=(20, 60), placebo=thin(sup & ~maru & (r1 > 0), 20))
T = pd.DataFrame(R); pd.set_option('display.width', 250)
cols = ['study', 'h', 'era', 'n', 'excess', 'excess_med', 'raw_net', 'raw_win', 't_dates', 'placebo_excess', 'vs_placebo']
print(T[T.era.isin(['ALL', '2003-12', '2013-20', '2021-26', 'Nov23-now'])][cols].to_string(index=False)); T.to_csv('r282_table.csv', index=False)
