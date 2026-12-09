"""Transcript reading order (Tosif 9 Dec 2026: "koi band mat karo, sirf preference badlo — jo zyada kaam ke lagte
hain vo pahle"). Nothing is skipped or deleted; this only decides WHICH pending transcript the reader takes first.

Score (higher = read earlier):
  +100  Tosif ka khud bheja link (user_links.txt)
  + 0..30  testable density: numbers, %, backtest/win rate/stop/target/RSI/DMA/FII/data words per 1000 words
  + 0..20  topic fit (FII, gold/silver/crude/copper, sector, results/earnings, India macro, demand/import/export, order book)
  + -15..+15 channel track record: claims from that channel in claims_log.csv / test_queue.csv that came out
             'काम का' / 'analysis' vs 'बेकार' (smoothed, so new channels start at 0)
  - 0..25  repeat / low-value: motivation, life story, course/webinar promo, shorts, Buffett/Lynch quotes,
           generic option-selling and Supertrend (already tested many times)
  + 0..5   longer full talk (more chance of a concrete rule), capped
Writes study/experts/gemini/transcript_priority.csv (top of list = next to read) so the order is visible.
"""
import os, re, csv, glob, math

E = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'study', 'experts')

TESTABLE = r'(\d+(\.\d+)?\s?%|backtest|back test|win rate|winrate|stop ?loss|\bsl\b|target|risk.?reward|\brsi\b|\bdma\b|moving average|\bema\b|\bsma\b|\bfii\b|\bdii\b|\bfpi\b|\bdata\b|statistic|probabilit|historical|itihaas|pichhle \d+ saal|last \d+ years|cagr|average return|drawdown|expiry|gap up|gap down|breakout|volume)'
TOPIC = r'\b(fii|fpi|foreign investor|gold|silver|crude|brent|copper|aluminium|metal|sector|results|earnings|quarter|q[1-4]|gdp|inflation|rbi|fed|rupee|dollar|import|export|demand|order book|order win|capex|china|tariff|budget|psu|defence|railway|power|bank nifty|nifty)\b'
LOWVAL = r'(motivat|life story|my journey|success story|podcast|webinar|course|join (my|our)|telegram group|free class|#shorts|shorts|buffett|warren|peter lynch|rich dad|millionaire|crorepati|mindset|discipline hi|psychology of money|option selling|supertrend)'


def _vid(url):
    m = re.search(r'(?:v=|youtu\.be/)([\w-]{11})', url or '')
    return m.group(1) if m else None


def _user_ids():
    ids = set()
    for fn in ('user_links.txt',):   # sirf Tosif ke khud bheje (laptop_links_pending = robot ki list, boost nahi)
        p = os.path.join(E, fn)
        if os.path.exists(p):
            for l in open(p, encoding='utf-8', errors='ignore'):
                v = _vid(l)
                if v: ids.add(v)
    return ids


def _header(path, n=4000):
    body = open(path, encoding='utf-8', errors='ignore').read()
    head = dict(l.split(': ', 1) for l in body.splitlines()[:3] if ': ' in l)
    return head, body


def _channel_scores(vid2ch):
    good, bad = {}, {}
    rows = []
    for fn, vcol, verdict_cols in (('claims_log.csv', 'source_url', ('verdict',)), ('test_queue.csv', 'link', ('result', 'status'))):
        p = os.path.join(E, fn)
        if os.path.exists(p):
            try:
                rows += [(r.get(vcol, ''), ' '.join(r.get(c, '') or '' for c in verdict_cols)) for r in csv.DictReader(open(p, encoding='utf-8'))]
            except Exception:
                pass
    for url, v in rows:
        ch = vid2ch.get(_vid(url))
        if not ch: continue
        vl = v.lower()
        if 'काम' in v or 'analysis' in vl or 'pass' in vl:
            good[ch] = good.get(ch, 0) + 1
        elif 'बेकार' in v or 'useless' in vl or 'fail' in vl:
            bad[ch] = bad.get(ch, 0) + 1
    out = {}
    for ch in set(good) | set(bad):
        g, b = good.get(ch, 0), bad.get(ch, 0)
        out[ch] = 30 * ((g + 1) / (g + b + 2) - 0.5)   # Laplace smoothed, range ~ -15..+15
    return out


def order(paths):
    """paths: pending transcript files. Returns them sorted best-first; also writes the visible priority CSV."""
    users = _user_ids()
    info = []
    vid2ch = {}
    for f in glob.glob(os.path.join(E, 'transcripts', '*.txt')):
        if f.endswith('.desc.txt'): continue
        try:
            with open(f, encoding='utf-8', errors='ignore') as fh:
                for l in [fh.readline() for _ in range(3)]:
                    if l.startswith('channel:'): vid2ch[os.path.basename(f)[:-4]] = l[8:].strip()
        except Exception:
            pass
    chs = _channel_scores(vid2ch)
    for f in paths:
        vid = os.path.basename(f)[:-4]
        try:
            head, body = _header(f)
        except Exception:
            info.append((0, f, '', '', 0, 0, 0, 0)); continue
        title = head.get('title', ''); ch = head.get('channel', '').strip()
        text = (title + ' ' + body[:20000]).lower()
        words = max(len(text.split()), 1)
        dens = len(re.findall(TESTABLE, text)) * 1000 / words
        s_test = min(30, dens * 1.5)
        s_topic = min(20, len(set(m[0] if isinstance(m, tuple) else m for m in re.findall(TOPIC, text))) * 2.5)
        low = len(re.findall(LOWVAL, title.lower())) * 10 + min(10, len(re.findall(LOWVAL, text)) * 0.5)
        s_low = -min(25, low)
        s_ch = chs.get(ch, 0)
        s_len = min(5, math.log10(max(len(body), 10)) - 3) if len(body) > 1500 else -20
        s_user = 100 if vid in users else 0
        score = round(s_user + s_test + s_topic + s_ch + s_low + s_len, 1)
        info.append((score, f, title[:90], ch, round(s_test, 1), round(s_topic, 1), round(s_ch, 1), round(s_low, 1)))
    info.sort(key=lambda x: -x[0])
    try:
        with open(os.path.join(E, 'gemini', 'transcript_priority.csv'), 'w', newline='', encoding='utf-8') as fh:
            w = csv.writer(fh); w.writerow(['rank', 'score', 'video_id', 'channel', 'title', 'testable', 'topic', 'channel_record', 'low_value'])
            for i, (s, f, t, ch, a, b, c, d) in enumerate(info, 1):
                w.writerow([i, s, os.path.basename(f)[:-4], ch, t, a, b, c, d])
    except Exception:
        pass
    return [x[1] for x in info]


if __name__ == '__main__':
    done = set(open(os.path.join(E, 'gemini', 'transcripts_done.txt')).read().split()) if os.path.exists(os.path.join(E, 'gemini', 'transcripts_done.txt')) else set()
    trs = [f for f in sorted(glob.glob(os.path.join(E, 'transcripts', '*.txt'))) if not f.endswith('.desc.txt') and os.path.basename(f)[:-4] not in done]
    o = order(trs)
    print(len(o), 'pending; top 15:')
    for f in o[:15]:
        print(os.path.basename(f))
