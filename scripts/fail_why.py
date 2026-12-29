"""# ROBOT — 'Kyon fail hua?' jaanch (Tosif 29 Dec 2026): "52% pass / 48% fail jaise nateeje par ruko mat — har study me haar wale
saudon ko dekho: us waqt kya ho raha tha (COVID, yudh, Iran-Israel, India-Pak, budget/chunav, FII bikri...), kya haar kisi daur me
ikatthi hai ya koi aur pattern hai, taaki aage waisa mahaul bane to pehle se khatra pata ho."
Har niyam (group_retest_clean SUCCESS list + Playbook momentum ka saral roop) ke HAR saude ko tag:
  A) Ghatna daur (hindsight, sirf samjhane ke liye): study/fail_why/events_calendar.csv — saude ke beech koi badi ghatna aayi? (EV_DURING)
  B) Mahaul tag (saude ke din pata hota, filter ban sakta): VIX>25, VIX 5 din me +20%, Nifty 52-hafte high se -10%/-20%, Nifty 200 DMA ke
     neeche, Nifty 5 din -4%, S&P500 5 din -3% / high se -10%, Brent 20 din +15%, FII index-futures long% kam (apne itihaas ka neeche 20%),
     budget/chunav-nateeja saude ke beech.
  C) Share ka apna haal (entry din): gap, 20 din chaal, 200 DMA se doori, 20 din volatility, volume anupaat, size group, din.
Nateeja: har niyam ki jeet% andar/bahar, haar ka kitna hissa ghatna-daur me (lift), haar ka pattern, aur CHETAVNI FILTER:
  filter DISC (2003-16) par chuna, VAL (2017-24H1) par pakka, HOLD (2024H2-aaj, locked) par jaancha + placebo (wahi filter random
  dino par 100 baar) — p<0.05 aur HOLD me bhi behtar = 'TIKA'. Ek niyam ke liye chuna filter baaki par bhi dekha (kitne niyamo par chala).
Out: study/fail_why/{summary.md, rules.csv, tags.csv, filters.csv, losers_pattern.csv, filter_global.csv}
env: PANEL=survfree SURV NSEH U500 ; ONLY (rule ids) ; MAX_TRADES (har niyam, default 40000) ; NPLAC (default 100)"""
import os, sys, json, time, numpy as np, pandas as pd, warnings; warnings.filterwarnings('ignore')
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(ROOT, 'scripts'))
os.environ.setdefault('PANEL', 'survfree')
import auto_tester as at
OUT = os.path.join(ROOT, 'study', 'fail_why'); os.makedirs(OUT, exist_ok=True)
MAXT = int(os.environ.get('MAX_TRADES', '40000')); NPLAC = int(os.environ.get('NPLAC', '100'))
ONLY = set(filter(None, os.environ.get('ONLY', '').split(','))); rng = np.random.default_rng(29)
PER = [('DISC', '2003-01-01', '2016-12-31'), ('VAL', '2017-01-01', '2024-06-30'), ('HOLD', '2024-07-01', '2030-01-01')]
t0 = time.time()
def log(*a): print(f'[{time.time()-t0:6.0f}s]', *a, flush=True)

# ---------- panel (wahi saaf panel jo group_retest_clean use karta hai) ----------
D = at.data('STOCKS'); ns = at.namespace(D); C = D['c']; ix = C.index; cols = list(C.columns); T, N = C.shape
turn = (D['c'] * D['v']).rolling(120, min_periods=60).median(); rk = np.nan_to_num(turn.rank(axis=1, ascending=False).values, nan=1e9)
COSTM = np.where(rk <= 100, 0.30, np.where(rk <= 250, 0.50, 0.80)); ONM = D['on'].values
LOCK = ((D['c'] >= D['h'] * 0.999) & (D['c'].pct_change() >= 0.045)).values
GRP = np.where(rk <= 100, 'LARGE', np.where(rk <= 250, 'MID', np.where(rk <= 1000, 'SMALL', 'MICRO')))
EWCUM = []; _r = (C.pct_change().where(D['on'])).values
for _g in (rk <= 100, (rk > 100) & (rk <= 250), (rk > 250) & (rk <= 1000), rk > 1000):
    _e = np.nan_to_num(np.nanmean(np.where(_g, _r, np.nan), axis=1)); EWCUM.append((_g, np.cumprod(1 + _e)))
