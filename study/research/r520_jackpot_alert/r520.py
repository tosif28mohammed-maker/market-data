"""r520 (29 Dec 2026) — 'Jackpot' alert (Tosif: 'jab strong possibility ho, ek jhatke me paisa 4 guna — roz nahi, sirf tab'). ASLI option bhaav par.
Data: HF vigneshvi/nifty-options-data NIFTY weekly ATM-10..+10 CE/PE 1-min (Dec 2020-Dec 2025), kachcha data repo me nahi (sirf nateeja).
Pehle jaancha (r359/jackpot_walkforward): akela US-fade disha + ATM option kharid = FAIL (-3.3%/sauda) kyunki theta edge kha jaata hai.
Is baar NIYAM PEHLE LIKHE (badle nahi):
 Vote (sab 9:30 tak ka pata): 
   US  = S&P pichhla din apne 5-saal 10%/90% quantile ke bahar -> fade disha (US gira +1, US chadha -1), warna 0
   ORB = 9:15 open -> 9:30 spot chaal |>=0.15%| ki disha (+1/-1), warna 0
   TRD = Nifty pichhla close 20-din SMA ke upar +1, neeche -1
   VIX = India VIX pichhla close (gate: <=20)
 Setup: J3 = US!=0 aur ORB==US aur TRD==US aur VIX<=20 ('sab ek saath') | J2 = US!=0 aur ORB==US (2 ek saath) | ORB_ONLY (tulna) | US_ONLY (r359 jaisa, 9:30)
 Saude (9:31 open par): 
   OPT  = ATM option kharid, stop premium -40% (minute low), target +150% (2.5x) par nikas, warna 15:15
   SPRD = debit spread: ATM kharid + 2 strike (100 pt) door bech, 15:15 nikas (stop nahi; max ghaata = diya premium)
   FUT  = spot points (futures jaisa), stop 0.5%, 15:15
 Kharch: option 1 tick+Rs40/lot ~ premium ka 1% round-trip; spread 2 taang = 2%; fut 0.03%.
 Daur: DEV 2021-2023 | HOLD 2024-2025. PASS = DEV aur HOLD dono me ausat > 0 aur HOLD me n>=15.
 Jeb (risk) niyam (report): har jackpot saude me poonji ka sirf 2% premium; 10 lagatar haar = -20% (ye dikhaya jaata hai).
Run (robot): HF files /home/runner/hf/opt/NIFTY/WEEK/*.parquet; `python study/research/r520_jackpot_alert/r520.py`"""
import os, glob, numpy as np, pandas as pd
H = os.path.dirname(os.path.abspath(__file__)); RT = os.path.abspath(H + '/../../..')
HF = os.environ.get('HF_OPT', '/home/runner/hf/opt/NIFTY/WEEK')
P = pd.concat([pd.read_parquet(f, columns=['datetime', 'open', 'high', 'low', 'close', 'strike_price', 'spot', 'option_type']) for f in sorted(glob.glob(HF + '/*.parquet'))])
P['t'] = P.datetime + pd.Timedelta(hours=5, minutes=30); P['d'] = P.t.dt.normalize(); P['hm'] = P.t.dt.hour * 100 + P.t.dt.minute; P['ot'] = P.option_type.str[0]
P = P[(P.hm >= 915) & (P.hm <= 1515)].drop_duplicates(['t', 'strike_price', 'ot']).sort_values('t')
print('rows', len(P), P.d.min().date(), P.d.max().date(), flush=True)
days = sorted(P.d.unique()); dset = set(days)
def expiry_of(d):
    wd = 1 if d >= pd.Timestamp('2025-09-01') else 3
    e = d + pd.Timedelta(days=(wd - d.weekday()) % 7)
    while e not in dset and e > d: e -= pd.Timedelta(days=1)
    return e
