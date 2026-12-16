"""r284c: IPO listing-high check with REAL listing dates (data/ipo/raw latest *_past.json, NSE past issues list, 1521 rows).
(1) how many mainboard (non-SME) IPOs since 2006 are in our u1000+u2000 panel at all (coverage = survivorship check),
(2) re-run the r284 rule only where our first data day is within 5 sessions of the real listing date; listing-day high from that day."""
import sys, json, glob, numpy as np, pandas as pd
sys.path.insert(0, '/home/claude/market-data/study')
from ni_common import load, fwd, evaluate
L = json.load(open(sorted(glob.glob('/home/claude/market-data/data/ipo/raw/*_past.json'))[-1]))
I = pd.DataFrame(L); I['ld'] = pd.to_datetime(I.listingDate, format='%d-%b-%Y', errors='coerce')
I = I[I.ld.notna() & (I.securityType.str.contains('Equity', na=False))]
sme = I.company.str.contains('SME', case=False, na=False) | I.symbol.str.endswith('-SM', na=False)
print('past issues with listing date', len(I), 'range', I.ld.min().date(), I.ld.max().date())
P = load(); c = P['a']; H = P['h']; raw = P['c']
allsyms = set(c.columns)
import os
panel_all = set(os.path.basename(f)[:-7] for d in ('u1000', 'u2000') for f in glob.glob(f'/home/claude/u500/{d}/daily/*.csv.gz'))
I['in_panel_any'] = I.symbol.isin(panel_all); I['in_liq_panel'] = I.symbol.isin(allsyms)
print('coverage by listing year (share of listed IPOs present in u1000/u2000 files | after liq-D filter):')
print(I.groupby(I.ld.dt.year)[['in_panel_any', 'in_liq_panel']].mean().round(2).T.to_string())
F, mkt = fwd(P, hs=(20, 60))
ev = pd.DataFrame(False, index=c.index, columns=c.columns); pl = ev.copy(); rng = np.random.default_rng(2843); ok = 0
for _, r in I[I.in_liq_panel & (I.ld >= '2006-06-01')].iterrows():
    s = r.symbol; fv = raw[s].first_valid_index()
    if fv is None: continue
    i0 = c.index.get_loc(fv); il = c.index.searchsorted(r.ld)
    if abs(i0 - il) > 5: continue
    ok += 1; lh = H[s].iloc[i0]; seg = c[s].iloc[i0+1:i0+121]; hit = seg[seg > lh]
    if len(hit): ev.loc[hit.index[0], s] = True
    if len(seg) > 5: pl.loc[seg.index[rng.integers(len(seg))], s] = True
print('verified listings used', ok, 'events', int(ev.values.sum()))
to = (P['c'] * P['v']).rolling(60, min_periods=10).mean(); trk = to.rank(axis=1, pct=True)
R = evaluate(ev, F, 'IPO_verified', hs=(20, 60), placebo=pl) + evaluate(ev & (trk >= 0.5), F, 'IPO_verified_liqtop', hs=(20, 60), placebo=pl & (trk >= 0.5))
T = pd.DataFrame(R); pd.set_option('display.width', 250)
print(T[T.era.isin(['ALL', '2013-20', '2021-26', 'Nov23-now'])][['study', 'h', 'era', 'n', 'excess', 'excess_med', 'raw_net', 'raw_win', 't_dates', 'placebo_excess', 'vs_placebo']].to_string(index=False))
