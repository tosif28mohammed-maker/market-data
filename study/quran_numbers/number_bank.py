"""NUMBER BANK (Tosif 29 Dec 2026 raat): "7, 19, 40 sirf misaal the — kitabon me sainkdon miracle number hain, unke tareeke (+, -, x, /)
se 1000 tak number banao, bar-bar jaancho." Har number ke saath uska SROT (kahan se aaya) likha jaata hai.
Out: study/quran_numbers/number_bank.csv  (number, base, method, transform)
Dhyan: x2, /2, ±1, ±2 jaise badlaav ke baad 2-1000 ke lagbhag sab number kisi na kisi tarah 'Quran-number' ban jaate hain.
Isliye jaanch (deep_shares.py) har number ko alag jaanchti hai aur pass hone par uska srot dikhati hai; tukka-dar sab integers ke placebo se."""
import os, csv
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'number_bank.csv')
B = []   # (number, base, method)
def add(n, base, method):
    if isinstance(n, (int, float)) and n == int(n) and 2 <= int(n) <= 5000: B.append((int(n), base, method))
# 1) Quran me seedhe aaye ginti ke shabd (surah:aayat)
for n, ref in [(1,'112:1'),(2,'9:40'),(3,'2:196'),(4,'4:3'),(5,'18:22'),(6,'7:54'),(7,'15:44'),(8,'69:17'),(9,'17:101'),(10,'2:196'),
               (11,'12:4'),(12,'9:36'),(19,'74:30'),(20,'8:65'),(30,'7:142'),(40,'7:142'),(50,'29:14'),(60,'58:4'),(70,'69:32'),
               (80,'24:4'),(99,'38:23'),(100,'24:2'),(200,'8:65'),(300,'18:25'),(309,'18:25'),(950,'29:14'),(1000,'97:3'),(2000,'8:66'),
               (3000,'3:124'),(5000,'3:125')]:
    add(n, f'Quran {ref}', 'seedha number')
# 2) Surah ki aayat ginti (114 surah) + Khalifa ka 'surah no. + aayat ginti'
VC = [7,286,200,176,120,165,206,75,129,109,123,111,43,52,99,128,111,110,98,135,112,78,118,64,77,227,93,88,69,60,34,30,73,54,45,83,182,88,75,85,
      54,53,89,59,37,35,38,29,18,45,60,49,62,55,78,96,29,22,24,13,14,11,11,18,12,12,30,52,52,44,28,28,20,56,40,31,50,40,46,42,29,19,36,25,22,17,
      19,26,30,20,15,21,11,8,8,19,5,8,8,11,11,8,3,9,5,4,7,3,6,3,5,4,5,6]
assert len(VC) == 114 and sum(VC) == 6236
for i, v in enumerate(VC, 1):
    add(v, f'surah {i} aayat ginti', 'surah dhancha'); add(i + v, f'surah {i} + {v} aayat', 'Khalifa: surah no.+aayat')
    add(i, f'surah number {i}', 'surah dhancha')
# 3) Quran ka dhancha
for n, b in [(114,'surah'),(6236,'aayat'),(6346,'aayat+basmala (Khalifa)'),(30,'juz'),(60,'hizb'),(240,'rub al-hizb'),(29,'muqatta\'at surah'),
             (14,'muqatta\'at akshar'),(19,'Basmala akshar'),(4,'Basmala shabd'),(15,'sajda aayat'),(25,'naam se aaye nabi (aam ginti)'),(23,'nuzool saal'),
             (86,'Makki surah'),(28,'Madani surah'),(7,'manzil'),(9,'bina Basmala surah no.'),(27,'do Basmala wali surah'),(96,'pehli wahi surah'),(5,'pehli wahi aayat')]:
    add(n, f'Quran dhancha: {b}', 'dhancha')
