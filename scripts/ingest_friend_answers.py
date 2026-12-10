"""Dost-Claude packet answers ko jodna (10 Dec 2026).
python scripts/ingest_friend_answers.py <answer.md> [...]
- file ko study/experts/friend_claude/auto/<Packet>_answer.md me rakhta (pehle se ho aur alag ho to _answer_v2/_v3)
- ```csv block ke rows -> auto/rules_all.csv (packet+video+rule dedupe), answers.csv me entry
- testable=yes -> study/experts/test_queue.csv (FC-<md5 6>, waiting); packet ka dusra version aaye to test_queue me nahi"""
import sys, os, re, io, csv, hashlib, shutil, datetime
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A = os.path.join(ROOT, 'study', 'experts', 'friend_claude', 'auto'); TQ = os.path.join(ROOT, 'study', 'experts', 'test_queue.csv')
COLS = ['packet','video_id','title','rule','type','market','timeframe','entry','stop','exit','conditions','data_needed','testable','claim','clarity','source_file']
ra = list(csv.DictReader(open(os.path.join(A, 'rules_all.csv'), encoding='utf-8', newline='')))
have = {(r['packet'], r['video_id'], r['rule']) for r in ra}
tq = list(csv.reader(open(TQ, encoding='utf-8', newline=''))); tqid = {r[0] for r in tq}
ans = open(os.path.join(A, 'answers.csv'), encoding='utf-8').read()
now = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%MZ')
for f in sys.argv[1:]:
    t = open(f, encoding='utf-8').read()
    m = re.search(r'Packet_\d{4}-\d{2}-\d{2}_\d{2}', t) or re.search(r'Packet_\d{4}-\d{2}-\d{2}_\d{2}', os.path.basename(f))
    pk = m.group(0)
    dst = os.path.join(A, f'{pk}_answer.md'); k = 2
    while os.path.exists(dst) and open(dst, encoding='utf-8').read() != t:
        dst = os.path.join(A, f'{pk}_answer_v{k}.md'); k += 1
    if not os.path.exists(dst): open(dst, 'w', encoding='utf-8').write(t)
    seen_pk = f'{pk},' in ans   # dusra version: rules_all me rakho, test_queue me dobara nahi
    blocks = re.findall(r'```csv\s*\n(.*?)```', t, re.S)
    n = q = 0
    for b in blocks:
        for r in csv.DictReader(io.StringIO(b)):
            if not (r.get('packet') or '').strip().startswith('Packet_'): continue
            r = {c: (r.get(c) or '').strip() for c in COLS}; r['source_file'] = os.path.basename(dst)
            key = (r['packet'], r['video_id'], r['rule'])
            if key in have: continue
            have.add(key); ra.append(r); n += 1
            if r['testable'].lower() == 'yes' and not seen_pk:
                rule = f"{r['rule']} | entry: {r['entry']} | stop: {r['stop']} | exit: {r['exit']} | {r['conditions']} | claim: {r['claim']}"
                fid = 'FC-' + hashlib.md5(rule.encode()).hexdigest()[:6].upper()
                if fid not in tqid:
                    tq.append([fid, now[:10], rule, r['data_needed'] or r['market'], 'waiting', '', f"https://www.youtube.com/watch?v={r['video_id']}"]); tqid.add(fid); q += 1
    if f'{pk},' not in ans:
        ans += f"{pk},study/experts/friend_claude/auto/{os.path.basename(dst)},{now}\n"
    print(f'{pk}: file {os.path.basename(dst)}, csv blocks {len(blocks)}, new rules {n}, test_queue +{q}')
w = csv.DictWriter(open(os.path.join(A, 'rules_all.csv'), 'w', encoding='utf-8', newline=''), fieldnames=COLS); w.writeheader(); w.writerows(ra)
csv.writer(open(TQ, 'w', encoding='utf-8', newline=''), lineterminator='\r\n').writerows(tq)
open(os.path.join(A, 'answers.csv'), 'w', encoding='utf-8').write(ans)
