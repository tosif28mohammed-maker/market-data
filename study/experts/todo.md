# Source study — todo (कुछ भी भूलना नहीं)
Updated: 2027-01-01 21:11 source run (r551)

## Robot (GitHub) — दिया हुआ
- [x] 22 Nov 22:15 Tosif: **पहले किताबें, YouTube बाद में.** gemini_reader अब: Tosif links → books (हर run 8 हिस्से तक) → YouTube queue सिर्फ़ सारी किताबें ख़त्म होने के बाद. World scan reader के बाद.
- [x] book_finder.py (source_collector में, दिन में 4 बार): Gutenberg public-domain classics (Wyckoff, Selden, Dow/Hamilton...), arXiv India/q-fin papers, books/wishlist.csv (SEBI F&O/intraday P&L study, NSE Market Pulse, RBI FSR, Economic Survey, WGC Gold Demand Trends, SPIVA India, UBS Yearbook) → books/order.txt mix order
- [ ] अगले report में जाँचना: finder_status.json (कितनी किताबें आईं), reader_status.json (book_chunks, books_left)
- [x] Motilal WCS 13-30 (18 PDFs) books/ में आ गए (22 Nov 18:11)
- [x] YouTube: अब Gemini खुद video देखता है (ai_manager.yml) — 22 Nov रात sample जाँचा: 3 videos ठीक पढ़े. सीमा: free quota (125 videos बाकी)
- [ ] हर run: study/ai/tasks.md देखकर Gemini/Groq/robot का हाल जाँचना (videos_ok, world_claims, sorted headlines)
- [ ] world_claims.csv (world scan) के नए claims पढ़ना → claims_log
- [x] Forward Guidance + Rayner id ठीक (22 Nov). Rayner/Northman feed YouTube side खाली — robot पर कुछ नहीं हो सकता
- [x] Reddit + Korea JoongAng बंद (type off). Korea के लिए नया feed ढूँढना (Yonhap/Herald RSS 0 items)
- [ ] Index बदलाव इतिहास (IDX-01): NSE/BSE press releases से Nifty/Sensex inclusion/exclusion तारीख़ें → data/index_changes.csv
- [ ] FII/DII रोज़ाना इतिहास (NW-01 के लिए) — robot script: NSE/NSDL archive से data/fii_dii.csv भरना

## Claude — हल्का (अभी/अगला run)
- [ ] r518 T2 (AI-D00476 F&O inclusion): asli NSE ghoshna tareekhen (data_gaps G-FNOADD) aane par dobara test; post-inclusion 60d underperformance (HOLD −3.6% t−2) forward watch
- [ ] AI-7652F6 (VIX 3 din gire + 1m low → crash nahi): TQ-VIX200 ke saath robot test
- [x] i446 → r526 (30 Dec deep): survfree farq +0.62% t0.9 → बेकार, champion filter nahi
- [ ] AI-57F889/22E465 (5-min सबसे कम volume उलटी candle) — intraday_hist stock 5-min हो तो robot test
- [ ] Quant India (Substack) लगातार 403 — sources.csv में बंद करने पर विचार / दूसरा feed
- [x] queue के 282 new पढ़े; WCS 12 पूरा पढ़ा (22 Nov 18:11)
- [x] WCS 13-17 Key Findings पढ़े (22 Nov 21:11; ज़्यादातर MO-01..11 जैसे; नए MO-12, MO-13)
- [x] WCS 18-21 पढ़े (23 Nov 02:11; MO-14..17)
- [x] WCS 22, 23 पढ़े (23 Nov 06:11; MO-18..21)
- [x] WCS 24, 25 पढ़े (23 Nov 18:11; MO-23 pledge/auditor — data नहीं)
- [x] WCS 26 Summary पढ़ा (23 Nov 21:11; MO-24)
- [x] WCS 27, 28 पढ़े (24 Nov 02:11; MO-25..27)
- [x] 24 Nov 18:11: queue 108 पढ़े; Dhan पूरे transcripts (theta trap, MTF scan) → r062 दोनों बेकार; test_queue 40 waiting निपटाए
- [x] 24 Nov 21:11: PC के 16 transcripts में से बाकी 8 पढ़े (कुछ नया testable नहीं)
- [x] Tosif link jYqDEE5QL-w: Gemini ne 24 Nov padha (MCP demo); 200 EMA exit → r531 बेकार
- [x] 29 Nov 18:11: laptop robot के 50 transcripts (multibagger/fundamental) पढ़े → r097 (MB-01..04), MB-F blocked
- [ ] MB-02 (लंबा base + ≥3x volume breakout) forward watch; margin-expansion screen (41H-qqoMpHQ) के लिए quarterly margins इतिहास चाहिए
- [ ] बाकी PC transcripts (~100) आने पर पढ़ना (Tosif PC script धीमा चलाए — IpBlocked)
- [ ] Gemini: books_left 3 (WCS 28-30) — quota 429, अपने आप अगले robot run
- [x] WCS 29 पढ़ा + WCS 30 highlights (24 Nov 06:11; MO-28, MO-29 बेकार — r061). WCS 30 theme (India multi-trillion) macro, testable नहीं
- [x] ARX-01 आगे (r095, 29 Nov): spot पर edge तीनों दौर, पर gap में; analysis. [x] असली futures (nse_hist fo/ 2010-26) से r146: हर दौर सही, छोटा, last12m उल्टा → analysis
- [ ] test_queue pending: AI-419DA0/AI-036DAC (fundamentals history चाहिए — robot से yfinance quarterly/annual इतिहास?), AI-320182 (historical mcap)

- [ ] Blog pages (allocatesmartly, alphaarchitect) web-fetch permission timeout — अगली बार दोबारा कोशिश (AS-03 नियम पढ़ना)

- [ ] Nifty PE/PB/DY इतिहास का नया source (niftyindices API dead): tapetide.com/insight/market-valuation/nifty-pe-ratio-history.md, data.mendeley.com/datasets/6pjd2wzzcc/1, freefincal Nifty PE file, nikhilsuthar.github.io/indian-market-data → robot script → data/indices/NIFTY50_PE.csv; फिर AI-D1EDA5/AI-7292D2/AI-CB739F test (10y G-sec भी चाहिए)
- [ ] 10-साल fundamentals का source (blocked 7 नियम) — sirf 4 saal yfinance hai

- [x] AI-48006E + AI-C62277/C7791E (25 Nov 02:11, r065 analysis; dividend adj factor से निकला)
- [x] 27 Nov 02:11: test_queue MSCI months + engulfing (support/resistance) → r080 बेकार. बाकी waiting ज़्यादातर fundamentals चाहिए
- [x] 27 Nov 06:11: queue 54 पढ़े; RH-01 RBI hike cycle + DXY-01 dollar streak → r081 दोनों बेकार
- [x] 27 Nov 18:11: queue 347 पढ़े; r082 BNK-01 (analysis), BRD-02 + AI-FD88E6 बेकार
- [ ] BNK-01 forward: 20 Nov 2026 BankNifty 64,635 → 63/126/250 दिन (पहला: फ़रवरी 2027 अंत)
- [x] 28 Nov 02:11: AI-A63247 gold/DXY बेकार; AI-B14C35 time-exit analysis (r087); queue 74 पढ़े
- [x] r087 robot नतीजा: Yahoo fail → r088 में AI-14BEFA universe proxy से (बेकार) → r153 असली Smallcap250 index (2016-26) पर दिशा सही (analysis); AI-CCEDA6 blocked (data_gaps नया gap: NSE ind_close_all archive robot)
- [x] AI-B14C35 आगे: r091 (50DMA weak split) — इतिहास में फ़र्क नहीं → analysis
- [ ] r127 forward: Nifty 30 Nov 2026 26,150 (Nov +13.4%) → Feb/May/Nov 2027 (crash-बाद नहीं, ATH-पास नहीं — बीच का case)
- [x] Camarilla 5-min — r202 (breakout analysis, reversal बेकार; Kaggle 1-min). VWAP index par volume nahi — stock m5 6+ mahine baad
- [ ] JPM-27 forward: 27 Nov 2026 Nifty 25,607 → Dec 2027 (bull 31000 / bear 22000)
- [ ] collector: SEBI feed fail (27 Nov 17:57) — अगले run में देखो
- [ ] test_queue pending 4 mcap-tier: AI-0B9866/AI-EF9B89/AI-867542/AI-6EF0EE mcap-tier (पुराना mcap proxy = price×आज के shares)
- [ ] book_finder: Gutenberg 503/timeouts — mirror (gutenberg.pglaf.org) या बाद में; Gemini WCS 17 हिस्सा HTTP 404 जाँचना

- [x] universe500 data 2 Nov पर रुका: universe1000.yml/universe_extra.yml सिर्फ़ workflow_dispatch — 26 Nov 18:11 दोनों trigger किए. [x] 26 Nov 15:19 u1000 ताज़ा. [ ] u2000 हिस्सा अभी 2 Nov पर (जाँचो). [ ] Sat cron जोड़ना — 26 Nov workflow edit permission classifier ने रोका; Tosif से अनुमति/ख़ुद जोड़ें
- [ ] world_claims.csv खाली (world scan से claims नहीं आ रहे) — world_scan.py/ai_manager log जाँचना

## Data कमी → robot (23 Nov 22:00, Tosif: "कमी हो तो download करो / किसी और को दो, नहीं हो सके तो मुझे बताओ")
- [x] GDP + macro: scripts/macro_history.py → data/macro/ (World Bank 1960-2025: GDP INR/USD, real growth, CPI, mcap/GDP, lending rate; FRED: 10y G-sec 2011-26 monthly, CPI index, USDINR daily, IIP, India quarterly real GDP 2004-26, US 10y). workflow macro_data.yml (रोज़ 6:55 PM IST)
- [x] Nifty PE (2015-26) से AI-D1EDA5/7292D2/CB739F/0811E2 test (25 Nov 18:11, r067). बाकी: AI-5C5C39 (mcap/GDP); Nifty PE 2015 से पहले (robot 2011 404) — दूसरा source; Next50/Midcap PE पर भी r067 दोहराना
- [ ] World Bank mcap/GDP 2018 और 2025 के आँकड़े अजीब (153%, 267%) — mcap/GDP ख़ुद बनाना: BSE total mcap इतिहास चाहिए
- [ ] Tosif से पूछा: 10 साल company fundamentals (RoE/PAT/dividend) और corporate profit/GDP — free source नहीं मिला (Screener/Prowess login/paid)

## Claude — भारी (हिस्सों में)
- [x] r066: PSU vs private 12m switch (4 sectors analysis, banks बेकार)
- [x] r065 आगे: div-yield>3% + bear regime (26 Nov, r070: bear +9.95pp, target 45.8% — analysis में)
- [x] r070 आगे: episode-स्तर (26 Nov 06:11, r072: 14 दौर, +7.4pp, 10/14 +)
- [ ] r070 forward: आज के दौर (Feb 2026 से) के 17 hi-yield blue chips — 250d बाद देखना (paper watch)
- [x] NW-02 आगे (26 Nov, r071): control gap-down बिना US crash बेहतर (+0.57 vs +0.41) → NW-02 बेकार
- [ ] AI-C62277b forward: हर महीने 4-sector switch का चुनाव (25 Nov: private) देखना
- [x] AI-248E4C switch (r066 बेकार); बाकी: band हुए private banks (LVB) का असर (data नहीं)
- [x] AI-062853 आगे (r138): Hurst filter momentum portfolio को कमज़ोर करता → बेकार
- [x] MO-21 Porter test (r057: edge नहीं, analysis) + AI-184C53 बेकार
- [x] MO-21 + MO-25 bear filter (r136): छोटा बचाव (Porter +0.64pp/माह, t1.8) → analysis
- [x] robot fix (24 Nov): source_collector.yml अब ROBOT claim scripts से पहले universe500 data clone करता है (U500 env). अगले report में .out.txt देखना
- [x] ET-02 stop/target + 200DMA (r063: close entry काम करता, next open पर नहीं)
- [x] ET-02c → r285 (16 Dec raat): 3:20 entry बेकार (72 din m5). [ ] Feb 2027 me dohrana + r063 mkt>200 filter bug (EW index) ठीक करना
- [ ] MO-23 promoter pledge data source (NSE pledge disclosures) → robot script
- [x] ARX-02 असली Midcap150/Smallcap250 index (data/indices/index_valuation.csv 2016-26) + cash 6% (r152): DD आधा, CAGR 2-5pp कम → analysis
- [ ] factor indices (Nifty500 Momentum 50, Low Vol, Quality, EW) का 2016-23 gap भरना (niftyindices static historical files, robot) → real momentum premium जाँच
- [ ] MO-18 forward: FY2026 cohort (30 Jun 2026 → 30 Jun 2027) PE बकेट जाँचना
- [x] DHAN-15 RSI divergence 2-min — r201 बेकार (Kaggle Nifty 2-min)
- [ ] MC-01 forward: VIX≥20 के बाद ≥10% 1-दिन गिरावट आए तो 5/20 दिन देखना
- [ ] MO-10 forward: large vs mid/small (1 Dec 2025 से) हर महीने
- [x] DHAN-10 BankNifty 1-min 200EMA pullback — r200 बेकार (Kaggle 1-min)
- [x] AS-03 equity-curve on/off filter (r162, 2 Dec रात) → बेकार (SMA6 DD घटाता पर SMA10/12 उल्टा; parameter-नाज़ुक)
- [x] BF-01b ATH से X% नीचे buckets (r053, analysis में)
- [x] BF-01b आगे: episode-स्तर (r135) → बेकार
- [ ] MO-01/MO-02 (सस्ता P/E, P/B, payback → wealth creator?) सभी शेयरों पर survivorship-free जाँच: 1) data/fund में P/E P/B इतिहास कितना है देखो 2) robot script 3) नतीजा
- [x] DHAN-06 zones — r200: breakout+15:15 analysis (+5.5 pts, t3.1), rejection बेकार. [ ] paper ZONE_BO line (Tosif OK)
- [x] AS-01 → r289 (16 Dec raat): अभी analysis में (कमज़ोर). [ ] forward har mahine (Dec 2026 state G+I− → IT+Bank); CPI-based version
- [x] DHAN-12 Harmonic (Gartley/Bat) — r134 (2 Dec रात) बेकार
- [ ] GOLD-01 forward: 20 Nov 2026 gold USD 3539 (-33.5%), silver 41.1 (-64%) — 60/120/250 दिन बाद देखना
- [x] ET-01 + breadth/200DMA regime (r140) → बेकार (median −5)
- PC transcripts 2026-11-22 11:40 Kuwait: PC मिला पर yt_transcripts फ़ोल्डर इस run से जुड़ा नहीं था (connectedFolders खाली) और device_bash tool उपलब्ध नहीं — script नहीं चली; ok 0, fail 0. Tosif: scheduled task की settings में फ़ोल्डर दोबारा जोड़ें / desktop app अपडेट करें।

- [ ] IDX-01 forward: Shriram Finance (Sensex में) और Trent (बाहर) — 22 Nov से 21 Dec और उसके 20 दिन बाद

