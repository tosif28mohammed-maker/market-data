"""DEEP SHARE NUMBER LAB (Tosif 29 Dec 2026 raat): "pehle Reliance ya top 5-10 share pakdo, har tarah se khelo — har 40ve din,
har 40ve trading din, bade jump ke beech, chhote jump ke beech, 40/2, 40x2, 40+2, 40-2 ... phir robot se sab share par."
Number-agnostic: har N = 2..400 jaancha jaata hai (number bank ke badlaav se lagbhag har number 'Quran-number' ban jaata hai),
phir jo N walk-forward me tike unka srot number_bank.csv se dikhaya jaata hai.

ANGLES (har share, har N):
  big_up_N   : aakhri BADE UP din (din ka return >= 2 sigma) ke N trading din baad -> agle 5 din ka return (bazaar/apne ausat se)
  big_dn_N   : aakhri BADE DOWN din ke N din baad -> agle 5 din
  big_any_N  : koi bhi bada din (up/down) ke N din baad -> agle 5 din (disha = us bade din ki disha me +)
  small_N    : aakhri 'shaant' din (|r| < 0.25 sigma) ke N din baad
  hi52_N     : 52-hafte ki oonchai ke N din baad;  lo52_N: 52-hafte ke low ke N din baad
  rise_N     : 60-din low se N% upar (gol) -> agle 5 din (chaal N% par rukti?)
  tdom_N     : mahine ka N-va trading din -> us din ka return
  tdoy_N     : saal ka N-va trading din -> us din ka return
  gap_big_N  : do bade dino ke beech N din — kitni baar (histogram peak, padosi se)
WALK-FORWARD: DISC (shuru-2016) me har angle ke top 3 N chuno (|t| sabse bada, n>=30) -> VAL (2017-2024H1) same disha t>=1.5 -> HOLD (2024H2-aaj) report.
PLACEBO: wahi poora chunav, par agle-5-din return ko 250+ din circular khiska ke (anchor aur return ka rishta toota) x 20 -> tukka-survivor gin.
Out: study/quran_numbers/results/deep_*.csv, deep_summary.md
env: SHARES='RELIANCE,HDFCBANK,...' (default: Nifty + 10 bade) ya 'ALL' (survfree panel, PANEL=survfree), NPLAC (20)"""
import os, sys, glob, time, numpy as np, pandas as pd, warnings
warnings.filterwarnings('ignore')
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.environ.get('OUTDIR') or os.path.join(HERE, 'results'); os.makedirs(OUT, exist_ok=True)
NPL = int(os.environ.get('NPLAC', '20')); rng = np.random.default_rng(40)
PER = [('DISC', '1900-01-01', '2016-12-31'), ('VAL', '2017-01-01', '2024-06-30'), ('HOLD', '2024-07-01', '2030-12-31')]
NMAX = 400
DEFAULT = ['NIFTY', 'RELIANCE', 'HDFCBANK', 'ICICIBANK', 'INFY', 'TCS', 'SBIN', 'ITC', 'LT', 'BHARTIARTL', 'HINDUNILVR']
WANT = os.environ.get('SHARES', ','.join(DEFAULT))
def load():
    S = {}
    if WANT == 'ALL':
        sys.path.insert(0, os.path.join(ROOT, 'study', 'champion')); import surv_ohlc
        P = surv_ohlc.load(); C = P['c'].where(P['on'])
        for s in C.columns:
            c = C[s].dropna()
            if len(c) >= 750: S[s] = c.astype(float)
    else:
        for s in WANT.split(','):
            p = f'{ROOT}/data/{s}.csv'
            if not os.path.exists(p): print('nahi mila', s); continue
            d = pd.read_csv(p, parse_dates=['date']).drop_duplicates('date').set_index('date').sort_index()
            c = (d['adj'] if 'adj' in d and d['adj'].notna().mean() > .9 else d['close']).astype(float); S[s] = c[c > 0]
    return S
BANK = pd.read_csv(os.path.join(HERE, 'number_bank.csv'))
ASLI = BANK[BANK['transform'] == 'asli']
def srot(n):
    a = ASLI[ASLI.number == n]
    if len(a): return 'asli: ' + '; '.join(a.base.astype(str).head(3))
    b = BANK[BANK.number == n]
    if len(b): return 'badlaav: ' + '; '.join((b.base.astype(str) + ' ' + b['transform'].astype(str)).head(3))
    return 'bank me nahi'
def days_since(flag):
    out = np.full(len(flag), -1, int); last = -1
    for i, f in enumerate(flag):
        if last >= 0: out[i] = i - last
        if f: last = i
    return out
