"""r297: market-top / bottom rules from old books using panel breadth & aggregate turnover (u1000+u2000 survivor panel 2003-26) + Sensex.
LEF-09/10, SEFW-02: index within 3% of 52wH but share of stocks within 5% of own 52wH < 20% (and falling vs 63d ago) -> Sensex fwd 3/6/12m vs other near-high days
   variant: former leaders (top decile 126d return, measured 63d ago) now median >=8% below their 52wH while index near high
SSS-01: panel turnover 50d avg in bottom 20% of trailing 3y AND Sensex >=15% below 2y high -> fwd 6/12m
SSS-02: Sensex within 3% of 52wH AND turnover 50d avg in top 10% of trailing 3y -> fwd 6/12m vs other near-high days
SEFW-05: 12m turnover up >=50% y/y -> fwd 12/24m
SEFW-01: Sensex day <=-3% with panel turnover >=2x 50d avg while drawdown >=20% -> fwd 20/60/250 vs other dd>=20% days
SEFW-03: F&O (shortable) vs non-F&O median drop in Sensex corrections >=10%
Note: survivor panel -> breadth biased up in early years; turnover in rupees (nominal, rising) so use percentile vs own trailing 3y.
"""
import sys, glob, numpy as np, pandas as pd
sys.path.insert(0, '/home/claude/market-data/study')
from ni_common import load
P = load(); a = P['a']; c = P['c']; v = P['v']
S = pd.read_csv('/home/claude/market-data/data/global/IN_SENSEX.csv', parse_dates=['date']).set_index('date').close
S = S[S > 0].reindex(a.index).ffill().loc['2004-01-01':]
A = a.loc[S.index]; C = c.loc[S.index]; V = v.loc[S.index]
out = []
def Pp(s): print(s); out.append(s)
f = {H: (S.shift(-H) / S - 1) * 100 for H in (20, 60, 126, 250, 500)}
def rep(mask, base, lab, Hs=(63, 126, 250)):
    Hs = [h if h in f else h for h in Hs]
    s = lab
    for H in Hs:
        ff = (S.shift(-H) / S - 1) * 100
        x = ff[mask].dropna(); b = ff[base].dropna()
        # count independent episodes (gaps > 20d)
        d = x.index; ep = 1 + int((np.diff(d.values).astype('timedelta64[D]').astype(int) > 30).sum()) if len(d) else 0
        s += f' | {H}d: {x.mean():+.1f} (n{len(x)}, ep{ep}, +{(x>0).mean()*100:.0f}%) vs base {b.mean():+.1f}'
    Pp(s)
near = S >= S.rolling(250).max() * 0.97
hi52 = A.rolling(250, min_periods=200).max()
frac = ((A >= hi52 * 0.95).sum(axis=1) / A.notna().sum(axis=1) * 100)
Pp(f'breadth (% stocks within 5% of own 52wH) on near-high days: median {frac[near].median():.0f}, p20 {frac[near].quantile(.2):.0f}')
weak = near & (frac < frac[near].quantile(.2)) & (frac < frac.shift(63))
rep(weak, near & ~weak, 'LEF-09/SEFW-02 near-high + narrow breadth (bottom 20% & falling)')
# leaders variant
r126 = A / A.shift(126) - 1
lead_dd = pd.Series(index=A.index, dtype=float)
for i in range(189, len(A), 5):
    d0 = A.index[i - 63]; rr = r126.loc[d0].dropna()
    if len(rr) < 100: continue
    top = rr[rr >= rr.quantile(.9)].index
    lead_dd.iloc[i] = ((A.iloc[i][top] / hi52.iloc[i][top] - 1) * 100).median()
