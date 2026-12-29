"""NAAM KA ABJAD (Tosif 29 Dec 2026 raat): "company ke naam ko alif-be (Arabi akshar) me likh ke uska number (abjad) nikalo,
aur jin naamon ka Islami tareeke se achha matlab nikalta hai unhe bhi dekho — kya aise share alag chalte hain?"
Tareeka: company naam (data/fund/names.csv, 'Limited/Ltd' hata ke) -> Urdu-style Arabi akshar (sh=ش, kh=خ, gh=غ, ch=ج, ph=ف;
chhota 'a' nahi likhte; aa/ee/oo/o/e/i/u = ا/ي/و) -> abjad jod (ا1 ب2 ج3 د4 ه5 و6 ز7 ح8 ط9 ي10 ك20 ل30 م40 ن50 س60 ع70 ف80 ص90 ق100 ر200 ش300 ت400 ث500 خ600 ذ700 ض800 ظ900 غ1000).
Dhyan: spelling ka chunav number badal deta hai (kitabon jaisi hi kamzori) — isliye har niyam ka placebo = abjad value share-share me ulat-pulat (1000x).
NIYAM jaanche: abjad % 19 == 0, % 7 == 0, % 40 == 0, % 12 == r (12 khaane), ank-jod (digital root 1-9), abjad 786/313/92 ke paas (+-5%),
achhe Arabi/Islami matlab wale shabd naam me (NOOR, AMAN, SALAM, BARAKAT, HILAL, NASR, FATEH, KARIM, RAHMAN, ALAM, IQBAL, ZAMZAM, ...).
Nateeja: un share ka har saal ka return - sab share ka ausat (EW), saal-war t; DISC/VAL/HOLD; placebo p.
Out: results/name_abjad.csv (har share ka abjad), results/name_abjad_summary.md. env PANEL=survfree (warna data/*.csv share)"""
import os, sys, re, glob, time, numpy as np, pandas as pd, warnings
warnings.filterwarnings('ignore')
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.environ.get('OUTDIR') or os.path.join(HERE, 'results'); os.makedirs(OUT, exist_ok=True); rng = np.random.default_rng(786)
AB = {'ا': 1, 'ب': 2, 'ج': 3, 'د': 4, 'ه': 5, 'و': 6, 'ز': 7, 'ح': 8, 'ط': 9, 'ي': 10, 'ك': 20, 'ل': 30, 'م': 40, 'ن': 50, 'س': 60, 'ع': 70, 'ف': 80,
      'ص': 90, 'ق': 100, 'ر': 200, 'ش': 300, 'ت': 400, 'ث': 500, 'خ': 600, 'ذ': 700, 'ض': 800, 'ظ': 900, 'غ': 1000}
DI = [('sh', 'ش'), ('kh', 'خ'), ('gh', 'غ'), ('ch', 'ج'), ('ph', 'ف'), ('th', 'ت'), ('dh', 'د'), ('bh', 'ب'), ('jh', 'ج'), ('aa', 'ا'), ('ee', 'ي'), ('oo', 'و'), ('ai', 'ي'), ('au', 'و')]
SI = {'b': 'ب', 'c': 'ك', 'd': 'د', 'f': 'ف', 'g': 'ج', 'h': 'ه', 'j': 'ج', 'k': 'ك', 'l': 'ل', 'm': 'م', 'n': 'ن', 'p': 'ب', 'q': 'ق', 'r': 'ر', 's': 'س',
      't': 'ت', 'v': 'و', 'w': 'و', 'x': 'كس', 'y': 'ي', 'z': 'ز', 'i': 'ي', 'e': 'ي', 'o': 'و', 'u': 'و'}
def arabic(word):
    w = word.lower(); out = ''
    if w.startswith('a'): out += 'ا'; w = w[1:]
    i = 0
    while i < len(w):
        two = w[i:i + 2]; m = next((ar for la, ar in DI if two == la), None)
        if m: out += m; i += 2; continue
        ch = w[i]
        if ch == 'e' and i == len(w) - 1 and len(w) > 2: i += 1; continue      # aakhri 'e' chup (Reliance, State)
        if ch == 'c' and i + 1 < len(w) and w[i + 1] in 'eiy': out += 'س'; i += 1; continue   # ce/ci = s
        if ch == 'a': out += ('ا' if i == len(w) - 1 else '')   # chhota a nahi; aakhri a = ا
        elif ch in SI: out += SI[ch]
        i += 1
    return out
def name_abjad(name):
    name = re.sub(r'\b(limited|ltd|ltd\.|the|and|&|of|india|co|company|corporation|corp|industries|inds)\b', ' ', name.lower())
    words = re.findall(r'[a-z]+', name); ar = ' '.join(arabic(w) for w in words)
    return ar, sum(AB.get(c, 0) for c in ar)
GOOD = ['noor', 'nur', 'aman', 'salam', 'salaam', 'barak', 'hilal', 'nasr', 'fateh', 'fatah', 'karim', 'kareem', 'rahman', 'rahim', 'alam', 'iqbal', 'zamzam',
        'amal', 'falah', 'islam', 'imaan', 'iman', 'sabr', 'shukr', 'ihsan', 'ehsan', 'bari', 'aziz', 'jameel', 'jamil', 'hamd', 'mubarak', 'khair', 'najm', 'sultan', 'taj', 'arif', 'zaid']
names = pd.read_csv(f'{ROOT}/data/fund/names.csv').dropna()
rows = []
for s, n in zip(names.symbol, names.company):
    ar, v = name_abjad(str(n)); low = str(n).lower()
    good = [g for g in GOOD if re.search(r'\b' + g, low)]
    rows.append((s, n, ar, v, '|'.join(good)))
