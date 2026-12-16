"""r301: test_queue daily TA batch (stocks: survivor panel 2003-26 with placebo; Nifty 2007-26 with random-day placebo).
AI-697528 >200SMA + gap-down open + close < open -> next 1/5 days bounce
AI-47E1BB %B<0 (close below lower BB20,2) buy; exit when %B>0.5 or 10d
AI-0C0393 3-candle rule (H>pH, L>pL, C>pH) = bullish trend context -> fwd 5/20
FC-3DE91B pharma stock (industry contains Pharma) correcting (>=15% off 52wH), low touches 50-week EMA, close>open, next-day high > prior high -> buy at prior high (approx next close) fwd 20/60
AI-C7A5C2 Nifty close < KAMA(5) buy, exit close > KAMA ; AI-935DA1 Nifty < 200EMA and RSI2>95 short, exit close < EMA5
AI-C7493C >=11 of NSE sector indices above 20/50/100/200 SMA -> Nifty fwd 20/60 (2016-26)
AI-B31DB2 33/33/33 Nifty100 / Midcap150 / Smallcap250 yearly rebalance CAGR vs Nifty (2016-26)
"""
import sys, numpy as np, pandas as pd
sys.path.insert(0, '/home/claude/market-data/study')
from ni_common import load, fwd, evaluate, thin
P = load(); a = P['a']; o = P['o']; h = P['h']; l = P['l']
F, mkt = fwd(P, hs=(1, 5, 20, 60))
out = []
def Pp(s): print(s); out.append(s)
def show(rows, label, eras=('ALL', '2003-12', '2013-20', '2021-26')):
    T = pd.DataFrame(rows); T = T[T.era.isin(eras)]
    cols = [x for x in ['h', 'era', 'n', 'excess', 'excess_med', 'raw_net', 'raw_win', 't_dates', 'placebo_excess', 'vs_placebo'] if x in T]
    Pp(f'\n### {label}\n' + T[cols].to_string(index=False))
sma200 = a.rolling(200).mean()
gd = (a > sma200) & (o < a.shift(1)) & (a < o)
show(evaluate(thin(gd, 5), F, 'AI-697528', hs=(1, 5), placebo=(a > sma200)), 'AI-697528 stock >200SMA, gap-down open, red close -> next days (placebo: any >200SMA day)')
mid = a.rolling(20).mean(); sd = a.rolling(20).std(); pb = (a - (mid - 2 * sd)) / (4 * sd)
show(evaluate(thin(pb < 0, 10), F, 'AI-47E1BB', hs=(5, 20), placebo=pb.notna()), '%B<0 (close below lower BB) stocks')
show(evaluate(thin((pb < 0) & (a > sma200), 10), F, 'AI-47E1BB up', hs=(5, 20), placebo=(a > sma200)), '%B<0 and >200SMA stocks')
c3 = (h > h.shift(1)) & (l > l.shift(1)) & (a > h.shift(1))
show(evaluate(thin(c3, 10), F, 'AI-0C0393', hs=(5, 20), placebo=a.notna()), '3-candle bullish rule stocks')
info = pd.read_csv('/home/claude/market-data/data/fund/info.csv').set_index('symbol')
ph = [s for s in a.columns if str(info.industry.get(s, '')).startswith('Drug Manufacturers')]
Pp(f'\npharma names {len(ph)}')
aw = a[ph].resample('W-FRI').last(); ema50w = aw.ewm(span=50, adjust=False, min_periods=40).mean().reindex(a.index, method='ffill')
ap = a[ph]; corr = ap <= ap.rolling(250).max() * 0.85
touch = (l[ph] <= ema50w * 1.01) & (ap >= ema50w * 0.97) & (ap > o[ph]) & corr
trig = touch.shift(1, fill_value=False) & (h[ph] > h[ph].shift(1))
ev = pd.DataFrame(False, index=a.index, columns=a.columns); ev[ph] = trig
pl = pd.DataFrame(False, index=a.index, columns=a.columns); pl[ph] = corr
show(evaluate(thin(ev, 20), F, 'FC-3DE91B', hs=(20, 60), placebo=pl), 'Pharma 50-week EMA bounce (placebo: pharma names >=15% off high)')
# Nifty rules
N = pd.read_csv('/home/claude/market-data/data/NIFTY.csv', parse_dates=['date']).set_index('date').close
def kama(s, n=5, fast=2, slow=30):
    ch = (s - s.shift(n)).abs(); vol = s.diff().abs().rolling(n).sum(); er = (ch / vol).fillna(0)
    sc = (er * (2 / (fast + 1) - 2 / (slow + 1)) + 2 / (slow + 1)) ** 2
    k = s.copy() * np.nan; k.iloc[n] = s.iloc[n]
    for i in range(n + 1, len(s)): k.iloc[i] = k.iloc[i - 1] + sc.iloc[i] * (s.iloc[i] - k.iloc[i - 1])
    return k
