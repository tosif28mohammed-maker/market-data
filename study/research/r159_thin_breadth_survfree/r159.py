# r159: i116 (r073) survivorship-free: Nifty within 3% of its 52w high but >=60% of F&O stocks are >=15% below their own 52w high (thin rally) -> Nifty 60/120d
import glob, numpy as np, pandas as pd
F = pd.concat([pd.read_csv(f) for f in sorted(glob.glob('/home/claude/nh/fo/*.csv.gz'))]); F['date'] = pd.to_datetime(F.date)
PX = F.pivot_table(index='date', columns='symbol', values='fut_close', aggfunc='last').sort_index()
PX = PX.drop(columns=[c for c in PX.columns if 'NIFTY' in c], errors='ignore')
r = PX.pct_change(fill_method=None); r = r.where((r.abs() <= 0.25) | r.isna(), 0.0)
I = (1 + r.fillna(0)).cumprod().where(PX.notna())
h52 = I.rolling(250, min_periods=200).max()
below = ((I / h52) <= 0.85).astype(float).where(h52.notna())
share = (below.sum(axis=1) / below.notna().sum(axis=1).replace(0, np.nan) * 100)
nf = pd.read_csv('/home/claude/market-data/data/NIFTY.csv', parse_dates=['date']).set_index('date').close.reindex(I.index).ffill()
near = nf >= 0.97 * nf.rolling(250).max()
f60 = (nf.shift(-60) / nf - 1) * 100; f120 = (nf.shift(-120) / nf - 1) * 100
X = pd.DataFrame({'share': share, 'near': near, 'f60': f60, 'f120': f120}).dropna()
X = X[X.index >= '2011-01-01']
for lab, m in [('near & share>=60', X.near & (X.share >= 60)), ('near & share>=50', X.near & (X.share >= 50)), ('near & share<40', X.near & (X.share < 40)), ('near all', X.near), ('all days', X.share.notna())]:
    x = X[m]
    ep = (x.index.to_series().diff().dt.days > 30).sum() + (1 if len(x) else 0)
    print(f"{lab:18s} days {len(x):4d} episodes~{ep:2d} f60 {x.f60.mean():+.2f} (up {((x.f60>0).mean()*100):.0f}%) f120 {x.f120.mean():+.2f} | years {sorted(set(x.index.year))[:14]}")
print('latest share', round(share.iloc[-1], 1), 'near', bool(near.iloc[-1]), share.index[-1].date())
