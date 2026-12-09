"""Fundamentals tester (Tosif 9 Dec 2026 night: 319 niyam fundamentals data ki kami se ruke the).
Data: data/fund/raw.csv.gz (Yahoo annual statements, ~1,400 stocks, FY2022-26 = sirf ~4-5 saal) + stock prices (ni_common panel).
Point-in-time: annual numbers usable only 75 days after year end (results deadline 60 days + margin) -> no look-ahead.
Test: every month-end pick the stocks that pass the rule -> hold H months (H staggered baskets) -> monthly return vs ALL stocks that
have fundamentals the same month (equal weight). Cost 0.25% per rebalance spread over H. t-stat on monthly excess; halves; +-25% numbers.
Spec comes from free AI (fund_spec in this file, Groq->Gemini); every number is from code. Rows go into auto_test/results.csv
(target FUND) so the same summary shows them. Limits written in every row note: short history (2022-26), today's stock list (survivors).
Env: MAX_FUND (default 150 AI specs per run)."""
import os, sys, re, csv, json, time, warnings
import numpy as np, pandas as pd
warnings.filterwarnings('ignore')
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(ROOT, 'study'))
import auto_tester as at

OUT = os.path.join(ROOT, 'study', 'experts', 'auto_test'); FSPEC = os.path.join(OUT, 'fund_specs.jsonl')
MAX_FUND = int(os.environ.get('MAX_FUND', '150'))
NOTE = 'FY2022-26 sirf ~4 saal, aaj ke shares (survivor) - pakka nahi'

PROMPT = """Convert each stock-selection rule into a test spec on yearly company fundamentals of Indian stocks.
Variables (per stock, latest annual numbers already published; % values are numbers like 15 for 15%):
 roe (net income / equity %), roce (EBIT / (equity+debt) %), de (debt/equity, e.g. 0.5), rev_g (revenue growth 1y %),
 np_g (net profit growth 1y %), rev_cagr (revenue CAGR over available years up to 3y %), np_cagr (profit CAGR up to 3y %),
 opm (operating margin %), npm (net margin %), opm_chg (operating margin change vs last year, % points), ocf_np (operating cash flow / net profit),
 fcf (free cash flow, crore), cr (current ratio), pe (price / EPS; NaN if loss), pb (price / book), peg (pe / np_cagr),
 mcap (market cap crore), mcap_rank (1 = biggest), mom12 / mom6 / mom3 (price return % over last 12/6/3 months), div_y (dividend yield %),
 inv_g (inventory growth 1y %), rec_g (receivables growth 1y %), loss (1 if net income < 0).
Expression: pandas, use & | ~ and put EVERY comparison in parentheses, e.g. "(roe > 15) & (de < 0.5) & (np_cagr > 20)".
side: "long" (buy stocks that pass) or "avoid" (rule says avoid/sell these - we test if they do WORSE).
hold_months: 12 if not stated (investing), else stated (1-24).
If the rule needs data not in the list (order book, OEM share, sector rank, management, promoter, pledge, news, sector-only,
mutual funds, future estimates) but its core can still be tested with the list, test the core and say so in "partial".
If nothing testable: "spec": null.
Return JSON: {"items": [{"rule_id": "...", "spec": {"entry": "...", "side": "long", "hold_months": 12} or null, "partial": "what was left out or empty"}]}

RULES:
"""


def fund_specs(rules):
    import ai_client as ai
    done = {json.loads(l)['rule_id'] for l in open(FSPEC, encoding='utf-8')} if os.path.exists(FSPEC) else set()
    todo = [r for r in rules if r['rule_id'] not in done][:MAX_FUND]
    print('fund spec todo', len(todo), flush=True)
    with open(FSPEC, 'a', encoding='utf-8') as out:
        for i in range(0, len(todo), 10):
            part = todo[i:i + 10]
            body = '\n'.join(f"- rule_id {r['rule_id']}: {r['rule'][:600]}" for r in part)
            txt, m = ai.groq(PROMPT + body, json_out=True, max_tokens=3000); js = ai.parse_json(txt)
            if not (isinstance(js, dict) and isinstance(js.get('items'), list)):
                txt, m = ai.gemini(PROMPT + body, json_out=True); js = ai.parse_json(txt)
            if not (isinstance(js, dict) and isinstance(js.get('items'), list)):
                print('  AI fail', str(m)[:80], flush=True)
                if 'quota' in str(m): break
                continue
            ids = {r['rule_id'] for r in part}
            for it in js['items']:
                if isinstance(it, dict) and it.get('rule_id') in ids:
                    it['model'] = m; out.write(json.dumps(it, ensure_ascii=False) + '\n')
            time.sleep(2)


