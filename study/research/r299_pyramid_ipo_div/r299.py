"""r299:
LEF-04 Livermore probe/pyramid vs full size: entries = first close at new 250d high (thin 60d), hold to day 60.
   A full: 100% at entry close. B probe: 20% at entry; if day-3 close < entry -> exit all (loss on 20%); else add 80% at day-3 close; hold to day 60.
   Also C: B but add only if day-3 close >= entry*1.03. Report per-trade return on FULL capital, avg win/loss, win%.
LEF-07 sit tight in bull: Sensex in bull regime (>200DMA & 12m>0): buy-hold until regime off vs 'take +4%, rebuy after 3% reaction' (cash otherwise).
SSS-04 Butler: new listings fall after listing, esp. hot markets: NSE past issues (real listing dates), first-day close -> 60/120/250d excess vs EW; split by Sensex 6m return at listing above/below median.
SSS-05 Butler: sell after dividend increase: dividend per share from adj-factor step (adj/close ratio step x close); event = ex-date where DPS >= 1.2x previous ex-date DPS within 300-450d earlier; fwd 20/60 from ex-day close vs other dividend ex-days.
"""
import sys, json, glob, numpy as np, pandas as pd
sys.path.insert(0, '/home/claude/market-data/study')
from ni_common import load, fwd, evaluate, thin
P = load(); a = P['a']; c = P['c']; H = P['h']
F, mkt = fwd(P, hs=(20, 60, 120, 250))
out = []
def Pp(s): print(s); out.append(s)
# LEF-04
ath = (a > a.rolling(250, min_periods=250).max().shift(1))
ev = thin(ath, 60)
A = a.values; rows = []
for j in range(a.shape[1]):
    col = A[:, j]
    for i in np.flatnonzero(ev.values[:, j]):
        if i + 60 >= len(col) or np.isnan(col[i + 60]) or np.isnan(col[i + 3]): continue
        e = col[i]; d3 = col[i + 3]; e60 = col[i + 60]
        full = (e60 / e - 1) * 100 - 0.25
        if d3 < e: probe = 0.2 * ((d3 / e - 1) * 100 - 0.25); probe3 = probe
        else:
            probe = 0.2 * ((e60 / e - 1) * 100) + 0.8 * ((e60 / d3 - 1) * 100) - 0.25
            probe3 = probe if d3 >= e * 1.03 else 0.2 * ((d3 / e - 1) * 100 - 0.25)
        rows.append((a.index[i], full, probe, probe3))
T = pd.DataFrame(rows, columns=['d', 'full', 'probe', 'probe3']).set_index('d').sort_index()
for k in ['full', 'probe', 'probe3']:
    x = T[k]; w = x > 0
    eras = ' '.join(f"{a_}:{x.loc[a_:b_].mean():+.2f}" for a_, b_ in [('2003', '2012'), ('2013', '2020'), ('2021', '2026')])
    Pp(f'LEF-04 {k}: n{len(x)} avg {x.mean():+.2f}% (on full capital) win {w.mean()*100:.0f}% avgW {x[w].mean():+.2f} avgL {x[~w].mean():+.2f} W/L {x[w].mean()/-x[~w].mean():.2f} p5 {x.quantile(.05):+.1f} | {eras}')
Pp(f'  probe: share stopped at day3 {(T.probe.abs() < 5).mean()*100:.0f}% (approx); capital-time used lower for probe')
# LEF-07
S = pd.read_csv('/home/claude/market-data/data/global/IN_SENSEX.csv', parse_dates=['date']).set_index('date').close
S = S[S > 0]
bull = (S > S.rolling(200).mean()) & (S / S.shift(250) > 1)
rS = S.pct_change().fillna(0)
hold = (1 + rS * bull.shift(1).fillna(False)).prod()
# swing: in bull only, start long; sell when +4% from entry; rebuy when 3% below the sell price or regime... (cash 0)
pos = False; eq = 1.0; entry = None; sellp = None; vals = []
for i in range(1, len(S)):
    if pos: eq *= (1 + rS.iloc[i])
    b = bool(bull.iloc[i])
    if pos:
        if not b: pos = False
        elif S.iloc[i] >= entry * 1.04: pos = False; sellp = S.iloc[i]; eq *= (1 - 0.0005)
    else:
        if b and (sellp is None or S.iloc[i] <= sellp * 0.97 or S.iloc[i] >= sellp * 1.10):
            pos = True; entry = S.iloc[i]; sellp = None; eq *= (1 - 0.0005)
    vals.append(eq)