def angles(c):
    v = c.values; dt = c.index; r = np.r_[np.nan, np.diff(np.log(v))]
    sd = pd.Series(r).rolling(250, min_periods=120).std().shift(1).values; mu = pd.Series(r).rolling(250, min_periods=120).mean().shift(1).values
    z = (r - mu) / sd
    f5 = pd.Series(r).rolling(5).sum().shift(-5).values * 1e4      # t+1..t+5 (bps)
    f5 = f5 - np.nanmean(f5)                                         # apne ausat se
    r1 = (r - np.nanmean(r)) * 1e4                                   # same-day return
    A = {}
    bu, bd = z >= 2, z <= -2; ba = bu | bd; sm = np.abs(z) < 0.25
    A['big_up'] = (days_since(np.nan_to_num(bu)), f5, 1)
    A['big_dn'] = (days_since(np.nan_to_num(bd)), f5, 1)
    sign_last = pd.Series(np.where(bu, 1., np.where(bd, -1., np.nan))).ffill().values
    A['big_any'] = (days_since(np.nan_to_num(ba)), f5 * np.nan_to_num(sign_last), 1)
    A['small'] = (days_since(np.nan_to_num(sm)), f5, 1)
    roll = pd.Series(v)
    A['hi52'] = (days_since((roll == roll.rolling(250, min_periods=120).max()).values), f5, 1)
    A['lo52'] = (days_since((roll == roll.rolling(250, min_periods=120).min()).values), f5, 1)
    rise = np.rint((v / roll.rolling(60, min_periods=40).min().values - 1) * 100); rise = np.where(np.isfinite(rise), rise, -1).astype(int)
    A['rise'] = (rise, f5, 1)
    ym = dt.year * 100 + dt.month
    A['tdom'] = (pd.Series(1, index=dt).groupby(ym).cumsum().values, r1, 0)
    A['tdoy'] = (pd.Series(1, index=dt).groupby(dt.year).cumsum().values, r1, 0)
    perid = np.zeros(len(v), int)
    for i, (p, a, b) in enumerate(PER): perid[(dt >= pd.Timestamp(a)) & (dt <= pd.Timestamp(b))] = i
    # gap between big days (histogram)
    bi = np.where(np.nan_to_num(ba))[0]; gaps = np.diff(bi); gper = perid[bi[1:]] if len(bi) > 1 else np.array([], int)
    return A, perid, (gaps, gper)
def tstats(key, y, perid, shift=0):
    if shift: y = np.roll(y, shift)
    out = []
    for i in range(3):
        m = (perid == i) & (key >= 1) & (key <= NMAX) & np.isfinite(y)
        k = key[m]; yy = y[m]
        n = np.bincount(k, minlength=NMAX + 1).astype(float); s = np.bincount(k, yy, minlength=NMAX + 1); s2 = np.bincount(k, yy * yy, minlength=NMAX + 1)
        with np.errstate(all='ignore'):
            mean = s / n; var = s2 / n - mean ** 2; t = mean / np.sqrt(var / n)
        t[n < 30] = np.nan; out.append((t, n))
    return out
def gap_peaks(gaps, gper):
    out = []
    W_ = {1: 648, 2: 468, 3: 168, 4: -252}
    for i in range(3):
        h = np.bincount(gaps[gper == i], minlength=NMAX + 10)[:NMAX + 10].astype(float); y = np.log(h + .5); e = np.full(NMAX + 1, np.nan)
        for k in range(5, NMAX - 4):
            loc = max(np.exp(sum(w * (y[k - x] + y[k + x]) for x, w in W_.items()) / 2064.) - .5, 0)
            if loc + h[k] >= 5: e[k] = (h[k] - loc) / np.sqrt(loc + 1)
        out.append((e, h[:NMAX + 1]))
    return out
def select(res, top=3):
    (tD, nD), (tV, nV), (tH, nH) = res
    ok = np.isfinite(tD)
    if ok.sum() == 0: return []
    idx = np.argsort(-np.abs(np.where(ok, tD, 0)))[:top]
    rows = []
    for N in idx:
        if not np.isfinite(tD[N]) or abs(tD[N]) < 2: continue
        sv = tV[N] if np.isfinite(tV[N]) else np.nan; sh = tH[N] if np.isfinite(tH[N]) else np.nan
        surv = np.isfinite(sv) and np.sign(sv) == np.sign(tD[N]) and abs(sv) >= 1.5
        rows.append((int(N), tD[N], sv, sh, int(nD[N]), int(nV[N]) if np.isfinite(nV[N]) else 0, int(nH[N]) if np.isfinite(nH[N]) else 0, surv,
                     bool(surv and np.isfinite(sh) and np.sign(sh) == np.sign(tD[N]))))
    return rows
