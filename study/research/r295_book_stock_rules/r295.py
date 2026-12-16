"""r295: stock-level rules from old books on u1000+u2000 panel (2003-26, liq D dropped, survivor panel).
LEF-22 Livermore: bonus/split = distribution -> post-ex 20/60d underperform. Events study/results/events_bonus_split.csv (yfinance split dates).
       Placebo: same-day-type stocks with similar prior 40d excess (momentum-matched bucket).
TSES-10 Crump 'when told to buy, sell': +15% in 5d with volume >=5x 50d avg -> fwd 20/60/120 excess
SSS-06 Butler stop-run: close below 20d low by <=2%, then back above that low within 3 days -> fwd 10/20 vs breaks not reclaimed
AC29-03 Harper: >=50% below 3y high ('cheap vs boom') -> fwd 6/12m; split by dividend payer (last 12m) vs non-payer
SSS-09 Butler: dividend payers fall less in Nifty corrections >=10%
"""
import sys, numpy as np, pandas as pd
sys.path.insert(0, '/home/claude/market-data/study')
from ni_common import load, fwd, evaluate, thin
P = load(); a = P['a']; c = P['c']; v = P['v']
F, mkt = fwd(P, hs=(5, 10, 20, 60, 120, 250))
r1 = a.pct_change(fill_method=None); r1 = r1.where(r1.abs() < .5)
out = []
def show(rows, label, eras=('ALL', '2003-12', '2013-20', '2021-26', 'Nov23-now')):
    T = pd.DataFrame(rows); T = T[T.era.isin(eras)]
    cols = [x for x in ['h', 'era', 'n', 'excess', 'excess_med', 'raw_net', 'raw_win', 't_dates', 'placebo_excess', 'vs_placebo'] if x in T]
    s = f'\n### {label}\n' + T[cols].to_string(index=False); print(s); out.append(s)
def P_(s): print(s); out.append(s)
# market cumulative for excess windows
lm = np.log1p(mkt.fillna(0)).cumsum(); la = np.log1p(r1.fillna(0)).cumsum()
ex40 = (np.expm1(la - la.shift(40)) - np.expm1(lm - lm.shift(40)).values[:, None]) * 100
# LEF-22
SP = pd.read_csv('/home/claude/market-data/study/results/events_bonus_split.csv', parse_dates=['ex_date'])
ev = pd.DataFrame(False, index=a.index, columns=a.columns)
for _, rw in SP.iterrows():
    if rw.symbol not in ev.columns: continue
    i = a.index.searchsorted(rw.ex_date)
    if 0 < i < len(a): ev.iloc[i - 1, ev.columns.get_loc(rw.symbol)] = True  # stand at close before ex-day
# placebo: any stock-day with prior-40d excess in same 10pp bucket as event distribution -> approximate by weighting: pick days with ex40 between 0 and 30 (event median ~6, IQR -3..20)
pl = (ex40 > -5) & (ex40 < 25)
evm = ev & pl
P_(f'LEF-22 events matched in panel: {int(ev.sum().sum())}, with prior40 in (-5,25): {int(evm.sum().sum())}')
show(evaluate(ev, F, 'LEF-22 all', hs=(5, 20, 60, 120), placebo=pl), 'LEF-22 bonus/split: from close before ex-day (all events) vs placebo stock-days with prior-40d excess -5..+25')
show(evaluate(evm, F, 'LEF-22 matched', hs=(20, 60, 120), placebo=pl), 'LEF-22 bonus/split (prior40 -5..+25 only) vs same placebo')
hot = ev & (ex40 >= 25); plhot = ex40 >= 25
show(evaluate(hot, F, 'LEF-22 hot', hs=(20, 60, 120), placebo=plhot), 'LEF-22 bonus/split after BIG run-up (prior40 excess >=25) vs placebo other stocks after >=25 run')
# TSES-10
r5 = a / a.shift(5) - 1; va = v.rolling(50).mean().shift(5); v5 = v.rolling(5).mean()
pump = (r5 >= 0.15) & (v5 >= 5 * va) & (va > 0)
pl10 = (r5 >= 0.15) & (v5 < 2 * va)
show(evaluate(thin(pump, 60), F, 'TSES-10', hs=(20, 60, 120), placebo=thin(pl10, 60)), 'TSES-10 +15%/5d with 5d avg volume >=5x prior 50d (pump) vs +15% on <2x volume')
# SSS-06
lo20 = a.rolling(20).min().shift(1)
brk = (a < lo20) & (a >= lo20 * 0.98)
recl = pd.DataFrame(False, index=a.index, columns=a.columns)
for k in (1, 2, 3): recl |= a.shift(-k) > lo20
# measure from day 3
lr = la; F3 = {}
for H in (10, 20):
    fr = np.expm1(lr.shift(-(H + 3)) - lr.shift(-3)) * 100; fm = np.expm1(lm.shift(-(H + 3)) - lm.shift(-3)) * 100
    F3[H] = (fr, fr.sub(fm, axis=0))
