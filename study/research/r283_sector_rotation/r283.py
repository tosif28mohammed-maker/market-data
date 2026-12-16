"""r283 (16 Dec raat): sector-index rotation rules from test_queue (real NSE indices = survivorship-free), 2015-26. Before results:
 A AI-0306A6: month-end, sectors whose relative return vs Nifty 500 is >0 over BOTH 20 and 60 sessions -> hold equal weight next month
   (rank by 20+60 avg, max 4). Compare: Nifty 500, EW all sectors, placebo = 500 random picks of same count each month.
 A2 avoid/short: sector underperforming Nifty 500 by >10% over 20 sessions -> next 20 sessions relative return (event, thinned 20d).
 B AI-85E389: Low Vol 50 20d return beats High Beta 50 by >1.5pp WHILE Nifty 500 20d >0 and India VIX >= its 1y median
   -> next 20d (FMCG+Pharma)/2 minus Nifty 500. Placebo: all other days.
 C AI-F32304 Faber style India: monthly, for Nifty 500, Nifty Bank, Nifty IT, Gold (GOLDBEES? use data/gold if present) hold if 3m MA > 10m MA
   else cash 6%; vs buy&hold. (only indices here)
Cost: 0.1% per switch (index ETF)."""
import numpy as np, pandas as pd, glob, os
d = pd.read_csv('/home/claude/market-data/data/indices/index_valuation.csv', parse_dates=['date'], low_memory=False)
X = d.pivot_table(index='date', columns='index', values='close', aggfunc='last').sort_index().loc['2015-11-09':]
SECT = ['Nifty Auto', 'Nifty Bank', 'Nifty Energy', 'Nifty FMCG', 'Nifty IT', 'Nifty Media', 'Nifty Metal', 'Nifty Pharma', 'Nifty PSU Bank', 'Nifty Realty',
        'Nifty Financial Services', 'Nifty India Consumption', 'Nifty Infrastructure', 'Nifty Commodities', 'Nifty MNC', 'Nifty Services Sector', 'Nifty CPSE']
X = X[SECT + ['Nifty 500', 'Nifty 50', 'Nifty Low Volatility 50', 'Nifty High Beta 50']].ffill(limit=3)
rng = np.random.default_rng(283)
N5 = X['Nifty 500']
rel20 = X[SECT].pct_change(20).sub(N5.pct_change(20), axis=0); rel60 = X[SECT].pct_change(60).sub(N5.pct_change(60), axis=0)
me = pd.DatetimeIndex(X.index.to_series().groupby(X.index.to_period('M')).last().values)
rows = []; sims = []
for i in range(3, len(me) - 1):
    d0, d1 = me[i], me[i+1]
    fr = X.loc[d1, SECT] / X.loc[d0, SECT] - 1; b = N5.loc[d1] / N5.loc[d0] - 1
    ok = (rel20.loc[d0] > 0) & (rel60.loc[d0] > 0)
    sc = ((rel20.loc[d0] + rel60.loc[d0]) / 2)[ok].nlargest(4)
    k = len(sc)
    p = fr[sc.index].mean() if k else 0.0
    rows.append(dict(d=d1, pick=p if k else np.nan, k=k, n500=b, ew=fr.mean(), names=','.join(s.replace('Nifty ', '') for s in sc.index)))
    sims.append([fr.sample(k, random_state=int(rng.integers(1e9))).mean() if k else np.nan for _ in range(300)])