Cv, Ov, Vv = C.values.astype('float32'), D['o'].values.astype('float32'), D['v'].values.astype('float32')
with np.errstate(all='ignore'):
    F_GAP = (Ov / np.vstack([np.full((1, N), np.nan), Cv[:-1]]) - 1) * 100
    F_R20 = (Cv / np.vstack([np.full((20, N), np.nan), Cv[:-20]]) - 1) * 100
    F_D200 = (C / C.rolling(200, min_periods=150).mean() - 1).values * 100
    F_VOL20 = (C.pct_change().where(D['on']).rolling(20, min_periods=15).std()).values * 100
    F_VR = Vv / (D['v'].rolling(20, min_periods=15).mean().shift(1).values)
FEAT = {'gap_%': F_GAP, 'chaal_20d_%': F_R20, '200dma_doori_%': F_D200, 'volatility_20d_%': F_VOL20, 'volume_anupaat': F_VR}
log('panel', C.shape)

# ---------- mahaul tag (din ke hisaab se; saude ke din pata) ----------
def ser(path, shift_day=False):
    d = pd.read_csv(path, parse_dates=['date']).drop_duplicates('date').set_index('date').sort_index(); s = d['close'][d['close'] > 0]
    if shift_day: s.index = s.index + pd.Timedelta(days=1)   # US/Brent ka close India ke agle din hi pata (India pehle band hota hai)
    return s.reindex(s.index.union(ix)).ffill().reindex(ix)
nif = ser(f'{ROOT}/data/NIFTY.csv'); vix = ser(f'{ROOT}/data/INDIAVIX.csv')
sp = ser(f'{ROOT}/data/global/US_SP500.csv', True); br = ser(f'{ROOT}/data/global/CMD_BRENT.csv', True)
TAG = {}
TAG['VIX>25'] = (vix > 25).values
TAG['VIX_5din_+20%'] = (vix / vix.shift(5) - 1 > 0.20).values
TAG['Nifty_high_se_-10%'] = (nif / nif.rolling(252, min_periods=60).max() - 1 < -0.10).values
TAG['Nifty_high_se_-20%'] = (nif / nif.rolling(252, min_periods=60).max() - 1 < -0.20).values
TAG['Nifty_200DMA_neeche'] = (nif < nif.rolling(200, min_periods=150).mean()).values
TAG['Nifty_5din_-4%'] = (nif / nif.shift(5) - 1 < -0.04).values
TAG['SP500_5din_-3%'] = (sp / sp.shift(5) - 1 < -0.03).values
TAG['SP500_high_se_-10%'] = (sp / sp.rolling(252, min_periods=60).max() - 1 < -0.10).values
TAG['Brent_20din_+15%'] = (br / br.shift(20) - 1 > 0.15).values
try:
    pf = pd.read_csv(f'{ROOT}/data/fii/participant_index_fut.csv', parse_dates=['date']).set_index('date').fii_long_pct.sort_index()
    thr = pf.expanding(250).quantile(0.2); fl = (pf < thr)   # apne bite itihaas ka neeche 20% (koi hindsight nahi)
    TAG['FII_futures_long_kam'] = fl.reindex(fl.index.union(ix)).ffill().reindex(ix).fillna(False).values.astype(bool)
except Exception as e: log('FII tag nahi', e)
for k in TAG: TAG[k] = np.nan_to_num(TAG[k].astype(float), nan=0).astype(bool)
# budget / chunav nateeja ka din saude ke beech (pehle se pata hota hai)
EVD = pd.read_csv(f'{OUT}/event_days.csv', parse_dates=['date']); evd = np.zeros(T, int)
for d in EVD.date:
    p = ix.searchsorted(d)
    if p < T: evd[p] = 1