e6 = thin(brk & recl, 20)
show(evaluate(e6, F3, 'SSS-06', hs=(10, 20), placebo=brk & ~recl), 'SSS-06 shallow 20d-low break reclaimed within 3d (from day3) vs not reclaimed')
# AC29-03 + dividend payer flag from adj/close ratio change
ratio = a / c; dj = (ratio / ratio.shift(1) - 1)
divday = (dj < -0.002) & (dj > -0.2)  # adj factor steps on ex-div days... sign check below
divday2 = (dj > 0.002) & (dj < 0.2)
P_(f'adj-factor steps: neg {int(divday.sum().sum())} pos {int(divday2.sum().sum())}')
dd = divday if divday.sum().sum() > divday2.sum().sum() else divday2
payer = dd.astype(float).rolling(250, min_periods=1).sum() > 0
hi3 = a.rolling(750, min_periods=500).max()
cheap = (a <= 0.5 * hi3)
me = pd.Series(a.index.to_period('M'), index=a.index); me = (me != me.shift(-1)).values[:, None]
show(evaluate(cheap & me & payer, F, 'AC29-03 payer', hs=(120, 250)), 'AC29-03 >=50% below 3y high, dividend payer (month-end)')
show(evaluate(cheap & me & ~payer, F, 'AC29-03 nonpayer', hs=(120, 250)), 'AC29-03 >=50% below 3y high, NON-payer (month-end)')
# SSS-09 corrections
nifty = pd.read_csv('/home/claude/market-data/data/global/IN_SENSEX.csv', parse_dates=['date']).set_index('date').close.reindex(a.index).ffill()
pk = nifty.cummax(); rows = []; i = 0; n = len(nifty); inC = False
for k in range(n):
    if not inC and nifty.iloc[k] <= pk.iloc[k] * 0.9:
        inC = True; pki = nifty.iloc[:k].idxmax() if False else nifty.index[np.argmax(nifty.values[:k + 1] >= pk.iloc[k]) if False else 0]
        p_date = nifty.loc[:nifty.index[k]][nifty.loc[:nifty.index[k]] == pk.iloc[k]].index[-1]
    if inC and nifty.iloc[k] >= pk.iloc[k]:
        seg = nifty.loc[p_date:nifty.index[k]]; t_date = seg.idxmin()
        sub = a.loc[[p_date, t_date]]
        dr = (sub.iloc[1] / sub.iloc[0] - 1) * 100
        py = payer.loc[p_date]
        rows.append((p_date.date(), t_date.date(), round((seg.min() / seg.iloc[0] - 1) * 100, 1), round(dr[py].median(), 1), round(dr[~py].median(), 1), int(py.sum()), int((~py).sum())))
        inC = False
    if k == n - 1 and inC:
        pass
T = pd.DataFrame(rows, columns=['peak', 'trough', 'index_dd', 'payer_med', 'nonpayer_med', 'n_pay', 'n_non'])
P_('\nSSS-09 Sensex corrections >=10%: median stock drop payers vs non-payers\n' + T.to_string(index=False))
P_(f'  mean gap (payer - nonpayer) {(T.payer_med - T.nonpayer_med).mean():+.1f}pp, payer fell less in {(T.payer_med > T.nonpayer_med).sum()}/{len(T)}')
open('/home/claude/market-data/study/research/r295_book_stock_rules/r295_out.txt', 'w').write('\n'.join(out))
