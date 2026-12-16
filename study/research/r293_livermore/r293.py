"""r293: Reminiscences of a Stock Operator (Lefevre 1923) stock-level rules on u1000+u2000 panel (liq D dropped, 2003-26, survivor panel).
LEF-01 first-ever close above round number (100/200/300/500/1000/2000/5000...) vs matched non-round all-time-high crossing
LEF-02 failed breakout: after LEF-01/ATH event, if within 3 days close <= breakout level*1.003 -> exit; compare failed vs not
LEF-12 laggard in strong group: industry (>=5 names) 3m median >= +15% while stock 3m <= 0 -> fwd 20/60 excess (short claim) vs catch-up
LEF-16 weak day on strong day: stock <= -2% while EW market >= +1% (and Nifty proxy) -> fwd 5/20/60
LEF-14 rebound character: in uptrend (>200DMA, near 52wH within 10%), down day <= -1 ATR and no 50% rebound within 3 days -> fwd 20/60 vs rebounded
"""
import sys, numpy as np, pandas as pd
sys.path.insert(0, '/home/claude/market-data/study')
from ni_common import load, fwd, evaluate, thin, COST
P = load(); a = P['a']; c = P['c']; h = P['h']; l = P['l']
F, mkt = fwd(P, hs=(5, 20, 60))
r1 = a.pct_change(fill_method=None)
out = []
def show(rows, label, eras=('ALL', '2003-12', '2013-20', '2021-26', 'Nov23-now')):
    T = pd.DataFrame(rows)
    T = T[T.era.isin(eras)]
    cols = [x for x in ['h', 'era', 'n', 'excess', 'excess_med', 'raw_net', 'raw_win', 't_dates', 'placebo_excess', 'vs_placebo'] if x in T]
    s = f'\n### {label}\n' + T[cols].to_string(index=False)
    print(s); out.append(s)
# all-time high in available data (use raw close c, since round numbers are on traded price)
cmax_prev = c.cummax().shift(1)
ath = (c > cmax_prev) & (c.notna())
ath &= (c.expanding().count() > 250)  # need history
levels = np.array([100, 200, 300, 500, 1000, 2000, 3000, 5000, 10000])
def crossed_round(row_c, row_prev):
    return None
cv = c.values; pv = cmax_prev.values
rnd = np.zeros_like(cv, dtype=bool)
for L in levels:
    rnd |= (cv > L) & (pv <= L)
rnd = pd.DataFrame(rnd, index=c.index, columns=c.columns) & ath
nonrnd = ath & ~rnd
ev1 = thin(rnd, 60); pl1 = thin(nonrnd, 60)
show(evaluate(ev1, F, 'LEF-01', placebo=pl1), f'LEF-01 first close above round number (n_events {int(ev1.sum().sum())}) vs placebo = other ATH crossings')
# LEF-02 failure within 3 days
brk_lvl = cmax_prev  # breakout level = previous max
fail = pd.DataFrame(False, index=c.index, columns=c.columns)
for k in (1, 2, 3):
    fail |= (c.shift(-k) <= brk_lvl * 1.003)
ev_all = thin(ath, 60)
# measure from day 3 after event (realistic exit/hold decision at day 3)
F3 = {}
lr = np.log1p(r1.where(r1.abs() < .5).fillna(0)); cl = lr.cumsum(); lm = np.log1p(mkt.fillna(0)).cumsum()
for H in (20, 60):
    fr = np.expm1(cl.shift(-(H + 3)) - cl.shift(-3)) * 100; fm = np.expm1(lm.shift(-(H + 3)) - lm.shift(-3)) * 100
    F3[H] = (fr, fr.sub(fm, axis=0))
show(evaluate(ev_all & fail, F3, 'LEF-02 failed', hs=(20, 60), placebo=ev_all & ~fail), f'LEF-02 ATH breakout that failed within 3d (measured from day3) vs placebo = held breakouts; n_fail {int((ev_all&fail).sum().sum())} of {int(ev_all.sum().sum())}')
# LEF-12 laggard
info = pd.read_csv('/home/claude/market-data/data/fund/info.csv').set_index('symbol')
ind = info.industry.reindex(a.columns)
r63 = a / a.shift(63) - 1
med = pd.DataFrame(index=a.index, columns=a.columns, dtype=float)
cnt = pd.DataFrame(index=a.index, columns=a.columns, dtype=float)
for g, cols in ind.dropna().groupby(ind.dropna()).groups.items():
    cols = list(cols)
    if len(cols) < 5: continue
    m = r63[cols].median(axis=1); n = r63[cols].notna().sum(axis=1)
    for col in cols: med[col] = m; cnt[col] = n
strong = (med >= 0.15) & (cnt >= 5)
lag = strong & (r63 <= 0)
lead = strong & (r63 >= med)
mon = pd.Series(a.index.to_period('M'), index=a.index)
monthend = mon != mon.shift(-1)
ev12 = lag & monthend.values[:, None]; pl12 = (strong & ~lag) & monthend.values[:, None]
show(evaluate(ev12, F, 'LEF-12', hs=(20, 60), placebo=pl12), f'LEF-12 laggard (3m<=0) in strong industry (median 3m>=15%), month-end; placebo = other names same groups (n {int(ev12.sum().sum())})')
# LEF-16 weak on strong day
MU = (mkt >= 0.01).values[:, None]
ev16 = (r1 <= -0.02) & MU & (r1.abs() < .5)
pl16 = (r1 >= -0.005) & (r1 <= 0.02) & MU
ev16 = thin(ev16, 20)
show(evaluate(ev16, F, 'LEF-16', placebo=pl16), f'LEF-16 stock <=-2% on market >=+1% day (n {int(ev16.sum().sum())}); placebo = stocks flat-to-up on same kind of days')
# LEF-14 rebound character
tr = pd.concat([h - l, (h - a.shift(1) * (h / a).fillna(1)).abs()], axis=0).groupby(level=0).max() if False else (h - l)
atr = (tr / a).rolling(20).mean()
up = (a > a.rolling(200).mean()) & (a >= 0.9 * a.rolling(250).max())
drop = (r1 <= -atr) & up & (r1 <= -0.02)
prevc = a.shift(1)
reb = pd.DataFrame(False, index=a.index, columns=a.columns)
for k in (1, 2, 3):
    reb |= (a.shift(-k) >= a + 0.5 * (prevc - a))
ev14 = thin(drop & ~reb, 20); pl14 = drop & reb
show(evaluate(ev14, F3, 'LEF-14 no-rebound', hs=(20, 60), placebo=pl14), f'LEF-14 uptrend stock big down day with NO 50% rebound in 3d (measured from day3) vs rebounded (n {int(ev14.sum().sum())})')
open('/home/claude/market-data/study/research/r293_livermore/r293_out.txt', 'w').write('\n'.join(out))
