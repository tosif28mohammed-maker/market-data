"""r195 (9 Dec 2026 night): auto_test PASS AI-8C6A46 'close > 52-week high (prev 260d) -> 10 din long' ki gehri jaanch.
Badlaav: entry close vs next_open; circuit-din (close~high) hatao; sirf liquidity A/B; u1000 vs u2000; era; hold 5/10/20/60;
lookback 120/260; edge = same din sab shares (A/B) se; non-overlap; cost 0.25%. Robot: ROBOT."""
import os, sys, numpy as np, pandas as pd, warnings
warnings.filterwarnings('ignore')
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
sys.path.insert(0, os.path.join(ROOT, 'scripts')); sys.path.insert(0, os.path.join(ROOT, 'study'))
import auto_tester as at, ni_common as c
D = at.data('STOCKS'); ns = at.namespace(D)
liq = pd.read_csv(os.path.join(ROOT, 'study/results/liq_all.csv'))
AB = set(liq.loc[liq.liquidity.astype(str).str[0].isin(['A', 'B']), 'symbol'])
U1 = {os.path.basename(f)[:-7] for f in __import__('glob').glob(os.environ.get('U500', '/home/claude/u500') + '/u1000/daily/*.csv.gz')}
C, H = D['c'], D['h']
def run(lb, hold, at_, cols, start, end, nocirc=True):
    sp = dict(target='STOCKS', side='long', entry=f'(close > hh({lb}))', entry_at=at_, hold_days=hold, exit='', stop_pct=None, target_pct=None)
    S = at.ev(sp['entry'], ns, C)
    if nocirc: S = S & ~(C >= H * 0.998)
    R, _ = at.simulate(D, ns, sp)
    R = pd.DataFrame(R, index=C.index, columns=C.columns)[cols].loc[start:end]
    S = S[cols].loc[start:end] & R.notna()
    allm = R.mean(axis=1)
    take, last = [], -10**9
    for i, d in enumerate(S.index):
        if S.iloc[i].any() and i >= last + hold: take.append(d); last = i
    if len(take) < 15: return dict(n=len(take))
    val = pd.Series({d: R.loc[d][S.loc[d]].mean() for d in take}); diff = val - allm[take]
    t = diff.mean() / (diff.std(ddof=1) / np.sqrt(len(diff)))
    return dict(n=len(take), sig=int(S.values.sum()), net=round(val.mean() - 0.25, 2), edge=round(diff.mean(), 2), med=round(diff.median(), 2), t=round(t, 2))
rows = []
ab = [s for s in C.columns if s in AB]; ab1 = [s for s in ab if s in U1]; rest = [s for s in C.columns if s not in AB]
for name, cols in (('AB', ab), ('AB_u1000', ab1), ('not_AB', rest), ('all', list(C.columns))):
    for era, a, b in [('all', '2003', '2026'), ('2003-12', '2003', '2012'), ('2013-20', '2013', '2020'), ('2021-26', '2021', '2026')]:
        for lb in (120, 260):
            for hold in (5, 10, 20, 60):
                for at_ in ('close', 'next_open'):
                    if name != 'AB' and (lb != 260 or at_ != 'next_open'): continue
                    r = run(lb, hold, at_, cols, a, b); r.update(group=name, era=era, lb=lb, hold=hold, entry_at=at_); rows.append(r)
                    print(r, flush=True)
pd.DataFrame(rows).to_csv(os.path.join(HERE, 'r195_summary.csv'), index=False)
