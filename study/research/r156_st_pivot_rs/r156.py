# r156: AI-53D37E / AI-16C2CD Supertrend(10,3) green + daily close > R1 (or > P) -> long, SL -5% / T +10% (Nifty-100 proxy = top-100 turnover; also top-500);
# AI-A8AB10 RS (Bharat Trader style: (stock/stock[55]) / (Nifty/Nifty[55]) - 1) crosses above 0 with Nifty>200DMA -> long, exit RS<0 (max 120d);
# AI-A153EB pre-breakout screen (high within 0.95-1.05 of 252d high, day change >0, volume > 1e5; PAT filter not available) -> long SL -5 / T +10.
# Controls: random same-universe uptrend days with same exits. 2008-26 (Nifty data), cost 0.25%.
import sys, os, numpy as np, pandas as pd
sys.path.insert(0, '/home/claude/market-data/study')
from ni_common import load, COST
P = load(); O, H, L, A, V = P['o'], P['h'], P['l'], P['a'], P['v']; C = A; dates = A.index; N = len(dates)
TV = (P['c'] * V).rolling(60, min_periods=40).median(); RK = TV.rank(axis=1, ascending=False)
nf = pd.read_csv('/home/claude/market-data/data/NIFTY.csv', parse_dates=['date']).set_index('date').close.reindex(dates).ffill()
TR = np.maximum(H - L, np.maximum((H - C.shift()).abs(), (L - C.shift()).abs())); ATR10 = TR.ewm(alpha=1/10, adjust=False, min_periods=10).mean()
hl2 = (H + L) / 2; ub = np.array((hl2 + 3 * ATR10).values, dtype=float); lb = np.array((hl2 - 3 * ATR10).values, dtype=float); cv = np.array(C.values, dtype=float)
fub, flb = ub.copy(), lb.copy(); dirn = np.ones_like(cv)
for i in range(1, N):
    fub[i] = np.where(np.isnan(fub[i-1]) | (ub[i] < fub[i-1]) | (cv[i-1] > fub[i-1]), ub[i], fub[i-1])
    flb[i] = np.where(np.isnan(flb[i-1]) | (lb[i] > flb[i-1]) | (cv[i-1] < flb[i-1]), lb[i], flb[i-1])
    dirn[i] = np.where(cv[i] > fub[i-1], 1, np.where(cv[i] < flb[i-1], -1, dirn[i-1]))
STg = pd.DataFrame(dirn, index=dates, columns=C.columns) == 1
Pp = (H + L + C).shift() / 3; R1 = 2 * Pp - L.shift()
Hn, Ln, Cn, On = H.values, L.values, C.values, O.values
rng = np.random.default_rng(13); rows = []
def sim(j, i, sl, tp, maxd=60, exit_mask=None):
    ent = Cn[i, j]; s, t = ent * (1 - sl / 100), (ent * (1 + tp / 100) if tp else None)
    for k in range(i + 1, min(i + 1 + maxd, N)):
        if np.isnan(Ln[k, j]): continue
        o = On[k, j]
        if o <= s: return (o / ent - 1) * 100 - COST, 0, k - i
        if Ln[k, j] <= s: return (s / ent - 1) * 100 - COST, 0, k - i
        if t is not None and Hn[k, j] >= t: return (max(t, o) / ent - 1) * 100 - COST, 1, k - i
        if exit_mask is not None and exit_mask[k, j]: return (Cn[k, j] / ent - 1) * 100 - COST, int(Cn[k, j] > ent), k - i
    k = min(i + maxd, N - 1)
    while k > i and np.isnan(Cn[k, j]): k -= 1
    return (Cn[k, j] / ent - 1) * 100 - COST, 0, k - i
def add(name, mask, sl, tp, maxd=60, exit_mask=None, cap=None):
    ii, jj = np.nonzero(mask.fillna(False).values[:-1])
    if cap and len(ii) > cap: s = rng.choice(len(ii), cap, replace=False); ii, jj = ii[s], jj[s]
    for i, j in zip(ii, jj):
        r = sim(j, i, sl, tp, maxd, exit_mask)
        rows.append((name, dates[i]) + r)
up = (C > C.rolling(50).mean())
for tier, lim in [('top100', 100), ('top500', 500)]:
    u = RK <= lim
    r1x = STg & (C > R1) & (C.shift() <= R1.shift()) & u
    px = STg & (C > Pp) & (C.shift() <= Pp.shift()) & u
    add(f'ST_R1_{tier}', r1x, 5, 10, cap=60000); add(f'ST_P_{tier}', px, 5, 10, cap=60000)
    add(f'CTL_{tier}', u & up, 5, 10, cap=15000)
rs = (C / C.shift(55)).div(nf / nf.shift(55), axis=0) - 1
nup = (nf > nf.rolling(200).mean())
rsx = (rs > 0) & (rs.shift() <= 0) & (RK <= 500)
rsx = rsx & pd.DataFrame(np.repeat(nup.values[:, None], C.shape[1], 1), index=dates, columns=C.columns)
add('RS0_cross', rsx, 15, None, 120, exit_mask=(rs < 0).values, cap=60000)
add('RS0_CTL', (RK <= 500) & up, 15, None, 120, exit_mask=(rs < 0).values, cap=15000)
h252 = H.rolling(252).max()
pb = (H >= 0.95 * h252) & (H <= 1.05 * h252) & (C.pct_change(fill_method=None) > 0) & (V > 1e5) & (RK <= 1000)
add('PREBO', pb, 5, 10, cap=60000)
R = pd.DataFrame(rows, columns=['strat', 'd', 'ret', 'hit', 'days'])
R = R[R.d >= '2008-01-01']
R['era'] = np.select([R.d < '2013', R.d < '2021'], ['2008-12', '2013-20'], '2021-26')
pd.set_option('display.width', 200)
def s(x): w = x.ret[x.ret > 0]; l = x.ret[x.ret <= 0]; return pd.Series(dict(n=len(x), hit=x.hit.mean()*100, win=(x.ret > 0).mean()*100, avg=x.ret.mean(), W=w.mean(), L=l.mean(), days=x.days.mean()))
print(R.groupby(['strat', 'era']).apply(s, include_groups=False).round(2).to_string())
print('Nov23+'); print(R[R.d >= '2023-11-01'].groupby('strat').apply(s, include_groups=False).round(2).to_string())
