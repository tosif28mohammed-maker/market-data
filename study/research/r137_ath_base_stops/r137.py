# r137: r123 AI-5BFF5D aage — narrower stops for monthly 5y+ base ATH breakout (signals from claims/ath_base_breakout.csv, tf=M)
# exits: (A) 2xATR14 stop, 2R target  (B) -10% stop, +20% target  (C) 2xATR stop then trail: exit on close < 50DMA (no target), max 500d
# (D) original breakout-month-low stop with 2R (r123) for reference. Controls: fresh ATH (base_m<=12) same exits. Entry = signal month-end close.
import sys, os, numpy as np, pandas as pd
sys.path.insert(0, '/home/claude/market-data/study')
from ni_common import load, COST
P = load(); A, H, L, C = P['a'], P['h'], P['l'], P['a']
dates = A.index
TR = np.maximum(H - L, np.maximum((H - C.shift()).abs(), (L - C.shift()).abs())); ATR = TR.rolling(14).mean()
M50 = A.rolling(50).mean()
S = pd.read_csv('/home/claude/market-data/study/research/claims/ath_base_breakout.csv', parse_dates=['date'])
S = S[S.tf == 'M'].copy()
S['grp'] = np.where(S.base_m > 60, 'base>60m', np.where(S.base_m <= 12, 'fresh<=12m', 'mid'))
S = S[S.grp != 'mid']
def sim(s, d0, stop, tgt, trail=False, maxd=250):
    i = dates.get_loc(d0); e = A.at[d0, s]
    hh, ll, cc, mm = H[s].values, L[s].values, A[s].values, M50[s].values
    for k in range(i + 1, min(i + 1 + maxd, len(dates))):
        if np.isnan(ll[k]): continue
        if ll[k] <= stop: return (stop / e - 1) * 100 - COST, k - i, 'stop'
        if tgt is not None and hh[k] >= tgt: return (tgt / e - 1) * 100 - COST, k - i, 'tgt'
        if trail and cc[k] < mm[k]: return (cc[k] / e - 1) * 100 - COST, k - i, 'trail'
    k = min(i + maxd, len(dates) - 1)
    while np.isnan(cc[k]) and k > i: k -= 1
    return (cc[k] / e - 1) * 100 - COST, k - i, 'time'
rows = []
for _, r in S.iterrows():
    s, d0 = r.sym, r.date
    if d0 not in dates: continue
    e = A.at[d0, s]; at = ATR.at[d0, s]
    if not (e > 0) or np.isnan(at): continue
    out = dict(grp=r.grp, sym=s, date=d0, atr_pct=at / e * 100)
    for name, stop, tgt, trail, md in [('A_2ATR_2R', e - 2 * at, e + 4 * at, False, 250), ('B_10_20', e * 0.9, e * 1.2, False, 250),
                                      ('C_2ATR_trail50', e - 2 * at, None, True, 500)]:
        p, dd, o = sim(s, d0, stop, tgt, trail, md); out[name] = p; out[name + '_o'] = o; out[name + '_d'] = dd
    rows.append(out)
R = pd.DataFrame(rows)
R['era'] = np.select([R.date < '2013', R.date < '2021'], ['2003-12', '2013-20'], '2021-26')
R.to_csv(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'r137_trades.csv'), index=False)
pd.set_option('display.width', 220)
def summ(x):
    d = {'n': len(x), 'atr%': round(x.atr_pct.median(), 1)}
    for k in ['A_2ATR_2R', 'B_10_20', 'C_2ATR_trail50']:
        v = x[k]; w = v[v > 0]; l = v[v <= 0]
        d[k + ' hit'] = round(((x[k + '_o'] == 'tgt') if k != 'C_2ATR_trail50' else (v > 0)).mean() * 100, 1)
        d[k + ' avg'] = round(v.mean(), 2); d[k + ' W/L'] = f"{w.mean():.1f}/{l.mean():.1f}"
    d['C days'] = round(x['C_2ATR_trail50_d'].mean())
    return pd.Series(d)
print(R.groupby(['grp', 'era']).apply(summ, include_groups=False).to_string())
print(R.groupby('grp').apply(summ, include_groups=False).to_string())
z = R[R.date >= '2023-11-01']; print('Nov23+'); print(z.groupby('grp').apply(summ, include_groups=False).to_string())
