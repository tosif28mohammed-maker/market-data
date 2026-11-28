# r089: 12-1 momentum / 52w-high proximity / low-vol, top-500 liquid, monthly top-30, costs 0.25% RT on turnover
import sys, os, numpy as np, pandas as pd
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '../..'))
from ni_common import load
P = load(); A = P['a'].ffill(limit=5); C = P['c']; H = P['h']; V = P['v']
ret = A.pct_change(fill_method=None)
tov = (C * V).rolling(126, min_periods=100).median()
mom = A.shift(21) / A.shift(252) - 1
p52 = A / A.rolling(252, min_periods=240).max()
vol = ret.rolling(252, min_periods=200).std()
dates = A.index[300::21]
rng = np.random.default_rng(7)
def run(score_fn, n=30, filt=False, name=''):
    out = []; prev = set()
    for i in range(len(dates) - 1):
        d, d2 = dates[i], dates[i+1]
        t = tov.loc[d].dropna()
        uni = t[t > 0].nlargest(500).index
        uni = [s for s in uni if not np.isnan(A.loc[d, s])]
        r = (A.loc[d2, uni] / A.loc[d, uni] - 1).replace([np.inf, -np.inf], np.nan).fillna(0.0).clip(-0.9, 3.0)  # missing→0, clip bad prints (caveat)
        bench = r.mean()
        if filt:
            ew = (1 + ret[uni].loc[:d].iloc[-260:].mean(axis=1).fillna(0)).cumprod()
            if ew.iloc[-1] < ew.rolling(200).mean().iloc[-1]:
                out.append((d, 0.0, bench, 0)); prev = set(); continue
        if score_fn == 'rand':
            pick = list(rng.choice(uni, n, replace=False))
        else:
            sc = score_fn(d, uni).dropna(); pick = list(sc.nlargest(n).index)
        turn = len(set(pick) - prev) / n
        pr = r[pick].mean() - turn * 0.0025
        out.append((d, pr, bench, 1)); prev = set(pick)
    df = pd.DataFrame(out, columns=['d', 'p', 'b', 'inv']).set_index('d'); df.name = name
    return df
def z(x): return (x - x.mean()) / x.std()
S = {
 'MOM12-1': lambda d, u: mom.loc[d, u],
 '52wH': lambda d, u: p52.loc[d, u],
 'LOWVOL': lambda d, u: -vol.loc[d, u],
 'MOMxLOWVOL': lambda d, u: z(mom.loc[d, u]) - z(vol.loc[d, u]),
 'MOM+52wH': lambda d, u: z(mom.loc[d, u]) + z(p52.loc[d, u]),
 'RANDOM': 'rand',
}
eras = [('2003-12', '2003', '2012'), ('2013-20', '2013', '2020'), ('2021-26', '2021', '2026'), ('last6m', '2026-05-28', '2026'), ('last4m', '2026-07-28', '2026'), ('last2m', '2026-09-28', '2026')]
rows = []
for k, f in S.items():
    for filt in ([False, True] if k != 'RANDOM' else [False]):
        df = run(f, filt=filt)
        def st(x):
            m = 12 / (len(x) and 1)
            cg = (1 + x.p).prod() ** (12 / max(len(x), 1)) - 1; cb = (1 + x.b).prod() ** (12 / max(len(x), 1)) - 1
            eq = (1 + x.p).cumprod(); dd = (eq / eq.cummax() - 1).min()
            return round(cg*100, 1), round(cb*100, 1), round((x.p > x.b).mean()*100), round(dd*100, 1)
        row = {'strategy': k + (' +EW<200DMA cash' if filt else ''), 'all(CAGR,bench,beat%,maxDD)': st(df)}
        for e, a, b in eras: row[e] = st(df.loc[a:b])
        rows.append(row); print(row, flush=True)
pd.DataFrame(rows).to_csv(os.path.join(os.path.dirname(__file__), 'mom_results.csv'), index=False)
