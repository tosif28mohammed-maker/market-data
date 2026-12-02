# r142: (1) AI-932F1A 200DMA pullback in quality large caps (top-100 turnover proxy for Nifty 100), (2) AI-2A04B0 unusual-volume gap breakout screener,
# (3) AI-D3F397 out-of-favour sector filter (industry EW, 5y -24..0%, 3y -38..+38%) hold 36m. 2003-26, liquidity D dropped, cost 0.25%.
import sys, os, numpy as np, pandas as pd
sys.path.insert(0, '/home/claude/market-data/study')
from ni_common import load, fwd, COST, REPO
P = load(); O, H, L, A, V, Craw = P['o'], P['h'], P['l'], P['a'], P['v'], P['c']
C = A; dates = A.index; N = len(dates)
TV = (Craw * V).rolling(60, min_periods=40).median(); RK = TV.rank(axis=1, ascending=False)
F, mkt = fwd(P, (5, 20, 60))
M200 = A.rolling(200, min_periods=190).mean()
Hn, Ln, Cn, On = H.values, L.values, C.values, O.values
rng = np.random.default_rng(9); rows = []
def sim(j, i, ent, sl, tp, maxd):
    for k in range(i + 1, min(i + 1 + maxd, N)):
        if np.isnan(Ln[k, j]): continue
        o = On[k, j]
        if o <= sl: return (o / ent - 1) * 100 - COST, 0
        if Ln[k, j] <= sl: return (sl / ent - 1) * 100 - COST, 0
        if Hn[k, j] >= tp: return (max(tp, o) / ent - 1) * 100 - COST, 1
    k = min(i + maxd, N - 1)
    while k > i and np.isnan(Cn[k, j]): k -= 1
    return (Cn[k, j] / ent - 1) * 100 - COST, 0
def add(name, mask, sl_pct, tp_pct, maxd, cap=None):
    ii, jj = np.nonzero(mask.fillna(False).values[:-1])
    if cap and len(ii) > cap:
        s = rng.choice(len(ii), cap, replace=False); ii, jj = ii[s], jj[s]
    for i, j in zip(ii, jj):
        ent = Cn[i, j]
        r, hit = sim(j, i, ent, ent * (1 - sl_pct / 100), ent * (1 + tp_pct / 100), maxd)
        d = dates[i]; s = A.columns[j]
        rows.append((name, d, s, r, hit, F[20][1].iat[i, j], F[60][1].iat[i, j]))
top100 = RK <= 100
upt = (A > M200).rolling(80).sum() >= 60
touch = (L <= M200 * 1.02) & (C >= M200) & upt & top100
first = touch & ~touch.shift(1).rolling(10, min_periods=1).max().fillna(0).astype(bool)
add('DMA200_TOUCH', first, 8, 16, 60)
add('DMA200_CTL', top100 & (A > M200), 8, 16, 60, cap=8000)
VS = V.rolling(20).mean()
vbo = (V > 2 * VS) & (V > V.shift().rolling(5).max()) & (C > H.shift()) & (L > H.shift()) & (Craw > 50) & (V > 1e6) & (RK <= 1000)
add('VOLGAP_BO', vbo, 8, 16, 60)
add('VOLGAP_CTL_gapup_novol', (L > H.shift()) & (C > H.shift()) & (V <= VS) & (RK <= 1000), 8, 16, 60, cap=20000)
add('VOLGAP_CTL_random', (RK <= 1000) & (A > A.rolling(50).mean()), 8, 16, 60, cap=8000)
R = pd.DataFrame(rows, columns=['strat', 'entry', 'sym', 'ret', 'hit', 'x20', 'x60'])
R['era'] = np.select([R.entry < '2013', R.entry < '2021'], ['2003-12', '2013-20'], '2021-26')
pd.set_option('display.width', 200)
def summ(x):
    w = x.ret[x.ret > 0]; l = x.ret[x.ret <= 0]
    return pd.Series(dict(n=len(x), hit16=round(x.hit.mean()*100, 1), avg=round(x.ret.mean(), 2), W=round(w.mean(), 1), L=round(l.mean(), 1), x20=round(x.x20.mean(), 2), x60=round(x.x60.mean(), 2), x60med=round(x.x60.median(), 2)))
print(R.groupby(['strat', 'era']).apply(summ, include_groups=False).to_string())
print('Nov23+'); print(R[R.entry >= '2023-11-01'].groupby('strat').apply(summ, include_groups=False).to_string())
R.to_csv(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'r142_trades.csv.gz'), index=False)
# (3) sector filter
info = pd.read_csv(f'{REPO}/data/fund/info.csv').set_index('symbol')
ind = info.industry.reindex(A.columns)
me = A.resample('ME').last()
out = []
for y in range(2008, 2024):
    d = me.index[me.index.searchsorted(pd.Timestamp(f'{y}-01-01')) - 1]
    j = me.index.get_loc(d)
    if j + 36 >= len(me): break
    r5 = me.iloc[j] / me.iloc[j - 60] - 1; r3 = me.iloc[j] / me.iloc[j - 36] - 1; f36 = (me.iloc[j + 36] / me.iloc[j] - 1).where(lambda x: x.abs() < 30)
    df = pd.DataFrame(dict(ind=ind, r5=r5, r3=r3, f36=f36)).dropna()
    g = df.groupby('ind').agg(n=('f36', 'size'), r5=('r5', 'mean'), r3=('r3', 'mean'), f36=('f36', 'mean'))
    g = g[g.n >= 5]
    pick = g[(g.r5 >= -0.24) & (g.r5 <= 0) & (g.r3 >= -0.38) & (g.r3 <= 0.38)]
    hot = g[(g.r3 + 1) ** (1/3) - 1 > 0.35]
    allm = df.f36.mean()
    out.append(dict(year=y, n_ind=len(g), picked=len(pick), pick_f36=pick.f36.mean() * 100 if len(pick) else np.nan, hot_f36=hot.f36.mean() * 100 if len(hot) else np.nan, all_f36=allm * 100,
                    picks=';'.join(pick.index[:8])))
S = pd.DataFrame(out); print(S.round(1).to_string())
print('mean pick-all %.1f (n yrs with picks %d), hot-all %.1f' % ((S.pick_f36 - S.all_f36).mean(), S.pick_f36.notna().sum(), (S.hot_f36 - S.all_f36).mean()))
S.to_csv(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'r142_sector.csv'), index=False)