EVD_CUM = np.r_[0, np.cumsum(evd)]
# ghatna daur (hindsight)
EVC = pd.read_csv(f'{OUT}/events_calendar.csv', parse_dates=['start', 'end'])
neg = np.zeros(T, bool); sev3 = np.zeros(T, bool); typ = {}
for r in EVC.itertuples():
    m = (ix >= r.start) & (ix <= r.end)
    if r.direction == 'neg':
        neg |= m; typ.setdefault(r.type, np.zeros(T, bool)); typ[r.type] |= m
        if r.severity >= 3: sev3 |= m
WIN = 10; NEGP_CUM = [np.r_[0, np.cumsum(np.roll(neg, k))] for k in (375, -375, 750, -750)]; EVDP_CUM = np.r_[0, np.cumsum(np.roll(evd, 37))]
NEG_CUM = np.r_[0, np.cumsum(neg)]; SEV3_CUM = np.r_[0, np.cumsum(sev3)]; TYP_CUM = {k: np.r_[0, np.cumsum(v)] for k, v in typ.items()}
def ev_name(t):
    d = ix[t]; h = EVC[(EVC.start <= d) & (EVC.end >= d) & (EVC.direction == 'neg')]
    return h.name.iloc[0] if len(h) else ''
pidx = {p: (ix >= pd.Timestamp(a)) & (ix <= pd.Timestamp(b)) for p, a, b in PER}
PERA = np.select([pidx['DISC'], pidx['VAL'], pidx['HOLD']], ['DISC', 'VAL', 'HOLD'], '')

def nonover(days, hold):
    out = []; last = -10**9
    for d in days:
        if d >= last + hold: out.append(d); last = d
    return out

def frame_trades(tt, jj, net, edge, kx, rid, passset):
    tt = np.asarray(tt, int); jj = np.asarray(jj, int); kx = np.maximum(np.asarray(kx, int), 1); te = np.clip(tt + kx, 0, T - 1)
    df = pd.DataFrame(dict(t=tt, j=jj, net=net, edge=edge, kx=kx))
    df['per'] = PERA[tt]; df['grp'] = GRP[tt, jj]; df['dow'] = ix[tt].dayofweek; df['share'] = [cols[j] for j in jj]
    df['pass_share'] = df.share.isin(passset)
    for k, A in FEAT.items(): df[k] = A[tt, jj]
    for k, A in TAG.items(): df['T:' + k] = A[tt]
    # 30 Dec fix: ghatna/budget ko SAUDE KI LAMBAI (kx) se nahi, entry se FIXED 10 din ki khidki se jodo — warna lambe (jo target tak nahi
    # pahunche, zyada tar haare) saude har tareekh ko zyada 'chhoote' hain: random tareekh par bhi ~70% niyam 'kharab' dikhte the (placebo se pakda)
    tf = np.clip(tt + WIN, 0, T - 1)
    df['T:budget/chunav_10din'] = (EVD_CUM[tf + 1] - EVD_CUM[tt + 1]) > 0
    df['T:PLACEBO_budget_khiska'] = (EVDP_CUM[tf + 1] - EVDP_CUM[tt + 1]) > 0   # jaanch: random khiskaye din — isse farq nahi aana chahiye
    df['EV_DURING'] = (NEG_CUM[tf + 1] - NEG_CUM[tt]) > 0
    df['EV_DURING_bada'] = (SEV3_CUM[tf + 1] - SEV3_CUM[tt]) > 0
    for i, cu in enumerate(NEGP_CUM): df[f'PL:ev{i}'] = (cu[tf + 1] - cu[tt]) > 0   # placebo calendar (1.5/3 saal khiska)
    for k, cu in TYP_CUM.items(): df['EV:' + k] = (cu[tf + 1] - cu[tt]) > 0
    df['win'] = df.net > 0; df['rule'] = rid
    return df[df.per != '']

