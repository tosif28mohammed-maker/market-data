"""Dost-Claude BUNDLE banana (Tosif 10 Dec: baar-baar ek-ek download na karna pade).
Pending packets (answers.csv me nahi) ko 3-3 ke bundle me jodta: auto/bundles/Bundle_<date>_NN.txt + auto/BUNDLES.md (links).
3 se zyada nahi: har packet ~40k token + jawab ~25k token -> 3 packet ~190k = ek chat ki seema ke paas.
python scripts/friend_bundle.py [per_bundle=3]"""
import os, sys, glob, datetime
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A = os.path.join(ROOT, 'study', 'experts', 'friend_claude', 'auto'); B = os.path.join(A, 'bundles'); os.makedirs(B, exist_ok=True)
RAW = 'https://raw.githubusercontent.com/tosif28mohammed-maker/market-data/main/study/experts/friend_claude/auto/bundles/'
N = int(sys.argv[1]) if len(sys.argv) > 1 else 3
done = {l.split(',')[0] for l in open(os.path.join(A, 'answers.csv'), encoding='utf-8')}
# jis bundle me koi packet ho chuka, use hatao (baaki packet dobara naye bundle me)
idx = [0]
for f in glob.glob(os.path.join(B, 'Bundle_*.txt')):
    idx.append(int(os.path.basename(f)[-6:-4]))
    pk = [l.split(': ')[1].strip() for l in open(f, encoding='utf-8') if l.startswith('##### PACKET START: ')]
    if any(p in done for p in pk): os.remove(f)
inb = set()
for f in glob.glob(os.path.join(B, 'Bundle_*.txt')):
    for l in open(f, encoding='utf-8'):
        if l.startswith('##### PACKET START: '): inb.add(l.split(': ')[1].strip())
pend = [os.path.basename(p)[:-4] for p in sorted(glob.glob(os.path.join(A, 'Packet_*.txt')))]
pend = [p for p in pend if p not in done and p not in inb]
today = datetime.date.today().isoformat(); k = max(idx)
for i in range(0, len(pend), N):
    grp = pend[i:i + N]; k += 1; name = f'Bundle_{today}_{k:02d}'
    head = f"""===== BUNDLE INSTRUCTIONS (read first, follow exactly) — {name} =====
This one file contains {len(grp)} separate PACKETS: {', '.join(grp)}.
Each packet has its own full instructions at its start (role, what to include, output format). Follow those instructions for each packet.

HOW TO WORK (very important, quality first):
1. Work on ONE packet at a time, in order. Read only that packet's section (between '##### PACKET START: <name>' and '##### PACKET END: <name>'), all of it.
2. For that packet create one downloadable file named <packet name>_answer.md with the complete output its instructions ask for (every video + Top 10 + CSV block + final 'ALL VIDEOS DONE' line).
3. Then write in the chat only: "<packet name> done (x of {len(grp)}). Type continue." and STOP. Do not start the next packet until the user types continue.
4. After the LAST packet, also create ONE combined file named {name}_ALL_ANSWERS.md that contains all {len(grp)} answer files one after another (full text, nothing shortened). Then write: "BUNDLE DONE — download {name}_ALL_ANSWERS.md".
5. If you cannot create files, write the packet's answer fully in the chat instead (use several messages; the user will type continue).
Never mix videos of different packets. Never skip a video.
===== END BUNDLE INSTRUCTIONS =====
"""
    parts = [head]
    for p in grp:
        parts += [f'##### PACKET START: {p}', open(os.path.join(A, p + '.txt'), encoding='utf-8').read(), f'##### PACKET END: {p}', '']
    open(os.path.join(B, name + '.txt'), 'w', encoding='utf-8').write('\n'.join(parts))
    print(name, grp)
# BUNDLES.md
L = ['# Dost ke Claude ke BUNDLE (3 packet ek file me)', f'Updated {datetime.datetime.now(datetime.timezone.utc):%Y-%m-%d %H:%M} UTC', '',
     'Kaise: link se file download -> dost ke Claude me NAYI chat -> file attach -> likho "file padho aur kaam karo" -> har packet ke baad sirf "continue" likho -> aakhir me <Bundle>_ALL_ANSWERS.md download karke Claude ko do.', '']
for f in sorted(glob.glob(os.path.join(B, 'Bundle_*.txt'))):
    pk = [l.split(': ')[1].strip() for l in open(f, encoding='utf-8') if l.startswith('##### PACKET START: ')]
    if all(p in done for p in pk): continue
    L.append(f'- [{os.path.basename(f)}]({RAW}{os.path.basename(f)}) — ' + ', '.join(pk))
open(os.path.join(A, 'BUNDLES.md'), 'w', encoding='utf-8').write('\n'.join(L) + '\n')
