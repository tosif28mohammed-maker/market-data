"""r281 (16 Dec raat): High Tight Flag (7fqtRfrOfAw) + VCP (dCP4wYqiXL4), rules written before results.
HTF: close/min(close of last 40d) >= 2.0 (+100% in ~8 weeks); since the 40d-run high: 3..25 days of flag, flag low >= 0.75*high
  (pullback <25%), event = first close above the run high (breakout) inside 25 days. Placebo P1 = same +100% stocks on any other
  day in the 60 days after the run (random-day control), P2 = all 52w-high breakouts (momentum baseline).
VCP (simple proxy): close within 5% of 250d high, 3 successive 10-day ranges (high-low/close) each smaller than the previous
  and last one < 8%, + 50d volume falling (avg vol last 10d < avg vol 50d); event = close > max high of last 30d. Placebo P2.
Forward 20/60 excess vs EW (ni_common), cost 0.25, thin 20 per stock. Also stop/target style: stop flag low / -8%, target +20/+30%."""
import sys, numpy as np, pandas as pd
sys.path.insert(0, '/home/claude/market-data/study')
from ni_common import load, fwd, evaluate, thin, mfe_mae
P = load(); c = P['a']; H, L, V = P['h'], P['l'], P['v']
F, mkt = fwd(P, hs=(20, 60))
lo40 = c.rolling(40).min(); run = c / lo40 >= 2.0
hi250 = c.rolling(250, min_periods=200).max()
A = c.values; Hv = H.values; Lv = L.values; R = run.values
ev = np.zeros(A.shape, bool); pl1 = np.zeros(A.shape, bool); flaglow = np.full(A.shape, np.nan)
rng = np.random.default_rng(281)
for j in range(A.shape[1]):
    i = 0; n = len(A)
    idxs = np.flatnonzero(R[:, j])
    last_used = -1
    for i0 in idxs:
        if i0 <= last_used: continue
        # run high: max close from i0 up to where the run ends (first 10 days after i0 allowed to extend)
        seg_end = min(i0 + 10, n - 1)
        hpos = i0 + int(np.nanargmax(A[i0:seg_end+1, j])); hv = A[hpos, j]
        done = False
        for k in range(hpos + 3, min(hpos + 26, n)):
            fl = np.nanmin(A[hpos+1:k, j]) if k > hpos + 1 else np.nan
            if not (fl >= 0.75 * hv): break  # flag too deep -> no HTF
            if A[k, j] > hv and k - hpos >= 3:
                ev[k, j] = True; flaglow[k, j] = fl; done = True; break
        # placebo: random day in 60d after run high
        cand = np.arange(hpos + 1, min(hpos + 61, n))
        if len(cand): pl1[rng.choice(cand), j] = True
        last_used = hpos + 60
EV = pd.DataFrame(ev, index=c.index, columns=c.columns); PL1 = pd.DataFrame(pl1, index=c.index, columns=c.columns)
bo52 = thin((c >= hi250) & (c.shift(1) < hi250.shift(1)), 20)
print('HTF events', int(EV.values.sum()), 'placebo1', int(PL1.values.sum()))
rows = evaluate(EV, F, 'HTF_breakout', hs=(20, 60), placebo=PL1)
rows += evaluate(EV, F, 'HTF_vs_52wHbo', hs=(20, 60), placebo=bo52)
rng10 = (H.rolling(10).max() - L.rolling(10).min()) / c
r1, r2, r3 = rng10.shift(20), rng10.shift(10), rng10
vcp_setup = (c.shift(1) >= 0.95 * hi250.shift(1)) & (r1 > r2) & (r2 > r3) & (r3 < 0.08) & (V.rolling(10).mean() < V.rolling(50).mean())
vcp = thin(vcp_setup.shift(1, fill_value=False) & (c > H.shift(1).rolling(30).max()), 20)
print('VCP events', int(vcp.values.sum()))
rows += evaluate(vcp, F, 'VCP_breakout', hs=(20, 60), placebo=bo52)
T = pd.DataFrame(rows); pd.set_option('display.width', 250)
cols = ['study', 'h', 'era', 'n', 'dates', 'excess', 'excess_med', 'win_vs_mkt', 'raw_net', 'raw_win', 't_dates', 'placebo_excess', 'vs_placebo']
print(T[[x for x in cols if x in T]].to_string(index=False)); T.to_csv('r281_table.csv', index=False)
print('MFE/MAE 20d HTF', mfe_mae(P, EV, 20), 'VCP', mfe_mae(P, vcp, 20), '52wHbo', mfe_mae(P, bo52, 20))
def st(ev, s, t, maxd=60, flag=None):
    out = []
    for i, j in zip(*np.nonzero(ev.values)):
        e = A[i, j]; stop = e * (1 - s) if flag is None else max(flag[i, j], e * (1 - 0.15))
        res = None
        for k in range(i + 1, min(i + maxd, len(A) - 1) + 1):
            if np.isnan(Lv[k, j]): continue
            if Lv[k, j] <= stop: res = (stop / e - 1) * 100; break
            if Hv[k, j] >= e * (1 + t): res = t * 100; break
        if res is None:
            k = min(i + maxd, len(A) - 1)
            if np.isnan(A[k, j]): continue
            res = (A[k, j] / e - 1) * 100
        out.append(res - 0.25)
    x = np.array(out); return len(x), round((x > 0).mean() * 100, 1), round(x.mean(), 2), round(x[x > 0].mean() / -x[x <= 0].mean(), 2)
print('style n win% avg_net win/loss')
for nm, e, fl in [('HTF', EV, None), ('HTF flagstop', EV, flaglow), ('VCP', vcp, None), ('52wHbo', bo52, None), ('HTF-placebo1', PL1, None)]:
    for s, t in [(0.08, 0.2), (0.08, 0.3), (0.12, 0.3)]:
        print(nm, f's{int(s*100)} t{int(t*100)}', st(e, s, t, flag=fl))
