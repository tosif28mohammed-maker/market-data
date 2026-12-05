# ROBOT
# r176 (5 Dec 2026): AI-6938B1 Qullamaggie stairstep breakout, AI-0E92B9 weekly lateral box breakout (stop mid-range, risk<8%), AI-C4CDB1 GSR>=100
# Panel: u1000+u2000 (liquidity D out), adj OHLC. Costs 0.25% round trip. Eras + last 2/4/6 months.
import sys, os, numpy as np, pandas as pd
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from ni_common import load, COST
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
P = load()
O, H, L, C, V = P['o'], P['h'], P['l'], P['a'], P['v']
syms = list(C.columns); dates = C.index
rng = np.random.default_rng(7)
END = dates[-1]

def sim(o, h, l, c, ema, i, entry, stop, maxhold=60, target=None):
    """long from day i at price entry; stop checked from day i+1 (gap aware); exit on close<ema (from day i+3) or target; return net %, days"""
    n = len(c)
    for j in range(i + 1, min(i + 1 + maxhold, n)):
        if l[j] <= stop:
            px = min(o[j], stop); return (px / entry - 1) * 100 - COST, j - i, 'stop'
        if target is not None and h[j] >= target:
            px = max(o[j], target); return (px / entry - 1) * 100 - COST, j - i, 'tgt'
        if ema is not None and j >= i + 3 and c[j] < ema[j]:
            return (c[j] / entry - 1) * 100 - COST, j - i, 'trail'
    j = min(i + maxhold, n - 1)
    if j <= i: return np.nan, 0, 'open'
    return (c[j] / entry - 1) * 100 - COST, j - i, 'time'

def summ(name, df):
    if len(df) == 0: print(name, 'n=0'); return
    x = df.r
    w, ls = x[x > 0], x[x <= 0]
    out = f'{name:44s} n={len(x):5d} avg {x.mean():+6.2f}% med {x.median():+6.2f} win {100*(x>0).mean():4.1f}% avgW {w.mean():+5.1f} avgL {ls.mean():+5.1f} days {df.d.mean():4.1f}'
    if 'k' in df: out += f" tgt% {100*(df.k=='tgt').mean():4.1f}"
    print(out)
    for lab, a, b in [('2003-12', '2003', '2012-12-31'), ('2013-20', '2013', '2020-12-31'), ('2021-26', '2021', '2026-12-31')]:
        y = df[(df.t >= a) & (df.t <= b)].r
        print(f'      {lab}: n={len(y):5d} avg {y.mean():+6.2f} win {100*(y>0).mean():4.1f}')
    for m in [6, 4, 2]:
        y = df[df.t >= END - pd.DateOffset(months=m)].r
        print(f'      last{m}m: n={len(y):4d} avg {y.mean() if len(y) else np.nan:+6.2f} win {100*(y>0).mean() if len(y) else np.nan:4.1f}')

# ---------- A: Qullamaggie stairstep ----------
rowsA, rowsC, rowsP = [], [], []
for s in syms:
    c = C[s].values; ok = ~np.isnan(c)
    if ok.sum() < 300: continue
    o, h, l, v = O[s].values, H[s].values, L[s].values, V[s].values
    cs = pd.Series(c)
    ema20 = cs.ewm(span=20, adjust=False).mean().values
    hh10 = pd.Series(h).rolling(10).max().shift(1).values
    ll10 = pd.Series(l).rolling(10).min().shift(1).values
    r60 = (cs.shift(1) / cs.shift(61) - 1).values
    to = pd.Series(c * v).rolling(20).median().values
    last = {'A': -99, 'C': -99, 'P': -99}
    for i in range(70, len(c) - 1):
        if np.isnan(c[i]) or np.isnan(hh10[i]) or np.isnan(r60[i]) or not (to[i] > 2e7): continue
        tight = (hh10[i] / ll10[i] - 1) <= 0.12
        brk = h[i] > hh10[i] and o[i] <= hh10[i] * 1.03
        mom = 0.30 <= r60[i] <= 1.00
        if tight and brk:
            entry = max(o[i], hh10[i]); stop = l[i]
            if stop >= entry * 0.995: stop = entry * 0.98
            if mom and i - last['A'] >= 20:
                r, d, k = sim(o, h, l, c, ema20, i, entry, stop); last['A'] = i
                if not np.isnan(r): rowsA.append((dates[i], s, r, d, k))
            elif -0.10 <= r60[i] <= 0.10 and i - last['C'] >= 20:
                r, d, k = sim(o, h, l, c, ema20, i, entry, stop); last['C'] = i
                if not np.isnan(r): rowsC.append((dates[i], s, r, d, k))
        elif mom and i - last['P'] >= 20 and rng.random() < 0.05:
            # placebo: momentum stock, random day, buy close, stop 4% (typical breakout-day range), same trailing exit
            r, d, k = sim(o, h, l, c, ema20, i, c[i], c[i] * 0.96); last['P'] = i
            if not np.isnan(r): rowsP.append((dates[i], s, r, d, k))
