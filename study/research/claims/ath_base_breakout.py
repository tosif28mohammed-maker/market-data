# ROBOT
"""AI-5BFF5D (monthly multi-year base ATH breakout) + AI-13F158 (weekly failed-breakout
recovery ATH re-breakout). Source: Groww YouTube KE1YPxoCiwg.
Universe u1000+u2000 (liquidity D dropped), adj prices, cost 0.25%, 2003-26.
ATH = highest high since data start (2002-07) -> need >=5y history before signal.
Forward: excess vs equal-weight market. Trade: stop = breakout-bar low, target 2R, max 250d;
also fixed +20/-10. Controls: fresh ATH (base 2-12 m / no drawdown pattern).
"""
import sys, os, numpy as np, pandas as pd
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..'))
from ni_common import load, fwd, ERAS, COST

P = load()
a, h, l = P['a'], P['h'], P['l']
F, mkt = fwd(P, hs=(60, 120, 250))
dates = a.index


def trade(sym, d0, stop, tgt, maxd=250):
    i = dates.get_loc(d0)
    hh = h[sym].values[i + 1:i + 1 + maxd]; ll = l[sym].values[i + 1:i + 1 + maxd]
    aa = a[sym].values[i + 1:i + 1 + maxd]
    e = a[sym].values[i]
    for k in range(len(hh)):
        if np.isnan(ll[k]):
            continue
        if ll[k] <= stop:
            return 'stop', (stop / e - 1) * 100 - COST
        if hh[k] >= tgt:
            return 'tgt', (tgt / e - 1) * 100 - COST
    v = aa[~np.isnan(aa)]
    return 'time', ((v[-1] / e - 1) * 100 - COST) if len(v) else np.nan


rows = []
# ---------- monthly (AI-5BFF5D)
me = a.resample('ME').last()
mh = h.resample('ME').max(); ml = l.resample('ME').min()
dmap = pd.Series(dates, index=dates).resample('ME').last()  # month-end trading date
for s in a.columns:
    c = me[s]; H = mh[s]; L = ml[s]
    ok = c.notna()
    if ok.sum() < 72:
        continue
    first = c[ok].index[0]
    pmax = H.shift(1).cummax()
    # month index where prior max set
    idx = np.arange(len(H)); hv = H.values
    setat = np.full(len(H), -1); best = -np.inf; bi = -1
    for k in range(len(H)):
        setat[k] = bi
        if not np.isnan(hv[k]) and hv[k] > best:
            best, bi = hv[k], k
    cv = c.values; pv = pmax.values
    for k in range(1, len(H)):
        if np.isnan(cv[k]) or np.isnan(pv[k]) or setat[k] < 0:
            continue
        if (H.index[k] - first).days < 5 * 365:
            continue
        if cv[k] > pv[k] and (np.isnan(cv[k - 1]) or cv[k - 1] <= pv[k - 1]):
            base = k - setat[k]
            depth = 1 - np.nanmin(L.values[setat[k]:k]) / pv[k] if k > setat[k] else 0
            d0 = dmap.iloc[k]
            if d0 not in F[60][0].index or pd.isna(a.at[d0, s]):
                continue
            e = a.at[d0, s]; stop = L.values[k]
            r = {'tf': 'M', 'sym': s, 'date': d0, 'base_m': base, 'depth': depth}
            for hz in (60, 120, 250):
                r[f'x{hz}'] = F[hz][1].at[d0, s] - COST
            if stop < e:
                o, p = trade(s, d0, stop, e + 2 * (e - stop)); r['o2R'], r['p2R'] = o, p
                r['risk'] = (1 - stop / e) * 100
            o, p = trade(s, d0, e * 0.9, e * 1.2); r['o20'], r['p20'] = o, p
            rows.append(r)