spot = P.groupby(['d', 'hm']).spot.first()
rd = lambda p: pd.read_csv(p, parse_dates=['date']).dropna(subset=['close']).drop_duplicates('date').set_index('date').sort_index().close
nf = rd(RT + '/data/NIFTY.csv'); vx = rd(RT + '/data/INDIAVIX.csv'); us = rd(RT + '/data/global/US_SP500.csv').pct_change().dropna()
s20 = nf.rolling(20).mean()
G = {k: g for k, g in P.groupby('d')}
rows = []
for d in days:
    d = pd.Timestamp(d); x = G[d]
    try: s0, s30 = float(spot.loc[(d, 915)]), float(spot.loc[(d, 930)])
    except KeyError: continue
    pu = us[us.index < d]
    if not len(pu) or (d - pu.index[-1]).days > 4: continue
    hist = pu[(pu.index >= d - pd.Timedelta(days=1825)) & (pu.index < pu.index[-1])]
    if len(hist) < 750: continue
    mu = pu.iloc[-1]; US = -1 if mu >= hist.quantile(.9) else (1 if mu <= hist.quantile(.1) else 0)
    mv = (s30 / s0 - 1) * 100; ORB = 1 if mv >= 0.15 else (-1 if mv <= -0.15 else 0)
    pn = nf[nf.index < d]; ps = s20[s20.index < d]; pv = vx[vx.index < d]
    if not len(pn) or not len(pv) or not np.isfinite(ps.iloc[-1]): continue
    TRD = 1 if pn.iloc[-1] > ps.iloc[-1] else -1; VIX = float(pv.iloc[-1])
    setups = {'J3': US != 0 and ORB == US and TRD == US and VIX <= 20, 'J2': US != 0 and ORB == US, 'ORB_ONLY': ORB != 0, 'US_ONLY': US != 0}
    side = US if US != 0 else ORB
    if not any(setups.values()) or side == 0: continue
    after = x[x.hm >= 931]
    if not len(after): continue
    sp = float(after.spot.iloc[0]); atm = round(sp / 50) * 50; ot = 'C' if side == 1 else 'P'; far = atm + 100 * side
    def leg(k):
        o = after[(after.ot == ot) & (after.strike_price == k)]
        return o if len(o) >= 100 else None
    a, b = leg(atm), leg(far)
    e = expiry_of(d); dte = int(np.busday_count(d.date(), e.date())) if e >= d else 0
    res = {}
    if a is not None:
        p0 = float(a.open.iloc[0]); stop = p0 * .6; tgt = p0 * 2.5; out = None
        for lo, hi, cl in zip(a.low.values, a.high.values, a.close.values):
            if lo <= stop: out = stop; break
            if hi >= tgt: out = tgt; break
        if out is None: out = float(a.close.iloc[-1])
        res['OPT'] = (out / p0 - 1) * 100 - 1.0; res['OPT_max'] = (a.high.max() / p0 - 1) * 100
        if b is not None:
            m = pd.merge(a[['t', 'open', 'close']], b[['t', 'open', 'close']], on='t', suffixes=('a', 'b'))
            if len(m) >= 100:
                c0 = m.opena.iloc[0] - m.openb.iloc[0]; c1 = m.closea.iloc[-1] - m.closeb.iloc[-1]
                if c0 > 1: res['SPRD'] = (c1 / c0 - 1) * 100 - 2.0; res['SPRD_max_pay'] = 100 / c0
    sp_end = float(x[x.hm <= 1515].spot.iloc[-1]); path = after.drop_duplicates('t').spot.values
    fr = side * (path / sp - 1) * 100; hit = np.where(fr <= -0.5)[0]
    res['FUT'] = (-0.5 if len(hit) else side * (sp_end / sp - 1) * 100) - 0.03
    for k, v in setups.items():
        if v: rows.append(dict(d=d, setup=k, side=side, dte=dte, vix=VIX, **res))
R = pd.DataFrame(rows); R.to_csv(H + '/r520_trades.csv', index=False)
def sm(x, col):
    x = x[col].dropna()
    if not len(x): return dict(n=0)
    lose = (x <= 0).astype(int).values; run = mx = 0
    for v in lose: run = run + 1 if v else 0; mx = max(mx, run)
    return dict(n=len(x), jeet=round((x > 0).mean() * 100), ausat=round(x.mean(), 1), median=round(x.median(), 1), jackpot2x=round((x >= 100).mean() * 100, 1), bura=round(x.min(), 1), lagatar_haar=mx)
L = ['# r520 — Jackpot alert (kai ishaare ek saath) ASLI option bhaav par', '', 'Ikai: OPT/SPRD = premium par %, FUT = Nifty chaal %. DEV 2021-23, HOLD 2024-25.', '']
ver = []
for st in ('J3', 'J2', 'US_ONLY', 'ORB_ONLY'):
    for col in ('OPT', 'SPRD', 'FUT'):
        z = R[R.setup == st]; dv = sm(z[z.d < '2024'], col); ho = sm(z[z.d >= '2024'], col)
        okk = dv.get('n', 0) > 0 and ho.get('n', 0) >= 15 and dv['ausat'] > 0 and ho['ausat'] > 0
        ver.append(dict(setup=st, saude=col, faisla='PASS' if okk else 'FAIL', **{'DEV_' + k: v for k, v in dv.items()}, **{'HOLD_' + k: v for k, v in ho.items()}))
V = pd.DataFrame(ver); V.to_csv(H + '/r520_summary.csv', index=False)
L += ['```', V.to_string(index=False), '```', '']
z = R[R.setup == 'J3']
if len(z):
    L += ['## J3 expiry ke din-baaki (DTE) se', '```', z.groupby('dte')[['OPT', 'SPRD', 'FUT']].agg(['count', 'mean']).round(1).to_string(), '```', '']
L += ['Jeb niyam: jackpot saude me poonji ka max 2% premium; FAIL ho to paper me bhi nahi.']
open(H + '/RESULT.md', 'w').write('\n'.join(L) + '\n'); print('\n'.join(L))
