# >>> 30 Dec 2026 — SIRF CASH SHARE (Tosif ki halal shart)
- 31 Dec 2026 se naye F&O (futures, options, condor, IC) aur intraday-SHORT paper saude band: paper/engine.py (sirf EQ_DIP, EQ_FOCUS naye), scripts/intra_paper.py (sirf EQ long),
  scripts/rare_setup.py (dono futures kitaab), scripts/condor_paper.py. Purane record/khule saude waise hi chalte/band hote rahenge, kuch delete nahi.
- Aage ki study: sirf cash share aur bina byaaj wale tareeke. Option/futures research (r520 jackpot) sirf record ke liye.

# >>> 29 Dec 2026 raat — ANDAZA LAB (Tosif: 'andaza kyun chookta hai, khud sudharo')
- Seekhne ka loop: paper/forecasts.csv (machine-check andaze) -> scripts/andaza_score.py -> data/andaza_score.md (Brier, base rate se tulna). Robot andaza_score.yml roz 4:20 PM Kuwait.
  Purane 7 andaze (26 Nov) jaanche: Brier 0.191 vs sirf base rate 0.180 -> khabar wali 'jod-tod' ne madad NAHI ki (n chhota). Har hafte 5+ naye andaze likhna.
- r519 study/research/r519_ta_exits: TA entry + asli nikas (ATR trailing / SMA50 / fix 20) + 10-saude portfolio + Nifty 200 DMA gate, saaf data, RANDOM-entry placebo.
- r520 study/research/r520_jackpot_alert: kai ishaare ek saath (US-fade + 9:15-9:30 ORB + 20 DMA trend + VIX<=20) asli option bhaav par: ATM kharid / debit spread / futures.
- Robot andaza_lab.yml (push par / haath se). Doc: 'Behtar andaza' Claude Doc.

# >>> 29 Dec 2026 raat — HYPO LAB (kabhi band nahi, Tosif) + Quran number v2
- Tosif: hypothetical study kabhi band nahi; sainkdon miracle number + unke tareeke (+,-,x,/), pehle Reliance/top shares par khel ke, phir sab par; naam ka abjad (alif-be), Islami achhe matlab wale naam; duniya ke creative idea (cricket, accounting, 80/20) — jadugar/makkaar/kufr-shirk srot NAHI.
- study/quran_numbers/number_bank.py -> number_bank.csv (4,406 srot-line, 728 number; badlaav ke baad 2-1000 ke 722 integer 'Quran-number' = isliye jaanch number-agnostic + srot tag).
- study/quran_numbers/deep_shares.py: har N 2-400, 9 angle (bade up/down din ke N din baad, shaant din, 52w high/low ke baad, 60-din low se N%, mahine/saal ka N-va trading din, bade dino ke beech fasla), DISC chunav -> VAL -> HOLD, placebo circular shift. Pehla run 11 bade share: survivor 7 vs tukka 5.9 = FAIL.
- study/quran_numbers/name_abjad.py: naam -> Arabi akshar -> abjad; %19, %7, %12, ank-jod, 786/313; achhe Arabi shabd (Amal, Amanta, Barak, Nureca, Shukra, Taj..). Placebo share-ulat-pulat.
- study/hypo_lab/hypo_lab.py + ideas.csv (naya idea = ek line + function): prime tareekh, 13, Friday-13, 7/10/18 jersey, Nelson 111 (Nifty/Sensex), Pareto 80/20, Lindy, Benford turnover, bhaav ke aakhri ank 786/313/19. ledger.csv me har run.
- Robot .github/workflows/hypo_lab.yml: Somvaar + Guruvaar raat 1:17 AM Kuwait (+ push par). Nateeja chup-chaap; sirf kuch bada mile to batana.

# >>> SHURU YAHAN SE (29 Dec 2026 audit ke baad) — har nayi Claude chat pehle yeh padhe

## Roz ki jaankari: sirf EK page -> data/AAJ.md
Robot khud banata hai (scripts/aaj_report.py; shaam daily.yml ke aakhir me + subah 7:41 IST aaj.yml). Usme: robot sehat (kaunsi file
kitni purani, kaunsa run fail), bazaar mode, holdings faisla, khareed, paper me kaun kama raha, pakke niyam, badi khabar, IPO, Tosif se kya chahiye.
'Aaj kya hai' ka jawab yahin se shuru karo; detail ke liye neeche wali files. AAJ.md me ⚠️ dikhe to pehle robot theek karo.

