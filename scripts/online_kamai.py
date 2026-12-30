"""Weekly halal online-kamai research (Tosif 30 Dec 2026). Research only: reads news, writes a dated summary.
No sign-ups, no accounts, no buying. Free AI via scripts/ai_client.py; if AI fails, writes headline list."""
import csv, os, sys, html, time, datetime as dt, urllib.parse, urllib.request, xml.etree.ElementTree as ET
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
D = os.path.join(ROOT, 'online-kamai')
import ai_client

def fetch(q, lang, days=7):
    hl, gl, ceid = ('hi', 'IN', 'IN:hi') if lang == 'hi' else ('en-IN', 'IN', 'IN:en')
    url = 'https://news.google.com/rss/search?' + urllib.parse.urlencode({'q': q + f' when:{days}d', 'hl': hl, 'gl': gl, 'ceid': ceid})
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 (market-data online-kamai research)'})
    for a in range(3):
        try:
            with urllib.request.urlopen(req, timeout=20) as r: root = ET.fromstring(r.read())
            out = []
            for it in list(root.iter('item'))[:8]:
                src = it.find('source')
                out.append(dict(title=html.unescape(it.findtext('title', '')), link=it.findtext('link', ''),
                                published=it.findtext('pubDate', ''), source=src.text if src is not None else ''))
            return out
        except Exception as e:
            print('retry', q, e, flush=True); time.sleep(3)
    return []

def main():
    day = (dt.datetime.now(dt.timezone.utc) + dt.timedelta(hours=3)).date()   # Kuwait date
    qs = list(csv.DictReader(open(os.path.join(D, 'queries.csv'), encoding='utf-8')))
    rows, seen = [], set()
    for q in qs:
        items = fetch(q['query'], q.get('lang', 'en')) or fetch(q['query'], q.get('lang', 'en'), days=30)   # 7 din me kuch nahi -> 30 din
        for it in items:
            k = it['title'].lower()[:90]
            if k in seen: continue
            seen.add(k); rows.append(dict(topic=q['topic'], query=q['query'], **it))
        time.sleep(1)
    os.makedirs(os.path.join(D, 'raw'), exist_ok=True)
    with open(os.path.join(D, 'raw', f'{day}.csv'), 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=['topic', 'query', 'title', 'source', 'published', 'link']); w.writeheader(); w.writerows(rows)
    print(len(rows), 'items', flush=True)

    by = {}
    for r in rows: by.setdefault(r['topic'], []).append(r)
    listing = '\n'.join(f"[{t}] {r['title']} ({r['source']}, {r['published'][:16]})" for t, rs in by.items() for r in rs[:10])
    prompt = f"""Tum ek research assistant ho. Ek Kuwait me rehne wale Indian accountant (B.Com, 12 saal accounting, Excel, Sage 300, PowerPoint;
religious Muslim, sirf halal aur legal kamai) ke liye pichhle 7 din ki khabron ki headlines neeche hain.
Kaam: Hinglish (Roman Hindi) me chhota saar likho, Markdown me, bina intro ke. Sections:
## Kaam ki nayi baatein (max 6 bullets): naye mauke, pay ya demand me badlav, kis platform par kya badla. Har bullet me source ka naam.
## Naye scam / chetavni (max 4 bullets)
## Chhodo (haram ya shaky): riba, juaa, crypto trading, MLM jaisi cheezein jo khabron me dikhi (max 3 bullets; na ho to 'kuch nahi').
## Is hafte ka ek chhota kadam: ek line, jo sirf padhne/seekhne/taiyaari ka ho (koi sign-up, payment ya account kholna nahi).
Niyam: press release ya bade kamai ke daave ko 'daava, pakka nahi' likho. Sirf headlines me jo hai wahi likho, andaza ho to 'andaza' likho. Koi link mat likho. Agar kuch naya nahi to saaf 'is hafte kuch naya nahi' likho.

Headlines:
{listing[:14000]}"""
    txt, model = (None, '')
    if rows:
        txt, model = ai_client.groq(prompt, max_tokens=1500)
        if not txt: txt, model = ai_client.gemini(prompt)
        if not txt: txt, model = ai_client.github_models(prompt, max_tokens=1500)
    head = f"# Online kamai research — {day}\n\n{len(rows)} khabrein, {len(by)} topic. Sirf research: koi account/sign-up/kharid nahi.\n\n"
    if txt:
        body = txt.strip() + f"\n\n_AI saar: {model}. Khabron ki poori list: raw/{day}.csv_\n"
    else:
        body = "AI saar nahi ban paya (free quota/khabar nahi). Headlines:\n\n" + '\n'.join(
            f"- **{t}:** {r['title']} ({r['source']})" for t, rs in by.items() for r in rs[:4]) + '\n'
    out = head + body
    for name in (f'{day}.md', 'latest.md'):
        with open(os.path.join(D, name), 'w', encoding='utf-8') as f: f.write(out)
    print(out[:1500])

if __name__ == '__main__':
    main()