yrs = len(S) / 250
Pp(f'\nLEF-07 Sensex {S.index[0].date()}-{S.index[-1].date()}: bull-regime buy-hold growth x{hold:.2f} ({(hold**(1/yrs)-1)*100:.1f}%/yr) vs take-4%/rebuy-3% x{eq:.2f} ({(eq**(1/yrs)-1)*100:.1f}%/yr); buy-hold always x{S.iloc[-1]/S.iloc[0]:.2f}')
# SSS-04
L = json.load(open(sorted(glob.glob('/home/claude/market-data/data/ipo/raw/*_past.json'))[-1]))
I = pd.DataFrame(L); I['ld'] = pd.to_datetime(I.listingDate, format='%d-%b-%Y', errors='coerce')
I = I[I.ld.notna() & I.securityType.str.contains('Equity', na=False)]
I = I[~(I.company.str.contains('SME', case=False, na=False) | I.symbol.str.endswith('-SM', na=False))]
heat = (S / S.shift(126) - 1).reindex(a.index).ffill()
med = heat.loc['2006':].median()
rows = []
for _, r in I[I.symbol.isin(a.columns) & (I.ld >= '2006-06-01')].iterrows():
    s = r.symbol; fv = c[s].first_valid_index()
    if fv is None: continue
    i0 = a.index.get_loc(fv)
    if abs(i0 - a.index.searchsorted(r.ld)) > 5: continue
    row = dict(sym=s, d=fv, hot=heat.iloc[i0] > med)
    for h in (60, 120, 250):
        row[h] = F[h][1][s].iloc[i0]
    rows.append(row)
T = pd.DataFrame(rows)
Pp(f'\nSSS-04 IPO (verified listing, panel survivors {len(T)}) from first-day close excess vs EW: ' + ' '.join(f'{h}d {T[h].mean():+.1f} (med {T[h].median():+.1f}, n{T[h].notna().sum()})' for h in (60, 120, 250)))
for hv, g in T.groupby('hot'):
    Pp(f'   hot={hv}: ' + ' '.join(f'{h}d {g[h].mean():+.1f} (med {g[h].median():+.1f})' for h in (60, 120, 250)) + f' n{len(g)}')
Pp('   NOTE: panel covers only 81-92% of listed IPOs (r284c); missing ones likely worse -> true numbers lower')
# SSS-05
ratio = a / c; step = ratio / ratio.shift(1)
divd = (step > 1.002) & (step < 1.2)
dps = ((step - 1) * c.shift(1)).where(divd)  # approx dividend amount in price units (adj factor step x prior close)
evd = pd.DataFrame(False, index=a.index, columns=a.columns); other = evd.copy()
D = dps.values
for j in range(a.shape[1]):
    idx = np.flatnonzero(~np.isnan(D[:, j]))
    for k, i in enumerate(idx):
        prev = [p for p in idx[:k] if 250 <= i - p <= 450]
        if not prev: continue
        if D[i, j] >= 1.2 * D[prev[-1], j]: evd.iat[i, j] = True
        else: other.iat[i, j] = True
Pp(f'\nSSS-05 dividend-increase ex-days {int(evd.sum().sum())}, other dividend ex-days {int(other.sum().sum())}')
R = pd.DataFrame(evaluate(evd, F, 'SSS-05', hs=(20, 60, 120), placebo=other))
R = R[R.era.isin(['ALL', '2003-12', '2013-20', '2021-26'])]
Pp(R[['h', 'era', 'n', 'excess', 'excess_med', 'raw_net', 't_dates', 'placebo_excess', 'vs_placebo']].to_string(index=False))
open('/home/claude/market-data/study/research/r299_pyramid_ipo_div/r299_out.txt', 'w').write('\n'.join(out))
# r299b: what did the day-3-stopped trades do afterwards (day3->day60), vs kept?
rows = []
for j in range(a.shape[1]):
    col = A[:, j]
    for i in np.flatnonzero(ev.values[:, j]):
        if i + 60 >= len(col) or np.isnan(col[i + 60]) or np.isnan(col[i + 3]): continue
        m60 = F[60][1].iat[i, j]
        rows.append((col[i + 3] < col[i], (col[i + 60] / col[i + 3] - 1) * 100))
Q = pd.DataFrame(rows, columns=['stopped', 'd3_60'])
Pp(f'r299b day3->day60 raw return: stopped (d3<entry) {Q[Q.stopped].d3_60.mean():+.2f} (n{Q.stopped.sum()}) vs kept {Q[~Q.stopped].d3_60.mean():+.2f}; capital-days probe ~{(0.2*3*Q.stopped.mean() + (0.2*60+0.8*57)*(~Q.stopped).mean()):.0f} vs full 60')
open('/home/claude/market-data/study/research/r299_pyramid_ipo_div/r299_out.txt', 'w').write('\n'.join(out))
