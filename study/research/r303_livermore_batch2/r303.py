"""r303: Livermore batch 2 (survivor panel 2003-26 + Sensex).
LEF-13 group confirmation: stock >200DMA & 52wH-near; hold only if >=60% of industry peers >50DMA -> fwd 20/60 vs <40% peers
LEF-15 bad news ignored: in up regime (stock >200DMA), gap-down >=2% open but close >= open (recovered) -> fwd 5/20 vs gap-downs that closed lower
LEF-17 absorption: volume >=2x 50d, close in upper half of range, close >= prev close -> fwd 20 vs volume>=2x with close in lower half
LEF-18 smooth trend (frog-in-pan): month-end, 126d return top 30%; within them split by % up days (top vs bottom third) -> fwd 60
LEF-20 exhaustion: stock up >=30% over 60d, then day volume >=2.5x 50d and new 60d high -> fwd 20/60 vs other >=30%/60d days
LEF-23 IPO wave: count of mainboard IPO listings in trailing 6m (NSE past issues 2006-26) top quintile -> Sensex next 12m
LEF-24 money tightness: repo up >=150bp over 3m (or 100bp) -> Sensex next 3/6/12m
"""
import sys, json, glob, numpy as np, pandas as pd
sys.path.insert(0, '/home/claude/market-data/study')
from ni_common import load, fwd, evaluate, thin
P = load(); a = P['a']; o = P['o']; h = P['h']; l = P['l']; v = P['v']
F, mkt = fwd(P, hs=(5, 20, 60))
out = []
def Pp(s): print(s); out.append(s)
def show(rows, label, eras=('ALL', '2003-12', '2013-20', '2021-26')):
    T = pd.DataFrame(rows); T = T[T.era.isin(eras)]
    cols = [x for x in ['h', 'era', 'n', 'excess', 'excess_med', 'raw_net', 't_dates', 'placebo_excess', 'vs_placebo'] if x in T]
    Pp(f'\n### {label}\n' + T[cols].to_string(index=False))
info = pd.read_csv('/home/claude/market-data/data/fund/info.csv').set_index('symbol'); ind = info.industry.reindex(a.columns)
above50 = (a > a.rolling(50).mean()).astype(float).where(a.notna())
peer = pd.DataFrame(np.nan, index=a.index, columns=a.columns)
for g, cols in ind.dropna().groupby(ind.dropna()).groups.items():
    cols = list(cols)
    if len(cols) < 5: continue
    s = above50[cols].sum(axis=1); n = above50[cols].notna().sum(axis=1)
    for c_ in cols: peer[c_] = (s - above50[c_].fillna(0)) / (n - above50[c_].notna().astype(int)).replace(0, np.nan)
strong = (a > a.rolling(200).mean()) & (a >= a.rolling(250).max() * 0.9)
me = pd.Series(a.index.to_period('M'), index=a.index); me = (me != me.shift(-1)).values[:, None]
show(evaluate(strong & (peer >= 0.6) & me, F, 'LEF-13 good group', hs=(20, 60), placebo=strong & (peer < 0.4) & me), 'LEF-13 strong stock with >=60% peers >50DMA (placebo: strong stock, peers <40%)')
pc = a.shift(1); gdown = (o <= pc * 0.98) & (a > a.rolling(200).mean())
show(evaluate(thin(gdown & (a >= o), 10), F, 'LEF-15', hs=(5, 20), placebo=gdown & (a < o)), 'LEF-15 up-regime gap-down >=2% that closed >= open (bad news ignored) vs closed lower')
va = v.rolling(50).mean().shift(1); rng_ = (h - l).replace(0, np.nan); pos = (a - l) / rng_
# note: a is adjusted close, h/l scaled by adj ratio in ni_common, so pos consistent
abs_ = (v >= 2 * va) & (pos >= 0.5) & (a >= pc)
weakv = (v >= 2 * va) & (pos < 0.5)
show(evaluate(thin(abs_, 10), F, 'LEF-17', hs=(5, 20), placebo=weakv), 'LEF-17 absorption (2x volume, upper-half close, up) vs 2x volume lower-half close')
r126 = a / a.shift(126) - 1; upd = (a.pct_change(fill_method=None) > 0).astype(float).where(a.notna()).rolling(126).mean()
top = r126.rank(axis=1, pct=True) >= 0.7
sm = upd.where(top).rank(axis=1, pct=True)
show(evaluate(top & (sm >= 2/3) & me, F, 'LEF-18 smooth', hs=(20, 60), placebo=top & (sm <= 1/3) & me), 'LEF-18 top-30% 126d movers: smoothest third (most up-days) vs jumpiest third')
r60 = a / a.shift(60) - 1; hi60 = a >= a.rolling(60).max()
exh = (r60 >= 0.3) & (v >= 2.5 * va) & hi60
show(evaluate(thin(exh, 20), F, 'LEF-20', hs=(20, 60), placebo=(r60 >= 0.3) & ~exh), 'LEF-20 exhaustion volume after +30%/60d at new 60d high vs other +30%/60d days')
S = pd.read_csv('/home/claude/market-data/data/global/IN_SENSEX.csv', parse_dates=['date']).set_index('date').close; S = S[S > 0]
L = json.load(open(sorted(glob.glob('/home/claude/market-data/data/ipo/raw/*_past.json'))[-1]))
I = pd.DataFrame(L); I['ld'] = pd.to_datetime(I.listingDate, format='%d-%b-%Y', errors='coerce')
I = I[I.ld.notna() & I.securityType.str.contains('Equity', na=False)]
I = I[~(I.company.str.contains('SME', case=False, na=False) | I.symbol.str.endswith('-SM', na=False))]
SM = S.resample('ME').last().loc['2006-06':]
cnt = I.set_index('ld').resample('ME').size().reindex(SM.index, fill_value=0).rolling(6).sum()
f12 = (SM.shift(-12) / SM - 1) * 100
q = cnt.rank(pct=True)
Pp(f'\nLEF-23 IPO wave (6m mainboard listings, top quintile n{int((q>=0.8).sum())} months, yrs {sorted(set(q[q>=0.8].index.year))}): Sensex next 12m {f12[q>=0.8].mean():+.1f} vs bottom quintile {f12[q<=0.2].mean():+.1f} vs middle {f12[(q>0.2)&(q<0.8)].mean():+.1f}; corr {cnt.corr(f12):+.2f}')
repo = pd.read_csv('/home/claude/market-data/data/macro/rbi_policy_rate_daily.csv', parse_dates=['date']).set_index('date').rate
rp = repo.reindex(S.index).ffill(); d3 = rp - rp.shift(63)
for thr in (1.0, 1.5):
    m = d3 >= thr
    Pp(f'LEF-24 repo +{thr*100:.0f}bp/3m: days {int(m.sum())} yrs {sorted(set(m[m].index.year))} Sensex next 3m {((S.shift(-63)/S-1)*100)[m].mean():+.1f} 6m {((S.shift(-126)/S-1)*100)[m].mean():+.1f} 12m {((S.shift(-250)/S-1)*100)[m].mean():+.1f} vs all {((S.shift(-250)/S-1)*100)[rp.notna()].mean():+.1f}')
open('/home/claude/market-data/study/research/r303_livermore_batch2/r303_out.txt', 'w').write('\n'.join(out))
