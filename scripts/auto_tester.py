"""Auto tester robot (Tosif 9 Dec 2026: "kaam fast ho"). Runs every daily-price spec from study/experts/auto_test/specs.jsonl
(made by rule_spec.py) on real data - NO AI here, every number comes from this code.
Targets: NIFTY (2007+), BANKNIFTY, STOCKS (~1,000-1,500 liquid stocks 2002+, universe500 branch via study/ni_common.py).
Test, per rule:
  * trade = signal at day close -> entry (close or next open) -> early exit expr / stop / target (stop checked first) / hold days
  * non-overlapping trades only (next trade after the previous one's hold ends) so t-stat is not inflated
  * edge: STOCKS = vs all stocks on the SAME dates (market mood removed); index = vs the same trade entered on any day
  * costs: index 0.05%, stocks 0.25% round trip
  * both halves of history must agree; every number in the rule and the hold days are moved +-25% / x0.5 x2 (robustness)
Verdict: PASS (edge>0, t>=2, net>0, both halves +, >=60% variants ok) / WEAK / FAIL / KAM DATA (<20 trades).
PASS = only a candidate: Claude judges it, then forward/paper. Rules needing other data are counted (DATA: intraday ...)
so the data robot knows what to fetch. Repeats (same key or same spec) are not tested twice.
Out: study/experts/auto_test/results.csv (append), summary.md. test_queue.csv is not edited (other robots append to it). FUND rows come from fund_tester.py (same results.csv)."""
import os, sys, re, csv, json, time
import numpy as np, pandas as pd, warnings
warnings.filterwarnings("ignore")

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
E = os.path.join(ROOT, 'study', 'experts'); OUT = os.path.join(E, 'auto_test')
SPECS, RES, SUM = (os.path.join(OUT, f) for f in ('specs.jsonl', 'results.csv', 'summary.md'))
COLS = ['rule_id', 'key', 'category', 'target', 'side', 'entry', 'entry_at', 'hold', 'exit', 'stop', 'tgt', 'verdict', 'trades',
        'avg_net', 'win', 'edge', 'med_edge', 't', 'edge_h1', 'edge_h2', 'robust', 'utc', 'note']
COST = {'NIFTY': 0.05, 'BANKNIFTY': 0.05, 'STOCKS': 0.25}
BAD = re.compile(r'__|\b(import|lambda|exec|eval|open\s*\(|getattr|globals|locals)\b|\.[A-Za-z_]')
MAX_TESTS = int(os.environ.get('MAX_TESTS', '150'))
STOP_AT = float(os.environ.get('JOB_T0', '0') or 0) + float(os.environ.get('TEST_BUDGET_MIN', '75')) * 60 if os.environ.get('JOB_T0') else 0


def idx_frame(name):
    d = pd.read_csv(os.path.join(ROOT, 'data', name + '.csv'), parse_dates=['date']).drop_duplicates('date').set_index('date').sort_index()
    d = d[d.close > 0]
    return {k: d[[c]].rename(columns={c: name}) for k, c in (('o', 'open'), ('h', 'high'), ('l', 'low'), ('c', 'close'), ('v', 'volume'))}


_cache = {}
def data(target):
    if target in _cache: return _cache[target]
    if target == 'STOCKS' and os.environ.get('PANEL') == 'survfree':   # 20 Dec 2026 r340: survivorship-free sab-NSE panel (delisted sahit)
        sys.path.insert(0, os.path.join(ROOT, 'study', 'champion'))
        import surv_ohlc
        P = surv_ohlc.load(); D = {k: P[k] for k in ('o', 'h', 'l', 'c', 'v')}; D['on'] = P['on']
    elif target == 'STOCKS':
        sys.path.insert(0, os.path.join(ROOT, 'study'))
        import ni_common as c
        if not os.path.isdir(c.U) and not os.path.exists(c.CACHE): raise RuntimeError('stock panel (universe500) nahi mila')
        P = c.load(); D = {'o': P['o'], 'h': P['h'], 'l': P['l'], 'c': P['a'], 'v': P['v']}   # adj OHLC
    else:
        D = idx_frame(target)
    ix = D['c'].index
    def bc(name):
        s = idx_frame(name)['c'].iloc[:, 0].reindex(ix).ffill()
        return pd.DataFrame(np.repeat(s.values[:, None], D['c'].shape[1], 1), index=ix, columns=D['c'].columns)
    D['vix'], D['nifty'] = bc('INDIAVIX'), bc('NIFTY')
    _cache[target] = D
    return D


