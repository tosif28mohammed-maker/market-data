# r192 (i234 jugaad): "big holder exit / block sell" proxy.
# RULE (written before results): large/mid cap (top 300 by 60d avg turnover that day), liquidity D out,
# rel volume >= 5x 30d avg, day change between -10% and -1% -> buy at event close (bounce) or wait;
# hold 5/20/60d, excess vs equal-weight market, non-overlap 20d per stock, cost 0.25%.
# Placebo: same cap set + same chg range, rel vol 1-2x. Scenarios: market day, 200DMA, drop size,
# next-day reaction (enter day+1 close). Chance: shuffle event dates within stock (200 reps).
import sys; sys.path.insert(0, '/home/claude/market-data/study')
import numpy as np, pandas as pd, ni_common as N
pd.set_option('display.width', 250)
P = N.load(); F, mkt = N.fwd(P, hs=(1, 5, 20, 60))
c, v, a = P['c'], P['v'], P['a']
ret = a.pct_change(fill_method=None) * 100
ret = ret.where(ret.abs() < 40)
v30 = v.rolling(30, min_periods=25).mean().shift(1)
rv = v / v30
to60 = (c * v).rolling(60, min_periods=40).mean()
rank = to60.rank(axis=1, ascending=False)
big = rank <= 300
dma200 = a.rolling(200, min_periods=180).mean()
mret = mkt * 100
base = big & (ret <= -1) & (ret >= -10)
ev = N.thin((base & (rv >= 5)).fillna(False), 20)
plc = N.thin((base & (rv >= 1) & (rv < 2)).fillna(False), 20)
def summ(e, name, hs=(5, 20, 60)):
    rows = N.evaluate(e, F, name, hs=hs)
    return pd.DataFrame(rows)
out = []
out.append(summ(ev, 'EVENT rv>=5 drop1-10 top300'))
out.append(summ(plc, 'PLACEBO rv1-2 drop1-10 top300'))
mk = pd.DataFrame(np.repeat(mret.values[:, None], ev.shape[1], 1), index=ev.index, columns=ev.columns)
sc = {
 'mkt day down<-0.5': ev & (mk < -0.5), 'mkt day flat': ev & (mk.abs() <= 0.5), 'mkt day up>0.5': ev & (mk > 0.5),
 'above 200DMA': ev & (a > dma200), 'below 200DMA': ev & (a <= dma200),
 'drop 1-3%': ev & (ret > -3), 'drop 3-6%': ev & (ret <= -3) & (ret > -6), 'drop 6-10%': ev & (ret <= -6),
 'rv>=10': ev & (rv >= 10), 'stock-specific (drop>=3 & mkt flat/up)': ev & (ret <= -3) & (mk > -0.5),
}
for k, e in sc.items(): out.append(summ(e, k))
# next-day reaction: enter at day+1 close; forward from day+1
nxt = ret.shift(-1)
for k, cond in {'D+1 green(>+0.5) then buy': nxt > 0.5, 'D+1 red(<-0.5) then buy': nxt < -0.5}.items():
    e2 = (ev & cond).shift(1).fillna(False).astype(bool)
    out.append(summ(e2, k))
R = pd.concat(out)
R.to_csv('r192_table.csv', index=False)
show = R[R.era.isin(['ALL', '2003-12', '2013-20', '2021-26', 'Nov23-now'])]
print(show[['study', 'h', 'era', 'n', 'excess', 'excess_med', 'win_vs_mkt', 'raw_net', 'raw_win', 't_dates']].to_string(index=False))
# chance: shuffle event days within each stock (same count), 20d excess
ex20 = F[20][1]
obs = ex20.where(ev).stack().dropna().mean()
rng = np.random.default_rng(0); sims = []
valid = big & ex20.notna()
for _ in range(200):
    m = np.zeros(ev.shape, bool); vv = valid.values
    for j in range(ev.shape[1]):
        k = int(ev.iloc[:, j].sum())
        if k == 0: continue
        pool = np.flatnonzero(vv[:, j])
        if len(pool) >= k: m[rng.choice(pool, k, replace=False), j] = True
    sims.append(ex20.values[m].mean())
sims = np.array(sims)
print(f'CHANCE 20d: obs {obs:+.2f}  shuffle mean {sims.mean():+.2f}  p(sim<=obs) {(sims<=obs).mean():.3f}')
print('MFE/MAE20 event:', N.mfe_mae(P, ev), ' placebo:', N.mfe_mae(P, plc))
# recent windows
last = ex20.dropna(how='all').index.max()
for mth in (2, 4, 6, 12):
    s = ev.loc[last - pd.DateOffset(months=mth):last]
    x = ex20.where(s).stack().dropna()
    print(f'last {mth}m: n={len(x)} 20d excess {x.mean():+.2f} med {x.median():+.2f} win {(x>0).mean()*100:.0f}%')
# latest events (for watch)
le = ev.loc[ev.index[-10]:].stack(); le = le[le]
print('latest events:', [(d.date().isoformat(), s, round(ret.loc[d, s], 1), round(rv.loc[d, s], 1)) for d, s in le.index][:30])
