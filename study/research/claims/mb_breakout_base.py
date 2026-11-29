# ROBOT
"""r097 (29 Nov 2026 18:11): multibagger/swing YouTube claims (laptop robot transcripts).
MB-01 (ezlmVSj1Z2Y): 52w-high breakout only if old high is 6+ months old (long base) -> 10-20% swing.
MB-02 (VE_D_kdLBmo): 52wH breakout + volume >> average (15x claimed) is the strong one.
MB-03 (2oEciatct24): near 52wH (0-3% below) + weekly OBV rising -> breakout candidates.
MB-04 (-kipd9eIIPk): stocks that already doubled (1y >= +100%) more likely to give 5x than flat (-20..+20) stocks.
Method: ni_common panel (liquidity D removed), event close entry, excess vs EW market, eras,
placebo, scenario target/stop on OHLC, costs 0.25%. Survivorship: universe = current lists (bias up).
"""
import sys, os, numpy as np, pandas as pd
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..'))
from ni_common import load, fwd, evaluate, thin, COST, era_mask

P = load(); a, h, l, c, v = P['a'], P['h'], P['l'], P['c'], P['v']
F, mkt = fwd(P, hs=(20, 60, 120))
hh = h.rolling(252, min_periods=240).max().shift(1)            # prior 52w high
h126 = h.rolling(126, min_periods=120).max().shift(1); h21 = h.rolling(21, min_periods=20).max().shift(1)
old_base = h126 < hh            # 52w high set 126+ days ago (long base)
fresh = h21 >= hh               # 52w high set within last 21 days
brk = (a > hh) & (a.shift(1) <= hh.shift(1))
vavg = v.rolling(50, min_periods=40).mean().shift(1)
vr = v / vavg
trend = a > a.rolling(200, min_periods=180).mean()
liquid = (c * v).rolling(20).median() > 2e7                       # >= Rs 2 cr/day traded

def scen(ev, tgt=10, stop=7, hz=60):
    """target/stop on daily H/L after entry at event close; same-day both -> stop."""
    A = a.values; H = h.values; L = l.values; E = ev.values; res = []
    for i, j in zip(*np.nonzero(E)):
        e = A[i, j]
        if not np.isfinite(e) or i + 1 >= len(A): continue
        out = None
        for k in range(i + 1, min(i + 1 + hz, len(A))):
            if np.isfinite(L[k, j]) and L[k, j] <= e * (1 - stop / 100): out = (-stop, 0); break
            if np.isfinite(H[k, j]) and H[k, j] >= e * (1 + tgt / 100): out = (tgt, 1); break
        if out is None:
            k = min(i + hz, len(A) - 1)
            if not np.isfinite(A[k, j]): continue
            out = ((A[k, j] / e - 1) * 100, 0)
        res.append((ev.index[i], out[0] - COST, out[1]))
    r = pd.DataFrame(res, columns=['d', 'net', 'hit']).set_index('d')
    rows = {}
    for era, m in era_mask(r.index).items():
        s = r[m]
        if len(s) >= 20:
            w = s.net[s.net > 0]; lo = s.net[s.net <= 0]
            rows[era] = f"n{len(s)} hit{s.hit.mean()*100:.1f}% net{s.net.mean():+.2f} avgW{w.mean():+.1f}/avgL{lo.mean():+.1f}"
    last = r.loc[r.index >= r.index.max() - pd.Timedelta(days=183)]
    if len(last): rows['last6m'] = f"n{len(last)} hit{last.hit.mean()*100:.1f}% net{last.net.mean():+.2f}"
    return rows

