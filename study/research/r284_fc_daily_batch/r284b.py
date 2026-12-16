"""r284b: IPO listing-high breakout robustness: turnover half at event, gap from listing (days), stop/target style, per-year counts."""
import sys, numpy as np, pandas as pd
sys.path.insert(0, '/home/claude/market-data/study')
from ni_common import load, fwd, evaluate
P = load(); c = P['a']; H, L = P['h'], P['l']; F, mkt = fwd(P, hs=(20, 60))
first = P['c'].apply(lambda s: s.first_valid_index())
ev = pd.DataFrame(False, index=c.index, columns=c.columns); pl = ev.copy(); rng = np.random.default_rng(284); lag = {}
for s, d0 in first.items():
    if d0 is None or d0 < pd.Timestamp('2006-06-01'): continue
    i0 = c.index.get_loc(d0); lh = H[s].iloc[i0]; seg = c[s].iloc[i0+1:i0+121]; hit = seg[seg > lh]
    if len(hit): ev.loc[hit.index[0], s] = True; lag[s] = c.index.get_loc(hit.index[0]) - i0
    if len(seg) > 5: pl.loc[seg.index[rng.integers(len(seg))], s] = True
to = (P['c'] * P['v']).rolling(60, min_periods=10).mean(); trk = to.rank(axis=1, pct=True)
early = pd.DataFrame(False, index=c.index, columns=c.columns)
for s, k in lag.items():
    if k <= 10: early.loc[ev[s][ev[s]].index, s] = True
R = evaluate(ev & (trk >= 0.5), F, 'IPO_bo_liq_top', hs=(20, 60), placebo=pl & (trk >= 0.5))
R += evaluate(ev & (trk < 0.5), F, 'IPO_bo_liq_bottom', hs=(20, 60), placebo=pl & (trk < 0.5))
R += evaluate(ev & early, F, 'IPO_bo_within10d', hs=(20, 60), placebo=pl)
R += evaluate(ev & ~early, F, 'IPO_bo_after10d', hs=(20, 60), placebo=pl)
T = pd.DataFrame(R); pd.set_option('display.width', 250)
print(T[T.era.isin(['ALL', '2021-26', 'Nov23-now'])][['study', 'h', 'era', 'n', 'excess', 'excess_med', 'raw_net', 'raw_win', 't_dates', 'placebo_excess', 'vs_placebo']].to_string(index=False))
A, Hv, Lv = c.values, H.values, L.values
def st(e, s, t, maxd=60):
    out = []
    for i, j in zip(*np.nonzero(e.values)):
        en = A[i, j]; res = None
        for k in range(i+1, min(i+maxd, len(A)-1)+1):
            if np.isnan(Lv[k, j]): continue
            if Lv[k, j] <= en*(1-s): res = -s*100; break
            if Hv[k, j] >= en*(1+t): res = t*100; break
        if res is None:
            k = min(i+maxd, len(A)-1)
            if np.isnan(A[k, j]): continue
            res = (A[k, j]/en-1)*100
        out.append(res-0.25)
    x = np.array(out); return len(x), round((x > 0).mean()*100, 1), round(x.mean(), 2), round(x[x > 0].mean()/-x[x <= 0].mean(), 2)
for s, t in [(0.08, 0.2), (0.1, 0.3)]:
    print(f's{int(s*100)} t{int(t*100)} IPO', st(ev, s, t), 'placebo', st(pl, s, t))
print('events by year', pd.Series(c.index[np.nonzero(ev.values)[0]].year).value_counts().sort_index().to_dict())
