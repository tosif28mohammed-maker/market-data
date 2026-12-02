# r163: five Gemini test_queue daily rules (RULES WRITTEN BEFORE RESULTS), u500 panel (liquidity D removed), top-500 by 60d turnover.
# Event = buy at event-day close; excess vs EW market at 5/20/60d (ni_common.evaluate, dates = units, eras, cost 0.25%).
# A  AI-214DA4: close crosses above EMA50. A_weak = body < 0.5x 20d avg body AND vol < 20d avg vol; A_strong = body >= 1.5x AND vol >= 1.5x. Claim: weak worse than strong.
# B  AI-A5D87E: breakout close > prior 20d high on vol >= 2x 50d avg, AND in prior 10 days a dip (low <= 0.95 x 20d-high) with avg vol of those 10d < 0.8x 50d avg ('low-volume dip'). Control B0 = same breakout without the low-vol dip.
# C  AI-2692AA: high-volume red candle (close<open, body >= 1.5x 20d avg body, vol >= 2.5x 50d avg). C_short = within next 5d close < its low (event at that close; short gains if excess<0). C_cover = close > its high within 5d (long).
# D  AI-A2A411: every 5th day rank top-500 by 5d return; bottom 20% vs top 20% next 5/20d (rule: cut the bottom).
# E  AI-BA4D88: Healthcare (data/fund/info.csv sector) within 5% of 252d high, close > rising 50DMA (50DMA > 10d ago), during market pullback (EW market index <= -3% from its 20d high). Control E0 = non-Healthcare same condition.
import sys, numpy as np, pandas as pd
sys.path.insert(0, '/home/claude/market-data/study')
from ni_common import load, fwd, evaluate, thin
P = load(); O, H, L, A, V, C0 = P['o'], P['h'], P['l'], P['a'], P['v'], P['c']
F, mkt = fwd(P, (5, 20, 60))
TV = (C0 * V).rolling(60, min_periods=40).median(); U = TV.rank(axis=1, ascending=False) <= 500
body = (A - O).abs(); ab = body.rolling(20).mean().shift(); av20 = V.rolling(20).mean().shift(); av50 = V.rolling(50).mean().shift()
ema = A.ewm(span=50, adjust=False, min_periods=50).mean()
x50 = (A > ema) & (A.shift() <= ema.shift()) & U
ev = {}
ev['A_all_ema50x'] = x50
ev['A_weak'] = x50 & (body < 0.5 * ab) & (V < av20)
ev['A_strong'] = x50 & (body >= 1.5 * ab) & (V >= 1.5 * av20) & (A > O)
h20 = H.rolling(20).max().shift()
bo = (A > h20) & (V >= 2 * av50) & U
dip = (L.rolling(10).min().shift() <= 0.95 * h20) & (V.rolling(10).mean().shift() < 0.8 * av50)
ev['B_lowvoldip_bo'] = bo & dip
ev['B0_bo_no_dip'] = bo & ~dip
red = (A < O) & (body >= 1.5 * ab) & (V >= 2.5 * av50) & U
lowr = L.where(red).ffill(limit=5); highr = H.where(red).ffill(limit=5)
redrecent = red.rolling(5).max().shift().fillna(0).astype(bool)
cs = redrecent & (A < lowr) & (A.shift() >= lowr.shift())
cc = redrecent & (A > highr) & (A.shift() <= highr.shift())
ev['C_short_break_low'] = cs
ev['C_cover_break_high'] = cc
ev['C_redday_itself'] = red
r5 = A / A.shift(5) - 1
r5u = r5.where(U); q = r5u.rank(axis=1, pct=True)
every5 = pd.Series(np.arange(len(A)) % 5 == 0, index=A.index)
m5 = pd.DataFrame(np.repeat(every5.values[:, None], A.shape[1], 1), index=A.index, columns=A.columns)
ev['D_bottom20_5d'] = (q <= 0.2) & m5
ev['D_top20_5d'] = (q >= 0.8) & m5
info = pd.read_csv('/home/claude/market-data/data/fund/info.csv').set_index('symbol').sector
hc = pd.Series(A.columns.map(lambda s: info.get(s) == 'Healthcare'), index=A.columns)
ma50 = A.rolling(50).mean(); h252 = H.rolling(252).max()
eq = (1 + mkt.fillna(0)).cumprod(); pull = (eq / eq.rolling(20).max() - 1) <= -0.03
pullm = pd.DataFrame(np.repeat(pull.values[:, None], A.shape[1], 1), index=A.index, columns=A.columns)
cond = (A >= 0.95 * h252) & (A > ma50) & (ma50 > ma50.shift(10)) & pullm & U
ev['E_health_strong_in_pullback'] = cond & hc.values
ev['E0_other_strong_in_pullback'] = cond & ~hc.values
rows = []
for k, e in ev.items():
    e = e.fillna(False).astype(bool); e.loc[:'2003-12-31'] = False
    if not k.startswith('D_'): e = thin(e, 20)
    rows += evaluate(e, F, k)
R = pd.DataFrame(rows); R.to_csv('r163_table.csv', index=False)
pd.set_option('display.width', 250); pd.set_option('display.max_rows', 500)
print(R[R.era.isin(['ALL', '2003-12', '2013-20', '2021-26', 'Nov23-now'])][['study', 'h', 'era', 'n', 'dates', 'excess', 'excess_med', 'win_vs_mkt', 'raw_net', 'raw_win', 't_dates']].to_string(index=False))