R = pd.DataFrame(rows).set_index('d'); S = np.array(sims)
v = R.dropna(subset=['pick'])
pk = (v.pick - v.n500); simm = np.nanmean(S[R.pick.notna().values] - v.n500.values[:, None], axis=0)
print(f"A: months {len(v)} pick-N500 avg {pk.mean()*100:.2f}%/m t {pk.mean()/(pk.std()/np.sqrt(len(pk))):.2f}, beat {100*(pk>0).mean():.0f}% | EW-N500 {(v.ew-v.n500).mean()*100:.2f} | placebo avg {simm.mean()*100:.2f} 95pct {np.percentile(simm,95)*100:.2f} pctile {100*(simm<pk.mean()).mean():.0f}")
for a, b in [('2016', '2019'), ('2020', '2022'), ('2023', '2026')]:
    x = pk.loc[a:b]; print(f"   {a}-{b}: {x.mean()*100:.2f} (n{len(x)})")
cg = lambda s: ((1 + s).prod() ** (12 / len(s)) - 1) * 100
print(f"   CAGR pick {cg(v.pick - 0.001):.1f} vs N500 {cg(v.n500):.1f} vs EW sectors {cg(v.ew):.1f}; last 6 picks:", R.names.tail(6).tolist())
# A2
fwd20 = X[SECT].pct_change(20).shift(-20).sub(N5.pct_change(20).shift(-20), axis=0) * 100
ev = rel20 < -0.10; out = []
for s in SECT:
    last = -999
    for i in np.flatnonzero(ev[s].values):
        if i - last >= 20 and not np.isnan(fwd20[s].iloc[i]): out.append((X.index[i], s, fwd20[s].iloc[i])); last = i
E = pd.DataFrame(out, columns=['d', 's', 'f'])
base = fwd20.stack().mean()
print(f"A2: sector 20d underperf >10%: n {len(E)} next-20d rel {E.f.mean():.2f} (median {E.f.median():.2f}, up {100*(E.f>0).mean():.0f}%) vs all-days {base:.2f}; t {E.f.mean()/(E.f.std()/np.sqrt(len(E))):.2f}")
print('   by period', E.groupby(E.d.dt.year >= 2021).f.agg(['count', 'mean']).round(2).to_dict())
# B
vix = pd.read_csv('/home/claude/market-data/data/INDIAVIX.csv', parse_dates=['date']).drop_duplicates('date').set_index('date').close.reindex(X.index).ffill()
lv, hb = X['Nifty Low Volatility 50'].pct_change(20), X['Nifty High Beta 50'].pct_change(20)
cond = ((lv - hb) > 0.015) & (N5.pct_change(20) > 0) & (vix >= vix.rolling(250, min_periods=200).median())
dfn = ((X['Nifty FMCG'].pct_change(20).shift(-20) + X['Nifty Pharma'].pct_change(20).shift(-20)) / 2 - N5.pct_change(20).shift(-20)) * 100
ci = np.flatnonzero(cond.values); keep = []; last = -999
for i in ci:
    if i - last >= 20: keep.append(i); last = i
e = dfn.iloc[keep].dropna(); allv = dfn.dropna()
print(f"B: events {len(e)} defensive-N500 next20d {e.mean():.2f} (up {100*(e>0).mean():.0f}%) vs all days {allv.mean():.2f}; dates {[str(x.date()) for x in e.index[:12]]}")
# C Faber
mx = X.resample('ME').last()
for nm in ['Nifty 500', 'Nifty Bank', 'Nifty IT', 'Nifty Metal', 'Nifty Pharma']:
    s = mx[nm].dropna(); r = s.pct_change(); sig = (s.rolling(3).mean() > s.rolling(10).mean()).shift(1)
    sw = sig.astype(float).diff().abs().fillna(0)
    strat = np.where(sig == True, r, 0.06/12) - sw * 0.001
    strat = pd.Series(strat, index=s.index).iloc[11:]; bh = r.iloc[11:]
    dd = lambda x: ((1 + x).cumprod() / (1 + x).cumprod().cummax() - 1).min() * 100
    print(f"C Faber {nm}: CAGR {cg(strat):.1f} vs B&H {cg(bh):.1f} | maxDD {dd(strat):.0f} vs {dd(bh):.0f} | in-market {100*sig.iloc[11:].mean():.0f}%")
