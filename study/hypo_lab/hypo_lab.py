"""HYPO LAB — kabhi band na hone wali hypothetical study (Tosif 29 Dec 2026): "duniya ke creative idea — cricket, accounting,
80/20 jaise niyam — sab ek baar jaancho; hazaaron me koi ek kismat se mil jaaye. Jadugar / makkaar / kufr-shirk wale srot nahi."
Har idea ideas.csv me (id, family, idea, srot, status). Robot har run me sab 'active' idea jaanchta hai, nateeja ledger.csv me jodta hai.
Naya idea = ideas.csv me ek line + neeche IDEAS dict me ek function. Har idea ka placebo (din / share ulat-pulat, 300x) aur DISC/VAL/HOLD.
Idea ke 3 roop:
  DAY  : kuch khaas din (calendar) -> us din sab share ka ausat return (EW) vs baaki din
  YEAR : har share-saal ki ek khaasiyat -> agle saal ka excess return (top 20% vs bottom 20%)
  INDEX: index ke level/ank -> agle din ka return
Out: study/hypo_lab/ledger.csv (har run), summary.md (aakhri run). env PANEL=survfree"""
import os, sys, glob, time, numpy as np, pandas as pd, warnings
warnings.filterwarnings('ignore')
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.environ.get('OUTDIR') or HERE; rng = np.random.default_rng(80)
PER = [('DISC', '2003-01-01', '2016-12-31'), ('VAL', '2017-01-01', '2024-06-30'), ('HOLD', '2024-07-01', '2030-12-31')]
if os.environ.get('PANEL') == 'survfree':
    sys.path.insert(0, os.path.join(ROOT, 'study', 'champion')); import surv_ohlc
    P = surv_ohlc.load(); C = P['c'].where(P['on']).astype('float64'); V = (P['c'] * P['v']).where(P['on'])
else:
    cc, vv = {}, {}
    for f in glob.glob(f'{ROOT}/data/*.csv'):
        s = os.path.basename(f)[:-4]
        if not s.isupper() or s in ('NIFTY', 'BANKNIFTY', 'INDIAVIX'): continue
        try:
            d = pd.read_csv(f, parse_dates=['date']).drop_duplicates('date').set_index('date').sort_index()
            cc[s] = (d['adj'] if 'adj' in d else d['close']).astype(float); vv[s] = (d['close'] * d.get('volume', 0)).astype(float)
        except Exception: pass
    C = pd.DataFrame(cc); C = C[C.index >= '2003-01-01']; V = pd.DataFrame(vv).reindex(C.index)
R = C.pct_change(fill_method=None).clip(-0.5, 1.0); EW = R.mean(axis=1) * 1e4; dt = EW.index
def idx(name):
    p = f'{ROOT}/data/global/{name}.csv' if not os.path.exists(f'{ROOT}/data/{name}.csv') else f'{ROOT}/data/{name}.csv'
    d = pd.read_csv(p, parse_dates=['date']).drop_duplicates('date').set_index('date').sort_index(); return d['close'].astype(float)
def per_mask(index):
    return {p: (index >= pd.Timestamp(a)) & (index <= pd.Timestamp(b)) for p, a, b in PER}
def t_of(x):
    x = x[np.isfinite(x)]
    return (x.mean(), x.mean() / (x.std(ddof=1) / np.sqrt(len(x))), len(x)) if len(x) > 5 else (np.nan, np.nan, len(x))
def day_test(mask, y=None, npl=300):
    y = EW if y is None else y; mask = pd.Series(mask, index=y.index).fillna(False).values.astype(bool); out = {}
    for p, pm in per_mask(y.index).items():
        a = y.values[pm & mask]; b = y.values[pm & ~mask]
        if len(a) < 10: out[p] = (np.nan, np.nan, len(a)); continue
        d = np.nanmean(a) - np.nanmean(b); se = np.sqrt(np.nanvar(a) / len(a) + np.nanvar(b) / len(b)); out[p] = (d, d / se, len(a))
    pmD = per_mask(y.index)['DISC']; yy = y.values[pmD]; mm = mask[pmD]; k = mm.sum()
    pl = []
    for _ in range(npl):
        sh = int(rng.integers(1, len(yy) - 1)); m2 = np.roll(mm, sh); pl.append(np.nanmean(yy[m2]) - np.nanmean(yy[~m2]))
    p = (np.sum(np.abs(pl) >= abs(out['DISC'][0])) + 1) / (npl + 1) if np.isfinite(out['DISC'][0]) else np.nan
    return out, p