lead_dd = lead_dd.ffill()
lw = near & (lead_dd <= -8)
rep(lw, near & ~lw, 'LEF-09 near-high + former leaders median >=8% below 52wH')
Pp(f'  latest: breadth {frac.iloc[-1]:.0f}%, leaders dd {lead_dd.iloc[-1]:.1f}%, Sensex near-high {bool(near.iloc[-1])}')
# turnover
TO = (C * V).sum(axis=1) / 1e7  # crore
TO = TO.where(TO > 0)
to50 = TO.rolling(50).mean()
pct3y = to50.rolling(750, min_periods=500).apply(lambda x: (x[-1] >= x).mean(), raw=True)
hi2y = S.rolling(500, min_periods=250).max()
s01 = (pct3y <= 0.2) & (S <= hi2y * 0.85)
rep(s01, pct3y.notna() & ~s01, 'SSS-01 dull volume (bottom20% 3y) + Sensex >=15% below 2y high', Hs=(126, 250))
s02 = near & (pct3y >= 0.9)
rep(s02, near & (pct3y < 0.9) & pct3y.notna(), 'SSS-02 near-high + turnover top10% of 3y', Hs=(126, 250))
to12 = TO.rolling(250).sum(); g = to12 / to12.shift(250) - 1
s05 = g >= 0.5
rep(s05, g.notna() & ~s05, 'SEFW-05 12m turnover +50% y/y', Hs=(250, 500))
dd = S / S.cummax() - 1; rS = S.pct_change()
cap = (rS <= -0.03) & (TO >= 2 * to50.shift(1)) & (dd <= -0.20)
rep(cap, (dd <= -0.20) & ~cap, 'SEFW-01 capitulation (-3% day, 2x turnover, dd>=20%)', Hs=(20, 60, 250))
Pp('  capitulation dates: ' + ' '.join(str(d.date()) for d in S.index[cap]))
# SEFW-03 F&O vs non-F&O in corrections
fo = set(pd.concat([pd.read_csv(x, usecols=['symbol']) for x in glob.glob('/home/claude/nse_hist/fo/*.csv.gz')]).symbol)
isfo = np.array([s in fo for s in A.columns])
rows = []; pk = S.cummax(); inC = False
for k in range(len(S)):
    if not inC and S.iloc[k] <= pk.iloc[k] * 0.9:
        inC = True; p_date = S.loc[:S.index[k]][S.loc[:S.index[k]] == pk.iloc[k]].index[-1]
    if inC and S.iloc[k] >= pk.iloc[k]:
        seg = S.loc[p_date:S.index[k]]; t_date = seg.idxmin()
        if t_date >= pd.Timestamp('2010-06-01'):
            dr = (A.loc[t_date] / A.loc[p_date] - 1) * 100
            rows.append((p_date.date(), t_date.date(), round((seg.min() / seg.iloc[0] - 1) * 100, 1), round(dr[isfo].median(), 1), round(dr[~isfo].median(), 1)))
        inC = False
T = pd.DataFrame(rows, columns=['peak', 'trough', 'sensex_dd', 'fo_med', 'nonfo_med'])
Pp('\nSEFW-03 corrections (2010+): F&O-ever vs non-F&O median drop\n' + T.to_string(index=False))
Pp(f'  F&O fell less in {(T.fo_med > T.nonfo_med).sum()}/{len(T)}, mean gap {(T.fo_med - T.nonfo_med).mean():+.1f}pp (size effect mixed in)')
open('/home/claude/market-data/study/research/r297_breadth_volume_tops/r297_out.txt', 'w').write('\n'.join(out))
# --- r297b extra: SSS-01 control = same drawdown condition without dull volume; capitulation at 1.5x; era split of LEF-09 narrow breadth
low = S <= hi2y * 0.85
rep(s01, low & ~s01 & pct3y.notna(), 'SSS-01 vs CONTROL (>=15% below 2y high, volume not dull)', Hs=(126, 250))
sv = s01.fillna(False).values; Pp('  SSS-01 episode starts (gap>60d): ' + ' '.join(str(S.index[i].date()) for i in np.flatnonzero(sv) if not sv[max(0, i - 60):i].any()))
cap2 = (rS <= -0.03) & (TO >= 1.5 * to50.shift(1)) & (dd <= -0.15)
rep(cap2, (dd <= -0.15) & ~cap2, 'SEFW-01b (-3% day, 1.5x turnover, dd>=15%)', Hs=(20, 60, 250))
Pp('  dates: ' + ' '.join(str(d.date()) for d in S.index[cap2]))
for a_, b_ in [('2004', '2012'), ('2013', '2020'), ('2021', '2026')]:
    m = weak.copy(); m[:] = False; m.loc[a_:b_] = weak.loc[a_:b_]
    bb = near & ~weak; bm = bb.copy(); bm[:] = False; bm.loc[a_:b_] = bb.loc[a_:b_]
    rep(m, bm, f'  LEF-09 narrow breadth {a_}-{b_}', Hs=(63, 126))
open('/home/claude/market-data/study/research/r297_breadth_volume_tops/r297_out.txt', 'w').write('\n'.join(out))
