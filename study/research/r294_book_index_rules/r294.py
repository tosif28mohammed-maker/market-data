"""r294: index-level book rules on Sensex 1997-2026 (+Nifty 2007-26 check). Price index, close.
TSES-01 Crump: Mar-Jun best season, H2 bearish, January dull (low range)
TSES-05 Crump: reaction faster/greater after sharp 10d rise (>=+8%) than after sharp fall (<=-8%)
TSES-06 Crump: buy small shake-out (close >=3% below 5d high, above 200DMA), exit +2.5% or 10d; vs placebo random days in same regime
SSS-03 Butler / LEF-11 Livermore: after >=10% break, rally fails below pre-break high and falls 5% off rally peak -> sell; fwd 3/6/12m vs breaks that made new high
AC29-02 Harper: first >=20% rally from a >=30% crash low -> P(retest within 5% of low) and fwd 12m
LEF-19: bear regime (>=20% below high) day <= -4% -> fwd 5/20d vs other bear days
"""
import pandas as pd, numpy as np
R = '/home/claude/market-data/'
def ld(p):
    d = pd.read_csv(R + p, parse_dates=['date']).dropna(subset=['close']).drop_duplicates('date').set_index('date').sort_index()
    return d[d.close > 0]
out = []
def P(*a):
    s = ' '.join(str(x) for x in a); print(s); out.append(s)
