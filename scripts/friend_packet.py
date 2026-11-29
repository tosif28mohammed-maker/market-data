"""Dost ke Claude ke liye video packet ROBOT se (Tosif 29 Nov 2026) - Claude ki usage bachane ke liye.
Pehle ye kaam Claude haath se karta tha (transcript jodna, saaf karna, file banana). Ab GitHub robot khud karta hai:
  1. Nayi transcripts (study/experts/transcripts/*.txt) jo pehle kisi packet/batch me nahi gayi.
  2. Bahut chhoti (<1500 akshar) / Gemini ne "kaam ka nahi" + koi note nahi -> chhod do.
  3. Gemini ne padh li -> sirf Gemini ka saar (chhota) jaata hai; dost ka Claude jaanch/judge karta hai.
     Gemini ne 2 din me nahi padhi -> transcript saaf karke (timestamp, disclaimer, faltu baat hata ke) sirf
     number/niyam wali lines (+ aage-peeche ki line) jaati hain.
  4. ~100k akshar ke packet: study/experts/friend_claude/auto/Packet_<date>_<nn>.txt + LATEST.md (mobile download links).
Koi AI quota use nahi hota (sirf Python). Usage: python scripts/friend_packet.py [--force]"""
import os, re, glob, csv, sys, datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
E = os.path.join(ROOT, 'study', 'experts')
TR, G = os.path.join(E, 'transcripts'), os.path.join(E, 'gemini')
OUT = os.path.join(E, 'friend_claude', 'auto'); os.makedirs(OUT, exist_ok=True)
PACKED, SEEN = os.path.join(OUT, 'packed.csv'), os.path.join(OUT, 'seen.csv')
RAW = 'https://raw.githubusercontent.com/tosif28mohammed-maker/market-data/main/study/experts/friend_claude/auto/'
BATCH_CHARS, MIN_PACKET, PER_VIDEO, WAIT_H = 100_000, 40_000, 10_000, 48
FORCE = '--force' in sys.argv
now = datetime.datetime.now(datetime.timezone.utc).replace(tzinfo=None)

# 29 Nov v2: sirf "method" shabd (aam shabd jaise saal/bank/high hata diye); vaakya tabhi rakho jab 2+ alag method-shabd hon,
# ya 1 method-shabd + number. Pehle version 80% rakh leta tha - ab ~25-35%.
KEY = re.compile(r'%|प्रतिशत|पर्सेंट|परसेंट|स्टॉप ?लॉस|stop ?loss|\bsl\b|target|टारगेट|एंट्री|entry|exit|एग्जिट|सपोर्ट|support|रेजिस्टेंस|resistance'
                 r'|मूविंग|moving average|\bdma\b|\bema\b|\bsma\b|rsi|आरएसआई|macd|vwap|बोलिंगर|bollinger|supertrend|सुपरट्रेंड|fibonacci|फिबोनाची'
                 r'|breakout|ब्रेकआउट|breakdown|ब्रेकडाउन|कैंडल|candle|candlestick|strike|स्ट्राइक|expiry|एक्सपायरी|premium|प्रीमियम|theta|थीटा|delta|डेल्टा'
                 r'|ऑप्शन|option|कॉल|\bcall\b|पुट|\bput\b|फ्यूचर|future|वॉल्यूम|volume|open interest|ओपन इंटरेस्ट|\boi\b|pcr|vix|विक्स'
                 r'|\bpe\b|पीई|p/e|roe|roce|आरओई|debt|डेट|कर्ज|promoter|प्रमोटर|pledge|प्लेज|ebitda|cash ?flow|कैश फ्लो|margin|मार्जिन|order ?book|ऑर्डर बुक'
                 r'|बजे|minute|मिनट|सोमवार|मंगलवार|बुधवार|गुरुवार|शुक्रवार|monday|tuesday|wednesday|thursday|friday'
                 r'|gap ?up|gap ?down|गैप|ट्रेलिंग|trailing|risk ?reward|रिस्क रिवार्ड|quantity|क्वांटिटी|lot|लॉट|position size|पोजीशन'
                 r'|setup|सेटअप|pattern|पैटर्न|condition|कंडीशन|शर्त|नियम|rule|क्लोज|close|ओपनिंग|opening|हाई|लो\b|\bhigh\b|\blow\b', re.I)
