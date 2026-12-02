# r160: dost-Claude P12 research-paper factors on survivorship-free F&O panel (2010-26, futures close, no dividends):
# monthly quintiles (top/bottom 20%) of: MOM12-1, 52wH proximity, low-vol (250d), 1m reversal, MAX (max daily ret last 21d), 6m momentum; next-month EW return; Q5-Q1 spread, t-stat, eras
import glob, numpy as np, pandas as pd
F = pd.concat([pd.read_csv(f) for f in sorted(glob.glob('/home/claude/nh/fo/*.csv.gz'))]); F['date'] = pd.to_datetime(F.date)
PX = F.pivot_table(index='date', columns='symbol', values='fut_close', aggfunc='last').sort_index()
PX = PX.drop(columns=[c for c in PX.columns if 'NIFTY' in c], errors='ignore')
r = PX.pct_change(fill_method=None); r = r.where((r.abs() <= 0.25) | r.isna(), 0.0)
I = (1 + r.fillna(0)).cumprod().where(PX.notna())
me = pd.DatetimeIndex(PX.index.to_series().groupby(PX.index.to_period('M')).last().values)
fac = {
 'MOM12-1': lambda d, i: I.loc[me[i-1]] / I.loc[me[i-12]] - 1,
 'MOM6': lambda d, i: I.loc[d] / I.loc[me[i-6]] - 1,
 '52wH': lambda d, i: I.loc[d] / I.loc[:d].iloc[-250:].max(),
 'LOWVOL(-vol)': lambda d, i: -r.loc[:d].iloc[-250:].std(),
 'REV1m(-ret1m)': lambda d, i: -(I.loc[d] / I.loc[me[i-1]] - 1),
 'MAX(-max21)': lambda d, i: -r.loc[:d].iloc[-21:].max(),
}
rows = []
for i in range(12, len(me) - 1):
    d, d2 = me[i], me[i+1]
    live = PX.loc[d].notna(); cols = live[live].index
    seg = I.loc[d:d2, cols].ffill().iloc[-1]; fr = (seg / I.loc[d, cols] - 1).dropna()
    for k, f in fac.items():
        s = f(d, i).reindex(fr.index).dropna()
        if len(s) < 50: continue
        q = s.rank(pct=True)
        rows.append(dict(d=d, f=k, top=fr[q.index[q >= 0.8]].mean() * 100, bot=fr[q.index[q <= 0.2]].mean() * 100, all=fr[s.index].mean() * 100))
R = pd.DataFrame(rows); R['spr'] = R.top - R.bot; R['top_x'] = R.top - R['all']
R['era'] = np.select([R.d < '2016', R.d < '2021'], ['2011-15', '2016-20'], '2021-26')
for k, x in R.groupby('f'):
    t = x.spr.mean() / x.spr.std() * np.sqrt(len(x))
    print(f"{k:14s} n{len(x)} Q5-Q1 {x.spr.mean():+.2f}%/m (t {t:+.2f}) top-all {x.top_x.mean():+.2f}%/m | eras spread " + ' '.join(f"{e}:{g.spr.mean():+.2f}" for e, g in x.groupby('era')) + f" | last24m {x.spr.iloc[-24:].mean():+.2f}")
R.to_csv('/home/claude/market-data/study/research/r160_factors_survfree/r160_monthly.csv', index=False)
