"""r313 (17 Dec raat): P32 dost-Claude - 93 bonus/split announcement dates 2023-26 (Nifty500). Day0 = board meeting date;
filed_after_close=yes -> day0 agla trading din. Excess vs EW market (ni_common panel, adj close).
Windows: jump (close d-1 -> close d0), drift d0 close -> ex-date close (tradable after ann), ex close -> +20d (r295 guardrail check),
d0 -> +5/+20. t over events. Survivor panel (aaj ke Nifty500) -> caveat."""
import sys, os; sys.path.insert(0, '/home/claude/market-data/study')
import numpy as np, pandas as pd
from ni_common import load
P = load(); A = P['a']; r = A.pct_change(fill_method=None); r = r.where(r.abs() < 0.5); m = r.mean(axis=1)
lr = np.log1p(r.fillna(0)).cumsum(); lm = np.log1p(m.fillna(0)).cumsum(); idx = A.index
q = pd.read_csv('/home/claude/market-data/data/corp_actions/bonus_split_ann_2023_26.csv')
q['d0'] = pd.to_datetime(q.board_meeting_date, errors='coerce'); q['ex'] = pd.to_datetime(q.ex_date, errors='coerce')
def ex_ret(s, i0, i1):
    if i0 < 0 or i1 >= len(idx) or i1 <= i0: return np.nan
    a, b = lr[s].iloc[i0], lr[s].iloc[i1]
    if np.isnan(A[s].iloc[i0]) or np.isnan(A[s].iloc[i1]): return np.nan
    return (np.expm1(b - a) - np.expm1(lm.iloc[i1] - lm.iloc[i0])) * 100
rows = []
for _, e in q.iterrows():
    s = e.symbol
    if s not in A.columns or pd.isna(e.d0): continue
    i = np.searchsorted(idx.values, e.d0.to_datetime64())
    if str(e.filed_after_close).startswith('yes') and i < len(idx) and idx[i] == e.d0: i += 1
    j = np.searchsorted(idx.values, e.ex.to_datetime64()) if pd.notna(e.ex) else -1
    rows.append(dict(symbol=s, action=e.action, d0=idx[i].date() if i < len(idx) else None, after_close=str(e.filed_after_close)[:3],
        pre20=ex_ret(s, i - 21, i - 1), jump=ex_ret(s, i - 1, i), d0_5=ex_ret(s, i, i + 5), d0_20=ex_ret(s, i, i + 20),
        d0_to_ex=ex_ret(s, i, j - 1) if j > i + 1 else np.nan, days_to_ex=j - i if j > 0 else np.nan, ex_20=ex_ret(s, j - 1, j + 19) if j > 0 else np.nan))
R = pd.DataFrame(rows); R.to_csv(os.path.join(os.path.dirname(__file__), 'r313_events.csv'), index=False)
print('events in panel', len(R), 'of', len(q))
def st(x):
    x = x.dropna(); return f"n {len(x)} mean {x.mean():+.2f} med {x.median():+.2f} win {(x>0).mean()*100:.0f}% t {x.mean()/(x.std()/np.sqrt(len(x))):+.2f}" if len(x) > 3 else f'n {len(x)}'
for g, G in [('ALL', R)] + list(R.groupby('action')) + list(R.groupby('after_close')):
    print(f'\n## {g}')
    for c in ['pre20', 'jump', 'd0_5', 'd0_20', 'd0_to_ex', 'ex_20']: print(f'{c:9s}', st(G[c]))
print('\nmedian days ann->ex', R.days_to_ex.median())
