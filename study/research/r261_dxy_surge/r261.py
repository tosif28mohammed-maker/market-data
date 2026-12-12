"""r261 — i307: Dollar surge (DXY 60d >= +5%) -> India vs EM/Asia next 20/60/120 days.
Rule written BEFORE results (12 Dec 2026):
Event = first day DXY 60-trading-day return >= +5%; cooldown 120 trading days (non-overlapping 120d windows). 1990+.
Assets: Sensex local and in USD (Sensex/USDINR), KOSPI, TAIEX (local), EEM (USD, 2003+), S&P500, Gold, USDINR, DXY itself.
Also spreads: Sensex(local) - KOSPI, Sensex - TAIEX, SensexUSD - EEM.
Chance = mean of n random start days of same series (5000x, same date span as events), two-sided p.
Eras: <=2012 / >=2013.
Scenarios at event day: (S1) India prior-60d rel vs KOSPI >= +10% (India already strong, like now) vs not;
 (S2) Sensex above/below 200DMA; (S3) DXY next 60d keeps rising (>0) vs reverses (hindsight only, to understand WHY).
Stock-level (2003+, u1000 top-500, adj, |ret|<40%): sector median minus all-stock median over 60/120d after each event; chance band
 10-90% from every 21st day; a tilt counts only if same sign in >=75% events and mean outside band.
PASS = SensexUSD-EEM or Sensex-KOSPI 120d spread p<0.1 with same sign in both eras.
"""
import pandas as pd, numpy as np, os
rng = np.random.default_rng(11)
G = '/home/claude/market-data/data/global/'; U = '/home/claude/u500/u1000/'
out = []
def P(*a):
    s = ' '.join(str(x) for x in a); print(s); out.append(s)
def load(n):
    d = pd.read_csv(G + n + '.csv', parse_dates=['date'])
    c = d['adj'].where(d['adj'] > 0, d['close'])
    s = pd.Series(c.values, index=d.date).dropna(); s = s[s > 0]; s = s[~s.index.duplicated()].sort_index()
    r = s.pct_change(); return s[(r.abs() < 0.4) | r.isna()]
dxy = load('FX_DOLLAR_INDEX'); dxy = dxy[dxy.index >= '1988-01-01']
sx = load('IN_SENSEX'); inr = load('FX_USDINR')
S = {'SENSEX': sx, 'KOSPI': load('KR_KOSPI'), 'TAIEX': load('TW_TAIEX'), 'EEM': load('ETF_EM_EEM'), 'SP500': load('US_SP500'),
     'GOLD': load('CMD_GOLD'), 'USDINR': inr, 'DXY': dxy}
ix = sx.index.intersection(inr.index); S['SENSEX_USD'] = (sx.reindex(ix) / inr.reindex(ix)).dropna()
r60 = dxy / dxy.shift(60) - 1
ev = []; last = -10**9
for k, (d, v) in enumerate(r60.items()):
    if v >= 0.05 and k - last >= 120 and d.year >= 1990: ev.append(d); last = k
P('events:', [d.strftime('%Y-%m-%d') for d in ev])
P('DXY 60d now:', round(r60.iloc[-1] * 100, 2), dxy.index[-1].date())
H = [20, 60, 120]
def fwd(s, d, h):
    i = s.index.searchsorted(d)
    if i >= len(s) or (s.index[i] - d).days > 7 or i + h >= len(s): return np.nan
    return (s.iloc[i + h] / s.iloc[i] - 1) * 100
def spread(a, b, d, h): return fwd(S[a], d, h) - fwd(S[b], d, h)
def chance(fn, h, lo, hi, n):
    idx = S['SENSEX'].index; idx = idx[(idx >= lo) & (idx <= hi)]
    pool = np.array([fn(d, h) for d in idx[::3]]); pool = pool[~np.isnan(pool)]
    return pool, np.array([rng.choice(pool, n).mean() for _ in range(3000)])
items = {k: (lambda k: (lambda d, h: fwd(S[k], d, h)))(k) for k in ['SENSEX', 'SENSEX_USD', 'KOSPI', 'TAIEX', 'EEM', 'SP500', 'GOLD', 'USDINR', 'DXY']}
items['SX-KOSPI'] = lambda d, h: spread('SENSEX', 'KOSPI', d, h)
items['SX-TAIEX'] = lambda d, h: spread('SENSEX', 'TAIEX', d, h)
items['SXUSD-EEM'] = lambda d, h: spread('SENSEX_USD', 'EEM', d, h)
rows = []; RES = {}
for name, fn in items.items():
    for h in H:
        v = np.array([fn(d, h) for d in ev]); ok = ~np.isnan(v); x = v[ok]; dd = [d for d, o in zip(ev, ok) if o]
        if len(x) < 3: continue
        pool, sims = chance(fn, h, dd[0], dd[-1], len(x))
        p = min(1, 2 * min((sims <= x.mean()).mean(), (sims >= x.mean()).mean()))
        e1 = [a for a, d in zip(x, dd) if d.year <= 2012]; e2 = [a for a, d in zip(x, dd) if d.year >= 2013]
        rows.append(dict(item=name, h=h, n=len(x), mean=round(x.mean(), 2), chance=round(pool.mean(), 2), p2=round(p, 3),
                         pos=f'{(x > 0).sum()}/{len(x)}', era1=round(np.mean(e1), 1) if e1 else None, n1=len(e1),
                         era2=round(np.mean(e2), 1) if e2 else None, n2=len(e2)))
        RES[(name, h)] = dict(zip(dd, x))
