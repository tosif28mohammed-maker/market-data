"""r287 (16 Dec raat): i331 — is the 'Dec->mid-Jan strong, then weak till budget' pattern (r275: all shares T-60..T-30 +7.1 vs +3.7,
T-30..T-1 -1.2 vs +3.5) caused by the BUDGET or by the CALENDAR? Natural experiment written before results:
 budget date moved from ~28 Feb (2003-2016) to 1 Feb (2017-2026). If budget-driven, the weak window moves with T (late Jan-Feb pre-2017,
 Jan post-2017). If calendar-driven, same calendar dates behave the same in both regimes regardless of T.
Measure (EW all shares, survivor panel, liq D out; also Sensex): return in fixed calendar windows each year:
  W1 1 Dec-15 Jan, W2 16 Jan-31 Jan, W3 1 Feb-27 Feb; vs the same-length average of all other days that year (excess per day x len).
Then budget-relative windows T-60..T-30, T-30..T-1 per regime, vs the same-calendar window in the OTHER regime's years (cross-control)."""
import sys, numpy as np, pandas as pd
sys.path.insert(0, '/home/claude/market-data/study')
from ni_common import load
P = load(); a = P['a']; r = a.pct_change(fill_method=None); r = r.where(r.abs() < 0.5); ew = r.mean(axis=1)
sx = pd.read_csv('/home/claude/market-data/data/global/IN_SENSEX.csv', parse_dates=['date']).drop_duplicates('date').set_index('date').close.sort_index()
sr = sx.pct_change()
FEB = {y: d for y, d in [(2003, '2003-02-28'), (2005, '2005-02-28'), (2006, '2006-02-28'), (2007, '2007-02-28'), (2008, '2008-02-29'), (2010, '2010-02-26'), (2011, '2011-02-28'), (2012, '2012-03-16'),
       (2013, '2013-02-28'), (2015, '2015-02-28'), (2016, '2016-02-29'), (2017, '2017-02-01'), (2018, '2018-02-01'), (2020, '2020-02-01'), (2021, '2021-02-01'), (2022, '2022-02-01'),
       (2023, '2023-02-01'), (2025, '2025-02-01'), (2026, '2026-02-01')]}  # full Feb budgets only (interim/July years excluded)
def win(series, s, e):
    x = series.loc[s:e].dropna(); return (np.prod(1 + x) - 1) * 100, len(x)
rows = []
for y in range(2004, 2027):
    for nm, rs in [('EW', ew), ('SENSEX', sr)]:
        yr = rs.loc[f'{y-1}-11-01':f'{y}-10-31'].dropna(); dm = yr.mean()
        for wn, s, e in [('W1 Dec1-Jan15', f'{y-1}-12-01', f'{y}-01-15'), ('W2 Jan16-31', f'{y}-01-16', f'{y}-01-31'), ('W3 Feb1-27', f'{y}-02-01', f'{y}-02-27')]:
            ret, n = win(rs, s, e); rows.append(dict(y=y, s=nm, w=wn, ex=ret - dm * n * 100, regime='T~28Feb' if y <= 2016 else 'T=1Feb', budget=('feb' if y in FEB else 'interim/july')))
R = pd.DataFrame(rows)
print('Calendar windows: excess vs same-length normal days (%), mean [n years]')
g = R.groupby(['s', 'w', 'regime']).ex.agg(['mean', 'count', lambda x: (x > 0).mean() * 100]).round(2); print(g.to_string())
print('\nOnly interim/July-budget years (no full Feb budget):'); print(R[R.budget != 'feb'].groupby(['s', 'w']).ex.agg(['mean', 'count']).round(2).to_string())
# budget-relative
out = []
for y, d in FEB.items():
    T = ew.index[ew.index.get_indexer([pd.Timestamp(d)], method='bfill')[0]]; i = ew.index.get_loc(T)
    for nm, a_, b_ in [('T-60..T-30', -60, -30), ('T-30..T-1', -30, -1), ('T..T+20', 0, 20)]:
        seg = ew.iloc[i+a_+1:i+b_+1]; yr = ew.loc[f'{y-1}-11-01':f'{y}-10-31']
        out.append(dict(y=y, w=nm, ex=(np.prod(1 + seg) - 1) * 100 - yr.mean() * len(seg) * 100, regime='T~28Feb' if y <= 2016 else 'T=1Feb', start=str(seg.index[0].date())[5:], end=str(seg.index[-1].date())[5:]))
O = pd.DataFrame(out)
print('\nBudget-relative windows (EW shares, excess vs normal days):'); print(O.groupby(['w', 'regime']).agg(mean=('ex', 'mean'), n=('ex', 'count'), up=('ex', lambda x: (x > 0).mean() * 100), start=('start', 'first'), end=('end', 'first')).round(2).to_string())
R.to_csv('r287_calendar.csv', index=False); O.to_csv('r287_budgetrel.csv', index=False)