NUM = re.compile(r'\d|एक|दो|तीन|चार|पांच|पाँच|दस|बीस|पचास|सौ|हज़ार|हजार|लाख|करोड़')
JUNK = re.compile(r'subscribe|सब्सक्राइब|like कर|लाइक कर|telegram|टेलीग्राम|link (in|डिस्क्रिप्शन)|description|डिस्क्रिप्शन'
                  r'|course|कोर्स|discount|डिस्काउंट|sponsor|स्पॉन्सर|बाज़ार जोखिमों के अधीन|market risk|बेल आइकन|bell icon|app download', re.I)

def rcsv(p): return list(csv.DictReader(open(p, encoding='utf-8'))) if os.path.exists(p) else []
def wcsv(p, rows, cols):
    with open(p, 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(rows)

def header(body):
    h = {}
    for l in body.splitlines()[:4]:
        if ': ' in l: k, v = l.split(': ', 1); h[k.strip()] = v.strip()
    return h

def clean(body):
    """timestamp hatao, satron ko jodo, vaakya me todo, sirf kaam ki lines (+1 aage/peeche) rakho."""
    lines = [l for l in body.splitlines()[3:] if l.strip()]
    text = ' '.join(re.sub(r'^\[\d+:\d{2}(:\d{2})?\]\s*', '', l).strip() for l in lines)
    text = re.sub(r'\s+', ' ', text)
    sents = [s.strip() for s in re.split(r'(?<=[।.?!])\s+', text) if s.strip()]
    if len(sents) < 5 or max(len(s) for s in sents) > 600:          # auto-caption bina viram -> 220 akshar ke tukde
        words, sents, cur = text.split(' '), [], ''
        for w in words:
            cur += w + ' '
            if len(cur) > 220: sents.append(cur.strip()); cur = ''
        if cur.strip(): sents.append(cur.strip())
    out, last, prev = [], None, -2
    for i, s in enumerate(sents):
        if JUNK.search(s) or s == last: continue
        hits = {m.group(0).lower() for m in KEY.finditer(s)}
        if len(hits) >= 2 or (hits and NUM.search(s)):
            out.append(('... ' if out and i != prev + 1 else '') + s); last, prev = s, i
    return ' '.join(out)

def gemini_note(vid):
    for n in (vid + '_tr', vid):
        p = os.path.join(G, n + '.md')
        if os.path.exists(p):
            t = open(p, encoding='utf-8').read()
            t = '\n'.join(l for l in t.splitlines()[2:] if l.strip())   # title + source line hatao
            return t
    return None

def main():
    packed = {r['video_id'] for r in rcsv(PACKED)}
    for f in glob.glob(os.path.join(E, 'friend_claude', 'batches', '*.txt')):   # purane haath wale 9 batch
        packed |= set(re.findall(r'^video: https://www\.youtube\.com/watch\?v=([\w-]{11})', open(f, encoding='utf-8').read(), re.M))
    seen = {r['video_id']: r['first_seen_utc'] for r in rcsv(SEEN)}
    items, skipped = [], []
    for f in sorted(glob.glob(os.path.join(TR, '*.txt'))):
        if f.endswith('.desc.txt'): continue
        vid = os.path.basename(f)[:-4]
        if vid in packed: continue
        seen.setdefault(vid, now.strftime('%Y-%m-%d %H:%M'))
        body = open(f, encoding='utf-8', errors='ignore').read(); h = header(body)
        meta = dict(video_id=vid, title=h.get('title', '')[:150], channel=h.get('channel', ''), link=h.get('video', f'https://www.youtube.com/watch?v={vid}'))
        if len(body) < 1500: skipped.append(dict(meta, how='short')); continue
        note = gemini_note(vid)
        if note is not None:
            if '**काम का नहीं:**' in note and '\n- ' not in note: skipped.append(dict(meta, how='gemini_useless')); continue
            items.append(dict(meta, how='gemini_note', text=note[:PER_VIDEO])); continue
        age_h = (now - datetime.datetime.strptime(seen[vid], '%Y-%m-%d %H:%M')).total_seconds() / 3600
        if age_h < WAIT_H and not FORCE: continue                     # Gemini ko pehle mauka (2 din)
        c = clean(body)
        if len(c) < 400: skipped.append(dict(meta, how='no_method_lines')); continue
        items.append(dict(meta, how='filtered_transcript', text=c[:PER_VIDEO], orig=len(body), kept=len(c)))
    wcsv(SEEN, [dict(video_id=k, first_seen_utc=v) for k, v in sorted(seen.items())], ['video_id', 'first_seen_utc'])
    total = sum(len(i['text']) for i in items)
    print(f'naye: {len(items)} videos, {total} akshar; chhode: {len(skipped)}')
    rows = rcsv(PACKED); cols = ['video_id', 'title', 'channel', 'how', 'packet', 'packed_utc']
    for s in skipped: rows.append(dict({k: s.get(k, '') for k in cols}, packet='-', packed_utc=now.strftime('%Y-%m-%d %H:%M')))
    if total < MIN_PACKET and not FORCE:
        wcsv(PACKED, rows, cols); print('abhi packet ke liye kam maal - agle run me'); return
    tmpl = open(os.path.join(E, 'friend_claude', 'packet_prompt.txt'), encoding='utf-8').read()
    batches, cur, n = [], [], 0
    for it in items:
        if cur and n + len(it['text']) > BATCH_CHARS: batches.append(cur); cur, n = [], 0
        cur.append(it); n += len(it['text'])
    if cur: batches.append(cur)
    date = now.strftime('%Y-%m-%d'); start = len(glob.glob(os.path.join(OUT, f'Packet_{date}_*.txt')))
    made = []
    for bi, b in enumerate(batches, start + 1):
        name = f'Packet_{date}_{bi:02d}.txt'
        parts = [tmpl.replace('{N_VIDEOS}', str(len(b))).replace('{PACKET}', name[:-4]), '']
        for k, it in enumerate(b, 1):
            kind = 'GEMINI NOTES (already summarised by another AI - judge and improve)' if it['how'] == 'gemini_note' \
                else 'FILTERED TRANSCRIPT (only lines with methods/numbers kept, "..." = lines removed)'
            parts += [f'===== VIDEO {k} of {len(b)} =====', f"video: {it['link']}", f"title: {it['title']}", f"channel: {it['channel']}",
                      f'type: {kind}', '', it['text'], '']
            rows.append(dict(video_id=it['video_id'], title=it['title'], channel=it['channel'], how=it['how'], packet=name[:-4], packed_utc=now.strftime('%Y-%m-%d %H:%M')))
        parts.append(f'===== END OF {name[:-4]} - ALL {len(b)} VIDEOS ABOVE =====')
        open(os.path.join(OUT, name), 'w', encoding='utf-8').write('\n'.join(parts))
        made.append((name, len(b), sum(len(i['text']) for i in b)))
    wcsv(PACKED, rows, cols)
    # LATEST.md - Tosif mobile se seedha download kare
    done = {r['packet'] for r in rcsv(os.path.join(OUT, 'answers.csv'))}
    allp = sorted(os.path.basename(p) for p in glob.glob(os.path.join(OUT, 'Packet_*.txt')))
    pend = [p for p in allp if p[:-4] not in done]
    L = ['# Dost ke Claude ke packet (robot ne banaye)', f'Updated {now:%Y-%m-%d %H:%M} UTC. Pending: {len(pend)}', '',
         'Kaise: link dabao -> file download -> dost ke Claude me NAYI chat -> file attach -> sirf likho "file padho aur kaam karo" -> jo file wo de, wapas yahan Claude ko de do.', '']
    L += [f'- [{p}]({RAW}{p})' for p in pend]
    open(os.path.join(OUT, 'LATEST.md'), 'w', encoding='utf-8').write('\n'.join(L) + '\n')
    for m in made: print('bana:', m)

if __name__ == '__main__':
    main()
