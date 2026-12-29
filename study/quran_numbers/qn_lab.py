"""QURAN NUMBER LAB — robot (Tosif 29 Dec 2026, hypothetical study)
Tosif ka hypothesis: Quran me aaye numbers (aur 'numerical miracle' kitabon ke ginti ke tareeke) share market ki chaal me
kahin dikh sakte hain — India (Nifty, Sensex, har size-group, har sector, har share), US, Japan, Korea aur baaki duniya.
Yeh ek HYPOTHESIS ki jaanch hai, Quran ke baare me koi daawa nahi. Numbers aur tareeke: study/quran_numbers/NUMBERS.md.

Kya naapa jaata hai (har share / group / index, har daur alag):
  TIME   turn_td_zX : zigzag (X% ulat-pher) ke do mod (turn) ke beech trading din   -> kya 7,19,40.. din par mod zyada aate?
         turn_cd_z10: wahi calendar din me
         streak_up/dn: lagataar up/down close ki lambai
  SIZE   swing_zX  : ek chaal ka % size (1% bin)                                   -> kya chaal 7%,19%,40%.. par rukti?
         retr_z10  : agli chaal / pichhli chaal % (retracement)                    -> 29/71 (zameen/samandar), 50, 103 (309/300)
  TRADE  ma_edge   : close > SMA_N ho to agle din ka return - neeche ho to         -> kya Quran-lambai ke MA behtar?
         mom_edge  : N-din return + ho to agle 5 din - ho to
  DATE   dom (tareekh 1-31), hdom (Hijri tareekh 1-30), tdoy (saal ka N-va trading din) -> us din ka return
Har profile par 'excess' e(k): histogram me apne padosi (k±1..3) se kitna zyada (peak z), effect me baaki k se z.
Number set ka score = uske numbers ka ausat e(k). LUCK CONTROL: 1000 (share par 200) PLACEBO set — har Quran number ki jagah usi
size ka (x0.8..x1.25) koi gair-Quran number. p = placebo me kitni baar score >= asli. Daur: DISC 2003-2016 | VAL 2017-2024H1 | HOLD 2024H2-aaj.
PASS = DISC p<0.05 aur VAL bhi + (p<0.20). Share-level: kitne share pass vs agar placebo set ko 'Quran' maante to kitne (tukka gin).
Out: study/quran_numbers/results/ (units.csv, numbers.csv, summary.md)
env: PANEL=survfree (pura NSE panel, delisted sahit; warna data/*.csv ke ~100 share), U500 (list1000 industry)"""
import os, sys, glob, json, time, math, numpy as np, pandas as pd, warnings
warnings.filterwarnings('ignore')
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.environ.get('OUTDIR') or os.path.join(ROOT, 'study', 'quran_numbers', 'results'); os.makedirs(OUT, exist_ok=True)
NPL_G = int(os.environ.get('NPL_GROUP', '1000')); NPL_S = int(os.environ.get('NPL_SHARE', '200'))
MAXSH = int(os.environ.get('MAX_SHARES', '100000'))
rng = np.random.default_rng(19)
PER = [('DISC', '1900-01-01', '2016-12-31'), ('VAL', '2017-01-01', '2024-06-30'), ('HOLD', '2024-07-01', '2030-12-31')]