K = kama(N); rN = N.pct_change().fillna(0)
pos = (N < K).astype(int); strat = (pos.shift(1) * rN) - pos.diff().abs().fillna(0) * 0.0005
Pp(f'\nAI-C7A5C2 Nifty KAMA5 mean reversion: CAGR {((1+strat).prod()**(250/len(N))-1)*100:.1f}% time-in {pos.mean()*100:.0f}% vs buy-hold {((N.iloc[-1]/N.iloc[0])**(250/len(N))-1)*100:.1f}% | per-day in-market mean {rN[pos.shift(1)==1].mean()*1e4:.1f}bp vs out {rN[pos.shift(1)==0].mean()*1e4:.1f}bp')
ema200 = N.ewm(span=200, adjust=False).mean(); ema5 = N.ewm(span=5, adjust=False).mean()
d = N.diff(); up = d.clip(lower=0).ewm(alpha=.5, adjust=False).mean(); dn = (-d.clip(upper=0)).ewm(alpha=.5, adjust=False).mean(); rsi2 = 100 - 100 / (1 + up / dn)
tr = []; i = 0; n = len(N)
while i < n - 1:
    if N.iloc[i] < ema200.iloc[i] and rsi2.iloc[i] > 95:
        j = i + 1
        while j < n - 1 and N.iloc[j] >= ema5.iloc[j] and j - i < 20: j += 1
        tr.append((N.index[i], -(N.iloc[j] / N.iloc[i] - 1) * 100 - 0.05)); i = j
    i += 1
T = pd.DataFrame(tr, columns=['d', 'ret'])
Pp(f'AI-935DA1 Nifty RSI2>95 below 200EMA short: n{len(T)} avg {T.ret.mean():+.2f} win {(T.ret>0).mean()*100:.0f}% avgW {T.ret[T.ret>0].mean():+.2f} avgL {T.ret[T.ret<=0].mean():+.2f}')
# sector breadth (NSE indices)
V = pd.read_csv('/home/claude/market-data/data/indices/index_valuation.csv', parse_dates=['date'], low_memory=False)
sect = ['Nifty Auto', 'Nifty Bank', 'Nifty FMCG', 'Nifty IT', 'Nifty Media', 'Nifty Metal', 'Nifty Pharma', 'Nifty PSU Bank', 'Nifty Realty', 'Nifty Private Bank', 'Nifty Financial Services', 'Nifty Energy', 'Nifty Infrastructure', 'Nifty Commodities', 'Nifty Consumption', 'Nifty Healthcare Index', 'Nifty Oil & Gas', 'Nifty PSE', 'Nifty Services Sector', 'Nifty MNC', 'Nifty India Consumption', 'Nifty Consumer Durables']
names = set(V['index'].unique()); sect = [s for s in sect if s in names] or [s for s in names if s.startswith('Nifty ') and len(s) < 26][:20]
X = V[V['index'].isin(sect)].pivot_table(index='date', columns='index', values='close').sort_index()
X = X.loc['2016-06':]
ok = pd.DataFrame(True, index=X.index, columns=X.columns)
for w in (20, 50, 100, 200): ok &= X > X.rolling(w).mean()
cnt = ok.sum(axis=1); NN = N.reindex(X.index).ffill()
f20 = (NN.shift(-20) / NN - 1) * 100; f60 = (NN.shift(-60) / NN - 1) * 100
m = cnt >= 11
Pp(f'\nAI-C7493C sectors used {X.shape[1]}: days >=11 above all SMAs n{int(m.sum())}: Nifty fwd20 {f20[m].mean():+.2f} fwd60 {f60[m].mean():+.2f} vs other {f20[~m & cnt.notna()].mean():+.2f} / {f60[~m].mean():+.2f}')
# 33/33/33
def ser(nm):
    s = V[V['index'] == nm].set_index('date').close.sort_index(); return s[~s.index.duplicated()]
cands = {'large': 'Nifty 100', 'mid': 'Nifty Midcap 150', 'small': 'Nifty Smallcap 250'}
Z = pd.DataFrame({k: ser(v) for k, v in cands.items() if v in names}).dropna()
if Z.shape[1] == 3:
    Z = Z.loc['2016-04':]; yrs = (Z.index[-1] - Z.index[0]).days / 365.25
    rets = Z.pct_change().fillna(0); w = np.array([1/3, 1/3, 1/3]); val = 1.0; cur = w.copy(); vals = []
    for i, (dt, rr) in enumerate(rets.iterrows()):
        cur = cur * (1 + rr.values); 
        if i > 0 and dt.year != rets.index[i - 1].year: cur = cur.sum() * w
        vals.append(cur.sum())
    vv = pd.Series(vals, index=Z.index); dd = (vv / vv.cummax() - 1).min() * 100
    cg = lambda s: ((s.iloc[-1] / s.iloc[0]) ** (1 / yrs) - 1) * 100
    Pp(f'AI-B31DB2 33/33/33 (price indices {Z.index[0].date()}..{Z.index[-1].date()}): CAGR {cg(vv):.1f}% maxDD {dd:.0f}% | Nifty100 {cg(Z.large):.1f}% DD {(Z.large/Z.large.cummax()-1).min()*100:.0f}% | Mid150 {cg(Z.mid):.1f}% | Small250 {cg(Z.small):.1f}% DD {(Z.small/Z.small.cummax()-1).min()*100:.0f}%')
open('/home/claude/market-data/study/research/r301_queue_ta_batch/r301_out.txt', 'w').write('\n'.join(out))
