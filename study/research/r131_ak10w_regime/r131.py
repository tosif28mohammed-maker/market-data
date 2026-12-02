# ROBOT
"""AI-F99935 / AI-9313DC (Pro Trader Aakash, 3ReWTQwp6gI): weekly 10-week-low reversal.
Signal (Friday): week low (or 2-week combined low) = lowest of last 10 weeks AND close in top 25% of
that (1- or 2-week) range. Entry: within next 10 trading days daily high > signal high -> buy at
max(open, signal high). Universe: F&O proxy = top 200 by 60d median turnover at signal date
(current u1000/u2000 list -> survivorship). Costs 0.25% round trip.
A: SL -5% / TP +15% (same day both -> SL), max 250 days.
B: SL entry-2*ATR14(Friday), trail = low of previous 2 completed weeks (only up), no target, max 250d.
Control: same universe/weeks, random non-signal stock-weeks, entry next day open, same exits.
"""
import sys, os, numpy as np, pandas as pd
sys.path.insert(0, '/home/claude/market-data/study')
from ni_common import load, COST, ERAS
P = load()
O, H, L, C, A, V = (P[k] for k in ['o', 'h', 'l', 'c', 'a', 'v'])
TV = (C * V).rolling(60, min_periods=40).median()
C = A  # fix 1 Dec 18:11: use adjusted close (O/H/L adj-scaled); raw close broke split stocks
dates = C.index
wk = pd.Series(dates, index=dates).dt.to_period('W-FRI')
last_day = pd.Series(dates, index=dates).groupby(wk.values).max().values  # last trading day each week
WH = H.groupby(wk.values).max(); WL = L.groupby(wk.values).min(); WC = C.groupby(wk.values).last()
WH.index = last_day; WL.index = last_day; WC.index = last_day
tr = pd.concat([H - L, (H - C.shift()).abs(), (L - C.shift()).abs()]).groupby(level=0).max() if False else None
TR = np.maximum(H - L, np.maximum((H - C.shift()).abs(), (L - C.shift()).abs()))
ATR = TR.rolling(14).mean()
min10 = WL.rolling(10).min()
s1 = (WL <= min10) & ((WC - WL) >= 0.75 * (WH - WL)) & (WH > WL)
H2 = WH.rolling(2).max(); L2 = WL.rolling(2).min()
s2 = (L2 <= min10) & ((WC - L2) >= 0.75 * (H2 - L2)) & (H2 > L2)
sig = s1 | s2
SH = WH.where(s1, H2)  # signal high: single week if s1 else 2-week
# universe: top200 turnover at week end
tvw = TV.loc[last_day]
rank = tvw.rank(axis=1, ascending=False)
uni = rank <= 200
sig = sig & uni
pos = {d: i for i, d in enumerate(dates)}
Hn, Ln, On, Cn = H.values, L.values, O.values, C.values
cols = {s: j for j, s in enumerate(C.columns)}
WLn = WL; wkidx = {d: i for i, d in enumerate(last_day)}


def run(j, i0, entry_lvl, mode, atr, widx):
    """i0 = first day index to look for entry (day after signal). entry_lvl None -> open of i0."""
    ent = None
    if entry_lvl is None:
        if i0 >= len(dates) or np.isnan(On[i0, j]): return None
        ent, ei = On[i0, j], i0
    else:
        for k in range(i0, min(i0 + 10, len(dates))):
            if np.isnan(Hn[k, j]): continue
            if Hn[k, j] > entry_lvl:
                ent, ei = max(On[k, j], entry_lvl), k; break
        if ent is None: return None
    if mode == 'A':
        sl, tp = ent * 0.95, ent * 1.15
    else:
        sl, tp = ent - 2 * atr, np.inf
        if not sl > 0: return None
    for k in range(ei, min(ei + 250, len(dates))):
        if np.isnan(Ln[k, j]): continue
        if mode == 'B' and k > ei and dates[k - 1] in wkidx:  # new week started: update trail
            w = wkidx[dates[k - 1]]
            if w >= 1:
                tl = min(WL.iat[w, j], WL.iat[w - 1, j])
                if tl > sl: sl = tl
        o = On[k, j]
        if k > ei and o <= sl: return dates[ei], (o / ent - 1) * 100 - COST, k - ei, 0
        if Ln[k, j] <= sl: return dates[ei], (sl / ent - 1) * 100 - COST, k - ei, 0
        if Hn[k, j] >= tp: return dates[ei], (max(tp, o if k > ei else tp) / ent - 1) * 100 - COST, k - ei, 1
    k = min(ei + 249, len(dates) - 1)
    return dates[ei], (Cn[k, j] / ent - 1) * 100 - COST, k - ei, int(Cn[k, j] > ent)


