"""r519 (29 Dec 2026) — Chart/TA ko USKE asli tareeke se jaancho: entry + NIKAS (stop/trailing) + portfolio + bazaar-mausam (Tosif: 'log TA se kamate hain,
koi bhi safal nahi — hazam nahi hota'). Purani jaanch (idea_factory, group_retest) sirf FIXED 5/20/10 din hold aur 'average share se excess' dekhti thi:
isme trend-follower ka asli hathiyar (ghaata jaldi kaato, munafa daudne do) aur bazaar-timing ka fayda dikhta hi nahi tha.
Pehle se likhe niyam (badle nahi jaayenge):
 Data: survfree panel (delisted sahit), entry = signal din ke AGLE din open; universe = 120-din median turnover rank <=500 (U500) aur <=100 (U100).
 Kharch: round-trip 0.30% (rank<=100) / 0.50% (101-500). Upper-circuit jaisa signal din (close=high & +4.5%) hata.
 Portfolio: max 10 saude, har naya = equity ka 10%; zyada signal ho to 6-mahine momentum se chunav.
 Entry: BO55, BO252, PB20, RSI2, NR7BO, VOLBO, ENGULF50, GCROSS, HHHL5, RANDOM (placebo: roz usi ginti me random U-share).
 Nikas: FIX20 (20 din), ATR (2xATR stop, phir 3xATR trailing, max 250 din), SMA50 (close<SMA50), MR (RSI2 ke liye: close>SMA5 ya 10 din; stop nahi).
 Gate: NONE / NIFTY200 (naya saudा sirf jab Nifty close > 200 DMA).
 Daur: DEV 2004-2016 | VAL 2017-2021 | HOLD 2022-2026 (chunav DEV+VAL par, HOLD sirf report).
 Benchmark: Nifty buy&hold, U500 EW buy&hold (mahine rebalance). PASS = DEV aur VAL dono me CAGR > EW aur > RANDOM same nikas/gate, aur HOLD me bhi > EW.
 Bahu-jaanch: kul config gine jaate hain; RANDOM entry = 'sirf nikas+gate se kitna aata hai' ka placebo.
Run (robot): PANEL data branches clone karke `python study/research/r519_ta_exits/r519.py`  -> RESULT.md, r519_grid.csv"""
import os, sys, time, numpy as np, pandas as pd, warnings; warnings.filterwarnings('ignore')
H = os.path.dirname(os.path.abspath(__file__)); RT = os.path.abspath(H + '/../../..')
sys.path.insert(0, RT + '/study/champion'); import surv_ohlc
P = surv_ohlc.load(); C = P['c'].astype('float64'); Hh = P['h'].astype('float64'); Lo = P['l'].astype('float64'); O = P['o'].astype('float64'); V = P['v'].astype('float64'); ON = P['on']
ix = C.index; cols = C.columns; n, m = C.shape; print('panel', C.shape, ix[0].date(), ix[-1].date(), flush=True)
nf = pd.read_csv(RT + '/data/NIFTY.csv', parse_dates=['date']).drop_duplicates('date').set_index('date').sort_index().close.reindex(ix).ffill()
gate200 = (nf > nf.rolling(200, min_periods=150).mean()).values
turn = (C * V).where(ON).rolling(120, min_periods=60).median(); rk = turn.rank(axis=1, ascending=False).values
rkn = np.nan_to_num(rk, nan=1e9)
sma = lambda x, k: x.rolling(k, min_periods=k).mean()
ema = lambda x, k: x.ewm(span=k, adjust=False, min_periods=k).mean()
def rsi(x, k):
    d = x.diff(); up = d.clip(lower=0).ewm(alpha=1 / k, adjust=False, min_periods=k).mean(); dn = (-d.clip(upper=0)).ewm(alpha=1 / k, adjust=False, min_periods=k).mean()
    return 100 - 100 / (1 + up / dn.replace(0, np.nan))
tr = pd.concat([Hh - Lo, (Hh - C.shift()).abs(), (Lo - C.shift()).abs()]).groupby(level=0).max(); ATR = tr.rolling(14, min_periods=14).mean().values
S200, S50, S5, E20 = sma(C, 200), sma(C, 50), sma(C, 5), ema(C, 20)
R2 = rsi(C, 2); R14 = rsi(C, 14)
rng = Hh - Lo; nr7 = rng <= rng.rolling(7, min_periods=7).min()
up200 = C > S200
lock = ((C >= Hh * 0.999) & (C.pct_change() >= 0.045))
SIG = {
 'BO55': (C > Hh.shift(1).rolling(55, min_periods=55).max()) & up200,
 'BO252': (C > Hh.shift(1).rolling(252, min_periods=200).max()),
 'PB20': up200 & (S50 > S200) & (Lo <= E20) & (C >= E20) & (R14 < 50),
 'RSI2': up200 & (R2 < 10),
 'NR7BO': nr7.shift(1).fillna(False).astype(bool) & (C > Hh.shift(1)) & (C > S50),
 'VOLBO': (V > 3 * V.shift(1).rolling(50, min_periods=40).mean()) & ((C - Lo) >= 0.8 * rng) & (C > Hh.shift(1).rolling(20, min_periods=20).max()),
 'ENGULF50': (C > O) & (C.shift() < O.shift()) & (C >= O.shift()) & (O <= C.shift()) & ((Lo / S50 - 1).abs() < 0.02) & (S50 > S50.shift(10)),
 'GCROSS': (S50 > S200) & (S50.shift() <= S200.shift()),
 'HHHL5': pd.DataFrame(np.logical_and.reduce([(Hh.shift(i) > Hh.shift(i + 1)).values & (Lo.shift(i) > Lo.shift(i + 1)).values for i in range(5)]), index=ix, columns=cols),
}
MOM6 = (C / C.shift(126) - 1).values
Cv, Hv, Lv, Ov, ONv = C.values, Hh.values, Lo.values, O.values, ON.values
S5v, S50v, R2v = S5.values, S50.values, R2.values
rgen = np.random.default_rng(519)