def rule_trades(s, passset):
    sp_ = dict(s['spec']); rid = s['rule_id']
    S = at.ev(sp_['entry'], ns, C).values; R, hold = at.simulate(D, ns, sp_); KX = at.simulate.last_kx.astype(int)
    S = S & np.isfinite(R) & ONM & (rk <= 2000) & ~LOCK
    ti = np.arange(T)[:, None]; xi = np.clip(ti + np.maximum(KX, 1), 0, T - 1); B = np.full(R.shape, np.nan)
    for gm_, cu in EWCUM: B = np.where(gm_, (cu[xi] / cu[ti] - 1) * 100, B)
    TT, JJ = [], []
    for j in range(N):
        d = np.where(S[:, j])[0]
        if len(d): tk = nonover(d, hold); TT += tk; JJ += [j] * len(tk)
    TT = np.array(TT, int); JJ = np.array(JJ, int)
    if len(TT) > MAXT:   # bahut saude: pass-share wale sab rakho, baaki random namoona
        keep = np.isin(np.array(cols)[JJ], list(passset)); idx = np.where(~keep)[0]
        sel = np.r_[np.where(keep)[0], rng.choice(idx, max(0, MAXT - keep.sum()), replace=False)] if len(idx) else np.where(keep)[0]
        TT, JJ = TT[sel], JJ[sel]
    net = R[TT, JJ] - COSTM[TT, JJ]; edge = R[TT, JJ] - B[TT, JJ] - COSTM[TT, JJ]
    return frame_trades(TT, JJ, net, edge, KX[TT, JJ], rid, passset), hold

def playbook_trades(lo, hi, rid):
    """Playbook momentum ka SARAL roop (residual-momentum aur delivery filter ke bina): har mahine ke aakhri din turnover rank lo-hi me
    rank(12-1 momentum)+rank(kam 250d volatility) -> top 15, agle mahine ke aakhri din tak (harek share = ek saudा). kharch 0.4/0.8% har taraf."""
    me = pd.Series(np.arange(T), index=ix).groupby(ix.to_period('M')).last().values
    with np.errstate(all='ignore'):
        mom = Cv / np.vstack([np.full((252, N), np.nan), Cv[:-252]]) / (Cv / np.vstack([np.full((21, N), np.nan), Cv[:-21]]))
        vol = (C.pct_change().where(D['on']).rolling(250, min_periods=200).std()).values
    TT, JJ, NET, EDG, KX = [], [], [], [], []; cost = 0.8 if hi <= 500 else 1.6
    for a, b in zip(me[:-1], me[1:]):
        g = (rk[a] > lo) & (rk[a] <= hi) & ONM[a] & np.isfinite(mom[a]) & np.isfinite(vol[a])
        if g.sum() < 40: continue
        sc = pd.Series(mom[a][g]).rank().values + pd.Series(-vol[a][g]).rank().values; jj = np.where(g)[0][np.argsort(-sc)[:15]]
        e0 = a + 1
        if e0 >= b: continue
        r = (Cv[b, jj] / Cv[e0, jj] - 1) * 100; gall = np.where(g)[0]; bench = np.nanmean(Cv[b, gall] / Cv[e0, gall] - 1) * 100
        ok = np.isfinite(r); TT += [e0] * ok.sum(); JJ += list(jj[ok]); NET += list(r[ok] - cost); EDG += list(r[ok] - bench - cost); KX += [b - e0] * ok.sum()
    return frame_trades(TT, JJ, np.array(NET), np.array(EDG), KX, rid, set()), 21

