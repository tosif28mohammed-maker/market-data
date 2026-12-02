# r138: AI-062853 aage — Hurst-high (VR q=10, 250d, H>0.55) filter on momentum top-30 portfolio (top-500 liquid, monthly, cost 0.25% x turnover)
# compare MOM6 / MOM12-1 with and without Hurst filter, + EW<200DMA cash filter. Survivorship (today's universe).
import sys, os, numpy as np, pandas as pd
sys.path.insert(0, '/home/claude/market-data/study')
from ni_common import load
P = load(); A = P['a'].ffill(limit=5); C = P['c']; V = P['v']
ret = A.pct_change(fill_method=None)
lr = np.log(A).diff().where(lambda x: x.abs() < 0.4)
tov = (C * V).rolling(126, min_periods=100).median()
mom6 = A / A.shift(126) - 1; mom121 = A.shift(21) / A.shift(252) - 1
dates = A.index[300::21]
def hurst(d):
    w = lr.loc[:d].iloc[-250:]; ok = w.notna().sum() >= 230; w = w.loc[:, ok]
    v1 = w.var(); vq = w.rolling(10).sum().iloc[9::10].var()
    return 0.5 + 0.5 * np.log((vq / (10 * v1)).clip(lower=1e-6)) / np.log(10)
HH = {d: hurst(d) for d in dates}
ew = (1 + ret.mean(axis=1).fillna(0)).cumprod(); ewdn = ew < ew.rolling(200).mean()
def run(score, hf=None, filt=False, n=30):
    out = []; prev = set()
    for i in range(len(dates) - 1):
        d, d2 = dates[i], dates[i+1]
        t = tov.loc[d].dropna(); u = [s for s in t[t > 0].nlargest(500).index if not np.isnan(A.loc[d, s])]
        r = (A.loc[d2, u] / A.loc[d, u] - 1).replace([np.inf, -np.inf], np.nan).fillna(0).clip(-0.9, 3); b = r.mean()
        if filt and ewdn.loc[d]: out.append((d, 0.0, b)); prev = set(); continue
        sc = score.loc[d, u].dropna()
        if hf is not None:
            H = HH[d].reindex(sc.index); sc = sc[H > hf] if hf > 0 else sc[H < -hf]
        pick = list(sc.nlargest(n).index)
        if len(pick) < 10: out.append((d, b, b)); continue
        turn = len(set(pick) - prev) / len(pick)
        out.append((d, r[pick].mean() - turn * 0.0025, b)); prev = set(pick)
    return pd.DataFrame(out, columns=['d', 'p', 'b']).set_index('d')
eras = [('all', '2003', '2026'), ('2003-12', '2003', '2012'), ('2013-20', '2013', '2020'), ('2021-26', '2021', '2026'), ('Nov23+', '2023-11', '2026'), ('last12m', '2025-11-20', '2026')]
def st(x):
    cg = (1 + x.p).prod() ** (12 / len(x)) - 1; cb = (1 + x.b).prod() ** (12 / len(x)) - 1; eq = (1 + x.p).cumprod()
    return f"{cg*100:5.1f}/{cb*100:5.1f} beat{(x.p > x.b).mean()*100:3.0f}% dd{(eq/eq.cummax()-1).min()*100:6.1f}"
rows = []
for name, sc, hf, filt in [('MOM6', mom6, None, False), ('MOM6 H>0.55', mom6, 0.55, False), ('MOM6 H>0.5', mom6, 0.50, False), ('MOM6 H<0.45', mom6, -0.45, False),
                            ('MOM12-1', mom121, None, False), ('MOM12-1 H>0.55', mom121, 0.55, False), ('MOM12-1 H>0.55 +crash', mom121, 0.55, True), ('MOM12-1 +crash', mom121, None, True)]:
    df = run(sc, hf, filt)
    line = name.ljust(24) + ' | '.join(f"{e} {st(df.loc[a:b])}" for e, a, b in eras)
    print(line, flush=True); rows.append(line)
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'r138.out.txt'), 'w').write('CAGR/bench\n' + '\n'.join(rows) + '\n')