def namespace(D):
    C, H, L, O, V = D['c'], D['h'], D['l'], D['o'], D['v']
    ix, cols = C.index, C.columns
    def frame(vals): return pd.DataFrame(np.repeat(np.asarray(vals)[:, None], len(cols), 1), index=ix, columns=cols)
    def rsi(n=14, x=None):
        x = C if x is None else x; d = x.diff()
        up = d.clip(lower=0).ewm(alpha=1 / n, adjust=False, min_periods=n).mean(); dn = (-d.clip(upper=0)).ewm(alpha=1 / n, adjust=False, min_periods=n).mean()
        return 100 - 100 / (1 + up / dn.replace(0, np.nan))
    def atr(n=14):
        tr = pd.concat([H - L, (H - C.shift(1)).abs(), (L - C.shift(1)).abs()]).groupby(level=0).max()
        return tr.rolling(n, min_periods=n).mean()
    def crossup(x, y):
        y1 = y.shift(1) if hasattr(y, 'shift') else y
        return (x > y) & (x.shift(1) <= y1)
    def crossdown(x, y):
        y1 = y.shift(1) if hasattr(y, 'shift') else y
        return (x < y) & (x.shift(1) >= y1)
    per = pd.Series(ix.to_period('M'), index=ix)
    dom = per.groupby(per).cumcount() + 1; dom_last = per.groupby(per).cumcount(ascending=False) + 1
    return {'close': C, 'open': O, 'high': H, 'low': L, 'volume': V, 'vix': D['vix'], 'nifty': D['nifty'],
            'sma': lambda x, n: x.rolling(int(n), min_periods=int(n)).mean(),
            'ema': lambda x, n: x.ewm(span=int(n), adjust=False, min_periods=int(n)).mean(),
            'rsi': lambda n=14, x=None: rsi(int(n), x), 'ret': lambda n=1: (C / C.shift(int(n)) - 1) * 100,
            'hh': lambda n: H.rolling(int(n), min_periods=int(n)).max().shift(1), 'll': lambda n: L.rolling(int(n), min_periods=int(n)).min().shift(1),
            'hhc': lambda n: C.rolling(int(n), min_periods=int(n)).max().shift(1), 'llc': lambda n: C.rolling(int(n), min_periods=int(n)).min().shift(1),
            'atr': lambda n=14: atr(int(n)), 'avgvol': lambda n=20: V.rolling(int(n), min_periods=int(n)).mean().shift(1),
            'gap': (O / C.shift(1) - 1) * 100, 'prev': lambda x, k=1: x.shift(int(k)),
            'dow': frame(ix.dayofweek), 'month': frame(ix.month), 'dom': frame(dom.values), 'dom_last': frame(dom_last.values),
            'crossup': crossup, 'crossdown': crossdown, 'abs': abs, 'max': np.maximum, 'min': np.minimum}


def ev(expr, ns, like):
    if not expr or not str(expr).strip(): return None
    if BAD.search(str(expr).replace('np.', '')): raise ValueError('expression me mana cheez')
    x = eval(str(expr), {'__builtins__': {}}, ns)
    if isinstance(x, (bool, np.bool_)): x = pd.DataFrame(bool(x), index=like.index, columns=like.columns)
    return x.reindex_like(like).fillna(False).astype(bool)