t0 = time.time(); S = load(); print('units', len(S), flush=True)
real, plac = [], []
for u, c in S.items():
    A, perid, (gaps, gper) = angles(c)
    for an, (key, y, _) in A.items():
        for row in select(tstats(key, y, perid)): real.append((u, an) + row)
        for j in range(NPL):
            sh = int(rng.integers(250, max(251, len(y) - 250)))
            for row in select(tstats(key, y, perid, sh)): plac.append((u, an, j) + row)
    gp = gap_peaks(gaps, gper)
    eD, eV, eH = gp[0][0], gp[1][0], gp[2][0]
    if np.isfinite(eD).any():
        for N in np.argsort(-np.nan_to_num(eD, nan=-9))[:3]:
            if eD[N] >= 2:
                surv = np.isfinite(eV[N]) and eV[N] >= 1.5
                real.append((u, 'gap_big', int(N), eD[N], eV[N], eH[N], int(gp[0][1][N]), int(gp[1][1][N]), int(gp[2][1][N]), surv, bool(surv and np.isfinite(eH[N]) and eH[N] > 0)))
    if len(real) % 50 == 0: print(u, round(time.time() - t0), flush=True)
cols = ['unit', 'angle', 'N', 't_DISC', 't_VAL', 't_HOLD', 'n_DISC', 'n_VAL', 'n_HOLD', 'VAL_ok', 'HOLD_ok']
R = pd.DataFrame(real, columns=cols); Pl = pd.DataFrame(plac, columns=['unit', 'angle', 'plac'] + cols[2:])
R['srot'] = R.N.map(srot); R['in_bank_asli'] = R.N.isin(set(ASLI.number))
tag = 'all' if WANT == 'ALL' else 'top'
R.to_csv(f'{OUT}/deep_{tag}.csv', index=False, float_format='%.3g')
if tag == 'top': Pl.to_csv(f'{OUT}/deep_{tag}_placebo.csv.gz', index=False, float_format='%.3g')
L = [f'# Deep share number lab ({tag}) — {time.strftime("%Y-%m-%d %H:%M")} UTC', '',
     f'Units {len(S)}. Har angle par DISC ke top-3 N chune (|t|>=2), VAL me same disha t>=1.5 = VAL_ok, HOLD bhi same disha = HOLD_ok.',
     f'Placebo: return {NPL} baar 250+ din khiska ke wahi chunav. Asli survivor tabhi kaam ka jab placebo ausat se saaf zyada.', '']
L += ['| angle | asli chune | asli VAL_ok | asli HOLD_ok | placebo VAL_ok (ausat) | placebo HOLD_ok (ausat) |', '|---|---|---|---|---|---|']
for an in sorted(set(R.angle) | set(Pl.angle)):
    r_ = R[R.angle == an]; p_ = Pl[Pl.angle == an]
    pv = p_.groupby('plac').VAL_ok.sum().reindex(range(NPL), fill_value=0).mean() if len(p_) else float('nan')
    ph = p_.groupby('plac').HOLD_ok.sum().reindex(range(NPL), fill_value=0).mean() if len(p_) else float('nan')
    L.append(f'| {an} | {len(r_)} | {int(r_.VAL_ok.sum())} | {int(r_.HOLD_ok.sum())} | {pv:.2f} | {ph:.2f} |')
tv = R[R.angle != 'gap_big'].VAL_ok.sum(); th = R[R.angle != 'gap_big'].HOLD_ok.sum()
pv = Pl.groupby('plac').VAL_ok.sum().reindex(range(NPL), fill_value=0); ph = Pl.groupby('plac').HOLD_ok.sum().reindex(range(NPL), fill_value=0)
L += ['', f'KUL (gap_big chhod ke): asli VAL_ok {tv}, HOLD_ok {th} | placebo VAL_ok ausat {pv.mean():.1f} (max {pv.max()}), HOLD_ok ausat {ph.mean():.1f} (max {ph.max()}).', '',
      '',
      f'NUMBER-KHAAS hissa (N>5, mahine ka trading din chhod ke — N=1-2 aur 1st trading din pehle se jaane-maane asar hain): '
      f'asli VAL_ok {int(R[(R.N > 5) & ~R.angle.isin(["tdom", "gap_big"])].VAL_ok.sum())}, HOLD_ok {int(R[(R.N > 5) & ~R.angle.isin(["tdom", "gap_big"])].HOLD_ok.sum())} | '
      f'placebo VAL_ok ausat {Pl[(Pl.N > 5) & (Pl.angle != "tdom")].groupby("plac").VAL_ok.sum().reindex(range(NPL), fill_value=0).mean():.1f}, '
      f'HOLD_ok ausat {Pl[(Pl.N > 5) & (Pl.angle != "tdom")].groupby("plac").HOLD_ok.sum().reindex(range(NPL), fill_value=0).mean():.1f}', '',
      '## Teeno daur me tike (HOLD_ok) — number aur uska Quran-srot', '', '| share | angle | N | t DISC | t VAL | t HOLD | srot |', '|---|---|---|---|---|---|---|']
for _, x in R[R.HOLD_ok].sort_values('t_HOLD', key=abs, ascending=False).head(60).iterrows():
    L.append(f'| {x.unit} | {x.angle} | {x.N} | {x.t_DISC:.1f} | {x.t_VAL:.1f} | {x.t_HOLD:.1f} | {x.srot} |')
open(f'{OUT}/deep_{tag}_summary.md', 'w').write('\n'.join(L)); print('\n'.join(L)); print('done', round(time.time() - t0))
