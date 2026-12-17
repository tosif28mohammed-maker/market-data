"""r308: test_queue batch 2. Rules fixed before run. Stocks = survivor panel (liq D dropped), buy close, excess vs EW, thin.
S1 AI-3C7E3C 'Nifty shop': each day among liquidity-A stocks, 5 most below their 20DMA -> fwd 5/20 vs all liq-A days.
S2 FC-9FCA5E: >=30% below 200DMA and 6 consecutive red months (month-end) -> fwd 60/250 vs >=30% below 200DMA otherwise.
S3 FC-2C5A78: 6 consecutive red weekly candles (close<open weekly) -> fwd 20/60 vs other week-ends (claim bearish).
S4 FC-0E0A71: doji (body <=10% range) then next day close > doji high -> fwd 5/20 vs up days closing > prev high without doji.
S5 FC-57EB93: >50DMA uptrend, one red day, next day green close > red day high -> fwd 5/20 vs other green >prev-high days in uptrend.
S6 FC-E80AEB: >50DMA rising, low <= 20DMA < close, close in top 25% of range -> fwd 20 vs other >50DMA days.
S7 AI-269D19: 13w return minus EW market 13w return > 0 at each of last 13 week-ends -> fwd 60 vs week-ends with 13w RS>0 now only.
S8 AI-56AFDD (stocks): high > prior 10d high and IBS (close-low)/(high-low) < 0.15 -> fwd 5 vs high>10d high & IBS>=0.15.
N1 AI-C4CFDC Nifty MACD(12,26,9) long/flat; N2 AI-287E85 200DMA with 3% band long/flat; N3 AI-4F5468 3 days LL+LH -> buy, sell 2 days later;
N4 AI-56AFDD Nifty high>10d high & IBS<0.15 -> exit close>prev high. Costs 0.05/switch."""
import sys, os, numpy as np, pandas as pd
sys.path.insert(0, '/home/claude/market-data/study')
from ni_common import load, fwd, evaluate, thin
P = load(); a = P['a']; c = P['c']; O, H, L = P['o'], P['h'], P['l']
F, mkt = fwd(P, hs=(5, 20, 60, 250))
out = []
def Pp(s): print(s); out.append(s)
def show(ev, pl, label, hs):
    T = pd.DataFrame(evaluate(ev, F, label, hs=hs, placebo=pl)); T = T[T.era.isin(['ALL', '2003-12', '2013-20', '2021-26'])]
    k = [x for x in ['h', 'era', 'n', 'excess', 'excess_med', 'raw_net', 'raw_win', 't_dates', 'placebo_excess', 'vs_placebo'] if x in T]
    Pp(f'\n### {label}\n' + T[k].to_string(index=False))