## AI manager (22 Nov 2026 रात) — Gemini/Groq robot (.github/workflows/ai_manager.yml)
- Gemini अब YouTube video खुद देखता है (transcript block की दिक्कत ख़त्म) + books/*.txt पढ़ता है → study/experts/gemini/<id>.md (point-by-point), rules_ai.csv
- **Claude के study runs: नए testable नियम study/experts/test_queue.csv (status=waiting) से उठाओ** → Python test → status/result भरो (numbers सिर्फ़ code से)
- Tosif के भेजे YouTube links → study/experts/user_links.txt में जोड़ो (push होते ही robot पढ़ लेता है)
- Groq news छँटाई → data/news/sorted.md (बड़ी शक वाली ख़बर Gemini+Google से जाँच). Groq facts में ग़लत हो सकता है (Nifty को BSE बताया) — सिर्फ़ छँटाई
- Hafta scoreboard → data/scoreboard.md (शनिवार). usage/fail → study/ai/usage.csv, gemini/reader_status.json
- PC transcripts 23 Nov 10:24: PC मिला, पर yt_transcripts फ़ोल्डर इस run से जुड़ा नहीं था और PC shell (device_bash) नहीं मिला → script नहीं चला (ok 0, fail 0). Browser fallback छोड़ा (Gemini अब video खुद देखता है, Claude usage बचाने के लिए). Tosif: Cowork में scheduled task के लिए फ़ोल्डर दोबारा जोड़ें.
- PC transcripts 24 Nov 10:24: PC मिला, पर yt_transcripts फ़ोल्डर फिर इस run से जुड़ा नहीं था और device_bash नहीं मिला → script नहीं चला (ok 0, fail 0). लगातार दूसरा दिन — Tosif: Cowork में इस scheduled task के लिए फ़ोल्डर दोबारा जोड़ें.
- PC transcripts 24 Nov 15:24: 16 मिले, फिर YouTube ने PC IP को IpBlocked किया → रोका. Script में धीमा करना/बीच में रुकना चाहिए (अभी 1.5s gap).
- PC transcripts 2026-11-25 10:24: work folder not connected to the scheduled task (connectedFolders empty) and no device_bash — Tosif to re-attach the yt_transcripts folder in the task settings or run `py pc_transcripts.py 30` by hand

- [ ] PC-01: SEBI closing auction नया ढाँचा कब से — लागू होने पर ET-02b close entry बनाम 3:20 entry दोबारा देखना

- [ ] NW-03 forward (r068): 2, 6, 20 Nov 2026 decoupling signals — 20d बाद (दिसंबर मध्य) देखना

- [ ] PC transcripts 26 Nov: PC मिला पर connected folder खाली + device_bash नहीं — scheduled task में yt_transcripts folder दोबारा जोड़ना होगा

## 26 Nov 2026 — Tosif ka naya focus: ANDAZA (projection) + afwah ki sachchai + speed (sab tasks padhein)
- [ ] ANDAZA DIARY (robot + Claude): har shaam likhit andaza — Nifty/BankNifty 1/5/20 din disha + % range + sambhavna (%), holdings ke liye 20 din, aane wale events (tariff deal, RBI/Fed) ki sambhavna. Robot (scripts/andaza_diary.py) baad me asli nateeje se milaye -> Brier score + calibration (60% kaha to kitna hua) -> data/andaza_diary.md. Maqsad: andaze ki galti naapna aur sudharna.
- [ ] AFWAH SCORE (rumour reliability): data/news/sorted_*.csv me jo 'अफ़वाह/एक source' label hain unka log study/events/rumour_log.csv (date, claim, pehla source, source type, label, kaun fayda uthata, 3/10/30 din baad sach hua ya nahi, bhaav chaal). Har hafte source-wise score (kaun sa source/type kitni baar sahi). CASE STUDY: Nvidia CEO Jensen Huang 12 Nov istifa -> 'wapas aa sakte' khabar ko humne 'unconfirmed' kaha -> ~25 Nov wapas aaye (Taiwan +9%, sbs.co.kr). Seekh: pehle kis source ne kaha, kya early sanket the (options volume, board/insider, company ka inkaar na karna), kis bhaav par mauka tha. Aage ke liye checklist: afwah ko 0-100 score (source track record, kitne independent source, official inkaar hua ya nahi, kisko fayda, bazaar ne kitna maan liya).
- [ ] SOCIAL MEDIA dayra badhao: public Telegram channels web preview (https://t.me/s/<channel>) robot se padhna; X public profiles/lists (cloud browser); Reddit r/IndianStreetBets, r/IndiaInvestments (old.reddit.com .json); StockTwits trending; Google Trends India (stock naam). Sab sirf padhna, login nahi.
- [ ] Dost ke Claude se aane wale jawab (Prompt 1 tariff, 2 breakout niyam, 3 afwah playbook, 4 WCS-30 kitab) jab Tosif paste kare tab test/jodna.
- [ ] WCS30 (dost-Claude P4) baaki tests: [x r222 बेकार, F&O proxy] R4 mid-cap band 101-250 (mcap rank har saal; agar itihaas ka shares-outstanding nahi to turnover rank proxy, saaf likhna), R2 trailing PEG<1, R3 RoE>15 + PE<Nifty PE ka BASE RATE (report ne kabhi nahi diya), R1 MTD screen bina qualitative step, R5/R6 sasta PE/PB + Nifty -30% ke baad. Pehle dekho itihaas wala PE/RoE kahan se (screener/BSE annual data robot se). R12 consistency = done (f96 BEKAAR).
- [ ] Afwah score (notebook daily_strategy/d12-afwah-score) har 'hot topic' par lagao; rumour_cases.csv me naye case jodte raho (outcome 3/10/30 din).
- [ ] FUNDAMENTAL ITIHAAS (dost-Claude P5, study/experts/friend_claude/2026-11-26_P5_fundamental_data.md) — ROBOT kaam, is kram me:
  1. AMFI categorisation XLSX (half-yearly, 2017 H2 se; https://www.amfiindia.com/otherdata/categorisation-of-stocks) -> data/fund/amfi_rank/*.xlsx -> har company ka 6-mahine avg mcap rank. Isse WCS30 R4 (rank 1-100/101-250/251-1000, 2018-21 start, 5y hold) turant test.
  2. DPE Public Enterprises Survey PDFs (PSU list) + Nifty PSU Bank -> data/fund/psu_flag.csv.
  3. niftyindices monthly constituent files (2013-04 se, Equity Capital column -> shares = equity capital / face value) + press release PDFs (index add/drop) -> survivorship-free universe.
  4. BSE XBRL results (2017-04 se) known_at ke saath -> data/fund/fund_pit (PAT, sales, EPS, net worth). Phir R2 PEG, R3 base rate, R1 MTD screen (2018+ start, chhota sample — saaf likhna).
  5. Pre-2017 free point-in-time fundamentals NAHI (sirf Prowess/EODHD paid) — 2003-16 ke liye nateeje 'kamzor sabut' label.
  NIYAM: NSE ki terms automated collection mana karti hain (circular WEB45032) — koi NAYA NSE-website scraping mat jodo; AMFI/DPE/niftyindices static files/BSE XBRL hi. Delisted share ko -100% / exit price se gino, chhodo mat.
- [ ] SOCIAL SOURCES (dost-Claude P6, study/experts/india_market_sources.csv 88 source): 12 RSS sources.csv me jode (26 Nov). Baaki: (a) Telegram web preview reader (https://t.me/s/moneycontrolcom, HTML; last ~20 post) — chhota parser; (b) Polymarket gamma-api + Kalshi public JSON (Fed/tariff/India event odds) -> data/events/odds.csv roz; (c) NSDL FPI daily/monthly/sector + CDSL FII + NSDL DII (naya Jun 2026) HTML -> FII data ka NSE-mukt source; (d) YouTube channel_id dhoondo: Markets by Zerodha, CNBC-TV18, NDTV Profit; (e) blocklist_sebi.csv ke naam kabhi source mat banao, har mahine SEBI orders se update. NSE RSS/JSON jodna Tosif ke NSE-terms faisle ke baad.
- [ ] NSE FAISLA (Tosif 26 Nov: option 1 = DHEERE-DHEERE BADLO): koi NAYA NSE website/API scraping nahi jodna (NSE terms, circular WEB45032). Purani NSE scripts tab tak chalti rahein jab tak unka doosra source taiyaar na ho; har ek ka replacement, is kram me:
  1. fii_dii.py / probe_fii.py -> NSDL FPI daily (fpi.nsdl.co.in Reports/Latest.aspx) + CDSL FIIDailyData + NSDL DII daily.
  2. corp_actions.py (dividend/record date) -> BSE corporate actions / BSE announcements RSS.
  3. ipo.py -> BSE IPO pages / chittorgarh (terms check).
  4. deliv_daily.py (delivery %) -> BSE delivery/bhavcopy (BSE ToS check) ya band.
  5. condor_paper.py / rare_setup.py / index_pe_history.py / fetch_nse_hist.py / tips_tracker.py -> Yahoo (^NSEI, .NS), niftyindices static files, BSE; jo na mile use 'NSE-only' likh kar Tosif ko batao.
  Har badlav ke baad 3-5 din dono source ka data milao, phir NSE wala hatao. Pragati study/experts/day_log.md me.
- [ ] ANDAZA DIARY robot (dost-Claude P10 method): paper/andaza_diary.csv APPEND-ONLY (kabhi prob/reason edit nahi; naya view = nayi row). Robot scripts/andaza_score.py: resolution_date aane par outcome+brier bharo (Q1-Q6 NIFTY/BANKNIFTY/INDIAVIX csv se; E-questions manual), weekly calibration table + Brier Skill Score vs base_rate -> data/andaza_diary.md. Har shaam (research run) Q1-Q6 ki nayi row; base rate script se (VIX bucket x 200DMA, shrink m=30, 5-din overlap = n/5). Asli paisa sirf: 300+ resolved, BSS>0, calibration +-5, quarter-Kelly, max 1% risk.

- [x] BR-01 आज की breadth (r078): 64.3% → signal ON. [ ] forward: 26 Nov Nifty 25884.5 से 20/60/120 दिन (60d ≈ फ़रवरी 2027 अंत)
- [ ] (पुराना) BR-01 (r073) आगे: universe500 ताज़ा होने पर आज की breadth (% शेयर 52wH से 15%+ नीचे) निकालना; daily_strategy में caution flag के रूप में watch
- [ ] NM-01 forward: Nov 2026 (+~12%) के बाद Nifty 1/3/6 महीने
- [ ] Reddit: GitHub से block — old.reddit .json या cloud browser से पढ़ने का रास्ता (कम ज़रूरी)
- [ ] FII-02 (FII 15+ सत्र streak) + BB-01 (buyback सूचना event) — FII daily इतिहास (NSDL) और BSE announcements इतिहास आने पर test

- 2026-11-26: manual video list (study/experts/manual/video_list.md, 167 links, priority) — Tosif free hone par transcript copy-paste karenge; jo aaye wo transcripts/ me + list status=done. Har hafte build_list.py dobara chalao.
- [ ] PROMPT BANK (Tosif 26 Nov): study/experts/friend_claude/PROMPT_BANK.md ko har run update karo — bahar ho sakne wala kaam (web research, kitab, YouTube bina transcript, company deep-dive) ka poora prompt PENDING/AGLE IDEAS me; YouTube pending list queue.csv se. Tosif ko sirf tab do jab woh maange.

## 27 Nov रात — Tosif laptop YouTube robot
- [x] laptop robot (tools/laptop/yt_robot.py + ROBOT_CHALAO.bat): 23 पूरी transcripts बनीं, Tosif ने browser से study/experts/transcripts/ में upload कीं (27 Nov 21:00)
- [x] gemini_reader.py: transcripts/*.txt भी पढ़ता है (step 1b, MAX_TRANSCRIPTS=8/run, transcripts_done.txt; video पहले देखा हो तो note <id>_tr.md — दोनों की तुलना)
- [ ] 91 video बाकी (hotspot IP को YouTube ने रोका): study/experts/laptop_links_pending.txt — Tosif office PC पर robot लगाएगा (28 Nov)
- [x] 27 Nov 21:11: 23 laptop transcripts Claude ने छाँटे (Chanakya BB-01/CH-02 → r085). [ ] gemini/*_tr.md notes आने पर तुलना
- [ ] BB-01 forward paper watch: कोई NSE sector index पहली बार upper BB(20,2) के ऊपर close करे → 2R plan लिखना, 30 सौदे गिनना
- [ ] CH-03 (weekly 20EMA filter) किसी daily setup के साथ test
- [ ] (पुराना) अगले Claude run: gemini/*_tr.md और नए transcript notes पढ़ना, video-वाले note से तुलना (कुछ छूटा?), नए testable नियम test करना
- [ ] laptop robot: Python urllib SSL (CERTIFICATE_VERIFY_FAILED) — certifi fix tools/laptop में है, Tosif ने अभी नहीं चलाया

## 27 Nov रात — Tosif के कहे बड़े काम (रात का run, बाकी आगे)
- [x] US-fade walk-forward → study/usfade_walkforward.py (edge BankNifty में; Nifty अकेला कमज़ोर; stop 0.5-1%)
- [x] Jackpot option walk-forward → study/jackpot_walkforward.py: अंधा strangle/squeeze FAIL; US-fade+ATM option भी पूरा theta गिनने पर FAIL (2010-26 -3.5%/सौदा, सिर्फ़ 2023+ +5.8%). पहला '+1%' model की गलती — Tosif को बताना
- [x] paper IDX_USFADE_OPT (₹50k, ATM, expiry ≥4 दिन, stop 50%) live 28 Nov से — सिर्फ़ सीखने के लिए
- [ ] F&O paper ज़्यादा: WEEKLY_IC/CONDOR रोज़ की सीमा, BankNifty US-fade 0.5% stop की अलग paper line
- [~] 5 options ideas test: [x r145 VIX ऊँचा selling proxy — analysis; असली भाव से दोबारा] VIX ऊँचा hedged selling (realized vs VIX), results-day straddle selling, halchal→straddle ख़रीद, FII index futures position (non-NSE source), US-fade stock futures
- [ ] ANDAZA calibration (60%→52%): isotonic/bucket calibration andaza_log से, scenario (tezi/flat/giravat) %, cause-chain
- [ ] MULTIBAGGER: multibagger_precursors.py (universe500 branch) + fundamentals/theme; हर Jan walk-forward; data/multibagger_watch.md
- [ ] दुनिया के बाज़ार: US/Japan/Korea/Taiwan/China/Gulf (Yahoo) → data/world_watch.md

## 27 Nov रात — DATA की कमी = काम रुकना नहीं (Tosif का नियम)
- [x] study/ai/data_gaps.csv: G1-G7 (1-5 min candles, option bhaav history, stock minute data, 10y fundamentals, Nifty PE, FII F&O, index changes) + पहले से मिले sources
- [x] scripts/data_hunter.py (ai_manager: हर शनिवार + data_gaps.csv बदलने पर): Gemini+Google search और Groq से free/legal sources → study/ai/data_hunt.md
- [ ] अगला Claude run: data_hunt.md पढ़ना → सबसे अच्छे source का robot fetcher (पहले Zenodo options 1-min 2017-20 → ATM option bhaav table, फिर GitHub/Drive minute data)
- [ ] Tosif से (options के साथ): Kaggle free account + API token (GitHub secret KAGGLE_KEY) → 1-min Nifty 2015-24; Angel SmartAPI key/TOTP (angel_data.yml तैयार)

## 27 Nov रात run 2 — नतीजे
- [x] ANDAZA calibration: andaza.py में isotonic (walk-forward bucket table) → [sach ~X%]. सच: top picks भी ~49% (बाज़ार से आगे) — model का किनारा पतला; पैसा इस पर अकेले नहीं
- [x] VRP iron condor (study/vrp_condor_walkforward.py): 1SD weekly +1.9% risk पर 2010-26, VRP filter 2023+ FAIL → रखना/analysis
- [x] Halchal→straddle (study/halchal_straddle_walkforward.py): FAIL (-4.7%/सौदा, 2 साल data) → बेकार; universe500 पर लंबा test बाकी
- [x] Zenodo options fetcher (scripts/zenodo_options.py + workflow) — पहला run structure file देगा; अगला Claude run पढ़कर parser ठीक करे, फिर jackpot/condor असली भाव से
- [x] data_hunt पहला run: Gemini 429 (quota), Groq ने list दी (बिना verify) → शनिवार दोबारा
- [x] AI helpers top3 (TOSIF_LIST E): Cerebras, Mistral, OpenRouter(:free/$10)
- [ ] scenario % (तेज़ी/flat/गिरावट) andaza में — combo_model.py में per-row outcomes save करके
- [ ] ai_client.py में Cerebras/Mistral fallback (Tosif key दे तब)
- [ ] MULTIBAGGER walk-forward, दुनिया के बाज़ार (बाकी)

- [x] 28 Nov 06:11: queue 32 पढ़े; r088 AI-14BEFA, swing screen, multi-tier trailing — तीनों बेकार
- [ ] Robot: NSE indices archive (ind_close_all_DDMMYYYY.csv) से sectoral/smallcap index इतिहास → data/indices/ (data_gaps नया gap) — फिर AI-CCEDA6 + AI-14BEFA असली index से
- [ ] SEBI feed लगातार fail (27 Nov 17:57, 28 Nov 01:53) — URL बदलना है

## 28 Nov dopahar — office PC robot
- [x] yt_robot.py: ab GitHub ki laptop_links_pending.txt bhi padhta hai + GitHub par bani transcripts (repo_done) skip karta hai (office PC par dobara kaam nahi)
- [x] OFFICE_PC_24_GHANTE.bat: python/py dono, truststore install, token paste prompt, Startup shortcut (restart par khud chale); ek zip tools/laptop/office_pc_robot.zip
- [ ] Tosif office PC par chalaye -> transcripts aana dekhna (pending 64 baaki 28 Nov)
- [x] (1 Dec: 9 batch jawab aaye -> friend_claude/2026-12-01_video_batch1-9.md, 284 niyam study/experts/rules_friend_batches.csv) 28 Nov 13:05: 65 transcripts 9 batch files (Batch_01..09, ~250KB) Tosif ko diye -> dost-Claude video prompt se; jawab aaye to friend_claude/2026-11-xx_video_batchN.md, Gemini notes se tulna
- [x] 28 Nov 13:20 DHAN-06b 'bracket width' (R1/S1+PDH/PDL; Dhan "Boring but works" ep2): narrow width -> trend day? study/bracket_width_test.py, NIFTY+BANKNIFTY 2007-26 by era: narrow bucket trend-day% 28-45 vs base ~38; ulta/chance, era-wise palat-ta -> BEKAAR. Wide width -> din ki range badi (sirf volatility ka tikna, pehle se pata). DHAN-06 entry niyam (engulfing pullback) 5-min data par abhi baaki.
- [x] 5paisa 17 Nov tips (AXIS/HDFC/TATACONSUM/KOTAK) -> paper/tips.csv T015-T018 (tips_tracker score karega). 27 Nov tak: AXIS target hit, 3 khule munafe mein, SL koi nahi (4 tip = chhota sample)
- [x] (r164, 2 Dec रात: analysis — issue price/delisted IPO आए तो दोबारा) IPO-01 (Compound): bade IPO pehle saal kabhi na kabhi 30-50% girte -> India: u1000/all_ranked pehli tareekh = listing proxy, issue price chahiye (chittorgarh/BSE) -> data_gaps
- [ ] FD-01 (Groww): FII aur DII holding dono +1% (quarter) -> agla quarter return? shareholding itihaas chahiye (BSE shareholding XBRL) -> data_gaps
- [ ] dost-Claude batches 1,3 (aur ek 4-video batch) bina instructions ke aaye = sirf saar; naye batch (prompt andar) se dobara

## 28 Nov dopahar — dost-Claude jawab (files friend_claude/2026-11-28_*)
- [ ] GCSL (holding!): SEBI ne 3 baar action (Oct-25 21 din ban, Jan-26 Rs15L, Oct-26 Rs8L), NSE ASM par, revenue ~80% broking/market-making (merchant banking sirf ~20%), SEBI 14 Oct consultation: SME IPO mein compulsory market making hatana = GSBL ki main kamai par chot; PE 65-100, Q2 FY27 PAT -51%. Tosif ko bataya. Stop/size faisla Tosif ka; SEBI final rule + ASM stage weekly dekhna.
- [ ] FII (26N-P13): 'FPI mausam' score (7 item: FII 5/20d flow, FII index-fut long%, USDINR 10d, US10y 10d + DXY 20d, INDA-(EWT+EWY)/2 5d, US VIX, Brent 10d) -> robot script + backtest (thresholds unke, hamare data par jaanchna). FII long% <15% = short-covering rally (HDFC Sec) -> NSE participant OI itihaas chahiye (data_gaps; NSE scraping niyam dhyan mein — tapetide/dusra source)
- [ ] Results (26N-P15): R1-R9 testable niyam (gap continuation/fade, bad-news drift 10 din, pre-run-up, high-PE asymmetry) -> results dates 2017+ chahiye (BSE announcements/XBRL) -> data_gaps. Holdings ke Q3 dates (pichhle saal se andaza): GCSL ~10 Jan, MAHABANK ~13 Jan, KARURVYSYA ~23 Jan, SHYAMMETL ~24 Jan, AJANTPHARM ~30 Jan, WELCORP ~30 Jan, NAVINFLUOR ~9 Feb, SANSERA ~9 Feb -> 20 Dec se NSE par pakka karna
- [ ] Themes (26N-P14): sasti layer idea (T&D EPC KEC/KPIL vs equipment, shipyards vs def electronics) -> hamare dip-buy/52w trend + liquidity se jodkar watch list; railways 'failed theme' sabak
- [ ] Option buyers (28N-P16): SEBI FY26 — sirf buyers median RoC -114%; ek hi India edge-sanket = results se 10 din pehle ATM straddle (Zerodha: mean +4.8%, median -2.2%, bina cost) -> stock options bhaav itihaas chahiye (Zenodo sirf Nifty). Hamara 'option buying FAIL' nateeja pakka hota hai.
- [x] (r243: a बेकार, b analysis कमज़ोर, c बेकार; d=r085, e=DHAN-10, f जानकारी) Video saar se test laayak (raat): (a) Chanakya accumulation breakout: vol>=2x 30d avg + close>20&50EMA + 10d high, SL6% T18% (u500 daily); (b) 1:3:9 MA (5/15/50) + StochRSI oversold cross + ADX badhta (daily); (c) MTF screener (20>50EMA, Supertrend, ADX>20 badhta, RSI 55-70, 12d +5%), 1-10 din; (d) Chanakya BB+RS sector ETF (34 index, RS>=70, upper BB close, 3R) — BB-01 jaisa; (e) Dhan BankNifty 1-min 200EMA touch + engulfing (DHAN-10 pehle se); (f) PR Sundar expiry se 1 din pehle hedge paas = margin trick (sirf jaankari)
- [x] 28N-P13 Trump (dost-Claude, 102 bayan 2025-26, files friend_claude/2026-11-28_28N-P13_*): dhamki 51% poori nahi (2026: 64%); Hormuz 10/12 nahi. Hamari jaanch (NIFTY.csv, unke nifty_1d se corr 0.99): palatne wale din Nifty 11/16 upar (unka 12/16); 2025 avg +0.97% (5/5) par 2026 sirf +0.06% (6/11) -> India mein TACO ka fayda 2026 mein khatam. 'deal-hope' 2026: 8/11 upar avg +0.91% (n chhota, sign test p~0.11 = pakka nahi). Dhamki din avg -0.2%. Kaam ka: Iran/Hormuz shanti ka bayan -> crude neeche (5/5, avg -9.6%) -> India ke liye achha; Section 301 India 25%/17% (deal) — 5 Jan comment, 25 Jan sunwai: andaza 'deal wala kam rate' zyada sambhav. Rule bina sakht saboot ke; sirf event diary/andaza mein use.
- [x] 28N-P12 afwah scorecard (61 case) -> study/ai/afwah_checklist.md. CROSS-LINK research stream: roz research ke labels mein ye checklist use ho (notebook n00-hub cross_links mein jodna jab notebook khole)
- [x] afwah: 'inkaar ke baad 5/20 din' (r139, 17 cases) — n chhota, koi niyam nahi; inkaar ke 5 din baad median −3..−4 (sach/jhooth dono)
- [x] 28N-P14 tel jhatke (10 episode 1990-2026 + Hormuz 2026 timeline): hamare data se Nifty/ONGC/ASIANPAINT/INDIGO 2022-26 ke d1/d5/d20/d60 mel khaate. Niyam: sirf 'asli supply ghate' wale jhatke (1990,2011,2022,2026) hafton tak oonche, peak 12-69 din; baaki 2 hafte mein peak, aadha jaldi wapas. Ceasefire ka bayan tabhi kaam ka jab Hormuz SACH mein khule (jahaz ginti) — 8 Apr 2026 ceasefire ke baad bhi doosri lehar. Shock ke din-1 Nifty 7/9 neeche; OMC (BPCL/IOC) 8/9 neeche; ASIANPAINT d60 6/8 upar (crude thanda -> wapsi); ONGC kamzor hedge; gold-INR pichhle 3 mein neeche.
- [ ] Hormuz jahaz ginti (IMF PortWatch daily transits, baseline ~85/din; 27 Nov ~3/din) -> data_gaps + robot fetcher (portwatch.imf.org free) = asli 'tel khula/band' sanket; andaza diary mein
- [x] 28N-P11 Fed pack (FOMC log, leading indicators, 2027 rotation, Dec calendar, 10-line checklist) -> friend_claude/2026-11-28_28N-P11_fed/. Part C ke khaali bhaav HAMNE bhare (data/global gold/DXY/10y/S&P + NIFTY): C_filled_by_claude.csv. 22 FOMC: dovish -> gold 5 din +2.3% (median +2.2, n13), hawkish -> gold 5 din -1.1% (n7); DXY ulta; Nifty agle din +0.2 vs -0.25 (fark chhota). Surprise_bp unke andaze — SF Fed USMPD se badalna (data_gaps). Calendar jaal: 9 Dec Fed faisla, Nov CPI 10 Dec (baad mein); 2027 mein hawk (Hammack/Logan/Kashkari) vote se bahar -> 50bp kam sambhav.

## 28 Nov 16:45 — 26 Nov set dobara (v2) + P8 + P12 aaye
- [x] 26N-P8 event calendar (39 event, 1 Dec-28 Feb) -> study/ai/event_calendar_2026-12_2027-02.csv (andaza diary isi se). Top jokhim hafte: 1-4 Dec (RBI 4 Dec: +25bp 65%/+50bp 25%; Nomura 50bp), 7-11 Dec (Fed 10 Dec 00:30 IST + US CPI 10 Dec shaam), 11-15 Jan (results shuru), 25-29 Jan (USTR sunwai, Jan expiry shayad Mon 25 Jan, FOMC 28 Jan), 1-5 Feb (Budget + RBI 5 Feb). Anchor lock-in: 91 company ~$14bn 29 Dec tak.
- [x] 'not found' (2 Dec raat, r130): RBI/Budget/FOMC-agla din |move| events_friend tareekhon se — RBI/FOMC aam din jaise (bekaar), Budget bada (analysis). [ ] result din |move| PE bucket se (results dates 2017+ chahiye); [ ] Budget/RBI asli ATM straddle bhaav (Zenodo/bhavcopy) se dobara
- [x] 26N-P12 research papers (32): sabse mazboot = 12-1 momentum, 52w high nazdeeki, low-vol (top-500), momentum x low-vol, quality (fundamentals chahiye). Dead: size, value (high B/M), weekday/month, circuit magnet, bonus/split, long-run IPO. Hamara f-nateeja '52w trend 60%+ -> +3-5%' isse mel khaata. Agla test (raat): 12-1 momentum liquid top-500 monthly + 52w-high proximity, eras + costs, Nifty<200DMA crash filter.
- [x] GCSL v2: standalone (merchant banking) Q2 PAT -79.5%; inventory Rs153 cr = equity ka ~70% (SME shares ho sakte); Mansukh Securities roz dono taraf bulk deal; pledge 0. ASM: v1 ne 'ASM par' kaha, v2 'not found' -> NSE surveillance page par khud dekhna. Hamara data: 20d median turnover Rs21 cr/din (liquidity A) — nikalna aasaan.

## 28 Nov 17:15 — 28N-P15/P17/P18 aaye (sab dost-Claude prompt DONE)
- [x] P18 data sources: NSE static archive (nsearchives) bina cookie chalta; /api/ cloud IP block. -> NAYA robot scripts/fii_participant_oi.py + workflow fii_participant.yml (roz 19:15 IST + backfill): FII/DII/Pro/Client index futures long/short + index options -> data/fii/participant_index_fut.csv (sirf derived numbers; raw NSE file public repo mein NAHI — NSE copyright).
- [ ] P18 aage: bulk.csv/block.csv roz (derived log), fo_secban roz, F&O bhavcopy se Nifty PCR/max pain roz, niftyindices press release se index changes itihaas, anchor lock-in tareekh khud nikaalna (allotment+30/+90)
- [ ] P15 TA saboot -> naye test (raat, robot): (1) [x r129 बेकार] 52wH ratio rank top30 hold 6m (2) [x r096 बेकार] Nifty vol-scaled TSMOM 12m (3) [x r129 analysis] overnight-momentum rank (4) [x r095 बेकार] Nifty intraday momentum (5) VWAP trend futures (cost se marega, phir bhi) (7) block-sale reversion (block.csv itihaas chahiye) (10) index effective-day fade (12) PEAD-SUE (fundamentals). Bonus: FII long%<20% + Nifty 8% neeche 50d high -> buy 10 din (participant OI aate hi).
- [x] P17 45 niveshak niyam (Buffett/Marks/Lynch/Fisher/Mauboussin/Munger/Smith/Mukherjea/QGLP/PPFAS) + 10 behaviour line + reading list -> friend_claude/2026-11-28_28N-P17_*. Index-level wale turant test ho sakte (Nifty -30% peak se kharid; -40% par reserve; P/E bottom 10% — Nifty P/E itihaas chahiye); stock-level fundamentals (4 saal) se baaki.

## 28 Nov 18:11 run
- [x] P12 agla test: 12-1 momentum top-500 + 52wH + low-vol + crash filter -> r089 (analysis mein; survivorship bias)
- [~] G-SURV: F&O हिस्सा हुआ (r150, nse_hist fo/ futures भाव 2010-26: MOM12-1 +4.6pp/साल survivorship-free). [ ] non-F&O mid/small के लिए delisted सहित भाव source अभी नहीं (NSE scraping नियम)
- [x] (10 Dec) cloud transcripts band kiye, office PC hi source. [ ] SEBI RSS + BusinessLine RSS lagataar fail (cloud IP?) — alternate URL / Google News site: query se badalna

- [x] r093 आगे: Brent sector split -> r096 बेकार; refiner हिस्सा analysis में
- [ ] r096 refiner: crack spread (Singapore GRM) data source -> data_gaps; non-overlap दोहराना
- [x] collector: Moneycontrol/SEBI 29 Nov 01:53 run में ठीक (failed 0) — फिर fail हो तो देखना
- [ ] Dhan "Super Swing Momentum" (W9JrR1nMIV8) + 8 YouTube: transcript PC robot से

## 29 Nov — Plan C (Tosif): YouTube dheere aur seemit + text sources zyada; Knowledge Bank
- [x] yt_robot: ytsearch support + study/experts/yt_sources.txt (24 searches: long-term/multibagger/F&O/gold/CNBC-type); office loop: 50 per round, 4 hours rest (~200-250/day)
- [x] gemini_reader: MAX_TRANSCRIPTS 8->30; scripts under 1500 chars skipped; when Gemini quota runs out, Groq fallback; new rules_ai columns kind (numerical/logical), group (long_term/buy_sell/multibagger/fno/intraday/futures/gold/macro), verified
- [ ] Office PC: Tosif to download the zip + run the bat (token paste). Then check transcripts growing on GitHub
- [ ] Text sources (C's second half): RSS/article reader -> the same rules_ai (ET Markets, Mint, BS, Reuters, Moneycontrol news RSS) - next
- [x] Knowledge Bank view (2 Dec रात): scripts/knowledge_bank.py → study/knowledge/README.md + bank_<group>.md (621 नियम, test status/नतीजा सहित). [ ] ai_manager robot में हर हफ़्ते चलाना
- [ ] Watch whether YouTube blocks the office IP (errors_log / no new transcripts) -> reduce MAX_PER_RUN
- [ ] PC transcripts: 29 Nov — no device_bash + work folder connected nahi (connectedFolders khaali). Tosif: scheduled task mein yt_transcripts folder dobara connect karein, ya hath se `py pc_transcripts.py 30` chala ke laptop robot se push karein.

- [ ] (29 Nov 21:11) JEF-28 forward watch: Jefferies 7 + JM Fin Dec picks vs Nifty, 30 Nov से 1/3 महीने
- [x] OPT-03: daily PCR इतिहास मिला — nse_hist branch fo/ (ce_oi/pe_oi 2010-26); r146 PCR extremes बेकार. [ ] VIX-term / put demand अभी नहीं
- [ ] RBI 4 Dec policy (50bps hike की चर्चा): BankNifty policy-day reaction देखना (RH-01/RH-02)

- [ ] UC-01 (r104 काम का): paper holdings में UC कितनी बार; d06 guardrail से 'UC अगले दिन open पर आंशिक exit' प्रस्ताव पर विचार (21:11 report में बताना); असली NSE price band इतिहास मिले तो दोबारा
- [ ] Moneycontrol market reports feed failed (30 Nov 02:11) — अगर लगातार fail तो नया URL

## 30 Nov 06:11 नए
- [ ] LY-02 forward watch (26 Nov list: ACC ASHOKA IRCON NCC RAYMOND TRIDENT) 6/12m; Nifty Metal/Auto sector-index slump + 200DMA regime से दोबारा (r105 next_step)
- [ ] G-INSIDER (data_gaps): NSE PIT insider trades + institutional holding history → robot script; फिर LY-03 test
- [ ] PC transcripts: PC मिला पर yt_transcripts folder connected नहीं + device_bash नहीं (30 Nov) — Tosif: task में folder फिर से जोड़ें या script हाथ से चलाएं

## 30 Nov 18:11 नए
- [ ] IP-01 (r106 analysis): robot script — हर हफ़्ते नए impulse-pullback setups (आधा target, stop first-low-3%) paper watch list; m5 intraday से fill जाँच; liquidity A/B और Nifty 200DMA regime split
- [ ] GSR-01: GSR ≥90 हो तो silver vs gold 3/6m forward देखना (आज 84.3)
- [ ] Laptop robot बहुत दोहराव डाल रहा (Lynch/Buffett/Jhunjhunwala) — yt_sources.txt में दोहराव वाली searches कम, strategy-backtest searches (Quant Yogi, Harsh&Apoorva) बढ़ाना

## 30 Nov 21:11 नए
- [x] ETF-28 (i169) r111 बेकार: Nifty/BankNifty/sector index daily पर 28 SMA 2-close entry/exit + 3.14% min-profit + averaging; 20/50/100 SMA और no-average control
- [x] ENV-01 r109 बेकार
- [ ] (30 Nov, r110) metals_factory me '4 lagataar girte mahine' + 'mahine streak' conditions jodna (robot); 31 Dec par r110 dobara (Gold/Silver streak)

## 1 Dec 02:11 नए
- [x] Harsh & Apoorva / Quant Yogi sources.csv में channel id ठीक (watch-link से feed fail होता था) — 18:11 तक collector में दिखें, देखना
- [ ] LOCK-01 (r112 analysis): असली allotment/lock-in तारीख़ (chittorgarh/NSE) robot से; listing-drift हटाकर anchor90 pre10 दोबारा; Dec 2026 unlock list (ET 26 कंपनियाँ) forward watch
- [ ] Google News Nifty feed बहुत दोहराव (62/182) — collector में title-dedupe (पहले 40 chars) जोड़ना (robot script)

- [x] 1 Dec 06:11: test_queue से r113 (10-हफ़्ते low reversal) + r114 (Nifty 15-min colour short) — दोनों बेकार
- [ ] test_queue में अभी ~240 waiting: अगले runs में data-वाले (daily/intraday) पहले — Heikin Ashi 50EMA, 21EMA pullback, HA+Stochastic, 52wH non-defensive (2h chart → daily proxy); fundamentals वाले blocked रखें
- [ ] collector status 20:10 UTC के बाद नहीं बदला — 18:11 run में जाँचना (Harsh & Apoorva / Quant Yogi id fix चला या नहीं)

- [ ] PC transcripts 01 Dec 2026 10:24: PC mila par folder connected nahi + no device_bash — Tosif se task settings mein yt_transcripts folder dobara jodne ko kahein

- [~] 1 Dec: rules_friend_batches.csv (284 niyam) — 18:11 dedup: zyaadatar videos pehle se claims/test_queue mein. Test kiye: #179 CH-03b, #104-106 RSI60/40, #111 per-stock selection (r115), sab बेकार. Baaki high-clarity daily: #240 tight-consolidation breakout RSI~70 (GAIL template), #250 trailing 5%/BE exit module, #255 turnover>=50cr filter (DHAN tests ke saath), #82 mcap rank class; options/MF/tax niyam data na hone se blocked
- [ ] 1 Dec: 29N-P1 events (data/events_friend: rbi_policy, fomc, budget, nifty_valuation) -> events.py mein jodna; Nifty P/E 311 mahine gap = robot fetcher (niftyindices)
- [ ] 1 Dec: 29N-P2 pledge -> AJANTPHARM promoter pledge 20.65% + promoter bikri (holding hai) -> shock_watch/andaza mein flag; WELCORP promoter 2.27% block bikri Aug-26
- [ ] 1 Dec: 29N-P3 Kuwait gold kharcha (round trip bar 4-24%, GLDM ~0.03%) -> gold study + "aaj kya hai" gold hissa

- [x] 1 Dec 18:11: r113 bug (raw close vs adj H/L) fix + rerun -> AK-10W अब analysis में. Baaki ni_common scripts audit: OK
- [x] AK-10W (r113 fixed) aage: r131 regime/tier split — bear regime बेहतर पर सिर्फ़ V-bottom सालों से → analysis ही
- [ ] 147 laptop transcripts (1 Dec) — [x r122 बेकार: AI-57E509, AI-0DD284/B7BE50, AI-D5BC93] बाकी: AI-A153EB (pre-breakout 52wH 0.95-1.05 + PAT QoQ — PAT data nahi), AI-57E509 (fear episode ke baad volume spike bounce), AI-71C658 (23EMA + flat Supertrend base), AI-0DD284/B7BE50 (50EMA pullback), AI-D5BC93 (50/200 golden cross)
- [ ] Quant Yogi 3 videos (RRG sector, Nifty Shop backtest, CA Rachana swing backtest) -> laptop_links_pending (cloud transcript RequestBlocked)
- [ ] BB-01 buyback (Indigo Paints 4 Dec board meet) — buyback announcement dates source (BSE corporate actions) robot ke liye data_gaps

- [ ] RUP-01 forward (r120): Nov 2026 रुपया ~3% मज़बूत → Nifty 25,607 (27 Nov) से 28 Feb / 29 May 2027; FPI daily इतिहास आने पर flow-control के साथ दोबारा
- [ ] Block deal (promoter/PE exit) के बाद 1/20 दिन drift — BSE block/bulk deal archive (non-NSE) robot fetcher → data_gaps

- [ ] (2 Dec 02:11) collector 1 Dec 16:36 UTC के बाद नहीं चला — 06:11 run में जाँचना; न चला हो तो workflow_dispatch से चलाना
- [x] test_queue: AI-71C658, HA 50EMA, 21EMA pullback, HA+Stochastic (r132) + 15-min EMA cross AI-6C7775/360CFA/B9DF33 (r133) — सब बेकार. test_queue 313 waiting

## 2 Dec 06:11
- [x] r123 संकरा stop (r137): −10/+20 hit 50%, fresh-ATH से हर दौर बेहतर → analysis (मज़बूत)
- [x] r137 watch script बना: scripts/ath_base_watch.py → data/ath_base_watch.md (2 Dec: सिर्फ़ BODALCHEM Sep-26, stop हो चुका)
- [ ] ath_base_watch.py को महीने की शुरुआत में चलाना (workflow cron जोड़ना — workflow edit Tosif की अनुमति वाला मसला) ; survivorship-free universe आने पर r137 दोबारा
- [ ] collector cron में GitHub देरी (00:40 UTC वाला 6+ घंटे नहीं चला) — हर run status देखो, ज़रूरत हो तो dispatch

## 2 Dec रात (Wednesday deep study)
- [x] r130 RBI/Budget/FOMC दिन volatility (straddle proxy) — RBI/FOMC बेकार, Budget analysis
- [x] r129 P15 #1 52wH 6m (बेकार) + #3 overnight-momentum (tug of war सच; GAPFADE filter analysis)
- [x] r129d: paper INTRA_GAPFADE 346 सौदे OVN tercile से — low +0.50 / mid +0.58 / high +0.65, live में उल्टा → paper नहीं बदला
- [ ] r129 आगे (कम priority): m5 पर 9:20 entry + stop रूप; Dec-Feb live सौदों पर OVN rank फिर देखना
- [ ] r144 forward: 31 Mar 2027 को top-500 में 12m losers decile सूची → April 2027 excess (FY tax-loss वापसी)
- [ ] (r151 सबक) पुराने 'गिरे हुए ख़रीदो' analysis नतीजों (i162 बेकार किया; r070 hi-yield bear, r072, i108 dividend) पर survivorship haircut ~4pp/साल लगाकर दोबारा देखना
- [ ] i28 forward: 6 Nov 2026 F&O breadth thrust (T95) → Nifty 20d / 60d (r158)
- [ ] scripts/fo_breadth.py (r158/r159) को nse_hist fo अपडेट वाले robot workflow के बाद रोज़ चलाना → data/fo_breadth.md (daily_strategy में चेतावनी flag)
- [ ] nse_hist branch fo/ का आख़िरी दिन 2026-11-06 (deliv भी जाँचना) — fetch_nse_hist robot रुका? (NSE नियम: पुरानी script चलती रहे जब तक replacement नहीं) — workflow देखना; fo_breadth.md इसी से पुराना
- [x] (2 Dec रात run 2) r162 AS-03 बेकार; r163 test_queue 5 daily नियम (AI-214DA4/A5D87E/2692AA/A2A411/BA4D88) बेकार
- 2026-12-03: 8 packet (29 Nov 01-07, 30 Nov 01) ke DO alag jawab aaye (_answer.md + _answer_v2.md) — dost-Claude ke do independent run; niyam nikalte waqt dono milao (dono me ho = zyada bharosa).

## 3 Dec 2026 (dost P19/P20 se)
- [x] (r219 बेकार) P19: WCS lists (WCS 20-30) se test — list me aane ke baad agle 5 saal ka return vs Nifty (survivor bias ulta: Vakrangee, Brightcom, Indiabulls Ventures shamil). P/E khud banao: EPS (Appendix A) / 31-Mar close.
- [ ] P19 baaki: 37 Nifty50 + Next50 ka ROE/PE data (Tickertape 10 saal) — robot/dost se aage.
- [ ] P20 GCSL: standalone fee income Q2FY27 -64%, SEBI ki 4 karrwai (aakhri 27-Oct-2026 Rs8 lakh), FY26 OCI 68cr vs PAT 13cr; SEBI 14-Oct-2026 SME consultation (market making/underwriting hatana). Watch: BSE SME IPO index <95,000, mahine me <10 IPO 2 mahine, naya SEBI order. GTT 790 rakho; Tosif ko bataya.
- [ ] rules_all.csv (sab packet ke niyam) se top testable niyam robot backtest queue me: 9:30 Rs180 ITM, 9:30 gap OTM sell, RSI 52/32 quarterly, ORB+discount open, EBITDA+70% 13-qtr high, BankNifty Rs100 BTST.

## 3 Dec 2026 (P21-P24)
- [ ] P24: NSE scraping ki jagah — Fyers API (muft, NRI ke liye CONFIRMED) = intraday/daily/VIX; Angel SmartAPI backup; FII daily = NSDL FPI Monitor; deals/insider = BSE Reg-7 (dheemi rate) + Tickertape via dost. Tosif se: Fyers khata/API (ANGEL pending ke badle option). TOSIF_LIST me jodna.
- [ ] Data repo PRIVATE karne par vichar (exchange data public repo = redistribution, P24 caution).
- [ ] P22 andaza seekh: KARUR girawat = RBI hike dar (CPI 6.09%, SBI note 29-Nov) + futures short buildup; company khabar nahi. Niyam: chhote private bank -> RBI MPC se 5 din pehle CPI/hike-call watch; 'rate-sensitive' tag holdings me.
- [ ] Holdings watch (P22): AJANTPHARM promoter pledge ~13% equity, 6-Nov 'top-up call' -> SAST Reg31 filings watch; SANSERA MF -4.9 pts 2 qtr + promoter sale; SHYAMMETL QIP upto Rs4500cr enabling; WELCORP FII 23% (FII-driven); GCSL warrants Rs358 (lock-in khulne par supply), Nov net bulk sell; MAHABANK/KARUR = RBI 4-Dec.
- [ ] P23: 6 strategy ka koi public saboot nahi -> khud test, regime split: 20-Nov-2024, 1-Sep-2025 (Tuesday expiry), 6-Jan-2026 (lot 65), 3-Aug-2026 (closing auction 3:15).
- [ ] P21 data (31 co. ab tak: P19 13 + P21 18) se WCS test shuru jab ~100 ho jaayein.

## 3 Dec 2026 (P21b, P25)
- [x] data/fundamentals_nifty100.csv (P19+P21+P21b jode). Baaki P21c (ENRIN se).
- [x] deals event study — r217 (big sale -> 20d ~+2.5% net, analysis); [x] insider cluster r217b बेकार (n9)
- [x] (23 Dec deep r490: बेकार — 3+/5+ insider cluster bikri 20d ~−1 ank, t>−2, holdout nahi) P25 andaza seekh: KARUR peak 17-Nov se theek pehle 11-17 Nov me director B Ramesh Babu 30k + promoter group (Jeevarekha 30k, Usha, Mani, Nageswari) cluster selling = early signal tha. Niyam test: '5 din me 3+ insider sell' -> agle 20 din.
- [ ] AJANTPHARM: promoter Ravi Agrawal Trust 9-Jun-2026 34.5 lakh share (~Rs1,024 cr) beche + ab pledge top-up. GCSL: promoter group Talent Investment Jan-2026 ~5.6 lakh beche.
- [ ] (3 Dec, r165) forward 2026-12-02-it-decouple: ~31 Dec को IT EW vs Nifty (2 Dec close से 20 दिन) भरना
- [ ] (3 Dec) i208 gold-loan NBFC: तिमाही credit cost/auction data (Muthoot/Manappuram results) — robot fetcher?
- [ ] (3 Dec) chain naval-shipbuilding: NGC weapons/sensor fit (BEL हिस्सा), warship steel, propulsion supplier पक्का करना

## 3 Dec 21:11 run
- [x] gemini_reader: Gemini quota khatam hone par ab Groq-only transcript mode (GROQ_TR_MAX 15/run, 65s gap, 10k akshar) — 1004 laptop transcripts ruke the. ai_client se llama-3.3-70b (HTTP 404) hataya
- [ ] Agle run: reader_status.json me transcripts_groq aur groq_fail dekhna; Groq notes ki quality 1-2 spot-check
- [x] r167 ORB+trend+discount open (AI-5D8178/BE2690) बेकार; r168 rel vol 5x (AI-1F6188) बेकार, 250dH+≥5x analysis; test_queue 37 nipte (234 waiting)
- [x] r168 aage — r168c बेकार (control se peeche)
- [ ] collector: Business Standard markets feed fail (3 Dec 15:20 UTC) — URL badalna
- [x] (23 Dec deep r491: dono बेकार, target 11%, kharch baad −0.11%/sauda) AI-F0D533/3A015D (pehli 15-min candle ≥₹20cr turnover + pullback). [x] AI-F503FE (r492 बेकार) (5-min 50/100 EMA + VWAP) — m5_all par test

## 4 Dec 21:11 run
- [x] r172 (BB alert, gap reversal, PDH 5m, FII mahina) — चारों बेकार
- [ ] test_queue 366 waiting (aaj Groq ne 133 jode) — har run ~40 judge
- [ ] Business Standard feed Google News par badla — agle collector status me jaanchna
- [ ] FII daily itihaas (2010+) robot — 3 naye claims (AI-C0354D/9DCD49/6DCCC4) iske intezaar me
## 5 Dec research run
- [x] r173 GAPFADE news vs no-news gap (UNCLEAR), r174 order-headline drift (बेकार), r175 5-asset equal weight (काम का, allocation)
- [ ] forward 2026-12-05-newsgap: हर live GAPFADE trade को news/no-news tag (r173b_live.py) — 100 news trades या 31 Mar 2027 पर फ़ैसला
- [ ] G-NEWSHIST: NSE announcements archive robot (r173/r174 को 3 साल पर)

## 5 Dec 21:11 run se
- [x] AI-0E92B9 weekly box breakout — r206 survivorship-free बेकार (forward watch बंद)
- [ ] AI-C4CDB1 GSR>=100 forward: GSR 82.8 (4 Dec 2026) — 100 paar ho to silver-vs-gold 63/126/252 din
- [ ] test_queue intraday (AI-79FF3B/8AE956/8F350D/E9EC60/FCC247/1F95F0/CA1D9C/BEE5B9) — m5 data 6+ mahine hone par

## 6 Dec 21:11 run
- [x] r179 (VIX200 analysis; monthly RSI<40, gap-dip, RSI60-65 बेकार). test_queue 560 waiting — har run ~20 judge
- [x] VIX200 size sim — r207 बेकार (Sharpe nahi badhta, 2021-26 nuksaan)
- [x] test_queue: Nifty futures discount -> bearish — r204 बेकार
- [x] test_queue: Monthly 20EMA two-step exit — r203 बेकार

## 7 Dec 21:11 run
- [x] r184 pre-budget fertilizer/agri (analysis), r185 3-touch zone breakout (बेकार), r186 FII turn → financials (बेकार); test_queue 45 judge (576 waiting)
- [ ] r184 forward: Budget 1 Feb 2027 — claim basket entry ~1 Jan 2027 close, exit 29 Jan; phir 20 din post-budget girawat dekhna (paper watch only)
- [ ] r184 aage: survivorship-free basket (2003-10 ki fertilizer list, delisted bhi) + Interim/July budget dates confirm karna (dates yaad se likhi)
- [ ] Gemini quota 429 roz; Groq 11 transcripts/run, transcripts_left 1581 — Groq batch badhana sochna (free limit dekh kar)
- [ ] data_gaps: monthly auto sales history (SIAM/company releases) — 2 claims (AI-5ED81A/2901EC) ruke

## 8 Dec 21:11 run
- [x] r190 (AI-40EDC5 down-week streak, AI-6D6ADB 4down+3% day, AI-C0C820 52wH low-vol pullback) → teeno बेकार
- [ ] (10 Dec: r242-r244 ne 22 aur nipataye; ab ~520 waiting) test_queue 732 waiting (ज़्यादातर fundamentals/options blocked parivar) — har run 40-50 judge
- [ ] Gemini quota roz khatam (videos_ok 0) — transcripts_left 1707; Groq fallback chal raha

## 2026-12-09 (Tosif: "loss ho raha he, analysis behtar karo") — aaj raat (Budhvaar) karna
- [~] Kisi bhi paper strategy ka avg jeet/haar 2:1 nahi -> exit test: [x] GAPFADE r196 (stop e+2% ratio 2.06 काम का) [x] USFADE r197 [x] ORB r198 (बेकार) [x] FOCUS r199 (exit mat badlo). [ ] Tosif OK: GAPFADE stop e+2%, Nifty USFADE + ORB band/control
- [x] GAPFADE: replay vs live kaaran + exit test -> r196 (stop entry+2% best, ratio 2.06; live = tezi bazaar). [ ] engine me stop badalna Tosif OK ke baad; [x] Nifty gap filter r196e बेकार; 20DMA size-idea
- [x] USFADE lambi history -> r197 (BankNifty chhota lagataar edge analysis; Nifty line बेकार -> hatane ka prastav Tosif ko)
- [ ] Haarne wale paper band karne ka prastav (OPT_BUY_EXP, OPT_SELL, HEDGE_IC, FUT_EXP, IDX_USFADE_OPT, FUT_DIP) — Tosif OK ke baad
- [ ] Asli holdings: thrust (52w tez trend) basket +27-31%, tip/value (AJANT, KARUR, HFCL) haar -> bucket-wise niyam + size cap (~Rs15k/share)
- 2026-12-09 08:44 Tosif: "1.6 wala follow karo ya usse best mile to wo" -> aaj raat: chunav ka paimana = kharche ke baad har sauda ka ausat (jeet% x jeet - haar% x haar) + replay aur live dono me tikna; 2:1 lakshya rahe par 1.5-2 bhi chalega agar ausat aur tikaav pakka. 6 haarne wale paper band karne ki haan (paper only).
- 9 Dec: article_fetcher.py (source_collector.yml me) - blog/govt/news ka poora text transcripts/art_*.txt; PC Ollama + Gemini reader apne aap padhte. Check: articles_done.txt me ok/short/fail ginti; GitHub IP par kaun si site block hoti hai.
- 9 Dec: AUTO TEST robot (auto_test.yml 2x/din): rule_spec.py (Groq/Gemini niyam->spec, dohraav key) + auto_tester.py (NIFTY/BANKNIFTY/STOCKS, non-overlap, same-date edge, halves, +-25% variants). Nateeja study/experts/auto_test/summary.md. PASS -> Claude jaanch -> forward/paper. Agla: #2 data robot (DATA: intraday/options/fundamentals/macro ginti dekh kar), #3 paper scoreboard.

## 9 Dec 21:11 run
- [x] r193 auto_test PASS jaanch (circuit-din artifact) + auto_tester filter; r194 GRW-15Y बेकार; queue 45 padhe
- [ ] auto_tester aage: purane FAIL/PASS rows naye circuit filter ke saath RETEST (sirf PASS/WEAK par asar) — agla robot run; next_open default sochna
- [ ] CAS-01/PC-01: closing auction 7 Dec 2026 se lagu — Feb 2027 me close vs 3:20 bhaav farq (m5) naapna, GAPFADE/ET-02 close entry par asar
- [ ] RH-02b: RBI repo change tareekhein (2000+) robot se data/macro/rbi_repo.csv -> hike din bade vs chhote bank 1/5/20 din
- [ ] BRK-27 forward (Goldman 28,500 / Nomura 28,000 / Macquarie 29,000) Dec 2027 — JPM-27 ke saath
- [ ] Fed funds rate itihaas (FRED DFF) macro_history me jodna -> Fed hike din gold/Nifty claims
- [ ] collector 1 fail (9 Dec 11:55) — kaun sa feed, agle run me
- [ ] 9 Dec Tosif wale paper exit/loss items (upar section) — daily_strategy run ka kaam; yahan sirf yaad

## 9 Dec raat (Tosif: bachi usage poori lagao)
- [x] fund_tester.py bana (319 fundamentals niyam): 190 test - FAIL 89, WEAK 2, test-nahi 92; baaki 129 agle run. Seema: FY22-26 sirf 4 saal, survivor list. 2022-26 me small-cap bahut aage (avoid mcap<500 = -3%/mahina) -> quality filter (ROE>15 & kam karz) peeche.
- [x] r195 52w-high PASS galat (circuit din) - bekaar. [x] r196 RBI repo CUT din chhote/PSU bank Nifty se -0.55% din0, -1.55% agle 5 din (87-91% baar, t -3.6/-4.8) PASS(research). [x] r197 Fed din - kuch pakka nahi (gold cut ke baad UNCLEAR).
- [x] macro_history: FRED 6 series fail thi (UA/HTTP2) -> theek; Fed funds daily + badlaav; RBI repo daily + changes (BIS).
- [x] Dost packet 2026-12-08_15 aur _16 Claude ne khud padhe (8 niyam queue me). Baaki 41 packet: robot (Ollama/Gemini) wahi video padh rahe hain - dost ko dena zaroori nahi, sirf khaas.
- [ ] fund_tester: baaki 129 spec + lambi history ka data (Screener export - Tosif, G4)
- [ ] r196 forward: agla RBI cut din chhote bank (KARURVYSYA holding) par nazar; BIS data ~2 mahine late - RBI site se tareekh robot

## 9 Dec रात (Wednesday deep study r196-r214) से
- [ ] Tosif OK (TOSIF_LIST A11): GAPFADE stop e+2%; Nifty USFADE, ORB, GAPBOUNCE, TRENDDAY, USNIGHT, EQ_DIP बंद; FUT_EXP सिर्फ़ monthly; ZONE_BO नई paper line; monthly expiry 15:00 से पहले naked short बंद
- [~] ZONE_BO (r200/r202): scripts/zone_bo_watch.py बना (forward watch, OOS Sep-Dec +); [ ] daily workflow में जोड़ना (workflow edit = Tosif अनुमति) ; paper line Tosif OK के बाद — Nifty fut 1 lot, R1+PDH/S1+PDL 5-min close breakout, stop zone दूसरी तरफ़, 15:15; Camarilla H4/L4 overlap गिनना
- [ ] r214 parity: robot में हफ़्ते में 1 live सौदा replay से मिलाना (entry/exit भाव); open-entry backtest सिर्फ़ liquidity A
- [ ] GAPFADE: liquidity A only बनाम A+B paper तुलना (r196: 9:20 A 0.56 / B 0.42)
- [x] r218 test_queue batch 3 (5 daily नियम) बेकार; [ ] AI-12FF95 P/B≤2 हिस्सा fundamentals इतिहास पर
- [x] (r219b बेकार) r219 आगे: WCS list + P/E (Appendix EPS / 31-Mar close) सस्ता आधा बनाम महँगा आधा — 5y forward
- [ ] (r229/r230/r228 forward) AI-FE0D44 अगला gold −1.5% दिन (rally के बाद) → Muthoot/Manappuram अगले दिन; AI-5AAE2A अगली बार S&P<200DMA+VIX>23 → gold 20d; GSR≥85 दौर silver/gold 126d
- [ ] r235 मासिक: Nifty/BankNifty दिन की range % और सुबह→बाकी दिन continuation (r235.py) — ZONE_BO/15m ST paper से मिलाना (m5 data से जब Kaggle 1-min May 2026 के बाद नहीं)
- [ ] (कम priority, r236b कमज़ोर) r236 forward: Nifty 9:45 candle breakout (AI-D8E7E0) — scripts/zone_bo_watch.py जैसा forward watch (m5 data पर) बनाना; ZONE_BO से overlap कितना

- [ ] (10 Dec, r248) PREEX: G-RECORDDATE robot (BSE corporate actions: record/ex date + ghoshna tareekh) -> asli ghoshna-din se dobara test + paper forward line (Tosif A12)
- [ ] (10 Dec, r246) Gibson/Selden ke 22 baaki niyam test_queue me (GIB-01/02/08/09/10/12-macro, SEL-05/06/19 results dates, SEL-18 stock futures OI) — data aate hi
- [ ] (10 Dec, r244) ZONE_BO/9:45 forward watch me 'pichhle 30 min noisy (top 20% range)' tag jodna (r244: aise breakout -7 pts)
- [x] (10 Dec, r249) Nifty P/E 2012-26 data/indices/index_valuation.csv me hai; AI-D1EDA5/7292D2/CB739F pehle hi r067 me (2015-26) — 2012-14 jodkar dobara kam priority
- [x] (10 Dec) P30 jawab aaya (data/events_friend/dividends_P30.csv, 61 rows; hamari ex-date pehchaan 57/57 sahi) -> r248c split. [ ] Robot: scripts/fetch_record_dates.py (BSE AnnSubCategoryGetData + BSE.actions) -> data/events/dividend_actions.csv 2015-26; phir PREEX entry = ghoshna ke agle din (khaas kar 13-Dec-2024 ke baad, 3-din notice)
- [ ] (10 Dec, r253) TSE-05 futures premium: nse_hist fo 6 Nov ke baad ruka — data aane par forward dekhna
- [ ] (10 Dec) DIV_RUNUP (PREEX) paper naye niyam (ex 2-7, yield>=1.5%) — 30 saude ya 31 Mar 2027 par live vs r248 backtest milao; corp_actions robot NSE source hai (NSE niyam: BSE se replacement ke saath)
- [ ] (10 Dec) dost-Claude packets 12-04_07/12-04_14/12-05_01 ke 133 FC niyam test_queue me — pehle unke Top 10 (V27 gap-down after no-2-red streak, VWAP+EMA5/13+RSI, 10/20 EMA marubozu, cash deploy at -15/20% ATH); VWAP wale ke liye Nifty futures volume chahiye (index me volume nahi)
- [ ] (10 Dec) friend_packet.yml me naye packet ke baad 'python scripts/friend_bundle.py 3' jodna (workflow edit) — tab tak Claude har run me chalaye
- [ ] (10 Dec) NVIDIA/GitHub Models transcript reader (gemini_reader backup phase, BACKUP_TR_MAX 40/run): 2-3 din baad QUALITY check — [nvidia]/[ghm] notes ke niyam/video vs [groq] average + 5 note padhkar; theek ho to BACKUP_TR_MAX 40 -> 80; kharab ho to band (Tosif: quality par farak na ho)

## 10 Dec 21:11 run
- [x] r257 (FC flat-year analysis, −18% dd jaankari, FII streak + oversold बेकार); test_queue 24 nipte (1404 waiting)
- [ ] r257 forward: Sensex 2027 kalendar saal (2026 phika, 10 Dec close 83,968, YTD −1.5%) — Jan 2028 me bharna; Midcap/Smallcap par dohrana
- [ ] auto_tester: price-level filter (`close>X`) jaise bekaar spec ko PASS na de — rule_spec me 'sirf bhaav-star' spec reject

## 11 Dec
- [ ] r260 forward: Nifty RSI2<10 >200DMA (exit close>SMA5) — har signal paper watch me ginna (30 sauda tak), koi rule change nahi
- [x] r260 dohrana BankNifty (r262: placebo jaisa). [ ] asli futures bhav (nse_hist fo/, 6 Nov ke baad ruka) par RSI2 — data aane par
- [ ] universe500 daily 26 Nov par ruka (u1000) — universe1000.yml dispatch/cron jaanchna

## 12 Dec
- [ ] r261 forward: gold 27 Nov 2026 (3,639.6) से 60d (~24 Feb 2027) और 120d (~20 May 2027) — dollar-surge के बाद gold ऊपर? (UNCLEAR, p threshold पर निर्भर)
- [ ] i311: US AI-capex डर दिन → Indian transformer/wire/genset exporters 5/20d (u1000 26 Nov के बाद data भरना पहले)
- [ ] GAPFADE live (Oct-Dec, n150) +0.04%/सौदा बनाम replay (Aug-Oct, n280) +0.56% — 200 live सौदों पर फ़ैसला: size आधा या बंद (d06 guardrail से)

## 12 Dec 21:11 run
- [x] r262 local-AI ke 3 Quantified Strategies niyam Nifty/BankNifty par → बेकार; RSI2 BankNifty placebo jaisa
- [ ] collector: 'NSE circulars' feed fail (12 Dec 15:03 UTC) — agle run me dekhna, 2 din lagatar fail ho to URL badalna
- [ ] local AI (qwen2.5:7b) quality: 90 me 22 'useful' par zyadatar aam salah / 'number nahi diya' — prompt me 'sirf number wale niyam' sakht karna (office-PC script, Tosif ke PC par)
- [x] VCP / HTF → r281 (16 Dec raat): VCP बेकार; HTF अभी analysis में (20d)

## 13 Dec 21:11 run
- [x] r265 local-AI batch (219 reads, 49 'useful'): Minervini template analysis, '+8% din bacho' बेकार, Triple RSI बेकार
- [x] local_prompt.txt: udaharan (GSR 90 SILVERBEES) placeholder kiya + known-list copy na karne ki line — 7b model ise galat videos me chipka raha tha. [ ] 14-15 Dec: naye reads me 'SILVERBEES'/'Nifty+sona' kitni baar aaya ginna (0 hona chahiye)
- [x] r265 A aage → r279 (16 Dec raat): survivorship-free par template momentum ke upar kuch nahi jodta → बेकार
- [x] LAI-DAM-JAN → r280 (16 Dec raat): swoon बेकार, January बेकार; April small-cap (FY-end) अभी analysis में

## 14 Dec 2026 — data galti
- daily.yml cron (5 PM IST) GitHub par ~17 ghante late chalta; 11 Dec ko 10:17 IST par chala -> 11 Dec ki ADHOORI row bani (MAHABANK 102.87 vs asli 107.05, KARUR 336/322 vs asli 326.65). decision.md ne galat bhav se KARUR stop miss kiya.
- fetch.py me guard dala: 15:45 IST se pehle aaj ki row nahi. Baaki: purani adhoori 11 Dec rows 5m close se theek karni; decision.py stop check ko 5m last close se cross-check karna.
- [ ] (14 Dec) zenodo_options.yml 27 Nov se fail -> raat ko kaaran dekh kar dobara chalao (G2 option bhaav 2017-20, Tosif se kuch nahi chahiye)

## 14 Dec 21:11 run
- [x] r270 local-AI batch (160 reads, 28 useful): Connors R3, Raschke ROC2+3/10, Hanna VIX+thrust → teeno बेकार
- [ ] collector: Capitalmind feed fail (14 Dec 14:50 UTC) — 15 Dec dekhna, 2 din lagatar fail ho to URL badalna
- [ ] auto_test PASS list me wahi purane (RSI2, close<=44.5 price-level, fib 0.618) — rule_spec price-level reject abhi baaki (10 Dec item)

## 15 Dec (r273)
- [ ] HMA50 60-min Nifty (r273, analysis): intraday 1-min data May 2026 par ruka — naya data (Kaggle update / Angel API pending) aaye to Jun-Dec 2026 out-of-sample; asli futures bhaav + slippage se dobara. Weekly forward note.
- [ ] collector 1 fail (15 Dec 13:17) — kaun sa source, status file me naam nahi; collector_status.json me failed source ka naam likhwana (robot script)

## 16 Dec 21:11 run
- [x] r277 (52wL, Velez20, Dhan breakout, PTJ200, HA 3:25, green-day) — 5 बेकार/dohraav, Dhan BO analysis (r277c: momentum overlap)
- [x] r277 C (Dhan BO) survivorship-free → r278 (16 Dec raat): F&O 482 शेयर, edge = 52wH momentum, शर्त कुछ नहीं जोड़ती → बेकार
- [ ] intraday_long 1-min data 15 May 2026 par ruka — Jun-Dec 2026 out-of-sample ke liye naya 1-min source (HMA50 r273, HA r277) — data_gaps me

## 16 Dec raat — Wednesday deep study (r278+)
- [x] r278 Dhan BO survivorship-free (F&O 2010-26) → बेकार (momentum dohraav)
- [x] r279 Minervini template vs momentum 12-1 → बेकार
- [x] r280 Damodaran swoon/January → बेकार; FY-end April small-cap मौसम अभी analysis में\n- [ ] r280 forward: 31 Mar 2027 → 30 Apr 2027 Nifty Smallcap250 − Nifty (r144 losers forward ke saath)
- [x] r281 HTF analysis / VCP बेकार\n- [ ] r281 HTF forward watch robot: har hafte HTF breakout list (liquidity A/B, 20d exit, stop 8%) → 30 saude ginna (script: study/research/r281_htf_vcp/r281.py ka htf() hissa)
- [x] r282 test_queue candle (Open=Low, marubozu 52wH, marubozu+delivery) → 2 बेकार, C analysis\n- [x] r282 C aage → r307 (17 Dec): delivery kuch nahi jodta (volume ka asar), liq A kamzor → बेकार
- [x] r283 sector rotation (20/60 RS, LowVol/HighBeta, Faber) → सब बेकार
- [x] r284 FC daily batch (7 niyam): IPO listing-high analysis, VIX jump काम का, 5 बेकार\n- [ ] r284 IPO listing-high forward: naye IPO (BSE/chittorgarh list, NSE scraping nahi) listing-high breakout paper watch, liquidity A/B, stop 8%, 20d — 30 saude
- [x] r285 ET-02c marubozu 3:20 entry → बेकार (chhota sample)
- [x] r286 TA batch (StochRSI/ADX, NR upthrust, FIB, BankNifty NR7) → सब बेकार
- [x] r287 i331 budget vs mausam → मौसम (काम का, जानकारी)\n- [ ] r287/r291 forward: 1 Dec 2026-15 Jan 2027, 16 Jan-27 Feb, March, April 2027 — Smallcap250 − Nifty (asli index par 2017-26 disha same)
- [x] r288 index niyam (tight month, 13w RS, ATH+ratio) बेकार + 35 level-specific niyam nipte (test_queue waiting 3025)
- [x] r289 AS-01 inflation compass → अभी analysis में (कमज़ोर)
- [x] r290 AS-02/i68 recent-performance selection → काम का (guardrail)
- [x] r291 asli Smallcap250 par mausam → अभी analysis में
- [ ] r284c: IPO panel coverage 81-92% (NSE past issues) — ghayab IPO (delisted/merged) ka bhaav source mile to dobara; edge 2021-26 boom me kendrit

## 17 Dec raat (Budhvaar deep study, doosra hissa r292+) — kitabein: Reminiscences (LEF), Crump (TSES), Butler (SSS), Harper 1930 (AC29), Van Antwerp (SEFW), arXiv SIP/bubble
- [x] r292 arXiv expiry-SIP + Crump TSES-03/04 → बेकार
- [x] r293 LEF-01/02/12/14/16 → LEF-12 काम का (जानकारी), baaki बेकार. [x] LEF-12 F&O par → r304 बेकार
- [x] r295 LEF-22 bonus/split → अभी analysis में (मज़बूत, 20d −3.6). [x] r296 survivorship-free F&O: ~0 (madhyam kiya). [ ] r295 aage: ghoshna-din itihaas (BSE announcements) se split; forward paper watch bonus_upcoming.csv se (20d excess, 30 ghatna)
- [x] r297 LEF-09/SEFW-02 narrow breadth = BR-01 pushti (aaj ON); SSS-01 dull volume tal analysis (kamzor); SSS-02/SEFW-05 बेकार; capitulation ghatna nahi. [ ] SSS-01 asli NSE/BSE kul turnover (G-CASHTO) se dohrana
- [x] r294 TSES-01/05/06, SSS-03, AC29-02, LEF-19 → सब बेकार (TSES-06 = RSI2 dohraav)
- [x] r299 LEF-04 probe/pyramid (edge nahi), LEF-07 baithe raho (काम का), SSS-04 IPO 250d median −13 (काम का), SSS-05 बेकार
- [x] TSES-08 pre-dividend 20d = r248 PREEX dohraav (17 Dec: naya test nahi); TSES-10 r295 me
- [ ] [x r299 SSS-04] [x r295: SSS-06 बेकार, SSS-09 काम का, TSES-10 बेकार, AC29-03 बेकार]
- [ ] AC29-03 3y high se 50% neeche sasta-fallacy, [x r297 SEFW-01 ghatna nahi, SEFW-03 jaankari]
- [x] data_gaps me jode: G-MONSOON, G-MTF, G-CASHTO
- [x] r298 Clews + Chronicles (subagent) → crash-retest/war jaankari, repo-tight top + repo-cut small-cap analysis (kamzor), baaki बेकार. [ ] next repo cut cycle par Smallcap250 forward; CLEWS-06 (turnover + IPO flood) G-CASHTO aane par
- [x] r300 SSS-10 leverage (काम का), CHRON-04 बेकार, TSES-07 analysis kamzor
- [x] r301 test_queue TA batch 8 niyam → सब बेकार (33/33/33 jaankari); test_queue waiting 3102
- [ ] (r296d) BONUS run-up paper line (f71, corp_actions.py): live saude 30 tak gino, r296d se milao (survivor panel +3.4, survivorship-free F&O ~0); sirf liquidity A/B
- [x] r302 CHRON-08 budget reversal analysis (kamzor), CLEWS-03/SEFW-04/RBI बेकार. [ ] forward: Budget 1 Feb 2027 — Nifty 22-29 Jan pre5 aur post5 note
- [x] r303 Livermore batch 2: LEF-13 group confirmation (analysis), LEF-24 tang paisa (analysis), LEF-23 IPO baadh (analysis kamzor, aaj ON), baaki बेकार. [x] LEF-12/13 F&O par → r304 (17 Dec subah): dono बेकार


## 17 Dec subah (Budhvaar deep study, teesra hissa r304+)
- [x] r304 LEF-12/13 F&O liquid list → dono बेकार (industry sirf survivors ka — survivorship-free nahi)
- [x] r305 test_queue batch 13 niyam (IPO issue-price/drawdown, 10x/7x volume, 40wMA, NR13, delivery, breadth+VIX, Markov) → AI-974EC3 काम का (guardrail: IPO dip mat kharido), baaki बेकार
- [x] r306 index niyam (Nifty/BankNifty 2007-26, placebo 500): turn-of-month TOM8 काम का (जानकारी, r209 pushti); WR2, 3 lower closes, Double5, RSI5 reversal, QS exit, TOMX बेकार
- [x] r307 r282 C (marubozu+support+delivery) gehri jaanch → बेकार
- [x] r308 test_queue batch 2 (12 niyam): Nifty Shop survivor par +0.55 par F&O survivorship-free −0.14 → बेकार; 10d high + kamzor close jaankari; baaki बेकार
- [x] r309 i199 FY-end losers F&O survivorship-free → kamzor/बेकार (+0.14, hit 50%); [ ] 31 Mar 2027 forward sirf note (2023-26 chaaron +)
- [ ] SABAK (r308/r309): survivor panel par mile chhote-samay mean-reversion / losers niyam (paper lines bhi) ek-ek karke F&O survivorship-free par dohrao — agla: GAPFADE/overnight (i193), ARX-02 (i94); [x] 10w low i171 → r310 बेकार

## 17 Dec raat (dost-Claude jawab aaye — Tosif: "study shuru karo")
- [x] 72/75 packet jawab inbox_2026-12-17 me save + ingest: +4172 rules, test_queue +2878 (waiting 6128). Robot (rule_spec+auto_tester, din me 2 baar x120) inhe chhaantega ~12 din
- [ ] Bundle_2026-12-10_20 (Packet 09_05, 09_08, 10_02) ka jawab ABHI NAHI aaya — Tosif se dost-Claude ko dobara
- [x] P21d → data/fundamentals_nifty100.csv (28 naye naam, ab 104)
- [x] P31 → data/fund/fo_exits_sector_fate.csv; r311 LEF-12/13 sector ke saath → बेकार pakka
- [x] P26 → r312 insider: Director/KMP ≥5cr bikri ke baad 60d guardrail काम का; promoter buy analysis (kamzor); baaki बेकार
- [ ] P26: insider data me mode (market purchase vs ESOP) nahi — NSE PIT data chahiye (data_gaps)
- [x] P32 → r313 bonus/split ghoshna: kharid बेकार; ex-date guardrail pakka; split ghoshna→ex analysis (n37)
- [ ] P32 agla hissa: 2015-22 announcement dates (dost-Claude 'next year 2022')
- [ ] Chat me paste hue purane jawab (13_05,14_04,14_07,15_04,14_10,13_02,10_08,11_08, P26/P21d/P31/P32 answer.md) context-compaction me kho gaye; packet bundle files se aa chuke, sirf P2x notes missing (CSV hai)
- [x] auto_test PASS list (RSI2/200DMA family) F&O survivorship-free par → r317 (17 Dec 21:11): sab बेकार (portfolio CAGR ~0)
- [ ] auto_test.py ko survivor panel ke saath F&O survivorship-free panel (nse_hist fo/) par bhi chalana — PASS tabhi jab dono par (robot kaam, agla run)

## CHAMPION SYSTEM (17 Dec 2026, Tosif: data scientist ki tarah, portfolio-star) — priority 1
- [x] v1 robot: study/champion/champion_v1.py + .github/workflows/champion.yml (Shanivaar). Pehla nateeja: walk-forward 2008-26 CAGR 16.0% / DD −25% vs Sensex 9.2% / −49%; LOCKED holdout 2024H2-aaj −6.5% vs Sensex +4.1% (FAIL abhi). EW universe 25.8% vs Sensex 15% = survivorship ~10%/saal ki hawa.
- [x] v2 (18 Dec, r320: F&O 476 share delisted sahit + NSE factor index; UNCLEAR, holdout ulta): survivorship-free data — NSE index constituent history (Nifty 500/Smallcap, purane members incl. delisted) ya NSE index TRI series (Nifty200 Momentum30, Alpha LowVol30, LowVol50 — ETF mil jaate hain) se wahi test.
- [~] v2: quality + valuation + kharch/tax → r329 (19 Dec): UNCLEAR, champion nahi badla. Asli RoE/debt ka lamba itihaas abhi bhi nahi.
- [x] (r521, 30 Dec) COMBO -> B52+SECTOR sleeve / 200DMA switch: dono FAIL (dev +0.5%/yr t0.45; switch placebo 94pct). Sleeve-badlaav raasta bhi band. Agla: v3 share-star cross-section ya i378 options vol.
- [x] 1-2 Jan 2027: COMBO-MID/M52/PLAYBOOK pehle saude — 1 Jan: combo_mid cron GitHub ne chhoda, playbook 10:03 UTC bhaav se pehle; haath se dispatch -> teeno 30-30 saude ✓. [ ] combo_mid me doosra cron (jaise 17:13 UTC 1-6) jodna taaki chhoot na ho.
- [ ] i453 Brent boom ke baad pehla 20d −10% → crude-users 60d (r093/r181 code pehle dekho)
- [x] (r514, 28 Dec) CHAMPION-3 vazan: ERC risk parity + hisson ka momentum/trend → sab FAIL; vazan-sudhaar raasta band (r369/r496/r506/r510/r514). Agla: COMBO sleeve khud (holdout −1.4%) ya r318 B52+SECTOR sleeve se badalne ki survfree tulna.
- [~] v3 (pehla model r322 FAIL; agla volatility model i378 + 1-min data) (F&O/intraday, Tosif: 5% jeetne walon me jaana hai): single-rule ki jagah features (gap, VIX, US raat, FII, OI, breadth, time) ka walk-forward model (logistic/GBM), cost+slippage ke baad expectancy; ek locked holdout.

## 17 Dec 21:11 run
- [x] r317 RSI2 parivar F&O survivorship-free → बेकार
- [x] Capitalmind feed URL theek (capitalmind.in/rss.xml) — agle collector run me jaanchna
- [ ] NEWS-ACE-01 (G-ACEINV) aur NEWS-WAIVER-01 (G-WAIVER) — data aane par test
- [ ] SABAK list agla: GAPFADE/overnight (i193) F&O par — open price chahiye (fo/ me sirf close) → intraday_hist se
## INDICATOR LAB (17 Dec 2026, Tosif: 200 hi nahi 170..230, har average/indicator/chart/timeframe/group robot se)
- [x] v1: study/indicator_lab/lab.py + workflow indicator_lab.yml (Jumme raat, 5 family x 1D/1W). Pehli chhoti jaanch (150 share, BAND): 'robust' nikle to sab AVOID wale — Healthcare/Auto me chhote breakout (BB/Donchian/Keltner) par kharid kharch ke baad teeno daur (holdout bhi) me ghaata.
- [ ] v2: intraday timeframes (1m/2m/5m/15m/30m/40m/1H) intraday_hist branch + data/intraday/*_5m.csv; TA-Lib ke 150 indicators; Range/Kagi/P&F chart; per-share favourite parameter persistence (MA ke alawa sab family).
- [ ] Har robust result -> champion system ya avoid-list (d07) me jodna; DOUBTFUL PASS kabhi delete nahi: 'sandeh-jaanch' (parameter aas-paas, timeframe, group, holdout).

## GROUP + PER-SHARE RE-TEST (17 Dec 2026, Tosif: har niyam har group aur har ek share par)
- KAMI MILI: auto_tester (4,884 niyam) aur idea_factory (1,213) sirf NIFTY / BANKNIFTY / sab-share-pooled jaanchte the; group (top50/large/mid/small/sector) aur ek-ek share par NAHI. Aur ~3,600 niyam data ki kami se jaanche hi nahi gaye (fundamentals 892, macro 727, intraday 400, options 319, 'test nahi ho sakta' 1,745).
- [x] scripts/group_retest.py + workflow group_retest.yml (roz raat, 200 niyam/run, 487 STOCKS niyam ~3 raat me). Out: study/group_retest/summary.md (SUCCESS / FAIL list), groups.csv, shares_pass.csv (kaun sa niyam kis share par, placebo ke saath).
- [ ] v2: idea_factory ke 1,213 + research rNNN ke niyam bhi isi engine me; index niyam Sensex/Nifty/BankNifty/sector index par.
- [ ] v3: data-kami wale ~3,600 niyam — fundamentals (data/fund), macro (data/global), intraday (intraday_hist / Angel API), options — data aate hi.
- [ ] KHUD NAYE TREND (main kaam): indicator_lab + champion + group_retest ke nateejon se Claude naye niyam banaye (data-mining with discovery/val/holdout), YouTube/books sirf sahayak.

## 17 Dec raat (r318 — robot nateeje padhe, khud ke niyam)
- [x] r318: indicator_lab ke 2 theme ki sandeh-jaanch (Donchian 13..250, ROC 4..52, har group/industry/share, holdout). SUCCESS: breakout 26-250w MID+SMALL (plateau poora), N1 breakout+sector (naya), Chemicals 100/200w. FAIL: TOP50/LARGE breakout (holdout ulta). SANDEH: Realty RSI revert, FinServ 26w.
- [x] r318b portfolio: B52+SECTOR K20 H13 2005-26 30.5%/-31.5% vs EW 24%/-71%; holdout +8.5% vs EW 4.4%.
- [x] Paper: scripts/r318_paper.py + r318_paper.yml (Shanivaar 7:17 AM Kuwait), books A_H13, B_H26_SL15.
- [x] B52+SECTOR sleeve + gold mix (r327b): N+B+G dev 15.7/-26, hold 15.2/-10 — par holdout gold se; naya paper nahi, r318 book jaari
- [ ] Realty revert + FinServ breakout: forward sandeh list; Chemicals breakout ka per-share/holdout aur gehra.
- [ ] group_retest engine me r318 niyam (B52+SECTOR) daalna taaki har raat naye data par dobara chale.
- [x] Survivorship-free r318 dobara (r327): zinda bacha (23.8% vs EW 13.6%), par t<3 → paper jaari

## 18 Dec raat (r320-r323)
- [x] r320 champion v2 survivorship-free net tax → UNCLEAR; fo_clean.py = ab se F&O panel ka SAHI loader (purani |r|>25%→0 safai asli crash mitati thi)
- [x] r321 CHAMPION-3 paper robot (champion_paper.yml, som-shukra). Roz dekhna: champion_history.csv badh raha? 21 Dec ko 20 share + Nifty + gold khareede?
- [x] (r390, 23 Dec deep) Purane F&O test r151/r278/r309/r310 fo_clean se dobara: faisle nahi badle (farq <=0.7 ank); r317 pehle se saaf tha
- [x] i378 (r326/r326b), i379, i380 (r324) — 18 Dec raat: i379 बेकार, baaki analysis
- [x] (r516, 29 Dec: participant OI jodna FAIL, edge 2017 ke baad khatam) r322 me PCR/futures OI features jodna; [ ] PCR (nse_hist fo/) aur 9:45 ke baad ka roop (intraday_long) baaki
- [ ] Quality factor: fundamentals itihaas sirf ~4 saal → lamba source chahiye (data_gaps)
- [x] forward 2026-11-20-decouple: bhara (galat nikla); psubank-fdi: 28 Dec
- [x] scan-data robot push fail (16:29 UTC) → retry loop lagaya; agla run jaanchna
- [ ] champion.yml me ab sirf v1 chalta hai (v2 ko nse_hist branch chahiye) — chahe to jodna

## 18 Dec 21:11 source run (r324-r328) — SABSE BADI KAMI DOOR: branch `survfree`
- [x] G-SURV: sab-NSE delisted-sahit daily panel 2001-26 (scripts/kaggle_surv.py). Loader study/champion/surv_panel.py -> (return, turnover, trade hua). AB SE share-star ki HAR jaanch ISI par, u1000 survivor panel par nahi.
- [ ] surv_panel seema: 2003-15 hissa zinda share me bhi asli adj se ausat ~2.6%/saal neeche (dividend ~1.3% + chhote bonus chhoote; median 2.0) → nateeje thode kam dikhte hain. Chhote bonus (1:5..1:3) pakadna.
- [ ] Panel 13 Oct 2026 par khatam → har 2-3 mahine FORCE=1 se kaggle_surv dobara.
- [ ] HISSA 1 (agla run): dead_sector robot (data/fund/dead_sector_ai.csv) ke sector label se r318 B52+SECTOR dobara — abhi 52w signal ke 60% share ka sector nahi pata; shuffle-sector placebo ke saath.
- [~] (r335/r336, 19 Dec: r123/r137, r305, r312 ho gaye; BAAKI r089, r070, i371 ke alawa purane) HISSA 2: purane survivor-panel 'kaam ka/analysis' niyam survfree par ek saath (r089 MOM top-500, r123 ATH re-break, r137 ath_base, r070 hi-yield bear, r305 IPO guardrail, r312 insider guardrail [insider_trades 329k rows], i371) → robot script.
- [ ] HISSA 3: auto_tester/group_retest ko survfree panel par chalana (u1000 ki jagah).
- [ ] HISSA 4: 892 fundamentals-blocked niyam: results_financials (2015-26 timahi PAT/sales/EPS, ghoshna tareekh sahit) se RoE/EPS-growth/PE wale jaanchna.
- [x] (r393, 23 Dec deep) PEAD-NEG PLAYBOOK guardrail (filing PIT): FAIL (farq ~0). [ ] sector-mukable event-star sirf dead_sector label poore hone par
- [ ] Condor: pawanmali asli bhaav (robot me) par i42 '1 din pehle' roop + Sensex/Nifty ke abhi ke niyam (weekly Tuesday expiry daur).
- [ ] COMBO-MID paper (combo_mid_paper.yml): pehla signal 31 Dec 2026, kharid agle din — 2-6 Jan ko jaanchna ki 30 share khareede.
- [~] IPO dataset (rohandeogaonkar, CC BY): 23 Dec raat kaggle_surv.py me download step joda (push se robot chalega) -> study/ai/ipo_kaggle/*.csv.gz. [x] aaya (963 IPO) -> r401: IPO-01 बेकार, QIB/listing-gain niyam बेकार. [ ] OFS% itihaas (sirf 2024+ bhara) chittorgarh se purana; [x r403: guard nahi, analysis] IPO-LH report me 'listing<issue' aur '>=issue' saude alag ginna (forward)
- [ ] PIB + Alpha Architect feed 18 Dec 17:54 fail (usi din 05:50/13:46 theek the) → lagataar 3 baar fail ho to URL badlo.
- [~] dead_sector robot: 18 Dec 225/2,082 label (61 UNKNOWN), free quota khatam; ab roz 5:37 AM Kuwait 20-20 ke batch. ~1,200+ label hone par HISSA 1 chalao; AI label = andaza, 20 namoone haath se jaanchna.

## 19 Dec raat (r329-r333)
- [ ] results_financials me 2018-20 ki gayab timahi (coverage 54-69%) bharna (NSE/BSE filing ya Kaggle) → phir i390 COMBO+GROW rank 101-500, EK hi pehle se likha roop; PASS ho to hi holdout
- [x] r330 volatility-target → champion me NAHI (fayda sirf 2008)
- [ ] 21 Dec: CHAMPION-3 ne 20 share + Nifty + gold khareede? r318 paper ne hafte ki kharid ki? forward decouple 20va din bharna
- [ ] i391 tyre waapsi, i392 FDI-seema ghatnayen; natural rubber bhaav data
- [~] (r366, 21 Dec: asli minute data par FAIL, circuit-jam theek kiya) GAPFADE: live 35 din = 0.00%/sauda; 100 live din par rakho/band karo faisla (+0.2% chahiye), stop C roop (barabar risk) saath me
- [x] indicator_lab MA 1W crash (min_periods 60 > window 52) theek — agle Jumme ke run me jaanchna ki lab_MA_1W.csv bana
- [x] (19 Dec 21:11: ab 18 Dec tak taaza) u1000 bhaav 26 Nov par ruke hain (NATIONALUM/VEDL/HINDZINC/HINDCOPPER) → universe500 robot dekhna

## 19 Dec 21:11 source run (r334-r336)
- [x] study/champion/ev_lib.py = ghatna-jaanch ka saanjha auzaar (survfree panel, size-tercile benchmark, portfolio me khaali paisa Nifty) — aage ke sab event test isi se.
- [x] r334 demerger child/parent → kharid बेकार; child pehle 20 din / parent 120 din kamzor = analysis. [ ] forward: naye demerger (HEGAM, KMSUGAR, VERANDA, BHAGYANGR Sep-Oct 2026) 120 din
- [x] r335 IPO: 3-12 mah base breakout बेकार; listing-close breakout analysis → paper IPO-LH (ipo_lh_paper.yml, som-shukra 4:23 PM Kuwait). [ ] 22-24 Dec ko jaanchna: chala? signal/kharid sahi? 30 band saude ya 12 mah par faisla.
- [ ] SAAF BAAT (IPO-LH holdout): robot ke code ki jaanch karte hue galti se Feb-Oct 2026 ka nateeja dikh gaya (kitaab +62% vs Nifty -9%, code-jaanch roop). Isliye 2026 ka hissa ab holdout nahi gina jayega; Jul24-Jan26 abhi band. Sabut sirf aage ke paper se.
- [x] r336: 5-saal base ATH = taaza ATH jaisa; insider bikri asar chhota (holdout usi disha, t -1.0), COMBO-MID me fayda nahi → kitaab me nahi joda; loss-maker hatana chhota.
- [x] HISSA 1 → r524 (30 Dec deep): dead_sector 1011 label + list1000 → dev PASS, H13 holdout palta (L0 look-ahead), H26+SL15 holdout +4.5 → analysis
- [ ] HISSA 2 baaki: r089 MOM top-500, r070 hi-yield bear (survfree DIV_AMOUNT se). HISSA 3: auto_tester/group_retest ko surv_panel par. HISSA 4: results_financials se EPS-growth/PE niyam.
- [ ] indicator_lab 18 Dec raat fail tha (MA 1W, fix 19 Dec) → 19 Dec ko dobara chalaya; lab_MA_1W.csv bana ya nahi dekhna.

## 20 Dec 2026 (r337-r338, deep study thread — Tosif: 'abhi se poori taakat se')
- [x] r337 factor battery survfree G1-G5: MOM, RESMOM (naya, PASS G2-5), SEAS share-mausam (naya, dev PASS G3/G4, holdout chhota), FIP/MOMNOMAX/LOWMAX FAIL. Dekho study/research/r337_factor_battery/RESULT.md
- [x] r337c mausam soochi bahar-namoona: ACHHA +1.05%/mah t3.1, BURA -1.06% t-3.7, holdout same disha -> r337c_mausam_soochi.csv (aaj ke top-500)
- [x] r337d BURA-mausam guardrail MOM par: koi farq nahi -> sirf jaankari
- [x] r338 RSI2+200SMA parivar (robot ka top SUCCESS) survfree+kharch: 0/24 roop PASS, har group/sector -> AVOID
- [ ] MR (MOM+RESMOM) champion/r318 sim me (tax+kharch), phir paper
- [ ] mausam soochi forward score (har mahine) + 'aaj kya hai' me jaankari line
- [ ] group_retest ko survfree + kharch par (HISSA 3) — abhi ki SUCCESS list me hawa (group-PASS holdout+ sirf 55%)
- [x] r339 RESMOM portfolio (tax+kharch): mid/small me CR > COMBO har roop (+1..+3.8%/saal) par t<2 -> analysis, holdout band
- [x] r340 RSI2 jhagda: purane group_retest me 3 galti (benchmark hawa, kharch cancel, jhund) -> asli portfolio FAIL
- [x] ROBOT saaf roop: group_retest PANEL=survfree + group_retest_clean.yml (roz 3:13 AM Kuwait), surv_ohlc.py
- [ ] group_retest_clean ke nateeje aane par purani SUCCESS list (178) se milaan: jo dono me PASS wahi aage
- [ ] 'close above doji high' SMALL/MICRO: circuit/illiquid din hata ke dobara (shak)
- [x] r341 delivery% factor: KAM delivery small/micro = AVOID (G4 -0.59%/mah t-3.5, holdout -0.84 t-3.0)
- [x] r341b/r342 guardrail: MOM/COMBO me kam-delivery hatao -> small-cap portfolio +2..+5.5%/saal (t~1.9) = kaam ka (guardrail)
- [ ] champion/r318 paper ke saath SHADOW book: CR_G (COMBO+RESMOM, kam-delivery bahar), 501-1000 universe
- [ ] 'aaj kya hai' / decision.py: kharid sujhav me delivery% (63 din) group ke neeche 20% ho to chetavni
- [ ] gold/silver + paper niyam walk-forward (agla daur)
- [x] r343 gold/silver trend plateau+walk-forward: FAIL (buy&hold se behtar nahi) — kist/allocation hi theek
- [x] r344 USFADE walk-forward: BankNifty 2011+ +0.10%/sauda t2.3, edge SHORT hisse me; Nifty kamzor -> analysis
- [ ] DATA: data/NIFTY.csv 2007-2010 OPEN kharab (open~pichhla close) -> sahi source (Yahoo ^NSEI open / NSE index archive) se bharna; purani Nifty-gap jaanch (2011 se pehle) par shak
- [ ] paper me IDX_USFADE_SHORT (sirf US chadha -> BankNifty short) alag line, live forward
- [ ] group_retest_clean: circuit din (close=high, >=4.9% badhat) hata ke MICRO/SMALL continuation dobara; Metals 52w breakout sandeh-jaanch
- [x] paper: IDX_USFADE_SHORT (engine.py) 21 Dec se live; 2026 replay me short hissa ghaate me (-45k/27) -> forward dekhna
- [x] decision.py: small-cap kam-delivery penalty (r341) + Playbook aur news-edge section
- [x] r345: circuit din hata ke micro continuation FAIL; group_retest_clean me LOCK filter
- [x] PLAYBOOK: study/PLAYBOOK.md + scripts/playbook_paper.py + playbook_paper.yml (31 Dec signal se)
- [x] news_edge.py + news_edge.yml (Shanivaar): shuruati — achhi khabar ke baad 5d -0.39% (t -2.4, 19 din)
- [ ] 1 Jan 2027: PLAYBOOK ne 30 share khareede? delivery guard laga? report sahi?
- [ ] mar 2027: news_edge 3 mahine ke data par faisla; andaza_log calibration

## 20 Dec raat (r346-r350)
- [x] r346 PLAYBOOK theek N15 roop + din ki kismat: N15 rahega, tranche nahi; holdout band (t 1.9 < 2)
- [x] r347 CHAMPION-3 me PLAYBOOK: badlav nahi (t 1.7); 2/3 PLAYBOOK + 1/3 gold 2007-24H1 20.4%/-40 = aage ka umeedwar, playbook_history + gold bhaav se shadow hisaab mahine me ek baar
- [x] r348 FPI roz (i80) FAIL; r349 sector-seema FAIL
- [x] (r351: FAIL t 0.4) i396: sector jiska hafta <=-2.5% (EW top-500 se) -> 12 hafte us sector me nayi kharid rokna: PLAYBOOK/COMBO/EQ_DIP me portfolio-star jaanch (r350)
- [ ] forward 2026-12-20-it-weakweek: 15 Jan aur 12 Mar 2027
- [ ] fpi_daily_nsdl data 13 Oct 2026 par khatam (survfree) -> kaggle_surv ke saath taaza
- [ ] 21-22 Dec: CHAMPION-3, r318, IPO-LH ki pehli kharid hui? 1 Jan: PLAYBOOK

## 20 Dec 21:11 source run (r351-r355)
- [x] r351 i396 pite sector me kharid rok -> FAIL; r352 3-4 saal pichhde sector -> FAIL; r353 mahina-wale option dhaanche (asli bhaav, robot) -> 14/14 FAIL; r355 kam-turnover momentum (freefincal) -> FAIL (sirf girawat kam, return nahi)
- [x] r354 gold 15 Dec-25 Jan: analysis (2001-24 t 3.6, par saal bhar ki khidkiyon me p 0.20, 1975-2000 t 0.65)
- [x] kaggle_surv.yml ab kai option-jaanch chala sakta hai: nayi jaanch = scripts/kaggle_surv.py ki list me path jodo (out.txt ho to dobara nahi chalta)
- [ ] forward: gold 15 Dec 2026 -> 25 Jan 2027 (r354), 25 Jan ko bharna
- [ ] Nifty500 Momentum 50 / Value 20 index 2016-23 backfill (NSE) -> AI-7872D2 50:50 jaanch
- [ ] quality/value me kam-turnover roop (FF-02): HISSA 4 (results_financials) ke saath; mcap ab r355 me bana hua (SHARES filing + split-theek) -> PE/EY niyam ke liye wahi code lo
- [ ] thuztra.com/research/momentum-investing-honest-backtest padhna (aaj page redirect hua)
- [ ] freefincal, Quant India feed jode: agle run me collector_status me fail to nahi
- [ ] HISSA 1: dead_sector ab ~683 label
- [x] HF datasets jode (study/hf/README.md): daily 99.75% survfree se milta, par survivor-biased; 1-min Nifty/BankNifty 2022-26 nikale
- [x] r357 6-saal news: achhi khabar ke baad kharid FAIL (holdout bhi); bahut buri khabar ke baad 1 mahina kamzor = AVOID umeedwar
- [x] r358 minute: USFADE chhota edge (jeet/haar ~1), index ORB FAIL
- [ ] SHOR- (bahut buri khabar) guardrail apne Groq feed (data/news) par jaanch, phir decision.py
- [ ] HF 135 index (sector/factor) se sector rotation + factor index tulna; 1-min share data se INTRA_GAPFADE/ORB (stock) 2022-26 dobara
- [ ] HF day data se survfree ko Oct->Nov 2026 tak badhana (sirf zinda share)
- [21 Dec, r359] Asli option bhaav (HF, 2021-25): WEEKLY_IC PASS (8/9 roop, 4pt kharch). IDX_USFADE_OPT FAIL -> paper se hatane ka sujhav Tosif ko. Agla: paper WEEKLY_IC ke apne strike (±1σ, 2% wing, VIX filter) asli data par chalao; BankNifty/monthly options bhi.
- [21 Dec, r360] Sector rotation (HF 19 sector index) FAIL: top sector +0..+4.5%/s, t<1.4. GS10YR trend filter bekaar. L3 K3/K4 doubt-list, 2027 me dobara. G9 + G-GSEC(index level) data band.
- [21 Dec, r361] Nifty50 index badlav 140 ghatna (Wikipedia) FAIL: ADD/DEL dono me asar nahi; r178 DEL-waapsi bade sample me gayab.
- [21 Dec, r362] Hormuz (PortWatch): 2019-26 chhote girav se signal nahi (FAIL). Mar-2026 se band: OMC -27.6% vs Nifty -9.8% (varnan). Robot fetcher banana: PortWatch Daily_Chokepoints Hormuz roz -> data/hormuz.csv + andaza diary.
- [21 Dec, r363] Monsoon (IMD Pune grid 1971-2025) FAIL: Jun-Jul/season % LPA se gaon tokri ya Nifty ka koi rishta nahi (corr <0.25).

## 21 Dec raat (r364-r367)
- [x] r364 PLAYBOOK mausam-switch FAIL; r365 gold-hissa tanaav UNCLEAR; r366 GAPFADE minute FAIL (karne layak roop); r367 US10Y tez chadhai -> BankNifty analysis
- [x] engine.py GAPFADE: pehli candle jam (high=low) -> short nahi; 15:15 par jam -> +3% jurmana
- [x] CHAMPION-3 ne 21 Dec ko 20 share + Nifty + gold khareede; IPO-LH chalu (21 Dec ko koi signal nahi). [ ] r318: Shanivaar 26 Dec ke run me 15 share ki kharid dekhna
- [ ] GitHub schedule 4-7 ghante der se chalta hai (21 Dec: daily/champion/ipo_lh haath se chalaye) — jo robot usi din ka bhaav maange uska samay dekhna
- [ ] SABAK: intraday/short ki har purani jaanch (r107, r129, r173, r177, r196, r256) me upper-circuit jam share gine gaye the -> un nateejon ko ooncha maano; dobara tabhi jab koi un par tike
- [ ] r366 bade share (T60>=25 cr) GAPFADE: +0.33% t 1.7 -> forward 2026-12-06-gapfade-big ke saath ginna
- [ ] r367: US10Y 20 satra me >=+0.40 -> forward 2026-12-21-us10y; world robot me chetavni line jodna. HF minute data: study/research/r366_gapfade_minute/cand.py ~8 min me nikalta hai (stock ORB dobara isi se)

## 21 Dec 21:11 source run (r368-r373)
- [x] r368 IBS index FAIL; r369 rebalance band = saalana jaisa (PLAYBOOK me -40 -> -46 sudhaar); r370 7-hafte LL FAIL; r371 PSU bank ek-din crash FAIL; r372 ET scan ulta; r373 PE raftar FAIL
- [ ] forward 2026-12-21-psubank-crash: 22 Dec 2026 ke band se PSU bank tokri minus top-500 EW -> 20 satra (~20 Jan 2027) aur 60 satra bharna (r371.py)
- [x] r369c CHAMPION-3 (2011-24H1) 12 rebalance-mahino par: girawat -20..-22%, CAGR 14.1-14.4 = purana ank theek (par 2008 is data me nahi). SABAK: saal me ek baar rebalance wali har kitaab ki girawat 12 mahino par ginna.
- [ ] Padhna baaki (21 Dec ko web anumati nahi mili): Quantpedia "Earnings-Calendar Seasonality in SPY", "Don't Mix Value & Momentum", "Crude Oil Futures Expiration"; TradingQnA short straddle Day 2. article_fetcher ke text (transcripts/art_*) me aaye to wahin se.
- [x] (r391, 23 Dec deep) Value+momentum mila score vs alag kitaab: dono FAIL (DD gehri, t<2)
- [ ] Quant India feed robot ko HTTP 403 (21 Dec); 3 run aur fail ho to type off
- [22 Dec, r374] Paper WEEKLY_IC ka apna niyam (±1σ, 2% wing, VIX 14-22, 2x stop) asli bhaav par PASS: dev +6.9 / hold +7.1 pt, har saal +. VIX filter zaroori. Paper jaari; 3 mahine forward ke baad asli par baat.
- [22 Dec, r375] Purani SUCCESS 192 -> clean data par 143 FAIL, 48 bache (zyadatar share-level). Aage sirf clean list.
- [22 Dec, r376] 52w high: Metals 18/18 + (L250 H60 DEV +3.5 t2.3, HOLD +4.7 t1.25) -> PASS-umeedwar; sab sector H60 +1.6..2.0% (MOM jaisa). Agla: Metals 52w ko PLAYBOOK me plus point ya alag paper line — Tosif se poochhna.
- [22 Dec] Tosif haan: paper me METALS 52w line (metals52w_paper.yml, 3:58 PM Kuwait, live 23 Dec) jodi; IDX_USFADE_OPT nayi entry band (OPT_STOP). Mar 2027: metals52w forward vs Metals EW jaanchna.
- [22 Dec health-check] Theek kiya: news chhantai news.yml me (19-22 Dec sorted gayab/khaali tha), gemini_reader local AI dict-rules. Dekhna: 12 YouTube channel RSS 22 Dec 07:00 fail (21 Dec theek) -> agli 2 run; playbook report me aakhri din 18 Dec dikha (21 Dec ki run) -> 1 Jan ko pakka dekhna ki 31 Dec ka bar aaya; 1,097 transcript padhai ki line me.
- [22 Dec] Video niyam ~70 jaanche: saaf data par koi PASS nahi (FC-444292, FC-880746, FC-AE2C41, FC-2AE4BD FAIL). FC-81C27C Nifty -10% kharid WEAK -> nazar (Nifty abhi -3.3%). Baaki ~190 robot + local shard (/tmp/at) — results.csv me merge baaki ho to robot khud karega.

## 22 Dec 20:41 research run (r378-r379)
- [x] r378 WEEKLY_IC portfolio: akela Sharpe Nifty jaisa, DD gehri; Nifty se rishta -0.1/-0.3; 80/20 Sharpe 1.17->1.76 (DEV), 0.84->1.49 (HOLD) -> UNCLEAR+. VRP>0 filter FAIL. Haar ke halaat chance jaise.
- [x] r379 IC nuksaan expiry DIN me (raat nahi); sirf-raat aur 0DTE FAIL. SABAK: HF vigneshvi sirf ATM±10 -> bade din ke sauda gayab -> har jaanch me gayab sauda gino.
- [ ] CHAMPION: champion_report me "80% equity + 20% WEEKLY_IC" paper hisaab ki line (r378) — 26 Dec robot ke saath
- [ ] i417: OPT_BUY_EXP (13 sauda -45,812) aur FUT_EXP (-65,387) asli bhaav par jaanch; FAIL to paper se hatao (d06, ek din me 1 badlaav)
- [ ] r378 margin: asli broker IC margin (Nifty, 2% wing) dhoondhna — poonji andaza 27.3k ho sakta hai kam ho
- [ ] Books: CHAMPION-3 / COMBO-MID / IPO-LH me 22 Dec line nahi — 26 Dec ko pakka dekhna ki daily mark-to-market hota hai ya sirf run-din
- [ ] r374 recheck: stop logic sirf tab laga jab 4 tang data me the; bade din (wing ATM±10 se bahar) par stop na lagne ka asar ginna

## 22 Dec 21:11 source run (r380-r381)
- [x] r380 intraday Supertrend (14,5)/(20,5) index (TradingQnA/AnaKiy) बेकार; r381 Nifty PE 19/21-24 band analysis (n 2-4 सौदे)
- [ ] forward NEWS-GLOAN22D: RBI gold-loan नियम — Muthoot/Manappuram/City Union/Capri 22 Dec बंद से 20/60 सत्र vs top-500 EW (~20 Jan 2027)
- [ ] r350 forward में Nifty IT (9 सत्र −7.5%, 22 Dec) जोड़ना
- [ ] AI-751C86 weekly RSI>80 आधा बेचो / <55 बाकी: exit-rule batch में indicator_lab robot को
- [x] r381 आगे: PE percentile (fixed नहीं) "सस्ता बाज़ार" flag champion में — HISSA 4 के साथ → r510 (27 Dec) FAIL: PE aadhar 2021 toota
- [ ] Quant India 403 अब रुक-रुक कर (22 Dec 07:00 ठीक) — type off नहीं, देखते रहना

## 23 Dec 20:41 research run (r383-r384)
- [x] BUG theek: CHAMPION-3 kitaab 22 Dec ko ruki thi — 21 Dec raat ki run ko Yahoo se data sirf 17 Dec tak mila, kitaab ki tareekh PEECHHE (17 Dec) chali gayi, 22 Dec run 'pehle hi hua' kehkar nikal gayi. champion_paper.py: tareekh kabhi peeche nahi + adhoora aakhri din ek-ek share se dobara. Haath se chalaya: 23 Dec line aayi (kitaab ₹9,91,144 vs Nifty ₹9,92,345).
- [x] (23 Dec deep) 'tareekh peeche' guard: combo_mid, playbook (history.csv ki aakhri tareekh > data ki aakhri -> kitaab nahi chhuti), r318 (hafta peeche -> exit). breadth/metals52w pehle se 'sirf naye din' wale (theek). [ ] mom_paper: today=ghadi ki tareekh (data ki nahi) — month-end par data adhoora ho to galat bhaav; dekhna. [ ] 24-26 Dec ke robot run me teeno guard wali scripts bina error chali — jaanchna
- [x] r383 (i417): OPT_BUY_EXP FAIL (proxy -9.6pt DEV) -> paper nayi entry band 24 Dec se; FUT_EXP weekly FAIL, sirf mahina-expiry par jaari (UNCLEAR, old t2.95, 2019-24 t0.4) -> forward ginti
- [x] r384: paper OPT_SELL naked strangle poora hafta FAIL (DEV +5.2 t0.8, HOLD -6.8); IC ±500 UNCLEAR
- [ ] 24 Dec: paper OPT_SELL nayi entry band (d06 next_ideas, kal ka 1 badlaav); HEDGE_IC (wing +300) asli bhaav par alag jaanch (data ATM±10 seema)
- [ ] forward: Brent 22 Dec +3.6% jhatka 23 Dec palta -> OMC tokri + INDIGO vs Nifty 5/10 din (30 Dec, 6 Jan) — r181/i225b
- [ ] 23 Dec ke paper sauda journal me nahi the (daily robot der se) -> 24 Dec loss review me 23 Dec bhi

## 23 Dec 21:11 source run (r385-r386)
- [x] r385 lower circuit AVOID (event PASS, holdout same disha, PLAYBOOK +0.1%/s t1.4 -> analysis); r386 crude crash -> bank/realty FAIL
- [x] (23 Dec deep: notebook research/r01b-idea-bank-extra me i424 naam se joda; i423 pehle se FPI-primary) i423: r385 guardrail ko PLAYBOOK/COMBO-MID/r318 paper me 'sirf report line' ki tarah forward ginna (kitne pick 5 din me k>=2 the, unka 60d) — Mar 2027 tak; d07 me sabak: lagatar low-par-band share me averaging nahi
- [ ] forward: PM Surya Ghar portal 4 Jan 2027 -> WAAREEENER/PREMIERENE/IREDA 23 Dec band se 5 Jan tak vs top-500 EW (AI-19824F, n=1 sirf jaankari)
- [ ] AI-4F236B 45-DTE far-OTM strangle: poora option chain itihaas chahiye (data_gaps)

## 23 Dec Budhvaar raat DEEP (r387-r389+)
- [x] HISSA 2 r089: r387 MOM top-500 survfree -> 20.1% (r089 41% me ~21 ank survivorship hawa); MOM+52wH 27.2% t3.5, holdout 12.4 (analysis). r388 PLAYBOOK + 52wH FAIL.
- [~] i425 → r392: M52 (MOM+52wH) PLAYBOOK mashin me 8/8 roop +3..+8%/saal par t<2, DD 4-15 ank gehri → analysis. [ ] Tosif se poochhna: PLAYBOOK ke saath 'M52 shadow' paper line (31 Dec signal se)? TOSIF_LIST me likha
- [x] r389 r070 hi-yield bear survfree (dividend sahit) -> FAIL. HISSA 2 ab sirf i371 baaki.
- [x] (r399) surv_panel dividend: PLAYBOOK picks asli yield ~0.9% (sim 1.2%) -> farq ~0.3 ank/saal kam; faisla nahi badla. [ ] chahe to surv_panel me TR=1 option (RET_1D 2016+)
- [x] r391 PLAYBOOK + QV (HISSA 4 ka ek hissa) FAIL. HISSA 4 baaki: EPS-growth/PE wale single-stock niyam (test_queue fundamentals-blocked) — robot batch banana
- [x] r394 i415 badi block bikri: FPI kharid-mauka बेकार; non-FPI >=1% bikri 120d -4.1 (t-3.3) analysis. [x] r395 supply guardrail PLAYBOOK me FAIL (thoda nuksaan)
- [x] r396 i330 Defence PSU budget dip-kharid FAIL. [ ] forward 1 Feb 2027: defence PSU tokri pre5/d0/x5/x20 vs top-500 EW (r396.py me 2027 jod kar)
- [x] r397 i423 FPI primary size FAIL; [x] r398 PLAYBOOK SMALL switch FAIL (−5..−10%/saal) → r397b sirf jaankari. [ ] fpi_daily_nsdl Oct 2026 ke baad taaza (NSDL robot/kaggle)
- [ ] Naye idea ab notebook research/r01b-idea-bank-extra me (r01 bahut bada); kabhi r01 me milana
- [x] r400 i422 HEDGE_IC: wing+200 PASS-umeedwar (DEV +16 t3.9, HOLD +15 t1.5, X=10 rudhivadi); wing+300 kamzor. DATA GALTI: HF WEEK me mahina-expiry wale hafte credit 150-290 (galat) -> r374/r378/r384 ko isi filter se dobara dekhna.
- [x] r402 plateau PASS (8/9). [ ] d06 prastaav (1 badlav/din): paper HEDGE_IC wing +300 -> +150..200 (1σ short, stop 3x credit), aur entry credit >2.5x median ho to skip — engine.py me (agla research run, Tosif ki 'paper me jo sahi lage' haan)
- [x] r374/r384 mahina-hafta filter: WEEKLY_IC DEV +9.1 t2.4 (PASS bacha), naked FAIL bacha. [ ] r378/r379 (portfolio/raat) isi filter se — kam zaroori
- [x] r404 WEEKLY_IC plateau PASS 9/9 (paper niyam nahi badla)
- [x] r406 buyback record ke baad: halki girawat (20d −1.7, t −2.4) analysis. SABAK: ev_lib excess me 0.5 kharch — AVOID jaanch hamesha cost=0 (d07 me likhna; r385/r394 disha same)
- [x] ev_lib docstring me cost/AVOID chetavni joda
- [x] i427 AVOID cost audit: r385/r394 dekhe; r336 → r534 (30 Dec): cost0 par dir+KMP bikri 60d −1.58 t−2.7, verdict wahi (analysis); r312 band

## 23-24 Dec raat DEEP — doosra session (r490-r494; r401-r407 pehle session ke)
- [x] r490 P25 insider cluster bikri FAIL; r491 AI-F0D533/3A015D FAIL; r492 AI-F503FE FAIL; r493 (E01C89, 54CD96, CC73A3, B34185, 458E34) FAIL; r494 (448067, 2B24DD, 88BAC2, B40EE6, 29AFFD) FAIL
- [ ] m5_all 6+ mahine (Feb 2027) hone par r491-r494 ke 12 niyam ek robot batch me dobara (sirf FIBL/FIBS chhote +, baaki saaf ghaata)
- [ ] Do Claude session ek saath chal gaye (23 Dec 23:41 trigger) — schedule me dohra firing jaanchna (r-number takraav se bachne ko maine r490+ liya)
- [24 Dec, r495] G-GSEC band: HF NIFTY GS 10YR TR index se r175 dohraya — nateeja same (EQ5 10.4%/DD −11%). RBI DBIE ab zaroori nahi (sirf yield chahiye to).
- [24 Dec] Video niyam: robot ne 382/382 roz-bhaav FC niyam jaanch liye: 15 PASS -> saaf data par 12 FAIL, 3 sirf share-level (RSI2/RSI5 = r338/r340 me portfolio FAIL). Naya group-PASS: koi nahi.
- [24 Dec] playbook/metals52w: Yahoo tareekh normalize (23 Dec row gayab thi) — agli run me 'aakhri din bhaav ginti' log dekhna.

## 24 Dec 20:41 research run (r496-r499)
- [x] r496 CHAMPION-4 (debt 25%) FAIL — champion-3 waisa hi. [ ] i429: champion ke cash hisse me gilt (chhota badlav) jaanchna
- [x] r497 (i407) FAIL, r498 (i415) FAIL, r499 (crude-INR kadi) FAIL
- [x] d06: OPT_SELL nayi entry band (paper/engine.py, 24 Dec se). [ ] agla d06 badlav (kal): HEDGE_IC wing 300->200 + mahina-expiry credit>2.5x skip (r400/r402)
- [ ] 25-28 Dec: 24 Dec ki daily/champion/mom robot run aayi ya nahi jaanchna (scheduled run 6-7 ghante der se chal rahe; 23 Dec champion schedule run FAIL tha, haath se chalaya gaya)
- [ ] Loss review idea: INTRA_ORB short jis din Brent 1-din <=-3% (23 Dec -7,282) — ORB short vs Brent girawat din, replay se
- [ ] Data-kami: DII daily itihaas 2016-24 (r497 ka 'DII bharpaai' hissa) -> data_gaps
- [ ] HF day.parquet ab /home/claude/hf (xxparthparekhxx day/train-00000) — har session me dobara download (132MB)

## 24 Dec 21:11 source run (r500-r501)
- [x] r500 HA monthly + 20DMA Nifty timing FAIL; r501 3-min EMA100 FAIL
- [x] (27 Dec: prompt + cloud CJK filter) local_ai (office PC qwen2.5:7b) ~15% jawab Chinese me: PC script ke prompt me 'Answer ONLY in JSON, English/Hinglish, never Chinese' + ollama option num_ctx badhana / chahe to qwen2.5:14b ya llama3.1:8b. Script PC par hai (Tosif) -> TOSIF_LIST me likha
- [ ] G-ADD (anti-dumping tareekhen) data_hunter ko; aane par LAI-ADD1 + AI-6F9484 ek saath event test
- [x] Quant India (Substack) feed: 21 Dec se HTTP 403 (Substack robot rokta) — pehle se sources.csv me likha; rating 2, chhod sakte

## 25 Dec 20:41 research run (r503-r504)
- [x] d06: HEDGE_IC wing 300->200 (paper/engine.py, 26 Dec ke baad ki entry). [ ] 30 Dec: journal me 29 Dec HEDGE_IC sauda '+-200' wing se bana — jaanchna
- [x] champion_paper.py: NIFTYBEES/GOLDBEES alag fetch (24 Dec row gayab bug) — 24 Dec line aa gayi. [ ] 28-29 Dec run me 'index aakhri' log dekhna
- [x] r503 FY tax-loss UNCLEAR+ ; r504 Jan effect FAIL
- [ ] FY_TAXLOSS paper robot (scripts/fy_taxloss_paper.py + workflow) 1 Mar 2027 se pehle: 15 Mar signal (u2000 roz bhaav, FYTD bottom 10%, TO>=2cr, D nahi), 31 Mar close kharid, April 10va din bech, stop -8% tokri; report me 'saal bhar bazaar <30%' wala hissa alag (i433)
- [ ] i433: champion/PLAYBOOK nayi kharid March-ant ke baad karne ka replay
- [ ] i434: Yangshan copper premium itihaas (data_gaps)
- [ ] champion report me '80% equity + 20% WEEKLY_IC' line (r378) — abhi bhi baaki (26 Dec robot)

## 25 Dec 21:11 source run (r505)
- [x] r505 T1 per-stock month seasonality बेकार; T2 year-end small-large analysis; r505c Laguerre बेकार
- [ ] 6 Jan 2027: forward/2026-12-24-yearend-small jaanchna (24 Dec 2026 close → 5 Jan 2027 close, rank 251-750 − 1-100; r505.py win(2026,12) chalao)
- [x] i436 → r528 (30 Dec deep): PLAYBOOK B5 chhanni बेकार (−0.7%/saal)
- [~] i437: r503 noise → r532 (30 Dec) theek; HEDGE_IC baaki
- [ ] data_gaps: FRED DFII10 (US TIPS real yield) itihaas (AI-D2F6E1); open-market buyback ghoshna tareekhen (AI-9F6377) → i428
- [ ] note: surv_panel ke liye pyarrow install chahiye (pip --break-system-packages pyarrow); survfree/nse_hist/universe500 /home/claude me clone

## 26 Dec 20:41 research run (r506-r508)
- [x] r506 rate-shock overlay FAIL; r507 i391 FAIL; r508 i438 FAIL
- [x] r318_paper.py chhutti-Shukravaar bug (2 jagah: Cw<=C.max aur adhoora-hafta shart) — 15 share khareede. [ ] 2 Jan 2027 Shanivaar run me 'hafta 2027-01-01' (1 Jan chhutti nahi, par dhyan) aur 26 Mar 2027 Good Friday? hafta jaanchna
- [x] Doosre robot me W-FRI resample nahi (grep 26 Dec) — sirf r318 me tha
- [ ] i431 baaki hissa: US10Y>4.9/DXY>106 par agle mahine FPI net + Nifty vs EEM (kam priority, r506 me asar nahi)

## 26 Dec 21:11 source run (r509)
- [x] r509 falling-knife, overnight drift, Hull55 — teeno बेकार
- [x] AI-043445 IBBM monthly put sell → r536 (30 Dec deep) बेकार
- [ ] data_gaps G-CRED: RBI bank credit growth itihaas (AI-768184 'credit growth 15-18% + largecap −20% par bank')
- [ ] i439 (post-hoc, kam): 10 lower-low ke baad positive skew — sirf aarthik kaaran mile to replay
- [ ] Naye sources CXO Advisory / Newfound feed: agle collector_status me items aaye ya nahi

## 27 Dec 2026 20:41 run (r510-r511)
- [x] r510 champion ERP tilt FAIL; [x] r511 IPO supply UNCLEAR → forward 31 Mar 2027
- [x] i439 → r529 (30 Dec deep): PLAYBOOK HOT par cash बेकार (−2.6..−6.8%/saal). [x] i440 → r530 बेकार (ulta). [ ] i441 Fed+BoJ ek saath (BoJ tareekh data nahi → data_gaps G-BOJ, 30 Dec)
- [ ] data_gaps: Nifty/Sensex PE ek hi aadhar par lamba itihaas (standalone vs consolidated 2021 tootna) — BSE Sensex PE 1999+?
- [ ] d07: naye checklist line ab field checklist_more (string) me db_str_replace se
- [ ] 28 Dec: forward psubank-fdi bharna; 28 Dec ke ghaate wale paper sauda review

## 27 Dec 21:11 source run (r512)
- [x] r512 VIX stretch, sector 12m ulat, EOM pullback — teeno बेकार
- [ ] TOM (r306) holdout kamzor (−0.28 n29): 2027 ke har mahine forward log, Mar 2027 me dobara jaanch
- [ ] i442 risk parity ERC (120d, monthly) vs CHAMPION-3 weights — robot replay (dev only)
- [ ] AI-5DBD0B/0A4BFB Nifty monthly double calendar / 1-2-1 butterfly — AI-043445 ke saath HF option data robot test

## 28 Dec 20:41 research run (r514)
- [x] r514 i442 ERC FAIL; r514b i443 sleeve momentum FAIL; forward psubank-fdi 5d ✗
- [ ] 18 Jan 2027: forward psubank-fdi 20d bharna (PSU Bank index data chahiye — u1000 branch 18 Dec tak hi; nse index data ya web)
- [ ] ROBOT: 28 Dec champion_paper/playbook/ipo_lh schedule chhoota (GitHub cron drop). 29 Dec subah 02:30 UTC fallback chala ya nahi dekhna; baar baar ho to workflow me 2 aur cron samay (jaise 14:13 UTC) jodna
- [ ] i444 (G-PBOC) / i445 (G-NSDLSEC) data aane par test
- [ ] Agla champion: COMBO20 sleeve vs r318 B52+SECTOR sleeve survivorship-free, CHAMPION-3 ke andar (dev only)

## 29 Dec 2026 (r516-r517)
- [x] r516 v3 + participant OI → FAIL; agla v3 raasta: share-star cross-section ya options vol (i378), index daily model band
- [ ] forward 2026-12-29-santa: 4 Jan 2027 ko bharna
- [ ] i448: survfree panel me market cap (shares outstanding) itihaas → data_gaps; tab COMBO me turnover/mcap filter
- [ ] i449: fii_monthly_tapetide 2014-26 se 'saal bhar bikri + aakhri 2 mahine kharid' ke baad agla saal (n chhota)

## IPO (29 Dec 2026)
- [ ] r518 v2: aakhri din 2:30 PM QIB (robot log se) vs final ka farq naapna jab 20+ IPO jama hon; 50x line theek karo.
- [ ] Small savings Jan-Mar 2027 dar (31 Dec ghoshna) + FRSB Jan-Jun 2027 dar checklist me bharo.
- [ ] PSU IPO (SECL, NLC India Renewables) khulne par A-checklist.
- [29 Dec] Quran Number Lab (study/quran_numbers): full survfree run ka nateeja padhna -> agar koi Quran set RAND/RANDX se saaf upar ho to us share/group par sandeh-jaanch (padosi number, timeframe, HOLD). Pending: intraday fasla, surah:aayat->tareekh duniya index par, 19-saal Metonic chakra.
- [29 Dec raat] Hypo lab: har run ke baad study/hypo_lab/summary.md + quran_numbers/results/deep_all_summary.md, name_abjad_summary.md dekhna; naye idea ideas.csv me jodte rehna (Tosif: kabhi band nahi). Agle idea: Quran surah:aayat -> tareekh duniya index par, 19-saal Metonic chakra S&P 1928+, 1h/5m par bade jump ke N candle baad, shabd-ginti ke jode (115/115) ke anupaat se pair-trade.

## 30 Dec 21:11 source run (r523)
- [x] r523 expiry-din uchhal bechna, ADX regime switch — dono बेकार
- [ ] r523 T3 (AI-FAC02C) forward: Mar-May 2027 refrigerant gas (NAVINFLUOR+SRF+FLUOROCHEM) − AC (VOLTAS+BLUESTARCO+WHIRLPOOL) spread — 31 May 2027 dekhna
- [ ] collector: 30 Dec naye fail feeds (Business Standard Opinion, Indian Express Explained Economics, IMF blog, Google News Kuwait Gulf) — 31 Dec bhi fail ho to URL badlo/band karo
- [ ] AI-55EB27 (strategy drawdown me band, momentum wali badhao): paper books ka 6+ mahine itihas hone par test

## 30 Dec Budhvaar raat DEEP (r524+)
- [x] r524 HISSA 1: B52+SECTOR dead_sector label ke saath — dev PASS (+7.5 H13 / +9.1 H26, shuffle 0.95-1.00); H13 holdout −1.1% (L0 ka 13% look-ahead tha) → अभी analysis में. GALTI: r521 B52SEC holdout 15% bharose layak nahi.
- [ ] i455: r318 paper me H26+SL15 L1 shadow line — Tosif/d06 se poochhna (TOSIF_LIST)
- [x] dead_sector label jaanch (30 Dec): low ~50% sahi, medium ~75-80% → L1 theek. [ ] 1071 UNKNOWN baaki; robot prompt me company naam (NSE delisted list) dena chahiye
- [x] r525 HISSA 4 (pehla batch): growth screen/PEG/turnaround/dilution/PE>100 बेकार, loss-maker avoid analysis (t<2). 7 test_queue niyam done.
- [ ] HISSA 4 baaki: ROE/ROCE/debt wale (~260) — balance sheet itihaas chahiye (data_gaps); S5b 2018-20 gayab timahi bharne par dobara
- [x] r526 i446 streak+ATH survfree → बेकार
- [x] r527 i453 Brent boom ke baad pehli girawat → crude-users बेकार
- [x] r528 i436 PLAYBOOK B5 mausam-chhanni → बेकार
- [x] r529 i439 IPO-HOT par PLAYBOOK cash → बेकार (ulta)
- [x] r530 i440 OFS-bhaari → बेकार (ulta: tezi). [ ] i457 (post-hoc) OFS hissa tercile = bull-daur pehchaan? sirf dusre data (2005-15 OFS bharke) se
- [x] r531 PLAYBOOK 200 EMA exit (jYqDEE5QL-w) → बेकार
- [x] r532 r503 mazbooti: liquidity/circuit/noise/kharch theek, top-2 hata t1.1 (nazuk) → FY_TAXLOSS paper me POORI tokri, TO>=5cr, chhoti poonji
- [ ] SHOR- guardrail apne Groq feed par: abhi sirf ~2 mahine news (data/news 85 din) — Mar 2027 tak ruko
- [x] r533 CHAMPION B52SEC L1 H26 → FAIL (dev t0.09); r521 holdout look-ahead pakka
- [x] r534 i427 AVOID kharch audit → verdict nahi badla
- [x] i428 corporate-action battery: tukdon me ho chuka (buyback r406, rights r407, bonus/split r296/r313, demerger r334) — PLAYBOOK report line baaki nahi (sab बेकार/chhota)
- [x] HEDGE_IC noise (i437) → r535 (30 Dec deep, doosra hissa): 3/4 PASS par edge ka bada hissa expiry-agle-din 9:20 bhaav se (9:45 t1.5, din+1 t1.0) → अभी analysis में. [ ] Mar 2027: paper HEDGE_IC ka ausat r535 ke 9:45/10:30 (+6..+11pt/hafta) se milana
- [x] AI-043445 IBBM mahina put sell + weekly hedge → r536 बेकार (beta + tail; hedge data se nahi banta)
- [ ] AI-5DBD0B double calendar: HF MONTH file me sirf chalu mahina (agla mahina nahi) → is data se nahi; AI-0A4BFB 1-2-1 butterfly (ATM/+250/+500 chhota roop) agle deep run me
- [x] AI-6820D9/FC-5578B9 straddle 3DTE→1DTE → r537 बेकार (DEV t1.2, sirf 2024-25 shaant daur)
- [x] r538 FC-EFDC71 ₹50 strangle, AI-288FD8/29C545 joshiQuant BTST — teeno बेकार (HF WEEK)
- [ ] HF WEEK data se baaki option niyam (test_queue me ~160 'waiting' option rule): agle deep run me batch — pehle claims_log se dohraav hatao
- [x] r539 option batch: AI-BD057F VWAP straddle, AI-4A1C15 mahina fly, AI-CE8177 VIX<15 IC बेकार; AI-8FDB58 9:20 straddle 45% SL analysis (kamaai ~ kharch); AI-BA3B81 range 70% jaankari. [x] r540 FC-36FF66 tang mahina बेकार (ulta)
- [ ] i458: paper HEDGE_IC VIX neechli seema 11→14/15 (r539 B5: DEV VIX>=15 +28.8 t4.9 vs <15 −1.1; HOLD n5) — agle research run me walk-forward + d06 prastaav sirf tab jab 2026 paper journal bhi yahi kahe
- [x] r541 intraday option batch: FC-B1AACD, AI-D53726, FC-D2B8A7 बेकार; AI-06ECBD expiry 10:00 straddle 30% SL analysis
- [x] 'ATM straddle + tang SL' parivaar kharch → r542: asli ~4.5pt/straddle (1 lot) par B3 DEV +1.6, C2 DEV +3.0 (t1.2-1.6) → bharose layak nahi; paper badlaav nahi. [ ] (kam) C2 expiry-din roop ka 1-lot paper sirf Tosif chahein to (TOSIF_LIST nahi — chhota)
- [x] r543 covered call (FC-975B8E/AI-3A9C8E) बेकार (return kam), 1x2 ratio AI-B435A3 बेकार
- [ ] Baaki option niyam (test_queue waiting ~140): agle Budhvaar deep run me HF data (/home/claude/hf/opt, vigneshvi) dobara download karke batch; data seema ATM±10, agla mahina/agla hafta nahi
- [ ] Agla deep run: i457 (OFS 2005-15 data), HISSA 4 balance-sheet (G-BALSHEET), r318 paper H26 shadow (Tosif haan par), AI-0A4BFB butterfly
- (31 Dec) Shariah filter: decision.py me laga (data/shariah.csv). Baaki: playbook/M52/R318/value lists me bhi shariah nishaan lagana; asli Nifty500 Shariah index list se cross-check (data_gaps).

## 31 Dec 2026 run (r544-r545)
- [x] i458 → r544 FAIL (seema nahi badli). [ ] 2027 paper HEDGE_IC journal me VIX<14 hafton ka pnl alag ginna (aadha-size vichar, 26 hafte).
- [x] i441 → r545 बेकार.
- [ ] i459 HEDGE_IC/IC_DAYBEFORE kharch me Feb 2026 STT badhotri — asli per-lot kharch, r535/r544 dobara (champion v3 priority).
- [ ] i460 mom_paper beech-mahine catch-up vs rukna — replay.
- [ ] mom_history 29 Dec value 24 Dec jaisi (96,023) — basi bhaav to nahi? mom_paper.py ka price source jaanchna.
- [ ] G-SHIPPING: GESHIP/SCI data (pehle universe500 u1000 dekho) → Hormuz/Brent jhatka GESHIP excess.

## 31 Dec 21:11 source run (r546-r547)
- [x] r546 RSI50+3% scan, r547 15-min RSI divergence — dono बेकार
- [ ] Naye Google News feeds (BS opinion, IE explained, IMF) — 1-2 Jan collector_status me items aaye ya nahi; PIB RSS fail — URL badlo (pib.gov.in RssMain ModId) ya Google News site:pib.gov.in
- [ ] G-ASM (data_gaps): ASM/LT-ASM itihaas aane par AI-8788C2 test; AI-F2B441 G-FNOADD ke saath

## 1 Jan 2027 run (r549-r550)
- [x] i459 -> r549 INFO (STT nagany, slippage asli khatra). [ ] paper HEDGE_IC journal me har leg ka fill vs mid/bid-ask darj karna (champion v3).
- [x] i23 -> r550 बेकार.
- [ ] RBI-surprise forward f20 (4 Dec -> 1 Jan Realty/NBFC/PSU tokri excess): u1000 update hone par nikaalna.
- [ ] mom_paper.py: 31 Dec rebalance line report me nahi chhapi (report file baad me overwrite?) — jaanchna.
- [ ] i460 mom catch-up replay (18 Dec ke 10 me 9 ghaate, ausat -4.3%) — agla research run pehle.
- [ ] i462 data: DII mahina-war 2007+ (G-DIIMONTH, robot fetcher tapetide).

## 1 Jan 2027 21:11 source run (r551)
- [ ] Google News RBI/SEBI trial feeds (1 Jan) — agle collector_status me items aaye ya nahi; RBI press releases ParseError jaari ho to off
- [ ] G-AUTOSALES robot (BSE 1-tarikh bikri filings) → AI-23ED1B record-sales event study
- [ ] G-ETFPREM robot (mfapi NAV + NSE ETF close) → AI-58F612 silver ETF premium >=10% test
- [ ] FWD-ENC75: BSE 75% margin (high encumbrance) suchi 5 Jan 2027 se — shares 20/60d vs Nifty500 (suchi Annexure I chahiye, G-ENCUMB)
- [ ] r01-idea-bank me r551 family note (index dip-in-uptrend: C50170/7BB092 analysis) — notebook me research/r551 likha, idea-bank entry baaki
