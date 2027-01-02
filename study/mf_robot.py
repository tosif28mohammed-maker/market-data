"""MF robot (Tosif, 2 Jan 2027) — free data mfapi.in (AMFI NAV).
Kaam: sab Direct-Growth fund ka NAV itihaas -> har fund ke paimane + category me rank + 'kya haal ka top fund aage bhi jeeta' test.
Output: data/mf/ranking.csv, data/mf/persistence.csv, data/mf/report.md, data/mf/monthly_nav.csv.gz
Chalao: python study/mf_robot.py   (env MF_WORKERS=12)
"""
import json, os, re, sys, time, gzip, io
import urllib.request
from concurrent.futures import ThreadPoolExecutor
import numpy as np, pandas as pd

OUT = os.environ.get('MF_OUT', 'data/mf')
os.makedirs(OUT, exist_ok=True)
API = 'https://api.mfapi.in/mf'
W = int(os.environ.get('MF_WORKERS', '12'))

def get(url, tries=2):
    for i in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'mf-study'}), timeout=25) as r:
                return json.loads(r.read())
        except Exception as e:
            time.sleep(1 + i)
    return None

# ---- 1. scheme list: sirf Direct + Growth (IDCW/Regular/Bonus nahi)
lst = get(API)
def ok_name(n):
    s = n.lower()
    if not ('direct' in s and 'growth' in s): return False
    bad = ['idcw', 'dividend', 'bonus', 'regular', 'payout', 'segregated', 'liquid', 'overnight', 'money market', 'gilt', 'debt', 'bond',
           'credit risk', 'duration', 'floater', 'floating', 'banking & psu', 'banking and psu', 'fixed maturity', 'fmp', 'interval', 'arbitrage',
           'target maturity', 'crisil-ibx', 'crisil ibx', 'sdl', 'g-sec', 'gsec', 'treasury', 'conservative', 'income', 'savings fund', 'series']
    return not any(k in s for k in bad)
cands = [x['schemeCode'] for x in lst if ok_name(x['schemeName'])]
print('candidates', len(cands), flush=True)

KEEP = re.compile(r'Equity|Hybrid|Index|ETF|FoF|Fund of Funds|Solution|Other Scheme', re.I)
DROP = re.compile(r'Debt Scheme|Liquid|Overnight|Money Market|Gilt|Credit|Duration|Bond|Floater|Banking and PSU|Fixed Maturity|Interval|Target Maturity|Arbitrage|Conservative', re.I)

def fetch(code):
    j = get(f'{API}/{code}')
    if not j or not j.get('data'): return None
    m = j['meta']; cat = m.get('scheme_category') or ''
    if not KEEP.search(cat) or DROP.search(cat + ' ' + m.get('scheme_name', '')): return None
    d = pd.DataFrame(j['data'])
    d['date'] = pd.to_datetime(d['date'], format='%d-%m-%Y', errors='coerce')
    d['nav'] = pd.to_numeric(d['nav'], errors='coerce')
    d = d.dropna().drop_duplicates('date').sort_values('date')
    d = d[d.nav > 0]
    if len(d) < 60 or d.date.iloc[-1] < pd.Timestamp.today() - pd.Timedelta(days=30): return None  # band / purana
    return code, m, d.set_index('date').nav

res = []
with ThreadPoolExecutor(W) as ex:
    for i, r in enumerate(ex.map(fetch, cands)):
        if r: res.append(r)
        if i % 250 == 0: print('fetched', i, 'kept', len(res), time.strftime('%H:%M:%S'), flush=True)
print('kept', len(res), flush=True)

# ---- 2. group naam (SEBI category + naam se index/theme)
def group(cat, name):
    c = cat.split(' - ')[-1].strip() if ' - ' in cat else cat
    n = name.lower()
    if re.search(r'index|etf', c, re.I) or re.search(r'\bindex\b|\betf\b', n):
        for k, v in [('momentum', 'Index-Momentum'), ('quality', 'Index-Quality'), ('value', 'Index-Value'), ('low vol', 'Index-LowVol'),
                     ('alpha', 'Index-Alpha'), ('equal weight', 'Index-EqualWeight'), ('smallcap', 'Index-Smallcap'), ('small cap', 'Index-Smallcap'),
                     ('midcap', 'Index-Midcap'), ('mid cap', 'Index-Midcap'), ('nasdaq', 'Intl-US'), ('s&p 500', 'Intl-US'), ('gold', 'Gold'), ('silver', 'Silver'),
                     ('next 50', 'Index-Next50'), ('nifty 50', 'Index-Nifty50'), ('sensex', 'Index-Nifty50'), ('shariah', 'Ethical/Shariah')]:
            if k in n: return v
        return 'Index-Other'
    if 'gold' in n: return 'Gold'
    if 'silver' in n: return 'Silver'
    if re.search(r'ethical|shariah', n): return 'Ethical/Shariah'
    if re.search(r'overseas|fof.*(global|international|us|nasdaq|world)|global|international|us |nasdaq|taiwan|japan|china|asia|europe|emerging|fang|s&p', n) or 'FoF Overseas' in cat:
        return 'International'
    return c