def run(sig, exitk, gate, urank):
    U = (rkn <= urank) & ONv
    S = None if sig is None else (sig.values & U & ~lock.values & ONv)
    if sig is None:  # RANDOM: same avg count as BO55-in-universe
        S = np.zeros((n, m), bool)
        for i in range(n):
            cand = np.where(U[i])[0]
            if len(cand): S[i, rgen.choice(cand, size=min(len(cand), RANDK), replace=False)] = True
    cost = np.where(rkn <= 100, 0.003, 0.005)
    eq = 1.0; cash = 1.0; pos = {}  # j -> dict(sh, entry, stop, peak, i0, cst)
    curve = np.full(n, np.nan); trades = []
    for i in range(201, n):
        # exits
        for j in list(pos):
            p = pos[j]; c, h, l, o = Cv[i, j], Hv[i, j], Lv[i, j], Ov[i, j]; px = None
            if not ONv[i, j] and i - p['last_on'] > 5: px = Cv[i, j]
            elif ONv[i, j]:
                p['last_on'] = i
                if exitk in ('ATR',) and p['stop'] is not None:
                    if o <= p['stop']: px = o
                    elif l <= p['stop']: px = p['stop']
                if px is None:
                    held = i - p['i0']
                    if exitk == 'FIX20' and held >= 20: px = c
                    elif exitk == 'SMA50' and c < S50v[i, j]: px = c
                    elif exitk == 'MR' and (c > S5v[i, j] or held >= 10): px = c
                    elif exitk == 'ATR':
                        if held >= 250: px = c
                        else:
                            p['peak'] = max(p['peak'], c); a = ATR[i, j]
                            if np.isfinite(a): p['stop'] = p['peak'] - 3 * a if p['stop'] is None else max(p['stop'], p['peak'] - 3 * a)
            if px is not None:
                cash += p['sh'] * px * (1 - p['cst'] / 2); trades.append(px / p['entry'] * (1 - p['cst']) - 1); del pos[j]
        # entries at today's open from yesterday's signal
        slots = 10 - len(pos)
        if slots > 0 and (gate == 'NONE' or gate200[i - 1]):
            cand = np.where(S[i - 1])[0]; cand = [j for j in cand if j not in pos and ONv[i, j] and np.isfinite(Ov[i, j]) and Ov[i, j] > 0]
            if cand:
                mm = np.nan_to_num(MOM6[i - 1, cand], nan=-9); cand = [cand[k] for k in np.argsort(-mm)[:slots]]
                mv = sum(pos[j]['sh'] * Cv[i - 1, j] for j in pos); E = cash + mv
                for j in cand:
                    amt = min(E / 10, cash)
                    if amt <= 0: break
                    o = Ov[i, j]; a = ATR[i - 1, j]
                    st = (o - 2 * a) if (exitk == 'ATR' and np.isfinite(a)) else None
                    pos[j] = dict(sh=amt * (1 - cost[i, j] / 2) / o, entry=o, stop=st, peak=o, i0=i, cst=cost[i, j], last_on=i); cash -= amt
        curve[i] = cash + sum(p['sh'] * (Cv[i, j] if np.isfinite(Cv[i, j]) else p['entry']) for j, p in pos.items())
    return pd.Series(curve, index=ix).ffill(), np.array(trades)

def stats(cv, a, b):
    x = cv[(cv.index >= a) & (cv.index <= b)].dropna()
    if len(x) < 100: return np.nan, np.nan
    yrs = (x.index[-1] - x.index[0]).days / 365.25
    return (x.iloc[-1] / x.iloc[0]) ** (1 / yrs) * 100 - 100, (x / x.cummax() - 1).min() * 100
PER = [('DEV', '2004-01-01', '2016-12-31'), ('VAL', '2017-01-01', '2021-12-31'), ('HOLD', '2022-01-01', '2030-01-01')]
# benchmarks
ret = C.pct_change().where(ON).values
BM = {}
for ur in (100, 500):
    U = (rkn <= ur)
    ew = np.nanmean(np.where(np.roll(U, 1, 0), ret, np.nan), axis=1); ew[:201] = 0
    BM[f'EW{ur}'] = pd.Series(np.cumprod(1 + np.nan_to_num(ew)), index=ix)
