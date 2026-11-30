# ROBOT
# r106: two backtested YouTube swing systems (laptop robot transcripts 30 Nov)
#  IP-01 Impulse Pullback (2AG5N6NhSEw): 1-4 clean up candles, low(first)->close(last) >=10%;
#        buy limit = L1*1.03 within 30 trading days; stop 0.995*L1; target = impulse high. Claimed CAGR 57%, DD 24.7% (5.5y).
#  MK-01 Kaushik SST (BnBz9qsfVZw): Nifty100 (proxy top100 by 250d traded value); stock makes 20d low -> armed;
#        buy when price reaches 20d high; target +6%, NO stop (claimed CAGR ~19%, DD 28%, 'accuracy 100%' = stuck trades).
# Conservative fills: same-bar stop+target -> stop; gaps fill at open. Costs 0.25% round trip. Liquidity D excluded.
import sys, os, numpy as np, pandas as pd
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..'))
from ni_common import load, COST
P = load(); O, H, L, C, A = (P[k] for k in 'ohlca')
r = A / C  # all OHLC already adj-scaled except C; use adj close
C = A
idx = C.index
end = idx[-1]
print('data till', end.date(), 'stocks', C.shape[1])

def era(d):
    if d < pd.Timestamp('2013-01-01'): return '2003-12'
    if d < pd.Timestamp('2021-01-01'): return '2013-20'
    return '2021-26'

def summarize(tr, name):
    if not len(tr): print(name, 'no trades'); return
    t = pd.DataFrame(tr)
    t['net'] = t.ret - COST
    def line(s, lab):
        if len(s) < 15: return f'  {lab:10s} n={len(s)}'
        w = s[s.net > 0]; l = s[s.net <= 0]
        return (f'  {lab:10s} n={len(s):5d} target={100*(s.why=="T").mean():5.1f}% stop={100*(s.why=="S").mean():5.1f}% time={100*(s.why=="X").mean():5.1f}% '
                f'win={100*len(w)/len(s):5.1f}% avgW={w.net.mean():+.2f} avgL={l.net.mean():+.2f} avg={s.net.mean():+.2f} med={s.net.median():+.2f} days={s.days.mean():.0f} ex_mkt={s.exm.mean():+.2f}')
    print('\n==', name)
    print(line(t, 'ALL'))
    for e in ['2003-12', '2013-20', '2021-26']:
        print(line(t[t.era == e], e))
    for m, lab in [(6, 'last6m'), (4, 'last4m'), (2, 'last2m')]:
        print(line(t[t.d0 >= end - pd.DateOffset(months=m)], lab))
    return t

mkt = A.pct_change(fill_method=None)
mkt = mkt.where(mkt.abs() < 0.5).mean(axis=1)
cm = np.log1p(mkt.fillna(0)).cumsum().values

def run_exit(j, i0, px, stop, tgt, maxd, o, h, l, c):
    """enter at bar i0 at px; scan from i0 (same bar conservative: stop only if low<=stop)."""
    n = len(c)
    for k in range(i0, min(n, i0 + maxd + 1)):
        if np.isnan(c[k]): continue
        if k > i0:
            if stop is not None and o[k] <= stop: return k, o[k], 'S'
            if tgt is not None and o[k] >= tgt: return k, o[k], 'T'
        if stop is not None and l[k] <= stop: return k, stop, 'S'
        if tgt is not None and h[k] >= tgt and k > i0: return k, tgt, 'T'
    k = min(n - 1, i0 + maxd)
    while k > i0 and np.isnan(c[k]): k -= 1
    return k, c[k], ('X' if k == i0 + maxd else 'O')  # O = still open at data end

def ip01(thr=10.0, clean=True, lim=1.03, wait=30, maxd=60):
    tr = []
    for j, s in enumerate(C.columns):
        o, h, l, c = O[s].values, H[s].values, L[s].values, C[s].values
        pc = np.r_[np.nan, c[:-1]]
        rng = h - l
        if clean:
            ok = (c > o) & (c > pc) & (c >= l + 0.75 * rng)
        else:
            ok = (c > pc)
        ok = np.nan_to_num(ok).astype(bool)
        n = len(c); i = 0; busy = -1
        while i < n - 2:
            if not ok[i] or ok[i + 1] or i <= busy:  # impulse ends at i (next bar not part of it)
                i += 1; continue
            # maximal run ending at i, max 4
            k0 = i
            while k0 - 1 >= 0 and ok[k0 - 1] and i - (k0 - 1) < 4: k0 -= 1
            best = None
            for st in range(k0, i + 1):  # any start within run (1-4 candles)
                if l[st] > 0 and (c[i] / l[st] - 1) * 100 >= thr:
                    best = st; break
            if best is None: i += 1; continue
            L1 = l[best]; tgt = np.nanmax(h[best:i + 1]); limit = L1 * lim; stop = L1 * 0.995
            filled = None
            for k in range(i + 2, min(n, i + 2 + wait)):
                if np.isnan(c[k]): continue
                if h[k] >= tgt and l[k] > limit: pass
                if l[k] <= limit:
                    px = min(o[k], limit)
                    if px <= stop: filled = None; break
                    filled = (k, px); break
            if filled is None: i += 1; continue
            k, px = filled
            ke, pe, why = run_exit(j, k, px, stop, tgt, maxd, o, h, l, c)
            if why == 'O': i = ke + 1; continue
            exm = (pe / px - 1) * 100 - np.expm1(cm[ke] - cm[k - 1]) * 100
            tr.append(dict(s=s, d0=idx[k], era=era(idx[k]), ret=(pe / px - 1) * 100, why=why, days=ke - k,
                           rr=(tgt / px - 1) / (1 - stop / px), exm=exm))
            busy = ke; i = ke + 1
    return tr

