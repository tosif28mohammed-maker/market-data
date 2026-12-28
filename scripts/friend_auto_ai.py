"""Dost-Claude ke pending packets ko MUFT robot AI se padhwana (28 Dec 2026, Tosif: 'dost ke Claude ka pending kaam khud karlo, kuch pending mat rakho').
Har pending Packet_*.txt (jiska *_answer.md nahi) -> poora packet Gemini ko (lamba context), fail ho to NVIDIA (minimax). Jawab -> <Packet>_answer.md
(sabse upar 'ROBOT-AI' tag: Claude/dost ka nahi, bharosa thoda kam), phir scripts/ingest_friend_answers.py se rules_all.csv + test_queue.csv.
Ek run me MAXN packet (free quota bachane ko). Claude ka usage ZERO. Dost ka jawab baad me aaye to ingest use _v2 rakhta hai (dono rahenge)."""
import os, re, sys, glob, subprocess, datetime
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ai_client as ai
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); A = os.path.join(ROOT, 'study', 'experts', 'friend_claude', 'auto')
MAXN = int(os.environ.get('MAXN', '4'))
done = {os.path.basename(f).split('_answer')[0] for f in glob.glob(os.path.join(A, 'Packet_*_answer*.md'))}
done |= {m for f in glob.glob(os.path.join(A, 'Bundle_*ALL_ANSWERS*.md')) for m in re.findall(r'Packet_\d{4}-\d{2}-\d{2}_\d{2}', open(f, encoding='utf-8').read())}
pend = sorted(p for p in glob.glob(os.path.join(A, 'Packet_*.txt')) if os.path.basename(p)[:-4] not in done)
print('pending', len(pend), '-> is run me', min(MAXN, len(pend)), flush=True)
EXTRA = ("\n\n===== ROBOT NOTE =====\nYou cannot create files here: write the WHOLE answer file content directly as your reply (markdown), "
         "ending with the ```csv block exactly as specified (header + one row per rule, 'packet' column = the packet name). No chat line.")
made = []
for p in pend[:MAXN]:
    name = os.path.basename(p)[:-4]; txt = open(p, encoding='utf-8').read()
    t, m = ai.gemini(txt + EXTRA, timeout=600)
    if not t or '```csv' not in t:
        print(' ', name, 'gemini nahi chala ->', str(m)[:80], '-> nvidia', flush=True)
        t2, m2 = ai.nvidia(txt[:180000] + EXTRA, max_tokens=16000, timeout=600)
        if t2 and '```csv' in t2: t, m = t2, m2
    if not t or '```csv' not in t: print(' ', name, 'FAIL (agle run me phir)', flush=True); continue
    t = re.sub(r'^```(?:markdown|md)?\s*\n', '', t.strip()); 
    head = f"<!-- ROBOT-AI ({m}) {datetime.datetime.utcnow():%Y-%m-%d %H:%M} UTC — dost-Claude ki jagah muft AI ne padha; bharosa thoda kam, Claude test karke hi maanega -->\n"
    out = os.path.join(A, name + '_answer.md'); open(out, 'w', encoding='utf-8').write(head + t + '\n'); made.append(out); print(' ', name, 'OK', m, flush=True)
if made: subprocess.run([sys.executable, os.path.join(ROOT, 'scripts', 'ingest_friend_answers.py')] + made, check=False)
print('bane', len(made), '| bache', len(pend) - len(made))
