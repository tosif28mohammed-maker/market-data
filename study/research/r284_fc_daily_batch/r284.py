"""r284 (16 Dec raat): dost-Claude FC rules batch (test_queue, daily data). Written before results. Shares = u1000+u2000 (liq D out), excess vs EW, cost 0.25, thin 20.
 1 FC-CAC5A9 gap-down open (open <= prev close*0.99) + close in top 20% of range + close > prev close -> buy close; placebo gap-down days closing in bottom 80%.
 2 FC-47D19B N(=3,5) consecutive bars with higher high AND higher low -> buy close; placebo: any up day (r>0) not in streak.
 3 FC-FE5C40 3-day base: range of last 3 days (high-low)/close < 4%, today close > that range high -> buy; stop base low; placebo: close > 3-day high without tight base.
 4 FC-C919EA IPO: stock's first data row after 2006 = listing; first close above listing-day high within 120 sessions (skip if listing day itself > +10% vs listing open? not known -> ignore)
   -> 20/60d; placebo: random day in same 120 sessions.
 5 FC-A99243 200DMA reclaim with higher lows: close crosses above SMA200 and the last two 10-day lows are rising (low10 > low10 10d ago); placebo: 200DMA crosses without HL.
 6 FC-3D9586 Nifty death cross (SMA50 crosses below SMA200): next 20/60/120d return vs all days (data/NIFTY.csv).
 7 FC-19F7D2 India VIX +10% day and close > 17: Nifty next-5-day average |daily move| vs normal and vs VIX>17 days without jump."""
import sys, numpy as np, pandas as pd
sys.path.insert(0, '/home/claude/market-data/study')
from ni_common import load, fwd, evaluate, thin
P = load(); c = P['a']; O, H, L, V = P['o'], P['h'], P['l'], P['v']
F, mkt = fwd(P, hs=(5, 20, 60))
pc = c.shift(1); rngd = H - L; r1 = c.pct_change(fill_method=None)
R = []
gd = O <= pc * 0.99; strong = ((c - L) >= 0.8 * rngd) & (c > pc) & (rngd > 0)
R += evaluate(thin(gd & strong, 20), F, '1_gapdown_strongclose', hs=(5, 20), placebo=thin(gd & ~strong, 20))
hhhl = (H > H.shift(1)) & (L > L.shift(1))
s3 = hhhl & hhhl.shift(1, fill_value=False) & hhhl.shift(2, fill_value=False)
s5 = s3 & hhhl.shift(3, fill_value=False) & hhhl.shift(4, fill_value=False)
plc = thin((r1 > 0) & ~s3, 20)
R += evaluate(thin(s3 & ~s3.shift(1, fill_value=False), 20), F, '2_HHHL_3', hs=(5, 20), placebo=plc)
R += evaluate(thin(s5 & ~s5.shift(1, fill_value=False), 20), F, '2_HHHL_5', hs=(5, 20), placebo=plc)
h3 = H.shift(1).rolling(3).max(); l3 = L.shift(1).rolling(3).min(); tight = (h3 - l3) / c.shift(1) < 0.04
bo = c > h3
R += evaluate(thin(tight & bo, 20), F, '3_tight3d_breakout', hs=(5, 20), placebo=thin(~tight & bo & h3.notna(), 20))
# IPO
raw = P['c']
first = raw.apply(lambda s: s.first_valid_index())
ev4 = pd.DataFrame(False, index=c.index, columns=c.columns); pl4 = ev4.copy(); rng = np.random.default_rng(284)
for s, d0 in first.items():
    if d0 is None or d0 < pd.Timestamp('2006-06-01'): continue
    i0 = c.index.get_loc(d0); lh = H[s].iloc[i0]
    seg = c[s].iloc[i0+1:i0+121]
    hit = seg[seg > lh]
    if len(hit): ev4.loc[hit.index[0], s] = True
    if len(seg) > 5: pl4.loc[seg.index[rng.integers(len(seg))], s] = True
print('IPO events', int(ev4.values.sum()), 'IPO placebo', int(pl4.values.sum()))
R += evaluate(ev4, F, '4_IPO_listinghigh_bo', hs=(20, 60), placebo=pl4)
s200 = c.rolling(200).mean(); cross = (c > s200) & (c.shift(1) <= s200.shift(1))
lo10 = L.rolling(10).min(); hl = lo10 > lo10.shift(10)
R += evaluate(thin(cross & hl, 20), F, '5_200dma_reclaim_HL', hs=(20, 60), placebo=thin(cross & ~hl & s200.notna(), 20))
T = pd.DataFrame(R); pd.set_option('display.width', 250)
cols = ['study', 'h', 'era', 'n', 'excess', 'excess_med', 'raw_net', 'raw_win', 't_dates', 'placebo_excess', 'vs_placebo']
print(T[T.era.isin(['ALL', '2003-12', '2013-20', '2021-26', 'Nov23-now'])][cols].to_string(index=False)); T.to_csv('r284_table.csv', index=False)
# 6 Nifty death cross
n = pd.read_csv('/home/claude/market-data/data/NIFTY.csv', parse_dates=['date']).drop_duplicates('date').set_index('date').sort_index().close
s50, s2 = n.rolling(50).mean(), n.rolling(200).mean(); dc = (s50 < s2) & (s50.shift(1) >= s2.shift(1))
for h in (20, 60, 120):
    f = (n.shift(-h) / n - 1) * 100; e = f[dc].dropna()
    print(f"6 Nifty death cross h{h}: n {len(e)} avg {e.mean():.2f} med {e.median():.2f} up {100*(e>0).mean():.0f}% | all days {f.mean():.2f} up {100*(f>0).mean():.0f}% | dates {[str(x.date()) for x in e.index[-6:]]}")
# 7 VIX jump
vx = pd.read_csv('/home/claude/market-data/data/INDIAVIX.csv', parse_dates=['date']).drop_duplicates('date').set_index('date').close.reindex(n.index)
am = n.pct_change().abs() * 100; nx5 = am.shift(-1).rolling(5).mean().shift(-4)
jump = (vx.pct_change() >= 0.10) & (vx > 17); hi = (vx > 17) & ~jump
print(f"7 VIX +10% & >17: n {int(jump.sum())} next5d avg|move| {nx5[jump].mean():.2f} vs VIX>17 no-jump {nx5[hi].mean():.2f} vs all {nx5.mean():.2f}; next5d Nifty ret {((n.shift(-5)/n-1)*100)[jump].mean():.2f} vs {((n.shift(-5)/n-1)*100)[hi].mean():.2f}")