rows, monthly = [], {}
for code, m, s in res:
    g = group(m.get('scheme_category', ''), m['scheme_name'])
    me = s.resample('ME').last().dropna()
    monthly[code] = me
    rows.append(dict(code=code, name=m['scheme_name'], amc=m.get('fund_house'), category=m.get('scheme_category'), group=g,
                     start=s.index[0].date(), last=s.index[-1].date(), nav=s.iloc[-1]))
info = pd.DataFrame(rows).set_index('code')
M = pd.DataFrame(monthly).sort_index()
M.index = M.index.to_period('M')
R = M.pct_change(fill_method=None)
with gzip.open(f'{OUT}/monthly_nav.csv.gz', 'wt') as f: M.to_csv(f)

# ---- 3. har fund ke paimane
def cagr(s, yrs):
    s = s.dropna()
    if len(s) < yrs * 12 + 1: return np.nan
    return (s.iloc[-1] / s.iloc[-1 - int(yrs * 12)]) ** (1 / yrs) - 1
def maxdd(s):
    s = s.dropna(); return (s / s.cummax() - 1).min() if len(s) else np.nan
grp_med = {g: R[info.index[info.group == g]].median(axis=1) for g in info.group.unique()}
nifty_code = 120716  # UTI Nifty 50 Index Direct = bazaar ka paimana
mkt = R[nifty_code] if nifty_code in R else None
met = []
for code in info.index:
    s, r = M[code].dropna(), R[code].dropna()
    g = info.at[code, 'group']; bm = grp_med[g].reindex(r.index)
    d = dict(code=code)
    d['ret_6m'] = s.iloc[-1] / s.iloc[-7] - 1 if len(s) > 7 else np.nan
    d['ret_1y'] = cagr(s, 1); d['cagr_3y'] = cagr(s, 3); d['cagr_5y'] = cagr(s, 5); d['cagr_10y'] = cagr(s, 10)
    d['years'] = round(len(s) / 12, 1)
    d['vol'] = r.std() * np.sqrt(12)
    dn = r[r < 0]; d['sortino'] = (r.mean() * 12) / (dn.std() * np.sqrt(12)) if len(dn) > 3 else np.nan
    d['maxdd'] = maxdd(s); d['maxdd_5y'] = maxdd(s.iloc[-61:])
    # rolling 3Y: category median se kitni baar aage
    if len(s) >= 48:
        roll = (s / s.shift(36)) ** (1 / 3) - 1
        mc = M[info.index[info.group == g]]
        mroll = ((mc / mc.shift(36)) ** (1 / 3) - 1).median(axis=1)
        x = (roll - mroll).dropna()
        d['roll3y_beat_pct'] = (x > 0).mean() if len(x) >= 12 else np.nan
        d['roll3y_median'] = roll.dropna().median()
    # category ke mukable upside/downside capture (pichhle 5 saal)
    rr, bb = r.iloc[-60:], bm.iloc[-60:]
    up, dn_ = bb > 0, bb < 0
    if up.sum() >= 6 and dn_.sum() >= 6:
        d['up_capture'] = rr[up].mean() / bb[up].mean(); d['down_capture'] = rr[dn_].mean() / bb[dn_].mean()
    if mkt is not None:
        mm = mkt.reindex(r.index).iloc[-60:]; dm = mm < 0
        if dm.sum() >= 6: d['down_capture_nifty'] = r.iloc[-60:][dm].mean() / mm[dm].mean()
    met.append(d)
F = info.join(pd.DataFrame(met).set_index('code'))

# ---- 4. score: group ke andar percentile (sirf 3 saal+ purane)
parts = [('ret_1y', 1, True), ('cagr_3y', 1, True), ('cagr_5y', 1, True), ('roll3y_beat_pct', 1.5, True),
         ('sortino', 1, True), ('down_capture', 1, False), ('maxdd_5y', 1, True)]  # maxdd negative: bada (kam minus) behtar
F['score'] = np.nan
for g, idx in F.groupby('group').groups.items():
    sub = F.loc[idx]; ok = sub.years >= 3
    if ok.sum() < 2: continue
    tot = 0; wsum = 0
    for col, w, hi in parts:
        p = sub.loc[ok, col].rank(pct=True, ascending=hi).fillna(0.5); tot = tot + p * w; wsum += w
    F.loc[sub.index[ok], 'score'] = (tot / wsum * 100).round(0)
