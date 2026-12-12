"""r262 (12 Dec 2026): international short-term mean-reversion variants (office-PC local-AI claims, Quantified Strategies videos)
on NIFTY and BANKNIFTY index (daily, 2007-09 ->). Also todo r260 'BankNifty par dohrana'.
RULES WRITTEN BEFORE RESULTS (entry at signal-day close; one trade at a time):
 A  RSI2<10 & close>SMA200, exit first close>SMA5, max 10d            (r260 baseline, Connors)
 V1 Choppiness(14)<50 & RSI2<20, exit first close>prev close, max 5d   [ReKJj9HM7uc]
 V2 RSI2<20, exit RSI2>60 or close>prev-day high, max 10d             [LsLv-m1AAK4]  ('RSI' period not clear -> RSI2)
 V3 RSI3<22 & EMA100 > EMA100 5d ago, exit RSI3>55, max 10d            [8QmuOlOprO8]  (VWAP filter skipped: index has no volume)
Cost: 0.05% (futures-like) and 0.25% (ETF/delivery). Placebo: 500 sims, same count of random entry days (same trend filter for A/V3),
same exit logic. Eras <2013 / 2013-20 / 2021-26 / last 6m. Bar: beat placebo 95pct overall, positive all 3 eras, win>=40%.
"""
import numpy as np, pandas as pd
rng = np.random.default_rng(262)
def rsi(s, n):
    d = s.diff(); up = d.clip(lower=0); dn = -d.clip(upper=0)
    au = up.ewm(alpha=1/n, adjust=False).mean(); ad = dn.ewm(alpha=1/n, adjust=False).mean()
    return 100 - 100/(1 + au/ad)
def chop(h, l, c, n=14):
    tr = pd.concat([h - l, (h - c.shift()).abs(), (l - c.shift()).abs()], axis=1).max(axis=1)
    return 100*np.log10(tr.rolling(n).sum()/(h.rolling(n).max() - l.rolling(n).min()))/np.log10(n)
def trades(c, h, sig, exitf, maxd):
    out = []; n = len(c); i = 0; idx = np.flatnonzero(sig); nxt = -1
    for i in idx:
        if i <= nxt or i + 1 >= n: continue
        ex = min(i + maxd, n - 1)
        for j in range(i + 1, ex + 1):
            if exitf(j): ex = j; break
        out.append((i, (c[ex]/c[i] - 1)*100, ex - i)); nxt = ex
    return out
for IDX in ['NIFTY', 'BANKNIFTY']:
    df = pd.read_csv(f'/home/claude/market-data/data/{IDX}.csv', parse_dates=['date']).set_index('date').sort_index()
    df = df[~df.index.duplicated()]
    c = df.close; h = df.high; l = df.low; C = c.values; Hh = h.values
    r2 = rsi(c, 2).values; r3 = rsi(c, 3).values; sma5 = c.rolling(5).mean().values
    up200 = (c > c.rolling(200).mean()).values; e100 = c.ewm(span=100, adjust=False).mean(); e100up = (e100 > e100.shift(5)).values
    ch = chop(h, l, c).values
    R = {
     'A':  ((r2 < 10) & up200, lambda j: C[j] > sma5[j], 10, up200),
     'V1': ((ch < 50) & (r2 < 20), lambda j: C[j] > C[j-1], 5, None),
     'V2': ((r2 < 20), lambda j: (r2[j] > 60) or (C[j] > Hh[j-1]), 10, None),
     'V3': ((r3 < 22) & e100up, lambda j: r3[j] > 55, 10, e100up),
    }
    last = c.index.max(); valid = np.arange(len(c)) >= 200
    print(f'\n===== {IDX} {c.index[200].date()} -> {last.date()} =====')
    for k, (sig, exf, md, filt) in R.items():
        sig = sig & valid
        tr = pd.DataFrame(trades(C, Hh, sig, exf, md), columns=['i', 'g', 'd']); tr['date'] = c.index[tr.i]
        elig = np.flatnonzero(valid & (filt if filt is not None else True))
        sims = []
        for _ in range(500):
            pk = np.zeros(len(c), bool); pk[rng.choice(elig, min(len(tr)*3, len(elig)), replace=False)] = True
            pt = trades(C, Hh, pk, exf, md)
            sims.append(np.mean([x[1] for x in pt[:len(tr)]]) if pt else np.nan)
        sims = np.array(sims)
        print(f' {k}: n={len(tr)} avg_gross={tr.g.mean():.2f} days={tr.d.mean():.1f} | placebo avg={np.nanmean(sims):.2f} 95pct={np.nanpercentile(sims,95):.2f} '
              f'-> pctile={100*(sims < tr.g.mean()).mean():.0f}')
        for e, a0, b0 in [('<2013', '1990', '2012-12-31'), ('2013-20', '2013', '2020-12-31'), ('2021-26', '2021', '2027'),
                          ('last6m', str((last - pd.DateOffset(months=6)).date()), '2027')]:
            t = tr[(tr.date >= a0) & (tr.date <= b0)]
            if len(t) < 3: print(f'    {e:8s} n={len(t)}'); continue
            for cost in (0.05, 0.25):
                nt = t.g - cost; w = nt[nt > 0]; lo = nt[nt <= 0]
                print(f'    {e:8s} cost{cost:.2f} n={len(t):3d} avg={nt.mean():6.2f} win={100*(nt>0).mean():5.1f} '
                      f'avgwin={w.mean() if len(w) else 0:5.2f} avgloss={lo.mean() if len(lo) else 0:6.2f} sum={nt.sum():6.1f}')
        tr.to_csv(f'{IDX}_{k}_trades.csv', index=False)
