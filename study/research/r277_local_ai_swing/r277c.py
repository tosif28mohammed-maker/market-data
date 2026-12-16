"""r277c: C Dhan breakout follow-up (same run). Split by distance from 52w high (momentum overlap) and Nifty regime;
stop/target styles on OHLC (stop -6/-8/-10%, target +10/+15/+20%, max 60d; same-day both -> stop first). Placebo = r277 plC."""
import sys, numpy as np, pandas as pd
sys.path.insert(0, '/home/claude/market-data/study')
from ni_common import load, fwd, evaluate, thin
P = load(); c = P['a']; F, mkt = fwd(P)
def rsi(s, n):
    d = s.diff(); up = d.clip(lower=0); dn = -d.clip(upper=0)
    return 100 - 100/(1 + up.ewm(alpha=1/n, adjust=False).mean()/dn.ewm(alpha=1/n, adjust=False).mean())
O, H, L, V = P['o'], P['h'], P['l'], P['v']
base = (c > H.shift(1)) & (c > O); r14 = rsi(c, 14); cond = (r14 > 65) & (V > 1.02*V.shift(1))
evC = thin(base & cond, 10); plC = thin(base & ~cond, 10)
hi = c.rolling(250).max(); near = c >= 0.98*hi
cols = ['study', 'h', 'era', 'n', 'excess', 'excess_med', 't_dates', 'placebo_excess', 'vs_placebo']
rows = []
rows += evaluate(evC & near, F, 'C_near52wH', hs=(60,), placebo=plC & near)
rows += evaluate(evC & ~near & hi.notna(), F, 'C_not_near52wH', hs=(60,), placebo=plC & ~near & hi.notna())
em = (1+mkt.fillna(0)).cumprod(); up = (em > em.rolling(200).mean())
upm = pd.DataFrame(np.repeat(up.values[:, None], c.shape[1], 1), index=c.index, columns=c.columns)
rows += evaluate(evC & upm, F, 'C_mkt_up', hs=(60,), placebo=plC & upm)
rows += evaluate(evC & ~upm, F, 'C_mkt_down', hs=(60,), placebo=plC & ~upm)
R = pd.DataFrame(rows); pd.set_option('display.width', 250)
print(R[R.era.isin(['ALL', '2021-26', 'Nov23-now'])][cols].to_string(index=False))
A, Hh, Ll = c.values, H.values, L.values
def st(ev, s, t, maxd=60):
    out = []
    for i, j in zip(*np.nonzero(ev.values)):
        e = A[i, j]; res = None
        for k in range(i+1, min(i+maxd, len(A)-1)+1):
            if np.isnan(Ll[k, j]): continue
            if Ll[k, j] <= e*(1-s): res = (-s*100, 0); break
            if Hh[k, j] >= e*(1+t): res = (t*100, 1); break
        if res is None:
            k = min(i+maxd, len(A)-1)
            if np.isnan(A[k, j]): continue
            res = ((A[k, j]/e-1)*100, 2)
        out.append(res)
    x = np.array(out); r = x[:, 0]-0.25
    return len(x), (x[:, 1] == 1).mean()*100, (x[:, 1] == 0).mean()*100, r.mean(), r[r > 0].mean()/-r[r <= 0].mean()
print('style            n   target%  stop%  avg_net  avgwin/avgloss')
for s in (0.06, 0.08, 0.10):
    for t in (0.10, 0.15, 0.20):
        for nm, ev in [('C', evC), ('plc', plC)]:
            n, tg, sp, m, rr = st(ev, s, t)
            print(f"{nm:4s} s{int(s*100)} t{int(t*100)}  {n:6d} {tg:6.1f} {sp:6.1f} {m:7.2f} {rr:5.2f}")
