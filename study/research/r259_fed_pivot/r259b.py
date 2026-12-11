# r259b: same as r259 but Event = SECOND hike of the new cycle (rule fixed before run, 11 Dec 2026). Only part A.
"""r259 — Fed 'cut -> hike' pivot (i302). Rule written BEFORE results (11 Dec 2026):
Event A (official first FOMC hike after an easing cycle): 1994-02-04, 1997-03-25, 1999-06-30, 2004-06-30,
  2015-12-16, 2022-03-16; 2026-09-17 = current pivot (out-of-sample, only partial horizon).
Assets: Sensex, KOSPI, TAIEX, S&P500, EEM, USDINR, Gold, DXY. Forward 20/60/120 trading days from event close.
Chance = bootstrap mean of n random start dates in same asset history (5000x); p = share of random means <= event mean.
Event B (jugaad, bigger n): US 10Y 'turn up' = 63d change >= +0.75pp while change over the 126d before that <= -0.75pp;
  non-overlapping 250 trading days; 1990+.
Stock level: u1000 top-500 by rank, adj>0, |daily ret|<40%. For each pivot 2004/2015/2022(/2026 partial) sector median
  60/120d return minus all-stock median. Chance: same sector-relative on every 21st day 2003-2026.
PASS = Sensex 120d after pivots below chance (p<0.1) AND >= 3 of 4 India pivots negative-vs-chance AND
  Event B agrees in direction; sector tilt counted only if same sign in all 3 stock-era pivots and outside 10-90% chance band.
"""
import pandas as pd, numpy as np, glob, os, gzip
rng = np.random.default_rng(7)
G = '/home/claude/market-data/data/global/'
U = '/home/claude/u500/u1000/'
out = []
def P(*a):
    s = ' '.join(str(x) for x in a); print(s); out.append(s)

def load(name):
    d = pd.read_csv(G + name + '.csv', parse_dates=['date'])
    c = d['adj'].where(d['adj'] > 0, d['close']) if 'adj' in d else d['close']
    s = pd.Series(c.values, index=d.date).dropna()
    s = s[s > 0]; s = s[~s.index.duplicated()]
    return s

PIV = ['1994-03-22', '1999-08-24', '2004-08-10', '2016-12-14', '2022-05-04', '2026-12-09']
A = {'SENSEX': 'IN_SENSEX', 'KOSPI': 'KR_KOSPI', 'TAIEX': 'TW_TAIEX', 'SP500': 'US_SP500', 'EEM': 'ETF_EM_EEM',
     'USDINR': 'FX_USDINR', 'GOLD': 'CMD_GOLD', 'DXY': 'FX_DOLLAR_INDEX'}
H = [20, 60, 120]

def fwd(s, dates, h):
    r = []
    for d in dates:
        i = s.index.searchsorted(pd.Timestamp(d))
        if i >= len(s) or (s.index[i] - pd.Timestamp(d)).days > 7: r.append(np.nan); continue
        j = i + h
        r.append(np.nan if j >= len(s) else (s.iloc[j] / s.iloc[i] - 1) * 100)
    return r

def chance(s, h, n, m):
    allr = (s.shift(-h) / s - 1).dropna().values * 100
    allr = allr[s.index[:len(allr)] >= '1997-01-01'] if len(allr) else allr
    bm = rng.choice(allr, (5000, n)).mean(1)
    return allr.mean(), (bm <= m).mean()

P('=== A: Fed first-hike pivots ===')
rows = []
for a, f in A.items():
    s = load(f)
    s = s[s.index >= '1990-01-01']
    for h in H:
        r = fwd(s, PIV, h)
        hist = [x for x, d in zip(r, PIV) if not np.isnan(x) and d < '2026']
        cur = r[-1]
        if len(hist) < 2: continue
        m = np.mean(hist); cm, p = chance(s, h, len(hist), m)
        rows.append(dict(asset=a, h=h, n=len(hist), mean=round(m, 2), chance=round(cm, 2), p_low=round(p, 3),
                         neg=sum(x < 0 for x in hist), each=' '.join(f'{d[:4]}:{x:+.1f}' for d, x in zip(PIV, r) if not np.isnan(x) and d < '2026'),
                         now2026=None if np.isnan(cur) else round(cur, 1)))
R = pd.DataFrame(rows); P(R.to_string(index=False))
# partial 2026 move since 17 Sep (to latest)
P('\n2026 pivot (17 Sep) to latest close:')
for a, f in A.items():
    s = load(f); i = s.index.searchsorted(pd.Timestamp('2026-09-17'))
    if i < len(s): P(f'  {a}: {(s.iloc[-1]/s.iloc[i]-1)*100:+.1f}% over {len(s)-1-i} days (to {s.index[-1].date()})')

