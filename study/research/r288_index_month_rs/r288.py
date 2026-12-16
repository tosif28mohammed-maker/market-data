"""r288 (16 Dec raat): test_queue index rules, written before results.
 A AI-4C2A25 (generalised): a calendar month where Nifty's high-low range (monthly, from daily closes: max/min-1) <= 3% (tight month) -> next 1 and 3 months
   Nifty return vs all months; also 'August only' (claim: +1.22% next month, 6/8 >5% in 3m). Data: data/NIFTY.csv 2007-26 + Sensex 1998-2026.
 B AI-EB2645: sector index outperforming Nifty 500 by >=12pp over rolling 13 weeks -> next 4 and 13 weeks relative return (event, 13w non-overlap per sector).
 C AI-CCD5A6: sector index at all-time high (from 2015 data) AND sector/Nifty50 ratio at 52w high -> next 13/26 weeks relative (non-overlap 13w)."""
import numpy as np, pandas as pd
def L(p): return pd.read_csv(p, parse_dates=['date']).drop_duplicates('date').set_index('date').close.sort_index()
for nm, s in [('NIFTY', L('/home/claude/market-data/data/NIFTY.csv')), ('SENSEX', L('/home/claude/market-data/data/global/IN_SENSEX.csv'))]:
    g = s.groupby(s.index.to_period('M'))
    M = pd.DataFrame({'rng': g.max() / g.min() - 1, 'last': g.last()}); M['f1'] = M['last'].shift(-1) / M['last'] - 1; M['f3'] = M['last'].shift(-3) / M['last'] - 1
    M = M.dropna(); t = M[M.rng <= 0.03]; aug = M[(M.index.month == 8) & (M.rng <= 0.03)]
    print(f"A {nm} {M.index[0]}..{M.index[-1]}: tight months (range<=3%) n {len(t)} next1m {t.f1.mean()*100:.2f} (up {100*(t.f1>0).mean():.0f}%) next3m {t.f3.mean()*100:.2f} (>5%: {100*(t.f3>0.05).mean():.0f}%) | all months next1m {M.f1.mean()*100:.2f} next3m {M.f3.mean()*100:.2f} (>5%: {100*(M.f3>0.05).mean():.0f}%) | Aug-tight n {len(aug)} next1m {aug.f1.mean()*100 if len(aug) else float('nan'):.2f}")
    t2 = M[M.rng <= 0.04]; print(f"   range<=4%: n {len(t2)} next1m {t2.f1.mean()*100:.2f} next3m {t2.f3.mean()*100:.2f}")
d = pd.read_csv('/home/claude/market-data/data/indices/index_valuation.csv', parse_dates=['date'], low_memory=False)
X = d.pivot_table(index='date', columns='index', values='close', aggfunc='last').sort_index().loc['2015-11-09':].ffill(limit=3)
SECT = ['Nifty Auto', 'Nifty Bank', 'Nifty Energy', 'Nifty FMCG', 'Nifty IT', 'Nifty Media', 'Nifty Metal', 'Nifty Pharma', 'Nifty PSU Bank', 'Nifty Realty',
        'Nifty Financial Services', 'Nifty India Consumption', 'Nifty Infrastructure', 'Nifty Commodities', 'Nifty MNC', 'Nifty Services Sector', 'Nifty CPSE']
W = X.resample('W-FRI').last()
rel13 = W[SECT].pct_change(13).sub(W['Nifty 500'].pct_change(13), axis=0)
def fr(h, base='Nifty 500'): return W[SECT].pct_change(h).shift(-h).sub(W[base].pct_change(h).shift(-h), axis=0) * 100
def events(cond, gap=13):
    out = []
    for s in SECT:
        last = -999
        for i in np.flatnonzero(cond[s].fillna(False).values):
            if i - last >= gap: out.append((W.index[i], s)); last = i
    return out
for h in (4, 13):
    f = fr(h); ev = events(rel13 >= 0.12); v = np.array([f.loc[a, s] for a, s in ev]); v = v[~np.isnan(v)]
    print(f"B 13w RS>=12pp: n {len(v)} next{h}w rel {v.mean():.2f} (up {100*(v>0).mean():.0f}%) vs all sector-weeks {f.stack().mean():.2f}")
ath = W[SECT] >= W[SECT].cummax(); ratio = W[SECT].div(W['Nifty 50'], axis=0); rh = ratio >= ratio.rolling(52, min_periods=40).max()
for h in (13, 26):
    f = fr(h, 'Nifty 50'); ev = events(ath & rh & (W.index >= '2016-11-01')[:, None]); v = np.array([f.loc[a, s] for a, s in ev]); v = v[~np.isnan(v)]
    print(f"C sector ATH + ratio 52wH: n {len(v)} next{h}w rel vs Nifty {v.mean():.2f} (up {100*(v>0).mean():.0f}%) vs all {f.stack().mean():.2f}")
print('--- t and era split (B 13w, C 26w)')
for nm, cond, h, base in [('B', rel13 >= 0.12, 13, 'Nifty 500'), ('C', ath & rh & (W.index >= '2016-11-01')[:, None], 26, 'Nifty 50')]:
    f = fr(h, base); ev = events(cond)
    E = pd.DataFrame([(a, s, f.loc[a, s]) for a, s in ev], columns=['d', 's', 'v']).dropna()
    t = E.v.mean() / (E.v.std() / np.sqrt(len(E)))
    print(nm, f'n {len(E)} mean {E.v.mean():.2f} median {E.v.median():.2f} t {t:.2f} |', ' '.join(f"{a}-{b}: {E[(E.d.dt.year>=a)&(E.d.dt.year<=b)].v.mean():.2f} (n{len(E[(E.d.dt.year>=a)&(E.d.dt.year<=b)])})" for a, b in [(2016, 2019), (2020, 2022), (2023, 2026)]))
    print('   by sector', E.groupby('s').v.mean().round(1).sort_values().to_dict())