liq = pd.read_csv('/home/claude/market-data/study/results/liq_all.csv').set_index('symbol').liquidity.astype(str).str[0].reindex(a.columns)
A = (liq == 'A').values[None, :]
ma20 = a.rolling(20).mean(); d20 = (a / ma20 - 1).where(A & a.notna())
s1 = d20.rank(axis=1, ascending=True) <= 5
show(s1, d20.notna(), 'S1 Nifty-shop: 5 liq-A stocks most below 20DMA vs all liq-A', (5, 20))
mo = pd.Series(a.index.to_period('M'), index=a.index); me = (mo != mo.shift(-1)).values
M = a[me]; red6 = (M < M.shift(1)).rolling(6).sum() == 6
below = (a < 0.7 * a.rolling(200).mean())
ev2 = pd.DataFrame(False, index=a.index, columns=a.columns); ev2.loc[M.index] = (red6 & below[me]).values
pl2 = pd.DataFrame(False, index=a.index, columns=a.columns); pl2.loc[M.index] = (~red6 & below[me]).values
show(ev2, pl2, 'S2 >=30% below 200DMA + 6 red months vs >=30% below otherwise', (60, 250))
wk = pd.Series(a.index.to_period('W'), index=a.index); we = (wk != wk.shift(-1)).values
Ow = O.groupby(wk.values).first(); Ow.index = a.index[we]; W = a[we]
red = (W < Ow); r6 = red.rolling(6).sum() == 6
ev3 = pd.DataFrame(False, index=a.index, columns=a.columns); ev3.loc[W.index] = (r6 & ~r6.shift(1, fill_value=False)).values
pl3 = pd.DataFrame(False, index=a.index, columns=a.columns); pl3.loc[W.index] = (~r6 & W.notna()).values
show(ev3, pl3, 'S3 6 red weekly candles (first) vs other week-ends', (20, 60))
rng = (H - L).replace(0, np.nan); doji = ((a - O).abs() <= 0.1 * rng)
upx = a > H.shift(1)
show(thin(doji.shift(1, fill_value=False) & upx, 10), thin(~doji.shift(1, fill_value=False) & upx & (a > O), 10), 'S4 close above doji high vs other close>prev high', (5, 20))
up50 = a > a.rolling(50).mean(); redd = a < O
s5 = up50 & redd.shift(1, fill_value=False) & ~redd.shift(2, fill_value=True) & (a > O) & upx
show(thin(s5, 10), thin(up50 & (a > O) & upx & ~s5, 10), 'S5 uptrend 1 red day then green close > its high vs other', (5, 20))
m50 = a.rolling(50).mean(); s6 = up50 & (m50 > m50.shift(5)) & (L <= ma20) & (a > ma20) & ((a - L) >= 0.75 * rng)
show(thin(s6, 10), up50, 'S6 20DMA touch bounce close top 25% vs all >50DMA days', (20,))
cm = (1 + mkt.fillna(0)).cumprod()
W13 = a[we] / a[we].shift(13) - (cm[we] / cm[we].shift(13)).values[:, None]
cons = (W13 > 0).rolling(13).sum() == 13
ev7 = pd.DataFrame(False, index=a.index, columns=a.columns); ev7.loc[W.index] = cons.values
pl7 = pd.DataFrame(False, index=a.index, columns=a.columns); pl7.loc[W.index] = ((W13 > 0) & ~cons).values
show(ev7, pl7, 'S7 13w RS>0 for 13 straight weeks vs RS>0 now only', (60,))
ibs = (a - L) / rng; h10 = H > H.shift(1).rolling(10).max()
show(thin(h10 & (ibs < 0.15), 5), thin(h10 & (ibs >= 0.15), 5), 'S8 new 10d high but IBS<0.15 vs IBS>=0.15', (5,))
N = pd.read_csv('/home/claude/market-data/data/NIFTY.csv', parse_dates=['date']).set_index('date'); N = N[N.close > 0]
nc = N.close; r = nc.pct_change().fillna(0)
def strat(pos, name):
    pos = pos.astype(float).shift(1).fillna(0); sw = pos.diff().abs().fillna(0)
    sr = r * pos - sw * 0.0005; eq = (1 + sr).cumprod(); yrs = len(r) / 250
    dd = (eq / eq.cummax() - 1).min() * 100; bh = (1 + r).cumprod()
    era = ' '.join(f'{x}:{((1+sr[a0:a1]).prod()-1)*100:+.0f}/{((1+r[a0:a1]).prod()-1)*100:+.0f}' for x, a0, a1 in [('07-14', '2007', '2014'), ('15-20', '2015', '2020'), ('21-26', '2021', '2026')])
    Pp(f'{name}: CAGR {(eq.iloc[-1]**(1/yrs)-1)*100:.1f}% vs BH {(bh.iloc[-1]**(1/yrs)-1)*100:.1f}%, maxDD {dd:.0f}% vs {(bh/bh.cummax()-1).min()*100:.0f}%, in-mkt {pos.mean()*100:.0f}%, switches {int(sw.sum())} | era strat/BH {era}')
e12 = nc.ewm(span=12).mean(); e26 = nc.ewm(span=26).mean(); mac = e12 - e26; sig = mac.ewm(span=9).mean()
Pp('\n## Nifty 2007-26')
strat(mac > sig, 'N1 MACD long/flat')
ma200 = nc.rolling(200).mean(); st = pd.Series(np.nan, index=nc.index)
st[nc > 1.03 * ma200] = 1; st[nc < 0.97 * ma200] = 0; st = st.ffill().fillna(0)
strat(st, 'N2 200DMA 3% band'); strat(nc > ma200, 'N2b 200DMA plain')
ll = (N.low < N.low.shift(1)) & (N.high < N.high.shift(1)); ev = ll & ll.shift(1) & ll.shift(2)
rr = [(nc.iloc[i + 2] / nc.iloc[i] - 1) * 100 - 0.05 for i in np.flatnonzero(ev.values) if i + 2 < len(nc)]
base = ((nc.shift(-2) / nc - 1) * 100).mean()
Pp(f'N3 3-day LL+LH -> 2 days: n{len(rr)} avg {np.mean(rr):+.3f}% win {np.mean(np.array(rr)>0)*100:.0f}% vs any-day 2d {base:+.3f}%')
ibsn = (nc - N.low) / (N.high - N.low); h10n = N.high > N.high.shift(1).rolling(10).max(); ent = np.flatnonzero((h10n & (ibsn < 0.15)).values)
res = []
for e in ent:
    for j in range(e + 1, min(e + 11, len(nc))):
        if nc.iloc[j] > N.high.iloc[j - 1]: break
    res.append((nc.iloc[j] / nc.iloc[e] - 1) * 100 - 0.05)
Pp(f'N4 Nifty 10d-high & IBS<0.15 -> close>prev high: n{len(res)} avg {np.mean(res):+.3f}% win {np.mean(np.array(res)>0)*100:.0f}% avgW {np.mean([x for x in res if x>0]):+.2f} avgL {np.mean([x for x in res if x<=0]):+.2f}')
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'r308_out.txt'), 'w').write('\n'.join(out))
