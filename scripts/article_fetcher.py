"""Article / circular / blog full-text robot (Tosif 9 Dec 2026: "artical, books aur news ke liye bhi achcha robot").
source_collector.py only keeps title + 600-char summary of RSS items. This robot fetches the FULL text of the useful ones
(blogs, SEBI/RBI/NSE/BSE/PIB circulars incl. PDF, high-score news) and saves it in the SAME format as a YouTube transcript:
  study/experts/transcripts/art_<id>.txt   (lines: video: <url> / title: / channel: <source> (article))
So nothing else has to change: transcript_priority.py ranks it, office-PC Ollama robot (local_reader.py, rank 40+) and the
cloud Gemini/Groq reader (gemini_reader.py) read it, rules go to rules_ai.csv / test_queue.csv as usual. No Claude usage.
Nothing is deleted; every tried link is logged in study/experts/articles_done.txt (id, status, url) so it is not fetched twice.
Runs as a step in .github/workflows/source_collector.yml (4x/day). Env: MAX_ARTICLES (default 40)."""
import os, re, csv, html, hashlib, subprocess, tempfile, time, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
E = os.path.join(ROOT, 'study', 'experts'); TR = os.path.join(E, 'transcripts')
Q, DONE = os.path.join(E, 'queue.csv'), os.path.join(E, 'articles_done.txt')
MAX = int(os.environ.get('MAX_ARTICLES', '40'))
UA = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120 Safari/537.36',
      'Accept-Language': 'en-IN,en;q=0.9,hi;q=0.8'}
# kaun sa item poora padhne layak: blog/govt score>=4, news score>=7 (Google News links = redirect, skip)
MIN_SCORE = {'blog': 4, 'govt': 4, 'column': 3, 'news_rss': 7, 'podcast': 6, 'social': 6}   # 29 Dec: column = op-ed/economy lekh


def aid(url): return 'art_' + hashlib.sha1(url.encode()).hexdigest()[:11]


def fetch(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30) as r:
        return r.read(8_000_000), (r.headers.get('Content-Type') or '').lower(), r.geturl()


def pdf_text(raw):
    with tempfile.NamedTemporaryFile(suffix='.pdf') as f:
        f.write(raw); f.flush()
        try: return subprocess.run(['pdftotext', '-layout', f.name, '-'], capture_output=True, timeout=60).stdout.decode('utf-8', 'ignore')
        except Exception: return ''


TAG = r'<(?:[^>"\']|"[^"]*"|\'[^\']*\')*>'               # tag hatao, quotes ke andar ka '>' bhi sambhalo


def html_text(raw):
    s = raw.decode('utf-8', 'ignore')
    s = re.sub(r'(?is)<(head|script|style|svg|nav|footer|aside)\b[^>]*>.*?</\1>', ' ', s)
    paras = [re.sub(r'\s+', ' ', html.unescape(re.sub(TAG, ' ', p))).strip()
             for p in re.findall(r'(?is)<(?:p|li|h[1-4]|td)[^>]*>(.*?)</(?:p|li|h[1-4]|td)>', s)]
    paras = [p for p in paras if len(p) > 40 and not re.search(r'(?i)cookie|subscribe|sign up|newsletter|download (the )?app|all rights reserved', p)]
    txt = '\n'.join(dict.fromkeys(paras))                      # dohraav hatao, kram wahi
    if len(txt) < 1500:                                      # <p> kam mile to poora text
        txt = re.sub(r'\s+', ' ', html.unescape(re.sub(TAG, ' ', s))).strip()
    return txt


def main():
    os.makedirs(TR, exist_ok=True)
    done = {l.split('\t')[0] for l in open(DONE, encoding='utf-8')} if os.path.exists(DONE) else set()
    rows = list(csv.DictReader(open(Q, encoding='utf-8'))) if os.path.exists(Q) else []
    cand = []
    for r in reversed(rows):                                 # queue me naya neeche -> ulta = naya pehle
        t, link = r.get('type', ''), (r.get('link') or '').strip()
        if t not in MIN_SCORE or r.get('status') == 'dropped' or not link.startswith('http') or 'news.google.com' in link: continue
        try: sc = int(float(r.get('score') or 0))
        except ValueError: sc = 0
        if sc < MIN_SCORE[t] or aid(link) in done: continue
        cand.append((0 if t in ('govt', 'blog', 'column') else 1, -sc, r))
    cand.sort(key=lambda x: (x[0], x[1]))                    # govt/blog pehle, phir score (stable: naya pehle)
    ok = fail = 0; log = open(DONE, 'a', encoding='utf-8')
    for _, _, r in cand[:MAX]:
        link = r['link'].strip(); i = aid(link)
        try:
            raw, ctype, final = fetch(link)
            txt = pdf_text(raw) if ('pdf' in ctype or raw[:5] == b'%PDF-') else html_text(raw)
            txt = re.sub(r'[ \t]+', ' ', txt).strip()[:60000]
            if len(txt) < 700:                                # chhota forum post bhi chalega, khali page nahi
                log.write(f"{i}\tshort\t{link}\n"); fail += 1; continue
            with open(os.path.join(TR, i + '.txt'), 'w', encoding='utf-8') as f:
                f.write(f"video: {link}\ntitle: {(r.get('title') or '').strip()[:200]}\nchannel: {r.get('source', '')} (article)\n\n{txt}\n")
            log.write(f"{i}\tok\t{link}\n"); ok += 1
        except Exception as e:
            log.write(f"{i}\tfail {type(e).__name__}\t{link}\n"); fail += 1
        time.sleep(1)
    log.close()
    print(f"articles: candidates {len(cand)}, saved {ok}, fail/short {fail}")


if __name__ == '__main__':
    main()
