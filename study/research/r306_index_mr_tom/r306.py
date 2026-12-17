"""r306: test_queue index rules on NIFTY (2007-26) and BANKNIFTY, cost 0.05%/trade, placebo = random entry days
with the same holding lengths (500 sims) -> percentile of avg trade. Eras 2007-14, 2015-20, 2021-26. Rules fixed before run:
TOM1 AI-B0777E/EE9E12: buy last trading day close, sell first trading day close.
TOM8 AI-693259: buy close of 6th-last trading day (hold last 5 + first 3 days), sell close of 3rd trading day.
TOMX AI-BBD3A8: buy close of 5th trading day, sell close of 3rd trading day next month (the 'rest of month').
WR2 AI-0540E0: Williams %R(2) < -90 -> buy close; exit close when %R > -30 or close > prev high.
L3 AI-E9F771/65D674: 3rd consecutive lower close -> buy close, sell next close.
D5 AI-6D5FAC: close >200DMA and close = 5d lowest close -> buy; exit close = 5d highest close (max 20d).
REV AI-109612: RSI5<35, low<prev low, close>prev close -> buy; exit close>prev high or 24 days.
QS AI-0902FB/8F5DD6: RSI2<10 entry; exit (a) close>prev high vs (b) RSI2>70."""
import numpy as np, pandas as pd, os
R = '/home/claude/market-data'; COST = 0.05
out = []
def Pp(s): print(s); out.append(s)
def rsi(s, n):
    d = s.diff(); up = d.clip(lower=0).ewm(alpha=1/n, adjust=False).mean(); dn = (-d.clip(upper=0)).ewm(alpha=1/n, adjust=False).mean()
    return 100 - 100 / (1 + up / dn)
rng = np.random.default_rng(7)
def run(name, D, entries, exitf):
    c = D.close.values; idx = D.index; tr = []; i = 0; n = len(c)
    ent = np.flatnonzero(entries.values)
    last_exit = -1
    for e in ent:
        if e <= last_exit or e >= n - 1: continue
        x = exitf(e)
        if x is None or x >= n: continue
        tr.append((idx[e], e, x, (c[x] / c[e] - 1) * 100 - COST)); last_exit = x
    if not tr: Pp(f'{name}: no trades'); return
    T = pd.DataFrame(tr, columns=['d', 'e', 'x', 'r']); L = (T.x - T.e).values
    sims = []
    for _ in range(500):
        es = rng.integers(200, n - L.max() - 1, len(L)); sims.append(np.mean((c[es + L] / c[es] - 1) * 100 - COST))
    pct = (np.array(sims) < T.r.mean()).mean() * 100
    w = T.r[T.r > 0]; l = T.r[T.r <= 0]
    eras = ' '.join(f"{a}:{T.r[(T.d >= a0) & (T.d <= a1)].mean():+.2f}(n{((T.d >= a0) & (T.d <= a1)).sum()})" for a, a0, a1 in [('07-14', '2007', '2014-12-31'), ('15-20', '2015', '2020-12-31'), ('21-26', '2021', '2026-12-31')])
    inmkt = L.sum() / n * 100
    Pp(f'{name}: n{len(T)} avg {T.r.mean():+.3f}% win {len(w)/len(T)*100:.0f}% avgW {w.mean():+.2f} avgL {l.mean():+.2f} sum {T.r.sum():+.0f}% inmkt {inmkt:.0f}% placebo_pct {pct:.0f} | {eras}')
for sym in ('NIFTY', 'BANKNIFTY'):
    D = pd.read_csv(f'{R}/data/{sym}.csv', parse_dates=['date']).set_index('date'); D = D[D.close > 0]
    c = D.close; h = D.high; l = D.low; n = len(D)
    Pp(f'\n## {sym} {D.index[0].date()}..{D.index[-1].date()}  buy-hold/day avg {(c.pct_change()*100).mean():+.3f}%')
    m = pd.Series(D.index.to_period('M'), index=D.index)
    last = (m != m.shift(-1)); pos = m.groupby(m).cumcount(); rpos = m.groupby(m).cumcount(ascending=False)
    run('TOM1 last->first', D, last, lambda e: e + 1)
    run('TOM8 last5+first3', D, rpos == 5, lambda e: e + 8)
    def ex_tomx(e):
        mm = m.iloc[e]; j = e
        while j < n - 1 and m.iloc[j] == mm: j += 1
        return j + 2 if j + 2 < n else None
    run('TOMX 5th->next 3rd', D, pos == 4, ex_tomx)
    hh2 = h.rolling(2).max(); ll2 = l.rolling(2).min(); wr = (hh2 - c) / (hh2 - ll2) * -100
    def ex_wr(e):
        for j in range(e + 1, min(e + 30, n)):
            if wr.iloc[j] > -30 or c.iloc[j] > h.iloc[j - 1]: return j
        return min(e + 30, n - 1)
    run('WR2<-90', D, (wr < -90) & (wr.shift(1) >= -90), ex_wr)
    l3 = (c < c.shift(1)) & (c.shift(1) < c.shift(2)) & (c.shift(2) < c.shift(3))
    run('L3 next close', D, l3, lambda e: e + 1)
    ma200 = c.rolling(200).mean()
    def ex_d5(e):
        for j in range(e + 1, min(e + 21, n)):
            if c.iloc[j] >= c.iloc[j - 4:j + 1].max(): return j
        return min(e + 20, n - 1)
    run('D5 double5 >200', D, (c > ma200) & (c <= c.rolling(5).min()), ex_d5)
    r5 = rsi(c, 5)
    def ex_qs(e, cap=24):
        for j in range(e + 1, min(e + cap + 1, n)):
            if c.iloc[j] > h.iloc[j - 1]: return j
        return min(e + cap, n - 1)
    run('REV rsi5 reversal', D, (r5 < 35) & (l < l.shift(1)) & (c > c.shift(1)), ex_qs)
    r2 = rsi(c, 2)
    run('RSI2<10 QS exit', D, r2 < 10, lambda e: ex_qs(e, 10))
    def ex_r70(e):
        for j in range(e + 1, min(e + 11, n)):
            if r2.iloc[j] > 70: return j
        return min(e + 10, n - 1)
    run('RSI2<10 RSI70 exit', D, r2 < 10, ex_r70)
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'r306_out.txt'), 'w').write('\n'.join(out))
