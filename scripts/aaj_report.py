"""AAJ — ek page jisme roz ka saar (Tosif 29 Dec 2026: 'mujhe info sahi se, well organised, simple, daily mile').
Koi naya hisaab nahi: baaki robots ki files se sirf zaroori lines uthata hai + har file kitni taaza hai + kaunsa robot fail hua.
Out: data/AAJ.md  (Claude ki 'aaj kya hai' ka pehla padav; dost-Claude / mobile par bhi yahi kholo).
Chalta hai: daily.yml ke aakhir me, aur aaj.yml subah (khabar ke baad, bazaar khulne se pehle)."""
import os, re, csv, json, datetime as dt, urllib.request

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = lambda *a: os.path.join(R, *a)
IST = dt.timezone(dt.timedelta(hours=5, minutes=30))
now = dt.datetime.now(IST)
REPO = os.environ.get('GITHUB_REPOSITORY', 'tosif28mohammed-maker/market-data')
TOK = os.environ.get('GITHUB_TOKEN', '')


def api(path):
    if not TOK: return None
    try:
        req = urllib.request.Request(f'https://api.github.com/repos/{REPO}/{path}',
                                     headers={'Authorization': f'Bearer {TOK}', 'Accept': 'application/vnd.github+json', 'User-Agent': 'market-data-bot'})
        with urllib.request.urlopen(req, timeout=30) as r: return json.loads(r.read().decode())
    except Exception as e:
        print('api', path[:60], e); return None


def read(*a):
    p = P(*a)
    return open(p, encoding='utf-8').read() if os.path.exists(p) else ''


def section(md, head_re, max_lines=12):
    """'## <head>' se agle '## ' tak ki '- ' lines."""
    out, on = [], False
    for l in md.split('\n'):
        if l.startswith('## '):
            if on: break
            on = bool(re.search(head_re, l))
            continue
        if on and l.startswith('- '): out.append(l)
    return out[:max_lines]


def last_commit(path):
    j = api(f'commits?path={path}&per_page=1')
    try: return dt.datetime.fromisoformat(j[0]['commit']['committer']['date'].replace('Z', '+00:00')).astimezone(IST)
    except Exception: return None


o = [f'# Aaj kya hai — robot ka ek page ({now:%d %b %Y, %H:%M} IST)', '',
     'Yeh page khud banta hai (scripts/aaj_report.py). Sirf saar; poori jaankari har line ki file me.', '']

# ---- 1. robot sehat ----
KEY = [('data/decision.md', 'faisla (holdings + khareed)', 1), ('data/news/sorted.md', 'chhanti khabar', 1),
       ('data/why.md', 'kyun card', 1), ('data/andaza.md', 'andaza', 1), ('data/penny.md', 'saste share', 1),
       ('data/rare_setup.md', 'bada mauka (futures paper)', 1), ('paper/intra_today.md', 'intraday paper', 1),
       ('data/ipo/today.md', 'IPO faisla-patra', 1), ('data/scoreboard.md', 'paper scoreboard', 8),
       ('study/group_retest_clean/summary.md', 'niyam jaanch (saaf data)', 2)]
sehat, stale = [], 0
for f, name, ok_days in KEY:
    t = last_commit(f) if TOK else None
    if t is None:
        sehat.append(f'- {name}: (samay pata nahi)'); continue
    # kaarobaari din gino (Shani/Ravi chhod kar)
    d, bd = t.date(), 0
    while d < now.date():
        d += dt.timedelta(days=1)
        if d.weekday() < 5: bd += 1
    bad = bd > ok_days
    stale += bad
    sehat.append(f"- {'⚠️' if bad else '✅'} {name}: {t:%d %b %H:%M}" + (f' — {bd} kaarobaari din purana' if bad else ''))
