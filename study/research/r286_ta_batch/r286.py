"""r286 (16 Dec raat): test_queue daily TA batch, written before results.
 A AI-1985F2: SMA20>SMA50>SMA200 (3 MA aligned) + StochRSI(14,14,3) K crosses up from <20 + ADX14>20 with +DI>-DI -> buy close;
   exit when StochRSI K>80 (max 30d). Placebo: same MA alignment, random days (thin), same exit rule.
 B FC-85D9C9: 4-5 day narrow range (5d high-low < 5% of close) with close within 2% of EMA10, then up-thrust day (close > 5d high, +>=1.5%)
   -> 5/20d. Placebo: close > 5d high +1.5% without narrow range.
 C AI-4C9A06 FIB: inside bar day (H<prevH & L>prevL); next day trades above mother high (breakout) but closes back inside inside-bar range
   -> short-side fade: next 5d return (expect negative). Mirror: downside fail -> expect positive. Placebo: inside bar followed by normal breakout close.
 D AI-AADD41 BankNifty: after uptrend (close >5% above 50d low? use close>SMA50 and 20d ret>3%), NR7 day, next day close below NR7 low -> short 5d. Placebo random days same filter.
Shares: u1000+u2000 (liq D out), excess vs EW, cost 0.25."""
import sys, numpy as np, pandas as pd
sys.path.insert(0, '/home/claude/market-data/study')
from ni_common import load, fwd, evaluate, thin
P = load(); c = P['a']; O, H, L = P['o'], P['h'], P['l']
F, mkt = fwd(P, hs=(5, 20))
def rsi(s, n=14):
    d = s.diff(); up = d.clip(lower=0); dn = -d.clip(upper=0)
    return 100 - 100/(1 + up.ewm(alpha=1/n, adjust=False).mean()/dn.ewm(alpha=1/n, adjust=False).mean())
s20, s50, s200 = c.rolling(20).mean(), c.rolling(50).mean(), c.rolling(200).mean()
al = (s20 > s50) & (s50 > s200)
R14 = rsi(c); st = (R14 - R14.rolling(14).min()) / (R14.rolling(14).max() - R14.rolling(14).min()) * 100; K = st.rolling(3).mean()
tr = pd.concat([H - L, (H - c.shift()).abs(), (L - c.shift()).abs()]).groupby(level=0).max() if False else np.maximum(np.maximum(H - L, (H - c.shift()).abs()), (L - c.shift()).abs())
upm = H.diff(); dnm = -L.diff()
pdm = upm.where((upm > dnm) & (upm > 0), 0); ndm = dnm.where((dnm > upm) & (dnm > 0), 0)
atr = tr.ewm(alpha=1/14, adjust=False).mean(); pdi = 100*pdm.ewm(alpha=1/14, adjust=False).mean()/atr; ndi = 100*ndm.ewm(alpha=1/14, adjust=False).mean()/atr
adx = (100*(pdi - ndi).abs()/(pdi + ndi)).ewm(alpha=1/14, adjust=False).mean()
evA = thin(al & (K > 20) & (K.shift(1) <= 20) & (adx > 20) & (pdi > ndi), 20)
rng = np.random.default_rng(286); plA = thin(al & pd.DataFrame(rng.random(c.shape) < 0.02, index=c.index, columns=c.columns), 20)
A_, Kv = c.values, K.values
def trades(ev):
    out = []
    for i, j in zip(*np.nonzero(ev.values)):
        ex = min(i + 30, len(A_) - 1)
        for k in range(i + 1, ex + 1):
            if Kv[k, j] > 80: ex = k; break
        if np.isnan(A_[ex, j]): continue
        mret = np.prod(1 + np.nan_to_num(mkt.values[i+1:ex+1])) - 1
        out.append(((A_[ex, j]/A_[i, j] - 1)*100 - 0.25, (A_[ex, j]/A_[i, j] - 1 - mret)*100, ex - i, c.index[i].year))
    return pd.DataFrame(out, columns=['net', 'ex', 'days', 'yr'])
for nm, e in [('A stochRSI+ADX+3MA', evA), ('A placebo (3MA random)', plA)]:
    t = trades(e)
    print(f"{nm}: n {len(t)} net {t.net.mean():.2f} win {100*(t.net>0).mean():.1f}% w/l {t.net[t.net>0].mean()/-t.net[t.net<=0].mean():.2f} excess {t.ex.mean():.2f} days {t.days.mean():.1f} | 2021+: {t[t.yr>=2021].ex.mean():.2f} pre2013: {t[t.yr<2013].ex.mean():.2f}")
rows = []
h5, l5 = H.shift(1).rolling(5).max(), L.shift(1).rolling(5).min(); e10 = c.ewm(span=10, adjust=False).mean()
nr = ((h5 - l5)/c.shift(1) < 0.05) & ((c.shift(1)/e10.shift(1) - 1).abs() < 0.02)
thrust = (c > h5) & (c.pct_change(fill_method=None) >= 0.015)
rows += evaluate(thin(nr & thrust, 20), F, 'B_NR_EMA10_upthrust', hs=(5, 20), placebo=thin(~nr & thrust & h5.notna(), 20))
ib = (H < H.shift(1)) & (L > L.shift(1))
ibh, ibl, mh, ml = H.shift(1), L.shift(1), H.shift(2), L.shift(2)
prev_ib = ib.shift(1, fill_value=False)
fail_up = prev_ib & (H > mh) & (c < ibh) & (c > ibl)
fail_dn = prev_ib & (L < ml) & (c > ibl) & (c < ibh)
good_up = prev_ib & (c > mh)
rows += evaluate(thin(fail_up, 20), F, 'C_FIB_failed_up(expect -)', hs=(5, 20), placebo=thin(good_up, 20))
rows += evaluate(thin(fail_dn, 20), F, 'C_FIB_failed_down(expect +)', hs=(5, 20), placebo=thin(prev_ib & (c < ml), 20))
T = pd.DataFrame(rows); pd.set_option('display.width', 250)
print(T[T.era.isin(['ALL', '2003-12', '2013-20', '2021-26', 'Nov23-now'])][['study', 'h', 'era', 'n', 'excess', 'excess_med', 'raw_net', 'raw_win', 't_dates', 'placebo_excess', 'vs_placebo']].to_string(index=False))
T.to_csv('r286_table.csv', index=False)
b = pd.read_csv('/home/claude/market-data/data/BANKNIFTY.csv', parse_dates=['date']).drop_duplicates('date').set_index('date').sort_index()
rg = b.high - b.low; nr7 = rg <= rg.rolling(7).min(); up = (b.close > b.close.rolling(50).mean()) & (b.close.pct_change(20) > 0.03)
sig = (nr7 & up).shift(1, fill_value=False) & (b.close < b.low.shift(1))
f5 = (b.close.shift(-5)/b.close - 1)*100
e = f5[sig].dropna(); pl = f5[up.shift(1, fill_value=False) & (b.close.pct_change() < 0)].dropna()
print(f"D BankNifty NR7-top breakdown: n {len(e)} next5d {e.mean():.2f} (down {100*(e<0).mean():.0f}%) vs uptrend down-days {pl.mean():.2f} (down {100*(pl<0).mean():.0f}%); since {b.index[0].date()}")
