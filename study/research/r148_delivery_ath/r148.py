# r148: AI-36083C StockEdge '5x delivery ATH breakout' + AI-31C2FB (large-cap wait for retest): delivery qty >= 5x its 20d avg on a day the stock closes at a new all-time high (>=2y history), day change >0, deliv qty >= 10k.
# Exits: SL -10%, target +30%, max 250d; also 60/120d excess vs EW. Control: ATH breakout days with delivery ratio < 2x. Large = turnover rank <=100. 2008-26 (nse_hist deliv/).
import sys, glob, os, numpy as np, pandas as pd
sys.path.insert(0, '/home/claude/market-data/study')
from ni_common import load, fwd, COST
P = load(); A, H, L, O = P['a'], P['h'], P['l'], P['o']
TV = (P['c'] * P['v']).rolling(60, min_periods=40).median(); RK = TV.rank(axis=1, ascending=False)
F, mkt = fwd(P, (60, 120))
D = []
for f in sorted(glob.glob('/home/claude/nh/deliv/*.csv.gz')):
    x = pd.read_csv(f, usecols=['date', 'symbol', 'series', 'deliv_qty'])
    x = x[(x.series == 'EQ') & x.symbol.isin(A.columns)]
    D.append(x[['date', 'symbol', 'deliv_qty']])
D = pd.concat(D); D['date'] = pd.to_datetime(D.date)
DQ = D.pivot_table(index='date', columns='symbol', values='deliv_qty', aggfunc='last').reindex(A.index)
ratio = DQ / DQ.shift(1).rolling(20, min_periods=15).mean()
ath = A.cummax().shift(1); hist = A.notna().cumsum()
brk = (A > ath) & (A.shift(1) <= ath.shift(1)) & (hist > 500) & (A.pct_change(fill_method=None) > 0) & (RK <= 1000)
sig5 = brk & (ratio >= 5) & (DQ >= 1e4)
ctl = brk & (ratio < 2)
print('ATH breakouts', int(brk.sum().sum()), 'with 5x delivery', int(sig5.sum().sum()), 'ctl', int(ctl.sum().sum()), 'deliv coverage from', DQ.dropna(how='all').index[0].date())
Hn, Ln, Cn, On = H.values, L.values, A.values, O.values; N = len(A)
def sim(j, i, sl_pct=10, tp_pct=30, maxd=250, retest=False):
    ent = Cn[i, j]; k0 = i + 1
    if retest:  # wait up to 20 days for pullback to breakout level (prior ATH), buy there
        lvl = ath.iat[i, j]; ent = None
        for k in range(i + 1, min(i + 21, N)):
            if Ln[k, j] <= lvl * 1.01: ent = min(On[k, j], lvl * 1.01); k0 = k; break
        if ent is None: return None
    sl, tp = ent * (1 - sl_pct / 100), ent * (1 + tp_pct / 100)
    for k in range(k0, min(k0 + maxd, N)):
        if np.isnan(Ln[k, j]): continue
        if k > k0 - (0 if retest else 1) and On[k, j] <= sl and k != k0: return (On[k, j] / ent - 1) * 100 - COST, 0
        if Ln[k, j] <= sl: return (sl / ent - 1) * 100 - COST, 0
        if Hn[k, j] >= tp: return (tp / ent - 1) * 100 - COST, 1
    k = min(k0 + maxd - 1, N - 1)
    while np.isnan(Cn[k, j]) and k > k0: k -= 1
    return (Cn[k, j] / ent - 1) * 100 - COST, 0
rows = []
for name, m in [('DELIV5x_ATH', sig5), ('ATH_lowdeliv_CTL', ctl)]:
    for i, j in zip(*np.nonzero(m.fillna(False).values[:-1])):
        r = sim(j, i)
        if r is None: continue
        big = RK.iat[i, j] <= 100
        rr = sim(j, i, retest=True) if name == 'DELIV5x_ATH' else None
        rows.append(dict(strat=name, d=A.index[i], s=A.columns[j], big=big, ret=r[0], hit=r[1], x60=F[60][1].iat[i, j], x120=F[120][1].iat[i, j],
                         rt_ret=rr[0] if rr else np.nan, rt_hit=rr[1] if rr else np.nan, rt_filled=rr is not None))
R = pd.DataFrame(rows); R['era'] = np.select([R.d < '2013', R.d < '2021'], ['2008-12', '2013-20'], '2021-26')
pd.set_option('display.width', 200)
def s(x): w = x.ret[x.ret > 0]; l = x.ret[x.ret <= 0]; return pd.Series(dict(n=len(x), hit30=x.hit.mean()*100, avg=x.ret.mean(), W=w.mean(), L=l.mean(), x60=x.x60.mean(), x120=x.x120.mean()))
print(R.groupby(['strat', 'era']).apply(s, include_groups=False).round(2).to_string())
print(R.groupby(['strat', 'big']).apply(s, include_groups=False).round(2).to_string())
z = R[R.d >= '2023-11-01']; print('Nov23+'); print(z.groupby('strat').apply(s, include_groups=False).round(2).to_string())
q = R[R.strat == 'DELIV5x_ATH']
print('AI-31C2FB large caps: immediate vs retest (filled %.0f%%):' % (q[q.big].rt_filled.mean() * 100), q[q.big].ret.mean().round(2), q[q.big & q.rt_filled].rt_ret.mean().round(2), '| small/mid immediate', q[~q.big].ret.mean().round(2), 'retest', q[~q.big & q.rt_filled].rt_ret.mean().round(2))
R.to_csv('/home/claude/market-data/study/research/r148_delivery_ath/r148_trades.csv', index=False)