def year_test(F, npl=300):
    """F: DataFrame year x share (khaasiyat, saal ke ant tak ki jaankari) -> agle saal ka excess"""
    Y = C.resample('YE').last().pct_change(fill_method=None).clip(-0.95, 5); EX = Y.sub(Y.mean(axis=1), axis=0).shift(-1)   # agla saal
    F = F.reindex(index=EX.index, columns=EX.columns)
    def spread(F_):
        rows = []
        for yr in EX.index:
            f = F_.loc[yr]; e = EX.loc[yr]; ok = f.notna() & e.notna()
            if ok.sum() < 20: continue
            q = f[ok].rank(pct=True); rows.append((yr, e[ok][q >= .8].mean() - e[ok][q <= .2].mean()))
        return pd.Series(dict(rows))
    sp = spread(F); out = {}
    for p, a, b in PER:
        x = sp[(sp.index >= pd.Timestamp(a)) & (sp.index <= pd.Timestamp(b))].values * 100; out[p] = t_of(x)
    pl = []
    for _ in range(min(npl, 100)):
        Fp = F.apply(lambda r: pd.Series(rng.permutation(r.values), index=r.index), axis=1); s2 = spread(Fp)
        x = s2[s2.index <= pd.Timestamp('2016-12-31')].values * 100; pl.append(t_of(x)[1])
    pl = np.array(pl); tD = out['DISC'][1]
    p = (np.sum(np.abs(pl[np.isfinite(pl)]) >= abs(tD)) + 1) / (np.isfinite(pl).sum() + 1) if np.isfinite(tD) else np.nan
    return out, p
# ---------------- IDEAS ----------------
def is_prime(n): return n > 1 and all(n % k for k in range(2, int(n ** .5) + 1))
IDEAS = {}
IDEAS['prime_date'] = lambda: day_test(np.array([is_prime(d) for d in dt.day]))                       # tareekh prime (2,3,5,7,11,13..31)
IDEAS['date_13'] = lambda: day_test(dt.day == 13)                                                      # 13 tareekh (duniya me 'manhoos')
IDEAS['friday_13'] = lambda: day_test((dt.day == 13) & (dt.weekday == 4))
IDEAS['date_7_10_18'] = lambda: day_test(np.isin(dt.day, [7, 10, 18]))                                 # cricket jersey no. (Dhoni 7, Sachin 10, Kohli 18)
def nelson(idxname):
    c = idx(idxname); r = c.pct_change().shift(-1) * 1e4; m = (c % 1000).values
    near = np.zeros(len(c), bool)
    for t in (111, 222, 333, 444, 555, 666, 777, 888, 999): near |= np.abs(m - t) <= 5
    return day_test(near, r.dropna().reindex(c.index))
IDEAS['nelson_111_nifty'] = lambda: nelson('NIFTY')                                                    # cricket ka 'Nelson' 111/222/333 — index level ke aakhri 3 ank
IDEAS['nelson_111_sensex'] = lambda: nelson('IN_SENSEX')
def pareto():
    # 80/20: saal ke top 20% dino ne us share ka kitna kul (absolute) chaal diya — zyada 'jhatke wale' share agle saal kaise
    ar = R.abs(); g = ar.groupby(ar.index.year)
    F = g.apply(lambda x: (x.apply(lambda s: s.dropna().sort_values(ascending=False).head(max(1, int(len(s.dropna()) * .2))).sum() / max(s.sum(), 1e-9))))
    F.index = pd.to_datetime([f'{y}-12-31' for y in F.index]); return year_test(F)
IDEAS['pareto_80_20'] = pareto
def lindy():   # Lindy effect: jitna purana (data me jitne saal), utna tikau -> agle saal
    first = C.apply(lambda s: s.first_valid_index()); YE = C.resample('YE').last().index
    F = pd.DataFrame({s: [(y - first[s]).days / 365 if first[s] is not None and y >= first[s] else np.nan for y in YE] for s in C.columns}, index=YE)
    return year_test(F)