F['rank'] = F.groupby('group')['score'].rank(ascending=False, method='min')
F = F.sort_values(['group', 'rank'])
F.round(4).to_csv(f'{OUT}/ranking.csv')

# ---- 5. PERSISTENCE: haal ka top (12M / 36M) agle 12M me category se aage?
pers = []
for g, idx in F.groupby('group').groups.items():
    cols = list(idx)
    if len(cols) < 8: continue
    Mg = M[cols]
    for look in (6, 12, 36):
        for t in range(look, len(Mg) - 12, 3):  # har timahi
            past = Mg.iloc[t] / Mg.iloc[t - look] - 1
            fut = Mg.iloc[t + 12] / Mg.iloc[t] - 1
            v = pd.concat([past, fut], axis=1, keys=['p', 'f']).dropna()
            if len(v) < 8: continue
            q = pd.qcut(v.p.rank(method='first'), 4, labels=False)
            med = v.f.median()
            pers.append(dict(group=g, look=look, date=str(Mg.index[t]), n=len(v),
                             top_minus_med=v.f[q == 3].mean() - med, bot_minus_med=v.f[q == 0].mean() - med,
                             top_beat=(v.f[q == 3] > med).mean()))
P = pd.DataFrame(pers)
P.to_csv(f'{OUT}/persistence.csv', index=False)
S = P.groupby(['group', 'look']).agg(checks=('n', 'size'), funds=('n', 'median'), top_vs_med=('top_minus_med', 'mean'),
                                      bot_vs_med=('bot_minus_med', 'mean'), top_beat_pct=('top_beat', 'mean')).reset_index()
# t-stat (har timahi ek nazariya; overlap se asli t kam)
tt = P.groupby(['group', 'look']).top_minus_med.agg(lambda x: x.mean() / (x.std() / np.sqrt(max(len(x) / 4, 1))) if x.std() > 0 else np.nan)
S = S.merge(tt.rename('t_adj').reset_index(), on=['group', 'look'])
# daur-war (2013-20, 2021+)
for lo, hi, nm in [('2008', '2012', 'd2008_12'), ('2013', '2020', 'd2013_20'), ('2021', '2030', 'd2021_')]:
    x = P[(P.date >= lo) & (P.date <= hi + '-12')].groupby(['group', 'look']).top_minus_med.mean().rename(nm)
    S = S.merge(x.reset_index(), on=['group', 'look'], how='left')
S.round(4).to_csv(f'{OUT}/persistence_summary.csv', index=False)

# ---- 6. report
pct = lambda x: '' if pd.isna(x) else f'{x*100:.1f}'
L = [f'# MF robot report — {pd.Timestamp.today().date()}', '',
     f'Funds: {len(F)} Direct-Growth (equity/hybrid/index/ETF/FoF/gold/silver/intl), NAV mfapi.in (AMFI). Survivor bias: band/merge fund nahi.', '',
     '## Persistence: kya haal ka top 25% fund agle 12 mahine category median se aage raha?',
     '(top_vs_med % = top 25% ka ausat minus median; t_adj ~2+ = pakka sa; daur-war bhi)', '',
     '| group | look | checks | top_vs_med | bot_vs_med | top_beat% | t_adj | 2013-20 | 2021+ |', '|---|---|---|---|---|---|---|---|---|']
for _, r in S.sort_values(['look', 'group']).iterrows():
    L.append(f"| {r.group} | {r.look}M | {r.checks} | {pct(r.top_vs_med)} | {pct(r.bot_vs_med)} | {pct(r.top_beat_pct)} | {r.t_adj:.1f} | {pct(r.d2013_20)} | {pct(r.d2021_)} |")
L += ['', '## Har group ke top 5 (score)', '']
for g, sub in F[F.score.notna()].groupby('group'):
    L.append(f'### {g}')
    L.append('| # | fund | 1Y | 3Y | 5Y | roll3Y beat% | down cap | maxDD 5Y | score |'); L.append('|---|---|---|---|---|---|---|---|---|')
    for _, r in sub.head(5).iterrows():
        L.append(f"| {int(r['rank'])} | {r['name'][:60]} | {pct(r.ret_1y)} | {pct(r.cagr_3y)} | {pct(r.cagr_5y)} | {pct(r.roll3y_beat_pct)} | {'' if pd.isna(r.down_capture) else round(r.down_capture,2)} | {pct(r.maxdd_5y)} | {int(r.score)} |")
    L.append('')
open(f'{OUT}/report.md', 'w').write('\n'.join(L))
print('done', len(F), len(P))