# ---------- weekly (AI-13F158)
wk = a.resample('W-FRI').last(); wh = h.resample('W-FRI').max(); wl = l.resample('W-FRI').min()
dmw = pd.Series(dates, index=dates).resample('W-FRI').last()
for s in a.columns:
    c = wk[s].values; H = wh[s].values; L = wl[s].values
    ok = ~np.isnan(c)
    if ok.sum() < 260:
        continue
    f0 = np.argmax(ok)
    best = -np.inf; bi = -1
    for k in range(len(c)):
        if bi >= 0 and k - f0 >= 156 and not np.isnan(c[k]) and c[k] > best and (k == 0 or np.isnan(c[k - 1]) or c[k - 1] <= best):
            seg = L[bi + 1:k]
            if len(seg) >= 8 and np.isfinite(np.nanmin(seg)):
                dd = 1 - np.nanmin(seg) / best
                tr = bi + 1 + int(np.nanargmin(seg))
                fail = False
                for j in range(tr + 1, k - 3):
                    if H[j] >= 0.97 * best and c[j] < best:
                        fail = True; break
                d0 = dmw.iloc[k]
                if not pd.isna(d0) and not pd.isna(a.at[d0, s]):
                    e = a.at[d0, s]; stop = np.nanmin(L[max(k - 4, 0):k + 1])
                    r = {'tf': 'W', 'sym': s, 'date': d0, 'base_m': (k - bi) / 4.33, 'depth': dd, 'fail': fail}
                    for hz in (60, 120, 250):
                        r[f'x{hz}'] = F[hz][1].at[d0, s] - COST
                    if stop < e:
                        o, p = trade(s, d0, stop, e + 2 * (e - stop)); r['o2R'], r['p2R'] = o, p
                        r['risk'] = (1 - stop / e) * 100
                    o, p = trade(s, d0, e * 0.9, e * 1.2); r['o20'], r['p20'] = o, p
                    rows.append(r)
        if not np.isnan(H[k]) and H[k] > best:
            best, bi = H[k], k

R = pd.DataFrame(rows)
R.to_csv(os.path.join(os.path.dirname(__file__), 'ath_base_breakout.csv'), index=False)


def summ(g, name):
    out = [name, len(g)]
    for hz in (60, 120, 250):
        out.append(round(g[f'x{hz}'].mean(), 2))
    out.append(round(g.x120.median(), 2))
    t = g.dropna(subset=['o2R'])
    out += [round((t.o2R == 'tgt').mean() * 100, 1), round(t.p2R.mean(), 2), round(t.risk.median(), 1)]
    out += [round((g.o20 == 'tgt').mean() * 100, 1), round(g.p20.mean(), 2)]
    return out


cols = ['group', 'n', 'x60', 'x120', 'x250', 'med120', 'hit2R', 'avg2R', 'risk%', 'hit20/10', 'avg20/10']
for tf in ('M', 'W'):
    G = R[R.tf == tf]
    print('\n=== timeframe', tf, 'all eras')
    if tf == 'M':
        groups = [('base 1-12m (control)', G.base_m <= 12), ('base 12-24m', (G.base_m > 12) & (G.base_m <= 24)),
                  ('base >24m', G.base_m > 24), ('base >60m', G.base_m > 60),
                  ('base>24 & depth>=40%', (G.base_m > 24) & (G.depth >= 0.4))]
    else:
        groups = [('all ATH re-break', G.base_m > 0), ('dd<25% (control)', G.depth < 0.25),
                  ('dd>=25% no-fail', (G.depth >= 0.25) & (~G.fail.astype(bool))),
                  ('dd>=25% + failed attempt (CLAIM)', (G.depth >= 0.25) & (G.fail.astype(bool))),
                  ('dd 25-45% + failed', (G.depth >= 0.25) & (G.depth < 0.45) & (G.fail.astype(bool)))]
    print(pd.DataFrame([summ(G[m], n) for n, m in groups], columns=cols).to_string(index=False))
    claim = groups[3][1] if tf == 'M' else groups[3][1]
    ctrl = groups[0][1] if tf == 'M' else groups[1][1]
    for en, a0, a1 in ERAS:
        E = G[(G.date >= a0) & (G.date <= a1)]
        c1 = claim.loc[E.index]; c0 = ctrl.loc[E.index]
        print(en, 'CLAIM', summ(E[c1], '')[1:], '| CTRL', summ(E[c0], '')[1:])
    # last 2/4/6 months (signals; horizons incomplete -> only 60d where available)
    for m in (6, 12, 24):
        E = G[G.date >= dates[-1] - pd.DateOffset(months=m)]
        print(f'last {m}m signals: claim n={claim.loc[E.index].sum()} ctrl n={ctrl.loc[E.index].sum()}',
              'claim x60', round(E[claim.loc[E.index]].x60.mean(), 2), 'ctrl x60', round(E[ctrl.loc[E.index]].x60.mean(), 2))
