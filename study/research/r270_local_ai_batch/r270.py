"""r270 (14 Dec 2026): office-PC local-AI batch (13-14 Dec reads) — 3 testable international claims on NIFTY / BANKNIFTY daily.
RULES WRITTEN BEFORE RESULTS (entry at signal-day close; one trade at a time):
 R3   Connors R3 [V7zG1zlJlUs]: close>SMA200, RSI2<10 today, RSI2 3 bars ago <60, RSI2 fell 3 days in a row; exit RSI2>70, max 10d
 RAS  Raschke 2-period ROC + 3/10 osc [BvrBjSN6X9A]: close>EMA20, osc(3-10 SMA)>0 and rising, ROC2>0 and rising, true 3 days in a row
      (first day only); exit first day osc falls, max 15d
 HAN  Hanna vol idea [DdpP_xweBHQ]: INDIAVIX 14-22 and (Nifty day +2% or 10d +5%) -> hold 10 / 20 days (first signal in 10d)
Cost 0.05 (futures) / 0.25 (ETF). Placebo 500 sims random days (same trend filter, same exit). Eras <2013 / 2013-20 / 2021-26 / last 6m.
Bar: beat placebo 95pct, + all 3 eras, win>=40%.
"""
import numpy as np, pandas as pd
rng = np.random.default_rng(270)
def rsi(s, n):
    d = s.diff(); up = d.clip(lower=0); dn = -d.clip(upper=0)
    au = up.ewm(alpha=1/n, adjust=False).mean(); ad = dn.ewm(alpha=1/n, adjust=False).mean()
    return 100 - 100/(1 + au/ad)
def trades(C, sig, exitf, maxd):
    out = []; n = len(C); nxt = -1
    for i in np.flatnonzero(sig):
        if i <= nxt or i + 1 >= n: continue
        ex = min(i + maxd, n - 1)
        if exitf is not None:
            for j in range(i + 1, ex + 1):
                if exitf(j): ex = j; break
        out.append((i, (C[ex]/C[i] - 1)*100, ex - i)); nxt = ex
    return out
vix = pd.read_csv('/home/claude/market-data/data/INDIAVIX.csv', parse_dates=['date']).set_index('date').close
vix = vix[~vix.index.duplicated()].sort_index()
for IDX in ['NIFTY', 'BANKNIFTY']:
    df = pd.read_csv(f'/home/claude/market-data/data/{IDX}.csv', parse_dates=['date']).set_index('date').sort_index()
    df = df[~df.index.duplicated()]; c = df.close; C = c.values
    r2 = rsi(c, 2); R2 = r2.values
    up200 = (c > c.rolling(200).mean()).values
    r3sig = up200 & (r2 < 10).values & (r2.shift(3) < 60).values & (r2 < r2.shift(1)).values & (r2.shift(1) < r2.shift(2)).values & (r2.shift(2) < r2.shift(3)).values
    osc = c.rolling(3).mean() - c.rolling(10).mean(); O = osc.values; roc2 = c.pct_change(2)
    cond = (c > c.ewm(span=20, adjust=False).mean()) & (osc > 0) & (osc > osc.shift(1)) & (roc2 > 0) & (roc2 > roc2.shift(1))
    c3 = cond & cond.shift(1, fill_value=False) & cond.shift(2, fill_value=False)
    rassig = (c3 & ~c3.shift(1, fill_value=False)).values
    v = vix.reindex(c.index).ffill()
    hsig = ((v >= 14) & (v <= 22) & ((c.pct_change() >= 0.02) | (c.pct_change(10) >= 0.05))).values
    valid = np.arange(len(c)) >= 200
    hvalid = valid & v.notna().values
    R = {'R3': (r3sig, lambda j: R2[j] > 70, 10, up200),
         'RAS': (rassig, lambda j: O[j] < O[j-1], 15, None),
         'HAN10': (hsig, None, 10, None), 'HAN20': (hsig, None, 20, None)}
    last = c.index.max()
    print(f'\n===== {IDX} {c.index[200].date()} -> {last.date()} =====')
    for k, (sig, exf, md, filt) in R.items():
        vv = hvalid if k.startswith('HAN') else valid
        sig = sig & vv
        tr = pd.DataFrame(trades(C, sig, exf, md), columns=['i', 'g', 'd']); tr['date'] = c.index[tr.i]
        elig = np.flatnonzero(vv & (filt if filt is not None else True))
        sims = []
        for _ in range(500):
            pk = np.zeros(len(c), bool); pk[rng.choice(elig, min(len(tr)*3, len(elig)), replace=False)] = True
            pt = trades(C, pk, exf, md)
            sims.append(np.mean([x[1] for x in pt[:len(tr)]]) if pt else np.nan)
        sims = np.array(sims)
        print(f' {k}: n={len(tr)} avg_gross={tr.g.mean():.2f} win={100*(tr.g>0.05).mean():.0f}% days={tr.d.mean():.1f} | placebo avg={np.nanmean(sims):.2f} 95pct={np.nanpercentile(sims,95):.2f} -> pctile={100*(sims < tr.g.mean()).mean():.0f}')
        for e, a0, b0 in [('<2013', '1990', '2012-12-31'), ('2013-20', '2013', '2020-12-31'), ('2021-26', '2021', '2027'),
                          ('last6m', str((last - pd.DateOffset(months=6)).date()), '2027')]:
            t = tr[(tr.date >= a0) & (tr.date <= b0)]
            if len(t) < 3: print(f'    {e:8s} n={len(t)}'); continue
            print(f'    {e:8s} n={len(t):3d} avg={t.g.mean():.2f} net05={t.g.mean()-0.05:.2f} net25={t.g.mean()-0.25:.2f} win={100*(t.g>0.05).mean():.0f}%')