# ---------- vishleshan ----------
def wr(x): return round(100 * x.win.mean(), 1) if len(x) else np.nan
def ae(x): return round(x.edge.mean(), 3) if len(x) else np.nan
TAGCOLS = None
def analyze(df, rid, key):
    global TAGCOLS
    TAGCOLS = [c for c in df.columns if c.startswith(('T:', 'EV'))]
    base = dict(rule_id=rid, key=key, n=len(df), win=wr(df), avg_net=round(df.net.mean(), 3), avg_edge=ae(df))
    for p in ('DISC', 'VAL', 'HOLD'): base[f'{p}_n'] = int((df.per == p).sum()); base[f'{p}_win'] = wr(df[df.per == p]); base[f'{p}_edge'] = ae(df[df.per == p])
    L = df[~df.win]; tags = []
    for c in TAGCOLS:
        m = df[c].values
        if m.sum() < 10: continue
        tags.append(dict(rule_id=rid, tag=c, n_in=int(m.sum()), share_in=round(100 * m.mean(), 1), win_in=wr(df[m]), win_out=wr(df[~m]),
                         edge_in=ae(df[m]), edge_out=ae(df[~m]), haar_me_hissa=round(100 * L[c].mean(), 1) if len(L) else np.nan,
                         lift=round(L[c].mean() / max(m.mean(), 1e-9), 2) if len(L) else np.nan))
    TG = pd.DataFrame(tags)
    pg = [wr(df[~df[c]]) - wr(df[df[c]]) for c in df.columns if c.startswith('PL:') and df[c].sum() >= 10]
    pe = [ae(df[~df[c]]) - ae(df[df[c]]) for c in df.columns if c.startswith('PL:') and df[c].sum() >= 10]
    base['placebo_win_gap'] = round(float(np.mean(pg)), 1) if pg else np.nan; base['placebo_edge_gap'] = round(float(np.mean(pe)), 3) if pe else np.nan
    evr = TG[TG.tag == 'EV_DURING']
    if len(evr):
        e = evr.iloc[0]; base.update(ev_share=e.share_in, ev_win_in=e.win_in, ev_win_out=e.win_out, ev_haar_hissa=e.haar_me_hissa, ev_lift=e.lift,
                                     ev_edge_in=e.edge_in, ev_edge_out=e.edge_out)
    # haar ka pattern (share ka apna haal): har feature ke 5 hisse DISC se, kaunsa hissa DISC aur VAL dono me sabse kharab
    pats = []; DD = df[df.per == 'DISC']
    for f in FEAT:
        q = DD[f].quantile([.2, .4, .6, .8]).values
        if not np.all(np.isfinite(q)) or len(np.unique(q)) < 4: continue
        b = np.digitize(df[f].values, q); df['_b'] = b
        for k in range(5):
            row = dict(rule_id=rid, feature=f, hissa=k + 1, seema=f'{(q[k-1] if k else -np.inf):.2f}..{(q[k] if k < 4 else np.inf):.2f}')
            for p in ('DISC', 'VAL', 'HOLD'):
                x = df[(df.per == p)]; row[f'{p}_win_in'] = wr(x[x._b == k]); row[f'{p}_win_out'] = wr(x[x._b != k]); row[f'{p}_edge_in'] = ae(x[x._b == k]); row[f'{p}_edge_out'] = ae(x[x._b != k])
            pats.append(row)
    for g in ('LARGE', 'MID', 'SMALL', 'MICRO'):
        row = dict(rule_id=rid, feature='size', hissa=g, seema=g)
        for p in ('DISC', 'VAL', 'HOLD'):
            x = df[df.per == p]; m = x.grp == g; row[f'{p}_win_in'] = wr(x[m]); row[f'{p}_win_out'] = wr(x[~m]); row[f'{p}_edge_in'] = ae(x[m]); row[f'{p}_edge_out'] = ae(x[~m])
        pats.append(row)
    df.drop(columns='_b', errors='ignore', inplace=True)
    PT = pd.DataFrame(pats)
    # ---------- chetavni filter: DISC par chuno, VAL par pakka, HOLD par jaancho, placebo ----------
    cands = [('tag', c) for c in TAGCOLS if c.startswith('T:')]
    for r in PT.itertuples():
        if r.feature != 'size': cands.append(('feat', (r.feature, r.hissa)))
    def mask(kind, c):
        if kind == 'tag': return df[c].values
        f, h = c; q = DD[f].quantile([.2, .4, .6, .8]).values; return np.digitize(df[f].values, q) == h - 1
    per = df.per.values; ed = df.edge.values; best = []
    for kind, c in cands:
        m = mask(kind, c); keep = ~m; res = {}
        for p in ('DISC', 'VAL', 'HOLD'):
            a = per == p; k = a & keep
            res[p] = (k.sum(), a.sum(), np.nanmean(ed[k]) - np.nanmean(ed[a]) if k.sum() >= 10 and a.sum() else np.nan)
        if not (res['DISC'][0] >= 0.5 * res['DISC'][1] and (res['DISC'][2] or 0) >= 0.15 and (res['VAL'][2] or 0) > 0): continue
        # placebo: utne hi saude random hatao (din-tag ke liye: tag ko samay me khiskao)
        dv = (per == 'DISC') | (per == 'VAL'); real = np.nanmean(ed[dv & keep]) - np.nanmean(ed[dv]); pl = []
        tt = df.t.values
        for _ in range(NPLAC):
            if kind == 'tag':
                full = TAG.get(c[2:]);
                if full is None: full = np.zeros(T, bool); full[tt[m]] = True
                mm = np.roll(full, rng.integers(250, T - 250))[tt]
            else: mm = rng.random(len(df)) < m.mean()
            pl.append(np.nanmean(ed[dv & ~mm]) - np.nanmean(ed[dv]))
        pv = float(np.mean(np.array(pl) >= real))
        held = res['HOLD'][0] >= 20 and (res['HOLD'][2] or -1) > 0
        best.append(dict(rule_id=rid, filter=(c if kind == 'tag' else f'skip {c[0]} hissa {c[1]}'), kind=kind, hata_DISC_pct=round(100 * (1 - res['DISC'][0] / max(res['DISC'][1], 1)), 1),
                         gain_DISC=round(res['DISC'][2], 3), gain_VAL=round(res['VAL'][2], 3), gain_HOLD=round(res['HOLD'][2], 3) if np.isfinite(res['HOLD'][2]) else np.nan,
                         HOLD_n_bacha=int(res['HOLD'][0]), placebo_p=round(pv, 3), verdict='TIKA' if (pv < 0.05 and held) else ('HOLD_FAIL' if pv < 0.05 else 'TUKKA')))
    return base, TG, PT, pd.DataFrame(best)

