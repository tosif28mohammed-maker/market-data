"""Scratch (d06 guardrail): RSI2 dip paper (r519 BASE) with/without the 5 fail_why filters on survfree panel, portfolio sim, DEV/VAL/HOLD."""
import sys, numpy as np, pandas as pd
sys.path.insert(0, '/home/claude/market-data/scripts'); import fail_why as fw
C = fw.C; Cv = fw.Cv; Ov = fw.Ov; ix = fw.ix; T, N = fw.T, fw.N; rk = fw.rk; ON = fw.ONM
d = C.diff(); up = d.clip(lower=0).ewm(alpha=.5, adjust=False, min_periods=2).mean(); dn = (-d.clip(upper=0)).ewm(alpha=.5, adjust=False, min_periods=2).mean()
R2 = (100 - 100 / (1 + up / dn.replace(0, np.nan))).values
S200 = C.rolling(200, min_periods=200).mean().values; S5 = C.rolling(5, min_periods=5).mean().values; MOM = (C / C.shift(126) - 1).values
SIG = (rk <= 500) & (Cv > S200) & (R2 < 10) & ON
F = fw.FEAT; disc = fw.pidx['DISC']
# quintile cutoffs from DISC signal days
q = {}
for k in F:
    v = F[k][SIG & disc[:, None]]; v = v[np.isfinite(v)]; q[k] = np.quantile(v, [.2, .8])
def bad(i, j, which):
    b = False
    if 'vol' in which: b |= F['volatility_20d_%'][i, j] > q['volatility_20d_%'][1]
    if 'run' in which: b |= F['chaal_20d_%'][i, j] > q['chaal_20d_%'][1]
    if 'gap' in which: b |= F['gap_%'][i, j] < q['gap_%'][0]
    if 'vspike' in which: b |= F['volume_anupaat'][i, j] > q['volume_anupaat'][1]
    if 'vdead' in which: b |= F['volume_anupaat'][i, j] < q['volume_anupaat'][0]
    return bool(b)
def sim(which):
    pos = {}; cash = 1.0; eq = np.ones(T); tr = []
    for i in range(1, T):
        for j in list(pos):
            c = Cv[i, j]
            if not np.isfinite(c) or not ON[i, j]: continue
            p = pos[j]
            if c > S5[i, j] or i - p['i0'] >= 10:
                cash += p['sh'] * c * (1 - p['cs'] / 2); tr.append((p['i0'], c / p['e'] * (1 - p['cs']) - 1)); del pos[j]
        k = 10 - len(pos)
        if k > 0:
            cand = [j for j in np.where(SIG[i - 1])[0] if j not in pos and np.isfinite(Ov[i, j]) and Ov[i, j] > 0 and ON[i, j] and not bad(i - 1, j, which)]
            cand = sorted(cand, key=lambda j: -np.nan_to_num(MOM[i - 1, j], nan=-9))[:k]
            E = cash + sum(p['sh'] * np.nan_to_num(Cv[i - 1, jj], nan=p['e']) for jj, p in pos.items())
            for j in cand:
                amt = min(E / 10, cash)
                if amt <= 1e-9: break
                cs = 0.003 if rk[i - 1, j] <= 100 else 0.005
                pos[j] = dict(i0=i, e=float(Ov[i, j]), sh=amt * (1 - cs / 2) / Ov[i, j], cs=cs); cash -= amt
        eq[i] = cash + sum(p['sh'] * np.nan_to_num(Cv[i, jj], nan=p['e']) for jj, p in pos.items())
    E = pd.Series(eq, index=ix); out = {}
    for p, a, b in fw.PER:
        s = E[(ix >= a) & (ix <= b)]; yrs = (s.index[-1] - s.index[0]).days / 365.25
        dd = (s / s.cummax() - 1).min()
        trp = [r for i0, r in tr if a <= str(ix[i0].date()) <= b]
        out[p] = (round((s.iloc[-1] / s.iloc[0]) ** (1 / yrs) * 100 - 100, 1), round(dd * 100, 1), len(trp), round(100 * np.mean(np.array(trp) > 0), 1), round(100 * np.mean(trp), 3))
    return out
rows = {}
for name, w in [('BASE', ()), ('vol', ('vol',)), ('run', ('run',)), ('gap', ('gap',)), ('vspike', ('vspike',)), ('vdead', ('vdead',)), ('ALL5', ('vol', 'run', 'gap', 'vspike', 'vdead'))]:
    rows[name] = sim(w); print(name, rows[name], flush=True)
print('cutoffs', {k: v.round(3).tolist() for k, v in q.items()})
