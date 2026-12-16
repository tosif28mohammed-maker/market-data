"""r292: arXiv 2507.04859 (expiry-SIP vs 1st-day SIP) proper re-test + Crump TSES-03/04 settlement reversal/droop.
Sensex 1997-2026 (data/global/IN_SENSEX.csv) + Nifty 2007-26. Price index (no dividends), close prices."""
import pandas as pd, numpy as np, sys
sys.path.insert(0, '/home/claude/market-data/study')
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    from sideways import monthly_expiry_dates  # (sideways main runs on import; outputs reverted)
R = '/home/claude/market-data/'
def ld(p):
    d = pd.read_csv(R + p, parse_dates=['date']).dropna(subset=['close']).drop_duplicates('date').set_index('date').sort_index()
    return d[d.close > 0].close
S = {'SENSEX': ld('data/global/IN_SENSEX.csv').loc['2001-01-01':], 'NIFTY': ld('data/NIFTY.csv')}

def xirr(cfs):
    t = np.array([(d - cfs[0][0]).days / 365.25 for d, _ in cfs]); v = np.array([c for _, c in cfs])
    lo, hi = -0.99, 5
    for _ in range(200):
        mid = (lo + hi) / 2
        if (v / (1 + mid) ** t).sum() > 0: lo = mid
        else: hi = mid
    return mid

out = []
def P(*a):
    s = ' '.join(str(x) for x in a); print(s); out.append(s)

for name, c in S.items():
    idx = c.index
    exp = monthly_expiry_dates(idx)
    months = pd.Series(idx, index=idx).groupby([idx.year, idx.month])
    first = months.first(); last = months.last()
    # day-of-month schedules: k-th trading day from start, n-th from end
    sched = {'1st_day': first.values, 'last_day': last.values}
    for k in [5, 10, 15]:
        sched[f'td{k}'] = months.apply(lambda g: g.iloc[min(k - 1, len(g) - 1)]).values
    sched['td_minus3'] = months.apply(lambda g: g.iloc[max(-3, -len(g))]).values
    sched['expiry'] = exp.values
    sched = {k: pd.DatetimeIndex(v) for k, v in sched.items()}
    P(f'\n== {name} {idx[0].date()}..{idx[-1].date()} : SIP one unit/month, XIRR % over rolling 1/3/5/10y windows (start month every month) ==')
    # Build monthly date for each schedule keyed by (y,m); expiry-SIP in paper = previous month's expiry -> i.e. expiry date in month i-1 is the buy for month i; equivalently compare schedules within same calendar month
    keymap = {k: pd.Series(v, index=[(d.year, d.month) for d in v]) for k, v in sched.items()}
    keys = sorted(set.intersection(*[set(s.index) for s in keymap.values()]))
    res = {}
    for H in [12, 36, 60, 120]:
        rows = []
        for i in range(0, len(keys) - H):
            ks = keys[i:i + H]; endd = keymap['last_day'][keys[i + H]]  # value at last day of the month after window
            r = {}
            for k, s in keymap.items():
                cf = [(s[x], -1.0) for x in ks]
                units = sum(1 / c[s[x]] for x in ks)
                cf.append((endd, units * c[endd]))
                r[k] = xirr(cf) * 100
            rows.append(r)
        D = pd.DataFrame(rows)
        res[H] = D
        base = D['1st_day']
        line = ' '.join(f"{k}:{(D[k]-base).mean():+.2f}({(D[k]>base).mean()*100:.0f}%)" for k in D.columns if k != '1st_day')
        P(f' {H//12}y n={len(D)} 1st_day XIRR {base.mean():.1f}% | diff vs 1st_day: {line}')
    # TSES-03/04: expiry-3 -> expiry
    e = exp[exp > idx[30]]
    rows = []
    for d in e:
        i = idx.get_loc(d)
        prev = e[e < d]
        if not len(prev): continue
        j0 = idx.get_loc(prev[-1]) + 1; j3 = i - 3
        if j3 <= j0: continue
        M = c.iloc[j3] / c.iloc[j0 - 1] - 1
        last3 = c.iloc[i] / c.iloc[j3] - 1
        rows.append((d, M * 100, last3 * 100))
    T = pd.DataFrame(rows, columns=['d', 'M', 'L3']).set_index('d')
    r = c.pct_change()
    all3 = (c.shift(-3) / c - 1).dropna() * 100
    P(f' TSES-04 droop: expiry-3->expiry mean {T.L3.mean():+.3f}% (n{len(T)}, t {T.L3.mean()/T.L3.std()*np.sqrt(len(T)):.2f}) vs any 3-day {all3.mean():+.3f}%')
    for a, b in [('2001', '2012'), ('2013', '2020'), ('2021', '2026')]:
        x = T.loc[a:b].L3
        P(f'   {a}-{b}: {x.mean():+.3f} n{len(x)}')
    cc = np.corrcoef(T.M, T.L3)[0, 1]
    P(f' TSES-03 reversal: corr(M, last3) {cc:+.3f}; M<=-3%: last3 {T[T.M<=-3].L3.mean():+.3f} (n{(T.M<=-3).sum()}); M>=+3%: {T[T.M>=3].L3.mean():+.3f} (n{(T.M>=3).sum()}); middle {T[(T.M>-3)&(T.M<3)].L3.mean():+.3f}')
    for a, b in [('2001', '2012'), ('2013', '2026')]:
        x = T.loc[a:b]
        P(f'   {a}-{b}: corr {np.corrcoef(x.M, x.L3)[0,1]:+.3f}, M<=-3 {x[x.M<=-3].L3.mean():+.3f} n{(x.M<=-3).sum()}, M>=3 {x[x.M>=3].L3.mean():+.3f} n{(x.M>=3).sum()}')
    # placebo for reversal: same calc on random non-expiry anchor (the 10th trading day)
    td10 = sched['td10']
    pr = []
    for d in td10:
        i = idx.get_loc(d)
        if i < 25: continue
        M = c.iloc[i - 3] / c.iloc[i - 20] - 1; L = c.iloc[i] / c.iloc[i - 3] - 1
        pr.append((M * 100, L * 100))
    pr = pd.DataFrame(pr, columns=['M', 'L3'])
    P(f'   placebo (td10 anchor): corr {np.corrcoef(pr.M, pr.L3)[0,1]:+.3f}, M<=-3 {pr[pr.M<=-3].L3.mean():+.3f} n{(pr.M<=-3).sum()}')
open('/home/claude/market-data/study/research/r292_sip_expiry_settlement/r292_out.txt', 'w').write('\n'.join(out))
