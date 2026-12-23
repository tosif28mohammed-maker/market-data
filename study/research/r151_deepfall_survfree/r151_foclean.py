# r390 (23 Dec 2026 deep): yahi jaanch fo_clean.py ke sahi returns se (asli crash rakhe, index/demerger hataye)
# r151: how much survivorship inflates 'buy deep fallers' rules (i162 cyclical <=50% of 3y high, MO-28 bruised blue chip, i102)?
# F&O universe from nse_hist fo/ (482 incl. removed/delisted), futures-close price index (|r|>25% -> 0), monthly signal: price <= 50% of its 3y (756d) high,
# one signal per stock per 6 months; forward 12m return vs EW of all F&O present (stocks that vanish -> last price). Surv-free vs survivors-only.
import glob, os, numpy as np, pandas as pd
F = pd.concat([pd.read_csv(f) for f in sorted(glob.glob('/home/claude/nh/fo/*.csv.gz'))]); F['date'] = pd.to_datetime(F.date)
PX = F.pivot_table(index='date', columns='symbol', values='fut_close', aggfunc='last').sort_index()
PX = PX.drop(columns=[c for c in PX.columns if 'NIFTY' in c or c in ('BANKEX', 'SENSEX')], errors='ignore')
import sys as _s;_s.path.insert(0,'/home/claude/market-data/study/champion');import fo_clean as _fc;_,_FR,_=_fc.load();PX=PX[[c for c in PX.columns if c in _FR.columns]];r=_FR.reindex(index=PX.index,columns=PX.columns).where(PX.notna())  # r389b: fo_clean SAHI returns  # keep NaN for absent symbols (fix 2 Dec 23:40)
idx = (1 + r.fillna(0)).cumprod().where(PX.notna())
hi3 = idx.rolling(756, min_periods=500).max()
surv = set(os.path.basename(f)[:-7] for d in ('u1000', 'u2000') for f in glob.glob(f'/home/claude/u500/{d}/daily/*.csv.gz'))
me = pd.DatetimeIndex(PX.index.to_series().groupby(PX.index.to_period('M')).last().values)
rows = []; last_sig = {}
for i in range(30, len(me) - 12):
    d, d12 = me[i], me[i+12]
    live = PX.loc[d].notna(); cols = live[live].index
    seg = idx.loc[d:d12, cols].ffill().iloc[-1]
    f12 = (seg / idx.loc[d, cols] - 1).dropna()
    gone = idx.loc[d12, cols].isna()
    bench = f12.mean()
    dd = (idx.loc[d, cols] / hi3.loc[d, cols]).dropna()
    for s in dd[dd <= 0.5].index:
        if s in last_sig and (d - last_sig[s]).days < 180: continue
        last_sig[s] = d
        rows.append(dict(d=d, s=s, x12=(f12.get(s, np.nan) - bench) * 100, gone=bool(gone.get(s, False)), surv=s in surv))
    # placebo: all present stocks (random-day equivalent) excess is 0 by construction
R = pd.DataFrame(rows).dropna()
R['era'] = np.select([R.d < '2016', R.d < '2021'], ['2012-15', '2016-20'], '2021-26')
print('signals', len(R), 'of which vanished within 12m', R.gone.sum(), 'not in today universe', (~R.surv).sum())
for lab, x in [('ALL surv-free', R), ('survivors only', R[R.surv]), ('non-survivors', R[~R.surv])]:
    print(f"{lab:16s} n{len(x)} x12 mean {x.x12.mean():+.2f} median {x.x12.median():+.2f} beat {((x.x12>0).mean()*100):.0f}% | " + ' '.join(f"{e}:{g.x12.mean():+.1f}(n{len(g)})" for e, g in x.groupby('era')))
R.to_csv('/home/claude/market-data/study/research/r151_deepfall_survfree/r151_signals_foclean.csv', index=False)