def metrics(month_ix, price_m):
    r = pd.read_csv(os.path.join(ROOT, 'data', 'fund', 'raw.csv.gz'))
    r = r[r.freq == 'A']; r['date'] = pd.to_datetime(r['date'])
    w = r.pivot_table(index=['symbol', 'date'], columns='item', values='value', aggfunc='last').sort_index()
    g = lambda c: w[c] if c in w else pd.Series(np.nan, index=w.index)
    rev, ni, eq, debt, ebit = g('Total Revenue'), g('Net Income Common Stockholders').fillna(g('Net Income')), g('Stockholders Equity'), g('Total Debt').fillna(0), g('EBIT')
    opi, sh, ocf, fcf = g('Operating Income').fillna(ebit), g('Ordinary Shares Number'), g('Operating Cash Flow'), g('Free Cash Flow')
    ca, cl, inv, rec, divp = g('Current Assets'), g('Current Liabilities'), g('Inventory'), g('Accounts Receivable'), g('Cash Dividends Paid')
    by = lambda s: s.groupby(level=0)
    def cagr(s):
        def f(x):
            out = []
            for i in range(len(x)):
                j = max(0, i - 3); n = i - j; a, b = x.iloc[j], x.iloc[i]
                out.append(((b / a) ** (1 / n) - 1) * 100 if n > 0 and a > 0 and b > 0 else np.nan)
            return pd.Series(out, index=x.index)
        return by(s).apply(f).reset_index(level=0, drop=True) if len(s) else s
    m = pd.DataFrame({
        'roe': ni / eq.where(eq > 0) * 100, 'roce': ebit / (eq + debt).where(eq + debt > 0) * 100, 'de': debt / eq.where(eq > 0),
        'rev_g': (rev / by(rev).shift(1) - 1) * 100, 'np_g': (ni / by(ni).shift(1).where(by(ni).shift(1) > 0) - 1) * 100,
        'rev_cagr': cagr(rev), 'np_cagr': cagr(ni), 'opm': opi / rev * 100, 'npm': ni / rev * 100,
        'ocf_np': ocf / ni.where(ni > 0), 'fcf': fcf / 1e7, 'cr': ca / cl, 'inv_g': (inv / by(inv).shift(1) - 1) * 100,
        'rec_g': (rec / by(rec).shift(1) - 1) * 100, 'loss': (ni < 0).astype(float), '_eps': ni / sh, '_bv': eq / sh, '_sh': sh, '_div': -divp / sh})
    m['opm_chg'] = m['opm'] - by(m['opm']).shift(1)
    m = m.replace([np.inf, -np.inf], np.nan).reset_index()
    m['avail'] = m['date'] + pd.Timedelta(days=75)
    syms = [s for s in price_m.columns if s in set(m.symbol)]
    F = {}
    for col in [c for c in m.columns if c not in ('symbol', 'date', 'avail')]:
        p = m.pivot_table(index='avail', columns='symbol', values=col, aggfunc='last')
        F[col] = p.reindex(p.index.union(month_ix)).sort_index().ffill().reindex(month_ix).reindex(columns=syms)   # sirf jo chhap chuka
    P = price_m[syms]
    F['pe'] = (P / F.pop('_eps').where(lambda x: x > 0))
    F['pb'] = P / F.pop('_bv').where(lambda x: x > 0)
    sh_ = F.pop('_sh'); F['mcap'] = P * sh_ / 1e7
    F['mcap_rank'] = F['mcap'].rank(axis=1, ascending=False)
    F['div_y'] = F.pop('_div') / P * 100
    F['peg'] = F['pe'] / F['np_cagr'].where(F['np_cagr'] > 0)
    for k in (3, 6, 12): F[f'mom{k}'] = (P / P.shift(k) - 1) * 100
    has = F['roe'].notna() | F['rev_g'].notna()
    return F, P, has