fails = []
j = api('actions/runs?per_page=100&status=failure&created=>' + (now - dt.timedelta(days=1)).astimezone(dt.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'))
for r in (j or {}).get('workflow_runs', []):
    if r['name'] not in fails: fails.append(r['name'])
# daily ke andar chupe fail (step 'xyz failed' echo karta hai) -> data/DAILY_FAILS.txt
inner = [l.strip() for l in read('data', 'DAILY_FAILS.txt').split('\n') if l.strip()]
# 29 Dec 2026: file 'taaza' dikh rahi thi par usme bhav ek din purana tha -> asli data ka aakhri din bhi jaancho
import gzip
def _exp_day():   # aakhri poora bazaar din jo ab tak aa jaana chahiye (18:00 IST ke baad aaj; NSE chhutti nahi ginta)
    d = now.date() if now.hour * 60 + now.minute >= 18 * 60 else now.date() - dt.timedelta(days=1)
    while d.weekday() >= 5: d -= dt.timedelta(days=1)
    return d
def _lastday(rel):
    try:
        f = P(*rel.split('/')); txt = gzip.open(f, 'rt').read() if f.endswith('.gz') else open(f, encoding='utf-8').read()
        L = [l for l in txt.strip().split('\n') if l[:4].isdigit()]
        return dt.date.fromisoformat(L[-1][:10]) if L else None
    except Exception: return None
EXP = _exp_day(); dline = []
for name, rel in (('Nifty/index', 'data/NIFTY.csv'), ('sab share (faisla isi se)', 'data/daily_all/close.csv.gz'), ('Nifty 5-min', 'data/intraday/NIFTY_5m.csv')):
    d = _lastday(rel); ok = d is not None and d >= EXP; stale += (not ok)
    dline.append(f"- {'✅' if ok else '⚠️'} bhav {name}: {d:%d %b}" if d else f'- ⚠️ bhav {name}: nahi mila')
    if not ok: dline[-1] += f' — {EXP:%d %b} ka chahiye tha (chhutti ho to theek)'
if stale: o += [f'> ⚠️ DHYAN: {stale} cheez purani ya adhoori hai (neeche ⚠️ dekho). Is page ka faisla us hisaab se padho.', '']
sehat = dline + sehat
o += ['## 1. Robot sehat', f"- Fail run (24 ghante): {', '.join(fails) if fails else 'koi nahi ✅'}" if TOK else '- Fail run: (token nahi, jaanch nahi hui)']
if inner: o += [f"- daily ke andar fail hisse: {', '.join(inner)}"]
o += sehat + ['']

# ---- 2. bazaar + holdings + khareed ----
dm = read('data', 'decision.md')
mode = next((l for l in dm.split('\n') if l.startswith('Mode:')), '')
o += ['## 2. Bazaar aur aapki holdings', mode, '']
for l in section(dm, 'holdings', 15):
    l = re.sub(r' \| Tickertape.*$', '', l)   # chhota rakho
    o.append(l)
o += ['', '## 3. Aaj khareed (2+ signal)'] + (section(dm, 'खरीद|khareed', 8) or ['- (decision.md me khareed hissa nahi mila)']) + ['']

# ---- 4. paper: kaun kama raha ----
sb = read('data', 'scoreboard.md'); passl, faill = [], []
for l in sb.split('\n'):
    c = [x.strip() for x in l.strip('|').split('|')]
    if len(c) >= 10 and c[1] == 'असली-समय':
        (passl if 'पास' in c[-1] else faill if 'फेल' in c[-1] else []).append(f'{c[0]} ({c[2]} saude, {c[3]}% jeet, kul ₹{c[7]})')
o += ['## 4. Paper trading (asli samay)', f"- ✅ kama rahe: {', '.join(passl) or 'koi nahi'}", f"- ❌ fail (10+ saude): {', '.join(faill) or 'koi nahi'}",
      '- Poora: data/scoreboard.md (har Shanivaar)', '']

# ---- 5. pakke niyam (saaf data + holdout bhi +) ----
gc = P('study', 'group_retest_clean', 'groups.csv'); pk = {}
if os.path.exists(gc):
    for r in csv.DictReader(open(gc, encoding='utf-8')):
        try:
            if r['GROUP_PASS'] == 'True' and float(r['HOLD_n'] or 0) >= 20 and float(r['HOLD_edge'] or -1) > 0 and abs(float(r['DISC_t'] or 0)) < 30:
                pk.setdefault((r['rule_id'], r['key']), []).append(f"{r['group']} {float(r['HOLD_edge']):+.2f}%")
        except ValueError: pass
o += ['## 5. Pakke niyam (saaf data, holdout me bhi +; t>30 wale bug-shak me hataye)']
o += [f'- {k[0]} {k[1]}: ' + ', '.join(v[:4]) for k, v in list(pk.items())[:10]] or ['- abhi koi nahi']
o += ['- Kachchi list (survivor-bias wala data, sirf ishara): study/group_retest/summary.md', '']

# ---- 6. khabar ----
nw = [l for l in read('data', 'news', 'sorted.md').split('\n') if l.startswith('- [')]
o += ['## 6. Badi khabar (Groq chhanti, taakat ≥4)'] + ([l[:170] for l in nw if re.match(r'- \[[45]/', l)][:6] or ['- (aaj koi badi nahi)']) + ['']

# ---- 7. IPO ----
ip = read('data', 'ipo', 'today.md')
ipl = [l for l in ip.split('\n') if l.startswith('## ') or l.startswith('- Ishara')]
o += ['## 7. IPO'] + ([l.replace('## ', '- ') if l.startswith('## ') else '  ' + l[2:] for l in ipl][:12] or ['- koi khula IPO nahi']) + ['']

# ---- 8. Tosif se kya chahiye ----
tl = read('study', 'ai', 'TOSIF_LIST.md')
need = [l for l in tl.split('\n') if l.startswith('| A') and 'DONE' not in l.upper()]
o += ['## 8. Aapse kya chahiye', f'- Khule kaam: {len(need)} (poori list: study/ai/TOSIF_LIST.md)', '']

open(P('data', 'AAJ.md'), 'w', encoding='utf-8').write('\n'.join(o) + '\n')
print('\n'.join(o[:40]))