# 4) shabd-ginti daave (Nawfal, Khalifa, aam lekh)
for n, b in [(365,'yawm'),(12,'shahr'),(30,'ayyam'),(115,'dunya/akhira'),(145,'hayat/mawt'),(88,'malaika/shayatin'),(77,'jannat/jahannam'),(24,'rajul/imra\'a; sa\'a'),
             (26,'nabaat/shajar'),(33,'shams/nur'),(32,'zakat/barakat; samandar'),(13,'barr (zameen)'),(25,'iman/kufr'),(49,'aql/nur'),(50,'naf\'/fasad'),
             (75,'museebat/shukr'),(83,'mohabbat/ita\'at'),(28,'raju\'/baqa'),(16,'khiyanat'),(79,'huda/rahmat'),(117,'azaab'),(234,'maghfirat'),(332,'qul/qalu'),
             (65,'insaan; srishti ke charan'),(45,'zameen+samandar'),(2698,'Allah (Khalifa)'),(57,'al-Rahman'),(114,'al-Rahim'),(17,'turab'),(6,'alaq; khamr'),(34,'sajda')]:
    add(n, f'shabd-ginti: {b}', 'shabd-ginti daava')
# 5) Khalifa / Jarrar ke 19-gune aur 309
for k in range(1, 53): add(19 * k, f'19 x {k}', 'Khalifa 19-guna')
for n, b in [(361,'19x19'),(133,'19x7'),(152,'19x8 (Basmala gune ka jod)'),(342,'surah 27 Basmala ke beech shabd'),(304,'surah 96 akshar'),(285,'surah 96 shabd? (Khalifa)'),
             (988,'19x52 muqatta\'at abjad+surah'),(693,'14 akshar ka abjad'),(309,'300 solar = 309 lunar'),(1443,'Hijri saal (Jarrar ginti)')]:
    add(n, f'Khalifa/Jarrar: {b}', '19-code')
# 6) chaand / calendar
for n, b in [(29,'chaand mahina'),(30,'chaand mahina'),(354,'Hijri saal'),(355,'Hijri leap'),(11,'solar-lunar farq'),(235,'Metonic 19 saal'),(33,'33 solar=34 Hijri'),
             (34,'34 Hijri saal'),(10631,'Hijri 30-saal chakra din'),(7,'hafta')]:
    add(n, f'calendar: {b}', 'lunar')
# 7) Islami parampara (Tosif ne 313 bola): Badr ke 313, 99 naam
for n, b in [(313,'Badr (parampara)'),(99,'99 naam (hadith)'),(786,'Basmala abjad (Urdu parampara)'),(110,'Ali/abjad parampara'),(92,'Muhammad abjad'),(66,'Allah abjad')]:
    add(n, f'parampara: {b}', 'parampara/abjad')
