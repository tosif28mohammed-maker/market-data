"""r277 (16 Dec 2026, Wed deep run): office-PC local-AI claims (15-16 Dec reads). RULES WRITTEN BEFORE RESULTS.
 A 52WL [Cfwz2FO0Nlg '99.99% win']: buy when close = 250d low (first in 60d), sell when close makes new 52w high. 4%/stock.
   (1) fwd 5/20/60 excess vs placebo random days; (2) hold-to-new-52wH sim, cap 750d: % reached, median days, mean ret, per-yr.
   Placebo for (2): random days same stocks, same exit rule. CAUTION: panel = today's listed stocks (survivor bias favours claim).
 B VELEZ20 [GwfotgT2NTc]: SMA20 rising (> 5d ago), low <= SMA20*1.005, close > SMA20 -> buy close. Placebo: SMA20 rising & close>SMA20, no touch.
 C DHANBO [pBQ1oVDVe3M]: close > prev high, close>open, RSI14>65, vol > 1.02*prev vol. Placebo: close>prev high & green only.
 D PTJ200 [GjpehrgIjhw]: Nifty in when close>SMA200 else cash (6%/yr); act next close; cost 0.1%/switch. vs buy&hold, eras.
 E HA325 [b1ZN0POfIAU]: Nifty daily HA built from 15:25 price; HA colour flip at 15:25 -> trade that direction 15:25 -> next day 15:25 (and next 9:30).
   E2 [T-6hujBS9OM]: day green at 15:25 (vs prev 15:25) -> next day green? vs base rate. Cost 2 pts. Placebo sign-shuffle 300.
Liquidity D excluded, delivery cost 0.25% (A-C)."""
import sys, numpy as np, pandas as pd
sys.path.insert(0, '/home/claude/market-data/study')
from ni_common import load, fwd, evaluate, thin, mfe_mae
pd.set_option('display.width', 250); pd.set_option('display.max_rows', 500)
cols = ['study', 'h', 'era', 'n', 'dates', 'excess', 'excess_med', 'win_vs_mkt', 'raw_net', 'raw_win', 't_dates', 'placebo_excess', 'vs_placebo']
P = load(); c = P['a']; F, mkt = fwd(P)
rng = np.random.default_rng(277)
def rsi(s, n):
    d = s.diff(); up = d.clip(lower=0); dn = -d.clip(upper=0)
    return 100 - 100/(1 + up.ewm(alpha=1/n, adjust=False).mean()/dn.ewm(alpha=1/n, adjust=False).mean())
rows = []
# A
lo = c.rolling(250).min(); hi = c.rolling(250).max()
evA = thin((c <= lo) & lo.notna(), 60)
plA = thin((c > lo * 1.0) & lo.notna() & pd.DataFrame(rng.random(c.shape) < 0.02, index=c.index, columns=c.columns), 60)
rows += evaluate(evA, F, 'A_52wLow', hs=(5, 20, 60, 250) if 250 in F else (5, 20, 60), placebo=plA)
print('A mfe/mae 20d', mfe_mae(P, evA))
newhi = (c >= c.rolling(250).max()) & c.shift(250).notna()
NH = newhi.values; C = c.values; idx = c.index
def sim(ev, cap=750):
    out = []
    E = ev.values
    for j in range(C.shape[1]):
        nh = np.flatnonzero(NH[:, j])
        for i in np.flatnonzero(E[:, j]):
            k = nh[np.searchsorted(nh, i + 1):]
            if len(k) and k[0] - i <= cap: ex, ok = k[0], 1
            else:
                ex = min(i + cap, len(C) - 1); ok = 0
                if np.isnan(C[ex, j]):
                    v = np.flatnonzero(~np.isnan(C[i:ex+1, j])); ex = i + v[-1]
                if i + cap > len(C) - 1 and ok == 0: ok = -1  # open (not enough future)
            out.append((idx[i], ok, ex - i, (C[ex, j]/C[i, j] - 1)*100 - 0.25))
    return pd.DataFrame(out, columns=['date', 'hit', 'days', 'ret'])
for nm, ev in [('A_52wL_hold', evA), ('A_placebo_hold', plA)]:
    S = sim(ev); S['yr'] = S.date.dt.year
    cl = S[S.hit >= 0]
    for era, m in [('ALL', cl.yr > 0), ('2003-12', cl.yr <= 2012), ('2013-20', (cl.yr > 2012) & (cl.yr <= 2020)), ('2021-24', cl.yr > 2020)]:
        x = cl[m]
        if len(x) < 20: continue
        print(f"{nm:16s} {era:8s} n={len(x):5d} hit52wH={x.hit.mean()*100:5.1f}% medDays={x.days.median():4.0f} mean={x.ret.mean():6.1f}% med={x.ret.median():6.1f}% win={(x.ret>0).mean()*100:5.1f}% ret/yr={(x.ret.sum()/(x.days.sum()/250)):5.1f}% worst10pct={x.ret.quantile(.1):6.1f}%")
    print(f"{nm:16s} still-open {(S.hit<0).sum()}")
# B
s20 = c.rolling(20).mean(); rise = s20 > s20.shift(5)
L = P['l']
evB = thin(rise & (L <= s20*1.005) & (c > s20), 10)
plB = thin(rise & (L > s20*1.005) & (c > s20), 10)
rows += evaluate(evB, F, 'B_velez20_pullback', placebo=plB)
# C
O, H, V = P['o'], P['h'], P['v']
r14 = rsi(c, 14)
base = (c > H.shift(1)) & (c > O)
evC = thin(base & (r14 > 65) & (V > 1.02*V.shift(1)), 10)
plC = thin(base & ~((r14 > 65) & (V > 1.02*V.shift(1))), 10)
rows += evaluate(evC, F, 'C_dhan_breakout', placebo=plC)
print('C mfe/mae 20d', mfe_mae(P, evC))
R = pd.DataFrame(rows); print(R[[x for x in cols if x in R]].to_string(index=False)); R.to_csv('r277_ABC.csv', index=False)