def simulate(D, ns, sp):
    C, H, L, O = (D[k].values.astype(float) for k in ('c', 'h', 'l', 'o'))
    T = C.shape[0]; hold = int(min(max(int(sp.get('hold_days') or 10), 1), 60)); s = -1.0 if sp.get('side') == 'short' else 1.0
    E0 = np.vstack([O[1:], np.full((1, C.shape[1]), np.nan)]) if sp.get('entry_at') == 'next_open' else C.copy()
    X = ev(sp.get('exit'), ns, D['c']); X = X.values if X is not None else None
    st = abs(float(sp['stop_pct'])) if sp.get('stop_pct') not in (None, '', 0) else None   # 29 Dec 2026: abs() — AI ne stop -9.9 likha to purana code
    tg = abs(float(sp['target_pct'])) if sp.get('target_pct') not in (None, '', 0) else None  # use +9.9% munafa maan leta tha (100% jeet, t~100 = jhootha PASS)
    R = np.full(C.shape, np.nan); alive = np.isfinite(E0) & (E0 > 0); KX = np.zeros(C.shape, dtype=np.int16)   # KX: kitne din baad nikle (r340)
    def sh(A, k): return np.vstack([A[k:], np.full((k, A.shape[1]), np.nan)])
    with np.errstate(invalid='ignore', divide='ignore'):
        for k in range(1, hold + 1):
            hk, lk, ck = sh(H, k), sh(L, k), sh(C, k)
            worst = (lk / E0 - 1) * 100 if s > 0 else -(hk / E0 - 1) * 100
            best = (hk / E0 - 1) * 100 if s > 0 else -(lk / E0 - 1) * 100
            cr = s * (ck / E0 - 1) * 100
            miss = alive & ~np.isfinite(ck); alive &= ~miss                      # data khatam -> trade NaN
            if st is not None:
                hit = alive & (worst <= -st); R[hit] = -st; KX[hit] = k; alive &= ~hit
            if tg is not None:
                hit = alive & (best >= tg); R[hit] = tg; KX[hit] = k; alive &= ~hit
            if X is not None:
                hit = alive & sh(X.astype(float), k).astype(bool) & np.isfinite(cr); R[hit] = cr[hit]; KX[hit] = k; alive &= ~hit
            if k == hold:
                R[alive] = cr[alive]; KX[alive] = k
    if C.shape[1] > 1 and 'on' not in D:                                       # STOCKS: split/bonus galti wale trade hatao (survfree panel pehle se saaf: asli crash rakho)
        with np.errstate(invalid='ignore', divide='ignore'):
            d1 = np.abs(np.vstack([np.full((1, C.shape[1]), np.nan), C[1:] / C[:-1] - 1]))
        big = np.nan_to_num(d1, nan=0) > 0.35
        cnt = np.cumsum(big, axis=0)
        win = cnt - np.vstack([cnt[hold:], np.full((hold, C.shape[1]), cnt[-1])])   # (t, t+hold] me koi bada jhatka?
        R[win != 0] = np.nan
    simulate.last_kx = KX
    return R, hold


def stats(D, ns, sp, target):
    S = ev(sp['entry'], ns, D['c']).values
    if target == 'STOCKS' and sp.get('entry_at') != 'next_open':               # r193 (9 Dec): circuit-jaisa din (close~high) par close me
        Cv, Hv, Lv = D['c'].values, D['h'].values, D['l'].values               # khareed asli nahi -> 5-din HH/HL ka 'PASS' isi se tha
        with np.errstate(invalid='ignore'):
            S = S & ~((Cv >= Hv * 0.998) if sp.get('side') != 'short' else (Cv <= Lv * 1.002))
    R, hold = simulate(D, ns, sp)
    S = S & np.isfinite(R)
    allm = np.nanmean(R, axis=1)                                               # same trade, any stock / any day
    uncond = np.nanmean(R)
    dates = np.where(S.any(axis=1))[0]
    take, last = [], -10 ** 9
    for d in dates:
        if d >= last + hold: take.append(d); last = d
    if len(take) < 20: return dict(trades=len(take), verdict='KAM DATA')
    take = np.array(take)
    val = np.array([np.nanmean(np.where(S[d], R[d], np.nan)) for d in take])
    base = allm[take] if target == 'STOCKS' else np.full(len(take), uncond)
    diff = val - base; cost = COST[target]
    def t_of(x): return float(np.mean(x) / (np.std(x, ddof=1) / np.sqrt(len(x)))) if len(x) > 2 and np.std(x) > 0 else 0.0
    h = len(diff) // 2
    return dict(trades=len(take), avg_net=float(np.mean(val) - cost), win=float(np.mean(val - cost > 0) * 100),
                edge=float(np.mean(diff)), med_edge=float(np.median(diff)), t=t_of(diff), edge_h1=float(np.mean(diff[:h])), edge_h2=float(np.mean(diff[h:])))


