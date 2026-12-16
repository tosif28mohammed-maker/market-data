"""r281b: HTF robustness. (1) drop events with any |1d ret|>25% in prior 45d (adj-data glitch guard);
(2) by liquidity of the stock AT EVENT (250d avg turnover rank that day: top/bottom half);
(3) survivorship-free F&O futures panel 2010-26 (same HTF rule on futures close, delisted -> last price); placebo random day 60d after run."""
import sys, glob, numpy as np, pandas as pd
sys.path.insert(0, '/home/claude/market-data/study')
from ni_common import load, fwd, evaluate
def htf(A, rng):
    ev = np.zeros(A.shape, bool); pl = np.zeros(A.shape, bool); n = len(A)
    lo40 = pd.DataFrame(A).rolling(40).min().values; R = A / lo40 >= 2.0
    for j in range(A.shape[1]):
        last = -1
        for i0 in np.flatnonzero(R[:, j]):
            if i0 <= last: continue
            se = min(i0 + 10, n - 1); hp = i0 + int(np.nanargmax(A[i0:se+1, j])); hv = A[hp, j]
            for k in range(hp + 3, min(hp + 26, n)):
                fl = np.nanmin(A[hp+1:k, j])
                if not (fl >= 0.75 * hv): break
                if A[k, j] > hv: ev[k, j] = True; break
            cand = np.arange(hp + 1, min(hp + 61, n))
            if len(cand): pl[rng.choice(cand), j] = True
            last = hp + 60
    return ev, pl
P = load(); c = P['a']; F, mkt = fwd(P, hs=(20, 60))
ev, pl = htf(c.values, np.random.default_rng(281))
EV = pd.DataFrame(ev, index=c.index, columns=c.columns); PL = pd.DataFrame(pl, index=c.index, columns=c.columns)
r1 = c.pct_change(fill_method=None); glitch = (r1.abs() > 0.25).rolling(45, min_periods=1).max().astype(bool)
to = (P['c'] * P['v']).rolling(250, min_periods=100).mean(); trk = to.rank(axis=1, pct=True)
rows = evaluate(EV & ~glitch, F, 'HTF_noglitch', hs=(20, 60), placebo=PL & ~glitch)
rows += evaluate(EV & (trk >= 0.5), F, 'HTF_liq_tophalf', hs=(20, 60), placebo=PL & (trk >= 0.5))
rows += evaluate(EV & (trk < 0.5), F, 'HTF_liq_bottomhalf', hs=(20, 60), placebo=PL & (trk < 0.5))
T = pd.DataFrame(rows); pd.set_option('display.width', 250)
cols = ['study', 'h', 'era', 'n', 'excess', 'excess_med', 'raw_net', 'raw_win', 't_dates', 'placebo_excess', 'vs_placebo']
print(T[T.era.isin(['ALL', '2003-12', '2013-20', '2021-26', 'Nov23-now'])][cols].to_string(index=False))
IDX = ['NIFTY','BANKNIFTY','FINNIFTY','MIDCPNIFTY','NIFTYNXT50','NIFTYIT','NIFTYINFRA','NIFTYPSE','NIFTYMID50','NIFTYCPSE','CNXIT','CNXINFRA','CNXPSE','BANKEX','SENSEX']
Fo = pd.concat([pd.read_csv(f) for f in sorted(glob.glob('/home/claude/nse_hist/fo/*.csv.gz'))]); Fo['date'] = pd.to_datetime(Fo.date)
PX = Fo[~Fo.symbol.isin(IDX)].pivot_table(index='date', columns='symbol', values='fut_close', aggfunc='last').sort_index()
r = PX.pct_change(fill_method=None); r = r.where((r.abs() <= 0.25) | r.isna(), 0.0)
idx = (1 + r.fillna(0)).cumprod().where(PX.notna()); ffi = idx.ffill()
cm = np.log1p(r.mean(axis=1).fillna(0)).cumsum()
e2, p2 = htf(idx.values, np.random.default_rng(2811))
for h in (20, 60):
    fr = (ffi.shift(-h) / idx - 1) * 100; ex = fr.sub(np.expm1(cm.shift(-h) - cm) * 100, axis=0)
    v = ex.values[e2]; pv = ex.values[p2]; v = v[~np.isnan(v)]; pv = pv[~np.isnan(pv)]
    print(f'F&O surv-free HTF h{h}: n {len(v)} excess {v.mean():.2f} med {np.median(v):.2f} | placebo n {len(pv)} {pv.mean():.2f} | diff {v.mean()-pv.mean():.2f}')
dates = idx.index[np.nonzero(e2)[0]]; print('F&O HTF event years', pd.Series(dates.year).value_counts().sort_index().to_dict())