rng = np.random.default_rng(7)
rows = []
for w, d in enumerate(last_day):
    if w < 11 or pos[d] + 1 >= len(dates): continue
    sr = sig.iloc[w]; ur = uni.iloc[w]
    for s in sr.index[sr.values]:
        j = cols[s]
        for m in 'AB':
            r = run(j, pos[d] + 1, SH.iat[w, j], m, ATR.iat[pos[d], j], w)
            if r: rows.append((m, 'sig', s, d) + r)
    # control: 3 random universe stocks without signal
    pool = ur.index[ur.values & ~sr.values]
    if len(pool) == 0: continue
    for s in rng.choice(pool, min(3, len(pool)), replace=False):
        j = cols[s]
        for m in 'AB':
            r = run(j, pos[d] + 1, None, m, ATR.iat[pos[d], j], w)
            if r: rows.append((m, 'ctl', s, d) + r)
R = pd.DataFrame(rows, columns=['mode', 'grp', 'sym', 'sig', 'entry', 'ret', 'days', 'win'])
out = []
last = R.entry.max()
per = [(e, a, b) for e, a, b in ERAS] + [('last6m', str((last - pd.Timedelta(days=183)).date()), '2100'),
                                         ('last4m', str((last - pd.Timedelta(days=122)).date()), '2100'),
                                         ('last2m', str((last - pd.Timedelta(days=61)).date()), '2100'),
                                         ('ALL', '2000', '2100')]
for (m, g), x in R.groupby(['mode', 'grp']):
    for e, a, b in per:
        y = x[(x.entry >= a) & (x.entry <= b)]
        if len(y) == 0: continue
        w_ = y.ret[y.ret > 0]; l_ = y.ret[y.ret <= 0]
        out.append(dict(mode=m, grp=g, era=e, n=len(y), win=round((y.ret > 0).mean() * 100, 1),
                        tp_hit=round(y.win.mean() * 100, 1), avg=round(y.ret.mean(), 2), med=round(y.ret.median(), 2),
                        avgwin=round(w_.mean(), 2), avgloss=round(l_.mean(), 2), days=round(y.days.mean(), 1),
                        per_day=round(y.ret.mean() / max(y.days.mean(), 1), 3)))
T = pd.DataFrame(out)
pd.set_option('display.width', 250)
print(T.to_string(index=False))
here = os.path.dirname(os.path.abspath(__file__))
R.to_csv(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'r131_trades.csv'), index=False)
# r131 split: market regime at signal (EW index of all stocks vs its 200DMA; and NIFTY vs 200DMA from 2007) + liquidity rank tier + 'stock below own 200DMA'
ret1 = A.pct_change(fill_method=None).where(lambda x: x.abs() < 0.5)
ew = (1 + ret1.mean(axis=1).fillna(0)).cumprod(); ewup = ew > ew.rolling(200).mean()
nf = pd.read_csv('/home/claude/market-data/data/NIFTY.csv', parse_dates=['date']).set_index('date').close
nfup = (nf > nf.rolling(200).mean()).reindex(dates).ffill()
s200 = A > A.rolling(200).mean()
R['ew_up'] = R.sig.map(ewup); R['nifty_up'] = R.sig.map(nfup)
R['rk'] = [rank.at[d, s] for d, s in zip(R.sig, R.sym)]
R['tier'] = pd.cut(R.rk, [0, 50, 100, 200], labels=['1-50', '51-100', '101-200'])
R['stk_up'] = [bool(s200.at[d, s]) for d, s in zip(R.sig, R.sym)]
R['era'] = np.select([R.entry < '2013', R.entry < '2021'], ['2003-12', '2013-20'], '2021-26')
def summ(g):
    w = g.ret[g.ret > 0]; l = g.ret[g.ret <= 0]
    return pd.Series(dict(n=len(g), win=round((g.ret > 0).mean()*100, 1), avg=round(g.ret.mean(), 2), avgW=round(w.mean(), 2), avgL=round(l.mean(), 2), days=round(g.days.mean(), 1)))
for m in 'B':
    X = R[R['mode'] == m]
    for key in ['ew_up', 'nifty_up', 'tier', 'stk_up']:
        print(f'\n== mode {m} split by {key}')
        t = X.groupby([key, 'grp', 'era'], observed=True).apply(summ, include_groups=False).unstack('grp')
        print(t.to_string())
    S = X[X.grp == 'sig']; Cc = X[X.grp == 'ctl']
    print('\nB sig, EW down-regime by era vs ctl:')
    for e in ['2003-12', '2013-20', '2021-26']:
        a = S[(S.era == e) & (~S.ew_up.astype(bool))].ret; b = Cc[(Cc.era == e) & (~Cc.ew_up.astype(bool))].ret
        a2 = S[(S.era == e) & (S.ew_up.astype(bool))].ret; b2 = Cc[(Cc.era == e) & (Cc.ew_up.astype(bool))].ret
        print(e, 'DOWN sig %.2f (n%d) ctl %.2f (n%d) | UP sig %.2f (n%d) ctl %.2f (n%d)' % (a.mean(), len(a), b.mean(), len(b), a2.mean(), len(a2), b2.mean(), len(b2)))