NUM = re.compile(r'(?<![\w.])\d+(?:\.\d+)?')
def variants(sp):
    out = []
    nums = list(NUM.finditer(sp['entry']))[:6]
    for m in nums:
        v = float(m.group())
        for f in (0.75, 1.25):
            nv = v * f; nv = str(max(1, int(round(nv)))) if '.' not in m.group() else f'{nv:.2f}'
            if nv == m.group(): continue
            out.append(dict(sp, entry=sp['entry'][:m.start()] + nv + sp['entry'][m.end():]))
    hd = int(sp.get('hold_days') or 10)
    for f in (0.5, 2):
        nh = max(1, min(60, int(round(hd * f))))
        if nh != hd: out.append(dict(sp, hold_days=nh))
    return out[:12]


def test(sp):
    target = sp.get('target') if sp.get('target') in COST else 'STOCKS'
    D = data(target); ns = namespace(D)
    m = stats(D, ns, sp, target)
    if 'verdict' in m: return target, m, ''
    ok = n = 0
    for v in variants(sp):
        try:
            mv = stats(D, ns, v, target); n += 1
            ok += int(mv.get('edge', -1) > 0 and mv.get('t', 0) >= 1)
        except Exception:
            pass
    m['robust'] = ok / n if n else 0.0
    m['verdict'] = verdict(m)
    return target, m, f'{n} variants'


MIN_EDGE = 0.3      # % per trade: isse chhota fayda kharche/slippage me khatam (10 Dec: 0.03% wale 'PASS' hataye)
def verdict(m):
    f = lambda k: float(m.get(k) or 0)
    if f('edge') >= MIN_EDGE and f('avg_net') > 0 and f('t') >= 2 and f('med_edge') > 0 and f('edge_h1') > 0 and f('edge_h2') > 0 and f('robust') >= 0.6:
        return 'PASS'
    if f('edge') >= MIN_EDGE / 2 and f('t') >= 1.5: return 'WEAK'
    return 'FAIL'


FIXED = re.compile(r'\b(close|open|high|low)\s*[<>]=?\s*\d{3,}|\d{3,}\s*[<>]=?\s*(close|open|high|low)\b')


def norm(sp): return json.dumps({k: sp.get(k) for k in ('target', 'side', 'entry', 'entry_at', 'hold_days', 'exit', 'stop_pct', 'target_pct')}, sort_keys=True).replace(' ', '').lower()