ev = {}
base = brk & liquid
ev['MB01_long_base(age>=126)'] = thin(base & old_base, 20)
ev['MB01_fresh(age<=21)'] = thin(base & fresh, 20)
ev['MB01_mid(22-125)'] = thin(base & ~old_base & ~fresh, 20)
ev['MB02_long+vol>=3x'] = thin(base & old_base & (vr >= 3), 20)
ev['MB02_any_brk+vol>=5x'] = thin(base & (vr >= 5), 20)
ev['MB02_any_brk+vol<1.5x'] = thin(base & (vr < 1.5), 20)
near = liquid & (a >= hh * 0.97) & (a <= hh)
sv = (np.sign(a.diff()) * v)
obv_up = sv.rolling(5).sum() > 0
ev['MB03_near+OBVup'] = thin(near & obv_up, 20)
ev['MB03_near+OBVdown'] = thin(near & ~obv_up, 20)
placebo = thin(liquid & trend, 20)
ev['PLACEBO_trend_any'] = placebo

rows = []
for k, e in ev.items():
    rows += evaluate(e, F, k, hs=(20, 60, 120))
T = pd.DataFrame(rows)
pd.set_option('display.width', 250); pd.set_option('display.max_rows', 500)
cols = ['study', 'h', 'era', 'n', 'excess', 'excess_med', 'win_vs_mkt', 'raw_net', 't_dates']
print(T[T.era.isin(['ALL', '2003-12', '2013-20', '2021-26', 'Nov23-now', 'ex-crisis'])][cols].to_string(index=False))
print('\nSCENARIO target10/stop7/60d (event close entry, net of 0.25%)')
for k, e in ev.items():
    print(k, scen(e))
print('\nSCENARIO target20/stop10/120d')
for k in ['MB01_long_base(age>=126)', 'MB01_fresh(age<=21)', 'MB02_long+vol>=3x', 'PLACEBO_trend_any']:
    print(k, scen(ev[k], 20, 10, 120))
# last 2/4 months: 20d excess
for k, e in ev.items():
    _, ex = F[20]; x = ex.where(e)
    for mths in (2, 4, 6):
        cut = x.index.max() - pd.Timedelta(days=30 * mths + 30)
        s = x[x.index >= cut].stack().dropna()
        print(f'{k} last{mths}m 20d excess {s.mean():+.2f} n{len(s)}', end=' | ')
    print()

# MB-04: monthly sample, 1y return buckets -> forward 250/500d
ms = a.resample('MS').first().index
dates = [a.index[a.index.searchsorted(d)] for d in ms if a.index.searchsorted(d) < len(a)]
r1 = a / a.shift(252) - 1
f250 = a.shift(-250) / a - 1; f500 = a.shift(-500) / a - 1
mk = (1 + mkt.fillna(0)).cumprod(); m250 = mk.shift(-250) / mk - 1; m500 = mk.shift(-500) / mk - 1
out = []
for d in dates:
    if d not in r1.index: continue
    x = pd.DataFrame({'r1': r1.loc[d], 'f250': f250.loc[d], 'f500': f500.loc[d], 'liq': liquid.loc[d]}).dropna()
    x = x[x.liq]
    x['b'] = pd.cut(x.r1, [-1, -0.5, -0.2, 0.2, 0.5, 1.0, 100], labels=['<-50', '-50..-20', '-20..20', '20..50', '50..100', '>=100'])
    x['d'] = d; x['x250'] = x.f250 - m250.loc[d]; x['x500'] = x.f500 - m500.loc[d]
    out.append(x)
X = pd.concat(out)
print('\nMB-04 buckets (monthly samples, liquid, survivorship-biased universe)')
for era, m in era_mask(pd.DatetimeIndex(X.d)).items():
    if era not in ('ALL', '2003-12', '2013-20', '2021-26'): continue
    g = X[m].groupby('b', observed=True).agg(n=('f250', 'size'), f250=('f250', 'mean'), x250=('x250', 'mean'),
                                       x500=('x500', 'mean'), p2x_500=('f500', lambda s: (s >= 1).mean()),
                                       p3x_500=('f500', lambda s: (s >= 2).mean()), plose30=('f250', lambda s: (s <= -0.3).mean()))
    print(era); print(g.round(3).to_string())
