# r390 (23 Dec 2026 deep): yahi jaanch fo_clean.py ke sahi returns se (asli crash rakhe, index/demerger hataye)
"""r309: r144 (Mar-end 12m losers decile -> April rebound) survivorship-free on F&O list 2011-26 (near-futures close,
delisted/removed incl.; exit = last price if leaves). Same rule as r144: at each month-end, bottom decile (min 10) of 12m return
among F&O stocks present -> next 1m and 3m excess vs EW of same F&O names, cost 0.25. Compare Mar-end vs Dec-end vs other months."""
import glob, os, numpy as np, pandas as pd
IDX = ['NIFTY','BANKNIFTY','FINNIFTY','MIDCPNIFTY','NIFTYNXT50','NIFTYIT','NIFTYINFRA','NIFTYPSE','NIFTYMID50','NIFTYCPSE','CNXIT','CNXINFRA','CNXPSE','BANKEX','SENSEX']
F = pd.concat([pd.read_csv(f) for f in sorted(glob.glob('/home/claude/nse_hist/fo/*.csv.gz'))]); F['date'] = pd.to_datetime(F.date)
F = F[~F.symbol.isin(IDX)]
PX = F.pivot_table(index='date', columns='symbol', values='fut_close', aggfunc='last').sort_index()
import sys as _s;_s.path.insert(0,'/home/claude/market-data/study/champion');import fo_clean as _fc;_,_FR,_=_fc.load();PX=PX[[c for c in PX.columns if c in _FR.columns]];r=_FR.reindex(index=PX.index,columns=PX.columns).where(PX.notna())  # r389b: fo_clean SAHI returns
c = (1 + r.fillna(0)).cumprod().where(PX.notna()); ffi = c.ffill()
surv = set(os.path.basename(f)[:-7] for d in ('u1000','u2000') for f in glob.glob(f'/home/claude/u500/{d}/daily/*.csv.gz'))
me = pd.DatetimeIndex(c.index.to_series().groupby(c.index.to_period('M')).last().values)
rows = []
for i in range(12, len(me) - 1):
    d = me[i]; live = c.loc[d].dropna().index
    r12 = (c.loc[d, live] / c.loc[me[i-12], live] - 1).dropna()
    if len(r12) < 50: continue
    f = {}
    for k in (1, 3):
        if i + k >= len(me): f[k] = None; continue
        f[k] = (ffi.loc[me[i+k], r12.index] / c.loc[d, r12.index] - 1).clip(-0.95, 3)
    lo = r12.nsmallest(max(10, len(r12) // 10)).index
    row = dict(d=d, m=d.month, n=len(r12), lo1=(f[1][lo].mean() - f[1].mean()) * 100 - 0.25,
               nonsurv=sum(s not in surv for s in lo))
    row['lo3'] = (f[3][lo].mean() - f[3].mean()) * 100 - 0.25 if f[3] is not None else np.nan
    rows.append(row)
R = pd.DataFrame(rows); R['grp'] = np.where(R.m == 3, 'Mar-end', np.where(R.m == 12, 'Dec-end', 'other'))
out = []
def Pp(s): print(s); out.append(s)
Pp(R.groupby('grp')[['lo1', 'lo3', 'nonsurv', 'n']].agg(['mean', 'count']).round(2).to_string())
from scipy import stats
for g in ['Mar-end', 'Dec-end']:
    a = R[R.grp == g].lo1; b = R[R.grp == 'other'].lo1
    Pp(f'{g} vs other: diff {a.mean()-b.mean():+.2f}, p {stats.ttest_ind(a, b, equal_var=False).pvalue:.3f}, hit {(a>0).mean()*100:.0f}%, median {a.median():+.2f}')
Pp('Mar-end years:\n' + R[R.grp == 'Mar-end'][['d', 'n', 'nonsurv', 'lo1', 'lo3']].round(2).to_string(index=False))
Pp('Dec-end years:\n' + R[R.grp == 'Dec-end'][['d', 'lo1', 'lo3']].round(2).to_string(index=False))
a = R[(R.grp == 'Mar-end') & ~R.d.dt.year.isin([2020])].lo1
Pp(f'Mar-end excl 2020: mean {a.mean():+.2f} hit {(a>0).mean()*100:.0f}% n{len(a)}')
R.to_csv(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'r309_monthly_foclean.csv'), index=False)
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'r309_out_foclean.txt'), 'w').write('\n'.join(out))