IDEAS['lindy_age'] = lindy
def benford():  # accounting ka Benford niyam: roz ke turnover ke pehle ank Benford se kitne alag (MAD) -> zyada alag = gadbad? agle saal
    exp = np.log10(1 + 1 / np.arange(1, 10)); YE = []
    out = {}
    for y, g in V.groupby(V.index.year):
        fd = g.apply(lambda s: s[s > 0].astype(str).str.lstrip('0.').str[0])
        row = {}
        for s in g.columns:
            x = pd.to_numeric(fd[s], errors='coerce').dropna()
            if len(x) >= 100: f = np.bincount(x.astype(int), minlength=10)[1:10] / len(x); row[s] = np.abs(f - exp).mean()
        out[pd.Timestamp(f'{y}-12-31')] = row
    return year_test(pd.DataFrame(out).T)
IDEAS['benford_turnover'] = benford
def round_price():  # 'shubh ank': bhaav ke aakhri 3 ank 786 / 313 / 19 jaise -> agle din (placebo: koi bhi 7 aur aakhri-ank)
    last3 = (C.round(0) % 1000); y = R.shift(-1) * 1e4; ex = y.sub(y.mean(axis=1), axis=0); pm = per_mask(ex.index)
    def run(vals):
        m = last3.isin(vals); return {p: t_of(ex[q].where(m[q]).stack().values) for p, q in pm.items()}
    out = run([786, 313, 19, 92, 110, 40, 70])
    pl = np.array([run(list(rng.choice(1000, 7, replace=False)))['DISC'][1] for _ in range(60)])
    p = (np.sum(np.abs(pl[np.isfinite(pl)]) >= abs(out['DISC'][1])) + 1) / (np.isfinite(pl).sum() + 1)
    return out, p
IDEAS['price_ends_786_313_19'] = round_price

# ---- saal-chakra (lambi history: S&P 1928+, Nikkei 1965+, Sensex 1997+) — Benner (1875), dashak, US president chakra, sunspot ----
YPER = [('DISC', 1900, 1975), ('VAL', 1976, 2012), ('HOLD', 2013, 2030)]
def annual(name):
    c = idx(name); y = c.resample('YE').last().pct_change() * 100; y.index = y.index.year; return y.dropna()
def year_flag_test(flag_fn, names=('US_SP500', 'JP_NIKKEI', 'IN_SENSEX'), npl=30):
    Y = {nm: annual(nm) for nm in names}
    def pooled(shift=0):
        res = {}
        for p, a, b in YPER:
            xs = []
            for nm, y in Y.items():
                yrs = np.array(y.index); f = np.array([flag_fn(yr - shift) for yr in yrs]); m = (yrs >= a) & (yrs <= b)
                if (f & m).sum() >= 2 and (~f & m).sum() >= 2: xs += list(y.values[f & m] - y.values[~f & m].mean())
            x = np.array(xs); res[p] = (x.mean(), x.mean() / (x.std(ddof=1) / np.sqrt(len(x))) if len(x) > 2 else np.nan, len(x)) if len(x) else (np.nan, np.nan, 0)
        return res
    out = pooled(); pl = np.array([pooled(k)['DISC'][1] for k in range(1, npl + 1)])
    p = (np.sum(np.abs(pl[np.isfinite(pl)]) >= abs(out['DISC'][1])) + 1) / (np.isfinite(pl).sum() + 1) if np.isfinite(out['DISC'][1]) else np.nan
    return out, p
