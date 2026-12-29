# Quran Number Lab — numbers, ginti ke tareeke aur market par jaanch (29 Dec 2026)

Tosif ka hypothesis: Quran me numbers ke roop me duniya/bhavishya ke sanket hain, to share market (India, US, Japan, Korea...)
ki chaal me bhi kisi group, sector ya share par koi number (ya uska guna) baar-baar dikh sakta hai.
Yeh sirf data ki jaanch hai. Quran ke baare me koi daawa nahi; nateeja "market me dikha / nahi dikha" hai.

## Purani jaanch (notebook findings, Oct-Nov 2026)
- f13: 7 / 19 / 40 ke chakra (trading + calendar din), Nifty + Reliance -> random jitna, FAIL.
- f14: tareekh ka ank-jod (digital root / abjad) -> FAIL.
- f18: Quran ke Up/Down shabd (يبسط/يقدر, رافعة/خافضة, يربي/يمحق, ربح/خسر) ki aayat/shabd-number -> tareekh, 8 tareeke -> random aayaton se behtar nahi, FAIL (yahi "unsuccessful" wala).
- f19: 1-40 din pehle ka asar (3,5,7,13,19,27,40), 49 share -> FAIL.
- f25: Hijri 9/23 up, 3/8 down -> kamzor, asthir.
- f78 Number Lab: ~1,500 share, tareekh % n (19 sahit), k-din dohraav -> placebo jitna, FAIL.
Kami: sirf tareekh/chakra dekhe; chaal ka SIZE, mod ke beech ka FASLA, MA lambai, weekly chart, duniya ke index, aur kitabon ke tareeke nahi.

## Kitabein / sources jinse tareeke liye
- Rashad Khalifa — "Quran: Visual Presentation of the Miracle" / Final Testament Appendix 1 (masjidtucson.org, muft): 19-code.
  Tareeke: shabd/akshar ginti (Allah 2698 = 19x142), muqatta'at akshar ginti, surah no. + aayat ginti (42+53=95), aayaton ke number ka jod,
  do nishanon ke beech shabd (27: 342 = 19x18), abjad (Majid 57), cumulative jod, beech ki surah ginna (9 se 27 = 19), digit-sum (6346 -> 19), 19x19=361.
- Edip Yuksel — "Nineteen: God's Signature in Nature and Scripture" (kharidni padti; muft PDF nahi mili).
- Abdul Razzaq Nawfal — "Mu'jizat al-arqam wa al-tarqim fi al-Qur'an": vipreet shabd-jode barabar (dunya/akhira 115, hayat/mawt 145, malaika/shayatin 88, jannat/jahannam 77).
- Shabd-ginti daave (questionsonislam, islamicity): yawm 365, shahr 12, ayyam 30, saat aasmaan 7, rajul/imra'a 24, shams 33, zameen 13 / samandar 32 -> 28.9% / 71.1%.
- Bassam Jarrar — "I'jaz al-Raqm 19" aur 18:25 (300 saal + 9 = 309: solar vs lunar saal). Is tareeke se 2022 me Israel ke ant ki bhavishyavani ki gayi thi, jo sach nahi hui.
- Aalochana: Wikipedia "Quran code"; islamqa 69741 (al-Roomi: 365 tak pahunchne ke liye 'yawmukum' jaise roop chhode gaye; Qatanah: shartein pehle se chuni gayi);
  wikishia (Yasin me ya/sin sabse kam; Qaf surah me qaf sabse zyada nahi); SBU journal "Evaluating Rashad Khalifa's 52 claims".
  Seekh: yeh tareeke "pehle number chuno, phir ginti ka tareeka" se bante hain = multiple testing. Isliye har jaanch me PLACEBO zaroori.