import sys; open(os.path.dirname(__file__) + '/r259b_out.txt','w').write('\n'.join(out)); sys.exit()
P('\n=== B: US 10Y turn-up events (bigger n) ===')
y = pd.read_csv('/home/claude/market-data/data/macro/us_10y_pct.csv', parse_dates=['observation_date'])
y = pd.Series(pd.to_numeric(y.DGS10, errors='coerce').values, index=y.observation_date).dropna()
c63 = y - y.shift(63); prev = y.shift(63) - y.shift(189)
cand = y.index[(c63 >= 0.75) & (prev <= -0.75) & (y.index >= '1990-01-01')]
ev = []; last = None
for d in cand:
    if last is None or (d - last).days > 365: ev.append(d); last = d
P('events:', ' '.join(str(d.date()) for d in ev))
rowsB = []
for a in ['SENSEX', 'KOSPI', 'TAIEX', 'SP500', 'EEM', 'USDINR', 'GOLD']:
    s = load(A[a]); s = s[s.index >= '1990-01-01']
    for h in [60, 120]:
        r = fwd(s, ev, h); x = [v for v in r if not np.isnan(v)]
        if len(x) < 3: continue
        m = np.mean(x); cm, p = chance(s, h, len(x), m)
        e1 = [v for v, d in zip(r, ev) if not np.isnan(v) and d.year <= 2012]; e2 = [v for v, d in zip(r, ev) if not np.isnan(v) and d.year > 2012]
        rowsB.append(dict(asset=a, h=h, n=len(x), mean=round(m, 2), chance=round(cm, 2), p_low=round(p, 3), neg=sum(v < 0 for v in x),
                          era1=round(np.mean(e1), 1) if e1 else None, era2=round(np.mean(e2), 1) if e2 else None))
P(pd.DataFrame(rowsB).to_string(index=False))

P('\n=== C: sectors (u1000 top-500) ===')
L = pd.read_csv(U + 'list1000.csv'); L = L[L['rank'] <= 500]
px = {}
for sym in L.symbol:
    fp = U + f'daily/{sym}.csv.gz'
    if not os.path.exists(fp): continue
    d = pd.read_csv(fp, parse_dates=['date'])
    c = d['adj'].where(d['adj'] > 0, d['close']); s = pd.Series(c.values, index=d.date)
    s = s[~s.index.duplicated()].dropna(); s = s[s > 0]
    r = s.pct_change(); s = s[(r.abs() < 0.4) | r.isna()]
    if len(s) > 300: px[sym] = s
M = pd.DataFrame(px); M = M[M.index >= '2002-01-01']
ind = L.set_index('symbol').industry.reindex(M.columns)
def secrel(d, h):
    i = M.index.searchsorted(pd.Timestamp(d))
    if i + h >= len(M): return None
    r = (M.iloc[i + h] / M.iloc[i] - 1) * 100; r = r[M.iloc[i].notna() & M.iloc[i + h].notna()]
    allm = r.median(); g = r.groupby(ind.reindex(r.index)).agg(['median', 'count'])
    g = g[g['count'] >= 5]; return (g['median'] - allm), allm
for h in [60, 120]:
    tab = {}; allms = {}
    for d in ['2004-06-30', '2015-12-16', '2022-03-16', '2026-09-17']:
        z = secrel(d, h)
        if z is None: continue
        tab[d[:4]], allms[d[:4]] = z
    T = pd.DataFrame(tab)
    # chance band: every 21st day
    base = [secrel(M.index[k], h) for k in range(250, len(M) - h, 21)]
    B = pd.DataFrame({k: b[0] for k, b in enumerate(base) if b is not None})
    T['ch10'] = B.quantile(0.1, axis=1).reindex(T.index); T['ch90'] = B.quantile(0.9, axis=1).reindex(T.index)
    hc = [c for c in T.columns if c in ('2004', '2015', '2022')]
    T['same_sign'] = (np.sign(T[hc]).nunique(axis=1) == 1) & (T[hc].notna().all(axis=1))
    T['outside'] = T[hc].apply(lambda r: sum((r < T.loc[r.name, 'ch10']) | (r > T.loc[r.name, 'ch90'])), axis=1)
    P(f'\nh={h}d  all-stock median: ' + ' '.join(f'{k}:{v:+.1f}' for k, v in allms.items()))
    P(T.round(1).sort_values('2015').to_string())
open(os.path.dirname(__file__) + '/r259b_out.txt', 'w').write('\n'.join(out))