def run_one(sp, F, P, has):
    ns = dict(F); ns.update({'abs': abs, 'max': np.maximum, 'min': np.minimum})
    expr = str(sp['entry'])
    if at.BAD.search(expr): raise ValueError('mana expression')
    sel = eval(expr, {'__builtins__': {}}, ns)
    sel = sel.reindex_like(P).fillna(False).astype(bool) & has
    H = int(min(max(int(sp.get('hold_months') or 12), 1), 24))
    nxt = P.shift(-1) / P - 1                                                  # agle mahine ka return
    nxt = nxt.where(nxt.abs() < 1.5)                                           # split galti
    univ = nxt.where(has).mean(axis=1)
    basket = [nxt.where(sel.shift(k).fillna(False).astype(bool)).mean(axis=1) for k in range(H)]  # H staggered baskets
    b = pd.concat(basket, axis=1).mean(axis=1)
    cnt = sel.sum(axis=1)
    ok = (cnt >= 5) & b.notna() & univ.notna()
    ex = ((b - univ) * 100)[ok]
    if sp.get('side') == 'avoid': ex = -ex
    if len(ex) < 18: return dict(trades=len(ex), verdict='KAM DATA')
    t = float(ex.mean() / (ex.std(ddof=1) / np.sqrt(len(ex)))) if ex.std() > 0 else 0.0
    h = len(ex) // 2; cost = 0.25 / H
    raw = (b[ok] * 100) if sp.get('side') != 'avoid' else -(b[ok] * 100)
    net = float(ex.mean() - cost) if sp.get('side') == 'avoid' else float(raw.mean() - cost)
    return dict(trades=len(ex), avg_net=net, win=float((ex > 0).mean() * 100), edge=float(ex.mean() - cost),
                med_edge=float(ex.median()), t=t, edge_h1=float(ex.iloc[:h].mean()), edge_h2=float(ex.iloc[h:].mean()),
                stocks=float(cnt[ok].mean()), months=f"{ex.index[0]:%Y-%m}..{ex.index[-1]:%Y-%m}")


def test(sp, F, P, has):
    m = run_one(sp, F, P, has)
    if 'verdict' in m: return m
    ok = n = 0
    for v in at.variants(dict(sp, hold_days=sp.get('hold_months') or 12))[:10]:
        v['hold_months'] = v.pop('hold_days')
        try:
            mv = run_one(v, F, P, has); n += 1; ok += int(mv.get('edge', -1) > 0 and mv.get('t', 0) >= 1)
        except Exception:
            pass
    m['robust'] = ok / n if n else 0.0
    m['verdict'] = at.verdict(m)
    if sp.get('side') == 'avoid' and m['verdict'] == 'PASS': m['verdict'] = 'PASS-AVOID'
    return m


def main():
    res = list(csv.DictReader(open(at.RES, encoding='utf-8')))
    last = {}
    for r in res: last[r['rule_id']] = r
    q = {r['rule_id']: r for r in csv.DictReader(open(os.path.join(ROOT, 'study', 'experts', 'test_queue.csv'), encoding='utf-8'))}
    want = [q[i] for i, r in last.items() if r['verdict'] == 'DATA: fundamentals' and i in q]
    fund_specs(want)
    specs = {}
    for l in open(FSPEC, encoding='utf-8'):
        if l.strip(): it = json.loads(l); specs[it['rule_id']] = it
    todo = [i for i in specs if last.get(i, {}).get('verdict') == 'DATA: fundamentals']
    if not todo: print('kuch naya nahi'); return
    import ni_common as c
    D = c.load()
    pm = D['a'].resample('ME').last()
    pm = pm.loc['2021-06-30':]
    F, P, has = metrics(pm.index, pm)
    print('fund panel', P.shape, 'stocks with data/month', int(has.sum(axis=1).median()), flush=True)
    rows = []; fo = open(at.RES, 'a', newline='', encoding='utf-8'); wr = csv.DictWriter(fo, at.COLS); t_end = time.time() + float(os.environ.get('FUND_SECONDS', '1500'))
    for i in todo:
        if time.time() > t_end: print('samay khatam - baaki agle run'); break
        it = specs[i]; sp = it.get('spec'); row = dict.fromkeys(at.COLS, '')
        row.update(rule_id=i, key=last[i].get('key', ''), category='fundamentals', target='FUND', utc=time.strftime('%Y-%m-%d %H:%M', time.gmtime()))
        if not isinstance(sp, dict) or not sp.get('entry'):
            row['verdict'] = 'TEST NAHI HO SAKTA'; row['note'] = ('fund: ' + str(it.get('partial') or ''))[:200]
        else:
            row.update(side=sp.get('side'), entry=sp['entry'][:300], hold=sp.get('hold_months'))
            try:
                m = test(sp, F, P, has)
                row.update({k: (round(v, 3) if isinstance(v, float) else v) for k, v in m.items() if k in at.COLS})
                row['note'] = f"mahine {m.get('months', '')}, ausat {m.get('stocks', 0):.0f} share; {NOTE}; {it.get('partial') or ''}"[:300]
            except Exception as e:
                row['verdict'] = 'ERROR'; row['note'] = str(e)[:150]
        print(i, row['verdict'], row.get('trades'), row.get('edge'), row.get('t'), row['entry'][:70], flush=True)
        rows.append(row); wr.writerow(row); fo.flush()                      # har row turant (timeout par bhi bachega)
    fo.close()


if __name__ == '__main__':
    main()
