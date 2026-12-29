"""r519b (29 Dec 2026) — r519 ka akela PASS (RSI2<10 & close>200 DMA, nikas close>5 SMA ya 10 din, U500, 10 saude, 6-mah momentum se chunav) ko
har taraf se todne ki koshish (Tosif: '100% har taraf se verify'). Pehle likha: base tabhi 'pakka-umeedwar' jab
 (1) chunav RANDOM karne par bhi EW se upar (sirf momentum-chunav ka jaadu nahi), (2) kharch +0.3% aur +0.5% par bhi DEV/VAL/HOLD > EW,
 (3) paas ke number (RSI2 5/15/20/30, SMA3/10, slots 5/20, U200/U300/U800) zyadatar > EW (plateau, ek nukila number nahi),
 (4) top 1% saude hata ke bhi > EW (kuch galat bhaav/bade jhatke par tika nahi), (5) har saal ka hisaab: kitne saal EW se aage.
Out: r519b_grid.csv, r519b_years.csv, RESULT_b.md"""
import os, sys, time, numpy as np, pandas as pd, warnings; warnings.filterwarnings('ignore')
H = os.path.dirname(os.path.abspath(__file__)); RT = os.path.abspath(H + '/../../..')
sys.path.insert(0, RT + '/study/champion'); import surv_ohlc
P = surv_ohlc.load(); C = P['c'].astype('float64'); Hh = P['h'].astype('float64'); Lo = P['l'].astype('float64'); O = P['o'].astype('float64'); V = P['v'].astype('float64'); ON = P['on']
ix = C.index; n, m = C.shape
nf = pd.read_csv(RT + '/data/NIFTY.csv', parse_dates=['date']).drop_duplicates('date').set_index('date').sort_index().close.reindex(ix).ffill()
gate200 = (nf > nf.rolling(200, min_periods=150).mean()).values
turn = (C * V).where(ON).rolling(120, min_periods=60).median(); rkn = np.nan_to_num(turn.rank(axis=1, ascending=False).values, nan=1e9)
def rsi(x, k):
    d = x.diff(); up = d.clip(lower=0).ewm(alpha=1 / k, adjust=False, min_periods=k).mean(); dn = (-d.clip(upper=0)).ewm(alpha=1 / k, adjust=False, min_periods=k).mean()
    return 100 - 100 / (1 + up / dn.replace(0, np.nan))
R2 = rsi(C, 2).values; R3 = rsi(C, 3).values
SMA = {k: C.rolling(k, min_periods=k).mean().values for k in (3, 5, 10, 100, 200)}
lock = ((C >= Hh * 0.999) & (C.pct_change() >= 0.045)).values
Cv, Ov, ONv = C.values, O.values, ON.values; MOM6 = (C / C.shift(126) - 1).values; TURN = np.nan_to_num(turn.values)
rg = np.random.default_rng(7)
def run(thr=10, ex=5, maxd=10, slots=10, ur=500, pick='mom', extra=0.0, trend=200, gate=False, rsiv=None, entry='open'):
    RS = R2 if rsiv is None else rsiv
    U = (rkn <= ur) & ONv
    S = U & ONv & ~lock & (RS < thr) & ((Cv > SMA[trend]) if trend else True)
    cost = np.where(rkn <= 100, 0.003, 0.005) + extra
    cash = 1.0; pos = {}; curve = np.full(n, np.nan); tr = []; tdays = []
    for i in range(201, n):
        for j in list(pos):
            p = pos[j]; c = Cv[i, j]; px = None
            if not ONv[i, j]:
                if i - p['lo'] > 5: px = c
            else:
                p['lo'] = i
                if c > SMA[ex][i, j] or i - p['i0'] >= maxd: px = c
            if px is not None:
                cash += p['sh'] * px * (1 - p['cs'] / 2); tr.append(px / p['e'] * (1 - p['cs']) - 1); tdays.append(i); del pos[j]
        k = slots - len(pos)
        if k > 0 and (not gate or gate200[i - 1]):
            cand = [j for j in np.where(S[i - 1])[0] if j not in pos and ONv[i, j] and Ov[i, j] > 0]
            if cand:
                if pick == 'mom': cand = [cand[q] for q in np.argsort(-np.nan_to_num(MOM6[i - 1, cand], nan=-9))[:k]]
                elif pick == 'rand': cand = list(rg.choice(cand, size=min(k, len(cand)), replace=False))
                elif pick == 'lowrsi': cand = [cand[q] for q in np.argsort(np.nan_to_num(RS[i - 1, cand], nan=99))[:k]]
                elif pick == 'liq': cand = [cand[q] for q in np.argsort(-TURN[i - 1, cand])[:k]]
                E = cash + sum(pp['sh'] * Cv[i - 1, jj] for jj, pp in pos.items())
                for j in cand:
                    amt = min(E / slots, cash)
                    if amt <= 0: break
                    o = Ov[i, j] if entry == 'open' else Cv[i, j]
                    pos[j] = dict(sh=amt * (1 - cost[i, j] / 2) / o, e=o, i0=i, cs=cost[i, j], lo=i); cash -= amt
        curve[i] = cash + sum(p['sh'] * Cv[i, j] for j, p in pos.items())
    return pd.Series(curve, index=ix).ffill(), np.array(tr), np.array(tdays)
