# r129: dost-Claude 28N-P15 TA papers: (1) 52wH-proximity top30 hold 6m (6 tranches) ; (3) overnight-momentum rank (Aboody et al / Lou-Polk-Skouras)
# universe: top-500 by 126d median turnover each month (liquidity D dropped in loader); cost 0.25% RT on turnover
import sys, os, numpy as np, pandas as pd
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '../..'))
from ni_common import load
P = load(); A = P['a'].ffill(limit=5); C = P['c']; V = P['v']; O = P['o']
ret = A.pct_change(fill_method=None).where(lambda x: x.abs() < 0.5)
ovn = (O / A.shift(1) - 1).where(lambda x: x.abs() < 0.2)      # adj open vs prev adj close
intr = (A / O - 1).where(lambda x: x.abs() < 0.2)
ovn = ovn.where(O.notna() & (O > 0)); intr = intr.where(O.notna() & (O > 0))
lo, li = np.log1p(ovn.fillna(0)), np.log1p(intr.fillna(0))
OV12 = lo.rolling(252, min_periods=200).sum().shift(0); OV1 = lo.rolling(21).sum()
IN12 = li.rolling(252, min_periods=200).sum()
tov = (C * V).rolling(126, min_periods=100).median()
p52 = A / A.rolling(252, min_periods=240).max()
mom = A.shift(21) / A.shift(252) - 1
dates = A.index[300::21]
cO, cI = lo.cumsum(), li.cumsum()
rng = np.random.default_rng(11)
def z(x): return (x - x.mean()) / x.std()
def uni_at(d):
    t = tov.loc[d].dropna(); u = t[t > 0].nlargest(500).index
    return [s for s in u if not np.isnan(A.loc[d, s])]
UNI = {d: uni_at(d) for d in dates}
def mret(d, d2, names):
    r = (A.loc[d2, names] / A.loc[d, names] - 1).replace([np.inf, -np.inf], np.nan).fillna(0).clip(-0.9, 3)
    return r
def comp(d, d2, names):  # overnight / intraday log components
    return (cO.loc[d2, names] - cO.loc[d, names]).mean(), (cI.loc[d2, names] - cI.loc[d, names]).mean()
def run(score, n=30, hold=1):
    out = []; tranches = []
    for i in range(len(dates) - 1):
        d, d2 = dates[i], dates[i+1]; u = UNI[d]
        r = mret(d, d2, u); bench = r.mean()
        if score == 'rand': pick = list(rng.choice(u, n, replace=False))
        else:
            sc = score(d, u).dropna(); pick = list(sc.nlargest(n).index)
        prev = tranches[-1] if tranches else []
        tranches.append(pick); tranches = tranches[-hold:]
        prs = []
        for tr in tranches:
            tr2 = [s for s in tr if s in r.index]
            extra = [s for s in tr if s not in r.index]
            rr = mret(d, d2, tr) if extra else r[tr2]
            prs.append(rr.mean())
        turn = len(set(pick) - set(prev)) / n / hold
        po, pi = comp(d, d2, pick); bo, bi = comp(d, d2, u)
        out.append((d, np.mean(prs) - turn * 0.0025, bench, po - bo, pi - bi))
    return pd.DataFrame(out, columns=['d', 'p', 'b', 'ovn_x', 'intr_x']).set_index('d')
eras = [('all', '2003', '2026'), ('2003-12', '2003', '2012'), ('2013-20', '2013', '2020'), ('2021-26', '2021', '2026'), ('Nov23+', '2023-11', '2026'), ('last12m', '2025-11-20', '2026'), ('last6m', '2026-05-20', '2026')]
def st(x):
    if len(x) == 0: return None
    cg = (1 + x.p).prod() ** (12 / len(x)) - 1; cb = (1 + x.b).prod() ** (12 / len(x)) - 1
    eq = (1 + x.p).cumprod(); dd = (eq / eq.cummax() - 1).min()
    return dict(cagr=round(cg*100, 1), bench=round(cb*100, 1), beat=round((x.p > x.b).mean()*100), dd=round(dd*100, 1),
                ovn_x=round(x.ovn_x.mean()*100, 2), intr_x=round(x.intr_x.mean()*100, 2), n=len(x))
S = {
 '52wH_hold1': (lambda d, u: p52.loc[d, u], 1),
 '52wH_hold6': (lambda d, u: p52.loc[d, u], 6),
 'MOM12-1_hold6': (lambda d, u: mom.loc[d, u], 6),
 'OVN12_top30': (lambda d, u: OV12.loc[d, u], 1),
 'OVN1_top30': (lambda d, u: OV1.loc[d, u], 1),
 'OVN12_bottom30': (lambda d, u: -OV12.loc[d, u], 1),
 'INTRA12_top30': (lambda d, u: IN12.loc[d, u], 1),
 'OVN12-INTRA12 (tug)': (lambda d, u: z(OV12.loc[d, u]) - z(IN12.loc[d, u]), 1),
 'MOM12-1 + OVN12': (lambda d, u: z(mom.loc[d, u]) + z(OV12.loc[d, u]), 1),
 'MOM12-1_hold1': (lambda d, u: mom.loc[d, u], 1),
 'RANDOM': ('rand', 1),
}
rows = []
for k, (f, h) in S.items():
    df = run(f, hold=h)
    for e, a, b in eras:
        s = st(df.loc[a:b])
        if s: rows.append(dict(strategy=k, era=e, **s))
    print(k, [ (e, st(df.loc[a:b])) for e, a, b in eras[:5]], flush=True)
pd.DataFrame(rows).to_csv(os.path.join(os.path.dirname(__file__), 'r129_results.csv'), index=False)
# data quality: share of days where open==prev close exactly (stale opens)
eq = ((O - A.shift(1)).abs() < 1e-9).sum().sum() / O.notna().sum().sum()
print('stale-open share', round(eq*100, 2))
for y in ['2005', '2010', '2015', '2020', '2025']:
    print(y, 'mean ovn %', round(ovn.loc[y].stack().mean()*100, 3), 'mean intr %', round(intr.loc[y].stack().mean()*100, 3))