BENNER_C = [1924, 1931, 1942, 1951, 1958, 1969, 1978, 1985, 1996, 2005, 2012, 2023, 2032]   # 'hard times' = kharido (Benner ki table)
BENNER_B = [1926, 1935, 1945, 1953, 1962, 1972, 1980, 1989, 1999, 2007, 2016, 2026]         # 'good times' = becho
IDEAS['benner_buy_year_next'] = lambda: year_flag_test(lambda yr: (yr - 1) in BENNER_C)       # C-saal ke baad wala saal achha?
IDEAS['benner_sell_year_next'] = lambda: year_flag_test(lambda yr: (yr - 1) in BENNER_B)      # B-saal ke baad wala saal bura?
IDEAS['decennial_5'] = lambda: year_flag_test(lambda yr: yr % 10 == 5)                        # dashak chakra: 5 se khatam saal
IDEAS['decennial_7'] = lambda: year_flag_test(lambda yr: yr % 10 == 7)                        # 7 se khatam saal (1987, 2007 jhatke?)
IDEAS['us_president_year3'] = lambda: year_flag_test(lambda yr: yr % 4 == 3)                  # US chunav se pehle ka saal
def sunspot():
    f = os.environ.get('SUNSPOT', '/tmp/sunspot.csv')
    if not os.path.exists(f): raise RuntimeError('sunspot data nahi')
    d = pd.read_csv(f, sep=';', header=None); d = d[d[3] >= 0]; d.index = pd.to_datetime(dict(year=d[0], month=d[1], day=1)) + pd.offsets.MonthEnd(0)
    sm = d[3].rolling(13, center=True).mean(); rising = (sm.diff(6) > 0).shift(7)   # 13-mahine smooth, 7 mahine deri (bina aage dekhe)
    out = {}
    for nm in ('US_SP500',):
        c = idx(nm); m = c.resample('ME').last().pct_change() * 100; r = rising.reindex(m.index)
        for p, a, b in YPER:
            q = (m.index.year >= a) & (m.index.year <= b) & r.notna()
            x = m[q & (r == True)]; z = m[q & (r == False)]
            out[p] = (x.mean() - z.mean(), (x.mean() - z.mean()) / np.sqrt(x.var() / len(x) + z.var() / len(z)) if len(x) > 5 and len(z) > 5 else np.nan, len(x))
    return out, np.nan
IDEAS['sunspot_rising'] = sunspot
t0 = time.time(); IL = pd.read_csv(os.path.join(HERE, 'ideas.csv')); rows = []
for _, it in IL[IL.status == 'active'].iterrows():
    fn = IDEAS.get(it.id)
    if fn is None: continue
    try: out, p = fn()
    except Exception as e: print('fail', it.id, e); continue
    g = lambda k, i: out.get(k, (np.nan,) * 3)[i]
    verdict = 'PASS' if (np.isfinite(p) and p < 0.05 and np.sign(g('VAL', 1)) == np.sign(g('DISC', 1)) and abs(g('VAL', 1)) >= 1) else 'FAIL'
    if verdict == 'PASS' and np.sign(g('HOLD', 1)) == np.sign(g('DISC', 1)): verdict = 'PASS+HOLD'
    rows.append((time.strftime('%Y-%m-%d'), it.id, it.family, g('DISC', 0), g('DISC', 1), p, g('VAL', 0), g('VAL', 1), g('HOLD', 0), g('HOLD', 1), g('DISC', 2), verdict))
    print(it.id, verdict, round(time.time() - t0), flush=True)
L_ = pd.DataFrame(rows, columns=['run', 'id', 'family', 'eff_DISC', 't_DISC', 'p_placebo', 'eff_VAL', 't_VAL', 'eff_HOLD', 't_HOLD', 'n_DISC', 'verdict'])
lp = os.path.join(OUT, 'ledger.csv'); L_.to_csv(lp, mode='a', header=not os.path.exists(lp), index=False, float_format='%.3g')
md = ['# Hypo lab — aakhri run ' + time.strftime('%Y-%m-%d %H:%M'), '', 'eff: DAY/INDEX = bps/din farq; YEAR = top20% - bottom20% agle saal % . p = placebo (din/share ulat-pulat).', '',
      '| idea | family | eff DISC | t DISC | p | eff VAL | t VAL | eff HOLD | t HOLD | verdict |', '|---|---|---|---|---|---|---|---|---|---|']
for _, x in L_.iterrows(): md.append(f'| {x.id} | {x.family} | {x.eff_DISC:.2f} | {x.t_DISC:.2f} | {x.p_placebo:.3f} | {x.eff_VAL:.2f} | {x.t_VAL:.2f} | {x.eff_HOLD:.2f} | {x.t_HOLD:.2f} | {x.verdict} |')
open(os.path.join(OUT, 'summary.md'), 'w').write('\n'.join(md)); print('\n'.join(md))
