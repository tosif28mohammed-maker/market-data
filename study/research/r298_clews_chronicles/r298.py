"""r298: Clews 'Fifty Years in Wall Street' (1908) + Francis 'Chronicles of the Stock Exchange' (1850) rules on Sensex 1997-26 / Nifty 2007-26.
CLEWS-01 squall: close >=5% below 10d high close, high within last 5 sessions; buy close, exit +5% or 10d (cost .05); placebo random days.
CLEWS-04 crash day <=-4% or 5d <=-10% -> first +3% rebound from low -> P(back within 2% of low within 20d) ; buy-retest return 20d
CLEWS-05 days since last >=10% correction >400 -> next 12m max drawdown vs <=400
CLEWS-07/CHRON-06 20d range/price bottom decile (trailing 3y) -> next 20d |ret| and P(60d realised vol doubles in 6m) ; direction
CLEWS-02 near 52wH (5%) + repo up >=100bp over 6m -> fwd 6/12m ; CHRON-01 repo cut >=100bp/12m -> panel EW (broad) minus Sensex next 12m
CLEWS-11 Lok Sabha results days ; CHRON-07 war/peace shocks
CLEWS-09 spacing of >=20% drawdowns"""
import pandas as pd, numpy as np, sys
R = '/home/claude/market-data/'
def ld(p):
    d = pd.read_csv(R + p, parse_dates=['date']).dropna(subset=['close']).drop_duplicates('date').set_index('date').sort_index()
    return d[d.close > 0]
out = []
def P(*a):
    s = ' '.join(str(x) for x in a); print(s); out.append(s)