NA = pd.DataFrame(rows, columns=['symbol', 'company', 'arabic', 'abjad', 'good_words'])
NA.to_csv(f'{OUT}/name_abjad.csv', index=False)
# yearly returns
if os.environ.get('PANEL') == 'survfree':
    sys.path.insert(0, os.path.join(ROOT, 'study', 'champion')); import surv_ohlc
    P = surv_ohlc.load(); C = P['c'].where(P['on'])
else:
    cc = {}
    for f in glob.glob(f'{ROOT}/data/*.csv'):
        s = os.path.basename(f)[:-4]
        if not s.isupper(): continue
        try:
            d = pd.read_csv(f, parse_dates=['date']).drop_duplicates('date').set_index('date').sort_index(); cc[s] = (d['adj'] if 'adj' in d else d['close'])
        except Exception: pass
    C = pd.DataFrame(cc)
Y = C.resample('YE').last().pct_change(fill_method=None).clip(-0.95, 5)
Y = Y[Y.index.year >= 2004]; Y = Y[[c for c in Y.columns if c in set(NA.symbol)]]
EX = Y.sub(Y.mean(axis=1), axis=0)          # saal ka excess vs EW
val = NA.set_index('symbol').abjad.reindex(Y.columns).values.astype(float)
good = NA.set_index('symbol').good_words.reindex(Y.columns).fillna('').values != ''
def dr(x): return np.where(x > 0, 1 + (x - 1) % 9, 0)
RULES = {'abjad%19==0': lambda v: v % 19 == 0, 'abjad%7==0': lambda v: v % 7 == 0, 'abjad%40==0': lambda v: v % 40 == 0,
         'abjad%313 paas(+-5%)': lambda v: np.abs(v / 313 - np.rint(v / 313)) * 313 / 313 < 0.05,
         'abjad 786 ke paas': lambda v: np.abs(v - 786) / 786 < 0.05, 'abjad 92 ke paas': lambda v: np.abs(v - 92) / 92 < 0.05}
for r in range(12): RULES[f'abjad%12=={r}'] = (lambda rr: (lambda v: v % 12 == rr))(r)
for d in range(1, 10): RULES[f'ank-jod=={d}'] = (lambda dd: (lambda v: dr(v.astype(int)) == dd))(d)
PER = [('DISC', 2004, 2016), ('VAL', 2017, 2023), ('HOLD', 2024, 2030)]
yrs = EX.index.year.values; E = EX.values
def stat(mask):
    out = {}
    for p, a, b in PER:
        rr = (yrs >= a) & (yrs <= b); sub = E[rr]
        yr_means = [np.nanmean(sub[i, mask]) for i in range(len(sub)) if np.isfinite(sub[i, mask]).sum() >= 3]
        x = np.array(yr_means); out[p] = (np.nanmean(x) * 100 if len(x) else np.nan, (np.nanmean(x) / (np.nanstd(x, ddof=1) / np.sqrt(len(x)))) if len(x) > 2 else np.nan, int(mask.sum()))
    return out
res = []
for name, fn in list(RULES.items()) + [('achha Arabi/Islami shabd naam me', None)]:
    mask = good if fn is None else fn(val)
    mask = np.where(np.isfinite(val), mask, False).astype(bool)
    if mask.sum() < 3: res.append((name, int(mask.sum())) + (np.nan,) * 7); continue
    st = stat(mask)
    # placebo: abjad value share-share me ulat-pulat
    pl = []
    for _ in range(300):
        pm = rng.permutation(mask); pl.append(stat(pm)['DISC'][1])
    pl = np.array(pl); tD = st['DISC'][1]; p = (np.sum(np.abs(pl[np.isfinite(pl)]) >= abs(tD)) + 1) / (np.isfinite(pl).sum() + 1) if np.isfinite(tD) else np.nan
    res.append((name, int(mask.sum()), st['DISC'][0], st['DISC'][1], p, st['VAL'][0], st['VAL'][1], st['HOLD'][0], st['HOLD'][1]))
Rz = pd.DataFrame(res, columns=['niyam', 'share', 'DISC excess %/saal', 't DISC', 'p placebo', 'VAL excess %', 't VAL', 'HOLD excess %', 't HOLD'])
Rz['PASS'] = (Rz['p placebo'] < 0.05) & (np.sign(Rz['t VAL']) == np.sign(Rz['t DISC'])) & (Rz['t VAL'].abs() >= 1)
Rz.to_csv(f'{OUT}/name_abjad_rules.csv', index=False, float_format='%.3g')
L = [f'# Company naam ka abjad vs saal ka return ({time.strftime("%Y-%m-%d")})', '', f'Share jinka naam + bhaav mila: {np.isfinite(val).sum()}. Achhe Arabi shabd wale naam: {int(good.sum())} ({", ".join(NA[NA.good_words != ""].company.head(12))}).', '',
     '| niyam | share | DISC excess %/saal | t | p placebo | VAL excess % | t VAL | HOLD excess % | t HOLD | PASS |', '|---|---|---|---|---|---|---|---|---|---|']
for _, x in Rz.iterrows(): L.append('| ' + ' | '.join(str(round(v, 2)) if isinstance(v, float) else str(v) for v in x.values) + ' |')
open(f'{OUT}/name_abjad_summary.md', 'w').write('\n'.join(L)); print('\n'.join(L[:6])); print(Rz.round(2).to_string())