def main():
    summ = pd.read_csv(f'{ROOT}/study/group_retest_clean/rules_summary.csv'); succ = summ[summ.verdict == 'SUCCESS'].drop_duplicates('rule_id')
    sp_ = pd.read_csv(f'{ROOT}/study/group_retest_clean/shares_pass.csv'); passmap = sp_.groupby('rule_id').share.apply(set).to_dict()
    specs = {s['rule_id']: s for s in (json.loads(l) for l in open(at.SPECS) if l.strip())}
    todo = [r for r in succ.itertuples() if r.rule_id in specs and (not ONLY or r.rule_id in ONLY)]
    jobs = [('PB_MID', 'Playbook momentum MID (saral roop)'), ('PB_SMALL', 'Playbook momentum SMALL (saral roop)')] if (not ONLY or {'PB_MID', 'PB_SMALL'} & ONLY) else []
    RULES, TAGS, PATS, FILT, ALL = [], [], [], [], []
    for rid, key in jobs + [(r.rule_id, r.key) for r in todo]:
        try:
            if rid.startswith('PB_'): df, hold = playbook_trades(100, 500, rid) if rid == 'PB_MID' else playbook_trades(500, 1000, rid)
            else: df, hold = rule_trades(specs[rid], passmap.get(rid, set()))
            if len(df) < 60: log(rid, 'kam saude', len(df)); continue
            b, tg, pt, fl = analyze(df, rid, key)
            r0 = summ[summ.rule_id == rid]
            b['hold'] = hold; b['shares_pass'] = int(r0.shares_pass.iloc[0]) if len(r0) else np.nan; b['placebo'] = float(r0.placebo.iloc[0]) if len(r0) else np.nan
            b['tukka_shak'] = bool(len(r0) and r0.shares_pass.iloc[0] < 2 * max(r0.placebo.iloc[0], 0.5))
            b['bug_shak'] = bool(b['win'] >= 95 or b['avg_edge'] >= 5)   # 29 Dec sabak: 100% jeet / bahut bada edge = pehle bug dhoondho
            # sabse bade 5 haar: kis ghatna me
            L = df.nsmallest(5, 'net'); b['bade_ghaate'] = '; '.join(f"{ix[t].date()} {cols[j]} {n:.1f}% {ev_name(t) or '-'}" for t, j, n in zip(L.t, L.j, L.net))
            RULES.append(b); TAGS.append(tg); PATS.append(pt); FILT.append(fl)
            ALL.append(df[['rule', 't', 'per', 'edge', 'win'] + [c for c in df.columns if c.startswith('T:')]])
            log(rid, 'n', len(df), 'win', b['win'], 'ev_in', b.get('ev_win_in'), 'ev_out', b.get('ev_win_out'), 'filters', len(fl), 'tika', int((fl.verdict == 'TIKA').sum()) if len(fl) else 0)
        except Exception as e:
            log(rid, 'ERROR', str(e)[:120])
    R = pd.DataFrame(RULES); TG = pd.concat(TAGS); PT = pd.concat(PATS); FL = pd.concat(FILT) if FILT else pd.DataFrame()
    # ---------- global: har mahaul tag sab niyamo par (har niyam barabar vazan) ----------
    A = pd.concat(ALL); glob_ = []
    for c in [c for c in A.columns if c.startswith('T:')]:
        row = dict(tag=c)
        for p in ('DISC', 'VAL', 'HOLD'):
            x = A[A.per == p]; g = x.groupby('rule').apply(lambda z: z.loc[z[c], 'edge'].mean() - z.loc[~z[c], 'edge'].mean() if z[c].sum() >= 10 else np.nan).dropna()
            row[f'{p}_niyam'] = len(g); row[f'{p}_kharab_pct'] = round(100 * (g < 0).mean(), 1) if len(g) else np.nan; row[f'{p}_farq_median'] = round(g.median(), 3) if len(g) else np.nan
        row['pakki_chetavni'] = bool(all((row[f'{p}_kharab_pct'] or 0) >= 60 for p in ('DISC', 'VAL', 'HOLD')))
        glob_.append(row)
    GL = pd.DataFrame(glob_)
    for d_, fn in ((R, 'rules.csv'), (TG, 'tags.csv'), (PT, 'losers_pattern.csv'), (FL, 'filters.csv'), (GL, 'filter_global.csv')): d_.to_csv(f'{OUT}/{fn}', index=False)
    write_summary(R, TG, FL, GL)