rng = np.random.default_rng(3)
repo = pd.read_csv(R + 'data/macro/rbi_policy_rate_daily.csv', parse_dates=['date']).set_index('date').rate
for name, path in [('SENSEX', 'data/global/IN_SENSEX.csv'), ('NIFTY', 'data/NIFTY.csv')]:
    d = ld(path); c = d.close; r = c.pct_change(); n = len(c)
    P(f'\n===== {name} {c.index[0].date()}..{c.index[-1].date()} =====')
    hi10 = c.rolling(10).max(); hpos = c.rolling(10).apply(lambda x: 9 - np.argmax(x), raw=True)
    sig = (c <= hi10 * 0.95) & (hpos <= 5)
    def trades(mask, tgt=0.05, hold=10):
        res = []; taken = -1
        for i0 in np.flatnonzero(mask.values):
            if i0 <= taken or i0 + 1 >= n: continue
            e = c.iloc[i0]; ex = min(i0 + hold, n - 1)
            for k in range(1, hold + 1):
                if i0 + k >= n: break
                if c.iloc[i0 + k] >= e * (1 + tgt): ex = i0 + k; break
            res.append((c.index[i0], (c.iloc[ex] / e - 1) * 100 - 0.05)); taken = ex
        return pd.DataFrame(res, columns=['d', 'ret'])
    tr = trades(sig)
    sims = [trades(pd.Series(np.isin(np.arange(n), rng.choice(np.arange(250, n - 11), len(tr) * 2, replace=False)), index=c.index)).ret.mean() for _ in range(300)]
    sims = np.array(sims); w = tr.ret > 0
    yrs = len(c) / 250
    P(f' CLEWS-01 squall: n{len(tr)} ({len(tr)/yrs:.1f}/yr) avg {tr.ret.mean():+.2f} win {w.mean()*100:.0f}% avgW {tr.ret[w].mean():+.2f} avgL {tr.ret[~w].mean():+.2f} | hit +5% {(tr.ret>=4.9).mean()*100:.0f}% | placebo {sims.mean():+.2f} pctile {(sims<tr.ret.mean()).mean()*100:.0f}')
    for a_, b_ in [('1997', '2008'), ('2009', '2016'), ('2017', '2026')]:
        x = tr.set_index('d').loc[a_:b_].ret
        if len(x): P(f'   {a_}-{b_}: n{len(x)} avg {x.mean():+.2f} win {(x>0).mean()*100:.0f}%')
    # CLEWS-04
    crash = (r <= -0.04) | (c / c.shift(5) - 1 <= -0.10)
    res = []; last = -999
    for i in np.flatnonzero(crash.values):
        if i - last < 20 or i + 60 >= n: continue
        last = i; low = c.iloc[i]; j = i + 1
        while j < n and c.iloc[j] < low * 1.03:
            low = min(low, c.iloc[j]); j += 1
        if j >= n - 21: continue
        fut = c.iloc[j + 1:j + 21]
        ret_hit = (fut <= low * 1.02).any()
        res.append((c.index[i].date(), ret_hit, (c.iloc[j + 20] / c.iloc[j] - 1) * 100))
    T = pd.DataFrame(res, columns=['d', 'retest', 'fwd20_from_rebound'])
    P(f' CLEWS-04 crash->first +3% rebound: n{len(T)}, retest within 2% of low in 20d: {T.retest.mean()*100:.0f}%, fwd20 from rebound {T.fwd20_from_rebound.mean():+.2f} (retest cases {T[T.retest].fwd20_from_rebound.mean():+.2f}, no-retest {T[~T.retest].fwd20_from_rebound.mean():+.2f})')
    # CLEWS-05
    pk = c.cummax(); since = np.zeros(n); last_c = 0; inC = False; peak_i = 0
    for i in range(n):
        if c.iloc[i] >= pk.iloc[i]: peak_i = i
        if c.iloc[i] <= pk.iloc[i] * 0.9: last_c = i
        since[i] = i - last_c
    since = pd.Series(since, index=c.index)
    mdd = pd.Series([(c.iloc[i:i + 251].min() / c.iloc[i] - 1) * 100 if i + 251 <= n else np.nan for i in range(n)], index=c.index)
    f12 = (c.shift(-250) / c - 1) * 100
    for lo, hi in [(0, 200), (200, 400), (400, 9999)]:
        m = (since > lo) & (since <= hi) & mdd.notna()
        P(f' CLEWS-05 days since 10% correction ({lo},{hi}]: n{int(m.sum())} next-12m maxDD {mdd[m].mean():+.1f} (P(<=-20%) {(mdd[m]<=-20).mean()*100:.0f}%), fwd12m {f12[m].mean():+.1f}')
    # CLEWS-07 / CHRON-06
    rg = (c.rolling(20).max() / c.rolling(20).min() - 1)
    pr = rg.rolling(750, min_periods=500).apply(lambda x: (x[-1] >= x).mean(), raw=True)
    quiet = pr <= 0.1
    a20 = ((c.shift(-20) / c - 1) * 100).abs(); s20 = (c.shift(-20) / c - 1) * 100
    rv = r.rolling(60).std(); dbl = pd.Series([(rv.iloc[i + 1:i + 127] >= 2 * rv.iloc[i]).any() if i + 127 <= n else np.nan for i in range(n)], index=c.index)
    P(f' CLEWS-07/CHRON-06 quiet (20d range bottom 10% of 3y): n{int(quiet.sum())} next20 |ret| {a20[quiet].mean():.2f} vs other {a20[~quiet & pr.notna()].mean():.2f}; next20 ret {s20[quiet].mean():+.2f} vs {s20[~quiet & pr.notna()].mean():+.2f}; P(60d vol doubles in 6m) {dbl[quiet].mean()*100:.0f}% vs {dbl[~quiet & pr.notna()].mean()*100:.0f}%')
    # CLEWS-02 tight money near high
    rp = repo.reindex(c.index).ffill()
    dr6 = rp - rp.shift(126)
    near5 = c >= c.rolling(250).max() * 0.95
    f6 = (c.shift(-126) / c - 1) * 100
    tm = near5 & (dr6 >= 1.0)
    P(f' CLEWS-02 near-high + repo up >=100bp/6m: n{int(tm.sum())} (dates {sorted(set(tm[tm].index.year))}) fwd6m {f6[tm].mean():+.1f} fwd12m {f12[tm].mean():+.1f} vs other near-high {f6[near5 & ~tm].mean():+.1f} / {f12[near5 & ~tm].mean():+.1f}; next-12m maxDD {mdd[tm].mean():+.1f} vs {mdd[near5 & ~tm].mean():+.1f}')
    # CLEWS-09
    if name == 'SENSEX':
        troughs = []; pk_v = c.iloc[0]; inb = False; tv = None
        for i in range(n):
            if c.iloc[i] > pk_v and not inb: pk_v = c.iloc[i]
            if not inb and c.iloc[i] <= pk_v * 0.8: inb = True; tv = (i, c.iloc[i]); start = i
            if inb:
                if c.iloc[i] < tv[1]: tv = (i, c.iloc[i])
                if c.iloc[i] >= tv[1] * 1.25: troughs.append((c.index[start].date(), c.index[tv[0]].date())); inb = False; pk_v = c.iloc[i]
        P(' CLEWS-09 >=20% falls (start, trough):', troughs)
        st = pd.to_datetime([t[0] for t in troughs]); gaps = np.diff(st).astype('timedelta64[D]').astype(int) / 365.25
        P(f'   gaps between >=20% falls (yrs): {np.round(gaps,1).tolist()} median {np.median(gaps):.1f}')
