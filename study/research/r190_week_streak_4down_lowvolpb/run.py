"""r190 (8 Dec 2026) — three test_queue claims (Groq/Gemini shortlist), rules fixed BEFORE results.
A AI-40EDC5: Nifty N consecutive down WEEKS (N>=5..8) -> next week 'reversal'. Sensex 1997+, Nifty 2007+, S&P500 1990+.
   Measure next 1/4/13 week return vs all-weeks base + bootstrap. (Weekly close = Friday/last day.)
B AI-6D6ADB: >=4 consecutive down closes then a single day >=+3% -> buy that day's close (claim says open of breakout day,
   impossible to know in advance; close proxy). u1000/u2000 panel 2003-26, liquidity D dropped. Excess 5/20/60d vs EW mkt.
   Placebo: +3% days WITHOUT the 4-day fall. Thin 20d.
C AI-C0C820: 52-week-high close on volume >=2x 50d avg; within next 2-5 days a 2-3 day pullback (each close lower) with every
   pullback day volume < 50d avg and price still >= 95% of breakout close, then first up close = buy at close.
   Placebo: same breakout + pullback but pullback volume >= avg (heavy pullback). Also 2R test: stop = pullback low, target 2R, 40d.
"""
import sys, os, numpy as np, pandas as pd
sys.path.insert(0, 'study'); import ni_common as N
out = []
def pr(*a):
    s = ' '.join(str(x) for x in a); print(s); out.append(s)

# ---------- A ----------
def L(p): return pd.read_csv(p, parse_dates=['date']).set_index('date')['close'].dropna()
rng = np.random.default_rng(7)
pr('=== A: N consecutive down weeks -> next 1/4/13 weeks (%) ===')
for name, s in [('SENSEX', L('data/global/IN_SENSEX.csv')), ('NIFTY', L('data/NIFTY.csv')), ('SP500', L('data/global/US_SP500.csv').loc['1990':])]:
    w = s.resample('W-FRI').last().dropna(); r = w.pct_change()
    dn = (r < 0).astype(int); streak = dn.groupby((dn != dn.shift()).cumsum()).cumsum() * dn
    f = {h: (w.shift(-h) / w - 1) * 100 for h in (1, 4, 13)}
    for n in (4, 5, 6, 7, 8):
        sig = streak[streak == n].index  # first week the streak reaches n (no overlap within streak)
        row = [f'{name} N={n} cnt={len(sig)}']
        for h in (1, 4, 13):
            o = f[h].reindex(sig).dropna(); b = f[h].dropna()
            if len(o) < 2: row.append(f'f{h}w n<2'); continue
            sims = np.array([rng.choice(b.values, len(o)).mean() for _ in range(3000)])
            row.append(f'f{h}w {o.mean():+.2f} up{(o>0).mean()*100:.0f}% (base {b.mean():+.2f} up{(b>0).mean()*100:.0f}%, p_hi {(sims>=o.mean()).mean():.2f})')
        pr(' | '.join(row))
    s8 = streak[streak >= 7].index
    pr(f'  {name} weeks with streak>=7:', [d.date().isoformat() for d in s8])

# ---------- panel ----------
P = N.load(); F, mkt = N.fwd(P)
a = P['a']; r1 = a.pct_change(fill_method=None); r1 = r1.where(r1.abs() < 0.5)
def show(rows, title):
    pr(f'=== {title} ===')
    df = pd.DataFrame(rows)
    cols = [c for c in ['h', 'era', 'n', 'excess', 'excess_med', 'win_vs_mkt', 'raw_net', 'raw_win', 't_dates', 'placebo_excess', 'vs_placebo'] if c in df]
    pr(df[cols].to_string(index=False))

