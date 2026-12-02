# r129b: verify overnight/intraday "tug of war" on real intraday data (h1 bars, Nov23-Nov26), and test tradeable form:
# each day: rank liquid stocks by trailing-L overnight return (sum log open/prevclose); SHORT top-30 open->close (MIS), LONG bottom-30 open->close
# cost 0.06% per intraday round trip. Also BTST long top-30 close->next open (delivery cost 0.25%)
import glob, os, numpy as np, pandas as pd
H = '/home/claude/ih/intra/h1'
O, C, TV = {}, {}, {}
for f in glob.glob(f'{H}/*.csv.gz'):
    s = os.path.basename(f)[:-7]
    try:
        d = pd.read_csv(f, parse_dates=['time'])
    except Exception: continue
    if len(d) < 300: continue
    d['day'] = d.time.dt.normalize()
    g = d.groupby('day')
    O[s] = g.open.first(); C[s] = g.close.last(); TV[s] = (d.close * d.volume).groupby(d.day).sum()
O, C, TV = pd.DataFrame(O).sort_index(), pd.DataFrame(C).sort_index(), pd.DataFrame(TV).sort_index()
print('stocks', O.shape, O.index[0].date(), O.index[-1].date())
ovn = (O / C.shift(1) - 1).where(lambda x: x.abs() < 0.2)
intr = (C / O - 1).where(lambda x: x.abs() < 0.2)
# split/bonus guard: drop |ovn|>20% already
liq = TV.rolling(60, min_periods=40).median().shift(1)
res = []
for L in (21, 63, 126):
    sc = np.log1p(ovn.fillna(0)).rolling(L, min_periods=int(L*0.8)).sum().shift(1)   # known before today's open
    for i, d in enumerate(O.index):
        if i < L + 5: continue
        l = liq.loc[d].dropna(); u = l[l >= 2e8].index        # >= Rs20 cr/day median turnover (liquid A/B)
        s = sc.loc[d, u].dropna(); s = s[intr.loc[d, s.index].notna()]
        if len(s) < 150: continue
        top = s.nlargest(30).index; bot = s.nsmallest(30).index
        res.append(dict(L=L, d=d, n=len(s), top_intr=intr.loc[d, top].mean()*100, bot_intr=intr.loc[d, bot].mean()*100, all_intr=intr.loc[d, s.index].mean()*100,
                        top_ovn_next=ovn.shift(-1).loc[d, top].mean()*100 if i+1 < len(O) else np.nan, all_ovn_next=ovn.shift(-1).loc[d, s.index].mean()*100 if i+1 < len(O) else np.nan,
                        top_ovn_today=ovn.loc[d, top].mean()*100, all_ovn_today=ovn.loc[d, s.index].mean()*100))
R = pd.DataFrame(res)
R['short_top_net'] = -R.top_intr - 0.06
R['long_bot_net'] = R.bot_intr - 0.06
R['btst_top_net'] = R.top_ovn_next - 0.25
R['yr'] = R.d.dt.year
pd.set_option('display.width', 220)
for L, g in R.groupby('L'):
    print(f'\n=== L={L} days n_days={len(g)}')
    t = g.groupby('yr')[['top_intr', 'all_intr', 'bot_intr', 'top_ovn_today', 'all_ovn_today', 'top_ovn_next', 'short_top_net', 'long_bot_net', 'btst_top_net']].mean().round(3)
    t.loc['ALL'] = g[t.columns].mean().round(3)
    t.loc['last6m'] = g[g.d >= g.d.max() - pd.Timedelta(days=182)][t.columns].mean().round(3)
    t.loc['last2m'] = g[g.d >= g.d.max() - pd.Timedelta(days=61)][t.columns].mean().round(3)
    print(t.to_string())
    x = g.short_top_net; print('short_top_net t-stat %.2f, win days %.0f%%' % (x.mean() / x.std() * np.sqrt(len(x)), (x > 0).mean()*100))
    x = -g.top_intr + g.all_intr; print('top intraday vs all (excess) mean %.3f t %.2f' % (-x.mean(), x.mean() / x.std() * np.sqrt(len(x))))
R.to_csv(os.path.join(os.path.dirname(__file__), 'r129b_daily.csv'), index=False)
