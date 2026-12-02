# r153: real NSE indices (index_valuation.csv): (A) AI-14BEFA smallcap 12m outperformance >17pp vs Nifty 50 -> next 12m small - Nifty (Smallcap250/Midcap150, 2016+; CNX Smallcap 2012-15 joined loosely)
# (B) r067 repeat on Midcap150/Smallcap250/Next50: own-history PE percentile buckets -> next 250d return
import pandas as pd, numpy as np
d = pd.read_csv('/home/claude/market-data/data/indices/index_valuation.csv', low_memory=False)
d['date'] = pd.to_datetime(d.date, format='mixed')
for c in ('close', 'pe'): d[c] = pd.to_numeric(d[c], errors='coerce')
C = d.pivot_table(index='date', columns='index', values='close', aggfunc='last').sort_index()
PE = d.pivot_table(index='date', columns='index', values='pe', aggfunc='last').sort_index()
n50 = pd.read_csv('/home/claude/market-data/data/NIFTY.csv', parse_dates=['date']).set_index('date').close
print('== (A) small/mid 12m vs Nifty50')
for nm in ['Nifty Smallcap 250', 'Nifty Midcap 150']:
    s = C[nm].dropna(); s = s[s.index >= '2016-04-01']
    j = s.index.intersection(n50.index); s, n = s.loc[j], n50.loc[j]
    rel12 = (s / s.shift(250) - 1 - (n / n.shift(250) - 1)) * 100
    f12 = (s.shift(-250) / s - 1 - (n.shift(-250) / n - 1)) * 100
    X = pd.DataFrame({'rel12': rel12, 'f12': f12}).dropna()
    for lo, hi in [(-100, -10), (-10, 0), (0, 10), (10, 17), (17, 200)]:
        g = X[(X.rel12 >= lo) & (X.rel12 < hi)]
        print(f"{nm} rel12 {lo:>4}..{hi:<4}: days {len(g):4d} next12 small-N50 {g.f12.mean():+6.1f} (pos {((g.f12>0).mean()*100):.0f}%)" if len(g) else f"{nm} {lo}..{hi}: none")
    print('   today rel12', round(rel12.dropna().iloc[-1], 1))
print('\n== (B) PE percentile (own expanding history, min 2y) -> next 250d')
for nm in ['Nifty Midcap 150', 'Nifty Smallcap 250', 'Nifty Next 50', 'Nifty 50', 'Nifty 500']:
    if nm not in PE.columns: continue
    p = PE[nm].dropna(); c = C[nm].reindex(p.index)
    pct = p.expanding(min_periods=500).apply(lambda v: (v[:-1] < v[-1]).mean(), raw=True)
    f = (c.shift(-250) / c - 1) * 100
    X = pd.DataFrame({'pct': pct, 'f': f, 'pe': p}).dropna()
    if len(X) < 300: print(nm, 'short'); continue
    out = []
    for lo, hi in [(0, 0.2), (0.2, 0.4), (0.4, 0.6), (0.6, 0.8), (0.8, 1.01)]:
        g = X[(X.pct >= lo) & (X.pct < hi)]
        out.append(f"{int(lo*100)}-{int(min(hi,1)*100)}%: {g.f.mean():+5.1f} (n{len(g)})")
    print(f"{nm:20s} {X.index[0].date()}..{X.index[-1].date()} all {X.f.mean():+.1f} | " + ' | '.join(out) + f" | today PE {p.iloc[-1]:.1f} pct {pct.iloc[-1]:.2f}")
