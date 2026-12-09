# r192w: weekly timeframe of same idea. Week volume >=4x avg of prior 10 weeks, week return -2..-15%, top300 turnover.
# Forward 1/4/12 weeks excess vs equal-weight market of all stocks; non-overlap 4 weeks; chance shuffle.
import sys; sys.path.insert(0, '/home/claude/market-data/study')
import numpy as np, pandas as pd, ni_common as N
P = N.load(); a, v, c = P['a'], P['v'], P['c']
aw = a.resample('W-FRI').last(); vw = v.resample('W-FRI').sum(); tw = (c*v).resample('W-FRI').sum()
rw = aw.pct_change(fill_method=None)*100; rw = rw.where(rw.abs() < 60)
mk = rw.mean(axis=1)
rvw = vw / vw.rolling(10, min_periods=8).mean().shift(1)
big = tw.rolling(12, min_periods=8).mean().rank(axis=1, ascending=False) <= 300
ev = N.thin((big & (rvw >= 4) & (rw <= -2) & (rw >= -15)).fillna(False), 4)
plc = (big & (rvw >= 0.8) & (rvw < 1.5) & (rw <= -2) & (rw >= -15)).fillna(False)
for h in (1, 4, 12):
    fr = (aw.shift(-h)/aw - 1)*100; fm = ((1+mk/100).iloc[::-1].rolling(h).apply(np.prod, raw=True).iloc[::-1].shift(-1)-1)*100
    ex = fr.sub(fm, axis=0)
    for name, e in (('EVENT', ev), ('PLACEBO', plc)):
        for era, s, t in (('ALL','2002','2027'),('2003-12','2003','2012'),('2013-26','2013','2027'),('2023-26','2023','2027')):
            x = ex.where(e).loc[s:t].stack().dropna()
            print(f'{name:8s} h={h:2d}w {era:8s} n={len(x):6d} excess {x.mean():+.2f} med {x.median():+.2f} win {(x>0).mean()*100:.0f}%')
    if h == 4:
        obs = ex.where(ev).stack().dropna().mean(); rng = np.random.default_rng(1); sims=[]
        valid = (big & ex.notna()).values
        for _ in range(200):
            m = np.zeros(ev.shape, bool)
            for j in range(ev.shape[1]):
                k = int(ev.iloc[:, j].sum()); pool = np.flatnonzero(valid[:, j])
                if k and len(pool) >= k: m[rng.choice(pool, k, replace=False), j] = True
            sims.append(np.nanmean(ex.values[m]))
        sims = np.array(sims); print(f'CHANCE 4w: obs {obs:+.2f} shuffle {sims.mean():+.2f} p {(sims<=obs).mean():.3f}')