rng = np.random.default_rng(7)
for name, path in [('SENSEX', 'data/global/IN_SENSEX.csv'), ('NIFTY', 'data/NIFTY.csv')]:
    d = ld(path); c = d.close; r = c.pct_change()
    P(f'\n===== {name} {c.index[0].date()}..{c.index[-1].date()} =====')
    # TSES-01
    mret = c.resample('ME').last().pct_change() * 100
    mm = mret.groupby(mret.index.month)
    P(' TSES-01 month mean % (median):', ' '.join(f'{k}:{v.mean():+.1f}({v.median():+.1f})' for k, v in mm))
    yrs = sorted(set(c.index.year))[1:]
    rows = []
    for y in yrs:
        s = c.loc[str(y)]
        if len(s) < 200: continue
        prevend = c.loc[:f'{y-1}-12-31'].iloc[-1]
        def win(a, b):
            x = c.loc[a:b]; pre = c.loc[:a].iloc[:-1] if len(c.loc[:a]) > 1 else x
            return (x.iloc[-1] / c.loc[:pd.Timestamp(a) - pd.Timedelta(days=1)].iloc[-1] - 1) * 100
        mj = win(f'{y}-03-01', f'{y}-06-30'); h1 = win(f'{y}-01-01', f'{y}-06-30'); h2 = win(f'{y}-07-01', f'{y}-12-31')
        rest = (1 + h1 / 100) * (1 + h2 / 100) / (1 + mj / 100) * 100 - 100
        rows.append((y, mj, rest, h1, h2))
    T = pd.DataFrame(rows, columns=['y', 'MarJun', 'rest8m', 'H1', 'H2']).set_index('y')
    T = T[T.index <= 2025] if name else T
    t = lambda x: x.mean() / x.std() * np.sqrt(len(x))
    P(f'  Mar-Jun (4m) mean {T.MarJun.mean():+.1f} (per-month {T.MarJun.mean()/4:+.2f}) vs other 8m {T.rest8m.mean():+.1f} (per-month {T.rest8m.mean()/8:+.2f}); Mar-Jun>0 {(T.MarJun>0).mean()*100:.0f}% yrs; H1 {T.H1.mean():+.1f} vs H2 {T.H2.mean():+.1f} (H2-H1 t {t(T.H2-T.H1):+.2f}, n{len(T)})')
    rngp = ((d.high - d.low) / d.close * 100).where(d.high > d.low)
    if rngp.notna().sum() > 500:
        rm = rngp.groupby(rngp.index.month).mean()
        P('  daily range% by month:', ' '.join(f'{k}:{v:.2f}' for k, v in rm.items()), f'| Jan rank (1=smallest) {int(rm.rank()[1])}')
    # TSES-05
    r10 = c / c.shift(10) - 1
    f = {k: (c.shift(-k) / c - 1) * 100 for k in (5, 10, 20)}
    def thin_idx(mask, gap=10):
        idx = []; last = -999
        for i in np.flatnonzero(mask.values):
            if i - last >= gap: idx.append(i); last = i
        return c.index[idx]
    upv = thin_idx(r10 >= 0.08); dnv = thin_idx(r10 <= -0.08)
    def retr_days(ix, sign):
        res = []
        for dt in ix:
            i = c.index.get_loc(dt); move = c.iloc[i] - c.iloc[i - 10]; tgt = c.iloc[i] - 0.5 * move
            fut = c.iloc[i + 1:i + 121]
            hit = np.flatnonzero((fut <= tgt).values if sign > 0 else (fut >= tgt).values)
            res.append(hit[0] + 1 if len(hit) else 121)
        return np.median(res), np.mean(np.array(res) <= 20) * 100
    u5, d5 = f[5][upv].mean(), f[5][dnv].mean(); u20, d20 = f[20][upv].mean(), f[20][dnv].mean()
    ru, rd = retr_days(upv, 1), retr_days(dnv, -1)
    P(f' TSES-05: after +8%/10d (n{len(upv)}) fwd5 {u5:+.2f} fwd20 {u20:+.2f}, 50% retrace median {ru[0]:.0f}d (in 20d {ru[1]:.0f}%) | after -8% (n{len(dnv)}) fwd5 {d5:+.2f} fwd20 {d20:+.2f}, 50% retrace median {rd[0]:.0f}d (in 20d {rd[1]:.0f}%) | all fwd20 {f[20].mean():+.2f}')
    # TSES-06 shake-out trade
    ma200 = c.rolling(200).mean(); hi5 = c.rolling(5).max()
    sig = (c <= hi5 * 0.97) & (c > ma200)
    def trades(sig_mask):
        res = []; i = 0; idx = np.flatnonzero(sig_mask.values); taken = -1
        for i0 in idx:
            if i0 <= taken or i0 + 1 >= len(c): continue
            e = c.iloc[i0]; ex = None
            for k in range(1, 11):
                if i0 + k >= len(c): break
                if c.iloc[i0 + k] >= e * 1.025: ex = i0 + k; break
            if ex is None: ex = min(i0 + 10, len(c) - 1)
            res.append((c.index[i0], (c.iloc[ex] / e - 1) * 100 - 0.05, ex - i0)); taken = ex
        return pd.DataFrame(res, columns=['d', 'ret', 'days'])
    tr = trades(sig)
    # placebo: random days in same regime (>200DMA), same count, 300 sims
    pool = np.flatnonzero((c > ma200).values)
    sims = []
    for s_ in range(300):
        m = pd.Series(False, index=c.index); m.iloc[rng.choice(pool, len(tr) * 2, replace=False)] = True
        x = trades(m); sims.append(x.ret.mean())
    sims = np.array(sims)
    w = tr.ret > 0
    P(f' TSES-06 shake-out (>=3% below 5d high, >200DMA, exit +2.5%/10d, cost .05): n{len(tr)} avg {tr.ret.mean():+.2f} win {w.mean()*100:.0f}% avgW {tr.ret[w].mean():+.2f} avgL {tr.ret[~w].mean():+.2f} days {tr.days.mean():.1f} | placebo mean {sims.mean():+.2f} pctile {(sims<tr.ret.mean()).mean()*100:.0f}')
    for a_, b_ in [('1997', '2008'), ('2009', '2016'), ('2017', '2026')]:
        x = tr.set_index('d').loc[a_:b_].ret
        if len(x): P(f'   {a_}-{b_}: n{len(x)} avg {x.mean():+.2f} win {(x>0).mean()*100:.0f}%')
    # SSS-03 / LEF-11 failed recovery
    ev_fail, ev_ok = [], []
    i = 0; n = len(c); peak = c.iloc[0]; peak_i = 0
    i = 1
    while i < n:
        if c.iloc[i] > peak: peak = c.iloc[i]; peak_i = i
        if c.iloc[i] <= peak * 0.90:  # break
            low_i = i; low = c.iloc[i]; j = i + 1; rp = c.iloc[i]; rp_i = i; res = None
            while j < n:
                if c.iloc[j] < low and rp <= low * 1.03: low = c.iloc[j]; low_i = j; rp = low
                if c.iloc[j] > rp: rp = c.iloc[j]; rp_i = j
                if c.iloc[j] >= peak: res = ('ok', j); break
                if rp >= low * 1.05 and c.iloc[j] <= rp * 0.95: res = ('fail', j); break
                j += 1
            if res is None: break
            (ev_fail if res[0] == 'fail' else ev_ok).append(res[1])
            # reset: new peak tracking from j
            if res[0] == 'fail':
                # wait until new ATH before next event
                k = res[1]
                while k < n and c.iloc[k] < peak: k += 1
                i = k; continue
            else:
                peak = c.iloc[res[1]]; i = res[1] + 1; continue
        i += 1
    for H, lab in [(63, '3m'), (126, '6m'), (252, '12m')]:
        ff = (c.shift(-H) / c - 1) * 100
        a1 = ff.iloc[ev_fail].dropna(); a2 = ff.iloc[ev_ok].dropna()
        P(f' SSS-03 failed-recovery sell signal fwd{lab}: {a1.mean():+.1f} (n{len(a1)}, + {(a1>0).mean()*100:.0f}%) vs recovered-to-new-high {a2.mean():+.1f} (n{len(a2)}) vs all {ff.mean():+.1f}')
    P('   fail dates:', ' '.join(str(c.index[k].date()) for k in ev_fail))
    # AC29-02
    peak = c.cummax(); dd = c / peak - 1
    crashes = []
    in_crash = False
    for k in range(len(c)):
        if not in_crash and dd.iloc[k] <= -0.30:
            in_crash = True; low = c.iloc[k]; low_k = k
        if in_crash:
            if c.iloc[k] < low: low = c.iloc[k]; low_k = k
            if c.iloc[k] >= low * 1.20 and k - low_k <= 63:
                fut = c.iloc[k:k + 253]
                retest = (fut <= low * 1.05).any(); half = (fut <= low + 0.5 * (c.iloc[k] - low)).any()
                crashes.append((c.index[low_k].date(), c.index[k].date(), retest, half, (c.iloc[min(k + 252, len(c) - 1)] / c.iloc[k] - 1) * 100))
                in_crash = False
            if c.iloc[k] >= peak.iloc[k] * 0.999: in_crash = False
    P(' AC29-02 first +20% rally from >=30% crash low:', crashes)
    # LEF-19
    bear = dd <= -0.20
    big = bear & (r <= -0.04)
    f5 = (c.shift(-5) / c - 1) * 100; f20 = (c.shift(-20) / c - 1) * 100
    P(f' LEF-19 bear-regime -4% days n{int(big.sum())}: fwd5 {f5[big].mean():+.2f} fwd20 {f20[big].mean():+.2f} (win20 {(f20[big]>0).mean()*100:.0f}%) vs other bear days fwd5 {f5[bear&~big].mean():+.2f} fwd20 {f20[bear&~big].mean():+.2f}')
    yrs_big = pd.Series(f20[big].values, index=f20[big].index).groupby(lambda x: x.year).agg(['mean', 'count']).round(1)
    P('   by year:', yrs_big.to_dict('index'))
open(R + 'study/research/r294_book_index_rules/r294_out.txt', 'w').write('\n'.join(out))
