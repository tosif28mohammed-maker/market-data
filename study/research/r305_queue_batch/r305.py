"""r305: test_queue batch (daily data), survivor panel 2003-26 (liq D dropped) unless noted. Rules written before run:
A AI-22E2E8 IPO back to issue price: mainboard IPO (NSE past issues, issue price known), within first 250 sessions, first close <= 1.05*issue after listing-day close > issue -> fwd 20/60 excess; placebo = same IPOs' other first-year days.
A2 AI-974EC3 IPO first-year drawdown: first day close is 30-50% below post-listing max close (first 250 sessions) -> fwd 20/60; placebo same.
B AI-0790BE: volume >=10x 50d avg AND close = new 250d closing high -> fwd 20/60 vs 52wH close with volume <2x.
C FC-F7F430/AI-35AEED: day +5%..+20% on >=7x 50d volume -> fwd 5/20/60 vs +5% days on <2x volume.
D AI-74DAA3: week-end close >7.5% above rising 40w MA for 5 consecutive weeks (first such week) -> fwd 20/60 vs >200DMA week-ends otherwise.
E AI-00FD8B/66A9F0: weekly range narrowest of 13 weeks, next week closes above that week's high -> fwd 20/60 vs other weeks closing above prior week high.
F AI-B2B500/515025: 52w closing-high breakout with last-5d delivery qty > 1.0x its 50d avg (vs below) -> fwd 20/60.
G AI-9F63AF: Nifty >8% above 40w(200d) MA AND <40% panel stocks >200DMA AND VIX>17 -> Nifty fwd 20/60 vs Nifty >8% above MA otherwise.
H AI-16B596: Nifty 20d return state Bull(>=5)/Bear(<=-5)/Side -> next 20d Nifty by state (info)."""
import sys, json, glob, os, numpy as np, pandas as pd
sys.path.insert(0, '/home/claude/market-data/study')
from ni_common import load, fwd, evaluate, thin
R = '/home/claude/market-data'
P = load(); a = P['a']; c = P['c']; v = P['v']; h_ = P['h']; l_ = P['l']
F, mkt = fwd(P, hs=(5, 20, 60))
out = []
def Pp(s): print(s); out.append(s)
def show(rows, label):
    T = pd.DataFrame(rows); T = T[T.era.isin(['ALL', '2003-12', '2013-20', '2021-26'])]
    cols = [x for x in ['h', 'era', 'n', 'excess', 'excess_med', 'raw_net', 'raw_win', 't_dates', 'placebo_excess', 'vs_placebo'] if x in T]
    Pp(f'\n### {label}\n' + T[cols].to_string(index=False))
# A: IPO
L = json.load(open(sorted(glob.glob(f'{R}/data/ipo/raw/*_past.json'))[-1]))
I = pd.DataFrame(L); I['ld'] = pd.to_datetime(I.listingDate, format='%d-%b-%Y', errors='coerce')
I['ip'] = pd.to_numeric(I.issuePrice, errors='coerce')
I = I[I.ld.notna() & I.ip.notna() & (I.securityType == 'Equity')]
I = I[~I.symbol.str.endswith('-SM', na=False)]
evA = pd.DataFrame(False, index=a.index, columns=a.columns); evA2 = evA.copy(); plA = evA.copy()
nA = 0
for _, r in I.iterrows():
    s = r.symbol
    if s not in c.columns: continue
    cc = c[s].loc[r.ld - pd.Timedelta(days=3):].dropna()
    if len(cc) < 30 or abs((cc.index[0] - r.ld).days) > 5: continue
    nA += 1; fy = cc.iloc[:250]
    plA.loc[fy.index[5:], s] = True
    if fy.iloc[0] > r.ip:
        hit = fy[(fy <= 1.05 * r.ip)]
        hit = hit[hit.index > fy.index[0]]
        if len(hit): evA.loc[hit.index[0], s] = True
    dd = fy / fy.cummax() - 1
    hh = dd[(dd <= -0.30) & (dd >= -0.50)]
    if len(hh): evA2.loc[hh.index[0], s] = True
