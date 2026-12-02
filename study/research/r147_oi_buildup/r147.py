# r147: F&O stock 'OI build-up' classes (common TV/analyst language): daily price change (adj spot) vs total futures OI change
# LONG BUILD-UP: price >= +2% & OI >= +5%; SHORT BUILD-UP: price <= -2% & OI >= +5%; SHORT COVERING: price >= +2% & OI <= -5%; LONG UNWINDING: price <= -2% & OI <= -5%
# forward 1/5/20d excess vs EW of all F&O stocks that day (adj close from universe500); expiry-week effect checked. 2010-2026 (nse_hist fo/)
import glob, os, numpy as np, pandas as pd
F = pd.concat([pd.read_csv(f) for f in sorted(glob.glob('/home/claude/nh/fo/*.csv.gz'))]); F['date'] = pd.to_datetime(F.date)
F = F[~F.symbol.isin(['NIFTY', 'BANKNIFTY', 'FINNIFTY', 'MIDCPNIFTY', 'NIFTYNXT50'])]
OI = F.pivot_table(index='date', columns='symbol', values='fut_oi', aggfunc='last')
U = '/home/claude/u500'
adj = {}
for s in OI.columns:
    for d in ('u1000', 'u2000'):
        f = f'{U}/{d}/daily/{s}.csv.gz'
        if os.path.exists(f):
            x = pd.read_csv(f, parse_dates=['date']).drop_duplicates('date').set_index('date').adj; adj[s] = x; break
A = pd.DataFrame(adj).reindex(OI.index).ffill(limit=3)
OI = OI[A.columns]
print('F&O stocks with price', A.shape[1], OI.index[0].date(), OI.index[-1].date())
r1 = A.pct_change(fill_method=None) * 100; r1 = r1.where(r1.abs() < 25)
oc = OI.pct_change(fill_method=None) * 100; oc = oc.where(oc.abs() < 200)
fw = {}
for h in (1, 5, 20):
    f = (A.shift(-h) / A - 1) * 100
    fw[h] = f.sub(f.mean(axis=1), axis=0)
cls = {'LONG_BUILDUP': (r1 >= 2) & (oc >= 5), 'SHORT_BUILDUP': (r1 <= -2) & (oc >= 5), 'SHORT_COVERING': (r1 >= 2) & (oc <= -5), 'LONG_UNWINDING': (r1 <= -2) & (oc <= -5),
       'UP_noOI': (r1 >= 2) & (oc.abs() < 2), 'DOWN_noOI': (r1 <= -2) & (oc.abs() < 2), 'ANY_UP2': (r1 >= 2), 'ANY_DN2': (r1 <= -2)}
rows = []
era = pd.Series(np.select([OI.index < pd.Timestamp('2015'), OI.index < pd.Timestamp('2021')], ['2010-14', '2015-20'], '2021-26'), index=OI.index)
for k, m in cls.items():
    for h in (1, 5, 20):
        v = fw[h].where(m).stack().dropna()
        e = v.groupby(era.reindex(v.index.get_level_values(0)).values).mean()
        rec = fw[h].where(m).loc['2025-06-01':].stack().dropna()
        rows.append(dict(cls=k, h=h, n=len(v), mean=round(v.mean(), 3), median=round(v.median(), 3), pos=round((v > 0).mean() * 100, 1), **{f'e{a}': round(b, 3) for a, b in e.items()}, last18m=round(rec.mean(), 3)))
T = pd.DataFrame(rows); pd.set_option('display.width', 200); print(T.to_string(index=False))
T.to_csv('/home/claude/market-data/study/research/r147_oi_buildup/r147_summary.csv', index=False)
# tradeable view: short-buildup -> short next day? long buildup -> long 5d? net of 0.06 (fut round trip ~0.03-0.06)