# ---------- B ----------
down = (r1 < 0)
d4 = down.shift(1) & down.shift(2) & down.shift(3) & down.shift(4)
big = r1 >= 0.03
evB = N.thin(big & d4, 20); plB = big & ~d4
show(N.evaluate(evB, F, 'B 4down+3%up', placebo=plB), 'B: >=4 down days then +3% day (buy close)')
# index-level (Nifty, BankNifty) too
for nm in ['NIFTY', 'BANKNIFTY']:
    s = L(f'data/{nm}.csv'); rr = s.pct_change(); dd = rr < 0
    e = (rr >= 0.015) & dd.shift(1) & dd.shift(2) & dd.shift(3) & dd.shift(4)
    for h in (5, 20):
        fw = (s.shift(-h) / s - 1) * 100
        pr(f'  {nm} index 4down+>=1.5%: n={int(e.sum())} f{h} {fw[e].mean():+.2f} vs all {fw.mean():+.2f}, other +1.5% days {fw[(rr>=0.015)&~e].mean():+.2f}')

# ---------- C ----------
v = P['v']; c = a
va = v.rolling(50, min_periods=40).mean().shift(1)
hi52 = c.rolling(250, min_periods=200).max().shift(1)
brk = (c > hi52) & (v >= 2 * va)
lowv = v < va
C = c.values; V = lowv.values; B = brk.values; L_ = P['l'].values
ev = np.zeros_like(B, bool); pl = np.zeros_like(B, bool); trade = []
T, S = C.shape
for j in range(S):
    for i in np.flatnonzero(B[:, j]):
        bc = C[i, j]
        # walk pullback days
        k = i + 1; pb = 0; allow = True
        while k < T and k <= i + 6 and np.isfinite(C[k, j]) and C[k, j] < C[k - 1, j]:
            pb += 1; allow &= bool(V[k, j]); k += 1
        if 2 <= pb <= 3 and k < T and np.isfinite(C[k, j]) and C[k, j] > C[k - 1, j] and C[k - 1, j] >= 0.95 * bc:
            if allow: ev[k, j] = True
            else: pl[k, j] = True
            # 2R
            stop = np.nanmin(L_[i + 1:k + 1, j]); ent = C[k, j]; risk = ent - stop
            if risk > 0 and allow:
                tgt = ent + 2 * risk; res = None
                for m in range(k + 1, min(T, k + 41)):
                    if L_[m, j] <= stop: res = -risk / ent; break
                    if P['h'].values[m, j] >= tgt: res = 2 * risk / ent; break
                if res is None and k + 40 < T and np.isfinite(C[min(T-1, k+40), j]): res = C[min(T-1, k+40), j] / ent - 1
                if res is not None: trade.append((a.index[k], res * 100 - N.COST, 1 if res > 0 and abs(res - 2*risk/ent) < 1e-9 else 0))
evC = pd.DataFrame(ev, index=a.index, columns=a.columns); plC = pd.DataFrame(pl, index=a.index, columns=a.columns)
pr(f'C events lowvol={int(evC.values.sum())} heavyvol placebo={int(plC.values.sum())}')
show(N.evaluate(evC, F, 'C 52wH hv + lowvol pullback', placebo=plC), 'C: 52wH high-vol breakout, 2-3d low-vol pullback, buy first up close')
show(N.evaluate(plC, F, 'C placebo heavy pullback'), 'C-placebo: same but pullback volume high')
t = pd.DataFrame(trade, columns=['date', 'net', 'tgt'])
for nm, sdt, edt in [('ALL', '2003', '2026'), ('2003-12', '2003', '2012'), ('2013-20', '2013', '2020'), ('2021-26', '2021', '2026'), ('last6m', '2026-06-01', '2026-12-31')]:
    x = t[(t.date >= sdt) & (t.date <= edt + ('-12-31' if len(edt) == 4 else ''))]
    if len(x): pr(f'  C 2R {nm}: n={len(x)} target-hit {x.tgt.mean()*100:.1f}% avg net {x.net.mean():+.2f}% median {x.net.median():+.2f}')
open('study/research/r190_week_streak_4down_lowvolpb/output.txt', 'w').write('\n'.join(out) + '\n')