P(pd.DataFrame(rows).to_string(index=False))
# per-event table
P('\nper event (120d): date | DXY60 | SX-KOSPI prior60 | SX>200dma | DXY next60 | SENSEX_USD 120 | SX-KOSPI 120 | SXUSD-EEM 120')
sc = []
for d in ev:
    i = sx.index.searchsorted(d)
    prior = fwd(S['SENSEX'], sx.index[max(i - 60, 0)], 60) - fwd(S['KOSPI'], sx.index[max(i - 60, 0)], 60)
    above = sx.iloc[i] > sx.iloc[max(i - 200, 0):i + 1].mean() if i < len(sx) else np.nan
    dn = fwd(dxy, d, 60)
    a = RES.get(('SENSEX_USD', 120), {}).get(d, np.nan); b = RES.get(('SX-KOSPI', 120), {}).get(d, np.nan); c = RES.get(('SXUSD-EEM', 120), {}).get(d, np.nan)
    a60 = RES.get(('SENSEX_USD', 60), {}).get(d, np.nan)
    sc.append(dict(date=d.date(), dxy60=round(r60.loc[d] * 100, 1), prior=round(prior, 1), above=bool(above), dxy_next60=round(dn, 1),
                   sxusd60=round(a60, 1), sxusd120=round(a, 1), sx_kospi120=round(b, 1), sxusd_eem120=round(c, 1)))
T = pd.DataFrame(sc); P(T.to_string(index=False))
for col, cond in [('prior>=10', T.prior >= 10), ('above200', T.above), ('dxy_keeps_rising', T.dxy_next60 > 0)]:
    for g, sub in [(col, T[cond]), ('not ' + col, T[~cond])]:
        P(f'{g:22s} n{len(sub)}  SXUSD60 {sub.sxusd60.mean():+.1f}  SXUSD120 {sub.sxusd120.mean():+.1f}  SX-KOSPI120 {sub.sx_kospi120.mean():+.1f}  SXUSD-EEM120 {sub.sxusd_eem120.mean():+.1f}')
T.to_csv(os.path.dirname(os.path.abspath(__file__)) + '/r261_events.csv', index=False)
# stock level
P('\n=== sectors (u1000 top-500, 2003+) ===')
L = pd.read_csv(U + 'list1000.csv'); L = L[L['rank'] <= 500]
px = {}
for sym in L.symbol:
    fp = U + f'daily/{sym}.csv.gz'
    if not os.path.exists(fp): continue
    d = pd.read_csv(fp, parse_dates=['date'])
    c = d['adj'].where(d['adj'] > 0, d['close']); s = pd.Series(c.values, index=d.date)
    s = s[~s.index.duplicated()].dropna(); s = s[s > 0]; r = s.pct_change(); s = s[(r.abs() < 0.4) | r.isna()]
    if len(s) > 300: px[sym] = s
M = pd.DataFrame(px).sort_index(); M = M[M.index >= '2003-01-01'].ffill(limit=5)
ind = L.set_index('symbol').industry.reindex(M.columns)
def secrel(d, h):
    i = M.index.searchsorted(pd.Timestamp(d))
    if i + h >= len(M): return None
    r = (M.iloc[i + h] / M.iloc[i] - 1) * 100; r = r[M.iloc[i].notna() & M.iloc[i + h].notna()]
    g = r.groupby(ind.reindex(r.index)).agg(['median', 'count']); g = g[g['count'] >= 5]
    return g['median'] - r.median()
sev = [d for d in ev if d.year >= 2003]
for h in [60, 120]:
    tab = {d.strftime('%Y-%m'): secrel(d, h) for d in sev}; tab = {k: v for k, v in tab.items() if v is not None}
    T2 = pd.DataFrame(tab)
    base = pd.DataFrame({k: secrel(M.index[k], h) for k in range(250, len(M) - h, 21)})
    T2['mean'] = T2.mean(axis=1); T2['pos_share'] = (T2.iloc[:, :len(tab)] > 0).mean(axis=1)
    T2['ch10'] = base.mean(axis=1).reindex(T2.index) * 0  # placeholder
    # chance for a mean of n events: bootstrap from base columns
    bm = np.array([base.iloc[:, rng.choice(base.shape[1], len(tab))].mean(axis=1).values for _ in range(2000)])
    T2['ch10'] = np.nanpercentile(bm, 10, axis=0); T2['ch90'] = np.nanpercentile(bm, 90, axis=0)
    T2['flag'] = ((T2['mean'] < T2.ch10) | (T2['mean'] > T2.ch90)) & ((T2.pos_share >= .75) | (T2.pos_share <= .25))
    P(f'\nh={h}d events: {list(tab)}'); P(T2.round(1).sort_values('mean').to_string())
open(os.path.dirname(os.path.abspath(__file__)) + '/r261_out.txt', 'w').write('\n'.join(out))