BM['NIFTY'] = nf / nf.iloc[0]
RANDK = max(1, int(round(np.nanmean(np.where((SIG['BO55'].values & (rkn <= 500)), 1, 0).sum(axis=1)))))
print('RANDK', RANDK, flush=True)
rows = []; t0 = time.time()
plan = []
for ur in (500, 100):
    for gate in ('NONE', 'NIFTY200'):
        for nm in list(SIG) + ['RANDOM']:
            exits = ['MR', 'FIX20'] if nm == 'RSI2' else ['FIX20', 'ATR', 'SMA50']
            if nm == 'RANDOM': exits = ['MR', 'FIX20', 'ATR', 'SMA50']
            for ex in exits: plan.append((nm, ex, gate, ur))
print('configs', len(plan), flush=True)
for nm, ex, gate, ur in plan:
    cv, tr_ = run(SIG.get(nm), ex, gate, ur)
    r = dict(entry=nm, exit=ex, gate=gate, univ=f'U{ur}', trades=len(tr_), win=round((tr_ > 0).mean() * 100, 1) if len(tr_) else np.nan,
             avgwin=round(tr_[tr_ > 0].mean() * 100, 2) if (tr_ > 0).any() else np.nan, avgloss=round(tr_[tr_ <= 0].mean() * 100, 2) if (tr_ <= 0).any() else np.nan)
    for p, a, b in PER:
        cg, dd = stats(cv, a, b); r[p + '_cagr'] = round(cg, 1); r[p + '_dd'] = round(dd, 1)
    rows.append(r); print(r, round(time.time() - t0), flush=True)
G = pd.DataFrame(rows)
for k, cv in BM.items():
    r = dict(entry='BENCH_' + k, exit='-', gate='-', univ='-')
    for p, a, b in PER:
        cg, dd = stats(cv, a, b); r[p + '_cagr'] = round(cg, 1); r[p + '_dd'] = round(dd, 1)
    G = pd.concat([G, pd.DataFrame([r])], ignore_index=True)
G.to_csv(H + '/r519_grid.csv', index=False)
# verdict
L = ['# r519 — TA asli tareeke se (entry + nikas + portfolio + Nifty-mausam), saaf data', '', f'Configs: {len(plan)} (bahu-jaanch: itne me 1-2 tukke se bhi achhe dikh sakte hain). Kharch 0.3/0.5%.', '']
bm = G[G.entry.str.startswith('BENCH')].set_index('entry')
L += ['## Benchmark', '```', bm[[c for c in bm.columns if c.endswith(('_cagr', '_dd'))]].to_string(), '```', '']
T = G[~G.entry.str.startswith('BENCH')].copy()
rnd = T[T.entry == 'RANDOM'].set_index(['exit', 'gate', 'univ'])
def ok(r):
    ew = bm.loc['BENCH_EW' + r.univ[1:]]
    try: rr = rnd.loc[(r.exit, r.gate, r.univ)]
    except KeyError: return 'n/a'
    dv = all(r[p + '_cagr'] > ew[p + '_cagr'] and r[p + '_cagr'] > rr[p + '_cagr'] for p in ('DEV', 'VAL'))
    if not dv: return 'FAIL'
    return 'PASS' if r['HOLD_cagr'] > ew['HOLD_cagr'] else 'FAIL (HOLD me gira)'
T['verdict'] = [ok(r) if r.entry != 'RANDOM' else 'placebo' for r in T.itertuples(index=False) for r in [pd.Series(r._asdict())]]
T.to_csv(H + '/r519_grid.csv', index=False); G = pd.concat([T, G[G.entry.str.startswith('BENCH')]]); G.to_csv(H + '/r519_grid.csv', index=False)
cc = ['entry', 'exit', 'gate', 'univ', 'trades', 'win', 'avgwin', 'avgloss', 'DEV_cagr', 'VAL_cagr', 'HOLD_cagr', 'DEV_dd', 'HOLD_dd', 'verdict']
L += [f"## PASS ({(T.verdict == 'PASS').sum()} / {len(T[T.entry != 'RANDOM'])})", '```', T[T.verdict == 'PASS'][cc].sort_values('HOLD_cagr', ascending=False).to_string(index=False), '```', '',
      '## Placebo (RANDOM entry, wahi nikas/gate) — sirf nikas+gate se kitna', '```', T[T.entry == 'RANDOM'][cc[:-1]].to_string(index=False), '```', '',
      '## Sab (DEV+VAL CAGR se kram)', '```', T.assign(dv=T.DEV_cagr + T.VAL_cagr).sort_values('dv', ascending=False)[cc].head(60).to_string(index=False), '```']
open(H + '/RESULT.md', 'w').write('\n'.join(L) + '\n'); print('\n'.join(L[:40]))