# ---------------- NUMBERS (sources: NUMBERS.md) ----------------
EXPLICIT = [1,2,3,4,5,6,7,8,9,10,11,12,19,20,30,40,50,60,70,80,99,100,200,300,309,950,1000,3000,5000]   # Quran me seedhe aaye ginti ke shabd
WORDCOUNT = [365,12,30,7,115,145,88,77,24,26,33,32,25,49,50,75,83,28,13,16,79,117,234,332,65,45,17,6,15,34]  # 'numerical miracle' kitabon ke shabd-ginti daave
STRUCT = [114,286,29,14,30,60,7,19,6,4,110,99]       # surah 114, al-Baqarah 286 aayat, 29 muqatta'at surah, 14 akshar, 30 juz, 60 hizb, Fatiha 7, Basmala 19 akshar...
def mult(b, top=1000): return [b*k for k in range(1, top//b+1)]
SETS = {
  'EXPLICIT': EXPLICIT, 'WORDCOUNT': WORDCOUNT, 'STRUCT': STRUCT,
  'X7': mult(7), 'X19': mult(19), 'X40': mult(40), 'X12': mult(12), 'X30': mult(30),
  'POW': [7,49,343,19,361,133,760,280,57,38,76,95,114,152,171,190],   # 7^n, 19^2, 7x19, 19x40, Khalifa ke 19-gune (57, 114, 152...)
  'LUNAR': [29,30,59,354,355,309,103,235,19,33,34,11],               # chaand mahina 29/30, Hijri saal 354/355, 300->309, Metonic 19 saal=235 mahine, 33 solar=34 Hijri, 11 din farq
  'RATIO': [29,71,50,33,67,103,200,150],                             # retracement %: zameen/samandar 28.9/71.1 (shabd-ginti), aadha/teehra/dugna, 309/300
  'FIB_REF': [8,13,21,34,55,89,144,233,38,62,79,162],               # tulna ke liye (Quran se nahi): Fibonacci
  'NATURE_TD': [20,19,61,155,474,402,275,261,252],                   # chaand mahina 29.5 / sidereal 27.3 / Budh 88 / Shukra 225 / Mangal 687 / Shukra syn 584 / Brihaspati syn 399 / Shani syn 378 / saal -> trading din
  'NATURE_CD': [30,27,88,225,687,584,399,378,365,347],               # wahi chakra calendar din me (+ grahan saal 347)
  'NATURE_DIG': [15,149,40,401,13,127,35,348,30,384,14,139,30,300,23,17,16,11,27,31,62,88,10,46],   # NASA maan ke pehle 2/3 ank (doori, golaai, vyas, prakash gati, jhukaav, ...)
  'NUMERO': [90,144,180,360,52,49,45,120,270,16,18,20,54,11,22,33],  # Gann, Benner, Kondratiev, Pythagorean master number
}
# TUKKA-GINTI: 6 bilkul random number-set (Quran se koi rishta nahi) — inhe bhi asli set ki tarah poore pipeline se guzaarte hain.
# Jitna % PASS inhe milta hai = us profile/level ka tukka-dar. Quran set tabhi 'asli' jab RAND se saaf zyada.
_rr = np.random.default_rng(2026)
for i in range(1, 7): SETS[f'RAND{i}'] = sorted(set(np.rint(np.exp(_rr.uniform(0, np.log(1000), 30))).astype(int).tolist()))
for b in (11, 13, 17, 23, 29, 37): SETS[f'RANDX{b}'] = mult(b)   # tulna: 'gune' wale Quran set (X7, X19..) ka tukka-dar inse
QALL = sorted(set(EXPLICIT) | set(WORDCOUNT) | set(STRUCT) | set(SETS['POW']) | set(SETS['LUNAR']))
# Quran-based sets ke placebo me koi Quran-number na aaye
QNOT = set(QALL) | set(SETS['X7']) | set(SETS['X19']) | set(SETS['X40'])

# ---------------- DATA ----------------
def read_px(path):
    d = pd.read_csv(path, parse_dates=['date']).drop_duplicates('date').set_index('date').sort_index()
    c = d['adj'] if 'adj' in d and d['adj'].notna().mean() > .9 else d['close']
    return c[c > 0].astype(float)
IDX = {}
for f in ['NIFTY', 'BANKNIFTY']:
    p = f'{ROOT}/data/{f}.csv'
    if os.path.exists(p): IDX['IN_' + f] = read_px(p)
for f in sorted(glob.glob(f'{ROOT}/data/global/*.csv')):
    n = os.path.basename(f)[:-4]
    if n.startswith(('FX_', 'US_10Y', 'US_VIX', 'ADR_', 'IN_GIFT')): continue
    try: IDX[n] = read_px(f)
    except Exception as e: print('skip', n, e)
def unit_type(n):
    if n.startswith('IN_'): return 'INDIA_INDEX'
    if n.startswith('CMD_'): return 'COMMODITY'
    if n.startswith('ETF_'): return 'WORLD_ETF'
    if n.split('_')[0] in ('US', 'JP', 'KR', 'TW', 'HK', 'CN', 'EU', 'SG'):
        return 'WORLD_INDEX' if n in ('US_SP500','US_NASDAQ','US_DOW','US_RUSSELL2000','US_SOX','JP_NIKKEI','KR_KOSPI','TW_TAIEX','HK_HANGSENG','CN_SHANGHAI','CN_SHENZHEN','EU_DAX','EU_FTSE','EU_STOXX50','SG_STI') else 'WORLD_SHARE'
    return 'OTHER'

if os.environ.get('PANEL') == 'survfree':
    sys.path.insert(0, os.path.join(ROOT, 'study', 'champion')); import surv_ohlc
    P = surv_ohlc.load(); C = P['c'].where(P['on']).astype('float64'); TV = (P['c'] * P['v']).where(P['on'])
else:   # local/fallback: main branch ke share
    fs = [f for f in glob.glob(f'{ROOT}/data/*.csv') if os.path.basename(f)[:-4].isupper() and os.path.basename(f)[:-4] not in ('NIFTY','BANKNIFTY','INDIAVIX')]
    cc, vv = {}, {}
    for f in fs:
        try:
            d = pd.read_csv(f, parse_dates=['date']).drop_duplicates('date').set_index('date').sort_index()
            c = (d['adj'] if 'adj' in d else d['close']).astype(float); c = c[c > 0]
            if len(c) > 500: cc[os.path.basename(f)[:-4]] = c; vv[os.path.basename(f)[:-4]] = (d['close'] * d.get('volume', 0)).reindex(c.index)
        except Exception: pass
    C = pd.DataFrame(cc).sort_index(); C = C[C.index >= '2003-01-01']; TV = pd.DataFrame(vv).reindex(C.index)
C = C.iloc[:, :MAXSH]; TV = TV[C.columns]
print('shares', C.shape, 'indices', len(IDX), flush=True)
# size group: daur me median turnover-rank
rk = TV.rolling(120, min_periods=60).median().rank(axis=1, ascending=False)
def size_of(r):
    if not np.isfinite(r): return None
    return 'TOP50' if r <= 50 else 'LARGE51_100' if r <= 100 else 'MID' if r <= 250 else 'SMALL' if r <= 1000 else 'MICRO'
IND = {}
try:
    L = pd.read_csv(os.environ.get('U500', '/home/claude/u500') + '/u1000/list1000.csv').set_index('symbol').industry.dropna().to_dict()
except Exception: L = {}
for fn in ('info.csv', 'dead_sector_ai.csv'):
    try:
        x = pd.read_csv(f'{ROOT}/data/fund/{fn}')[['symbol', 'sector']].dropna()
        for s, v in zip(x.symbol, x.sector): IND.setdefault(s, v)
    except Exception: pass
for s, v in L.items(): IND[s] = v

# ---------------- HIJRI (tabular, Kuwaiti algorithm) ----------------
def hijri_day(dates):
    jd = (dates.values.astype('datetime64[D]').astype('int64') + 2440588).astype('int64')   # unix days -> JD (noon)
    l = jd - 1948440 + 10632; n = (l - 1) // 10631; l = l - 10631 * n + 354
    j = ((10985 - l) // 5316) * ((50 * l) // 17719) + (l // 5670) * ((43 * l) // 15238)
    l = l - ((30 - j) // 15) * ((17719 * j) // 50) - (j // 16) * ((15238 * j) // 43) + 29
    m = (24 * l) // 709; d = l - (709 * m) // 24
    return d.astype(int)

# ---------------- FEATURES ----------------
TH = (5, 10, 20)
def zigzag(p, th):
    th = th / 100.; piv = [0]; typ = 0; ext = 0
    for i in range(1, len(p)):
        if typ == 0:
            if p[i] >= p[0] * (1 + th): typ = 1; ext = i; piv[0] = int(np.argmin(p[:i + 1]))
            elif p[i] <= p[0] * (1 - th): typ = -1; ext = i; piv[0] = int(np.argmax(p[:i + 1]))
            continue
        if typ == 1:
            if p[i] > p[ext]: ext = i
            elif p[i] <= p[ext] * (1 - th): piv.append(ext); typ = -1; ext = i
        else:
            if p[i] < p[ext]: ext = i
            elif p[i] >= p[ext] * (1 + th): piv.append(ext); typ = 1; ext = i
    return np.array(piv, int)
KM = {'wk': 261, 'td': 501, 'cd': 731, 'sw': 301, 'rt': 301, 'st': 21, 'ma': 401, 'dom': 32, 'hdom': 31, 'tdoy': 254}
def add(h, k, w=1.):
    k = np.asarray(k); ok = (k >= 0) & (k < len(h)); np.add.at(h, k[ok], w if np.isscalar(w) else np.asarray(w)[ok])
def features(c, pername):
    """c: Series of valid closes. returns {period: {profile: array}} — hist = counts, effect = (sum, sum2, n) stacked"""
    v = c.values; dt = c.index; out = {p: {} for p, _, _ in PER}
    perid = np.zeros(len(v), int)
    for i, (p, a, b) in enumerate(PER): perid[(dt >= pd.Timestamp(a)) & (dt <= pd.Timestamp(b))] = i
    def H(p, name, km):
        return out[p].setdefault(name, np.zeros(km))
    for th in TH:
        pv = zigzag(v, th)
        if len(pv) < 3: continue
        iv = np.diff(pv); sw = np.abs(v[pv[1:]] / v[pv[:-1]] - 1) * 100; cd = (dt[pv[1:]] - dt[pv[:-1]]).days.values
        pp = perid[pv[1:]]
        for i, (p, _, _) in enumerate(PER):
            m = pp == i
            if not m.any(): continue
            add(H(p, f'turn_td_z{th}', KM['td']), iv[m])
            add(H(p, f'swing_z{th}', KM['sw']), np.rint(sw[m]).astype(int))
            if th == 10:
                add(H(p, 'turn_cd_z10', KM['cd']), cd[m])
                rt = np.rint(sw[1:] / np.maximum(sw[:-1], 1e-9) * 100).astype(int); add(H(p, 'retr_z10', KM['rt']), rt[m[1:]])
    wkc = c.resample('W-FRI').last().dropna(); wv = wkc.values; wd = wkc.index   # weekly chart: mod ke beech kitne HAFTE
    for th in (10, 20):
        pv = zigzag(wv, th)
        if len(pv) < 3: continue
        iv = np.diff(pv); pdt = wd[pv[1:]]
        for p, a, b in PER:
            m = (pdt >= pd.Timestamp(a)) & (pdt <= pd.Timestamp(b))
            if m.any(): add(H(p, f'turn_wk_z{th}', KM['wk']), iv[m])
    r = np.diff(np.log(v)); s = np.sign(r)
    # streaks
    run = 1
    for i in range(1, len(s)):
        if s[i] == s[i - 1] and s[i] != 0: run += 1
        else:
            if s[i - 1] != 0: add(H(PER[perid[i]][0], 'streak_up' if s[i - 1] > 0 else 'streak_dn', KM['st']), [min(run, 20)])
            run = 1
    # effects: next-day return given state
    nxt = np.r_[r[1:], np.nan]              # r index t -> return t->t+1 ; state at close t uses v[..t]
    lv = np.log(v); cs = np.r_[0, np.cumsum(v)]
    f5 = pd.Series(r).rolling(5).sum().shift(-5).values   # r[t+1..t+5] (r index t = t->t+1)
    for i, (p, _, _) in enumerate(PER):
        msk = perid[1:] == i                # for r index t (day t+1 close), state at day t+1
        for name in ('ma_edge', 'mom_edge'):
            out[p][name] = np.zeros((3, KM['ma']))
    for N in range(2, KM['ma']):
        if len(v) < N + 30: break
        sma = (cs[N:] - cs[:-N]) / N        # sma ending at day N-1..
        st = np.full(len(v), np.nan); st[N - 1:] = np.sign(v[N - 1:] - sma)
        mo = np.full(len(v), np.nan); mo[N:] = np.sign(lv[N:] - lv[:-N])
        # state at day t (index t in v) -> next return r[t] (t->t+1)
        stt = st[:-1]; mot = mo[:-1]
        for i, (p, _, _) in enumerate(PER):
            m = (perid[:-1] == i) & np.isfinite(r)
            a = m & (stt > 0); b = m & (stt < 0)
            if a.sum() > 20 and b.sum() > 20:
                d_ = r[a].mean() - r[b].mean(); out[p]['ma_edge'][:, N] += [d_ * 1e4, 1, 0]
            a = m & (mot > 0) & np.isfinite(f5); b = m & (mot < 0) & np.isfinite(f5)
            if a.sum() > 20 and b.sum() > 20:
                d_ = f5[a].mean() - f5[b].mean(); out[p]['mom_edge'][:, N] += [d_ * 1e4, 1, 0]
    # dates: same-day return
    rr = r; dd = dt[1:]; pid = perid[1:]
    dom = dd.day.values; hd = hijri_day(dd); yr = dd.year.values
    tdoy = pd.Series(1, index=dd).groupby(yr).cumsum().values
    for i, (p, _, _) in enumerate(PER):
        m = (pid == i) & np.isfinite(rr)
        for name, key, km in (('dom', dom, KM['dom']), ('hdom', hd, KM['hdom']), ('tdoy', tdoy, KM['tdoy'])):
            E = np.zeros((3, km)); x = rr[m] * 1e4; k = np.minimum(key[m], km - 1)
            np.add.at(E[0], k, x); np.add.at(E[1], k, x * x); np.add.at(E[2], k, 1); out[p][name] = E
    return out
PROF_KIND = {'turn_wk': 'hist', 'turn_td': 'hist', 'turn_cd': 'hist', 'swing': 'hist', 'retr': 'hist', 'streak': 'hist', 'ma_edge': 'eff1', 'mom_edge': 'eff1', 'dom': 'eff', 'hdom': 'eff', 'tdoy': 'eff'}
def kind(pn): return next(v for k, v in PROF_KIND.items() if pn.startswith(k))
def domain(pn):
    if pn.startswith('streak'): return 1, 20
    if pn.startswith(('ma_', 'mom_')): return 2, 400
    if pn.startswith('swing'): return int(pn.split('_z')[1]) + 1, 200      # zigzag X% se chhoti chaal hoti hi nahi
    if pn.startswith('retr'): return 10, 300
    if pn == 'dom': return 5, 26      # 1-4 aur 27-31 = mahine ki shuruaat/ant ka jaana-maana asar (f20) -> alag, warna Quran set (1-12,30) usi se 'jeetta'
    if pn == 'hdom': return 1, 30
    if pn == 'tdoy': return 6, 245    # saal ki shuruaat/ant ka jaana-maana asar hataya
    if pn.startswith('turn_cd'): return 1, 730
    if pn.startswith('turn_wk'): return 1, 260
    return 1, 500
def excess(pn, A):
    lo, hi = domain(pn); K = np.arange(len(A) if A.ndim == 1 else A.shape[1]); e = np.full(len(K), np.nan)
    kd = kind(pn)
    if kd == 'hist':   # padosi (k±1..4) par quadratic (log) fit se 'umeed' — curve ka jhukaav bias hatane ke liye
        h = A.astype(float); y = np.log(h + 0.5); W_ = {1: 648, 2: 468, 3: 168, 4: -252}
        st = 7 if pn.startswith('turn_cd') else 1   # calendar din: hafte ke 2 din chhutti -> 7 ke gune apne-aap zyada; padosi = k±7,14,21,28
        for k in range(lo + 4 * st, hi - 4 * st + 1):
            pred = sum(w * (y[k - x * st] + y[k + x * st]) for x, w in W_.items()) / 2064.; loc = max(np.exp(pred) - 0.5, 0.)
            if (loc + h[k]) >= 3: e[k] = (h[k] - loc) / np.sqrt(loc + 1)
    elif kd == 'eff1':     # ma/mom: per-N edge (bps), already a mean; z across domain
        x = np.where(A[1] > 0, A[0] / np.maximum(A[1], 1), np.nan); seg = x[lo:hi + 1]
        if np.isfinite(seg).sum() > 10:
            # local: edge vs padosi (N±1..5) par quadratic fit (MA lambai ke saath edge smooth mudta hai -> seedha ausat bias deta)
            xs = np.arange(1, 6); S2 = 2 * (xs ** 2).sum(); S4 = 2 * (xs ** 4).sum(); n_ = 10; wq = (S4 - S2 * xs ** 2) / (n_ * S4 - S2 ** 2)
            for k in range(lo + 5, hi - 4):
                yy = [(x[k - d] + x[k + d]) for d in xs]
                if np.isfinite(x[k]) and np.all(np.isfinite(yy)): e[k] = x[k] - float(np.dot(wq, yy))
            sd = np.nanstd(e[lo:hi + 1]); e = e / sd if sd > 0 else e
    else:                  # date effect: mean return on day k vs all, t-like
        S, S2, n = A; tot = S.sum() / max(n.sum(), 1); var = max(S2.sum() / max(n.sum(), 1) - tot ** 2, 1e-9)
        for k in range(lo, hi + 1):
            if n[k] >= 10: e[k] = (S[k] / n[k] - tot) / np.sqrt(var / n[k])
    return e
# placebo index matrices per (set, profile-domain)
_PC = {}
def placebo(setname, lo, hi, npl):
    key = (setname, lo, hi, npl)
    if key in _PC: return _PC[key]
    S = sorted({k for k in SETS[setname] if lo <= k <= hi})
    if len(S) < 1: _PC[key] = (np.array([], int), None); return _PC[key]
    # Null: koi integer khaas nahi -> placebo = usi size ka KOI bhi number (Quran wale bhi), sirf woh number khud nahi.
    # Chhote domain (tareekh, streak) me size-match ka matlab nahi -> poore domain se random.
    small = (hi - lo) <= 40
    cols = []
    for k in S:
        if small: cand = [j for j in range(lo, hi + 1) if j != k]
        else:
            cand = [j for j in range(max(lo, int(k * .8)), min(hi, int(math.ceil(k * 1.25))) + 1) if j != k]
            if len(cand) < 4: cand = sorted([j for j in range(lo, hi + 1) if j != k], key=lambda j: abs(j - k))[:4]
        cols.append(rng.choice(cand, npl))
    _PC[key] = (np.array(S, int), np.stack(cols, 1)); return _PC[key]
def score(e, setname, pn, npl):
    lo, hi = domain(pn); S, Pm = placebo(setname, lo, hi, npl)
    if len(S) == 0: return np.nan, np.nan, 0
    sv = e[S]; ok = np.isfinite(sv)
    if ok.sum() == 0: return np.nan, np.nan, 0
    sc = np.nanmean(sv)
    pl = np.nanmean(np.where(np.isfinite(e[Pm]), e[Pm], np.nan), 1)
    two = kind(pn) == 'eff'        # tareekh: khaas din upar ya neeche dono 'khaas' -> |z|
    if two: sc = np.nanmean(np.abs(sv)); pl = np.nanmean(np.abs(e[Pm]), 1)
    p = (np.sum(pl >= sc) + 1) / (np.sum(np.isfinite(pl)) + 1)
    return sc, p, int(ok.sum())

# ---------------- RUN ----------------
t0 = time.time()
UNITS = {}    # unit -> (type, group, features)
for n, c in IDX.items():
    c = c[c.index >= '1950-01-01'] if len(c) > 0 else c
    if len(c) > 400: UNITS[n] = (unit_type(n), unit_type(n), features(c, n))
print('indices done', round(time.time() - t0), flush=True)
GRP = {}   # (group, period) -> {profile: summed array}
def gadd(g, p, F):
    D = GRP.setdefault((g, p), {})
    for pn, A in F.items():
        if pn in D: D[pn] = D[pn] + A
        else: D[pn] = A.copy()
SH = {}
for j, s in enumerate(C.columns):
    c = C[s].dropna()
    if len(c) < 500: continue
    F = features(c, s); SH[s] = F
    for p, a, b in PER:
        if not F[p]: continue
        r_ = rk[s][(rk.index >= a) & (rk.index <= b)].median(); g = size_of(r_)
        if g: gadd('SIZE:' + g, p, F[p])
        gadd('ALL_NSE', p, F[p])
        if s in IND: gadd('SECTOR:' + str(IND[s])[:28], p, F[p])
    if j % 200 == 0: print('share', j, s, round(time.time() - t0), flush=True)
for n, (ty, g, F) in UNITS.items():
    for p, _, _ in PER:
        if F[p]: gadd('ALLGROUP:' + ty, p, F[p])
print('features done', round(time.time() - t0), flush=True)

rows = []; numrows = []
def eval_unit(level, name, utype, Fp, period, npl, per_number=False):
    for pn, A in Fp.items():
        if A.ndim == 1 and A.sum() < 30: continue
        e = excess(pn, A)
        for sn in SETS:
            sc, p, k = score(e, sn, pn, npl)
            if k: rows.append((level, name, utype, period, pn, sn, k, sc, p))
        if per_number:
            lo, hi = domain(pn)
            for q in QALL:
                if lo <= q <= hi and np.isfinite(e[q]):
                    nb = [j for j in range(max(lo, int(q * .8)), min(hi, int(math.ceil(q * 1.25))) + 1) if j != q and np.isfinite(e[j])]
                    if len(nb) < 6 or (hi - lo) <= 40: nb = [j for j in range(lo, hi + 1) if j != q and np.isfinite(e[j])] if (hi - lo) <= 40 else sorted([j for j in range(lo, hi + 1) if j != q and np.isfinite(e[j])], key=lambda j: abs(j - q))[:8]
                    pv = (np.sum(np.abs(e[nb]) >= abs(e[q])) + 1) / (len(nb) + 1) if kind(pn) == 'eff' else (np.sum(e[nb] >= e[q]) + 1) / (len(nb) + 1)
                    numrows.append((level, name, period, pn, q, e[q], pv, len(nb)))
for n, (ty, g, F) in UNITS.items():
    for p, _, _ in PER:
        if F[p]: eval_unit('INDEX', n, ty, F[p], p, NPL_G, True)
for (g, p), F in GRP.items(): eval_unit('GROUP', g, g.split(':')[0], F, p, NPL_G, True)
print('groups done', round(time.time() - t0), flush=True)
for s, F in SH.items():
    for p, _, _ in PER:
        if F[p]: eval_unit('SHARE', s, 'NSE_SHARE', F[p], p, NPL_S, False)
print('shares scored', round(time.time() - t0), flush=True)
U = pd.DataFrame(rows, columns=['level', 'unit', 'utype', 'period', 'profile', 'set', 'k', 'score', 'p'])
U.to_csv(f'{OUT}/units.csv.gz', index=False, float_format='%.4g')
NR = pd.DataFrame(numrows, columns=['level', 'unit', 'period', 'profile', 'number', 'excess', 'p_vs_neighbours', 'n_nb'])
NR.to_csv(f'{OUT}/numbers.csv.gz', index=False, float_format='%.4g')

# ---------------- VERDICT ----------------
W = U.pivot_table(index=['level', 'unit', 'utype', 'profile', 'set'], columns='period', values=['score', 'p'], aggfunc='first')
W.columns = [f'{a}_{b}' for a, b in W.columns]; W = W.reset_index()
for c_ in ['p_DISC', 'p_VAL', 'p_HOLD', 'score_DISC', 'score_VAL', 'score_HOLD']:
    if c_ not in W: W[c_] = np.nan
W['PASS'] = (W.p_DISC < 0.05) & (W.p_VAL < 0.20) & (W.score_VAL > 0)
W['HOLD_OK'] = W.PASS & (W.p_HOLD < 0.20)
W.to_csv(f'{OUT}/verdict.csv.gz', index=False, float_format='%.4g')
W['QSET'] = ~W.set.str.startswith(('RAND', 'FIB'))
lines = [f'# Quran Number Lab — robot nateeja ({time.strftime("%Y-%m-%d %H:%M")} UTC)', '',
         'Hypothesis Tosif ka: Quran ke numbers / unke gune market ki chaal me dikhte hain. Yeh sirf data jaanch hai, Quran par koi daawa nahi.',
         f'Units: {len(UNITS)} index/world, {len(SH)} NSE share, {len(set(g for g, _ in GRP))} group. Placebo: group/index {NPL_G}, share {NPL_S}. PASS = DISC p<0.05 + VAL p<0.20 (+).',
         'TUKKA-DAR = RAND1-6 (bilkul random number set) ko wahi jaanch dene par kitna % PASS aaya. Quran set ka PASS% isse saaf zyada ho tabhi kaam ka.', '']
def rate(df): return 100 * df.PASS.mean() if len(df) else float('nan')
lines += ['## Level x profile: Quran sets PASS% vs RAND (tukka) PASS%', '', '| level | profile | Quran PASS % | RAND PASS % | Quran-gune vs RANDX-gune % | n Quran |', '|---|---|---|---|---|---|']
for (lv, pf), d in W.groupby(['level', 'profile']):
    q, r_ = d[d.QSET], d[d.set.str.startswith('RAND')]
    qx, rx = d[d.set.isin(['X7','X12','X19','X30','X40'])], d[d.set.str.startswith('RANDX')]
    lines.append(f'| {lv} | {pf} | {rate(q):.2f} | {rate(r_):.2f} | {rate(qx):.2f} vs {rate(rx):.2f} | {len(q)} |')
lines += ['', '## Set-war (sab level): Quran set PASS% vs RAND', '', '| set | PASS % | PASS+HOLD % | n |', '|---|---|---|---|']
for sn, d in W.groupby('set'): lines.append(f'| {sn} | {rate(d):.2f} | {100*d.HOLD_OK.mean():.2f} | {len(d)} |')
lines += ['', '## Index / world / group PASS (Quran sets, set level) — HOLD bhi dekho', '', '| unit | profile | set | p DISC | p VAL | p HOLD | HOLD ok |', '|---|---|---|---|---|---|---|']
G_ = W[(W.level != 'SHARE') & W.PASS & W.QSET].sort_values('p_DISC')
for _, r in G_.head(80).iterrows(): lines.append(f'| {r.unit} | {r.profile} | {r.set} | {r.p_DISC:.3f} | {r.p_VAL:.3f} | {r.p_HOLD:.3f} | {"haan" if r.HOLD_OK else "na"} |')
S_ = W[(W.level == 'SHARE') & W.QSET]
if len(S_):
    sp = S_[S_.HOLD_OK].groupby('unit').size().sort_values(ascending=False).head(30)
    lines += ['', '## Share success list (Quran set PASS + HOLD theek) — top 30 share, kitni jaanch (tukka bhi ho sakta, RAND-dar dekho)', ''] + [f'- {u}: {n}' for u, n in sp.items()]
lines += ['', '## Fail list', '', 'Jis set/profile ka PASS% RAND (tukka) jitna ya kam = FAIL. Poori list verdict.csv me (PASS column).']
open(f'{OUT}/summary.md', 'w').write('\n'.join(lines))
print('\n'.join(lines[:60])); print('done', round(time.time() - t0))