def write_summary(R, TG, FL, GL):
    R = R.copy(); R['ev_gap'] = (R.ev_win_out - R.ev_win_in) - R.placebo_win_gap.fillna(0)   # placebo calendar ka farq ghata kar
    R['edge_gap'] = (R.ev_edge_out - R.ev_edge_in) - R.placebo_edge_gap.fillna(0)   # edge = size-group EW se farq: bazaar ka girna hata kar bhi kharab?
    R['kaaran'] = np.where(R.bug_shak, 'BUG-shak (pehle code jaancho)', np.where((R.ev_gap >= 8) & (R.ev_haar_hissa >= 15) & (R.edge_gap >= 0.3), 'GHATNA-daur me zyada haar (bazaar se bhi kharab)',
                  np.where((R.ev_gap >= 8) & (R.ev_haar_hissa >= 15), 'GHATNA-daur me haar = sirf bazaar gira (edge theek)',
                  np.where(R.ev_gap <= -5, 'ghatna-daur me ULTA zyada jeet', 'ghatna ka asar kam -> doosra kaaran'))))
    tika = FL[FL.verdict == 'TIKA'] if len(FL) else FL
    L = [f'# Kyon fail hua? — robot ({time.strftime("%Y-%m-%d")})', '',
         'Har pass niyam ke saude: badi ghatna (COVID, yudh, Iran-Israel, India-Pak, budget/chunav, FII bikri...) ke daur me jeet% kitni vs baaki din.',
         'Daur: DISC 2003-16 (filter chuna) | VAL 2017-24H1 (pakka) | HOLD 2024H2-aaj (locked jaanch). Placebo = wahi filter random dino par 100 baar.',
         'Ghatna = entry ke 10 kaarobaari din ke andar ghatna-daur. Farq me se placebo calendar (1.5/3 saal khiska) ka farq ghataya. PLACEBO_budget_khiska tag = jaanch (isme farq aaya to tareeka galat).', '',
         f'Niyam jaanche: {len(R)} | ghatna-daur me zyada haar: {(R.kaaran.str.startswith("GHATNA")).sum()} | ulta (ghatna me jeet): {(R.kaaran.str.contains("ULTA")).sum()} | '
         f'(inme bazaar se bhi kharab: {(R.kaaran.str.contains("bazaar se bhi")).sum()}) | doosra kaaran: {(R.kaaran.str.startswith("ghatna ka")).sum()} | bug-shak: {R.bug_shak.sum()} | tukka-shak (shares ~ placebo): {R.tukka_shak.sum()}', '',
         '## Sab par lagu chetavni (mahaul tag, har niyam barabar) — pakki = DISC, VAL, HOLD teeno me >=60% niyam kharab', '']
    for r in GL.sort_values('VAL_kharab_pct', ascending=False).itertuples():
        L.append(f"- {r.tag[2:]}: kharab niyam DISC {r.DISC_kharab_pct}% / VAL {r.VAL_kharab_pct}% / HOLD {r.HOLD_kharab_pct}% (median farq edge VAL {r.VAL_farq_median}) {'<- PAKKI CHETAVNI' if r.pakki_chetavni else ''}")
    L += ['', '## Har niyam (jeet% kul | ghatna-daur andar / bahar | haar ka % ghatna me | kaaran | TIKA filter)', '']
    for r in R.sort_values('ev_gap', ascending=False).itertuples():
        f = tika[tika.rule_id == r.rule_id].sort_values('gain_VAL', ascending=False)['filter'].head(2).tolist() if len(tika) else []
        L.append(f"- {r.rule_id} {r.key}: jeet {r.win}% (n {r.n}) | ghatna {r.ev_win_in}% / baaki {r.ev_win_out}% (edge {r.ev_edge_in:+.2f} / {r.ev_edge_out:+.2f}) | haar me ghatna {r.ev_haar_hissa}% (lift {r.ev_lift}) | {r.kaaran}"
                 f"{' | TUKKA-shak' if r.tukka_shak else ''} | filter: {', '.join(f) or '-'}")
    L += ['', '## TIKE filter (p<0.05 placebo + HOLD me bhi behtar)', '']
    if len(tika):
        for r in tika.sort_values('gain_HOLD', ascending=False).head(60).itertuples():
            L.append(f"- {r.rule_id}: {r.filter} | hatate {r.hata_DISC_pct}% saude | edge +{r.gain_DISC} DISC / +{r.gain_VAL} VAL / {r.gain_HOLD:+} HOLD | p {r.placebo_p}")
    open(f'{OUT}/summary.md', 'w').write('\n'.join(L) + '\n'); print('\n'.join(L[:40]))

if __name__ == '__main__':
    if os.environ.get('SUMMARY_ONLY'):   # sirf summary.md dobara (CSV se)
        rd = lambda f: pd.read_csv(f'{OUT}/{f}'); write_summary(rd('rules.csv'), rd('tags.csv'), rd('filters.csv'), rd('filter_global.csv'))
    else: main()