Pp(f'IPO mainboard with issue price in panel: {nA} (of {len(I)}); back-to-issue events {int(evA.sum().sum())}, 30-50% dd events {int(evA2.sum().sum())}')
show(evaluate(evA, F, 'A', hs=(20, 60), placebo=plA), 'A AI-22E2E8 IPO falls back to issue price (first year) vs same IPOs other first-year days')
show(evaluate(evA2, F, 'A2', hs=(20, 60), placebo=plA), 'A2 AI-974EC3 IPO first-year drawdown 30-50% vs same IPOs other days')
# B, C volume
va = v.rolling(50).mean().shift(1); hi250 = a >= a.rolling(250, min_periods=200).max()
r1 = a.pct_change(fill_method=None)
show(evaluate(thin(hi250 & (v >= 10 * va), 20), F, 'B', hs=(20, 60), placebo=hi250 & (v < 2 * va)), 'B AI-0790BE 52wH close on >=10x volume vs 52wH on <2x')
show(evaluate(thin((r1 >= .05) & (r1 < .2) & (v >= 7 * va), 20), F, 'C', hs=(5, 20, 60), placebo=(r1 >= .05) & (r1 < .2) & (v < 2 * va)), 'C FC-F7F430 +5% day on >=7x volume vs +5% on <2x')
# D, E weekly
wk = pd.Series(a.index.to_period('W'), index=a.index); we = (wk != wk.shift(-1)).values
W = a[we]; ma40 = W.rolling(40).mean(); cond = (W > 1.075 * ma40) & (ma40 > ma40.shift(1))
run5 = cond.rolling(5).sum() == 5; first = run5 & ~run5.shift(1, fill_value=False)
evD = pd.DataFrame(False, index=a.index, columns=a.columns); evD.loc[W.index] = first.values
plD = pd.DataFrame(False, index=a.index, columns=a.columns); plD.loc[W.index] = ((W > W.rolling(40).mean()) & ~run5).values
show(evaluate(evD, F, 'D', hs=(20, 60), placebo=plD), 'D AI-74DAA3 5 weeks >7.5% above rising 40wMA (first week) vs above 40wMA otherwise')
Hw = h_.groupby(wk.values).max(); Lw = l_.groupby(wk.values).min(); Hw.index = W.index; Lw.index = W.index
rng = (Hw - Lw) / W; nr13 = rng <= rng.rolling(13).min()
bo = W > Hw.shift(1)
evE = pd.DataFrame(False, index=a.index, columns=a.columns); evE.loc[W.index] = (bo & nr13.shift(1, fill_value=False)).values
plE = pd.DataFrame(False, index=a.index, columns=a.columns); plE.loc[W.index] = (bo & ~nr13.shift(1, fill_value=False)).values
show(evaluate(evE, F, 'E', hs=(20, 60), placebo=plE), 'E AI-00FD8B NR13-week then weekly close above its high vs other weekly breakouts')
# F delivery
D = pd.concat([pd.read_csv(f, usecols=['date', 'symbol', 'series', 'deliv_qty']) for f in sorted(glob.glob('/home/claude/nse_hist/deliv/*.csv.gz'))])
D = D[D.series == 'EQ']; D['date'] = pd.to_datetime(D.date)
DQ = D.pivot_table(index='date', columns='symbol', values='deliv_qty', aggfunc='last').reindex(index=a.index, columns=a.columns)
d5 = DQ.rolling(5, min_periods=4).mean(); d50 = DQ.rolling(50, min_periods=40).mean().shift(5)
Pp(f'\ndelivery coverage from {DQ.dropna(how="all").index[0].date()}')
bo52 = hi250 & ~hi250.shift(1, fill_value=False)
show(evaluate(thin(bo52 & (d5 > d50), 20), F, 'F', hs=(20, 60), placebo=thin(bo52 & (d5 <= d50), 20)), 'F AI-B2B500 fresh 52wH close with 5d delivery > 50d avg vs <=')
# G, H Nifty
N = pd.read_csv(f'{R}/data/NIFTY.csv', parse_dates=['date']).set_index('date').close
VX = pd.read_csv(f'{R}/data/INDIAVIX.csv', parse_dates=['date']).set_index('date').close.reindex(N.index).ffill()
br = (a > a.rolling(200).mean()).where(a.rolling(200).mean().notna()).mean(axis=1).reindex(N.index).ffill()
ext = N > 1.08 * N.rolling(200).mean()
g = ext & (br < 0.40) & (VX > 17)
for hh in (20, 60):
    fn = (N.shift(-hh) / N - 1) * 100
    Pp(f'G h{hh}: signal days {int(g.sum())} (yrs {sorted(set(g[g].index.year))}) Nifty {fn[g].mean():+.2f} vs ext-otherwise {fn[ext & ~g].mean():+.2f} vs all {fn.mean():+.2f}')
r20 = (N / N.shift(20) - 1) * 100; st = pd.Series(np.where(r20 >= 5, 'Bull', np.where(r20 <= -5, 'Bear', 'Side')), index=N.index)
f20 = (N.shift(-20) / N - 1) * 100; nx = st.shift(-20)
Pp('\nH AI-16B596 20d state -> next 20d Nifty (non-overlap every 20d):')
sel = np.arange(len(N)) % 20 == 0
T = pd.DataFrame({'st': st, 'f20': f20, 'nx': nx})[sel].dropna()
Pp(T.groupby('st').f20.agg(['count', 'mean', 'median']).round(2).to_string())
Pp(pd.crosstab(T.st, T.nx, normalize='index').round(2).to_string())
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'r305_out.txt'), 'w').write('\n'.join(out))
