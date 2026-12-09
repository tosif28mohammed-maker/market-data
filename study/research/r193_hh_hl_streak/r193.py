"""r193: auto_test PASS jaanch — AI-7A53BA (5 din lagatar higher high + higher low + higher close -> long, 10 din).
Claude jaanch: close vs next-open entry, upper-circuit jaisa din (close~high) hata kar, same 5d-return control (bina streak),
eras + last 2/4/6 months, stop(streak start low)/target 2R trade style. Numbers sirf is code se."""
import sys, os, numpy as np, pandas as pd
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..'))
import ni_common as c
P = c.load()
O, H, L, A = P['o'], P['h'], P['l'], P['a']
up = (A > A.shift(1)) & (H > H.shift(1)) & (L > L.shift(1))
S = up.copy()
for k in range(1, 5): S &= up.shift(k).fillna(False).astype(bool)
r5 = A / A.shift(5) - 1
nearhigh = A >= H * 0.998                          # close ~ day high (circuit-jaisa, close par khareed mushkil)
mkt = A.pct_change(fill_method=None).where(lambda x: x.abs() < .5).mean(axis=1)
cm = np.log1p(mkt.fillna(0)).cumsum()
def fwd(entry_open, h=10):
    E0 = O.shift(-1) if entry_open else A
    ex = A.shift(-h) / E0 - 1
    ex = ex.where(ex.abs() < 1.5)
    m = np.expm1(cm.shift(-h) - cm)               # close->close mkt (approx for open entry)
    return ex * 100, ex.sub(m, axis=0) * 100
# control: same 5d return decile range, but NOT a streak
ctrl_base = (~S) & (r5 > 0)
q = r5.where(S).stack()
lo, hi = q.quantile(.2), q.quantile(.8)
CTRL = ctrl_base & (r5 >= lo) & (r5 <= hi)
SS = S & (r5 >= lo) & (r5 <= hi)
last = A.index[-1]
periods = [('2003-12', '2003-01-01', '2012-12-31'), ('2013-20', '2013-01-01', '2020-12-31'), ('2021-26', '2021-01-01', '2026-12-31'),
           ('last6m', str((last - pd.DateOffset(months=6)).date()), str(last.date())), ('last4m', str((last - pd.DateOffset(months=4)).date()), str(last.date())),
           ('last2m', str((last - pd.DateOffset(months=2)).date()), str(last.date())), ('ALL', '2003-01-01', '2026-12-31')]
def basket(ev, X):
    v = X.where(ev).mean(axis=1).dropna()
    return v
rows = []
for name, ev in [('streak5', S), ('streak5 r5-mid', SS), ('CONTROL same r5 no-streak', CTRL), ('streak5 not-near-high', S & ~nearhigh)]:
    for eo in (False, True):
        raw, ex = fwd(eo)
        for pn, a, b in periods:
            m = (ev.index >= a) & (ev.index <= b)
            e = ev[m]
            v = basket(e, ex[m]); rw = basket(e, raw[m])
            n_ev = int((e & ex[m].notna()).sum().sum())
            if len(v) < 5: continue
            # non-overlap dates (every 10th signal date) for t
            vv = v.iloc[::10]
            t = vv.mean() / (vv.std() / np.sqrt(len(vv))) if len(vv) > 2 else np.nan
            rows.append(dict(set=name, entry='next_open' if eo else 'close', period=pn, events=n_ev, dates=len(v),
                             net10=round(rw.mean() - c.COST, 2), excess10=round(v.mean(), 2), t_nonoverlap=round(t, 2)))
R = pd.DataFrame(rows); print(R.to_string(index=False))
R.to_csv(os.path.join(os.path.dirname(__file__), 'r193_summary.csv'), index=False)
# trade style: next open entry, stop = streak-start low (low 5 days ago), target 2R, max 20 days
Hv, Lv, Ov, Av = H.values, L.values, O.values, A.values
Sv = (S & ~nearhigh).values; L5 = L.shift(4).values
out = []
T = len(A)
for d, j in zip(*np.where(Sv)):
    if d + 2 >= T: continue
    e = Ov[d + 1, j]; st = L5[d, j]
    if not (np.isfinite(e) and np.isfinite(st)) or st >= e: continue
    risk = e - st; tg = e + 2 * risk; res = None
    for k in range(d + 1, min(d + 21, T)):
        if not np.isfinite(Lv[k, j]): break
        if Lv[k, j] <= st: res = ('stop', st / e - 1); break
        if Hv[k, j] >= tg: res = ('target', tg / e - 1); break
    if res is None:
        k = min(d + 20, T - 1)
        if not np.isfinite(Av[k, j]): continue
        res = ('time', Av[k, j] / Av[d, j] * (Av[d, j] / e) - 1) if False else ('time', A.values[k, j] / A.values[d + 1, j] * (A.values[d+1, j] / e) - 1)
    out.append((A.index[d], res[0], res[1] * 100 - c.COST, risk / e * 100))
Tdf = pd.DataFrame(out, columns=['date', 'exit', 'ret', 'risk_pct'])
Tdf = Tdf[Tdf.ret.abs() < 150]
def summ(x, lab):
    w = x[x.ret > 0]; l = x[x.ret <= 0]
    return dict(period=lab, n=len(x), target_hit=round((x.exit == 'target').mean() * 100, 1), win=round(len(w) / len(x) * 100, 1),
                avg_win=round(w.ret.mean(), 2), avg_loss=round(l.ret.mean(), 2), avg=round(x.ret.mean(), 2), med_risk=round(x.risk_pct.median(), 1))
tr = [summ(Tdf[(Tdf.date >= a) & (Tdf.date <= b)], pn) for pn, a, b in periods if len(Tdf[(Tdf.date >= a) & (Tdf.date <= b)]) > 10]
# risk buckets
for lo_, hi_ in [(0, 5), (5, 8), (8, 100)]:
    x = Tdf[(Tdf.risk_pct > lo_) & (Tdf.risk_pct <= hi_)]
    if len(x) > 10: tr.append(summ(x, f'risk {lo_}-{hi_}%'))
TR = pd.DataFrame(tr); print(TR.to_string(index=False))
TR.to_csv(os.path.join(os.path.dirname(__file__), 'r193_trades.csv'), index=False)