# MK-01
TV = (C * P['v']).rolling(250, min_periods=200).mean()
top100 = TV.rank(axis=1, ascending=False) <= 100
top100 = top100.resample('MS').first().reindex(idx, method='ffill').fillna(False)

def mk01(tgt_pct=6.0, stop_pct=None, maxd=2000, look=20):
    tr = []
    lo20 = L.rolling(look).min().shift(1); hi20 = H.rolling(look).max().shift(1)
    for s in C.columns:
        o, h, l, c = O[s].values, H[s].values, L[s].values, C[s].values
        lo, hi, mem = lo20[s].values, hi20[s].values, top100[s].values
        n = len(c); armed = False; i = 1
        while i < n:
            if np.isnan(c[i]): i += 1; continue
            if not armed:
                if mem[i] and l[i] <= lo[i]: armed = True
                i += 1; continue
            if h[i] >= hi[i] and not np.isnan(hi[i]):
                px = max(o[i], hi[i])
                stop = px * (1 - stop_pct / 100) if stop_pct else None
                ke, pe, why = run_exit(0, i, px, stop, px * (1 + tgt_pct / 100), maxd, o, h, l, c)
                armed = False
                if why == 'O':
                    tr.append(dict(s=s, d0=idx[i], era=era(idx[i]), ret=(pe / px - 1) * 100, why='O', days=ke - i, exm=np.nan))
                    break
                exm = (pe / px - 1) * 100 - np.expm1(cm[ke] - cm[i - 1]) * 100
                tr.append(dict(s=s, d0=idx[i], era=era(idx[i]), ret=(pe / px - 1) * 100, why=why, days=ke - i, exm=exm))
                i = ke + 1; continue
            i += 1
    return tr

out = {}
for nm, kw in [('IP-01 base clean>=10% lim+3% wait30 max60', {}),
               ('IP-01 CONTROL not-clean (any up closes) >=10%', dict(clean=False)),
               ('IP-01 clean >=15%', dict(thr=15)),
               ('IP-01 clean >=7%', dict(thr=7)),
               ('IP-01 clean >=10% max120', dict(maxd=120))]:
    t = summarize(ip01(**kw), nm)
    if t is not None: out[nm] = t
for nm, kw in [('MK-01 SST target6 no-stop (open trades listed separately)', {}),
               ('MK-01 target6 time-stop 60d', dict(maxd=60)),
               ('MK-01 target6 stop-10%', dict(stop_pct=10)),
               ('MK-01 target15 no-stop', dict(tgt_pct=15)),
               ]:
    tr = mk01(**kw)
    t = pd.DataFrame(tr)
    if len(t):
        op = t[t.why == 'O']
        print(f'\n[{nm}] still-open (stuck) trades at data end: {len(op)} avg open P&L {op.ret.mean():+.2f}% avg age {op.days.mean():.0f}d')
    t2 = summarize([x for x in tr if x['why'] != 'O'], nm)
    # placebo for MK: buy any top100 stock on random day, +6% target no stop
import random
random.seed(1)
tr = []
cols = list(C.columns)
mem = top100.values
for _ in range(6000):
    s = random.choice(cols); j = cols.index(s)
    cand = np.flatnonzero(mem[:, j])
    if len(cand) < 300: continue
    i = int(random.choice(cand[:-5]))
    o, h, l, c = O[s].values, H[s].values, L[s].values, C[s].values
    if np.isnan(c[i]): continue
    px = c[i]
    ke, pe, why = run_exit(0, i + 1, o[i + 1] if not np.isnan(o[i + 1]) else px, None, px * 1.06, 2000, o, h, l, c)
    if why == 'O': continue
    tr.append(dict(s=s, d0=idx[i], era=era(idx[i]), ret=(pe / px - 1) * 100, why=why, days=ke - i,
                   exm=(pe / px - 1) * 100 - np.expm1(cm[ke] - cm[i]) * 100))
summarize(tr, 'PLACEBO top100 random day, +6% target no stop')