cols = ['t', 's', 'r', 'd', 'k']
A, Cc, Pp = [pd.DataFrame(x, columns=cols) for x in (rowsA, rowsC, rowsP)]
print('=== A: AI-6938B1 stairstep (60d +30..100%, 10d range<=12%, breakout; stop = breakout-day low; exit close<EMA20, max 60d) ===')
summ('stairstep (momentum)', A); summ('control: same breakout, flat prior 60d', Cc); summ('placebo: momentum stock random day', Pp)
print('  exit mix A:', A.k.value_counts(normalize=True).round(2).to_dict())

# ---------- B: weekly lateral box breakout ----------
print('\n=== B: AI-0E92B9 weekly: 8-week range<=15%, weekly CLOSE above 8w high -> buy next week open; stop = box mid; skip risk>8%; target 2R / 3R / trail ===')
rows = {k: [] for k in ['2R', '3R', 'trail20w', 'ctrl_rand_2R']}
for s in syms:
    d = pd.DataFrame({'o': O[s], 'h': H[s], 'l': L[s], 'c': C[s], 'v': V[s]}).dropna()
    if len(d) < 300: continue
    wk = d.resample('W-FRI').agg({'o': 'first', 'h': 'max', 'l': 'min', 'c': 'last', 'v': 'sum'}).dropna()
    hh = wk.h.rolling(8).max().shift(1); ll = wk.l.rolling(8).min().shift(1)
    to = (d.c * d.v).rolling(20).median()
    o, h, l, c = d.o.values, d.h.values, d.l.values, d.c.values
    ema100 = d.c.ewm(span=100, adjust=False).mean().values  # ~20 weeks
    idx = d.index; lastw = None
    for w in range(9, len(wk) - 1):
        if not (hh.iloc[w] / ll.iloc[w] - 1 <= 0.15): continue
        if not (wk.c.iloc[w] > hh.iloc[w]): continue
        if lastw is not None and w - lastw < 8: continue
        nxt = idx.searchsorted(wk.index[w] + pd.Timedelta(days=1))
        if nxt >= len(idx) - 1: continue
        if not (to.iloc[nxt - 1] > 2e7): continue
        entry = o[nxt]; mid = (hh.iloc[w] + ll.iloc[w]) / 2; risk = entry - mid
        if risk <= 0 or risk / entry > 0.08: continue
        lastw = w
        i = nxt
        # sim from entry at open of day i: stop also checked on day i (use i-1 as anchor trick)
        for k, tg, em, mh in [('2R', entry + 2 * risk, None, 250), ('3R', entry + 3 * risk, None, 250), ('trail20w', None, ema100, 250)]:
            r, dd, kk = sim(np.r_[np.nan, o[i:]], np.r_[np.nan, h[i:]], np.r_[np.nan, l[i:]], np.r_[np.nan, c[i:]],
                            None if em is None else np.r_[np.nan, em[i:]], 0, entry, mid, mh, tg)
            if not np.isnan(r): rows[k].append((idx[i], s, r, dd, kk))
        # control: random other day same stock, same risk %, 2R
        j = int(rng.integers(60, len(c) - 2)); e2 = o[j]; st2 = e2 * (1 - risk / entry)
        r, dd, kk = sim(np.r_[np.nan, o[j:]], np.r_[np.nan, h[j:]], np.r_[np.nan, l[j:]], np.r_[np.nan, c[j:]], None, 0, e2, st2, 250, e2 + 2 * (e2 - st2))
        if not np.isnan(r): rows['ctrl_rand_2R'].append((idx[j], s, r, dd, kk))
for k, v in rows.items():
    summ('weekly box ' + k, pd.DataFrame(v, columns=cols))

# ---------- C: GSR >= 100 ----------
print('\n=== C: AI-C4CDB1 gold/silver ratio >= 100 -> silver beats gold ===')
g = pd.read_csv(f'{R}/data/global/CMD_GOLD.csv', parse_dates=['date']).set_index('date').close
sv = pd.read_csv(f'{R}/data/global/CMD_SILVER.csv', parse_dates=['date']).set_index('date').close
d = pd.concat([g, sv], axis=1, keys=['g', 's']).dropna(); d = d[(d.g > 0) & (d.s > 0)]; d['gsr'] = d.g / d.s
print('data', d.index[0].date(), d.index[-1].date(), 'GSR now %.1f, max %.1f on %s' % (d.gsr.iloc[-1], d.gsr.max(), d.gsr.idxmax().date()))
for thr in [90, 100]:
    m = d.gsr >= thr
    ep = d.index[m & ~m.shift(1, fill_value=False)]
    print(f' GSR>={thr}: days {m.sum()}, first-cross episodes: {[str(x.date()) for x in ep]}')
    for h in [63, 126, 252]:
        rel = (d.s.shift(-h) / d.s - d.g.shift(-h) / d.g) * 100
        x = rel[m].dropna(); y = rel.loc[ep].dropna()
        print(f'   h={h}: all days n={len(x)} silver-gold {x.mean():+.1f} beat {100*(x>0).mean():.0f}% | first-cross n={len(y)} {list(y.round(1))}')