## Robot naksha (.github/workflows) — kaun kya karta hai
| Kaam | Workflow (samay IST) | Nateeja |
|---|---|---|
| Roz ka data + faisla | daily.yml (4:37 PM, backup 7:11 PM, 9:49 PM; guard se din me 1 baar) | data/decision.md, why.md, checklist.md, value.md, andaza.md, penny.md, rare_setup.md, AAJ.md |
| Subah ka saar | aaj.yml (7:41 AM) | data/AAJ.md |
| Khabar | news.yml (5:50 AM) + ai_manager.yml (Groq chhanti) | data/news/latest.md, sorted.md, themes.md |
| Intraday | intraday.yml (har 15 min), intra_paper.yml | data/intraday/*, paper/intra_today.md |
| Paper kitaabein | champion_paper, playbook_paper, ipo_lh_paper, metals52w_paper, combo_mid_paper, condor_paper, r318_paper | paper/* , data/scoreboard.md (Shanivaar) |
| Niyam jaanch | auto_test.yml -> group_retest_clean.yml (SAAF data, holdout shart = asli) ; group_retest.yml (kachcha, survivor-bias) | study/group_retest_clean/summary.md (isi ko maano) |
| Gyaan ikattha | source_collector, ai_manager (Gemini reader), friend_packet (har 3 ghante), friend_auto_ai | study/experts/* |
| Hafte ke | ideas, indicator_lab, champion, metals, fundamentals, news_edge, dead_sector | data/ideas.md, study/* |
| IPO | ipo.yml | data/ipo/today.md |
| Sirf haath se (koi schedule nahi) | scan, corp, events, world, sideways, mausam, streak, tf, fo_list, intra_all, universe*, angel_data, add_symbols, zenodo_options, kaggle_*, ai_keytest, ai_review | — |

## 29 Dec 2026 audit — kya toota tha, kya theek kiya (Claude)
1. 28 Dec: Yahoo batch ne 1,415 me se sirf 2 share ka din diya -> data/daily_all ka aakhri din khaali -> decision.csv khaali -> rare_setup, andaza, penny, why roz fail
   (daily 'success' dikhata tha kyunki har step '|| echo failed' tha). FIX: fetch_daily_all.py chhoot gaye share dobara leta hai, adhoora aakhri din hatata hai;
   decision.py khaali din par bhi header; andaza/penny adhoore data par purana nateeja nahi mitate. Ab andar ke fail data/DAILY_FAILS.txt -> AAJ.md me dikhte.
2. rare_setup.py 4 Dec se band tha (pandas 3: khaali close_date column float) -> futures paper ke 4 khule saude update nahi hue. FIX dtype.
3. daily.yml ka cron (5 PM) GitHub par 6-10 ghante late chalta tha, 19 Dec aur 26 Dec chala hi nahi. FIX: 3 samay + guard (DAILY_DONE.txt); daily_all ab daily khud banata hai.
4. ai_manager 21 me se 14 run 130 min timeout se cancel (NVIDIA backup har batch 18 min). FIX ai_client: timeout/khaali jawab wala model run me band; news sort 30 min budget.
5. friend_packet har transcript push par chalta tha (4,662 run, aadhe cancel, baaki robots ke push takrate). FIX: har 3 ghante.
6. BUG auto_tester.simulate: AI ne stop_pct negative (-9.9) likha to stop ki jagah +9.9% munafa ginta tha -> 100% jeet, t~100 = JHOOTHA PASS
   (saaf robot ke top 'pakke' AI-D1947D, AI-343E86 isi se the). FIX abs(); 4 niyam dobara jaanch me. Sabak: t>30 ya 100% jeet = pehle bug dhoondho.
Sach: kachchi group_retest ke 351 'SUCCESS' me zyada tar tukka/survivor-bias; saaf data + holdout par abhi sirf ~2 niyam tikte hain (AAJ.md section 5).

## Pending fixes
- 29 Dec: self-check routine (22:23 Kuwait) ke run me repo attach nahi hota -> push nahi kar paata. Prompt me clone se pehle yeh step chahiye:
  `mcp__claude-code-remote__add_repo` (owner tosif28mohammed-maker, repo market-data, access push), phir jo clone command woh tool de wahi chalao.
  (Routine ka prompt sirf main chat badle.)
- 29 Dec theek kiya: DAILY_DONE me galat 2026-12-30 tha (aadhi raat ke baad wali run ne likha) -> 30 Dec ke teeno daily run skip hote; ab 'adhoora' + guard sirf poore data par likhta hai.
  Yahoo ne 29 Dec ka index/50-share din nahi diya -> fetch.py ab apne 5-min data se bar banata hai. AAJ.md ab bhav ka asli din jaanchta hai (DHYAN banner).

## Khule (Tosif ke jawab baaki)
- 29 Dec: Tosif ne study/paper ke liye poori permission di (har baar poochna nahi). A11 faisla TOSIF_LIST me: USNIGHT band; baaki live nateeje par chalu.
- Yahoo ka roz ka din kabhi ghanton late/adhoora aata hai (29 Dec: 18:19 UTC poora, 19:00 UTC nahi). daily ab tabhi 'ho gaya' likhta hai jab Nifty + daily_all dono me aaj ka din ho.

---

# >>> 29 Dec 2026 — 'KYON FAIL HUA?' jaanch (Tosif: har study me haar wale saude bhi dekho) — study/fail_why/summary.md
- Ab HAR study ka zaroori aakhri kadam (CLAUDE.md): scripts/fail_why_lib.py check(trades) — ghatna-daur me jeet% vs baaki, mahaul tag, 5 bade ghaate kis ghatna me, placebo farq.
- Calendar study/fail_why/events_calendar.csv (49 daur 2008-2026, 2026 Bigdata.com se) + event_days.csv (budget/chunav). Nayi badi ghatna -> yahan jodo.
- Robot scripts/fail_why.py + fail_why.yml (group_retest_clean ke baad + Ravivaar): 113 saaf SUCCESS + Playbook saral roop.
- Nateeja (115 niyam): ghatna me jeet ~5 point kam (placebo ghata kar), par edge (size-group se farq) sirf 11 niyam ka kharab, 35 ka behtar = haar zyada tar bazaar ka girna.
  Momentum/trend niyam (ATH momentum, stage-2, 50>150>200) hi ghatna me sach me tootte. FII futures long kam / Nifty 5d -4% par niyam BEHTAR (dip kharid).
  Tike filter (DISC chuna, VAL+HOLD +, placebo p<0.05): skip top-20% volatility, top-20% 20din chaal, bada gap-down din, volume spike, mara volume din.
  29 Dec raat: 5 filter paper kitaabon par d06 jaanch -> RSI2 dip me har filter OOS kharab (BASE HOLD 17.4%/yr, filter 10.5-15.8, paancho -0.4) -> KOI PAPER BADLAAV NAHI. study/fail_why/paper_filter_test.md
  SABAK: ghatna ko saude ki lambai (exit tak) se jodna = jhootha nateeja (lambe saude zyada haarte, har tareekh chhoote) — budget 'pakki chetavni' placebo me utni hi nikli. Fixed 10 din khidki + placebo calendar.

# >>> 29 Dec 2026 — QURAN NUMBER LAB (hypothetical stream, Tosif ka idea)
- Kya: Quran ke numbers (seedhe aaye 1-12,19,40,309,1000.. ; kitabon ke shabd-ginti daave 365,115,88..; dhancha 114,286,29..; gune 7xN,19xN,40xN; lunar 354/309/235)
  ko har NSE share, size group, sector, Nifty/Sensex/BankNifty, US/Japan/Korea/duniya index + gold/silver par jaancha: mod ke beech fasla (din/hafte), chaal ka %, retracement, streak, MA lambai, tareekh/Hijri tareekh.
- Luck control: har number ki jagah usi size ka placebo number (1000x) + RAND1-6 / RANDX11-37 (random aur random-gune set) = tukka-dar. Daur DISC/VAL/HOLD.
- Code study/quran_numbers/qn_lab.py, sources + tareeke study/quran_numbers/NUMBERS.md, robot .github/workflows/quran_numbers.yml, nateeja study/quran_numbers/results/summary.md.
- Purani jaanch (f13 7/19/40 chakra, f14 abjad, f18 Quran shabd->tareekh, f19 lags, f78 number lab) sab FAIL thi.

# >>> 29 Dec 2026 — IPO + chhote nivesh ke mauke (share-market channel thread)
- Tosif: roz "aaj kya hai" me khule IPO ka apply/skip (kyon) + SGB jaise sarkari/khaas mauke bhi.
- NAYA robot: scripts/ipo_verdict.py (ipo.yml me; nayi run 2:30 PM IST) -> data/ipo/today.md: har khule IPO ki taaza NSE boli + r518 ishara, aane wale buyback.
- r518 (717 mainboard IPO 2010-26): aakhri din QIB >=50x -> 87-100% baar listing munafa; QIB <5x -> sikka uchhal. Din-2 ka QIB bekaar (aakhri din chadhta).
- Checklist: study/ipo_schemes_checklist.md (IPO 10 sawal + schemes table). Claude Doc "IPO aur sarkari nivesh mauke" bhi.
- 29 Dec faisla: Oswal Cables, Transline -> SKIP jab tak aakhri din QIB >=20x na ho; Shriram Food -> sirf listing (QIB >=50x ho to 1 lot); Conceptia SME -> skip.

# 17 Dec 2026 — research stream (notebook notes/h-research)

17 Dec 2026 handoff (research chat — Tosif ki narazgi ke baad DISHA BADLI). Pehle n00-hub, research/r00-plan (method_v2_datascience_17dec, rule_pass_keep_flex_17dec, rule_main_job_groups_17dec) aur repo study/experts/todo.md (CHAMPION / INDICATOR LAB / GROUP RETEST sections) padho.

TOSIF KI SHARTEIN (17 Dec):
- Roz ke update messages BAND; sirf jab wo maange, ya kuch bada/zaroori ho. (Research + Source-study tasks ke prompt badal diye: summary d10-research-today.last_run_summary / last_source_summary me.)
- Mera MAIN kaam = khud naye trend/niyam dhoondhna (data scientist / analyst ki tarah, challenge); YouTube/books sirf sahayak.
- Koi PASS kabhi delete nahi; shak ho to 'sandeh-jaanch' (parameter aage-peeche jaise 170..230, timeframe, group, holdout).
- Har niyam: Nifty, Sensex, top-50, large/mid/small, har sector/category AUR har ek share par alag. Ek share/group par chale to bhi kaam ka. Success list + fail list alag.
- Investment + baad me F&O/intraday bhi (jeetne wale 5% me jaana) — par pehle saabit.
- Jawab chhote, simple Hindi.

KAMI JO PAKDI: ~6,000 niyam sirf pooled (sab share ek saath)/Nifty/BankNifty par jaanche the; ~3,600 data-kami se jaanche hi nahi. 1,500 jaanchon me ~75 tukke se PASS lagte = multiple testing. Momentum paper book 3 Nov se nakad (month-end run chhoota) -> scripts/mom_paper.py FIX.

ROBOTS BANAYE (sab chalu, push ho gaye):
1. study/champion/champion_v1.py + champion.yml (Shanivaar): portfolio walk-forward 2008-26 CAGR 16.0%/DD -25% vs Sensex 9.2%/-49%; LOCKED holdout 2024H2-aaj -6.5% vs +4.1% (abhi FAIL). EW universe 25.8% vs Sensex 15% = survivorship ~10%/saal hawa.
2. study/indicator_lab/lab.py + indicator_lab.yml (Jumme raat, 5 family x 1D/1W): 8 MA types, oscillators, bands, trend ind., Heikin-Ashi, Renko; groups; disc/val/holdout; plateau; per-share favourite MA. Pehli jaanch: Healthcare/Auto chhote breakout kharid = har daur ghaata (avoid).
3. scripts/group_retest.py + group_retest.yml (roz 2:13 AM, 200 niyam/run): 487 STOCKS niyam har group + har share, placebo ke saath -> study/group_retest/summary.md (SUCCESS/FAIL).
Aaj ke tests: r314 USFADE 50DMA (UNCLEAR, forward), r315 FII-divergence mahina (UNCLEAR-achha, forward Jan/Mar 2027), r316 nayi listing FAIL. Engine me USFADE note par S&P 50DMA tag.

AGLA KAAM: group_retest/indicator_lab/champion ke nateeje padhna -> SUCCESS wale holdout + paper tak; champion v2 (survivorship-free index data, quality, tax); indicator lab v2 intraday timeframes (Angel API pending = sabse bada data gap); group_retest v2 (idea_factory 1,213 + rNNN niyam); khud naye niyam (data-mining) har run.

---

# >>> HANDOFF 15 Dec 2026 (share / 'aaj kya hai' chat) — notebook notes/h-share-1215 bhi
- Holdings: AJANTPHARM 10 SL GTT 3240 par 9 Dec BIKA (-Rs817). Baaki: NAVINFLUOR 1, SHYAMMETL 8, SANSERA 2, WELCORP 13, KARURVYSYA 40, GCSL 40, MAHABANK 70. Cash ~Rs24k (Tosif). Asli P&L 9 Dec: +Rs8.7k (~5.7%); sujhav-matra par +6.5k (6.6%) — zyada matra (WELCORP/GCSL) is baar faydemand.
- GTT (9 Dec screenshot): KARURVYSYA purana OCO REJECTED (RMS circuit: limit 313 < band 317.45) -> salaah naya OCO SL 330/326, T 500/495 — Tosif ne lagaya ya nahi, poochna. MAHABANK SL 95/95->95/94, SANSERA 4900/4900->4900/4850 salaah; MAHABANK BUY 70@91 cancel salaah. NIYAM: limit trigger se sirf 1-2% neeche.
- Tosif niyam 9 Dec: bina asli edge ke kharid sujhav NAHI; 'aaj kuch nahi, cash rakho' sahi jawab.
- Paper review 9 Dec: koi strategy 2:1 nahi; Tosif: '1.6 wala ya usse best follow karo', 6 haarne wale paper band OK -> TOSIF_LIST A11 + todo.md (9 Dec raat ke r196-r213) — lagu hua ya nahi check.
- Gold: d11 — pehli kist (~Rs8k GOLDBEES) sirf jab $3,700-3,650 wapasi YA hafta-close >$3,800 + dollar hafta neeche.
- Tickertape 14 Dec export (1,656 share) -> data/tt_flags.csv (quality 432; raw repo me nahi). GCSL, WELCORP: promoter 3M -1%+ (sirf jaankari). Tosif: har mahine 14 ko export; agli baar % Buy Reco, % Upside, RSI column jodne.
- Pending Tosif: Screener.in free account + Nifty-50 Excel export (10 saal fundamentals, ~400 ruke niyam). Fyers = Tosif ka faisla.
- Pending Claude: zenodo_options.yml (27 Nov fail) raat ko theek; YouTube 9 channel 14 Dec fail -> agli run dekho; laptop pending sirf 1 (7_LSEcoX8PA).

# >>> HANDOFF 15 Dec 2026 (share study chat + dost-Claude)
- Holdings (maa ka Angel): NAVINFLUOR 1@8730.62 st9500; SHYAMMETL 8@1252.96 st1165; SANSERA 2@4277.04 st4400; WELCORP 13@2182.62 st2090 tgt2434; AJANTPHARM 10@3321.67 st3240 tgt3590; MAHABANK 70@95.23 st89 tgt113.
- 14/15 Dec salaah: KARURVYSYA 40 BECHO (11 Dec close 326.65 < stop 336); GCSL 40 BECHO (28 Nov plan, ~+9%). User ne abhi tak nahi bataya ki beche ya nahi -> poochho, bhav lo, paper/my_holdings.csv + my_sold.csv update karo.
- Pending GTT: MCX BUY 10@3185; MAHABANK BUY ?@95. Nayi khareed: koi 2+ signal nahi (cash rakho).
- DATA GALTI 14 Dec: daily.yml cron GitHub par ~17 ghante late; 11 Dec ki adhoori daily row bani -> decision.md ne KARUR stop miss kiya. fetch.py me guard (15:45 IST se pehle aaj ki row nahi). Live bhav ke liye intraday.yml dispatch karo aur data/intraday/*_5m.csv ka close (5th column) lo. Baaki: purani adhoori rows theek karna, decision.py stop ko 5m close se cross-check (todo.md).
- Dost-Claude: Dost_8Dec.zip diya (P21d Nifty100 part4, P26 insider DOBARA — Tickertape connector jodkar, 30 pending packets). rules_all.csv 3,704 rules; fundamentals_nifty100.csv 76 companies. Agla: P26 data aane par insider-cluster event study; WCS forward test; deals dedupe; top rules backtest.
- Naya (14 Dec): Tosif Angel research + Moneycontrol technical picks bhejega — har source alag study (open/closed calls, loss %, chhota-munafa exit), hamare passed rules se match; dono sahmat hon tabhi.
- Khule sawal: purane GTT cancel, gold faisla, Fyers API (TOSIF_LIST A10).

> 28 Nov 2026: "कंप्यूटर रोबोट बनाना" chat ka handoff -> study/ai/h-computer-robot.md (CLAUDE.md captain niyam bhi padho)

# >>> HANDOFF 25 Nov 2026 (पाँचवाँ chat)
- पूरी स्थिति notebook notes/n42 के सबसे ऊपर 'HANDOFF 25 Nov' में (holdings 7, HFCL बिका 19 Nov @193, pending GTT MCX/MAHABANK, stop GTT भाव, खुले सवाल).
- नई files: paper/my_sold.csv (बिके असली सौदे), scripts/tt_flags.py → data/tt_flags.csv (Tickertape हाँ/ना, export बाकी).
- Video links: study/experts/user_links.txt → Gemini reader (ai_manager.yml) → study/experts/gemini/<id>.md, rules_ai.csv, test_queue.csv.

# >>> 22 Nov 2026 रात: AI MANAGER (Claude = manager, free helpers) <<<
Secrets GEMINI_API_KEY + GROQ_API_KEY (Tosif ne 22 Nov daale). scripts/ai_client.py (fallback models, retry, quota-stop), workflow ai_manager.yml (4x/din + push par):
- gemini_reader.py: YouTube video Gemini khud dekhta (fileData URL, ~15s/video, 25/run) + study/experts/books/*.txt (3 chunk/run) -> study/experts/gemini/*.md,
  rules_ai.csv, test_queue.csv (naye testable niyam -> Claude ke study run Python se test karein). Tosif ke links -> study/experts/user_links.txt.
- groq_news.py: data/news/<din>.csv headlines -> data/news/sorted.md + sorted_<din>.csv (Groq sirf chhantai; badi shak wali 5 Gemini+Google se jaanch).
- scoreboard.py (Shanivaar): paper journals se kaun sa niyam sach me kama raha -> data/scoreboard.md (22 Nov: IDX_USFADE live 14 saude 57% jeet, jeet/haar 2.4 = PASS).
Double check sirf formula/asli-paisa ideas ya AI asahmati par (ai_review.py pehle se). Groq facts me galat ho sakta (Nifty ko BSE bataya).

# >>> HANDOFF 18 Nov 2026 (subah) — naya chat yahan se shuru kare <<<
Holdings (Angel, maa ka account): WELCORP 13 @2182.62 (stop 1991; 7 @2370, 6 @2434), SHYAMMETL 8 @1252.96 (stop 1161), SANSERA 2 @4277.04 (stop 4156),
NAVINFLUOR 1 @8730.62 (stop 8414), KARURVYSYA 40 @379.89 (stop 350, target 420), HFCL 40 @205.49 (17 Nov close 188.19 < stop 189 -> 18 Nov 2:15-3:25 BECHNA),
GCSL 40 @828.57 (stop 757), AJANTPHARM 10 @3321.67 (stop 3200, target 3590); GTT BUY MCX 10 @3185. Laga ~Rs1.45 lakh. Sab stop CLOSE par.
18 Nov salaah: HFCL bech; MAHABANK 100 @96.5 (stop 82, saste share niyam) optional; HERO 3 @5280 sirf agar 5262 upar.
DDPI 17 Nov successful par Angel web abhi 'Non-POA' bol raha tha -> logout/login ya agle din; phir OCO GTT (table n42 17 Nov).
Robot galtiyan (meri) theek: 16 Nov engine ne log files ko share samjha; 17 Nov holdings note mein comma -> decision fail. NIYAM: paper/my_holdings.csv ke note mein COMMA kabhi nahi; data/ top-level mein 'date,' se shuru hone wali non-OHLC csv nahi (engine filter ab ',open'+',close' maangta).
Naye robots (daily.yml): rare_setup.py (A+ + futures seekhne ki kitaab), shock_watch.py (f86 AVOID + halchal), andaza.py (f87 mila-jula andaza + live calibration), penny_watch.py (f88 saste share).
Findings f85-f88 notebook mein. User OK: paper mein jo sahi lage bina poochhe daalo. Baaki OK: (c) Tickertape haan/na flags, (d) per-trade rakam (user ~Rs30k lagata, robot Rs15k maanta) — DONO poochne baaki.
Agla kaam: base-breakout + IPO-base paper strategy; GAPFADE hatana socho; 2-3 hafte baad intraday/futures paper ka nateeja.
User: Kuwait mein NRI, apna account nahi (maa ka Angel). Sujhav diye: gift route, apna NRO non-PIS + NRI demat, Zerodha (delivery Rs0) — faisla user ka.
Briefing format (user ki memory): khabar kram — duniya (sabse detail), world economy, India, Rajasthan, Banswara, Kuwait, Gulf, phir bazaar asar; jawab detail mein, kai options ke saath.

# HANDOFF — naye chat ke liye (Tosif ki share market study) — 12 Nov 2026

Saari yaad do jagah hai:
1. Notebook artifact https://claude.ai/artifact/NKBKAFTm7WeJ4Ugi7D5fuV (ArtifactData collections: `notes`, `daily_strategy`, `findings`).
   Pehle padho: `notes/n42` (sthiti + khule kaam), `daily_strategy/d04-master` (saare niyam), `d07-checklist`, findings f44-f84.
2. Yeh repo `tosif28mohammed-maker/market-data` (PUBLIC; gh REST use karo, GraphQL band). Branches: main, universe500 (1,500+ shares 2002-26, u1000/u2000),
   intraday_hist (5m/15m/1h history), nse_hist (delivery 2008-26, F&O OI 2010-26).

## Roz ki briefing ("aaj kya hai") — in files se, isi kram mein
| File | Kya |
|---|---|
| data/decision.md | holdings ka faisla + khareed list (score, limit, stop, target, matra) |
| data/why.md | har khareed/holding ka KYUN (200/20 DMA, RS, fundamentals, khabar) + value list |
| data/checklist.md | calendar, mode (tezi/giravat), timeframes, iron condor ka din, dividend/bonus |
| data/value.md | sasta + achha + trend (uptrend = khareed layak; downtrend = ignore) |
| data/news/latest.md, data/themes.md, data/themes/institutions.md | khabar, themes, badi sansthayein, value chain |
| data/movers/latest.md | kal ke top gainers/losers + sabak |
| paper/intra_today.md, paper/intra_report.md, paper/intra_journal.csv | intraday paper robot |
| paper/summary_live.csv, paper/div_state.json | purani paper kitaab, dividend paper |
| paper/my_holdings.csv, paper/my_orders.csv | user ki ASLI holdings/GTT (screenshot se update karo) |
| data/ideas.md, data/ideas_queue.md | Idea Factory ke nateeje, baaki sawaal |
Briefing format (user ne tay kiya): 1) bazaar + business/duniya ki khabar, 2) aaj kya kharidna aur KYUN (entry samay 2:15-3:25 PM IST, limit, stop, target, matra),
3) kya bechna aur kyun, 4) movers se sabak, 5) themes/value list, 6) paper trading + robots theek ya nahi. Chhota, Hindi/Hinglish.

## Robots (.github/workflows) — sab muft, apne aap
- daily.yml (5 PM IST): data, corp_actions (dividend/bonus/board meetings), paper engine, tips_tracker, div_paper, tf_scan, deliv_daily, movers_review,
  daily_checklist, decision, value_list, why_card.
- news.yml (subah): fetch_news + themes.py. intraday (5-min data). intra_paper.yml (9:00 aur 12:20 IST): intraday paper trading.
- ideas.yml (Shanivaar): idea_factory (150 naye jod + ledger) + seasonal_table. global, scan, ipo.
- Manual: world.yml, sideways.yml, mausam.yml, streak.yml, events.yml, tf.yml, corp.yml.
- Robot fail ho to `gh api repos/.../actions/runs` se dekho; data/*.csv mein non-OHLC file engine ko todti thi (theek kiya 9 Nov).

## Pakke nateeje (findings) — ek nazar
PASS / kaam ke: momentum 12-1 (f72, f77 Clenow: share + bazaar 200 DMA upar), tezi mode (f62/f71: Nifty +2% din ya 10 din +5%), giravat mein dip (f41/f56),
dividend se pehle chadhaai (f64, paper DIV_RUNUP), bonus/split run-up (f71), Nifty+sona 50/50 aur 10-mahine SMA (f72), kam delivery par chadhaai = bacho (f72),
kamzor industry = bacho (f73), value chain auto/power (f74), Nifty weekly iron condor/bull put expiry se 1 din pehle VIX 14-22 (f75),
Shishir kamzor / Hemant mazboot (f79), apna-mahina neeche 10% = bacho (f81), mahine ka pehla hafta (f82, mid/small), base breakout 30 din (f83, dekhne layak),
Sensex ROC18 -10..+10 = lambi khareed zone (f84), IPO base breakout (f84, bias ke saath), bade jhatke ke 5 din baad khareed (f80).
FAIL: Benner India, streaks (f70), apni khabar ke peeche bhaagna (f71), OI buildup/PCR, low-vol India, share options/iron condor (f75), scalping (f76),
ORB/Open=Low (f53), number/tareekh/k-din dohraav (f78), mausam data (f80), ritu->ritu jod (f81), shuruaat ka din (f82), VCP, 21 EMA trailing (f84),
Minervini/Darvas/Turtle/52w-high (f77), option khareedna.
Idea Factory: 463 idea jaanche, asli PASS 1.

## User ke niyam
Hindi/Hinglish, chhota. Koi scheduled task apne aap nahi. Jab pooche tabhi poora jawab. Liquidity D kabhi nahi (A >= 5 cr roz, B 1-5, C 0.25-1; study/liquidity.py).
Har study: poora itihaas, daur-war, 2008/COVID hata kar, placebo, look-ahead nahi, kharcha ghata kar. Khareed 2:15-3:25 PM IST. Paper/asli niyam user OK ke bina mat badlo.
Nayi seekh d04-master + findings mein. Password/PIN/TOTP/API key kabhi chat mein nahi; Claude order nahi lagata. Tips par raay do, sirf kaam ke paper/tips.csv mein.
Paid data (Tickertape) repo mein mat daalo (repo public).

## Holdings 16 Nov (screenshot): MINDACORP 10 BIK GAYA ~735 (13 Nov). KARURVYSYA 40 @379 BHARA (13 Nov; stop 350, target 420). HERO nahi bhara.
HFCL avg 205.49. GCSL 40 @827 (16 Nov; stop 757 close, 20 din). Laga Rs1,45,358; steel+pharma ~49%.
NAVINFLUOR 1 @8730.62 (stop 8414), SHYAMMETL 8 @1252.96 (stop 1161), SANSERA 2 @4277.04 (stop 4156),
WELCORP 13 @2182.62 (stop 1991, 2370 par 7 bech, aur nahi jodna), AJANTPHARM 10 @3321.67 (stop 3200, target 3590), HFCL 40 @205 (naya 13 Nov; stop 189 close, target ~230, 20 din). GTT BUY MCX 10 @3185.
Laga ~Rs 1.03 lakh; steel+pharma ~69%.

## f88 (15 Nov): SASTE SHARE (bhaav <100) — study/penny_hist.py + robot scripts/penny_watch.py
Itihaas 2003-26 (12 mahine, bazaar se): <Rs20 ausat +14% par MEDIAN -13%, sirf 41% jeete = lottery (+survivor bias, asli aur bura).
Har bhaav-band mein UPTREND (200 DMA upar + 52w high ke 10% andar) kaafi behtar: <20 +27 (median ~0), 20-50 +11, 50-100 +7.
'Bahut gira' (high se 50%+ neeche) 20-500 band mein -7..-13 = door raho. Nov23-ab saste kamzor (<20 sab -7.8).
Robot (daily.yml): A/B <Rs100 ko fundamentals (quality, ghaata, karz, bikri/munafa, ROE, cash, promoter, PE) + trend + AVOID + andaza se
ACHHA SASTA / NAZAR MEIN / DOOR RAHO; kaam + MD/chairman Yahoo se (30 din cache) -> data/penny.md, penny.csv, penny_profiles.json.
Niyam: sirf ACHHA SASTA, chhota paisa (portfolio max ~5%), stop -15% close, 6-12 mahine. 13 Nov: MAHABANK, ALGOQUANT, ROTO.

## f87 (15 Nov): MILA-JULA ANDAZA (study/combo_model.py, results/combo_model.md)
20 ishaare (chaal, 12-1 momentum, DMA, 52w, volume, volatility, f86 jhatke, industry) -> gradient boosting, walk-forward 2008-26.
Top 10% andaza: 20 din bazaar se +0.30% net (t 3.8), ex-crisis +0.46, 2013-20 +0.53, 2021-26 +0.48, Nov23 +0.75; 2003-12 ~0. Placebo -0.4.
AKELA 12-1 momentum lagbhag utna hi (ex-crisis +0.63) -> milaane ka fayda chhota, khaaskar kamzor share pehchanne mein (bottom -1.2 vs -0.7).
Calibration: andaza 45-55% ke beech hi rehta; '60%' kaha to 52% hua (zyada bharosa mat karo). 'Bahut gira hai to wapas aayega' = ULTA (52w high ke paas behtar).
Bazaar model: andaza >=60% -> Nifty 20 din +1.3% (66% upar) vs <45% -> +0.2%. Macro akele: S&P 20 din bahut chadha -> Nifty aage kamzor (har daur);
US VIX ooncha (dar) -> Nifty aage behtar; US yield tez chadha -> kamzor; sona/crude ka asar daur ke hisaab se badalta (2021-26: sona/crude gira = Nifty +).
Robot scripts/andaza.py (daily.yml) -> data/andaza.md, andaza_today.csv, andaza_log.csv (LIVE calibration 20 din baad). Briefing mein holdings + sujhav ka andaza dikhao.

## f86 (15 Nov): top gainers/losers ke BAAD (study/movers_after.py, 2003-26)
Kal ke +10% vol-3x gainer ka peechha = FAIL (200 DMA neeche wala 60 din mein bazaar se -4%, har daur); breakaway (52w high, uptrend) = ~0.
-10% vol-3x giravat = 60 din bazaar se -3.4% (uptrend wala -4.1%) -> dip mat kharido, holding ho to bechne par socho. Mahine ke gire 20 aage bhi -2.7%/60d.
Robot scripts/shock_watch.py (daily.yml) -> data/shock_watch.md + data/shock_avoid.csv (60 din AVOID, holdings alert, mahine ke top/bottom, live paper jaanch).
Briefing mein: holdings alert + naye share AVOID list mein to mat suggest karo. decision.py -2 score: user ne MANA kiya (15 Nov) — sirf dikhana.
HALCHAL alert (user 15 Nov: disha nahi par 'kuch bada hoga' bhi kaam ka): shock_watch.py -> data/shock_watch.md + data/halchal_log.csv (live 5 din jaanch). 'Halchal -> disha' badi study ideas_queue mein, AI-robot/API credit milne par pehli.

## User 15 Nov: PAPER mein jo sahi lage bina poochhe daalo (asli paisa/asli niyam = OK zaroori)
Lakshya: 1-2 mahine paper se seekh kar intraday/futures mein roz guide karna. Naya paper:
- WEEKLY_IC + WEEKLY_IC_NS (paper/engine.py): expiry se pehle din close, VIX 14-22, +-1 sigma, 2% wings; ek stop 2x credit, ek bina stop. Replay Sep-Nov 6 sauda: -16.7k / -9.2k (tezi bazaar, chhota sample).
- Seekhne wali futures kitaab (scripts/rare_setup.py -> paper/fut_learn_journal.csv): decision/tezi list ke F&O A shares, 1 lot, stop -8%, target +12%, 20 din, max 4 khule, roz 1. Pehla: DIVISLAB 100 @11442 (13 Nov).
- Intraday discipline niyam D1-D5 (scripts/intra_paper.py, report mein tulna). 59 din replay (f85): D2 R:R>=1.5 = same paisa, 35% kam trade (halka pass); D3 breakeven stop = FAIL (-3.4k); D4 Nifty disha = neutral; D1/D5 lage hi nahi; sab ek saath = bura. Base niyam nahi badle.

## Faisla 13 Nov: intraday/futures ROZ nahi
SEBI FY25: 91% F&O traders ghaate mein; futures intraday se zyada khatarnaak (leverage). Roz ka kaam = share khareed (decision.md).
Sirf kabhi-kabhar BADA MAUKA (A+): scripts/rare_setup.py (daily.yml) -> data/rare_setup.md + paper/rare_fut_journal.csv (futures PAPER,
asli NSE lot size data/fo_lots.csv, cash se tulna). Shart: score>=6, 3+ family, A + F&O, koi warning nahi, nateeje door, Nifty 200 DMA upar + tezi/ghabrahat mode,
R:R>=1.5; discipline: 1 khula, mahine 2, 2 haar -> 10 din band. Briefing mein batao; mauka aaye to khabar jaancho. Asli paisa sirf user OK + 2-3 mahine paper ke baad.
Intraday paper robot study ke liye chalta rahega (experts ke discipline niyam + leverage study = agla kaam, user OK).

## Khule kaam (12 Nov)
- User OK baaki: (a) paper mein purana iron condor niyam hata kar weekly (f75) daalna; (b) base-breakout + IPO-base ko paper strategy banana;
  (c) "kam delivery -1" paper mein; (d) Tickertape se sirf haan/na flags repo mein ya nahi; (e) har share mein kitni rakam (robot Rs 15k maanta, user Rs 28-33k lagata).
- 16 Nov (Som) 3:15 PM IST: Nifty iron condor ka din agar VIX 14-22. 21 Nov: purani chat mein API-credit reminder aayega (faisla: abhi paisa nahi).
- 30 Nov: MOM_MONTHLY rebalance list + Nifty ETF 10-mahine niyam. ~4 Dec: tezi basket review.
- Telegram secrets, DDPI, Angel AG8004 email — user ki taraf se baaki. Mutual fund study alag chat mein.