def cagr(cv, a, b):
    x = cv[(cv.index >= a) & (cv.index <= b)].dropna()
    if len(x) < 100: return np.nan, np.nan
    y = (x.index[-1] - x.index[0]).days / 365.25; return round(((x.iloc[-1] / x.iloc[0]) ** (1 / y) - 1) * 100, 1), round((x / x.cummax() - 1).min() * 100, 1)
PER = [('DEV', '2004-01-01', '2016-12-31'), ('VAL', '2017-01-01', '2021-12-31'), ('HOLD', '2022-01-01', '2030-01-01')]
ret = C.pct_change().where(ON).values; EW = {}
for ur in (100, 200, 300, 500, 800):
    e = np.nanmean(np.where(np.roll(rkn <= ur, 1, 0), ret, np.nan), axis=1); e[:201] = 0; EW[ur] = pd.Series(np.cumprod(1 + np.nan_to_num(e)), index=ix)
nfv = nf.dropna(); EW['NIFTY'] = nfv / nfv.iloc[0]
V_ = [('BASE', {}), ('pick=rand', dict(pick='rand')), ('pick=lowrsi', dict(pick='lowrsi')), ('pick=liq', dict(pick='liq')),
      ('cost+0.3', dict(extra=0.003)), ('cost+0.5', dict(extra=0.005)), ('cost+1.0', dict(extra=0.010)),
      ('rsi2<5', dict(thr=5)), ('rsi2<15', dict(thr=15)), ('rsi2<20', dict(thr=20)), ('rsi2<30', dict(thr=30)), ('rsi3<15', dict(thr=15, rsiv=R3)),
      ('exit sma3', dict(ex=3)), ('exit sma10', dict(ex=10)), ('maxd 5', dict(maxd=5)), ('maxd 20', dict(maxd=20)),
      ('slots 5', dict(slots=5)), ('slots 20', dict(slots=20)), ('U100', dict(ur=100)), ('U200', dict(ur=200)), ('U300', dict(ur=300)), ('U800', dict(ur=800)),
      ('trend 100', dict(trend=100)), ('no trend', dict(trend=0)), ('gate nifty200', dict(gate=True)), ('entry next close', dict(entry='close')),
      ('pick=rand cost+0.3', dict(pick='rand', extra=0.003)), ('U100 cost+0.3', dict(ur=100, extra=0.003))]
rows = []; yrs = None; base_tr = None; t0 = time.time()
for nm, kw in V_:
    cv, tr, td = run(**kw); ur = kw.get('ur', 500); r = dict(variant=nm, trades=len(tr), win=round((tr > 0).mean() * 100, 1), avg=round(tr.mean() * 100, 2))
    for p, a, b in PER:
        g, dd = cagr(cv, a, b); ge, _ = cagr(EW[ur], a, b); r[p] = g; r[p + '_EW'] = ge; r[p + '_dd'] = dd
    r['beats_EW_all3'] = all(r[p] > r[p + '_EW'] for p, _, _ in PER); rows.append(r); print(r, round(time.time() - t0), flush=True)
    if nm == 'BASE':
        base_tr = tr; y = cv.resample('YE').last().pct_change() * 100; ye = EW[500].resample('YE').last().pct_change() * 100; yn = EW['NIFTY'].resample('YE').last().pct_change() * 100
        yrs = pd.DataFrame({'RSI2_base': y.round(1), 'EW500': ye.round(1), 'NIFTY': yn.round(1)}).dropna(how='all')
        # top 1% saude hata ke: har saude ka avg + ginti se seedha andaza
        q = np.quantile(tr, 0.99); trim = tr[tr < q]
        r_trim = dict(variant='BASE bina top 1% saude (avg se)', trades=len(trim), win=round((trim > 0).mean() * 100, 1), avg=round(trim.mean() * 100, 2))
        big = np.sort(tr)[-10:] * 100
G = pd.DataFrame(rows); G.to_csv(H + '/r519b_grid.csv', index=False); yrs.to_csv(H + '/r519b_years.csv')
L = ['# r519b — RSI2 dip-kharid (200 DMA upar) ko har taraf se todne ki koshish', '', 'EW = usi universe ke sab share barabar (roz). Kharch base 0.3/0.5% round-trip.', '',
     '```', G.to_string(index=False), '```', '', f"Variant jo teeno daur me EW se aage: {int(G.beats_EW_all3.sum())} / {len(G)}", '',
     f"Top 1% saude hata ke: avg {r_trim['avg']}% / saude (base {G.iloc[0]['avg']}%). Sabse bade 10 saude %: {np.round(big, 1).tolist()}", '',
     '## Saal-dar-saal (%)', '```', yrs.to_string(), '```', '', f"Base EW500 se aage saal: {(yrs.RSI2_base > yrs.EW500).sum()} / {yrs.RSI2_base.notna().sum()}"]
open(H + '/RESULT_b.md', 'w').write('\n'.join(L) + '\n'); print('\n'.join(L))