## Number sets (qn_lab.py SETS)
| set | numbers | kahan se |
|---|---|---|
| EXPLICIT | 1-12, 19, 20, 30, 40, 50, 60, 70, 80, 99, 100, 200, 300, 309, 950, 1000, 3000, 5000 | Quran me seedhe aaye ginti ke shabd (2:196, 7:142, 9:36, 18:25, 29:14, 74:30, 97:3...) |
| WORDCOUNT | 365, 12, 30, 7, 115, 145, 88, 77, 24, 26, 33, 32, 25, 49, 50, 75, 83, 28, 13, 16, 79, 117, 234, 332, 65, 45... | numerical-miracle kitabon ke shabd-ginti daave |
| STRUCT | 114, 286, 29, 14, 30, 60, 7, 19, 6, 4, 110, 99 | surah 114, Baqarah 286, muqatta'at 29 surah / 14 akshar, 30 juz, 60 hizb, Fatiha 7, Basmala 19 |
| X7, X19, X40, X12, X30 | gune (7,14,21..; 19,38,57..) | Tosif: "7 ko 3 baar, 7x7, 19xN" |
| POW | 7, 49, 343, 19, 361, 133, 760, 57, 38, 76, 95, 114, 152... | ghaat, 7x19, 19x40, Khalifa ke 19-gune |
| LUNAR | 29, 30, 59, 354, 355, 309, 103, 235, 19, 33, 34, 11 | chaand mahina, Hijri saal, 300->309, Metonic 19 saal = 235 mahine, 33 solar = 34 Hijri |
| RATIO | 29, 71, 50, 33, 67, 103, 150, 200 (%) | retracement: zameen/samandar 28.9/71.1, aadha, teehra, 309/300 |
| FIB_REF | Fibonacci | tulna ke liye (Quran se nahi) |
| RAND1-6, RANDX11..37 | bilkul random / 11,13,17,23,29,37 ke gune | TUKKA-DAR naapne ke liye |

## Market par kya naapa (har share, har group, har index; DISC 2003/shuru-2016, VAL 2017-2024H1, HOLD 2024H2-aaj)
1. Mod ke beech fasla: zigzag 5/10/20% — trading din (turn_td), calendar din (turn_cd, hafte ki chhutti ka asar hataya), weekly chart hafte (turn_wk).
2. Chaal ka size %: swing_z5/10/20 — kya chaal 7%, 19%, 40% par zyada rukti hai.
3. Retracement %: retr_z10 — agli chaal / pichhli chaal.
4. Lagataar up/down din (streak).
5. MA lambai: close > SMA_N -> agle din ka fark (ma_edge); N-din momentum -> agle 5 din (mom_edge). Kya 7/19/40.. lambai padosi lambai se behtar.
6. Tareekh: Gregorian tareekh (5-26; mahine ki shuruaat/ant ka jaana-maana asar alag), Hijri tareekh 1-30, saal ka N-va trading din.
Score: har number ka "padosi se kitna zyada" (curve ka jhukaav hata ke). Placebo: har Quran number ki jagah usi size ka koi aur number, 1000 baar.
PASS = DISC p<0.05 aur VAL bhi same disha (p<0.20). HOLD alag report. Quran set tabhi kaam ka jab RAND/RANDX (tukka) se saaf zyada PASS de.

## Robot
- Code: study/quran_numbers/qn_lab.py, workflow .github/workflows/quran_numbers.yml (dispatch + har Shanivaar raat).
- Nateeja: study/quran_numbers/results/summary.md, verdict.csv.gz (har unit x profile x set, PASS/HOLD_OK), units.csv.gz, numbers.csv.gz (har number alag, padosi se p).
- Agla (pending): intraday timeframe (5m/1h) par fasla; Quran ke surah:aayat -> tareekh (f18 jaisa) duniya ke index par; Hijri saal ke 19-saal Metonic chakra (S&P 1928+).

## Pehla full run (29 Dec 2026, run 52584735760): NATEEJA = FAIL
- 3,098 NSE share, 42 group/sector, 72 duniya index/share/commodity. Share-level PASS: Quran set 0.52% vs RANDX (random gune) 0.64%, RAND 0.27%, FIB 0.77%; teeno daur me tika: 0.06% vs 0.07%.
- EXPLICIT 0.11%, WORDCOUNT 0.18% (random se bhi kam). 7, 19, 40, 114, 309, 365 akele: random jitne.
- Jo pass jaise dikhe (asli wajah): swing 33%/50% micro me = bonus 1:2 / split 1:1 ke bhaav-sudhaar (Jul 2024 baad gayab);
  retracement 30/40 ke gune micro me = circuit limit; tareekh 12/24 = CPI din aur expiry hafta (HOLD fail).
- Sandeh-list (paisa nahi, aage jaanch): Tesla turn_td_z5 X7; silver turn_td_z5 LUNAR; NSE Technology/IT turn_td_z10 X19 + retr X40;
  MA X7 Nikkei/Nasdaq/gold; MA X40 JPM, US industrial ETF; MID turn_td_z20 LUNAR. Agla: padosi parameter (zigzag 4/6%, 15%), 1h/weekly timeframe.
- Doc: Claude Doc "Quran number lab — market jaanch" (https://claude.ai/artifact/93hgL7wisE8btAA3UUjRLs).