# 8) gune aur ghaat (Tosif: 7x3, 7x7, 7 minus...)
for b in (7, 19, 40, 12, 30, 70, 313, 11, 9, 13):
    for k in range(1, 1000 // b + 1): add(b * k, f'{b} x {k}', 'guna')
for b in (2, 3, 7, 19):
    for e in range(2, 6): add(b ** e, f'{b}^{e}', 'ghaat')

# 10) PRAKRITI / NASA ke number (Tosif 29 Dec raat: suraj-prithvi doori, prithvi ki golaai, chaand-suraj ka size...) — NASA fact sheet ke maan
#     Bade number ko numerology ki tarah chhota karte hain: pehle 2/3 ank, ank-jod; aur din wale chakra trading din me (x252/365)
NAT = [(149.6e6, 'suraj-prithvi doori km'), (40075, 'prithvi golaai km (bhoomadhya)'), (12742, 'prithvi vyas km'), (6371, 'prithvi trijya km'),
       (3474.8, 'chaand vyas km'), (384400, 'chaand doori km'), (1392700, 'suraj vyas km'), (299792, 'prakash gati km/s'), (23.44, 'prithvi jhukaav degree'),
       (1674, 'prithvi ghoomne ki gati km/h'), (107000, 'prithvi orbit gati km/h'), (9.81, 'gurutv m/s2'), (3.14159, 'pi'), (2.71828, 'e'), (1.61803, 'golden ratio'),
       (8848, 'Everest m'), (10935, 'Mariana gehrai m'), (5.972e24, 'prithvi bhaar kg'), (4.6e9, 'prithvi umar saal'), (8.3, 'suraj ki roshni pahunchne me minute')]
for v, b in NAT:
    st = f'{v:.6e}'.replace('.', '').lstrip('0'); d = st.split('e')[0]
    for k in (2, 3): add(int(d[:k]), f'prakriti: {b} ({v:g}) pehle {k} ank', 'prakriti/NASA')
    add(sum(int(c) for c in d.rstrip('0')), f'prakriti: {b} ank-jod', 'prakriti/NASA')
    if 2 <= v <= 5000: add(round(v), f'prakriti: {b}', 'prakriti/NASA')
CYC = [(29.53, 'chaand ka mahina (synodic) din'), (27.32, 'chaand sidereal din'), (365.24, 'saal din'), (87.97, 'Budh orbit din'), (224.7, 'Shukra orbit din'),
       (686.98, 'Mangal orbit din'), (4332.6, 'Brihaspati orbit din (11.86 saal)'), (10759, 'Shani orbit din (29.46 saal)'), (583.9, 'Shukra synodic din'),
       (779.9, 'Mangal synodic din'), (398.9, 'Brihaspati synodic din'), (378.1, 'Shani synodic din'), (6585.3, 'Saros grahan chakra din (18 saal)'),
       (4018, 'suraj-dhabbe (sunspot) 11 saal din'), (6940, 'Metonic 19 saal din'), (346.6, 'grahan (eclipse) saal din')]
for v, b in CYC:
    add(round(v), f'chakra: {b}', 'prakriti chakra (calendar din)'); add(round(v * 252 / 365.25), f'chakra: {b} -> trading din', 'prakriti chakra (trading din)')
    add(round(v / 7), f'chakra: {b} -> hafte', 'prakriti chakra (hafte)')
# 11) doosre numerology / ganit-pattern lekhak (bazaar se jude): Gann, Benner, Kondratiev, Juglar, Kitchin, Elliott, Pythagoras
NUMERO = [(90, 'Gann: 90 degree'), (144, 'Gann: 144 (12x12)'), (180, 'Gann'), (360, 'Gann: 360 degree / din'), (52, 'Gann: 52 hafte'), (49, 'Gann: 7x7 din'),
          (30, 'Gann'), (45, 'Gann'), (120, 'Gann'), (270, 'Gann'), (16, 'Benner chakra saal'), (18, 'Benner chakra saal'), (20, 'Benner / Kuznets saal'),
          (54, 'Kondratiev saal'), (9, 'Juglar ~9 saal'), (40, 'Kitchin 40 mahine'), (5, 'Elliott 5 lehar'), (3, 'Elliott 3 lehar'), (8, 'Elliott 5+3'),
          (13, 'Fibonacci'), (21, 'Fibonacci'), (34, 'Fibonacci'), (55, 'Fibonacci'), (89, 'Fibonacci'), (233, 'Fibonacci'), (377, 'Fibonacci'),
          (11, 'Pythagorean master number'), (22, 'Pythagorean master number'), (33, 'Pythagorean master number'), (4, 'presidential chakra US saal'), (10, 'dashak (decennial) chakra')]
for v, b in NUMERO: add(v, f'numerology/ganit: {b}', 'doosre lekhak')
base = sorted({n for n, _, _ in B if n <= 1000})
rows = [(n, b, m, 'asli') for n, b, m in B]
# 9) badlaav (Tosif: /2, x2, +2, -2, +1, -1)
seen = {(n) for n, _, _ in B}
for n, b, m in list(B):
    if m in ('guna', 'ghaat') or m.startswith('prakriti chakra') or n > 1000: continue
    for t, v in (('x2', n * 2), ('/2', n / 2), ('+1', n + 1), ('-1', n - 1), ('+2', n + 2), ('-2', n - 2), ('x3', n * 3), ('/3', n / 3)):
        if v == int(v) and 2 <= v <= 1000: rows.append((int(v), b, m, t))
with open(OUT, 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['number', 'base', 'method', 'transform']); w.writerows(sorted(rows))
nums = {r[0] for r in rows}
print('rows', len(rows), 'unique numbers', len(nums), 'asli (bina badlaav) <=1000:', len(base), '| 2-1000 me kitne integer cover:', len([k for k in range(2, 1001) if k in nums]))