def main():
    specs = [json.loads(l) for l in open(SPECS, encoding='utf-8') if l.strip()] if os.path.exists(SPECS) else []
    old = list(csv.DictReader(open(RES, encoding='utf-8'))) if os.path.exists(RES) else []
    re_ids = set(os.environ.get('RETEST', '').split(','))
    did = {r['rule_id'] for r in old} - re_ids
    by_key = {(r['key'] or '').lower() + '|' + (r['target'] or ''): r for r in old if r['verdict'] in ('PASS', 'WEAK', 'FAIL', 'KAM DATA') and r['key']}
    by_spec = {}
    new = []; tested = 0
    OUTF = os.environ.get('RES_OUT', RES)                                       # 22 Dec: har nateeja turant likho (timeout par kaam na khoye)
    SH = os.environ.get('SHARD', '')                                            # 'k/N': local tez chalane ke liye sirf apna hissa
    import zlib
    wfh = open(OUTF, 'a', newline='', encoding='utf-8'); wr0 = csv.DictWriter(wfh, COLS)
    if wfh.tell() == 0: wr0.writeheader()
    for it in specs:
        rid = it.get('rule_id')
        if not rid or rid in did: continue
        if SH and zlib.crc32(rid.encode()) % int(SH.split('/')[1]) != int(SH.split('/')[0]): continue
        cat = it.get('category') or 'not_testable'; key = (it.get('key') or '')[:120]; sp = it.get('spec') or {}
        row = dict.fromkeys(COLS, ''); row.update(rule_id=rid, key=key, category=cat, utc=time.strftime('%Y-%m-%d %H:%M', time.gmtime()))
        if cat != 'daily_price' or not isinstance(sp, dict) or not sp.get('entry'):
            row['verdict'] = 'DATA: ' + cat if cat != 'not_testable' else 'TEST NAHI HO SAKTA'
        elif FIXED.search(sp.get('entry', '')):
            row['verdict'] = 'TEST NAHI HO SAKTA'; row['note'] = 'fixed price level (ek share ka bhaav) - har share par lagu nahi'
        elif rid not in re_ids and key.lower() + '|' + str(sp.get('target')) in by_key or norm(sp) in by_spec:
            src = by_key.get(key.lower() + '|' + str(sp.get('target'))) or by_spec[norm(sp)]
            row.update({k: src.get(k, '') for k in COLS if k not in ('rule_id', 'utc', 'note', 'category')}); row['note'] = 'dohraav: ' + src['rule_id']
        elif tested >= MAX_TESTS or (STOP_AT and time.time() > STOP_AT):
            continue                                                            # agle run me (23 Dec: job 90 min timeout se pehle ruko, warna commit chhoot jaata)
        else:
            row.update(target=sp.get('target'), side=sp.get('side'), entry=sp.get('entry'), entry_at=sp.get('entry_at'), hold=sp.get('hold_days'),
                       exit=sp.get('exit'), stop=sp.get('stop_pct'), tgt=sp.get('target_pct'))
            try:
                t0 = time.time(); target, m, note = test(sp); tested += 1
                row.update({k: (round(v, 3) if isinstance(v, float) else v) for k, v in m.items()}); row['target'] = target
                row['note'] = f'{note} {time.time() - t0:.0f}s'
            except Exception as e:
                msg = str(e)[:150]
                if 'universe500' in msg: continue                               # data aaj nahi - agle run
                row['verdict'] = 'ERROR'; row['note'] = msg
            print(rid, row['verdict'], row.get('trades'), row.get('edge'), row.get('t'), row['entry'][:70], flush=True)
        new.append(row); did.add(rid); wr0.writerow(row); wfh.flush()
        if row['verdict'] in ('PASS', 'WEAK', 'FAIL', 'KAM DATA') and not row['note'].startswith('dohraav'):
            if key: by_key[key.lower() + '|' + str(row.get('target') or sp.get('target'))] = row
            by_spec[norm(sp)] = row
    wfh.close()
    last = {}
    for r in old + new: last[r['rule_id']] = r
    allr = list(last.values())
    for r in allr:                                                              # purane rows par bhi naya niyam
        if r['verdict'] in ('PASS', 'WEAK', 'FAIL') and r.get('edge') not in (None, ''):
            r['verdict'] = 'TEST NAHI HO SAKTA' if FIXED.search(r.get('entry') or '') else verdict(r)
    from collections import Counter
    cnt = Counter(r['verdict'] for r in allr)
    q = list(csv.DictReader(open(os.path.join(E, 'test_queue.csv'), encoding='utf-8')))
    waiting = sum(1 for r in q if r.get('status') == 'waiting')
    lines = [f'# Auto test — saar ({time.strftime("%Y-%m-%d %H:%M", time.gmtime())} UTC)', '',
             f'test_queue me waiting: {waiting} | AI ne chhaante (specs): {len(specs)} | is run me naye: {len(new)} (test {tested})', '',
             '| nateeja | ginti |', '|---|---|'] + [f'| {k} | {v} |' for k, v in cnt.most_common()] + ['',
             'PASS = sirf umeedwar: Claude jaanch -> forward/paper. WEAK = kuch ishara, pakka nahi. dohraav = pehle jaancha hua niyam dobara aaya.', '',
             '## PASS / WEAK (edge ke kram me)', '', '| rule | target | entry | hold | trades | net% | win% | edge% | t | robust | nateeja |', '|---|---|---|---|---|---|---|---|---|---|---|']
    top = [r for r in allr if r['verdict'] in ('PASS', 'WEAK') and not (r.get('note') or '').startswith('dohraav')]
    top.sort(key=lambda r: -float(r.get('t') or 0))
    for r in top[:40]:
        lines.append(f"| {r['rule_id']} | {r['target']} {r['side']} | `{r['entry'][:70]}` | {r['hold']} | {r['trades']} | {r['avg_net']} | {r['win']} | {r['edge']} | {r['t']} | {r['robust']} | {r['verdict']} |")
    open(SUM, 'w', encoding='utf-8').write('\n'.join(lines) + '\n')
    print(dict(cnt))


if __name__ == '__main__':
    main()