# CHRON-01 repo cuts -> broad (panel EW) vs Sensex
sys.path.insert(0, R + 'study')
from ni_common import load
Pn = load(); a = Pn['a']; r1 = a.pct_change(fill_method=None); r1 = r1.where(r1.abs() < .5)
ew = (1 + r1.mean(axis=1).fillna(0)).cumprod()
S = ld('data/global/IN_SENSEX.csv').close.reindex(ew.index).ffill()
rp = repo.reindex(ew.index).ffill(); d12 = rp - rp.shift(250)
rel12 = ((ew.shift(-250) / ew) / (S.shift(-250) / S) - 1) * 100
m = d12 <= -1.0
P(f'\n CHRON-01 repo cut >=100bp over 12m: n{int(m.sum())} years {sorted(set(m[m].index.year))} -> next 12m EW-broad minus Sensex {rel12[m].mean():+.1f} vs other {rel12[~m & d12.notna()].mean():+.1f}')
# CHRON-02 junk outruns: EW 12m minus Sensex 12m >= +40pp
past = ((ew / ew.shift(250)) / (S / S.shift(250)) - 1) * 100
m2 = past >= 40
P(f' CHRON-02 broad EW 12m beat Sensex by >=40pp: n{int(m2.sum())} years {sorted(set(m2[m2].index.year))} -> next 12m rel {rel12[m2].mean():+.1f} vs other {rel12[~m2 & past.notna()].mean():+.1f}')
# CLEWS-11 elections & CHRON-07 war
c = ld('data/global/IN_SENSEX.csv').close
def ev_table(dates, lab):
    rows = []
    for dt in dates:
        dt = pd.Timestamp(dt); i = c.index.searchsorted(dt)
        if i >= len(c) - 1: continue
        pre = (c.iloc[i - 1] / c.iloc[max(0, i - 61)] - 1) * 100
        f = {h: (c.iloc[min(i + h - 1, len(c) - 1)] / c.iloc[i - 1] - 1) * 100 for h in (1, 5, 20, 60)}
        rows.append((dt.date(), round(pre, 1), *[round(f[h], 1) for h in (1, 5, 20, 60)]))
    T = pd.DataFrame(rows, columns=['date', 'pre60', 'd1', 'd5', 'd20', 'd60'])
    P(f'\n {lab}\n' + T.to_string(index=False) + f'\n  mean d1 {T.d1.mean():+.1f} d20 {T.d20.mean():+.1f} d60 {T.d60.mean():+.1f}')
ev_table(['1998-03-02', '1999-10-06', '2004-05-13', '2009-05-18', '2014-05-16', '2019-05-23', '2024-06-04'], 'CLEWS-11 Lok Sabha results (return from close before result day); 2004 = surprise UPA, 2024 = BJP short of majority')
ev_table(['1999-05-26', '2001-12-13', '2008-11-26', '2016-09-29', '2019-02-14', '2019-02-26', '2025-04-22', '2025-05-07'], 'CHRON-07 war/terror shock days (from close before)')
ev_table(['2025-05-12'], 'CHRON-07 peace: India-Pak ceasefire (first trading day after 10 May 2025)')
open(R + 'study/research/r298_clews_chronicles/r298_out.txt', 'w').write('\n'.join(out))
