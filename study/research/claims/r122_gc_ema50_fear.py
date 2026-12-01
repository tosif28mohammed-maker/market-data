# ROBOT
"""r122 (2 Dec 2026 02:11): three test_queue rules from 1 Dec laptop transcripts.
A AI-D5BC93: 50EMA crosses above 200EMA (golden cross) -> positional buy.
B AI-B7BE50: uptrend (50>200 EMA, 50EMA rising) stock dips to 50EMA (low <= 1.01*EMA50) and closes green above it -> buy.
C AI-57E509: after extreme fear (India VIX >= 90th pct of past 1y OR <15% stocks above 50DMA), stock with volume >= 2x 20d avg and +3% day within next 5 days -> buy.
Each vs placebo (same filter without the trigger). Basket excess vs equal-weight market, eras, cost 0.25%.
Target view: +10% before -7% within 60 days (close-based on adj OHLC proxy).
"""
import sys, os, numpy as np, pandas as pd
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..'))
from ni_common import load, fwd, evaluate, thin, mfe_mae, REPO

P = load(); a = P['a']; v = P['v']; o = P['o']; h_ = P['h']; l_ = P['l']
F, mkt = fwd(P, hs=(20, 60, 120))
e50 = a.ewm(span=50, adjust=False, min_periods=50).mean()
e200 = a.ewm(span=200, adjust=False, min_periods=200).mean()
up = e50 > e200


def tgt_hit(ev, tp=0.10, sl=0.07, H=60):
    hits = []; outs = []
    A = a.values; L = l_.values; Hh = h_.values
    for i, j in zip(*np.nonzero(ev.values)):
        if i + H >= len(a): continue
        p = A[i, j]
        if not np.isfinite(p): continue
        res = None
        for k in range(i + 1, i + H + 1):
            if L[k, j] <= p * (1 - sl): res = -sl * 100; break
            if Hh[k, j] >= p * (1 + tp): res = tp * 100; break
        if res is None:
            x = A[i + H, j]
            if not np.isfinite(x): continue
            res = (x / p - 1) * 100
        outs.append(res); hits.append(res == tp * 100)
    outs = np.array(outs)
    return dict(n=len(outs), hit=round(np.mean(hits) * 100, 1), avg_net=round(outs.mean() - 0.25, 2))


rows = []; tg = []
# A golden cross
gc = up & ~up.shift(1, fill_value=False) & e200.notna() & e200.shift(1).notna()
gc = thin(gc, 120)
pl_up = up & e200.notna()
rows += evaluate(gc, F, 'A_goldencross', hs=(20, 60, 120), placebo=pl_up)
tg.append(('A_goldencross', tgt_hit(gc)))
# B 50EMA pullback bounce
rising = e50 > e50.shift(10)
touch = (l_ <= e50 * 1.01) & (a > e50) & (a > o) & up & rising
touch = thin(touch.fillna(False), 20)
pl_b = up & rising & (a > e50 * 1.05)
rows += evaluate(touch, F, 'B_ema50_bounce', hs=(20, 60, 120), placebo=pl_b)
tg.append(('B_ema50_bounce', tgt_hit(touch)))
# C fear episode
vix = pd.read_csv(f'{REPO}/data/INDIAVIX.csv', parse_dates=['date']).set_index('date').close
vixp = vix.rolling(250, min_periods=200).quantile(0.9)
fear_v = (vix >= vixp).reindex(a.index).fillna(False)
breadth = (a > a.rolling(50).mean()).sum(axis=1) / a.notna().sum(axis=1)
fear_b = breadth < 0.15
fear = fear_v | fear_b
fear5 = fear.astype(int).rolling(6, min_periods=1).max().astype(bool)  # fear today or within last 5 days
r1 = a.pct_change(fill_method=None)
spike = (v >= 2 * v.rolling(20).mean().shift(1)) & (r1 >= 0.03)
ev_c = thin(spike.mul(fear5, axis=0).astype(bool), 20)
pl_c = thin(spike.mul(~fear5, axis=0).astype(bool), 20)
rows += evaluate(ev_c, F, 'C_fear_spike', hs=(20, 60, 120), placebo=pl_c)
tg.append(('C_fear_spike', tgt_hit(ev_c)))
tg.append(('C_placebo_spike_nofear', tgt_hit(pl_c)))
# random large sample baseline for target view: every 20th day all stocks with data
base = pd.DataFrame(False, index=a.index, columns=a.columns); base.iloc[::20] = a.iloc[::20].notna()
tg.append(('baseline_every20d', tgt_hit(base)))
tg.append(('baseline_uptrend_every20d', tgt_hit(base & up)))
print('fear days', int(fear.sum()), 'vix', int(fear_v.sum()), 'breadth', int(fear_b.sum()))
df = pd.DataFrame(rows)
pd.set_option('display.width', 250); pd.set_option('display.max_columns', 30)
print(df.to_string(index=False))
for n, t in tg: print('TARGET', n, t)
for n, ev in [('A', gc), ('B', touch), ('C', ev_c)]: print('MFE/MAE60', n, mfe_mae(P, ev, 60))
