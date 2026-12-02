# r144: AI-F9E7EF year-end tax-loss selling window — India: FY ends 31 Mar (STCG/LTCG set-off), calendar Dec (FPI/foreign books).
# At last trading day of Mar and of Dec (and control: every other month-end), bottom-decile (and bottom-30) 12m losers in top-500 liquid -> next 1m / 3m excess vs EW top-500. Cost 0.25%.
import sys, numpy as np, pandas as pd
sys.path.insert(0, '/home/claude/market-data/study')
from ni_common import load
P = load(); A = P['a'].ffill(limit=5)
tov = (P['c'] * P['v']).rolling(126, min_periods=100).median()
me = pd.DatetimeIndex(A.index.to_series().groupby(A.index.to_period('M')).last().values)
rows = []
for i in range(12, len(me) - 3):
    d = me[i]; t = tov.loc[d].dropna(); u = [s for s in t[t > 0].nlargest(500).index if not np.isnan(A.loc[d, s])]
    r12 = (A.loc[d, u] / A.loc[me[i-12], u] - 1).dropna()
    f1 = (A.loc[me[i+1], u] / A.loc[d, u] - 1).clip(-0.9, 3); f3 = (A.loc[me[i+3], u] / A.loc[d, u] - 1).clip(-0.9, 3)
    lo = r12.nsmallest(max(10, len(r12) // 10)).index; lo30 = r12.nsmallest(30).index; hi = r12.nlargest(max(10, len(r12) // 10)).index
    rows.append(dict(d=d, m=d.month, lo1=(f1[lo].mean() - f1.mean()) * 100 - 0.25, lo3=(f3[lo].mean() - f3.mean()) * 100 - 0.25,
                     lo30_1=(f1[lo30].mean() - f1.mean()) * 100 - 0.25, hi1=(f1[hi].mean() - f1.mean()) * 100 - 0.25))
R = pd.DataFrame(rows); R['grp'] = np.where(R.m == 3, 'Mar-end', np.where(R.m == 12, 'Dec-end', 'other'))
R['era'] = np.select([R.d < '2013', R.d < '2021'], ['2003-12', '2013-20'], '2021-26')
pd.set_option('display.width', 200)
print(R.groupby('grp')[['lo1', 'lo30_1', 'lo3', 'hi1']].agg(['mean', 'count']).round(2).to_string())
print(R.groupby(['grp', 'era'])[['lo1', 'lo3']].mean().round(2).unstack().to_string())
print('Mar-end years:'); print(R[R.grp == 'Mar-end'][['d', 'lo1', 'lo3']].round(2).to_string(index=False))
print('Dec-end years:'); print(R[R.grp == 'Dec-end'][['d', 'lo1', 'lo3']].round(2).to_string(index=False))
from scipy import stats
for g in ['Mar-end', 'Dec-end']:
    a = R[R.grp == g].lo1; b = R[R.grp == 'other'].lo1
    print(g, 'vs other: diff %.2f, p %.3f, hit %.0f%%' % (a.mean() - b.mean(), stats.ttest_ind(a, b, equal_var=False).pvalue, (a > 0).mean() * 100))
R.to_csv('/home/claude/market-data/study/research/r144_tax_loss/r144_monthly.csv', index=False)
