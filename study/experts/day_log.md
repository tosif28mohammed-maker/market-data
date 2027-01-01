# Day log (हर run के नतीजे; 21:11 run इसी से report बनाता है)

## 2026-11-21 (21:11 run + Tosif के साथ chat)
- Robot बना (43 sources, 4x/day), 894 items, 316 रखे
- DHAN-05 3-indicator swing: FAIL (target 35%, पिछले 2 साल -0.6%/trade) r043
- नए claims: DHAN-06..08, AS-01, AS-02, MO-01..03 (Motilal WCS 12 पढ़ी)

## 2026-11-22 02:11 (silent run)
- Robot: Rayner Teo id ठीक किया (पुरानी id spam channel थी), Forward Guidance id ठीक (@ForwardGuidanceBW). Northman/Rayner feed YouTube से खाली आता है. Failed: Moneycontrol, Korea JoongAng, 2 Reddit.
- पढ़ा (Claude, सिर्फ़ description): 14 items (Dhan 4, Groww, Ben Felix, Damodaran, Zerodha, Capitalmind, Alpha Architect, Quantpedia 2, Allocate Smartly 2). Blog pages web-fetch से permission timeout — नहीं पढ़ पाए.
- नए claims: DHAN-09..11, BF-01, AS-03, QP-01
- Test DHAN-09 NR7 breakout: FAIL (1R hit 32.6%, -1.07%/trade, control से भी ख़राब) → बेकार (r044)
- Test BF-01 Nifty ATH पर खरीद: 20 दिन में थोड़ा बेहतर, 1 साल में कम (+4.6 vs +12.0%) → analysis में (r045)

## 2026-11-22 06:11 (silent run)
- Robot: 3 failed (Korea JoongAng, 2 Reddit); transcripts 0 (RequestBlocked 7) — PC चाहिए. Books: WCS 12 ही.
- पढ़ा (Claude, titles+descriptions): 120 queue items (top 45 news + Real Vision, Compound, Forward Guidance, Damodaran, Elearnmarkets, Dhan, Fed/ECB/RBI). ज़्यादातर US/crypto राय — testable नियम नहीं. 195 new बाकी.
- नए claims: ET-01, BS-01, DHAN-12 (harmonic), DHAN-13, GOLD-01, ET-02, FG-01(बेकार)
- Test ET-01 हफ़्ते के top-10 gainers खरीदना: दौर पर निर्भर (2021-26 अच्छा, 2003-12 घाटा), +6/-6 stop/target 49.8% hit, net -0.22% → analysis में (r046)
- Test BS-01 Nifty +2.5% हफ़्ता: अगले 4 हफ़्ते +1.78% vs आम +0.79% (64% vs 60% ऊपर) → analysis में (r046)
- Test GOLD-01 gold/silver बड़ी गिरावट के बाद खरीद: मौके बहुत कम (1-6). अभी gold -33.5%, silver -64% peak से — 2013 के बाद पहली बार → analysis में, forward (r047)
- Test ET-02 rupee मज़बूत → IT पीछे: उसी महीने हाँ (-2.6%), अगले महीने नहीं (+0.5%) → बेकार (r047)
- Sources ratings: Real Vision/Compound/Forward Guidance/Elearnmarkets = 1 (राय, नियम नहीं)
- PC transcripts 2026-11-22 11:40 Kuwait: PC मिला पर yt_transcripts फ़ोल्डर इस run से जुड़ा नहीं था (connectedFolders खाली) और device_bash tool उपलब्ध नहीं — script नहीं चली; ok 0, fail 0. Tosif: scheduled task की settings में फ़ोल्डर दोबारा जोड़ें / desktop app अपडेट करें।

## 2026-11-22 18:11 (silent run)
- Robot: Motilal के 18 नए Wealth Creation Studies (WCS 13-30, 2003-08 से 2020-25) सही link (content/dam/.../wcNN.pdf) से मिल गए → books/ में text (पुराने 7 टूटे links हटाए). Reddit 2 + Korea JoongAng feeds बंद (type off; बार-बार 403/404/429). Transcripts अब भी 0 (RequestBlocked 13) — PC चाहिए.
- पढ़ा (Claude): queue के बाकी 282 items (titles/descriptions; ज़्यादातर news/राय), WCS 12 का बचा हिस्सा (sector/PSU/age/size; Theme 2008 macro — testable नहीं), WCS 30 (2020-25) highlights + valuation tables.
- नए claims: DHAN-14, DHAN-15, LM-01, MC-01, NW-01, MO-04..MO-11
- Test DHAN-14 EMA25/55 cross + RSI≥40 swing: FAIL (target 31.6%, पिछले 2 साल 24.5% और -0.66%/trade, random दिन जितना) → बेकार (r048)
- Test LM-01 लगातार 4+ हरे हफ़्ते: आगे आम से कम (+0.34 vs +0.79% 4 हफ़्ते) → बेकार (r048)
- Test MC-01 VIX एक दिन ≥10% गिरे: Nifty 5d +1.25% vs +0.22%; crisis हटाकर छोटा (+0.56 vs +0.25); VIX पहले ≥20 हो तो 20d +2.61% (69% ऊपर) → अभी analysis में (r048)
- MO-10 (Motilal Dec 2025: large caps आगे रहेंगे): अब तक फ़र्क नहीं (सब groups median ~-9%) → forward
- Source ratings: Dhan = 3 पर 4 टेस्ट fail; Motilal WCS = 4

## 2026-11-22 21:11 (daily report run)
- Robot: 62 sources, failed 0; 57 नए items (35 रखे); transcripts 0 (RequestBlocked 6, Unplayable 2) — PC चाहिए. नई किताब नहीं.
- पढ़ा (Claude): queue के 35 नए (ज़्यादातर news/मनोरंजन/PIB — काम का सिर्फ़ Sensex rejig); Motilal WCS 13, 14, 15, 16, 17 Key Findings.
- नए claims: MO-12 (RoE का बदलाव), MO-13 (WCS 15: 2005-10 में सस्ता P/E काम नहीं आया — MO-01 का उल्टा सबूत), IDX-01 (index में शामिल/बाहर), BF-01b
- Test BF-01b Nifty ATH से दूरी: >20% नीचे पर 250d +30.6% vs आम +11.4; ATH पर +4.6%; पर episodes कम → अभी analysis में (r053)
- Tosif की शिकायत (21:30): YouTube क्यों नहीं. जाँच: पुराना transcript रास्ता GitHub IP block से कभी नहीं चल सकता था; Gemini reader (21:03 बना) का पहला नतीजा save-bug से खोया, दूसरा run (21:17) — 3 videos + 1 book हिस्सा, 9 नियम ✔, फिर quota 429. नया: world scan (Gemini+Google Search, 12 विषय India/world/social) — पहली बार quota की वजह से 0; अब reader से पहले चलेगा. काम की सूची: study/ai/tasks.md

## 2026-11-22 22:15-23:15 (Tosif के साथ chat)
- Gemini ने अब तक सिर्फ़ 3 videos + WCS 12 का 1 हिस्सा पढ़ा (125 videos queue में), फिर free quota 429.
- Test (Claude, chat में): 5paisa CWA setup = 52-week high breakout + weekly vol ≥2x + RS>0 + RSI>60 (1,500 शेयर 2003-26, weekly). सिर्फ़ 52w breakout: 1 साल बाज़ार से +4.7%, stop15/target32 पर +0.52R (random +0.34R), 47% target hit, तीनों दौर में. Volume शर्त कुछ नहीं जोड़ती (3x ख़राब). RS+RSI से 52w +7.5% पर R नहीं बढ़ा → analysis में (buy-list filter), volume शर्त बेकार.
- Tosif: **पहले किताबें, YouTube बाद में.** reader बदला (books पहले, 8 हिस्से/run; videos सारी किताबें ख़त्म होने पर). नया book_finder: arXiv q-fin India papers (5 आए), Gutenberg classics (catalog 503 — अगले run), wishlist SEBI/NSE/RBI/WGC/SPIVA/UBS (Gemini quota पर निर्भर). अभी 24 किताबें/papers क़तार में.

## 2026-11-23 02:11 (silent run)
- Robot: 62 sources, failed 1 (Moneycontrol market reports), नए 8 (2 रखे); transcripts 0 (RequestBlocked). Gemini reader: 3 videos + 1 book हिस्सा (18:17 UTC के बाद नया नहीं — quota).
- पढ़ा (Claude): queue के 2 नए (मनोरंजन/US राय — बेकार); Motilal WCS 18, 19, 20, 21 Findings Summary; arXiv 1510.03704, 2012.01160, 2207.06963 (abstract+conclusion).
- test_queue (Gemini rules): AI-6F4268, AI-44FE2E, AI-BB9F9D पहले से tested → done; AI-9B587E test किया; AI-972488 blocked (segment data नहीं); बाकी fundamentals history पर pending.
- नए claims: MO-14, MO-15, MO-16, MO-17, ARX-01
- Test MO-14 मंदी में IT/Pharma/FMCG आगे: नहीं (12m: ConsDef -3.6, Pharma -3.3, IT median -1.2; सिर्फ़ 2003-12) → बेकार (r055)
- Test MO-15 पुराने तेज़ winners टिकते हैं: उल्टा (top-10 5y winners अगले 3 साल -23.8% market से) → बेकार (r055)
- Test MO-17 young कंपनियाँ: listing के 1-3 साल वाले अगले 12m -2.6% (हर दौर) → बेकार (r055)
- Test ARX-01 Nifty up-day के बाद ऊपर 55.7% vs 49.8% (+0.1%/दिन फ़र्क), पिछले 6 महीने कमज़ोर → अभी analysis में (r055)
- Notebook: r055 + r01 i85-i89. Source ratings: WCS 18=4, 19/21=3, 20=2.

## 2026-11-23 06:11 (silent run)
- Robot: 62 sources, failed 0, नए 30 (19 रखे); transcripts 0 (VideoUnplayable 2). Gemini reader आख़िरी 22 Nov 23:30 UTC (8 book हिस्से, 17 नियम; books_left 20, videos_left 127).
- पढ़ा (Claude): queue के 19 नए (news/live/US राय — testable नहीं); Motilal WCS 22 (Findings + CAP/GAP theme key findings), WCS 23 (Valuation insights: P/E, relative P/E, PEG, Payback, conclusions).
- test_queue: AI-07BCC4 tested; AI-7FFE0C = ARX-01; AI-A6C01F बेकार (perfect foresight); 3 valuation नियम blocked (Nifty PE/G-sec इतिहास नहीं), 7 नियम blocked (10 साल fundamentals नहीं), 3 blocked (पुराना mcap नहीं).
- नए claims: MO-18, MO-19, MO-20, MO-21, ARX-02
- Test MO-18 P/E बकेट (FY23-25, 12m excess): 0-10 +7.7%, 30-50 -5.4, 50-75 -8.0, >75 -4.9; median सब negative; FY25 cohort में 50-75 +3 → अभी analysis में (r056)
- Test MO-19 High RoE+growth (1y): कोई edge नहीं (+0.3 vs +0.4) → analysis (10y test नहीं हो सका)
- MO-20 PEG/Payback: Motilal ने असली future PAT लिया (perfect foresight) → बेकार
- Test ARX-02 Mid/Small पिछला महीना + तो hold: अगला महीना +2.6/+3.4 vs +0.9%, drawdown -42 vs -67, पर CAGR कम और पिछले 12 महीने उल्टा → अभी analysis में (r056)
- Notebook: r056 + r01 i90-i94. Source ratings: WCS 22=3, WCS 23=4.
- PC transcripts 23 Nov 10:24: PC मिला, पर yt_transcripts फ़ोल्डर इस run से जुड़ा नहीं था और PC shell (device_bash) नहीं मिला → script नहीं चला (ok 0, fail 0). Browser fallback छोड़ा (Gemini अब video खुद देखता है, Claude usage बचाने के लिए). Tosif: Cowork में scheduled task के लिए फ़ोल्डर दोबारा जोड़ें.

## 2026-11-23 18:11 (silent run)
- Robot: 62 sources, failed 0, नए 196 (99 रखे); transcripts 0 (RequestBlocked 12). Kal 24 Nov market holiday (Guru Nanak).
- पढ़ा (Claude): queue के 235 नए (ज़्यादातर news/live/US राय; testable: White Marubozu lists); Motilal WCS 24 (management integrity — qualitative), WCS 25 key findings (25 साल winners — survivorship list, नया नियम नहीं).
- नए claims: MO-22 (=AI-184C53), MO-21t, MO-23, ET-02
- Test AI-184C53 "Utilities/CapGoods/Realty/Metals/Telecom से दूर": median 12m -2.2% पर mean +6.4% (boom cycles), 2021-26 +18.8 → बेकार (r057)
- Test MO-21 Porter ≥3.5 उद्योग: 12m vs बाकी -3.6% (median +0.6), 51% → अभी analysis में (r057)
- Test ET-02 White Marubozu: 20d excess +0.28 (median -2.31, win 42%), placebo -0.52; 2021-26 +1.64, last 2m +2.8 → अभी analysis में (r057)
- Notebook: r057 + r01 i93 update, i95, i96. Source ratings: WCS 24=2, WCS 25=2.

## 2026-11-23 21:11 (daily report run)
- Robot: 62 sources, failed 0; transcripts 0 (RequestBlocked 12). book_finder: Gutenberg 503/timeout, नई किताब 0 (कुल 25). Gemini reader 14:40 UTC: 8 book हिस्से, 34 नियम, books_left 10, videos 0 (151 queue); 1 हिस्सा HTTP 404 (WCS 17).
- पढ़ा (Claude): test_queue के 50 waiting Gemini नियम (ज़्यादातर Motilal fundamentals वाले); Motilal WCS 26 Summary (Atoms→Bits).
- test_queue: 2 tested, 8 generic/एक-घटना → done (skip), 7 price-data से testable → pending, 33 blocked (5-10 साल fundamentals/GDP इतिहास नहीं).
- नए claims: AI-062853, AI-9197A2, MO-24
- Test AI-062853 Hurst: H>0.55 + 6m momentum 1m excess +0.87% vs आम momentum +0.51% (तीनों दौर बेहतर); H<0.45 reversion -0.08% → trend हिस्सा अभी analysis में, reversion बेकार (r058)
- Test AI-9197A2 5y CAGR winners: अगले 12m -4.5% → बेकार (r058)
- MO-24 Atoms→Bits: IT Dec21→Nov26 +156% vs +108% → अभी analysis में (एक दौर)
- Notebook: r058 + r01 i97-i99. Source rating WCS 26=3.

## 2026-11-24 02:11 (silent run)
- Robot: 62 sources, failed 0, नए 74 (47 रखे); transcripts 0 (VideoUnplayable 2). Gemini reader 23 Nov 19:29 UTC: free quota ख़त्म (429), 0 हिस्से; books_left 10, videos_left 153. Price data (u500) आख़िरी तारीख़ 2 Nov.
- पढ़ा (Claude): queue के 47 नए (Nvidia/US rally, SEBI GMP चेतावनी, NSEL settlement, PIB — testable नहीं); Motilal WCS 27 (Highlights + Consistents & Volatiles theme), WCS 28 (Conclusions + 9 Key Takeaways).
- नए claims: MO-25, MO-26, MO-25b (blocked), MO-27 (blocked)
- Test MO-25 Consistent vs Volatile sectors (WCS Dec 2022 सूची, out-of-sample): Dec22→Nov26 cons +63.9% vs vol +83.2% (median +31.8 vs +25.4); 2023 -22pp, 2024 -17pp, 2025 +7pp, 2026 +5pp; last 4m cons -4.3 vs vol -7.9 → outperform नहीं, गिरावट में बचाव → अभी analysis में (r060)
- Test MO-26 "5 में 5 साल market से आगे" → अगले साल -1.6% (hit 34%) → बेकार (r060)
- Notebook: r060 + r01 i100, i101. Source ratings: WCS 27=3, WCS 28=2.

## 2026-11-24 06:11 (silent run)
- Robot: 62 sources, failed 0, नए 55 (27 रखे); transcripts 0 (IpBlocked 6). Gemini reader 23 Nov 23:38 UTC: 8 book हिस्से, 31 नियम, books_left 6, videos_left 153.
- पढ़ा (Claude): queue के 27 नए (Nvidia rally, banking liquidity deficit, SEBI GMP, holiday — testable नहीं); Motilal WCS 29 theme (Bruised Blue Chips) पूरा; WCS 30 Highlights (winners list, नया नियम नहीं); test_queue के 30 waiting Gemini नियम.
- test_queue: 1 tested (AI-248E4C), 29 → blocked (5-20 साल fundamentals/P/E/RoE/shareholding इतिहास नहीं).
- नए claims: MO-28, MO-29, AI-248E4C
- Test MO-28 Bruised Blue Chips (बड़े शेयर 5y high से -50%): 250d +23.5% (median +10.3, win 57%) vs सब बड़े +17.4 (median +9.6, win 61%); crisis साल हटाकर median -2.5%, win 48% → बेकार (फ़ायदा सिर्फ़ crash में; Motilal का 51% CAGR hindsight low से) (r061)
- Test MO-29 Motilal की 28 Nov 2024 watchlist: 2 Nov 2026 तक -15.2% vs बाकी top100 +2.6% → बेकार (r061)
- Test AI-248E4C private vs PSU banks: private 18/25 साल आगे, पर 2021-24 PSU 4 साल लगातार आगे → अभी analysis में (r061)
- Notebook: r061 + r01 i102-i104. Source rating WCS 29=2.
- PC transcripts 24 Nov 10:24: ok 0, fail 0 (फ़ोल्डर जुड़ा नहीं / PC shell नहीं मिला)
- PC transcripts 24 Nov 15:24 (Tosif ने हाथ से चलाया, Python अब PC पर है): ok 16, fail 7+ (YouTube IpBlocked के बाद रोका). बाकी ~150 अगली बार.

## 2026-11-24 18:11 (silent run)
- Robot: 62 sources, failed 0, नए 80 (49 रखे); YouTube transcripts 0 (RequestBlocked 7). Gemini reader 14:48 UTC: free quota ख़त्म (429), 0 हिस्से; books_left 3, videos_left 173. Intraday data (m15) 2 Nov तक, m5_all 20 Nov तक.
- पढ़ा (Claude): queue के 108 नए (Nvidia/Jensen वापसी, Kospi +8%, gold 14-माह low से उछाल, Nifty-500 Q2 profit +32%, SEBI GMP — testable नहीं); PC से आए Dhan के पूरे transcripts: 11 AM Theta Trap, MTF swing scan (ScanX live), 3 intraday indicators (EMA cross + RSI, sideways में signal नहीं — generic), momentum breakout (सिर्फ़ शुरुआती हिस्सा); PR Sundar ADX, Dhan Elliott wave (सिर्फ़ description, testable नियम नहीं). test_queue के 40 waiting.
- test_queue: 8 → done (MO-26/AI-9197A2 family में पहले ही बेकार), 32 → blocked (fundamentals इतिहास नहीं).
- नए claims: DHAN-16; DHAN-08/11 transcript से पूरे हुए
- Test DHAN-08/11 11 AM Theta Trap (60 दिन intraday): ADX<20 falling वाले दिन 11:00 के बाद शांत नहीं — Nifty |move| 0.35% vs 0.27%, BankNifty quiet 31% vs 52-59% → बेकार (छोटा data) (r062)
- Test DHAN-16 MTF scan (uptrend+ADX>20 rising+RSI 55-70+vol>1.5x): h20 excess +0.09 vs control +0.28; 2R target hit 21% (last 2m 11%) → बेकार (r062)
- Notebook: r062 + r01 i105, i106. Source rating Dhan = 2.

## 2026-11-24 21:11 (daily report run)
- Robot: 62 sources, failed 0; queue में नया कुछ नहीं (सब read/dropped). Gemini + Groq free quota ख़त्म (429); Tosif link jYqDEE5QL-w Gemini पर HTTP 404. book_finder: Gutenberg 503/timeout, 0 नई किताब. books_left 3, videos_left 174.
- पढ़ा (Claude): PC के बाकी 8 transcripts — Dhan momentum setup (सिर्फ़ trend की परिभाषा), Dhan shorts (IV tool, order flow — ads), Dhan SIF launch (ad), Dhan Harmonic (DHAN-12 पहले से), Pranjal Kamra large/mid/small fund (SEBI श्रेणी नियम — पहले से मालूम), CA Rachana Ranade (turnaround short — generic; FII+DII screen).
- नए claims: ET-02b, RR-01 (blocked: shareholding इतिहास नहीं)
- Test ET-02b White Marubozu + stock>200DMA: close पर entry, -5/+10 stop/target 20d → target 40.3%, win/loss +9.2/-5.1, exp +1.20% (placebo +0.09), तीनों दौर +; पर अगले दिन open पर entry → exp +0.02% (edge सिर्फ़ रात का gap); last 2/4/6m कमज़ोर → अभी analysis में (r063)
- Notebook: r063 + r01 i96 update, i107. Source rating CA Rachana Ranade = 2.

## 2026-11-25 02:11 (silent run)
- Robot: collector 24 Nov 17:57 UTC — 62 sources, failed 0, नए 58 (30 रखे); YouTube transcripts 0 (RequestBlocked 2). Gemini reader 24 Nov 19:28 UTC: quota 429, 0 हिस्से; books_left 3, videos_left 176.
- पढ़ा (Claude): queue के 30 नए (Nvidia -9%, Anthropic IPO से नीचे, Nifty expiry पर -450, India Inc Q2 earnings, IIFCL IPO, SGB redemption, PIB IFFI — testable नया नहीं); test_queue के 3 pending (AI-48006E, AI-C62277, AI-C7791E).
- नए claims: AI-48006E, AI-C62277 (C7791E उसी में)
- Test AI-48006E blue chip div yield>3% (adj factor से dividend): 250d +2.2pp vs बाकी blue chips (53% months), 2013-20 -1.6, 2021-26 +9.3; साल-वार -21..+30 → अभी analysis में (r065)
- Test AI-C62277 PSU exclusion (utilities/metals/energy/industrials): private 2003-12 +13pp/yr, 2013-20 +10, पर 2021-26 PSU +18pp आगे → अभी analysis में (regime) (r065)
- Notebook: r065 + r01 i108, i109.

## 2026-11-25 06:11 (silent run)
- Robot: collector 25 Nov 01:56 UTC — 62 sources, failed 0, नए 54 (33 रखे); YouTube transcripts 0 (RequestBlocked 5). Gemini reader 24 Nov 23:38 UTC: 3 book हिस्से, 5 rules, फिर 429; books_left 2, videos_left 175.
- पढ़ा (Claude): queue के 33 नए (Kospi -5%/Nikkei -2.5% AI-trade डर, HPE -16%, Brent $91 Hormuz, Fed discount minutes, China funds 'trough' view, MarketSmith/Venkatraman picks — testable नया सिर्फ़ US-गिरावट→Nifty). NDTV Profit YouTube rating 1 (ज़्यादातर non-market). test_queue के 5 waiting (EP/PEP-G/PEG) → blocked (10y fundamentals नहीं).
- नए claims: NW-02, AI-C62277b, AI-248E4Cb
- Test NW-02 Nasdaq<=-2% के बाद Nifty: gap -0.52% पहले से दाम में, उसी दिन नहीं भरता; सिर्फ़ gap-down<=-0.5% पर open खरीद 5d +0.44 vs +0.17 (तीनों दौर +, cost बाद +0.19) → अभी analysis में (r066)
- Test AI-C62277b PSU vs private 12m momentum switch (4 sectors): CAGR +21.1 vs private 18.0 / 50/50 16.7 / placebo 11.4, तीनों दौर आगे, पर सिर्फ़ 16 switch → अभी analysis में; banks वाला switch (AI-248E4Cb) हमेशा-private से कमज़ोर → बेकार (r066)
- Notebook: r066 + r01 i110, i111; i109 note update.

PC transcripts 2026-11-25 10:24: ok 0 new — no device_bash; PC reachable but work folder not connected (connectedFolders empty), could not list/stage

## 2026-11-25 18:11 (silent run)
- Robot: collector 25 Nov 13:58 UTC — 62 sources, failed 0, नए 211 (113 रखे); YouTube transcripts 0 (IpBlocked 9). index_valuation.csv अब Nifty 50 PE 2015-11 से (robot ने पीछे भरा) → blocked Motilal PE/G-sec claims खुले.
- पढ़ा (Claude): queue के 239 नए (ज़्यादातर news: FII 17 दिन ख़रीद, rupee 8-महीने high, gold -13% Nov, Nasdaq futures -3%, APL Apollo -29%, SEBI KYC/AI sandbox, closing auction ढाँचा, NSE encumbrance circular). Testable नया: 8 दिन गिरावट→उछाल; closing auction policy (watch). YouTube सिर्फ़ description (transcript नहीं).
- नए claims: AI-PE-01, BS-01, PC-01
- Test AI-PE-01 Nifty PE/EY÷G-sec (2015-26): सबसे सस्ते 20% दिन अगले 1 साल +24.5% (2020 crash हटाकर +18.8) vs सब दिन +13.0; Motilal के EY/GS≥1.4, PE≤12, <0.87 avoid कभी नहीं लगे (range 0.38-0.87) → अभी analysis में; आज PE 21.0, EY/GS 0.64 (r067)
- Test BS-01 लगातार 8 down close (n11.5k): 5d excess +0.31 (placebo -0.07) cost बाद ~0; -5/+10 target 30.8% → बेकार (r067)
- test_queue: AI-D1EDA5/7292D2/CB739F/0811E2 → done. Notebook: r067 + r01 i112, i113.

## 2026-11-25 21:11 (daily report run)
- Robot: collector 25 Nov 17:54 UTC — failed 0, नए 91 (58 रखे); YouTube transcripts 0 (RequestBlocked 9).
- पढ़ा (Claude): queue के 58 नए (Nasdaq -4%/bear zone, Nifty +2% best session, gold -₹4,420, SEBI BSE200/CPSE significant indices, LG promoter 2% बिक्री, PhonePe IPO, NDTV non-market videos). Testable नया: US crash पर Nifty decoupling.
- नया claim: NW-03. Test: Nasdaq<=-2% + Nifty>=+1% (N34) 20d +3.02 vs +0.85, पर 5d -0.45 और Nasdaq<=-3% पर फेल → अभी analysis में (r068).
- Notebook: r068 + r01 i114.

## 2026-11-25 रात (Wednesday deep study, silent)
- भाग A — AI-48006Eb (r065 आगे): div yield>3% blue chips सिर्फ़ Nifty<200DMA महीनों में: 250d +9.95pp vs बाकी blue chips (N52, 73% महीने, तीनों दौर +), bull में +1.5 (2013-20 -5.5); -10/+20 stop/target: target 45.8%, exp +3.43 vs बाकी 40.3%/+1.74 → अभी analysis में (~10 असली bear दौर). आज Nifty<200DMA, 18 hi-yield blue chips (r070).
- भाग B — NW-02b: Nasdaq<=-2%+gap-down open खरीद futures cost बाद 5d +0.38 (N122), पर -1.5/+1.5 stop/target exp 0.00; आम gap-down (बिना US crash) N160 +0.57, target 52% → US वाला हिस्सा कुछ नहीं जोड़ता → बेकार (r071). VIX>=20 पर +0.86 (N55) सिर्फ़ note.

## 2026-11-26 06:11 (silent run)
- Robot: collector 26 Nov 01:56 UTC — 62 sources, failed 0, नए 72 (41 रखे); YouTube transcripts 0. book_finder: Gutenberg 503 (सब fail), नई किताब 0. world_claims.csv खाली (सिर्फ़ header).
- पढ़ा (Claude): queue के 41 नए (US 25% tariff proposal + India का जवाब, USTR Section 301, Dow 1,250 अंक नीचे से उबरा, Brent $94 Saudi हमले, copper 11-महीने low, Nifty FMCG 17 साल का best महीना, JPM S&P 8200, Lithium/Nickel ₹2,814 cr सहायता, NDTV non-market videos). Testable नया: FMCG-01.
- नए claims: FMCG-01, AI-48006Ec
- Test FMCG-01 sector का 5-साल record महीना: N35, 60d excess -2.0 (34% +), 250d -3.8; top-5% control +1.3 → बेकार (r072)
- Test AI-48006Ec div yield>3% blue chips episode-स्तर: 14 bear दौर, पहले महीने 250d +7.4pp (median +5.2), 10/14 + → अभी analysis में (r072)
- Notebook: r072 + r01 i115, i108 note. Note: universe500 daily data 2 Nov 2026 पर रुका है (robot जाँचे).
- PC transcripts 26 Nov 2026 10:24 Kuwait: ok 0 new — no device_bash, और work folder इस run से जुड़ा नहीं (connectedFolders खाली), इसलिए script नहीं चला और कोई .txt stage नहीं हुई
- 2026-11-26 (share chat): video jYqDEE5QL-w (Zerodha+Claude MCP demo) - ek hi testable baat: small-cap portfolio me 200 EMA ke neeche bahar niklo. Test (1,850 share, 2003-26): BADE/liquid share 200 EMA tootne ke baad 60d -1.8%, 120d -3.2% bazaar se peeche (har daur, t -10) = KAAM KA (exit / naya na jodo flag); CHHOTE share me ulta (+2..+4%, par median minus + survivorship) = exit niyam BEKAAR; portfolio filter: max girawat -71% -> -32% par CAGR 27.7 -> 19.6 (exposure ~55%) = sirf risk control. Baaki video (tax-loss harvesting, MCP setup) testable nahi.
- 2026-11-26 (share chat): dost-Claude spec (O'Neil/Minervini) se Base-breakout + IPO-base test, 1,850 share 2003-26, ~70k sauda: breakout win 31-35%, target(+25%) hit 22-26% (Tosif bar 40% FAIL), jeet/haar 3.0 (X1) / 5.5 (trail SMA50). Per din kamai random Trend-Template din jitni hi (0.12-0.16 vs 0.17%/din) = pivot/volume/dry-up/market filter se koi extra fayda nahi; Trend Template khud sab share se behtar (2021-26: 0.13 vs 0.08%/din). IPO-base n=524: 2013-20 achha (jeet 42%), 2021-26 kamzor (30%) = UNCLEAR. Survivorship sab ko badhata hai. Verdict: breakout ANALYSIS ME (bar fail), TT+SMA50 trail = alag trend-following idea, paper ke layak.
- 2026-11-26 (share chat): dost-Claude jawab (P1 tariff, P3 afwah, P4 WCS30) repo study/experts/friend_claude/ me; rumour_cases.csv (30 case) + tariff_exposure csv. WCS30 R12 'har saal bazaar se aage' test: 1 saal me halka behtar (median -8 vs -11), 3-5 saal me ulta kharab (N5: 3y median -53 vs -34) = BEKAAR.

## 2026-11-26 18:11 (silent run)
- Robot: collector 26 Nov 13:58 UTC — 74 sources, नए 261 (136 रखे); YouTube transcripts 0 (RequestBlocked 8). 3 नए Reddit feeds (26 Nov जोड़े) fail → type off (GitHub IP block). universe500 data 2 Nov पर रुका था क्योंकि universe1000/universe_extra workflow सिर्फ़ manual हैं → दोनों अभी trigger किए.
- पढ़ा (Claude): queue के 479 नए (titles/summary; ज़्यादातर news/SEBI recovery notices/PIB/NDTV non-market): Nifty Nov +12% (6 साल का best महीना), Nifty500 मुनाफ़ा +32% पर 75% शेयर peak से 15%+ नीचे, IT rally (rupee), sugar +14%, Realty 52wH, NSE corporate bond index futures, SEBI commodity margin review, Brent $95, BOK hike. Testable नया: BR-01, NM-01.
- Test BR-01 (r073) Nifty 52wH के पास + >=60% शेयर अपने 52wH से 15%+ नीचे: N367/13 दौर, 60d -4.65 vs अच्छी breadth +3.66, 120d -3.68 vs +6.2, तीनों दौर minus; 250d मिला-जुला; ख़बर वाली ATH परिभाषा में संकेत नहीं → अभी analysis में. 2 Nov को 36.5% (चेतावनी नहीं).
- Test NM-01 (r073) Nifty >=8% महीना: N18 12m +13.5 vs +11.3, पर crash-rebound हटाकर N11 12m -2.5 → अभी analysis में (छोटा N).
- Notebook: r073 + r01 i116, i117.

## 2026-11-26 21:11 (daily report run)
- Robot: universe500 data 26 Nov 15:19 UTC ताज़ा (u1000 का 879 शेयर); u2000 हिस्सा अभी 2 Nov पर. Gemini quota 429 (आज 3 NDTV videos पढ़े — सब काम का नहीं). Groq 429/404. Queue: new 0 (सब पढ़ा).
- Test r078 BR-01 आज: denominator bug ठीक (बिना भाव वाले शेयर गिने जा रहे थे; 18:11 का "2 Nov 36.5%" ग़लत, असली ~75%). इतिहास वही (60d -4.7 vs +3.7). आज Nifty 98.3% of 52wH + 64.3% शेयर 15%+ नीचे → caution flag चालू (अभी analysis में, 13 दौर).
- Workflow cron (universe1000/extra हर शनिवार) जोड़ना permission से रुका → Tosif से.
- पढ़ा (Claude, 21:11): queue के 77 नए titles (18:15 UTC robot): FII 18 सत्र लगातार खरीद (₹5,843 cr), JPM Nifty 29,000 end-2027 (worst 22,000), buyback सूचनाएँ, BSE Index Services को SEBI registration, NSE corp bond index futures RBI मंज़ूरी, Parliament 30 Nov. नए claims: FII-02, BB-01 (दोनों data का इंतज़ार).

## 2026-11-27 02:11 (silent run)
- Robot: collector 26 Nov 17:59 UTC — 74 sources, नए 115 (77 रखे, 21:11 में पढ़े); YouTube transcripts 0. Gemini reader 19:30 UTC: 1 video (NDTV FMCG re-rating — FMCG P/E<5y avg नियम; FMCG-01 r072 से जुड़ा, P/E इतिहास sector का नहीं), quota ख़त्म, videos_left 231, books_left 0. Queue new 0.
- पढ़ा (Claude): Gemini MpE4ymHOy-0 + test_queue के 33 waiting/pending (ज़्यादातर fundamentals/mcap इतिहास चाहिए → blocked जैसे).
- Test r080 MSCI-01 (MSCI review महीने Nifty long): Nifty +0.25% vs बाकी +1.14%, हर दौर कम, placebo sets से बुरा → बेकार.
- Test r080 ENG-01/02 (support/resistance पर high-volume engulfing): bull 20d excess -0.73, high vol से बेहतर नहीं, 2R target 28.6% (bar fail); bear short raw +1.6% (घाटा) → बेकार.
- Notebook: r080 + r01 i125, i126.

## 2026-11-27 06:11 (silent run)
- Robot: collector 27 Nov 01:56 UTC — 74 sources, नए 73 (54 रखे); YouTube transcripts 0.
- पढ़ा (Claude): queue के 54 नए titles/summary (Brent $96-97 Houthi हमला, Dollar 22-महीने high + लंबी monthly तेज़ी, Tokyo CPI 2.9% BOJ hike, BofA S&P 7800, JPM Nifty 29k + RBI 75bps hike, PL Nifty 28,561, Nifty 5वाँ weekly gain (LM-01 पहले ही tested), NDTV non-market). नए testable: RH-01, DXY-01.
- Test r081 RH-01 (RBI hike cycle शुरू): 6 cycles Sensex 250d +15.3 vs आम +14.5, placebo 45%; बैंक पीछे नहीं → बेकार.
- Test r081 DXY-01 (dollar ≥4 महीने लगातार ऊपर): Sensex 3m +6.4 vs +3.3 (2013-26 N6 +2.4), EEM 3m +0.6 vs +2.8 → India के लिए नुकसान नहीं → बेकार. अभी streak 3.
- Notebook: r081 + r01 i127, i128.

## 2026-11-27 18:11 (silent run)
- Robot: collector 27 Nov 13:58 UTC — 74 sources, failed 0, नए 281 (148 रखे); YouTube transcripts 0 (RequestBlocked 10). Gemini reader 14:32 UTC: 5 videos, 8 नियम test_queue में, quota ख़त्म, videos_left 249, books_left 0. world_claims.csv अभी भी खाली.
- पढ़ा (Claude): queue के 347 नए titles/summary (Sensex -989 IT/HDFC, crude $97-98, rupee 92.98, Nifty 4-हफ़्ते की तेज़ी टूटी, Nifty Bank 1 महीने +18%, gold/silver उछाल 15-month low से, defence +3-15%, RBI CRR 90% वापस, SEBI FPI commodity June 2027, Jefferies earnings upgrade, NDTV/RBI routine) + test_queue के 12 नए Gemini नियम. Testable नया: BNK-01, BRD-02, AI-FD88E6.
- Test r082 BNK-01 (BankNifty 21d ≥15%): 18 दौर, 250d +27.9 vs आम +15.8, Nifty से आगे +9.5 vs +4.3 (76% +); 21d सिर्फ़ 47% + → अभी analysis में (forward 20 Nov 2026 BN 64,635).
- Test r082 BRD-02 (Nifty -1% पर ≥50% शेयर ऊपर): N12, 5d +1.0 vs +0.41, 20d कम → बेकार.
- Test r082 AI-FD88E6 (sector +20% महीना = बचो): N134, 63d -0.03 vs बाज़ार → बेकार.
- Notebook: r082 + r01 i129-i131. BSE/Wockhardt single-stock tips → pending (forward watch).

## 2026-11-27 21:11 (daily report run)
- Robot: collector 13:58 UTC (74 sources, failed 0, YouTube transcripts 0 RequestBlocked). Gemini reader 14:32 UTC 5 videos, quota ख़त्म. Tosif laptop robot से 23 transcripts आए (repo में).
- पढ़ा (Claude): 23 नए transcripts छाँटे — 8 Trading Chanakya (setup वाले 5 ध्यान से), बाकी MF/gold/crypto/stock tips/PR Sundar weekly view (testable नहीं या सिर्फ़ forward). Claims: BB-01, CH-02, CH-03, CH-04.
- Test r085 BB-01 (sector close>upper BB + RS top4, signal-high entry, low-1% SL, 3R): असली NSE index N271 target 35.4% +1.22 vs random +0.57; 2R 45.7%; RS filter से फ़ायदा नहीं → अभी analysis में (breakout हिस्सा), RS बेकार.
- Test r085 CH-02 (2x volume + 10d high breakout, 6/12): +0.25 vs random uptrend +1.31 → बेकार.
- Notebook: r085 + r01 i134, i135. Sources: Trading Chanakya rating medium.

## 2026-11-28 02:11 (silent run)
- Robot: collector 27 Nov 17:57 UTC — 74 sources, failed 1 (SEBI), नए 114 (74 रखे); YouTube transcripts 0 (RequestBlocked 5).
- पढ़ा (Claude): queue के 74 नए (NSE दुनिया का 3rd exchange, Zee/Dalmia buyback, SEBI FPI commodity, Nifty best November 21 साल, FPI $16bn Nov, JP Morgan 2027 31000/22000, RBI KYC/VRR routine, PIB/IFFI बेकार). नया testable नहीं (NM-01/BS-01 पहले हो चुके); JPM-27 forward watch.
- Test r087 AI-A63247 (DXY+US10y ऊपर → gold से निकलो): gold fwd20 +0.30% बनाम +0.94%, fwd60 +2.39 बनाम +2.80 → बेकार.
- Test r087 AI-B14C35 (swing 8 दिन में +3% नहीं → बाहर): 186k trades; रुके trades रखना -1.2 बनाम निकलना -2.3 → सामान्य बाज़ार में नुकसान, पिछले 2-4 कमज़ोर महीनों में फ़ायदा → अभी analysis में.
- Robot को दिया: claims/sc_rotation_durables.py (AI-14BEFA smallcap>17% rotation, AI-CCEDA6 Consumer Durables 2y) — यहाँ Yahoo 429.
- Notebook: r087 + r01 i136, i137.

## 2026-11-28 06:11 (silent run)
- Robot: collector 01:53 UTC — 74 sources, failed 1 (SEBI फिर), नए 5. Robot script sc_rotation_durables.py fail (Yahoo ^CNXSC/Durables सिर्फ़ 1 row).
- पढ़ा (Claude): queue के 32 नए (Brent $96+ पर Sensex -990, large गिरे mid/small टिके, OPEC+ स्थिर, copper/China support, gold 15-month low से वापसी, RBI घरेलू gold 740t, dollar लंबी monthly streak, Cem Karsan S&P view, Axis LargeMidcap250 NFO, tips/live junk). नया testable नहीं (DXY/gold पहले हो चुके).
- Test r088 AI-14BEFA (universe proxy): small rel>17% के बाद भी 12m +6.95pp small आगे (आम +12pp) → बेकार (survivorship caveat).
- Test r088 Gemini swing screen (EMA20>50+Supertrend+ADX+RSI55-70+12d>5%+vol): N47k target 30.9%, net -0.04 बनाम random uptrend +0.73 → बेकार.
- Test r088 multi-tier trailing SL: fixed 5/10 से ख़राब → बेकार.
- AI-CCEDA6 → blocked (index history नहीं), data_gaps में नया gap. Notebook r088 + r01 i138-i140.

## 2026-11-28 18:11 (silent run)
- Robot: collector 13:46 UTC — 74 sources, failed 2 (SEBI, BusinessLine), नए 98 (55 रखे); YouTube transcripts 0 (RequestBlocked 7) — cloud IP ब्लॉक, laptop/PC robot ही रास्ता.
- पढ़ा (Claude): queue के 108 नए news (Nifty 4-हफ़्ते streak टूटी — crude/rupee, HSBC Nov rebound, Suzlon/KEC order, SEBI chief F&O "deepen" + pre-IPO exchange, RBI gold loan scrutiny, CRR norms आसान, BPCL refinery, Dalal St week ahead 26000-26300). 9 YouTube (Dhan, PR Sundar, Angel) transcript के इंतज़ार में 'new'.
- Test r089 MOM-12-1 (28N-P12 research papers का सबसे मज़बूत): top-500 liquid, हर महीने top 30, cost सहित CAGR 41.4% बनाम 500-EW 23.8%, 67% महीने आगे, तीनों दौर आगे; maxDD -77% (EW<200DMA filter से -45%, CAGR 36%). MOM+52wH 35.4, 52wH अकेला 27.2, low-vol 22.7 (बेकार), random 18.8. पर panel में 0 delisted stock = पूरा survivorship bias → अभी analysis में; data_gaps G-SURV.
- Test r089 ET-02 (5 दिन लगातार up >5%): 5d excess -0.08 (median -1.08) → बेकार.
- Notebook r089 + r01 i141, i142.

## 2026-11-28 21:11 (daily report run)
- Robot: collector 17:49 UTC — 74 sources, failed 2 (SEBI, Moneycontrol), नए 79 (49 रखे); YouTube transcripts 0 (RequestBlocked 3).
- पढ़ा (Claude): queue के 54 नए (PIB/IFFI/NDTV gossip बेकार; SEBI pre-IPO platform, RBI CRR आसान, Groww AI, US week ahead, gold level views). 9 YouTube transcript के इंतज़ार में.
- Test r093 CR-01 (Brent उछाल/52wH/$90 → Nifty): असर उसी दिन, आगे स्थिर edge नहीं (2008-12 दौर हावी) → बेकार. 52wH सिर्फ़ watch flag.
- r091 (time-exit + कमज़ोर बाज़ार) देखा: इतिहास में फ़र्क नहीं, सिर्फ़ पिछले 4 महीने फ़ायदा → अभी analysis में.
- Notebook r093 + r01 i148.

## 2026-11-29 02:11 (silent run)
- Robot: collector आख़िरी 28 Nov 17:49 UTC (74 sources, failed 2: SEBI, Moneycontrol). Gemini reader 19:25 UTC: videos 0 (429 quota), transcripts 2, books_left 0 (सारी किताबें पढ़ी जा चुकीं; arXiv 5 भी).
- पढ़ा (Claude): queue में सिर्फ़ 7 नए — सब YouTube (Dhan indicators/swing screener, PR Sundar options, Angel/Groww shorts) transcript के इंतज़ार में 'new' रखे. नया पढ़ने लायक कम → todo के pending tests उठाए.
- Test r095 IM-01 (P15-4 intraday momentum, सुबह दिशा → आख़िरी आधा घंटा): 3 साल hourly n723 edge नहीं, placebo से नीचे → बेकार.
- Test r095 ARX-01b (up-day के बाद futures hold + 200DMA): Nifty +0.095 vs -0.003 तीनों दौर, पर सारा फ़ायदा overnight gap में; हाल के 6 महीने उल्टा → अभी analysis में (असली futures भाव चाहिए, data_gaps G-FUT).
- Notebook r095 + r01 i88 note, i149.

## 2026-11-29 06:11 (silent run)
- Robot: collector 01:53 UTC — 74 sources, failed 0 (SEBI/Moneycontrol ठीक), नए 21 (16 रखे); YouTube transcripts 0 (RequestBlocked 2, Unplayable 2).
- पढ़ा (Claude): queue के 15 नए news (Jefferies Nifty 27000/31000 → forward watch JEF-27; Nifty500 FPI-sensitive; Korea bust; week ahead: crude, RBI policy, GDP; SEBI recovery/PIB बेकार). YouTube 8 transcript के इंतज़ार में 'new'.
- Test r096 CR-02 (todo: Brent झटके पर sector split): अगले दिन का reaction सही दिशा (OMC −0.56, ONGC/OIL +0.54) पर उसके बाद 5/20 दिन कोई स्थिर edge नहीं → बेकार. Refiner (RELIANCE/MRPL/CHENNPETRO) बड़े crude move के बाद 20 दिन +1.4-1.6 → अभी analysis में.
- Test r096 TSMOM-01 (P15-2 Nifty time-series momentum 12/6/3m): buy-hold से कम (12m CAGR 4.8 बनाम 8.9, Sharpe कम), सिर्फ़ drawdown कम → बेकार.
- Notebook r096 + r01 i150, i151.
- PC transcripts 29 Nov 10:24 Kuwait: ok 0 new — no device_bash, aur PC (hq-fin-dt02) par yt_transcripts folder is session se connected nahi (connectedFolders khaali); files dekh nahi sake.

## 2026-11-29 18:11 (silent run)
- Robot: laptop robot ने आज 13:51-14:57 Kuwait 50 नए YouTube transcripts डाले (multibagger / stock selection / fundamental analysis / swing selection — SOIC, Kushal Lodha, Upsurge, Rahul Jain, Pranjal Kamra, Groww Moneytalks, Shankar Nath आदि). Cloud collector 01:53 UTC ठीक (failed 0).
- पढ़ा (Claude, script से number/setup वाले हिस्से निकाल कर): 50 transcripts. ज़्यादातर fundamentals screens (ROCE>15-20%, sales/profit growth>15%, PE<30, D/E<1, promoter>50%, margin expansion) — पहले वाले MO-08/09/12/19, RR-01 जैसे; 10-साल fundamentals data नहीं → MB-F blocked. बाकी generic (discipline, 1:2 RR).
- नए price-testable: MB-01 लंबे base का 52wH breakout, MB-02 breakout + बड़ा volume, MB-03 near 52wH + OBV, MB-04 "दोगुना हुए शेयर 5x".
- Test r097 (liquid, 2003-26, scenario 10/7/60d): placebo hit 44.9% +0.59; MB-01 46.9% +0.88 (दौर उल्टे, 120d ख़राब) → बेकार; MB-03 OBV-down बराबर → बेकार; MB-04 = पुराना momentum (5x दावा बढ़ा-चढ़ाकर, गिरने का risk ज़्यादा) → बेकार; MB-02 लंबा base + ≥3x volume 48.6% +1.08 (2/3 दौर) → अभी analysis में (forward watch).
- पिछले 6 महीने सब breakout कमज़ोर (placebo hit 36%).
- Notebook r097 + r01 i152-i155.

## 2026-11-29 21:11 (report run)
- Robot: collector 16:10 UTC — 74 sources, failed 0, नए 129 (93 रखे); YouTube transcripts 0 (RequestBlocked 11).
- पढ़ा (Claude): queue के 82 नए news/PIB (PIB सब बेकार). काम लायक: FPI रिकॉर्ड ₹1.54L cr Nov, SBI Research: RBI 50bps hike (4 Dec), options में सावधानी, Jefferies/JM Fin दिसंबर picks, Nifty Q3 earnings 15-17%. YouTube 22 transcript के इंतज़ार में 'new'.
- Claims: FPI-01, RH-02 (RH-01 जैसा), JEF-28 (forward watch), OPT-03 (PCR/IV इतिहास नहीं).
- Test r102 FPI-01: FPI पलटाव/रिकॉर्ड महीना → Nifty 1/3/6m: placebo जैसा (f3 +2.89 vs +2.93, rank 46) → बेकार. भारी outflow महीने के बाद थोड़ा बेहतर (n16).
- Notebook r102 + r01 i159.

## 2026-11-30 02:11 (silent run)
- Robot: collector 20:54 UTC — 74 sources, failed 1 (Moneycontrol market reports), नए 29 (20 रखे); transcripts 0 (RequestBlocked 4).
- पढ़ा (Claude): queue के 42 नए (YouTube desc/Gemini notes + news). ज़्यादातर बेकार (NDTV live politics, PR Sundar ads, IPO/MF). News: Q2 GDP आज (अनुमान 7.6-7.7%), SEBI commodity margin नियम 1 Dec से, Tata Sons board 30 Nov.
- Claims: UC-01 (Dhan Fat Tail: upper circuit के बाद), DHAN-UT (UT Bot = Supertrend जैसा, पहले टेस्ट → बेकार).
- Test r104 UC-01 (2003-26, liquid, proxy band): 10%/20% circuit के अगले दिन gap-up 84/91% बार, पर open→close औसत -0.6; अगले open पर ख़रीद 5d -1.6/-2.5 net (hit 37/34%). सब दौर एक जैसे → काम का (UC के अगले दिन open पर मत ख़रीदो; पकड़े हों तो gap में बेचना बेहतर). 5% band में drift जारी (अलग).
- Notebook r104 + r01 i160.

## 2026-11-30 06:11 (silent run)
- Robot: collector 23:05 UTC — 74 sources, failed 1 (Moneycontrol market reports), नए 8 (5 रखे); cloud transcripts 0 (VideoUnplayable 3). Laptop robot ने रात 00:09-03:10 Kuwait 41 नए transcripts डाले (Buffett meetings/lectures, Peter Lynch One Up On Wall Street summaries/audiobook, Jhunjhunwala interviews, कुछ multibagger shorts, NDTV politics desc).
- पढ़ा (Claude, script से number/rule वाले हिस्से): 41 transcripts + queue के बाकी 5 (NDTV politics/SBI repeat). Buffett/Jhunjhunwala वाले लगभग सब generic/macro (बेकार); Lynch summaries से 2 price-testable.
- Claims: LY-01 (stalwart 30-50% पर बेचो), LY-02 (cyclical गहरी मंदी में ख़रीदो), LY-03 (insider buying/buyback/कम institutional — data नहीं, data_gaps G-INSIDER), RJ-01 (30%/5 महीने के बाद bull जारी — NM-01/TSMOM से covered).
- Test r105 LY-01: 12m +30..50% वाले stalwart अगले 12m बाकी stalwarts से बेहतर (-8.1 बनाम -12.0 excess, तीनों दौर) → बेचना ग़लत → बेकार.
- Test r105 LY-02: cyclical ≤50% of 3y high x12 +4.5 बनाम placebo -1.4 (दौर +5.4/+4.6/+1.2); +50DMA turn +8.5 hit72%; पर beat-share 40% बनाम 38%, median ख़राब, survivorship → अभी analysis में. Watch: ACC ASHOKA IRCON NCC RAYMOND TRIDENT.
- Source rating: Lynch summaries (Do_iLN2jUu0, aZz3X8FUAHA) ठीक-ठाक (2 testable, दोनों मामूली/fail); Buffett/Munger लंबे वीडियो + Jhunjhunwala interviews नई testable जानकारी नहीं.
- Notebook r105 + r01 i161, i162.
- PC transcripts 30 Nov 10:24 Kuwait: 0 new — no device_bash, work folder not connected (connectedFolders empty on hq-fin-dt02)

## 2026-11-30 18:11 (silent run)
- Robot: collector 08:56 UTC — 74 sources, failed 0, नए 297 (239 रखे); cloud transcripts 0 (RequestBlocked 9). Laptop robot ने 06:20 के बाद 143 transcripts डाले (Lynch/Buffett/Jhunjhunwala दोहराव + ~20 swing/intraday strategy वीडियो).
- पढ़ा (Claude): queue के 239 नए (ज़्यादातर रोज़ की news/IPO/PIB/politics — बेकार; NM-01/FMCG-01/BNK-01 जैसे पहले से टेस्ट) + strategy transcripts के rule हिस्से (script से): Impulse Pullback, Kaushik SST, Breakfast 9:20, SMA200, ETF RSI50, Supertrend 36y, 20/50 EMA, CPR, ORB.
- Claims: IP-01, MK-01, GSR-01, YT-30N (बाकी पहले जैसे/बेकार).
- Test r106 IP-01 (2003-26, liquid, 36k trades): मूल नियम hit 29% → बेकार; 'clean candle' filter control जैसा. Variant आधा target + stop first-low-3%: hit 56.8%, avg +1.59 net/~3 दिन, तीनों दौर +, placebo ~46%/-0.2 → अभी analysis में (मज़बूत), पर survivorship + last2m -0.37.
- r106 MK-01 (Nifty100 proxy): '100% accuracy' = stop नहीं; random दिन भी 98.6%; market से -9.7 → बेकार.
- r106_gsr GSR-01: 80 पार करना अकेला बेकार (n19 ≈ आम); ≥90 analysis. आज GSR 84.3.
- Source rating: Harsh & Apoorva (4, पूरे नियम), Quant Yogi (3). Jhunjhunwala/Buffett/Lynch दोहराव — कुछ नया नहीं.
- Notebook r106 + r01 i163-i165.

## 2026-11-30 21:11 (report run)
- Robot: laptop robot ने 18:11 के बाद 28 नए transcripts डाले (swing/multibagger/Jhunjhunwala clips). Queue में 'new' 0. Cloud transcripts अब भी RequestBlocked.
- पढ़ा (Claude, script से rule हिस्से): 28 transcripts. नया testable सिर्फ़ 2: ENV-01 (Envelope 200SMA±14%), ETF-28 (28 SMA momentum). बाकी पहले से टेस्ट (52wH+EMA, ORB, EMA cross) या generic multibagger.
- Test r109 ENV-01 (2003-26, top100 liquid, 4643 signals): band target hit 64.8%, avg +15.6 net पर 274 दिन, हारे −33%, market से पीछे; +20% target पर random large-cap दिन जितना ही (79.5% vs 77.3%) → बेकार.
- Source rating: Hemant Jain envelope (2, पूरा नियम पर बेकार), FIRE in India ETF-28 (3, test बाकी), Dhan 52wH (1, पुराना). Multibagger/penny/Jhunjhunwala clips 0.
- Notebook r109 + r01 i168, i169. (Research stream ने आज r107 GAPFADE filter FAIL, r108 OPEC दिन UNCLEAR भी किए.)

## 2026-12-01 02:11 (silent run)
- Robot: collector 20:10 UTC — 76 sources, failed 3 (Moneycontrol market reports + 2 नए YouTube: Harsh & Apoorva, Quant Yogi — URL watch-link था). ठीक किया: दोनों अब youtube_channel id (UCNKyZaaHYoAZVUuDlLOTc8w, UCDeQXYq0RViBQEnNSZOxEWQ; feed 15 entries चलता है). Cloud transcripts 0 (RequestBlocked 6).
- पढ़ा (Claude): queue के 182 नए (62 Google News 'Nifty best November' दोहराव, ET/Mint/BS/CNBC/NDTV, RBI/SEBI/PIB/NSE/BSE). ज़्यादातर बेकार/पहले से टेस्ट (NM-01, FPI-01). नया testable: LOCK-01 (IPO lock-in unlock).
- Test r111 ETF-28 (Nifty/BankNifty 2007-26): hit 91-100% सिर्फ़ घाटे में न बेचने से; CAGR 4.3/8.3 बनाम buy&hold 9.5/12.2, DD −47/−52%; plain 2-close hit 33-38% → बेकार.
- Test r112 LOCK-01 (865 IPO 2010+): unlock के बाद गिरावट नहीं (post10 +0.4..+1.3); unlock से पहले 10 दिन excess −0.8/−0.9 (median −2..−2.8, t −2.3/−2.6) बनाम placebo + → अभी analysis में (listing-drift confound, survivorship, listing date proxy).
- Source rating: Google News Nifty → 1 (दोहराव). FIRE in India ETF-28 → 2 (पूरा नियम, बेकार).
- Notebook r111, r112 + r01 i169 (बेकार), i170 (LOCK-01).

## 2026-12-01 06:11 (silent run)
- Robot: collector status अब भी 20:10 UTC वाला (नया run नहीं आया); queue में 'new' 0, नए transcripts नहीं. इसलिए test_queue (251 waiting) से data-वाले नियम उठाए.
- Test r113 AK-10W (Pro Trader Aakash, F&O 10-हफ़्ते low reversal; 2003-26, top200 turnover proxy, 23k signals): A (5% SL/15% TP) target hit 27%, avg +0.59 बनाम random +0.93 → बेकार. B (2×ATR + 2-हफ़्ते low trail) +1.45 बनाम +0.90, पर 2021-26 +0.88 बनाम +1.23, Nov23-now +0.06 बनाम +0.37 → edge पुराना, अब नहीं → बेकार.
- Test r114 TB-15S (TradBuilder, Nifty/BankNifty 15-min उल्टे-रंग range short, 1:3; Aug-Nov 2026): gross +1..5 pts, cost 0.03% के बाद net −0.007..−0.034%, 3R target 0-6.5% → बेकार (सिर्फ़ 4 महीने data).
- test_queue: 11 rows done (AI-F99935, 9313DC, 3727BF, EF2D14..DB62BF). Source rating: Aakash 2, TradBuilder 1.
- Notebook r113, r114 + r01 i171, i172.

- PC transcripts 01 Dec 2026 10:24: ok 0 new — no device_bash, work folder not connected (connectedFolders empty on hq-fin-dt02); Tosif: re-connect yt_transcripts folder to the task

## 2026-12-01 18:11 (silent run)
- Robot: collector 07:41 UTC — 78 sources, failed 0, नए 180 (139 रखे); cloud transcripts 0 (RequestBlocked 9). Laptop robot ने 06:11 के बाद 147 नए transcripts डाले (ज़्यादातर option selling/buying, Buffett/Lynch दोहराव). Gemini ने इनसे test_queue में आज 90 नियम डाले (330 waiting). Friend-Claude के 9 video batch (284 नियम) आए — rules_friend_batches.csv.
- पढ़ा (Claude): queue के 235 नए (news/IPO/rupee/gold/Delimitation — ज़्यादातर बेकार; Quant Yogi के 3 backtest वीडियो → laptop_links_pending). Friend batches की dedup: 56 videos में से ज़्यादातर पहले से claims/test_queue में; नए testable उठाए.
- **गलती पकड़ी (r113, आज 06:11):** fno_10wk_low.py में raw close को adj-scaled high/low के साथ मिलाया था (पुराने सालों में adj/close 0.75 → नकली signals 23k). ठीक करके दोबारा चलाया: AK-10W B (2×ATR + 2-हफ़्ते low trail) अब random से बेहतर 2013 के बाद (2021-26 +0.82 vs +0.24, Nov23+ +0.03 vs −0.70), A target hit 28%. Verdict बेकार → **अभी analysis में** (win 34%, bar से नीचे). बाकी ni_common scripts जाँचे (r085, marubozu, nr7, mb_breakout, pead, r089, r101...) — सब adj close सही इस्तेमाल करते हैं; सिर्फ़ r113 में bug था.
- Test r115 CH-03b (MTF pullback reclaim, 39k signals): 2R hit 37% (2021-26 34.5%), random uptrend से edge सिर्फ़ 2003-12 → बेकार. TC-RSI (RSI 60/40): per-day random से बुरा → बेकार. TC-SEL (हर शेयर का पिछला 1000-candle backtest PF≥2/win≥57% देखकर चुनना): 2021-26 में चुने हुए न-चुने से बुरे → बेकार (overfit).
- Test r116 PW-TRAP (AI-5683C0/AEAD66, पिछले हफ़्ते low/high trap, daily proxy): T1 hit 45% पर cost के बाद avg −0.07 (long) / −0.40 (short) → बेकार.
- Source rating: Trading Chanakya → 2 (4 setups बेकार).
- Notebook r115, r116 + r01.

## 2026-12-01 21:11 (report run)
- Robot: collector 16:36 UTC — 78 sources, failed 0, नए 327 (204 रखे); cloud transcripts 0 (RequestBlocked 13).
- पढ़ा (Claude): queue के 204 नए (news/RBI/SEBI/PIB/block deals/auto sales/IPO) → ज़्यादातर बेकार/दोहराव. नया testable: RUP-01 (रुपये का मज़बूत महीना). Dhan '9:30 reversal trap' + 'top gainers→15 min ORB' पुराने ORB tests जैसे (test_queue में). Block deal (SoftBank/Paytm/Lenskart) drift — block deal इतिहास का non-NSE source चाहिए (data gap).
- Test r120 RUP-01 (2007-26, 231 महीने): USDINR ≤−1.5% महीने (n29) के बाद Nifty 3m +4.45 बनाम सब +2.44, 6m +8.24 बनाम +5.10; तीनों दौर में +; BankNifty 6m +11.5 बनाम +7.0. placebo p 0.13, n छोटा, FPI confound → अभी analysis में. Forward: Nov 2026 मज़बूती, Nifty 25,607 (27 Nov) से Feb/May 2027.
- Notebook r120 + r01 i183.

## 2026-12-02 02:11 (silent run)
- Robot: collector status अब भी 16:36 UTC (1 Dec) — नया run नहीं; queue में 'new' 0; नए transcripts नहीं. इसलिए test_queue (328 waiting) से data-वाले नियम उठाए.
- Test r122 (2003-26, u1000+u2000, liquidity D हटाकर, cost 0.25%, placebo के साथ):
  - AI-D5BC93 golden cross (50/200 EMA): 60d excess +0.02 बनाम पहले से uptrend वाले +0.89, 120d +1.04 बनाम +1.92; +10%/−7% target hit 45.5% = random 45.6% → बेकार.
  - AI-B7BE50 50EMA pullback bounce: 60d +0.52 बनाम extended uptrend placebo +1.90; target hit 48.0% बनाम uptrend random 47.1% → बेकार (trend ही काम करता है, bounce entry कुछ नहीं जोड़ती). AI-0DD284 (सिर्फ़ 50EMA के ऊपर ख़रीदो) = filter, edge नहीं.
  - AI-57E509 डर (VIX 1y 90th pct या breadth<15%) के बाद volume-spike +3% शेयर: 20/60/120d excess −0.48/−0.53/−0.48 बनाम बिना-डर वाले spike +0.04/+0.41/+1.30 → बेकार.
- Source rating: 7ASY4PtZUTQ/7sZwr9waTGY वाले चैनल → 1 (आम indicator नियम, बेकार).

## 2026-12-02 06:11 (silent run)
- Robot: collector का 00:40 UTC cron नहीं चला (GitHub देरी, आख़िरी 16:36 UTC 1 Dec) → workflow_dispatch से चलाया. queue 'new' 0, नए transcripts नहीं → test_queue से price-data वाले नियम.
- Test r123 AI-5BFF5D (Groww KE1YPxoCiwg; 5y+ base के बाद पहला monthly ATH close, 2003-26): n320, 250d excess +16.6 बनाम fresh-ATH +0.5; 2R (stop = breakout माह low, median risk 25%) hit 54%, avg +20.8; हर दौर + (Nov23+ +4.3). पर पिछले 24 माह signals (n15) x60 −4.6, stop चौड़ा, survivorship → **अभी analysis में**. AI-13F158 (weekly नाकाम-कोशिश के बाद ATH) +3.5 बनाम no-fail +10.5 → बेकार.
- Test r124 AI-170144/AI-7C69F9 (855 IPO 2010+): 68% IPO पहले साल 30% गिरते, पर 30% गिरावट पर ख़रीद 250d excess −8.9 (बड़े IPO −19.2) बनाम day-1 +11.7 (बड़े +0.4) → बेकार; 20 दिन रुकना भी बेकार.
- Source rating: Groww YouTube → 3 (एक setup analysis में).
- Notebook r123, r124 + r01 i185, i186.

## 2026-12-02 21:11 (report run, 1x/day नया schedule)
- Robot: collector 14:26 UTC — 78 sources, failed 0, नए 195 (90 रखे); cloud transcripts 0 (RequestBlocked 13, पुरानी समस्या — laptop robot से आते हैं). Gemini AI manager 17:59 पर चला (test_queue 324 waiting). robot_claims.csv अलग से नहीं — वही काम Gemini → test_queue.csv/rules_ai.csv कर रहा है.
- पढ़ा (Claude, सिर्फ़ titles/summary): queue के 397 नए (ज़्यादातर news/IPO/RBI auctions/PIB) → read. नए claims: NFTY-STRONG (best month), DHAN-CAM (Camarilla), QP-USELEC, NSE-ENCUMB (data नहीं).
- Test r127 (i117 का विस्तार): Nifty ≥8% महीना crash के बाद (n9) 3m +9.8 (p0.02); ATH के पास n3 कमज़ोर; EW universe ≥10% महीना n46 3m +15.8 बनाम +8.4, तीनों दौर → अभी analysis में. Nov 2026 Nifty (ATH से −12%) बीच का.
- Test r128 Camarilla (293 शेयर, h1, 3 साल, 189k trades): fade नुकसान, breakout cost बाद ~0 → बेकार. Dhan note अपडेट (7 fail).
- Notebook r127, r128 + r01 (i117 update, i190).

## 2026-12-02 22:30 (Wednesday deep study, silent)
- Test r130 (todo 'not found' — dost-Claude event calendar): RBI policy दिन Nifty |चाल| 0.80% बनाम आम दिन 0.86 (n114, 2008-26), VIX-implied straddle proxy −0.11%/दिन (hit 34%); FOMC अगला India दिन proxy −0.08 (n149); BankNifty भी वैसा → RBI/FOMC दिन straddle **बेकार** (आम दिनों जितने शांत). Budget full दिन Nifty 1.40% / BankNifty 2.26% (आम से ~1.6-2x), proxy + पर n18 और असली event IV नहीं → **अभी analysis में**. RBI cut दिन open→close −0.66 (n22) सिर्फ़ note. 4 Dec RBI: hike दिन औसत Nifty −0.22, BankNifty −0.28 (n25).
- Test r129 (dost-Claude P15 #1, #3): 52wH top-30 6 माह hold CAGR 27.6 बनाम EW 23.8 (MOM12-1 36-41) → **बेकार**. Overnight-momentum: top-OVN शेयर कुल return में bench जितने (stock चुनना बेकार), पर हर दौर overnight +5.5%/माह और intraday −5.8 (tug of war सच). असली h1 (Nov23-26): gap-up 2-8% में high-OVN वाले short open→close net +0.27 (win 54%, W2.55/L2.44) बनाम low-OVN −0.20 (t5, हर साल वही दिशा; last6m +0.16 बनाम −0.09) → GAPFADE filter के रूप में **अभी analysis में** (2026 YTD high bucket −0.11; paper बदलाव सिर्फ़ forward के बाद).
- r129d: paper INTRA_GAPFADE के 346 सौदे (Aug-Nov, stop वाले) OVN rank से — low +0.50%/सौदा, mid +0.58, high +0.65 (high में SL कम 31% बनाम 41%); live सौदों में उल्टा (high +0.17 बनाम low +0.51). Paper नियम में low-OVN सौदे भी फ़ायदे में → **paper नहीं बदला**, filter analysis में ही.
- Test r131 (AK-10W B regime/tier split): बाज़ार<200DMA में तीनों दौर control से बेहतर (+2.66/+1.03/+1.84 बनाम +1.01/+0.39/+0.47), ऊपर वाले regime में कमज़ोर; tier से फ़र्क नहीं. पर साल-वार ऊबड़ (2008, 2011, 2015-16, 2025 घाटा; 2009/2020 बड़ा), median महीना −0.68, Nov23+ win 34% → **अभी analysis में** (bar नहीं).
- Test r132 (test_queue daily swing): HA 50EMA breakout +0.75 बनाम random +1.41; 21EMA pullback 2R hit 26% net −0.80 (594k सौदे); HA+Stochastic hit 21% (2021-26 −0.55); Supertrend flat-base mid/small T10 hit 35.7% (random से थोड़ा बेहतर पर Nov23+ hit 28%, net −0.40) → चारों **बेकार**.
- Test r133 (15-min 9/21 और 7/21 EMA cross, m15 3 माह + h1 3 साल, शेयर+index): net ≈0 → **बेकार**. test_queue में 11 rows done (313 waiting).
- Test r135 (BF-01b episode-स्तर): पहली बार ATH से −10/−15% पर ख़रीद 250d आम दिन से बुरा (Sensex +11.4/+6.7 बनाम +14.5; Nifty +3.7/+8.3 बनाम +11.4), −20% बराबर, ≥30% बेहतर पर सिर्फ़ 2-4 episode → **बेकार** (r053 का day-level नतीजा crash-तले दिनों से फूला).
- Test r134 (DHAN-12 Harmonic Gartley/Bat, zigzag 5/8% बिना look-ahead, 2003-26): Gartley T1 hit 48-49% (rr 1.1) avg −0.06/+0.28 net बनाम non-harmonic control −0.24/+0.06 — ratio-फिट हल्का बेहतर पर cost बाद ≈0; Bat hit 35% → **बेकार**.
- Test r136 (MO-21 + MO-25 bear filter): Nifty<200DMA वाले 65 महीनों में Consistent sectors +0.27pp/माह (t1.9), Porter-hi +0.64 (t1.8), तीनों दौर +; bear में Porter पर switch: CAGR 24.2 बनाम 22.7, maxDD −58.5 बनाम −68.8 → **अभी analysis में** (छोटा, in-sample सूची).
- Test r137 (r123 AI-5BFF5D आगे, संकरा stop): 5y+ base monthly ATH breakout −10%/+20% hit 50.3% (दौर 65/51/48), avg +4.84 (W +19.7 / L −10.2) बनाम fresh-ATH 43.7% +3.05; 2×ATR/2R 48% +4.27; Nov23+ 44% +2.95 (Nifty>200DMA में 45.6%); पर Jun 2025 से n11 hit 27% (बाज़ार के साथ) → **अभी analysis में (मज़बूत)**; अगला: paper watch list robot.
- r139 (afwah I01-I32, 17 शेयर-cases): इनकार के बाद 5 दिन median −3..−4% (Nifty से), अफ़वाह सच निकली हो या झूठ; n छोटा → कोई नियम नहीं, सिर्फ़ checklist data.
- Test r138 (Hurst filter + momentum portfolio): MOM12-1 top-30 CAGR 41.4% → Hurst>0.55 के साथ 28.5%; MOM6 36.4 → 30.8 → **बेकार**.
- Test r140 (ET-01 weekly top-10 gainers + regime/breadth): अच्छे regime में 60d mean + पर median हर दौर −5..−7 (Nov23+ −5.2) → **बेकार**.
- Test r141 (YouTube 1wDAhDZUP3k के 7 नियम): Morning Star 2R hit 27.5% (+0.66 बनाम random +2.35); Inverse H&S +3.14 बनाम same-geometry random +4.59; Fibonacci pivot R1 breakout intraday −0.65; RSI 60→80 win 28.5%; Confluence (RSI60+5d vol+R1) win 32%, last6m −1.07 → सब **बेकार**. 5paisa 19 Nov के 5 tips (CIPLA/GAIL/HDFCBANK/SUNPHARMA/SBIN) paper/tips.csv T019-T023 में (score only). test_queue 297 waiting.
- Test r142: 200DMA pullback (top-100) +0.4..0.7 बनाम random large-cap +1..2.6; Chartink unusual-volume gap breakout random से बुरा; out-of-favour sector filter −4.9pp (उल्टा hot sectors +32) → तीनों **बेकार**. test_queue में 9 और done (duplicates r097/r106).
- Test r143 (IP-01 + bull regime filter, AI-67CEA8): Nifty>200DMA में win 58.5% (+1.37) बनाम नीचे 53% (+0.71) पर बाज़ार से excess नहीं बढ़ता; Jun 2025 से उल्टा (bull 51.6% +0.19, bear 56.3% +0.99) → filter **बेकार**, IP-01 analysis ही.
- Test r144 (tax-loss वापसी, AI-F9E7EF): 31 मार्च (FY अंत) को 12m losers decile अगले महीने +1.75 excess बनाम बाकी महीने −0.67 (p 0.025, तीनों दौर +, hit 57%) पर crash-साल हावी — उन्हें हटाकर +0.78 बनाम −0.73, median −0.3 → **अभी analysis में (कमज़ोर)** (forward 31 Mar 2027). Dec-end (US नियम) India में उल्टा: Jan −1.43, hit 17% → **बेकार**.
- Test r145 (VIX ऊँचा → option selling, VRP): India VIX 2008-26 हर bucket में implied > अगला realized (VIX 18-22 +3.2, 22-30 +4.8 vol-pts); ATM straddle-sell proxy VIX 18-30 पर +0.65..+0.89%/माह (win 65%), VIX≥20 हर दौर +; VIX>30 पर tail बढ़ता → **अभी analysis में** (proxy; असली option भाव से जाँच बाकी). आज VIX 16.
- खोज: nse_hist branch के fo/ (2010-26) में रोज़ का Nifty/BankNifty futures close + कुल CE/PE OI है → G-FUT और PCR इतिहास की कमी दूर (data_gaps अपडेट करना).
- Test r146: (A) ARX-01 असली futures पर — Nifty up-day के बाद अगला दिन +0.065 बनाम −0.027 (हर दौर), BankNifty diff +0.15; net +0.04/+0.07 प्रति दिन, पर last12m उल्टा → **अभी analysis में** (stale-price शक ख़त्म). (B) PCR percentile extremes → **बेकार**. आज Nifty PCR 1.47 (250d सबसे ऊँचा).
- Test r147 (F&O OI build-up वर्ग, 343 शेयर 2010-26): long build-up / short covering / OI-flat वाले up-days 20d excess −0.98/−0.94/−0.76 (एक जैसे); short build-up −0.50 बनाम OI-flat −0.41 → **बेकार** (OI कुछ नहीं जोड़ता).
- खोज: nse_hist branch में deliv/ (2008-26 रोज़ का delivery qty) भी है. Test r148 (5x delivery ATH breakout, AI-36083C/31C2FB): आम (कम-delivery) ATH breakout से थोड़ा बुरा (+1.1/+1.9/+2.7 बनाम +1.7/+2.9/+2.9), +30% hit 13-26%; large-cap retest से फ़र्क नहीं → **बेकार**.
- Test r149 (i166 OPEC+ दिन gap बनाम open→close): Brent गिरने वाले 13 फ़ैसलों में upstream (ONGC/OIL) दिन भर और गिरे (oc −1.09, 31% ऊपर), OMC gap +1.1 → **अभी analysis में (कमज़ोर, n छोटा)**.
- Test r150 (r089 momentum का survivorship-free check, F&O 482 शेयर delisted सहित, futures भाव 2010-26): MOM12-1 top-20 CAGR 13.5 बनाम EW 8.9 (+4.6pp/साल, तीनों दौर +3..+6), survivors-only +4.4 → **अभी analysis में (मज़बूत)** — पर बड़े शेयरों में edge ~+4-5pp, r089 का +17.6 बढ़ा-चढ़ा था.
- Test r151 (survivorship कितना फुलाता है): F&O 482 शेयर (delisted सहित) में 3y high के ≤50% वाले शेयर 12m excess −2.62 (median −10) बनाम सिर्फ़ आज बचे शेयर +1.31; जो गायब हुए −11.7 → 'गहरे गिरे ख़रीदो' **बेकार**, i162 (Lynch cyclical) analysis से बेकार में. सबक: हमारे u500 panel पर contrarian नतीजों में ~4pp/साल haircut.
- Test r152 (ARX-02 असली NSE index 2016-26, cash 6%): पिछला महीना + हो तभी hold — Midcap150 CAGR 14.3 (DD −19) बनाम B&H 16.7 (−39); Smallcap250 12.4 (−26) बनाम 14.6 (−56) → **अभी analysis में** (जोखिम कम, return कम). data/indices/index_valuation.csv में 203 NSE indices का close/PE मिला (factor indices में 2016-23 gap).
- Test r153 (असली NSE index): Smallcap250 12m में Nifty से ≥17pp आगे → अगले 12m small−Nifty −2.7 (31% +) बनाम 0-10pp पर +14.3 → AI-14BEFA **अभी analysis में** (r088 proxy का उल्टा; पर 2-3 दौर). Midcap/Smallcap/Next50 PE percentile timing → **बेकार**. आज small rel12 +9.3 (signal नहीं).
- AI-CCEDA6 (Consumer Durables index structural outperformance): असली index (2020-26) साल-वार ±20pp, 2y rolling सिर्फ़ 60% आगे → **बेकार**.
- Test r154 (gold/silver macro, AI-11A5A5/6CF6E6/FD3E10, 2000-26): copper कमज़ोर पर silver उल्टा आगे; dollar कमज़ोर पर gold आम जितना; gold की 20-30% गिरावट के बाद 12m peak-पास से कम → तीनों **बेकार**.
- Test r155 (AI-BC359C BankNifty short-covering rally): अगले 20 दिन +0.82 बनाम long build-up rally +1.97 और आम +1.13; 2021-26 में उल्टा +1.7 → **बेकार**.
- **रात का सार (2 Dec Wednesday deep study, 22:30-23:35):** 33 parts r129-r161. काम के / analysis (मज़बूत): r137+r157 लंबे-base ATH breakout संकरा stop (hit 50-55%, survivorship-free पर भी सही; paper watch script scripts/ath_base_watch.py), r158 EW बड़ा महीना + breadth thrust survivorship-free पर भी सही, r150 momentum survivorship-free (+4.6pp/साल F&O में, r089 का +17.6 बढ़ा-चढ़ा), r145 VIX 18-30 option selling (proxy), r146 futures autocorr (असली). नया data मिला: nse_hist branch fo/ (Nifty/BankNifty/stock futures close + OI + CE/PE OI 2010-26) और deliv/ (delivery 2008-26), data/indices/index_valuation.csv (203 NSE indices). बड़ा सबक: r151 — हमारे u500 panel पर 'गिरे हुए ख़रीदो' नतीजे survivorship से ~4pp/साल फूले (i162 बेकार किया). बाकी ~20 नियम बेकार (YouTube patterns/indicators, Harmonic, OI build-up, delivery breakout, gold macro...). test_queue 285 waiting.
- Knowledge Bank बना: study/knowledge/README.md + 9 group files (621 Gemini नियम, duplicate हटाकर, हर नियम का test status/नतीजा) — scripts/knowledge_bank.py (robot में जोड़ना बाकी).
- Test r156 (Supertrend+pivot R1/P, RS zero-line cross, Chartink pre-breakout): सब random uptrend दिन जितने या बुरे → **बेकार**. test_queue 280 waiting.
- Test r157 (r137 survivorship-free, F&O delisted सहित): लंबे base के बाद monthly ATH breakout base≥60m n53 avg +6.5 (−10/+20), hit 55%, 120d excess +3.6 (पहले लिखा +8.9 bug था — EW benchmark में गैर-मौजूद शेयर 0 गिने; ठीक किया); base≥36m n116 +5.7 / 52%; सिर्फ़ बचे शेयर लगभग वही → **r137 पक्का (analysis-मज़बूत, bias नहीं)**. ath_base_watch अब base≥36m भी दिखाता है.
- Test r158 (survivorship-free F&O): EW ≥10% महीना (n12) अगले 3m +8.1 (83% ऊपर) बनाम आम +2.5 → r127 सही; breadth thrust T95 (44 events) Nifty f20 +2.05 बनाम +0.84, f60 +4.13 बनाम +2.56 → i28 सही (दोनों analysis-मज़बूत). 6 Nov 2026 भी T95 event — forward.
- (गलती पकड़ी 23:40) r157/r158 पहले रन में F&O EW benchmark bug (गैर-मौजूद शेयर की return 0); ठीक करके दोबारा चलाया. r150/r151 पर असर नहीं (दोबारा चलाकर जाँचा, वही नंबर).
- Test r159 (i116 पतली तेज़ी, survivorship-free F&O): Nifty 52wH के पास पर ≥50% F&O शेयर 15%+ नीचे → Nifty f60 −2.0 (36% ऊपर) बनाम अच्छी breadth +2.75 → **अभी analysis में** (सही दिशा, ~14 दौर). आज share 53.8%, Nifty high-पास नहीं.
- Test r160 (research-paper factors, survivorship-free F&O quintiles 2011-26): सिर्फ़ 12-1 momentum हर दौर में + (+0.6%/माह spread, t 1.4); low-vol और MAX 2021-26 में उल्टे, 52wH घटकर ~0, 1m reversal कुछ नहीं → momentum **analysis (मज़बूत)**, बाकी **बेकार**.
- Test r161 (9:20 sector heatmap top gainer/loser, m5 59 दिन): long −0.22, short +0.08 → **बेकार** (sample छोटा).

## 2 Dec रात — Wednesday deep study (दूसरा run, 23:45 Kuwait से)
- Test r162 (AS-03 equity-curve on/off, survivorship-free F&O 2011-26): momentum top20 13.5%/DD −32.9 → अपनी curve<SMA6 पर cash 11.8/−23.8 (DD हर दौर कम), पर SMA10 9.1/−47.0 और SMA12 8.1/−42.5 उल्टे; EW और random पर भी CAGR घटा → **बेकार** (parameter पर टिका).
- Test r163 (test_queue के 5 daily नियम, u500 2004-26): 50EMA breakout पर छोटी candle/कम volume वाले उल्टा *बेहतर* (−0.78 बनाम −1.41 20d); कम-volume dip के बाद breakout ≈ control; high-volume लाल candle का low/high टूटना ≈ base rate; हर 5 दिन पिछड़े शेयर काटना ग़लत (अगले 5 दिन losers +0.08, winners −0.30); pullback में Healthcare 52wH ≈ बाकी sectors → पाँचों **बेकार**. test_queue 269 waiting.
- Test r164 (IPO-01 / AI-541783, u500 1049 IPO 2006-25, listing-day close proxy): week-1 buy → 1 साल में DD avg −27% (बाकी शेयर −24), 40% IPO −30% तक गिरे (बाकी 34%); 12m excess median −11, सिर्फ़ 40% बाज़ार से आगे. बड़े IPO (ऊँचा turnover): mean −1.5 (control +5.3), median −12.7, beat 39%, हर दौर median नीचे; 60/120/250 दिन रुककर ख़रीदना भी बुरा (−5/−10/−13) → **अभी analysis में** ("बड़े IPO से दूर रहो" सही दिशा; issue price/delisted IPO नहीं — असली नतीजा और बुरा हो सकता).

## 3 Dec 21:11 run
- Robot: collector 78 sources, 332 new/191 kept, Business Standard fail; Gemini quota 429 (videos_ok 0, transcripts 1), 1004 laptop transcripts baaki → reader me Groq-only fallback joda.
- Test r167 (AI-5D8178/BE2690 ORB + 3-point daily trend + discount/premium open, m5 F&O 75 din): long +0.00%/trade win 36.6%, short +0.07% win 40.9%, plain ORB +0.04 → **बेकार**.
- Test r168 (AI-1F6188 rel vol ≥5x + >1%, u500 2003-26): 20d excess −0.52 vs placebo −0.42 → **बेकार**. r168b: 250d high + rv≥5 → +0.61 (rv1-2 +0.04), 3/4 daur + → **अभी analysis में**.
- test_queue: 37 judge (4 test, 15 blocked fundamentals, 8 blocked options, 8 generic/known).

## 4 Dec 21:11 run
- Robot: collector 78 sources, 442 new/294 kept; Business Standard RSS fail → Google News (site:business-standard.com) feed par badla; YouTube transcripts GitHub se RequestBlocked (laptop robot de raha). Gemini 429 (quota), Groq chal raha — aaj 133 naye claims test_queue me.
- test_queue 40 judge: 6 test, 14 blocked (FII daily/option chain/central-bank gold/index VWAP), 20 one-off levels/exchange info/known parivar.
- Test r172: (A) Nifty BB(20,2) alert-candle — long +0.05% win25% tgt22%, short +0.13% win20%, placebo ~0 → **बेकार**; (B) gap-up + 9:30 tak high na tute short +0.04%, 2021-26 −0.01 → **बेकार**; (C) FII record mahina — same-month corr 0.59, agle mahine −0.05 → **बेकार** (Nov 2026 akela ≥1 lakh cr); (D) 5-min PDH breakout +0.004% → **बेकार**.

## 5 Dec 21:11 run
- Robot: collector 78 sources, 0 fail (102 new/72 kept); YouTube transcript GitHub se RequestBlocked (laptop robot de raha). Reader: 30 transcripts + 8 book hisse, 172 rules (Gemini videos 0 — quota), transcripts_left 1346, books_left 48.
- test_queue 36 judge: 4 test, 10 blocked (fundamentals/PCR/LBMA), 6 backtest-method (sim me pehle se), 16 known/generic.
- Test r176: (A) AI-6938B1 stairstep +0.88%/trade, win 21% (placebo +0.50) → **बेकार**; (B) AI-0E92B9 weekly box breakout stop-mid 2R: target 42%, +1.56 vs random +1.10, har daur aage → **अभी analysis में**; (C) AI-C4CDB1 GSR≥100: 2 daur, dono silver +43% 6m → analysis (GSR 82.8); r176c AI-8C5362 silver Sep-Oct seasonal −0.25 → **बेकार**.

## 6 Dec 21:11 run
- Robot: collector 78 sources, 0 fail (101 new/80 kept); YouTube transcripts GitHub se RequestBlocked (14) — laptop robot de raha. Aaj pehle wale session ne r177/r178 kiye.
- test_queue 20 judge: 4 test, 8 blocked (PCR/participant F&O/block deal/capacity), 8 exchange-info/ek-share level → done. 560 waiting.
- Test r179: A VIX<200DMA crash risk kam (2021-26 0.8% vs 11.7%) → **अभी analysis में**; B monthly RSI<40 (n1) बेकार; C rally ke baad pehla gap-down buy बेकार; D monthly RSI 60-65 breakout बेकार.

## 7 Dec 21:11 run
- Robot: collector 78 sources, 0 fail (303 new/239 kept); reader: Gemini quota khatam, Groq 11 transcripts (3 fail), 37 rules; transcripts_left 1581, books_left 48.
- test_queue 45 judge: 3 test (9 claims), 11 options blocked, 8 Supertrend parivar (known), 9 one-off/generic, 6 data blocked.
- r184 AI-2377F9 pre-budget fertilizer+tillers: T-20→T-1 +3.23pp, 69% up, teeno daur +; bina-budget same window control nahi (+0.5/−4.1); post-budget 20d −6.9 (26/29) → **अभी analysis में**, forward 1 Feb 2027.
- r185 3-touch zone + volume breakout: koi edge nahi (tgt 33%) → **बेकार**. r186 FII turn → financials agla mahina 44% up → **बेकार**.

## 8 Dec 21:11 run
- Robot: collector 78 sources, 0 fail (228 new/166 kept); YouTube transcripts GitHub se RequestBlocked (11). Reader: Gemini quota khatam, Groq 3 transcripts (3 fail), 17 rules; transcripts_left 1707, books_left 45. Aaj pehle wale session ne r187-r189 kiye.
- test_queue 52 judge: 3 test, 43 blocked (options/OI/PCR/VWAP intraday, central-bank gold, fundamentals), 6 ek-share/ek-level tip.
- Test r190: A Nifty/Sensex/S&P lagatar 4-8 down weeks -> agla hafta: N ke saath ulta-seedha, N>=7 n 3-4 → **बेकार**; B 4 down + 3% day (u500 n36k) 20d −0.27 vs baaki 3% din +0.24 → **बेकार**; C 52wH high-vol + kam-volume pullback: 20d +0.87 (placebo +0.25) par 2021-26 me gaayab, 2R target 36.6% (last 6m 28%) → **बेकार**.

## 9 Dec (Tosif chat)
- Tosif: koi band nahi, sirf kaam ke transcripts pehle. scripts/transcript_priority.py jodा (Tosif ke link +100, testable numbers/backtest, FII/gold/sector topic, channel ka purana record, motivation/Buffett/option-selling repeat neeche); gemini_reader isi kram me padhta hai. Order: study/experts/gemini/transcript_priority.csv. Kuch skip/delete nahi.

## 9 Dec 21:11 run
- Robot: collector 78 sources, 1 fail (322 new/252 kept); reader 30 transcripts + 8 book hisse, 97 rules, transcripts_left 1719, books_left 33 (Gemini videos 0 — quota). auto_test robot: 1055 specs, 2 PASS / 3 WEAK.
- r193: auto_test PASS AI-7A53BA (5-din HH/HL) jaancha — poora edge circuit-jaise dinon (close~high, close par khareed asli nahi) se; hatane par 10d excess -0.68/-1.11, sab daur manfi → **बेकार**. scripts/auto_tester.py me filter joda (STOCKS close-entry: long me close>=high*0.998 wale din hate). Retest: 2 PASS + 2 WEAK → FAIL, 1 WEAK bacha (death-cross short). Ab robot ka PASS zyada bharosemand.
- r194: Groww 'Nifty +15% saal ke baad bhi der nahi' — agla saal +6.0% (73% up) vs normal +18.4% → timing niyam nahi → **बेकार** (sirf ummeed kam).
- queue 45 top items padhe (RBI 50bps hike, Fed, CAS, broker 2027 targets): RH-02b, CAS-01, BRK-27 forward.

## 9 Dec रात — Wednesday deep study (22:40 Kuwait से; Tosif "loss ho raha he" वाला काम)
- Test r196 (GAPFADE exits, 5m 83 दिन + h1 3 साल 3599 सौदे): गड़बड़ी **तंग stop** (5m high+0.5%) में — stop entry+2% से avg 0.37→0.50%, जीत 42%, avg जीत/हार 1.77→**2.06**; 3 साल h1 पर 0.72%/39%/2.8, 13/13 तिमाही +. Target (1R/2R), आधा बेचना, trailing — सब **बुरे** (fade पूरे दिन चलता है). 10:15 तक रुककर entry सिर्फ़ 0.25 → देर मत करो. Live कमज़ोरी = तेज़ी बाज़ार (Nifty दिन में +0.32%, रोज़ 62 gap-up), 3 साल में ऐसी तिमाहियाँ पहले भी → **काम का (प्रस्ताव: GAPFADE stop = entry+2%, paper; engine बदलना Tosif OK/daily_strategy से)**.
- Test r197 (USFADE 2007-26 daily, BankNifty+Nifty): BankNifty stop 1% हर दौर + (2013-20 0.12%, 2021-24 0.13, 2025-26 0.15; जीत 44-61%, avg जीत/हार 1.1-1.6), 2013-26 DD ~16.9% notional (1 lot ≈ ₹3 लाख), 15/20 साल + → **अभी analysis में** (live +83k ज़्यादातर किस्मत; उम्मीद ~₹2.3k/सौदा). Nifty line ~0 → **बेकार** (हटाने का प्रस्ताव). Stop 0.5/1.5/2/none से कोई सुधार नहीं.
- Test r198 (Nifty ORB, Kaggle 1-min 2015–May 2026, 2741 सौदे): आज का नियम +0.2 points/सौदा (t 0.1), जीत 46%, ratio 1.18; कोई भी exit (no target, SL mid, BE, trail, आधा बेचना, time exit) 11 साल में टिकाऊ नहीं (सबसे अच्छा no-target +2.2 pts पर 2019-21 और 2025-26 उल्टे) → **बेकार**. Paper ORB live +41k = किस्मत; बंद/control बनाने का प्रस्ताव.
- Test r199 (FOCUS 23 शेयर, exit रूप, u500 2004-26): आज का exit (3ATR stop + पहला close≥MA) सबसे टिकाऊ — Nov23-26 OOS avg +1.76%, जीत 53%, avg जीत/हार 1.89, excess +1.26 (4 दिन); MA+6% तक रुकना/trail/target सिर्फ़ 2021+ में अच्छे, 2004-20 में −1..−1.6 → **exit मत बदलो**; नियम **अभी analysis में** (pre-2021 edge ~0). Paper का 1.09 = 14 सौदे, छोटा sample.
- **Tosif के लिए सार (paper exit, 9 Dec माँग):** GAPFADE stop entry+2% करो (ratio 1.77→2.06, जीत 42%) — सबसे काम का बदलाव; USFADE: BankNifty रखो (छोटा edge), Nifty line हटाओ; ORB 11 साल में बेकार — बंद/control; FOCUS exit ठीक है. Target/आधा बेचना/trailing किसी में मदद नहीं करते. (Engine बदलाव Tosif OK के बाद.)
- r196e (GAPFADE बाज़ार filter, h1 3 साल): Nifty gap-up दिन skip करना बेकार (0.78/0.79); Nifty 20DMA के ऊपर fade कमज़ोर (0.62/0.55 बनाम 0.96/0.83) पर फिर भी + → skip नहीं, size-filter सिर्फ़ विचार.
- Test r200 (Dhan intraday, Kaggle 1-min 2015-26): DHAN-10 BankNifty 200EMA pullback −0.10R (2R), जीत 34% → **बेकार**; DHAN-06 zone rejection → **बेकार**; DHAN-06 zone (R1+PDH / S1+PDL) **breakout + 15:15 exit** +5.5 points/सौदा (t 3.1), जीत 38%, avg जीत/हार 2.0, चारों दौर + → **अभी analysis में** (ORB r198 से बेहतर; paper forward line का प्रस्ताव).
- Test r201 (DHAN-15 RSI divergence, Nifty 2-min 2015-26, 3786 सौदे): −0.2R हर target, बिना-divergence control जितना → **बेकार**.
- Test r202 (Camarilla, Nifty 5-min 2015-26): H3/L3 reversal **बेकार**; H4/L4 breakout + 15:15 +7.4 pts (t 2.7, जीत 44%, ratio 1.6, 4/4 दौर +) → **अभी analysis में** — r200 zone breakout का ही परिवार (कल के दायरे से बाहर निकलो, target मत लगाओ, 15:15 तक रुको).
- r200d (cross-index): zone breakout + 15:15 BankNifty/FinNifty पर भी + (t 2.8/4.1, ~0.2R, 12/12 दौर-index +) → **analysis-मज़बूत**; Camarilla breakout 2025-26 में BankNifty/FinNifty हल्का −.
- Test r203 (test_queue: monthly 20EMA two-step exit बनाम simple close exit, u500 4104 सौदे): two-step median −7.1 बनाम −5.9, excess −3.6 बनाम −3.1, सिर्फ़ 34% सौदों में बेहतर → **बेकार**.
- Test r204 (AI-B83F09 Nifty futures discount ≥25 pts = bearish, nse_hist 2010-26): अगले दिन O→C +0.17 (आम −0.06), 20d +1.7; non-overlap 5d +1.09 → **बेकार** (उल्टा हल्का bullish). test_queue AI-B91870 (r203) भी done.
- Test r205 (test_queue के 9 index-intraday नियम, Kaggle 1-min 2015-26): 60-min ORB breakout→15:15 +4.5 pts (t 2.6, ratio 1.16) **अभी analysis में** (trend-day परिवार); 30m retest, 5m reversal, BankNifty 2:20, PDH-short, 60m Donchian (B&H से आधा), SMMA 11/21, 200EMA engulfing → **बेकार**. test_queue में 9 done.
- r200e coin-flip control: zone breakout दिशा +5.5 pts बनाम उल्टी −0.8, random +1.3 → दिशा में असली जानकारी (analysis-मज़बूत पक्का).
- Test r206 (r176 weekly box breakout survivorship-free, F&O 2010-26 delisted सहित, 6372): +0.41% बनाम random-दिन control +0.82%, तीनों दौर पीछे → **बेकार** (r176 analysis से नीचे; forward watch बंद).
- Test r207 (VIX>200DMA पर Nifty size आधा, 2009-26): DD −38→−22 पर Sharpe वही (0.45), CAGR −1.5pp; 2021-26 में Sharpe 0.40→0.17 → size नियम **बेकार** (r179 सिर्फ़ जानकारी).
- Test r208 (AI-4E4CC8 monthly expiry आख़िरी 30 मिनट, Nifty 1-min 2015-26): 15:00→close ≥50 pts वाले दिन 16.9% बनाम आम 6.5%, avg 27 बनाम 19 pts → **काम का (risk-सावधानी)**: monthly expiry पर 15:00 से पहले naked short बंद (paper प्रस्ताव). '50-75 pts हमेशा' बढ़ा-चढ़ा (median 19).
- Test r209 (test_queue daily 5): **AI-3B4081** monthly series का पहला दिन Nifty 61% ऊपर +0.29% (आम +0.04), तीनों दौर → **अभी analysis में**; weekly expiry के अगले दिन कुछ नहीं (+0.04) → paper FUT_EXP (हर हफ़्ते) इसीलिए हार रहा — प्रस्ताव: सिर्फ़ monthly. Silver weekly 10/20EMA, Nifty EMA10 short-filter, 15% गिरावट में टिके शेयर, Fib 0.618 pullback → चारों **बेकार**.
- r209A जाँच: series day-1 असर turn-of-month से अलग (non-TOM day-1 +0.26% / 63% बनाम आम +0.01%).
- r197b (USFADE intraday exits, 1-min 2015-26): BankNifty 15:15 तक रुकना सबसे अच्छा (+0.13%); जल्दी exit/target बुरे; 'BE after +0.5%' से ratio 2.37 (जीत 37%, avg +0.11) — 2:1 चाहिए तो यह विकल्प. Nifty सब रूप ~0.
- r168c (250dH + 5x volume, −10/+20, circuit-दिन हटाकर, u500): +2.73 (hit 42%) बनाम rv 1-2 control +3.16 (43%) → **बेकार** (r168b analysis हटाया).
- Test r210 (intra paper GAPBOUNCE): 5m 83 दिन आज का नियम −0.36%/सौदा (t −2.3), h1 3 साल −0.49% — हर exit रूप घाटे में; 9:15 open पर ख़रीद का +0.89 सिर्फ़ liquidity B के नकली open भाव से (A में 0.00) → **बेकार**; GAPBOUNCE बंद करने का प्रस्ताव (TOSIF_LIST A11 में जोड़ा).
- Test r211 (intra paper TRENDDAY, h1 3 साल 71 दिन): −0.17%/सौदा, हर stop/चुनाव रूप − (long −0.47) → **बेकार**; बंद करने का प्रस्ताव.
- Test r212 (intra paper USNIGHT underlying, 1-min 2015-26): short हिस्सा +0.01%, long +0.10 (2021-26 +0.04) — ATM option theta से छोटा → **बेकार**; बंद का प्रस्ताव (US-रात edge r197 BankNifty USFADE में).
- Test r213 (paper EQ_DIP exits, 86 शेयर 2006-26): आज का नियम excess −0.33%/सौदा, हर दौर − (replay −25k इसी से); कोई exit 2:1 नहीं देता (no-stop +0.32 पर ratio 0.65) → **बेकार**; बंद का प्रस्ताव.
- **रात का सार (9 Dec Wednesday deep study, 22:42 से; r196-r213, 18 parts):** Tosif का "loss ho raha he" काम पूरा — हर paper strategy का लंबा इतिहास:
  - **बदलो (काम का):** GAPFADE stop = entry+2% (r196: ratio 1.77→2.06, जीत 42%, 3 साल 13/13 तिमाही +); monthly expiry पर 15:00 से पहले naked short बंद (r208).
  - **रखो (analysis):** USFADE BankNifty (r197, छोटा edge, 2:1 चाहिए तो BE after +0.5%), FOCUS exit जैसा है (r199), FUT_EXP सिर्फ़ monthly expiry (r209A: series day-1 +0.29%, weekly कुछ नहीं).
  - **बंद करो (बेकार):** ORB (r198, 11 साल ~0), Nifty USFADE line, GAPBOUNCE (r210, 3 साल −0.49%), TRENDDAY (r211), USNIGHT (r212), EQ_DIP (r213).
  - **नया (analysis-मज़बूत):** ZONE_BO — Nifty/BankNifty/FinNifty में कल के R1+PDH / S1+PDL से बाहर 5-min close → 15:15 तक, target नहीं (r200: +5.5 pts, t 3.1, 12/12 index-दौर +, coin-flip control से साफ़ बेहतर); Camarilla H4/L4 breakout उसी परिवार का (r202).
  - test_queue: 17 नियम निपटे (r201, r203-r205, r209); r176 box breakout survivorship-free में बेकार (r206), r168 5x volume बेकार (r168c), VIX200 size बेकार (r207).
  - सब प्रस्ताव TOSIF_LIST A11 में (Tosif की हाँ चाहिए; engine नहीं छुआ).
- r214 (paper arXiv 2610.21846 'backtest vs live' पढ़ा): 6 defect वर्ग; हमारे data में समय/feed ठीक; liquidity B का open print नकली उछाल → open-entry नतीजे सिर्फ़ A पर मानो → **काम का (process)**; robot parity जाँच todo में.
- arXiv 2603.19380 (Smallcap250 survivorship) पढ़ा: survivors-only backtest +4.94pp/साल (26.2 बनाम 21.2%) — हमारे r151 (~4pp) से मेल; नया कुछ नहीं, haircut नियम पक्का.
- arXiv 2608.05373 (BankNifty expiry manipulation detection) पढ़ा: trading नियम नहीं (जानकारी: expiry दिन तेज़ pump→crash = manipulation जैसा पैटर्न) → बेकार (हमारे लिए).
- Test r215 (test_queue technical 9 IDs, u500): triple-DMA≤10%, 20SMA cross, 50/200 EMA retest, RSI-30 sideways → **बेकार**; December में 52wH breakout 20 दिन कमज़ोर (−0.69 बनाम +0.38; 60d नहीं, 2021-26 नहीं) → **अभी analysis में**.
- r200f (ZONE_BO out-of-sample, 5-min 4 Sep–9 Dec 2026, scripts/zone_bo_watch.py → data/zone_bo_watch.md): Nifty 41 सौदे +0.056%/सौदा (जीत 46%), BankNifty 39 सौदे +0.125% (44%) — backtest से मेल/बेहतर. Paper-watch script तैयार (workflow में जोड़ना बाकी).
- Test r216 (test_queue technical 5): 20/50 EMA cross+vol, 50/200 merge, 30%-fall re-entry, 200DMA reclaim → **बेकार**; index RSI>50 hold close-भाव पर 45/47 index में आगे दिखा पर next-open + cost पर Nifty 6.7% बनाम B&H 8.1% (2021-26 4.7 बनाम 11.2) → **बेकार** (stale-price भ्रम; सबक: index timing हमेशा next-open+cost).
- (सार जोड़, 00:05) r214 arXiv backtest-live paper → parity जाँच (liquidity B open print नकली); r215/r216 test_queue 14 technical नियम (13 बेकार, December breakout analysis); r200f ZONE_BO out-of-sample Sep-Dec 2026 + (Nifty +0.056%, BankNifty +0.125%/सौदा) — scripts/zone_bo_watch.py. सबक r216: index timing के backtest हमेशा next-open + cost से (close-भाव पर stale-price भ्रम).
- Test r217 (bulk/block deal event study, Tickertape 2023-26, 201 शेयर): बड़ी net बिक्री (≥₹25cr/0.5%) के अगले दिन से 20d excess +3.7% (t 4.0), उन्हीं शेयरों के आम दिन +0.9 → असली ~+2.5%; 60d ~+4.4 → **अभी analysis में** (सिर्फ़ 2 साल; BSE archive से लंबा इतिहास चाहिए).
- r217b (insider cluster '7 दिन में 3+ sell', 8 holdings 2024-26): 9 घटनाएँ, 20d excess avg +2.4 (−8.9 से +16.2) → bearish संकेत का सबूत नहीं → **बेकार** (sample छोटा; KARUR Nov अकेली घटना थी).
- r168d (AI-1C881B 'RVOL breakout sirf non-F&O small/mid'): point-in-time F&O सूची से — non-F&O में rv≥5 placebo से बुरा (2018-26 −0.52), F&O में placebo से थोड़ा बेहतर पर excess फिर भी − → claim उल्टा, **बेकार**.
- Test r218 (23:45 से, test_queue batch 3 daily 5): AI-D59A4B listing के बाद मत ख़रीदो (day1 250d median −12.5 बनाम वही शेयर 1 साल बाद −14.3 → listing-fade नहीं), AI-EC9243 हर-साल-ऊँचा uptrend filter (250d +2.3 बनाम बाकी, 2021-26 +0.5), AI-0C87BC VIX 14→15.5 spike (n35, दौर उलटे), AI-C8A85B dry powder 25% cash (7 में से 5 start-year B&H आगे), AI-12FF95 bruised blue chips −50% (F&O survivorship-free 250d −2.25 बनाम control −1.31) → पाँचों **बेकार**.
- Test r219 (P19, Motilal WCS 17–29 की 100-list, 467 नाम map, merger/delisted सहित): list publish के बाद Jan में ख़रीदो → 5 साल CAGR 15.7% बनाम Nifty TR 14.2% (6/9 cohorts), 3 साल 5/11, हर शेयर Nifty से आगे ~44%; 2016–19 entries में 3/4 पीछे → **बेकार** (औसत फ़ायदा 2013–15 से). (Biggest/Fastest = वही 100 नाम.)
- r219b: WCS list के अंदर P/E सस्ता आधा (3y 7/11, 5y 4/9), RoE, पिछला CAGR — कोई टिकाऊ split नहीं → **बेकार**.
- Test r220 (test_queue technical 5, u500): 3-दिन breakout (AI-CB62F0), breakout retest (AI-80F496) + weekly HH (AI-BE4742), downtrend 1% breakout (AI-8F0675) → **बेकार**; 'entry के पास resistance हो तो मत लो' (AI-A7FEFA) **उल्टा** निकला (high के ≤3% पास वाले 20d +0.30 बनाम ≥10% दूर −0.97) → बेकार.
- Test r221 (AI-4AC22A short-unwinding में F&O शेयर आगे?): 14 दौर 2010-26, 60d F&O − non-F&O (same turnover bucket) −2.16pp, सिर्फ़ 29% में आगे (control −0.56) → **बेकार** (उल्टा).
- Test r222 (WCS30 R4 mid-cap band, survivorship-free F&O panel, OI-value size proxy): 5y CAGR top 10.0 / mid 10.7 / bottom 10.1, mid>top 6/11; 3y 8/13 → **बेकार** (4x वाले छोटे हिस्से में ज़्यादा, पर औसत बराबर).
- Test r223 (test_queue index 7 नियम, Nifty 2007-26): −1.5% के बाद open buy, Sep-Oct bearish, expiry-series bounce (उल्टा), first-week rally short, consolidation में mid/small, large→mid→small rotation → **बेकार**; March–June मौसम Nifty पर 3/3 दौर पर r223b u500 2003-26 साल-वार सिर्फ़ 13/24 (t 1.17) → **बेकार**.
- Test r224 (test_queue intraday 8 नियम, 1-min 2015-26): 2:00-2:45 'noise', Monday पहले 30 min से बचो (उल्टा — Monday ज़्यादा जानकारी), BankNifty 2:20 filters, '2.5 दिन box' breakout (control जैसा) → **बेकार**; SIP तारीख़ optimize मत करो (महीने का low 763.5 बनाम first-day 731.8 बनाम high 703.5 प्रति ₹1) → **काम का (जानकारी)**.
- Test r225 (test_queue daily 5): uptrend 15-20% correction (AI-883B87), कम-volume गिरावट में टिके रहो (AI-CEC693, उल्टा), +1% पर profit book (AI-B2CCD5: जीत 85% पर ratio 0.14, avg −0.17 — नुकसानदेह), pyramid बनाम average-down (AI-EEE3A6, बराबर) → **बेकार**; panic bottom के बाद 2 साल bull (AI-08728F) n=2 → **अभी analysis में**.
- Test r226 (test_queue 3): golden cross + sector filter (FC-3EE6B5, दौर उलटे), Nifty sideways में RS leaders (AI-8F26EE), sit tight (AI-D0B434: excess में +5% TP −0.52 = 50DMA hold −0.46; raw फ़र्क बाज़ार-drift का) → **बेकार**. सबक: exit तुलना हमेशा excess में (लंबा रुकना raw में अपने-आप अच्छा दिखता).
- Test r227 (rules_friend_batches 'Cipla' EMA-cluster rebound + vol/RSI60/RS → 10d excess −0.38, बिना filter −0.44; exit module trailing 5% / BE / 10 दिन → excess −0.66/−0.72/−0.53) → **बेकार**. सबक पक्का: exit से ratio बदलता है, उम्मीद नहीं — edge entry में चाहिए.
- Test r228 (metals/macro 5): DXY 22m high पर gold से बचो (उल्टा), gold inflation hedge नहीं (भारत में INR gold ने 5y windows के 75% में CPI हराया), silver DCA बनाम lump (बराबर) → **बेकार**; GSR≥85 silver/gold (fresh cross कमज़ोर, 2 बड़े दौर) → **अभी analysis में**; Graham '5 साल में −33% सामान्य' (Sensex median −34%) → **काम का (जानकारी)**.
- Test r229 (crude/gold/inter-market 12 नियम): crude surge → Nifty short, Brent>95 रुको, crude>78 BankNifty, crude गिरावट bank lead, crude <70 bullish, US10y→gold same week, gold 200DMA reclaim, silver −60% bounce, Fed hike → gold नीचे → **बेकार**; 'हर साल ≥10% गिरावट' (Sensex 83% साल, median −15%) और 'Fed hike gold sell trigger नहीं' (hike दौर gold +10.2%/साल) → **काम का (जानकारी)**; S&P<200DMA+VIX>23 → gold 20d +2.1 → **अभी analysis में**.
- Test r230 (commodity→शेयर 6): copper→cables (2), gold 200DMA→gold-loan NBFC, gold bull में NBFC>jewellers (उल्टा), Brent>85+कमज़ोर रुपया पर aggressive long (उल्टा, 60d −2.7) → **बेकार**; gold rally के बाद −1.5% दिन → Muthoot/Manappuram अगले दिन −0.39 (72% बार Nifty से पीछे) → **अभी analysis में** (option data नहीं).
- Test r231: portfolio में 10–15% gold (15%: CAGR 11.75 बनाम 10.53, maxDD −49 बनाम −60) → **काम का (जानकारी)**; ETF trailing winner का पीछा (नुकसान नहीं दिखा) → **बेकार**; GSR 5y-औसत से 20%+ ऊपर / ≥88 → silver 126d +9 से +11 (n9) → **अभी analysis में** (r228 से मेल).
- **सार भाग 2 (9/10 Dec रात, 23:45 से; r218–r231, 14 parts):** test_queue के ~75 नियम + WCS किताबें.
  - **काम का (जानकारी):** SIP तारीख़ मायने नहीं रखती (r224); हर 5 साल में −33% गिरावट सामान्य (r228); Sensex 83% सालों में ≥10% गिरता (r229); Fed hike gold का sell-trigger नहीं (r229); portfolio में 15% gold → DD −60→−49 (r231).
  - **अभी analysis में:** GSR ऊँचा (≥85/88 या 5y-औसत+20%) → silver 126d +9..+11 (r228/r231, n9); gold −1.5% दिन → Muthoot/Manappuram अगले दिन −0.4 (r230); S&P<200DMA+VIX>23 → gold 20d +2 (r229); panic bottom के बाद 2 साल (n=2, r225).
  - **बेकार:** WCS 100-list ख़रीदना (r219, 5y में Nifty से टिकाऊ आगे नहीं; list के अंदर P/E/RoE split भी नहीं), mid-cap band (r222), IPO fade, bruised blue chips, dry powder, +1% TP (ratio 0.14), exit modules (excess नहीं बदलता), crude-Nifty नियम, F&O बनाम non-F&O आदि.
  - सबक पक्का (r225–r227): **exit से सिर्फ़ जीत%/ratio की शक्ल बदलती है, excess नहीं — edge entry में चाहिए; exit तुलना excess में करो.**
- test_queue safai: 25 ek-share/option tips (8 Dec batch; reco bhaav Oct–Nov ke, tareekh pata nahi) → done 'testable niyam nahi'. Note: u500 data 26 Nov par ruka (universe1000 robot dispatch dekhna).
- Test r232 (Nifty intraday 7 IDs): 1h liquidity-sweep reversal 2R (5 IDs, +0.3 pts t0.3), Supertrend flat-filter, 5m UT Bot (−1.5 pts t−7) → **बेकार**; सादा 15m Supertrend flip +6.7 pts (t 2.9) पर 2025-26 −3.4 → **अभी analysis में** (trend-day परिवार).
- Test r233: 52wH breakout + ADX>30 filter (60d +0.82, t3.3) → **अभी analysis में**; non-defensive 52wH, second-attempt ATH (उल्टा) → **बेकार**; 3x leveraged daily ETF (maxDD −97%) और equity>bonds 5y (86%) → **काम का (जानकारी)**.
- Test r234 (Nifty intraday 3): 1h triple-EMA + BOS +0.15R (t2.5) पर 2025-26 −0.05 → **अभी analysis में**; 9:15–9:30 long से बचो (फ़र्क −0.26 pts), PDL break short → **बेकार**. नोट: Nifty trend systems (r232/r234) 2025-26 में कमज़ोर.
- r235 (जानकारी): Nifty/BankNifty 2025 में दिन की range सबसे कम (0.88% / 1.02%) और 2026 (Jan–May) में सुबह की दिशा दोपहर में पलटी (signed −0.10 / −0.13%) → trend systems 2025-26 कमज़ोर का कारण; **अभी analysis में** (मासिक नज़र).
- Test r236 (Nifty/BankNifty intraday 5): **9:45 strategy (9:30–9:45 candle breakout → 15:15)** Nifty +3.48 pts (t 2.5), चारों दौर + (2025-26 +2.7) → **अभी analysis में** (ZONE_BO परिवार; paper forward line का प्रस्ताव TOSIF_LIST में जोड़ सकते); 20SMA filter, 5m 20SMA cross, time filter, 'opening direction 70% fail' (असल 48%) → **बेकार**.
- r236b दिशा control: 9:45 breakout असली +3.48 / उल्टा +0.28 / random +2.54 → दिशा-जानकारी सिर्फ़ ~1.6 pts; **कमज़ोर analysis** (ZONE_BO ज़्यादा साफ़).
- r234b दिशा control: 1h EMA+BOS असली +0.146R / उल्टा −0.095R / random +0.042R → दिशा-जानकारी असली (control पास), analysis में बना रहा.
- Test r237 (ETF step-averaging −5%/−2% बनाम lump-sum, Nifty 2007-26): औसत में lump आगे (2y 1.280 बनाम 1.244/1.260), step सिर्फ़ worst-case हल्का (0.96/0.89 बनाम 0.81) → **बेकार** (return के लिए).
- Test r238: RBI hike दौर में rate-sensitive से बचो (उल्टा, +0.26%/माह), F&O में reversal > breakout (दोनों ~0), sector 200DMA panic-pullback → **बेकार**.
- Test r239: crash cycle (Sensex 4 बड़े crash, अंतर 2.5–12 साल, अनियमित) और RBI 50bp hike → short (n7, BankNifty 20d +1.9) → **बेकार**.
- Test r240: hike cycle में durables/auto से बचो, pharma/hospital आगे, Fed hike में IT से बचो → **बेकार**; तेज़ विजेताओं (10y CAGR≥25%, n147) में भी max गिरावट median −73% और 3.2 साल बिना नया high → **काम का (जानकारी)**: multibagger रखने के लिए भारी गिरावट सहनी पड़ती.
- Test r241 (Nifty intraday 6 IDs): 15m opening sweep reversal, 30m 0.5-Fib bias (+2.9 pts t1.9 कमज़ोर), 5m 9/21 EMA re-entry (−1.4 t−5.9), weekday filter (in-sample best day OOS में 3rd) → **बेकार**.
- **सार भाग 3 (r232–r241):** Nifty/BankNifty intraday ~30 नियम + rate-cycle/sector + allocation.
  - **अभी analysis में:** 1h EMA30>50>100 + BOS (r234, +0.15R, दिशा-control पास), 15m Supertrend flips (r232, +6.7 pts), 9:45 candle breakout (r236, कमज़ोर — random दिशा भी +2.5), 52wH + ADX>30 (r233, 60d +0.82). सबकी 2025-26 कमज़ोरी → r235: 2025 में दिन की range सबसे कम + 2026 में सुबह की चाल दोपहर में पलटती.
  - **काम का (जानकारी):** 3x leveraged ETF लंबा रखना = −97% DD (r233); 5y में equity>bonds 86% (r233); तेज़ विजेताओं में भी median −73% गिरावट और 3.2 साल सपाट (r240).
  - **बेकार:** UT Bot, sweep reversals, 20SMA cross, weekday filter (OOS में नहीं टिकता), ETF step-averaging (lump आगे), RBI/Fed hike-cycle sector rotation (सब उल्टे/0), crash-cycle timing, RBI 50bp short.
- test_queue safai (10 Dec 00:25): 487 waiting → blocked (fundamentals 285, options/OI 156, stock intraday 23, news 10, FII 8, crypto 5) — data aane par 'blocked' se wapas uthana. Ab waiting 414.

## 10 Dec 2026 (Thursday सुबह — Wednesday-night deep study का बचा हिस्सा, 08:55 Kuwait से)
- Test r242 (test_queue 4): penny <₹10 मत लो (u500 survivors में penny 250d +27.6pp आगे — dead penny data में नहीं, saboot नहीं), CPI>7% पर risk घटाओ (उल्टा: CPI>7 के बाद Sensex 12m +18.2 बनाम +15.0) → **बेकार**; 4% nikasi (+हर साल CPI) 100% Sensex पर 15y 153/153 और 20y 93/93 बची, Sensex real CAGR 20y median 6.1% (min 2.7) → **काम का (जानकारी)**.
- Test r243 (todo 'video saar' a-c, u500 daily): Chanakya accumulation breakout (vol≥2x + EMA20/50 + 10d high, SL6/T18: hit 31.8% = uptrend placebo) और MTF screener (5/10d excess −0.1, t −3.7) → **बेकार**; 1:3:9 MA + StochRSI + ADX (hit 41%, ratio 1.77, placebo से +0.35/सौदा, पर 2y −0.25; DHAN-05 परिवार) → **अभी analysis में** (कमज़ोर). (d) BB+RS = r085 पहले, (e) DHAN-10 पहले.
- Test r244 (test_queue 15 Nifty intraday filters, 1-min 2015-26): 9:15–9:45 range breakout → 15:15 base +4.2 pts (t 2.5; 9:45/ZONE_BO परिवार); retest entry +1.3 pts बेहतर, पिछले 30 min बहुत noisy (top 20%) हो तो breakout −7 (n186) → **अभी analysis में**; confirmation candle (इंतज़ार महंगा), 3-HH buildup (उल्टा), VIX>20 skip (उल्टा), 52w extreme, 4h alignment, Wed/Thu, Friday PM, Euro 13–14, Monday 1h, open>PDH trend bias (उल्टा: −12.7 pts), ADX<20 calm (चाल वैसी ही) → **बेकार**.
- Test r245 (arXiv 2211.07080 Jaydip Sen, same-sector cointegration pair trading): ईमानदार walk-forward 2008-26 (1060 pair-years, cost 0.3%) +2.5%/pair/साल (t 1.9; 2017-26 ~0), paper जैसा look-ahead z-score +22%/साल → **बेकार**; सबक **काम का (process)**: paper में z-score test-साल के mean/sd से = नकली return; India में short के लिए futures चाहिए.
- Test r246 (किताबें: Gibson 'Cycles of Speculation' 1907 + Selden 'Psychology of the Stock Market' 1912 — subagent ने पूरी पढ़ीं, 39 नियम quotes सहित, README): 12 test — Nifty साल की range median 24.5%, साल के avg भाव से high तक median 10.8% → **काम का (जानकारी)**; shock दिन (−3%) 200DMA ऊपर हो तो 20d +4.6 (n11), +50% शेयर में up-vol<down-vol → 120d −0.84 (हाल में कमज़ोर), panic में पहला oversold bounce झूठा 3/4 → **अभी analysis में**; late-Dec कमज़ोरी (उल्टा: मज़बूत), गिरावट तेज़ (बराबर), dullness/capitulation के बाद rally (उल्टा — पिछड़ते), breadth ≥90% = top (उल्टा: 60d +6.9), distribution range → **बेकार**. बाकी 22 नियम test_queue में (macro/event/OI data).
- Test r247 (Gibson/Selden दूसरा batch, u500): Nifty −20% दौर में cyclical/defensive गिरावट 1.4–1.9x (Gibson सही) → **काम का (जानकारी)**; Nifty>200DMA में पिछले 3 महीने का top industry अगले महीने +1.1%/m (t 1.6, 2003-12 उल्टा) → **अभी analysis में**; downtrend में पहली बार up-vol>down-vol, Nifty gap-down पर हरा शेयर, liquidity बनाम swing → **बेकार**; ex-dividend दिन ख़रीदना −0.27 (Gibson सही — edge नहीं).
- **Test r248 (नया, r247 से): PREEX — ex-dividend तारीख़ से 7 दिन पहले ख़रीदो, ex से एक दिन पहले बेचो** (dividend नहीं लेना): u500 2003-26, 10,932 घटनाएँ — 6 दिन में excess +0.65% (cost बाद +0.40, t 8.1), उसी शेयर का 1 साल पहले वही window +0.13; तीनों दौर + (2021-26 +0.51); yield ≥3% वाले +2.05% (65% जीत, 2021-26 71%) → **अभी analysis में (मज़बूत)**. Record-date calendar robot (data_gaps G-RECORDDATE) + paper line का प्रस्ताव TOSIF_LIST A12.
- Test r249 (4 Indian arXiv papers, subagent ने पूरे पढ़े): Nifty P/E ≤20 पर 1 साल में घाटा सिर्फ़ 1-2% (P/E 22-24 पर 28%, >26 पर 25%; सीधी line नहीं, 2012-26 overlap) → **अभी analysis में**; Nifty 1y positive 77%, 7 साल पर min CAGR +3.3% → **काम का (जानकारी)**; small/mid monthly momentum (2015 के बाद ख़त्म), 1-साल reversal, 'कल की दिशा follow करो' (official close पर +6.5%/yr नकली; 15:20 असली भाव पर +3% t0.6), LSTM 94-99% (हमारे सादे नियम 49-51% → leakage) → **बेकार**. सबक फिर: index close-भाव backtest नकली.
- Test r250 (Gibson/Selden macro/event): Sensex का 12m return IIP growth से ~3 महीने आगे (corr 0.44) → **काम का (जानकारी)**; IIP record = top (उल्टा: +23.7% बनाम +14.2), 'bond पहले फिर share' (G-sec 3m बदलाव का Nifty 6m से corr −0.01), चुनाव से पहले गिरावट (4/5 बार उछाल), budget के बाद uncertainty-ख़त्म उछाल (post 20d −0.21) → **बेकार**.
- Test r251 (Selden SEL-18, F&O stock futures OI 2010-26 survivorship-free): भारी short build-up या OI 120d high के बाद कोई bounce नहीं (20d −0.25, 60d −0.11; placebo जैसा) → **बेकार**.
- Test r252 (Nifty 3-min test_queue 6): tight 5-candle range breakout 1.5R (−1.6 pts, t −8), पिछले दिन के आख़िरी घंटे की range breakout (दोनों दिशा + → दिशा नहीं), 13/21 EMA + VWAP retest (+0.16), FOMC दिन दोपहर की दिशा, RBI दिन BankNifty→Nifty (n72, t 0.8) → **बेकार**.
- Test r253 (किताबें: Harper 'Psychology of Speculation' 1926 + Duguid 'The Stock Exchange' 1913, subagent ने पूरी पढ़ीं): Sensex के बड़े bull (≥80%) के बाद bear ने 45–84% वापस लिया → **काम का (जानकारी)**; Nifty futures premium (carry के बाद) top 10% पर अगले 20 दिन 0.00 बनाम आम +0.71 → **अभी analysis में**; 'कमज़ोर शेयर आगे तो top' (उल्टा), 24 महीने range timing (CAGR 2.4 बनाम 12.7), लंबी मंदी के बाद हमेशा recovery, लंच के बाद तेज़ी → **बेकार**.
- Test r254 (Harper/Brandenburg/Duguid stock-level): dividend शेयरों में 250DMA से >22% गिरावट हर 100 payer-साल में 32 बार, वापसी में median 121 दिन और 8% अब तक नहीं लौटे (grid averaging का 'panic से डर नहीं' ग़लत) → **काम का (जानकारी)**; yield अपने 5y median का 1.5x (over-depressed) ख़रीदो → उल्टा: 250d −6.1pp (value trap), बहुत कम yield पर बेचो, +50% के बाद volume 2x, gap-up के बाद गिरावट / gap-down बेअसर (उल्टा: gap-down के बाद गिरावट जारी, t −6) → **बेकार**.
- Tosif (10 Dec ~10:00 live): "zyada kaam ho to dost ke Claude ko de do" → P30 prompt तैयार (dividend record-date इतिहास, PREEX के लिए): study/experts/friend_claude/prompt_2026-12-10_P30_record_dates.md.
- **सार (10 Dec Thursday सुबह, Wednesday-night deep study का दूसरा हिस्सा; r242–r254, 13 parts, ~90 नियम):**
  - **नया मज़बूत (अभी analysis में): PREEX (r248)** — dividend ex-date से 7 दिन पहले ख़रीदो, ex से एक दिन पहले बेचो: 23 साल, 10,932 घटनाएँ, 6 दिन में +0.65% excess (cost बाद +0.40, t 8.1), हर दौर +, yield ≥3% +2.05% (65% जीत). Record-date calendar (G-RECORDDATE / P30) से असली घोषणा-दिन पर दोबारा जाँच + paper line (TOSIF_LIST A12).
  - **अभी analysis में (कमज़ोर/छोटा n):** OR30 breakout में retest entry और 'noisy 30 min' filter (r244), 1:3:9 MA+StochRSI (r243), uptrend में top industry (r247), shock दिन >200DMA (r246), Nifty P/E ≤20 पर 1y घाटा ~1% (r249), futures premium top 10% (r253).
  - **काम का (जानकारी):** 4% nikasi नियम India में टिका (r242); Gibson सही — cyclical गिरावट defensive की 1.4–1.9x (r247); Sensex IIP से ~3 महीने आगे (r250); बड़े bull के बाद bear 45–84% वापस लेता (r253); dividend grid में 8% कभी नहीं लौटे (r254); paper z-score look-ahead से return 5-10x फूलता (r245).
  - **बेकार:** pair trading (ईमानदार +2.5%/साल), 4 arXiv papers के दावे (LSTM 99% = leakage), Gibson/Selden/Harper/Duguid के ~25 नियम (कई उल्टे), 3-min/intraday filters ~20, penny/CPI.
- Tosif (10 Dec live): "international experts ke video bhi dekho" → yt_sources.txt में 12 international searches जोड़ीं (Connors, Minervini, Raschke, Faber, Ben Felix, Damodaran, Patrick Boyle, Top Traders Unplugged, Better System Trader, Quantpedia, backtested strategies, dividend run-up) — office-PC robot अगले round से उठाएगा; नियम वही: सिर्फ़ testable, India data पर जाँच.
- Tosif (10 Dec live): cloud robot ka YouTube transcript hissa band (scripts/source_collector.py MAX_TRANSCRIPTS default 0) — YouTube cloud IP ko RequestBlocked deta tha; transcripts sirf office-PC robot se. Collector ke RSS/news/naye video ki list jaari.
- **P30 dost-Claude jawab (Tosif ne paste kiya, 10 Dec):** best free source = BSE announcements API (filing timestamp + PDF, no login) + BSE/NSE corporate actions; 61 sample rows → data/events_friend/dividends_P30.csv; हमारी adj/close से ex-date पहचान 57/57 मेल (r248 की ex-dates सही). SEBI LODR: 13-Dec-2024 तक record date ≥7 working days पहले बताना ज़रूरी था (अब ≥3); T+1 27-Jan-2023 से ex=record date.
- r248c (PREEX split): 2003–Jan 2023 (7 दिन notice, t-7 entry घोषणा के बाद) excess +0.71 (net +0.46, t 6.6); Jan 2023–Dec 2024 +0.42 (net +0.17); 13-Dec-2024 के बाद +0.66 (net +0.41) पर अब घोषणा सिर्फ़ 3 दिन पहले हो सकती है (4 confirmed 2026 ghatnaon में gap 4–11 दिन). t-10..t-5 भी + (+0.59 पुराना) → हिस्सा results/उम्मीद का. नतीजा: 2023 से पहले का edge look-ahead नहीं; अब असली entry = घोषणा के अगले दिन → robot fetcher बाकी. **अभी analysis में (मज़बूत)** बना रहा.
- **Tosif "kardo" (10 Dec, A12 PREEX):** पता चला DIV_RUNUP paper line (f64, 5 Nov से) यही नियम पहले से चला रही थी (NSE corporate actions robot से घोषित dividend, cum दिन पर बेच, stop −6%; अब तक 2 सौदे: ONGC −3.9%, BFINVEST −1.3%). r248 (23 साल) के हिसाब से बदला: entry window ex से 2–7 दिन (पहले 2–6), न्यूनतम yield 1.5% (पहले 2%). scripts/div_paper.py; daily robot कल से नए नियम पर.
- Dost-Claude packets (Tosif ne 10 Dec diye): Packet_2026-12-04_07 (27 video, 83 niyam), 12-04_14 (25 video, 55), 12-05_01 (28 video, 87; chat me 4 hisson me aaya) → rules_all.csv +225, test_queue +133 (FC- ids, waiting). Unka top: Nifty fut opening VWAP + stop-and-reverse, VWAP+EMA5/13+RSI50, gap-down below red-day low after long no-2-red streak (V27), Renko+Supertrend+AO, 10/20 EMA+marubozu, deploy cash at Nifty −15/20% from ATH, GSR≥88 silver (r228/r231 jaisa).
- Dost-Claude packets (10 Dec, dusri kisht): 12-05_07 (13 video, 22 niyam; top: Open=Low swing 2-3.5%, EMA10/34 hourly hedged option selling, pre-open ATM HA+BB, opening thrust micro-flag, RSI-50 ETF rotation, panic-day ETF dislocation) aur 12-05_08 (48 niyam) jode → test_queue +53; 12-04_07/12-04_14/12-05_01 ke dusre version (_answer_v2) rules_all me (+235), test_queue me dobara nahi. Naya script scripts/ingest_friend_answers.py (aage jawab seedha isse).
- Tosif (10 Dec): 'baar-baar ek-ek download na karna pade' → scripts/friend_bundle.py: 3-3 packet ka bundle (Bundle_*.txt, andar instructions: ek-ek packet, 'continue', aakhir me <Bundle>_ALL_ANSWERS.md ek file) → auto/BUNDLES.md list; 42 pending = 14 bundle. ingest_friend_answers.py ab ek file me kai packet sambhalta. 10 ek saath nahi (ek chat ki seema ~3 packet).
- Dost-Claude (10 Dec, teesri kisht): 12-05_10 (140 niyam), 12-05_13 (23; top: open-below-level intraday cross = strong breakout, gap-up through level = weak, 1:15 PM lunch-range breakout + 34-EMA H/L band), 12-06_01 (68), 12-06_03 (71) → test_queue +178. Bundle list naye sire se (ho chuke packet hatakar): 13 bundle baaki (38 packet).
- Dost-Claude (10 Dec, chauthi kisht): 12-07_07 (38 niyam), 12-07_10 (25; options-selling bhari: calendar IC delta 0.20/0.10, high-VIX double-hedged IC, 0.40/0.30 credit spreads, Monday 15:16 'skip if Tuesday holiday', VWAP futures), 12-07_13 (80) → test_queue +97. Bundles dobara bane: 12 baaki.
- Tosif (10 Dec) 'GitHub Models me kya karna he' → ai_client.py me github_models() backup (GITHUB_TOKEN, models openai/gpt-4.1-mini, Llama-3.3-70B, gpt-4.1-nano): Groq fail -> GitHub Models -> Mistral. ai_manager.yml: permissions models: read + env GITHUB_TOKEN. Mistral key pehle se hai par 3 Dec se har baar HTTP 403/402 (free Experiment plan chalu nahi) → small model pehle kiya; Tosif ko console.mistral.ai par free plan activate karna hai.
- Tosif (10 Dec): Mistral band karo → ai_client.mistral() ab turant 'mistral off' (MISTRAL_ON=1 se wapas); fallback chain: Groq -> GitHub Models.
- (10 Dec) ai_client: Cerebras (CEREBRAS_KEY) + NVIDIA NIM (NVIDIA_KEY) backup tayyar; chain Groq -> Cerebras -> NVIDIA -> GitHub Models. Secret aate hi apne aap chalega. Tosif ko step-by-step bataya.
- Galti (10 Dec): Cerebras phir suggest kiya jabki A9 me 3 Dec se likha tha 'card maangta, dobara nahi maangna' — Tosif ne screenshot se dikhaya. CLAUDE.md me 'AI tools jo nahi chalte' section joda taaki aage na ho.
- (10 Dec) Tosif ne Ollama Cloud key secret 'OLLAMA' me daali → ai_client.ollama_cloud() (https://ollama.com/v1, gpt-oss:120b, deepseek-v4-pro...), chain Groq -> Ollama Cloud -> NVIDIA -> GitHub Models; ai_keytest.py ab Ollama/NVIDIA/GitHub Models jaanchta (study/ai/keytest.txt).
- Dost-Claude (10 Dec, paanchvi kisht): 19 packet ek saath (12-06_10, 12-07_06/08, 12-08_02/03/05/06/11/12/14, 12-09_01/03/04/06/07/09, 12-10_01/03/04) → rules_all +1006, test_queue +589. Ab 6 bundle (17 packet) baaki.
- Keytest (10 Dec 12:40 UTC, GitHub Actions): GitHub Models OK (gpt-4.1-mini, Llama-3.3-70B, gpt-4.1-nano); NVIDIA OK (minimax-m3.1-flash; key me newline tha -> strip fix); Ollama Cloud API har model HTTP 402 -> chain se hataya. Chain ab: Groq -> NVIDIA -> GitHub Models.
- Tosif (10 Dec) 'quality par farak na ho to badhao' → gemini_reader: Groq cap ke baad NVIDIA (minimax) / GitHub Models (gpt-4.1-mini, Llama-3.3-70B) se har run 40 aur transcript (wahi prompt, notes me [nvidia]/[ghm] tag); TIME_BUDGET 45->70 min, job timeout 130; gpt-4.1-nano hataya. 2-3 din baad quality check phir 80.
- Z.ai keytest (10 Dec): ZAI_KEY se teeno endpoint (api.z.ai, api.z.ai/coding, open.bigmodel.cn) par HTTP 401 Unauthorized → key hi galat/adhoori copy ya account active nahi. Tosif se key dobara copy karwana. NVIDIA (minimax) aur GitHub Models (gpt-4.1-mini, Llama-3.3-70B) phir OK.
- Z.ai keytest OK (10 Dec ~14:40 UTC): glm-4.7-flash jawab diya (thinking band, 1000+ tokens; ek-ek request, kabhi 429 -> retry). Pehli key adhoori thi (sirf ID; poori = ID.secret). Ab reader backup: NVIDIA -> GitHub Models -> Z.ai.
- **10 Dec 21:11 scheduled run:** collector OK (78 sources, 0 fail, 372 naye / 234 rakhe). auto_test PASS AI-A80B4F (`close>46.5`) = sirf sasta-share filter, niyam nahi → बेकार. test_queue 24 nipte (10 dohraav/level-specific, 6 aam salah, 4 test): r257 — FC-48C385 phika saal (≤7%) ke baad agla saal (Sensex 9/10 +, +29 vs +9; 1998-2007 farq nahi) **अभी analysis में**, 2026 phika (YTD −1%) → 2027 forward; FC-45CD06 52w high se −18% par kharid 300d (ausat +23 vs +19, par 2000 −29 / 2008 −33) **काम का (जानकारी, kishton me)**; FC-457833 FII fut short streak, FC-B10F52 oversold bounce **बेकार**. waiting 1404.
- **11 Dec 21:11 scheduled run:** collector OK (78 sources, 0 fail, 305 naye / 201 rakhe). auto_test PASS/WEAK me international short-term mean-reversion niyam the → r260 (shares + Nifty, placebo ke saath): Connors RSI2<10 >200DMA shares par placebo se farq ~0 (jeet 62% par placebo bhi 55%, ghata 4.7 > jeet 3.2) **बेकार**; Nifty index par RSI2 132 sauda +0.34 vs placebo 0.09 teeno daur + **अभी analysis में** (forward); Turnaround Tuesday, 5-din low, fib 61.8% **बेकार**. r260b 'nosebleed' exit (50DMA se 22% upar bech) ulta — aise share 60d me +2.1% aage **बेकार**. test_queue 27 nipte (10 test, 8 aam salah, 9 blocked data). Notebook r260 + i308/i309.
- **12 Dec 21:11 scheduled run:** collector 78 sources, 1 fail (NSE circulars), 100 naye / 56 rakhe. Office-PC local AI (qwen2.5:7b) 11 Dec 18:00 ke baad 90 item padhe, 22 kaam ke, 34 niyam — zyadatar aam salah/number nahi; GSR, 52wH breakout pehle hi test. 3 naye testable (Quantified Strategies) → r262 Nifty+BankNifty index (placebo 500 sims, cost 0.05/0.25): Chop+RSI2, RSI2 exit-60, RSI3+EMA100 **बेकार**; Connors RSI2 BankNifty par placebo jaisa (52pct) → Nifty RSI2 kamzor **अभी analysis में**. auto_test summary 12 Dec 08:00 me naya PASS nahi (wahi RSI2/price-level). Notebook r262 + i312, i308 note.
- **13 Dec 21:11 scheduled run:** collector OK (78 sources, 0 fail, 100 naye / 70 rakhe; NSE circulars wapas theek). Office-PC local AI (qwen2.5:7b) 12 Dec raat se 219 item padhe, 49 'useful' — zyadatar aam/number nahi; prompt ka udaharan (GSR 90 SILVERBEES) aur known-list galat videos me chipak rahe the → local_prompt.txt sudhara. r265: Minervini trend template 60d +1.6pp vs >200DMA (sab daur +, median ulta) **अभी analysis में**; '+8% din ke baad bacho' 2021 se ulta **बेकार**; Triple RSI Nifty/BankNifty placebo se bura **बेकार**. claims_log +4.
- **14 Dec 21:11 scheduled run:** collector 78 sources, 1 fail (Capitalmind), 333 naye / 215 rakhe. Office-PC local AI 13 Dec raat se 160 item padhe, 28 'useful' (zyadatar aam/number nahi; SILVERBEES chipkana 0 — prompt fix theek). r270 Nifty+BankNifty (placebo 500): Connors R3 (Nifty pctile 88), Raschke ROC2+3/10 (n12), Hanna VIX 14-22 + thrust (pctile 74-79) **बेकार**. auto_test me naya PASS nahi. claims_log +3. Notebook r270 + i323.
- **15 Dec 21:11 scheduled run:** collector 78 sources, 1 fail, 173 naye / 109 rakhe. Office-PC local AI 14 Dec raat se 146 item padhe, 27 'useful' (zyadatar level calls/aam). r273 (Kaggle 1-min 2015-26, placebo 300, 1-bar delay + 2x cost): **Hull MA(50) 60-min Nifty L/S** placebo pctile 100, teeno daur +, delay+cost ke baad +5.3 pts/sauda **अभी analysis में** (patla, 2026 −); Supertrend(11,2.9) 60m/daily, Quantpedia 11-12 short/12-14 long, pehli 15-min candle disha **बेकार**. auto_test me naya PASS nahi (RSI2/price-level dohraav). claims_log +4. Notebook r273 + i326.
- **16 Dec 21:11 scheduled run (Budhvaar):** collector OK (78 sources, 209 naye / 125 rakhe; status me fail nahi). Office-PC local AI 15 Dec raat se 182 item padhe, ~30 'useful' (zyadatar level calls/aam salah). auto_test: naya PASS nahi (wahi RSI2/price-level/fib dohraav; test_queue 3081 waiting). r277 (6 niyam, placebo ke saath): 52w low khareedo→52wH becho ('99.99%') — random din se bura, 95% = survivor bias **बेकार**; Velez 20MA pullback, PTJ 200DMA Nifty (placebo pctile 36), Heikin Ashi 3:25 **बेकार**; Dhan breakout (RSI>65+vol) 60d +0.53 vs placebo −0.34 — sirf bazaar >200DMA aur 52wH ke paas (momentum) **अभी analysis में**; green din→agla green = ARX-01 dohraav. claims_log +6, notebook r277 + i327.

- **16 Dec raat (Budhvaar deep study) r278:** r277 C Dhan breakout ko survivorship-free F&O list (482 शेयर, 139 बाहर हुए सहित, futures close + EQ volume, 2010-26) par dohraya: 60d excess +0.35 vs placebo −0.04 (t 2.0), 2021-26 sirf +0.11; 52wH ke paas +1.05 vs placebo +1.08 = poora edge momentum ka, RSI>65+volume shart kuch nahi jodti → **बेकार**. Notebook r278 + i332.
- **r279 (16 Dec raat):** Minervini trend template momentum 12-1 ke upar kuch jodta hai? Survivor panel par haan (+2.2%/maah Q5 ON−OFF, t 1.75) par survivorship-free F&O (2010-26, delisted sahit) par usi momentum decile me ON−OFF sirf +0.10%/maah (t 0.36), 3m −0.29 → **बेकार** (template = momentum ka doosra naam). Notebook r279, i317 बंद.
- **r280 (16 Dec raat):** Damodaran (local AI): Nifty 11:30-13:30 midday swoon nahi (+0.09 bp, short −2 pts/din) **बेकार**; January small-cap effect India me nahi **बेकार**. Naya: FY-end mausam — asli Nifty Smallcap250 index (2016-26) April me Nifty se +2.91% (t 2.05, 7/10 saal), Feb/Mar −0.8/−1.0; survivor panel April +4.8 (t 6.4, 87% saal) → **अभी analysis में** (forward April 2027). Notebook r280 + i333.
- **r281 (16 Dec raat):** High Tight Flag (40 din +100%, flag <25%, breakout): survivor panel 1089 ghatna, 20d excess +5.0 (t 5.9) vs placebo +0.7, stop 8%/target 20% jeet 43%, avg jeet/haar 2.38 — par edge zyadatar illiquid aadhe me (survivor bias), liquid aadha 20d +3.1 vs −0.7, Nov23-now kamzor; F&O surv-free me sirf 12 ghatna → **अभी analysis में** (forward watch A/B). VCP: saade 52wH breakout se bura → **बेकार**. Notebook r281, i334/i335.
- **r282 (16 Dec raat):** test_queue candle niyam (shares 2003-26): Open=Low + close high → agle open (20d +0.22 vs −0.25) **बेकार**; marubozu + naya 52wH + volume (+0.59 vs saada 52wH breakout) **बेकार** (momentum); marubozu support par + delivery > 20d avg 20d +1.64 vs kam-delivery −1.10 (t 2.8), 60d 0 → **अभी analysis में** (kamzor). Notebook r282 + i336; test_queue 3 done.
- **r283 (16 Dec raat):** asli NSE sector indices 2016-26 par test_queue ke 3 rotation niyam: 20+60 satra relative-strength top-4 (+0.13%/maah, placebo 73pct) **बेकार**; LowVol>HighBeta + VIX → FMCG/Pharma (n28, −0.39) **बेकार**; Faber 3m>10m MA (Nifty500 CAGR 3.5 vs 12.3) **बेकार**. Notebook r283 + i337; test_queue 3 done.
- **r284 (16 Dec raat):** dost-Claude FC 7 niyam: **IPO listing-day high breakout** (120 satra me pehla close upar) 772 ghatna, 20d +3.86 vs usi IPO ka random din +0.38 (t 5.0), liquid aadha +4.5 vs −0.5, stop 8%/target 20% jeet 40%, w/l 2.3 → **अभी analysis में** (survivor/liq-D bias; forward watch). VIX +10% & >17 ke baad 5 din Nifty chaal 1.45% vs 1.07 → **काम का (जानकारी)**. Gap-down strong close, HH-HL streak, tight 3-din base, 200DMA reclaim+HL, Nifty death cross exit (ulta) → **बेकार**. Notebook r284, i338/i339; test_queue 7 done.
- **r285 (16 Dec raat):** ET-02c — White Marubozu ko 3:20 PM par pehchaan kar 3:20 bhaav par kharid (m5_all 1759 share, 72 din): 5d −0.21, 15d −0.26 (placebo −0.54/−0.80); sirf 61% close tak marubozu rahe; close-wale marubozu ka faayda look-ahead tha → **बेकार** (Feb 2027 me dohrana). CAS (7 Dec) ke baad 3:20→close |drift| 21 bp vs pehle 27. Notebook r285 + i340.
- **r286 (16 Dec raat):** test_queue TA batch: 3MA+StochRSI+ADX swing (jeet 65% par avg jeet/haar 0.84, placebo jaisa), narrow-range EMA10 upthrust, failed inside bar, BankNifty NR7-top breakdown ("80%" — asal me 48%) → sab **बेकार**. Power Play = HTF (r281). Notebook r286 + i341; test_queue 5 done.
- **r287 (16 Dec raat):** i331 — Dec→madhya Jan tezi aur Jan-Feb kamzori budget ki wajah se ya mausam? Budget 28 Feb (2003-16) se 1 Feb (2017-26) khiska: calendar windows dono daur me ek jaise (1 Dec-15 Jan +4.6/+3.6, 16-31 Jan −4.6/−3.4, Feb −4.8/−3.7) aur interim/July saalon me bhi → **मौसम है, budget nahi — काम का (जानकारी)**. Notebook r287, i331.
- **r288 (16 Dec raat):** test_queue index niyam: Nifty tight month (≤3%) → kuch nahi; sector 13 hafte ≥12pp aage → agle 13w +1.7 (t 1.6, 2016-19 ulta); sector ATH + ratio 52wH → +2.75 (sirf 2023-26 PSU daur) → teeno **बेकार**. Saath me 35 level-specific (ek din ke bhaav star) niyam done kiye. test_queue waiting 3025. Notebook r288 + i342.
- **r289 (16 Dec raat):** AS-01 Varadi Inflation Compass India version (NSE sector indices 2016-26): CAGR 16.4 vs Nifty500 12.3, DD −28 vs −30; par 24 mapping me rank 3 (88pct, 95 nahi), 2016-19 peeche → **अभी analysis में (कमज़ोर)**; aaj state growth↑ inflation↓ → IT+Bank (forward). Notebook r289 + i343.
- **r290 (16 Dec raat):** AS-02/i68 — haal ke natije se strategy chunna: 26 NSE index-strategies (2018-26) par trailing Sharpe/return (3-36 maah) top-3 kabhi EW se behtar nahi; 3m Sharpe se chunna ulta −0.49%/maah (t −1.9) → **काम का (जानकारी/guardrail)**: paper strategies 2-3 mahine ke natije par mat badlo. Notebook r290, i68.
- **सार (16 Dec raat, Wednesday deep study r278–r290, 13 parts, ~45 niyam + 35 level-specific nipte):**
  - **अभी analysis में (naye):** IPO listing-day high breakout (r284: 20d +3.9 vs +0.4, liquid aadha +4.5, stop 8/target 20 jeet 40%, w/l 2.3 — survivor/liq-D bias), High Tight Flag (r281: 20d +5.0 vs +0.7; liquid aadha +3.1), FY-end small-cap mausam (r280: asli Smallcap250 April +2.9 t 2.05, Feb-Mar −), marubozu+support+high delivery (r282, kamzor), Inflation Compass India (r289, kamzor).
  - **काम का (जानकारी):** Dec-madhya Jan tezi / madhya Jan-Feb kamzori = mausam, budget nahi (r287, budget-date natural experiment); VIX +10% din ke baad 5 din chaal 1.45% vs 1.07 (r284); haal ke natije se strategy chunna bekaar/ulta (r290).
  - **बेकार:** Dhan BO survivorship-free (r278 = momentum), Minervini template momentum ke upar kuch nahi (r279, survivorship-free), midday swoon + January effect (r280), VCP (r281), sector rotation 20/60 RS, LowVol/HighBeta, Faber (r283), Open=Low, 52wH marubozu (r282), gap-down strong close, HH-HL, 3-day base, 200DMA reclaim, death cross (r284), 3:20 marubozu (r285), StochRSI/ADX, NR upthrust, FIB, BankNifty NR7 (r286), tight month, 13w RS, ATH+ratio (r288).
  - **Sabak:** survivor panel par trend/breakout filters foolte hain — r278/r279 me F&O survivorship-free list par edge gayab; HTF/IPO ko isi wajah se sirf liquid hisse aur forward watch se aage badhana.
- **r291 (16 Dec raat):** asli Nifty Smallcap250 − Nifty (2017-26, survivorship-free): 1 Dec-15 Jan +1.84 (t 2.3, 8/10 saal), 16 Jan-27 Feb −2.09, March −1.03, April +2.91 (t 2.05) — r280/r287 ki disha pakki, par sirf 10 saal aur 2025-26 Dec-Jan ulte → **अभी analysis में** (khareed-samay jaankari). Notebook r291, i333.
- **r284c (16 Dec raat):** IPO listing-high ko NSE past-issues list (asli listing date, 2016-26) se pakka kiya: hamare panel me listed IPO ka sirf 81-92% (10-19% ghayab = survivorship); verified 280 ghatna 20d +4.36 vs +0.43 (t 4.2), liquid +5.2 — par 2013-20 (n66) placebo se sirf +0.39, edge mukhyatah 2021-26 IPO boom → **अभी analysis में** bana, forward watch zaroori. Notebook r284 next_step + i338.
- **r292 (17 Dec raat, deep study doosra hissa):** arXiv 2507.04859 'expiry-din SIP 1 tareekh se 0.5-2.5%/saal behtar' — asli XIRR (Sensex 2001-26, Nifty 2007-26, har mahine se rolling): expiry 1y +1.0, 10y sirf +0.08; par td15 aur expiry-3 bhi utna hi → expiry khaas nahi, paper ka 'CAGR' tareeka galat (10y SIP XIRR ~11.5-12%, unka 6.7 nahi) → **बेकार**. Crump 1874 settlement se pehle ulti chaal/droop: expiry-3→expiry Nifty +0.07 vs aam +0.14; M≤−3% ke baad +0.86 par ek 2020 ghatna (+9.3) par tika → **बेकार**. Notebook r292, i344/i345.
- **r293 (17 Dec raat):** Reminiscences (Livermore) ke 5 share-niyam (survivor panel 2003-26, placebo): gol ank (100/200/500..) pehli baar paar = baaki ATH jaisa ya kam (60d +1.8 vs +2.3) **बेकार**; 3 din me level par lauta 'nakli' breakout aage held jitna **बेकार**; mazboot industry (3m median ≥15%) me pichhda share (3m ≤0) peers se 20d −0.8 / 60d −2.0 peeche, chaaron daur — par bazaar se neeche nahi → **काम का (जानकारी)**: catch-up kharid mat karo; badi girawat ke baad 3 din me aadhi wapsi nahi / mazboot din kamzor share → bazaar-ausat, exit se kuch nahi bachta **बेकार**. Notebook r293, i346-i348.
- **r294 (17 Dec raat):** kitabon ke index niyam (Sensex 1997-26 + Nifty): Crump Mar-Jun mausam (Sensex +1.14/maah vs baaki +1.28, H2 > H1) **बेकार**; tez chadhai jaldi palatti — ulta (50% wapsi 35 din vs girawat ke baad 20) **बेकार**; uptrend me 3% shake-out kharid = RSI2 (r260) ka dohraav (Sensex lambe daur me placebo jaisa, ausat haar > jeet) **बेकार**; Butler failed recovery = bear (n10, Nifty par ulta, Jun-2026 signal ke baad +12%) **बेकार**; Harper crash-rally retest sikka; bear −4% din kuch khaas nahi **बेकार**. Notebook r294, i349/i350.
- **r295 (17 Dec raat):** **Bonus/split ke baad pichhadna (Livermore LEF-22)** — 1056 ghatna 2003-26: ex-date se pehle ki close se 20d excess −3.65 (median −4.45, t −8.6) vs placebo 0.0; 60d −3.8; chaaron daur −3..−4.5; bade run-up ke baad 20d −5.4 vs +0.7. Artifact jaanch: ex-day +2.1 phir roz girawat; glitch hatakar −3.4 → **अभी analysis में (मज़बूत)** + guardrail: bonus/split ex-date par nayi kharid nahi; aage ghoshna-din split + forward watch (bonus_upcoming.csv). Butler: dividend wale share correction me kam girte (13/16, +3pp) **काम का (जानकारी)**; volume pump, stop-run reclaim, '50% neeche sasta' **बेकार**. Notebook r295, i351/i352.
- **r296 (17 Dec raat):** r295 bonus/split ko jaancha: liquidity A −2.9 / B −4.6 / C −7.9 (20d); F&O share −2.3, non-F&O −4.5; par survivorship-free F&O futures (2010-26, bhaav se split pehchaan n155, delisted sahit) 20d sirf −0.3, non-survivors +4.0 (n24); futures-short idea jeet 57% par avg haar > jeet. → **अभी analysis में (madhyam kiya, mazboot nahi)**; guardrail (ex-date par nayi kharid nahi, khaas kar B/C) theek, short nahi. Notebook r296, r295 verdict update.
- **r297 (17 Dec raat):** kitabon ke top/tal sanket: Sensex 52wH ke paas par breadth patli (bottom 20% aur girti) → 126d −0.8 vs +6.1, teeno daur kamzor = **BR-01 (r073) ki pushti, अभी analysis में; aaj ON (breadth 14%, purane leaders −20%)**; purane leaders ≥8% neeche wala roop bekaar. Butler 'sust volume + gira bazaar = kharid' 250d +31 vs control +20 par sirf 5 daur (aakhri Mar 2026) → **अभी analysis में (kamzor)**; high par bhaari volume, turnover +50% y/y **बेकार**; capitulation volume ghatna hi nahi. data_gaps me G-MONSOON, G-MTF, G-CASHTO jode. Notebook r297, i353/i354.
- **r298 (17 Dec raat):** Clews 'Fifty Years in Wall Street' + Francis 'Chronicles' (subagent ne niyam wale hisse padhe): crash ke baad pehli +3% rebound ke baad 20 din me low dobara (Sensex 68%, Nifty 53%) **काम का (जानकारी)**; yuddh/aatank jhatke d1 −0.2, d20 +2.9 (6/8 laute) **काम का (जानकारी)**; high par repo 6m me +100bp → 12m +1.6 vs +12.6 (3 daur) aur repo cut ≥100bp ke baad Smallcap250 − Nifty +17.9 vs −2.4 (2 daur) **अभी analysis में (कमज़ोर)**; squall kharid (Sensex placebo se bura), lambi tezi = badi girawat (ulta), shaant bazaar, junk-daud crash **बेकार**. Chunav natije d1 +2.4 ausat (n7) jaankari. Notebook r298, i355-i357.
- **r299 (17 Dec raat):** Livermore probe (1/5 lo, munafa dikhe tab badhao): edge nahi — pura size 60d +10.7 vs probe +5.75 aadhe poonji-din par (prati poonji-din barabar), sirf nuksaan ki poonchh chhoti (p5 −20 vs −28) **बेकार**; 'bull me baithe raho' — Sensex bull me buy-hold 8.2%/saal vs 4% lekar 3% par wapas 4.4% **काम का (जानकारी)**; Butler naya IPO listing-din close se 250d median −13% (379 verified) **काम का (जानकारी)**; dividend badhne par becho ulta **बेकार**. Notebook r299, i358/i359.
- **r300 (17 Dec raat):** Butler 'margin wale 80% haarte': 3 saal me 75%+ doobne ki sambhavna — Sensex L2 0%, L3.3 7%, L5 37%; akela liquid share L2 17%, L3.3 34%, L5 55% (byaaj bina) → **काम का (जानकारी/guardrail)**: akele share me 2x se upar leverage nahi. Francis 'badi daud ke baad dheemi dhalan = panic' **बेकार** (57% vs 60%); Crump crisis ke baad uncha dividend yield: 2008-09 +35pp, 2020 −57pp → **अभी analysis में (kamzor)**. Notebook r300, i360/i361.
- **r301 (17 Dec raat):** test_queue ke 8 daily niyam (placebo ke saath): >200SMA gap-down laal din bounce, Bollinger %B<0, 3-candle rule, pharma 50-week EMA bounce, Nifty KAMA5, Nifty RSI2>95 short, ≥11 sector index sab SMA upar → sab **बेकार**; 33/33/33 large/mid/small (2016-26) CAGR 15.1% DD −46% vs Nifty100 12.2% DD −38% (jaankari: 'kam jokhim' galat). Notebook r301, i362; test_queue 8 done.
- **r296d (17 Dec raat) — sudhaar/galti-jaanch:** bonus/split wala niyam pehle se f71 (scripts/corp_actions.py: 'ex se pehle run-up, ex ke baad 20 din −6%') me tha — r295 uska dohraav nikla. Survivorship-free jaanch: ex-baad −6% asal me survivor panel ka badha ank (F&O share −2.3%, futures-pahchaan delisted sahit ~0); run-up hissa (ex se 10 din pehle kharid, cum din bech) survivor panel +3.4% (liq C +5.3) par survivorship-free F&O +0.0 (survivors +1.0, delisted −5.4). Matlab BONUS paper line ka edge ab tak ke andaze se kam ho sakta — sirf liquidity A/B, live 30 saude se faisla. Notebook r296 update.
- **r302 (17 Dec raat):** Francis (Rothschild chaal) 'tay achhi khabar se pehle girao': Budget se pehle 5 din kamzor → baad 5 din Sensex +1.49 (62%) vs pehle mazboot → −1.91 (34 budget, corr −0.24; 2013-26 −0.67) → **अभी analysis में (कमज़ोर)**, forward Budget 1 Feb 2027; RBI din kuch nahi; Clews 'lambi byaaj dar gire to karz wale sector chadhe' ulta (−5.1 vs +6.0) **बेकार**; Van Antwerp fasal mausam Jun-Aug **बेकार**. Notebook r302, i363/i364.
- **r303 (17 Dec raat):** Livermore batch 2: mazboot share + uska group bhi mazboot (≥60% saathi 50DMA upar) 60d +1.8 vs group kamzor −0.0, teeno daur → **अभी analysis में (madhyam)**; repo 3 mahine me +100bp → 5 daur me 4 baar agle 3m Sensex neeche (ausat −10%) → **अभी analysis में**; IPO baadh (6m listing top 20%) ke baad Sensex 12m +4 vs +13 → **अभी analysis में (kamzor), aaj ON (2025-26 IPO lehar)**; buri khabar andekhi, absorption volume, smooth trend, exhaustion volume **बेकार**. Notebook r303, i365-i367.
- **r304 (17 Dec subah, deep study teesra hissa):** LEF-12/13 ko F&O 2010-26 (482 share, near-futures) par dohraya — industry sirf survivors ke paas (139 hate share me 1), to ye 'liquid F&O' jaanch hai: LEF-12 laggard 20d −0.15 vs saathi +0.10 (t −0.6), daur ulte; LEF-13 group ≥60% 60d +0.03 vs <40% +1.11 (ulta) → dono **बेकार** (r293/r303 ka asar survivor/chhote share ka). Notebook r304, i347/i365.
- **r305 (17 Dec subah):** test_queue 13 niyam: IPO pehle saal 30-50% girawat par kharid (379 IPO) 60d −4.7 vs usi IPO ke baaki din −0.9 (t −3.3, dono daur) → **काम का (guardrail: girte naye IPO me kharid nahi)**; IPO issue-price support, 52wH+10x volume (60d +0.4 vs kam-volume +3.8), +5%/7x volume, 40wMA+7.5% 5 hafte (= momentum), NR13 hafta, 52wH+delivery, Nifty extended+breadth+VIX (1 hi din), Markov state → **बेकार**. TSES-08 = r248 dohraav. Notebook r305, i368.
- **r306 (17 Dec subah):** test_queue index niyam (Nifty/BankNifty 2007-26, cost 0.05, placebo 500): **turn-of-month** (mahine ke aakhri 5 + pehle 3 din) Nifty +0.75%/sauda, placebo 94pct, teeno daur + (0.96/0.60/0.64) → **काम का (जानकारी, r209 ki pushti)**; FDOM akela +0.16 (2015-20 ~0); Williams %R2, 3 lower closes, Double-5, RSI5 reversal, QS-exit, '5th din se 3rd din' → **बेकार** (sab me ausat haar > jeet). Notebook r306, i369.
- **r307 (17 Dec subah):** r282 C (marubozu + 100d low ke paas + delivery qty > 20d avg) gehra: delivery % wala roop placebo se sirf +0.36; delivery% nahi par total volume ooncha → +2.36 (delivery-qty jaisa hi) = asar **volume** ka, delivery ka nahi; liquidity A me 20d +0.90 (t 1.5), 60d ~0; B +4.9 (n167), C 60d −2.6 → **बेकार** (analysis se hataya). Notebook r307, i336.
- **r308 (17 Dec subah):** test_queue batch 2 (12 niyam): **'Nifty Shop'** (20DMA se sabse neeche 5 liquid share) survivor panel par 5d +0.55 (t 9, teeno daur) — par F&O survivorship-free (delisted sahit) par −0.14, 5-din portfolio CAGR −12% vs EW +8% → **बेकार** (sabak: 'aaj liquidity A' filter bhi look-ahead hai); naye 10d high par kamzor close (IBS<0.15) 5d −0.34 vs −0.09 (t −12) → **काम का (जानकारी: aise din kharid nahi)**; 6 laal mahine deep value, 6 laal hafte, doji follow-through, 1-red pullback, 20DMA bounce, lagatar RS, Nifty MACD/200DMA band/LL-LH → **बेकार**. Notebook r308, i370.
- **r309 (17 Dec subah):** r144 (31 March ke 12m losers decile → April wapsi, survivor panel +1.75) ko F&O survivorship-free (2011-26, delisted sahit) par: Mar-end +0.14 vs baaki mahine −0.98 (p 0.28, hit 50%, 2020 hatakar −0.34); Dec-end baaki jaisa → **बेकार (kamzor)**; 2023-26 chaaron saal + isliye 31 Mar 2027 sirf note. Sabak (r308+r309): survivor panel ke chhote-samay reversal/loser niyam survivorship-free par gayab — baaki aise niyam ek-ek karke dohrane (todo).
- **r310 (17 Dec subah):** i171 F&O 10-hafte low reversal (analysis tha, r113/r131 survivor panel) ko F&O survivorship-free (2010-26, close-only proxy: hafte ka low/high = daily close ka min/max) par: 20d −0.09 vs placebo −0.03, 60d −0.40 vs −0.08; bazaar<200DMA 60d −0.63 vs −0.35; hate share ka hissa 60d −1.75 → **बेकार** (analysis se hataya). Notebook r310, i171.
- **सार (17 Dec subah, Budhvaar deep study teesra hissa r304–r310, 7 parts, ~40 niyam):**
  - **काम का (जानकारी/guardrail):** naye IPO me pehle saal 30-50% girawat par kharid ulta (r305: 60d −4.7 vs −0.9); turn-of-month (aakhri 5 + pehle 3 din) Nifty +0.75%/sauda, placebo 94pct (r306, r209 pushti); naye 10d high par kamzor close wale din kharid nahi (r308).
  - **analysis se बेकार kiye (survivorship-free F&O par gayab):** LEF-13 group confirmation, LEF-12 laggard (r304), marubozu+delivery (r307 = volume ka asar), 31 March losers → April (r309), 10-hafte low reversal (r310).
  - **बेकार:** IPO issue-price support, 10x/7x volume breakout, 40wMA+7.5%, NR13 hafta, 52wH+delivery, Markov state (r305); WR2, 3 lower closes, Double-5, RSI5 reversal, QS exit (r306); Nifty Shop (survivor par +0.55, F&O par −0.14, CAGR −12%), deep value 6 laal mahine, doji, 20DMA bounce, MACD/200DMA band (r308).
  - **Sabak:** 'aaj ki liquidity A' se chhaanta panel bhi look-ahead hai; chhote-samay reversal/loser niyam pehle F&O survivorship-free (nse_hist fo/) par jaanchna. test_queue waiting 3250.
- Tosif (17 Dec live) 'dost ke Claude ke liye do': 75 packet jawab baaki (6 purane bundle 10 Dec + 58 naye packet) → 20 naye bundle (Bundle_2026-12-17_22..41); naye prompt P31 (F&O se hate 139 share ka sector/fate — r304 ki seema hatane ke liye) aur P32 (bonus/split ghoshna-tareekh 2015-26); P21d aur P26 (8/7 Dec, abhi baaki) ke saath zip Dost_Claude_17Dec.zip diya.

### 17 Dec raat — dost-Claude jawab process
- 98 file inbox me (28 duplicate hataye); 72/75 packet ingest, +4172 rules, test_queue +2878. Missing: Bundle 10_20.
- r311 LEF-12/13 + P31 sector (delisted shamil) → बेकार pakka.
- r312 P26 insider 2007-26: Director/KMP ≥5cr bikri → 60d −2.53 (t −2.7) काम का guardrail; promoter buy 60d mean + par median − (analysis); promoter sell, smallcap bulk/block बेकार.
- r313 P32 bonus/split ghoshna (91): ghoshna se pehle +4.85 teji; ghoshna par kharid बेकार; ex ke baad −2.21 (r295 pakka).
- P21d fundamentals jode (104 naam).

### 17 Dec 21:11 source run (chupchaap, report nahi bheji)
- **r317:** auto_test PASS soochi (RSI2<10 >200DMA, RSI2<5, RSI3+EMA100, RSI5, 5-din low) F&O survivorship-free 2010-26 (delisted sahit) par: dev excess ~0 (t<1), 2021-24 sab ulte; 10-slot portfolio CAGR −1..+2% vs NIFTY fut 11%, DD −48..−63% → **बेकार pakka**, r260 RSI2<5 analysis hataya; holdout khola nahi (dev hi fail).
- Office-PC local AI: aaj 129 item, 17 me niyam — sab pehle jaanche ya aspasht → naya testable 0. Queue top news: 2 naye vichar (ace-investor pick, farm-loan waiver→PSU bank) analysis/data gap (G-ACEINV, G-WAIVER).
- Robot: source_collector theek (78 source, 72 kept), ai_manager/auto_test chal rahe; Capitalmind feed 404 → capitalmind.in/rss.xml. काम का: kuch naya nahi.

- **18 Dec 20:41 research run:** r320 champion v2 (delisted sahit, net tax) COMBO20 2011–Jun24 18.9% vs Nifty ~13%, par Jul24 se −1.4% vs +2.8% → UNCLEAR; r321 1/3 Nifty+COMBO+gold 13.8%/−21% (2011-26) → PAPER robot CHAMPION-3 chalu; r322 index intraday ML FAIL (t<1); r323 PSU bank uchhal 5d +1.4 UNCLEAR. F&O safai ki galti theek (fo_clean.py). d07 #36. scan-data push fail theek kiya.

### 18 Dec 21:11 source run: (1) बड़ी कमी दूर — Kaggle से सभी NSE शेयर (बंद/delisted समेत) का 2001-26 रोज़ का भाव मिला, branch `survfree`; अब शेयर-स्तर की हर जाँच इसी पर. साथ में नतीजों का surprise, insider, और 2020-26 के असली option भाव.
- (2) r327: r318 वाला 52-हफ़्ते breakout (mid/small, paper चालू) साफ़ data पर भी बचा — 2005-Jun24 23.8%/साल, गिरावट −32% बनाम वही शेयर बराबर-बराबर 13.6%/−76%; पर बढ़त का t 1.2 और sector label अधूरे → analysis, paper जारी.
- (3) r327: momentum + कम-उतार-चढ़ाव (COMBO), rank 101-500: tax के बाद 22.5% बनाम Nifty 10.3% (t 3.1), holdout 7.7% बनाम −1.5%; पर गिरावट −59% और अपने ही शेयर-समूह से बढ़त पक्की नहीं (t 0.9) → नया paper book COMBO-MID, पहला signal 31 Dec. बड़े 200 शेयरों में यही holdout में −5%.
- (4) बेकार: तिमाही rebalance (r324); पहले घंटे का झूठा breakout और 9/21 EMA+Supertrend pullback (r325, जीत 30-34%, हर सौदे घाटा); अच्छे नतीजे पर ख़रीद (r328).
- (5) analysis: top-3 sector momentum; ख़राब नतीजे के बाद 60 दिन −2.8% (median −5.0, t −2.1); असली option भाव पर weekly condor ≈ 0, volatility filter सिर्फ़ BankNifty में थोड़ा.
- (6) 150 नए AI-नियम + 130 ख़बर-शीर्षक देखे, ज़्यादातर stock-tip/पहले जाँचे. नए source 5 (सब data).
- (7) Robot ठीक; PIB और Alpha Architect feed एक बार fail. काम का: कुछ नहीं (असली पैसे लायक़ कुछ साबित नहीं).

- **19 Dec 20:41 research run:** r329 quality/value champion me: UNCLEAR (bade 200 me bigda; mid/small return badha par DD -29→-50), GROW mid/small t 3.6 analysis; r330 vol-target FAIL (fayda sirf 2008); r331 S&P relief-rally BankNifty short n16 +0.83 UNCLEAR; r332 Brent→tyre margin 1-2 timahi baad t -3.9, copper→cable ~0 (jaankari); r333 GAPFADE live 0.00%/sauda, stop nahi badla. d07 #37. indicator_lab MA-1W theek (min_periods). Do website page nahi khule (Navia, GitHub commodity issue).


### 19 Dec 21:11 source run (सब जाँच बंद/delisted शेयर समेत साफ़ data पर)
(1) r335 नया IPO जो 120 दिन में पहली बार listing-दिन के close के ऊपर बंद हो: 2016-Jun24 में 10 शेयर की किताब 35.8%/साल, गिरावट −41% बनाम NIFTYBEES 15.8%/−38%; उसी उम्र के कोई भी IPO 24.9%. पर आम (median) सौदा 120 दिन में साथियों से −1.8, 30 शेयर रखने पर बढ़त कमज़ोर → analysis. नया paper book IPO-LH, 21 Dec से.
(2) साफ़ बात: उस paper robot का code जाँचते समय ग़लती से Feb-Oct 2026 का नतीजा दिख गया; इसलिए 2026 अब "छुपा हुआ" data नहीं गिना जाएगा, सबूत आगे के paper से ही.
(3) बेकार: demerger वाली नई कंपनी 6-12 महीने बाद ख़रीदना (r334, कमाई सिर्फ़ Adani Green जैसे 2-3 शेयर से; median −26%); IPO का 3-12 महीने base breakout.
(4) पुराने नियम दोबारा (r336): 5+ साल पुराने high का breakout सामान्य नए high जैसा ही; IPO 30% गिरे तो न ख़रीदो — असर सिर्फ़ 2021-24 में, अब analysis.
(5) Director/KMP की ≥1 करोड़ बिक्री के बाद 60 दिन −2.1% (t −3.4), बाद के data में भी उसी दिशा पर कमज़ोर; momentum किताब में लगाने से फ़ायदा शून्य → सिर्फ़ जानकारी.
(6) 110 नए AI-नियम और ~90 ख़बर-शीर्षक देखे, 11 claim दर्ज; 19 stock/level tip हटाए. नए source 0.
(7) Robot: collector, AI पढ़ाई, dead_sector चालू; Kaggle data अब ग़लती से fail नहीं गिनेगा; indicator_lab दोबारा चलाया. असली पैसे लायक़ नया: कुछ नहीं.


- **20 Dec 20:41 research run:** r346 PLAYBOOK theek N15 roop 28.3%/-35 vs Nifty 16.9/-38, t1.9 (2008 ke saath -67; 1/3 gold se -40), N aur rebalance-din nahi badle, holdout band; r347 CHAMPION-3 badlav nahi (t1.7); r348 FPI roz FAIL; r349 sector-seema FAIL; r350 sector ka <=-3% hafta -> 12 hafte -2.5% (analysis, d07 #38). Chain pharma-us.md. 2 page nahi khule (Canadian Mining Report, Liquide).


### 20 Dec 21:11 source run ( delisted शेयर समेत data, 2024-07 के बाद का हिस्सा इन नियमों के चुनाव में इस्तेमाल नहीं)
(1) r353: आपके laptop वाले videos के monthly Nifty option ढाँचे (bear put spread, 1-3-2 put ratio, call butterfly) और triple calendar, असली भाव पर 2020-Jun24, 52 महीने: ख़र्च के बाद किसी में भरोसे लायक़ कमाई नहीं. Put ratio का सबसे बुरा महीना margin का −22%, triple calendar (expiry तक) −27%. बीच के adjustment नहीं जाँचे (सिर्फ़ दिन के अंत का भाव है) → बेकार.
(2) r355: "momentum में कम-turnover वाला आधा हिस्सा बेहतर" (freefincal: 19.4% बनाम 8.5%) हमारी PLAYBOOK में नहीं चला: −1.7%/साल (t −1.2). ज़्यादा-turnover वाले आधे की गिरावट 12.5 अंक गहरी → सिर्फ़ जोखिम की जानकारी.
(3) r351: पिटे sector में 12 हफ़्ते ख़रीद रोकना: PLAYBOOK में +0.3%/साल (t 0.4) → बेकार.
(4) r352: 3-4 साल से पिछड़े sector ख़रीदना: −0.4 से +1.0%/साल, 2019-24 में घाटा → बेकार.
(5) r354: Gold 15 Dec से 25 Jan: 2001-24 में औसत +3.85% (आम 1.2%), पर साल की बाक़ी खिड़कियों से तुलना में संयोग हो सकता है (p 0.20) और 1975-2000 में कमज़ोर → analysis, सौदा नहीं. ग़लती: पहली गिनती में 2025-26 भी जुड़ गए थे (t 3.9); ठीक करके t 3.6.
(6) क़रीब 300 नए AI-नियम और 110 ख़बर-शीर्षक देखे, 13 claim दर्ज. नए source 2: freefincal, Quant India. एक page (Thuztra) नहीं पढ़ा गया.
(7) Robot: collector 83 source, 0 fail; असली option भाव वाला robot अब नई जाँच भी चला सकता है. Gemini के कुछ model 503 दे रहे हैं. काम का: कुछ नहीं; PLAYBOOK नहीं बदली.

- **21 Dec 20:41 research run:** r364 PLAYBOOK mausam-switch (8 roop) FAIL, sthir gold hi theek; r365 gold hissa UNCLEAR; r366 GAPFADE asli 1-min 2022-24: kaagaz +0.30% t5.3, par 18% saude upper circuit me band -> karne layak +0.10% t1.0 = FAIL, holdout band, engine.py me circuit-jam theek; r367 US10Y +0.40/20 din -> BankNifty 20d 13/15 neeche (analysis, holdout band, abhi sanket band). CHAMPION-3 ne pehli kharid ki. d07 #39. thehawk aur Kitco page nahi khule.


### 21 Dec 21:11 source run (ख़र्च के बाद; 2024-07 के बाद का data नहीं खोला)
(1) ग़लती पकड़ी और ठीक की (r369): PLAYBOOK में लिखा था कि 1/3 gold साथ हो तो सबसे बड़ी गिरावट −40%. वह सिर्फ़ December अंत में बराबर करने की क़िस्मत थी. 12 अलग महीनों का औसत −46% है (−40 से −48), कमाई ~19%/साल. Gold से बचाव फिर भी बड़ा है (बिना gold −67%).
(2) Gold का हिस्सा कब बराबर करें: साल में एक बार काफ़ी. 5/10/15 अंक वाला band पक्का बेहतर नहीं.
(3) r368 "दिन के सबसे नीचे band हो तो ख़रीदो" (Quantpedia): Nifty −0.10%, BankNifty −0.18% प्रति सौदा → बेकार.
(4) r370 "7 हफ़्ते लगातार गिरा share छोड़ो": उतने ही गिरे दूसरे shares जैसा ही → बेकार.
(5) r371 PSU bank आज −4.3%: पुराने ऐसे दिनों (≤−3%, 22 बार) के बाद 20 दिन में औसत −1.0% (t −0.8). वापसी का सबूत नहीं, और गिरने का भी पक्का नहीं.
(6) r372 ET के scan (VWAP से 2% ऊपर; RSI 50 पार + 3.5% तेज़ी): अगले 20 दिन अपने group से 0.5-0.9% पीछे → एक दिन की तेज़ी के पीछे न भागो.
(7) r373 P/E की रफ़्तार से अगला महीना: असर नहीं → बेकार.
(8) क़रीब 330 नए AI-नियम और 130 ख़बर-शीर्षक देखे, 12 claim दर्ज. नए source 0; Moneycontrol feed बंद किया.
(9) दिक़्क़त: 8 web page की अनुमति नहीं मिली, इसलिए 5 लेख robot के लाए text से पढ़े, 3 Quantpedia लेख और TradingQnA वाला बाकी. Quant India feed robot को 403 दे रहा है. बाकी robot चालू.
काम का नया: कुछ नहीं; ख़रीद-बिक्री का कोई नियम नहीं बदला.
- 2026-12-22 20:41 research: r378 WEEKLY_IC portfolio UNCLEAR+ (80/20 Sharpe 1.17->1.76 DEV, 0.84->1.49 HOLD; VRP filter FAIL); r379 raat/0DTE FAIL (nuksaan expiry din me; ATM±10 data jaal pakda). Checklist #40. Ideas i415-i419. Paper niyam nahi badla. Kaam ka nahi: koi PASS nahi.

### 22 Dec 21:11 source run (ख़र्च के बाद; 2024-07 के बाद का data नहीं खोला)
(1) r380: TradingQnA लेख का दावा "index पर intraday Supertrend (14,5)/(20,5) लगभग फ़ायदे में" — 1-min पर साफ़ घाटा (PF 0.90-0.94); 5-min Nifty PF 1.10 (t 2.0), एक candle देरी से ख़त्म, buy-hold से कम → बेकार.
(2) r381: "Nifty PE 19 पर ख़रीदो, 21-24 पर बेचो": गिरावट −14% (buy-hold −38%), कमाई बराबर; पर 11 साल में सिर्फ़ 2-4 सौदे (ज़्यादातर 2020 crash) → अभी analysis में.
(3) क़रीब 250 नए AI-नियम और 70 ख़बर-शीर्षक देखे, 10 claim दर्ज; पुराने stock-target tip छोड़े. नए source 0.
(4) Robot: collector 85 source, सिर्फ़ Quant India कभी-कभी 403; YouTube RSS फिर ठीक; AI पढ़ाई चालू.
काम का नया: कुछ नहीं; ख़रीद-बिक्री का कोई नियम नहीं बदला.
- 2026-12-23 20:41 research: CHAMPION-3 kitaab ki atki tareekh theek (23 Dec line aayi); r383 OPT_BUY_EXP FAIL -> paper band, FUT_EXP sirf mahina-expiry (UNCLEAR); r384 naked strangle poora hafta FAIL. Paper niyam 1 badla (expiry-kharid). Checklist #41. Koi PASS nahi.

### 23 Dec 21:11 source run (ख़र्च के बाद; delisted शेयर समेत data)
(1) r385 लगातार lower circuit (LiveMint): 2+ दिन ≥4.8% गिरकर low पर बंद share अगले 60 दिन group से 7-10% पीछे (t −7..−10), उतने ही गिरे दूसरे share से भी ~5% पीछे, तीनों दौर; holdout (2024-07+) दिशा वही, छोटा → averaging मत करो (AVOID जानकारी).
(2) PLAYBOOK में यह छन्नी: +0.1-0.3%/साल (t 1.2-1.6), DD बराबर → अभी analysis में, paper नियम नहीं बदला.
(3) r386 crude ~20% गिरे तो Bank/Realty: Bank 40d +0.05%, Realty −0.5% → बेकार.
(4) 128 नए AI-नियम + 451 queue item देखे, 14 claim दर्ज; नए source 0. Robot ठीक (85 source, Quant India कभी-कभी 403).
काम का नया: कुछ नहीं.

### 23 Dec Budhvaar raat DEEP study (chupchaap; 2024-07 ke baad ka data sirf jahan likha)
(1) r387: hamara purana r089 'momentum 41%/saal' delisted-sahit data par sirf 20.1%/saal (top-500 ke barabar 13.3, Nifty 8.5), girawat −77% → purane ank me ~21 ank survivorship ki hawa thi. 2005-12 me koi fayda nahi → analysis.
(2) r387: momentum + 52-hafte-high ke paas (MOM+52wH) top-500 me 27.2%/saal (t 3.5, teeno daur +), baad ka data 12.4% vs 0.7%; rank 201-500 me sabse tez (holdout 20.1% vs 1.4%), bade 200 share me nahi chalta. 16 roop ek saath dekhe isliye holdout saaf nahi → analysis.
(3) r388: yahi 52w-high hissa PLAYBOOK me jodne se fayda nahi (−1.5 se +2.2 %/saal, t≤1) → बेकार, PLAYBOOK nahi badli.
(4) r389: 'dividend >3% wale bade share sirf mandi (Nifty<200DMA) me kharido' (r070) delisted-sahit + dividend sahit data 2017-23 par: mandi me 250 din farq sirf +0.5 ank (8 daur, t 0.2), 60 din −2.7 → बेकार. Purana +10 ank hawa tha.
(5) r390: purane 4 F&O test (gehra girav, Dhan breakout, saal-ant ke loser, 10-hafte low) sahi safai (asli crash shamil) se dobara: koi faisla nahi badla, fark 0.7 ank tak.
(6) r391: PLAYBOOK me sasta/achhi-kamai (quality-value) jodna — mila score ya alag aadhi kitaab — kamai 0 se +5%/saal (t≤1.2) par girawat −35 se −42..−58% → बेकार, PLAYBOOK nahi badli.
(7) Robot suraksha: CHAMPION-3 wali 'tareekh peeche' galti se bachne ka guard COMBO-MID, PLAYBOOK aur r318 paper script me bhi laga diya (purana data aaye to kitaab nahi chhooti).
(8) r392: sirf 'momentum + 52-hafte-high ke paas' wala score PLAYBOOK ki jagah: tax-kharch ke baad 2017-24 me 35-38%/saal vs 28-30% (8 me se 8 roop aage), par t 1.2-1.9 aur girawat −39..−47 vs −32..−35 → अभी analysis में; PLAYBOOK nahi badli. Sawal Tosif se: iski shadow paper line chalayein?
(9) r393: PLAYBOOK me 'pichhle 60 din me bahut kharab nateeja aaya ho to share mat lo' — farq lagbhag 0 (−0.6 se +1.0 %/saal) → बेकार; momentum wale share me kharab nateeja kam hi hota hai.
(10) r394: videshi fund (GQG jaisa) block deal me 2%+ beche to share pehle 5 din ~1% dabta hai, par 60 din me koi pakka waapsi nahi → kharid niyam बेकार. Promoter/PE/bade vyakti ki 1%+ bikri ke baad 120 din share ~4% peeche (t −3.3) par baad ke data me nahi dikha → analysis.
(11) r395: PLAYBOOK me insider/promoter ki badi bikri wale share hatana — har roop me thoda nuksaan (−0.1 se −1.2 %/saal) → बेकार. Sabak: tezi wale share me malik bechte hi hain; ek-ek ghatna ka nateeja kitaab par lagu nahi hota (teesri baar dikha).
(12) r396: Defence PSU (HAL, BEL, BDL, Mazagon...) budget ke din 22 me se 18 baar bazaar se neeche; budget close par kharidna FAIL — 2017 se 12 me 10 baar agle 5 din aur kamzor (−2.2%). 1 Feb 2027 ke liye jaankari: budget-din defence PSU ka dip mat kharido.
(13) r397: FPI ka IPO/QIP wala (primary) paisa bada hone se agle mahine chhote share kamzor nahi (farq −0.1) → बेकार. Par jis mahine FPI ne bazaar me net becha, agle mahine chhote share Nifty se ~3% peeche rahe (2018-24 t −2.8; baad ke 27 mahine me bhi −2.4) — baad me dhoondha roop, isliye abhi analysis.
(14) r398: us FPI-bikri sanket par PLAYBOOK ke small share bech kar Nifty me jaana — 5 se 10 %/saal NUKSAAN, girawat bhi gehri → बेकार; r397 wali baat sirf jaankari.
(15) r399 data-jaanch: PLAYBOOK ke share ka asli dividend ~0.9%/saal, hisaab me 1.2% maana tha → PLAYBOOK ka Nifty se fayda ~0.3 ank kam; koi faisla nahi badla.
(16) r400: hafte bhar ka Nifty option-bikri (±1σ) agar 200 point door suraksha (wing) ke saath ho: 2021-24 me +16 point/hafta (t 3.9), 2024-25 me +15 (t 1.5), har saal munafa; bina suraksha 2024-25 ghaata. 300 point wing (abhi paper me) kamzor. → काम का (paper umeedwar), sujhav: paper me wing 300→200. Saath me data ki galti pakdi: mahina-expiry wale hafton me HF option bhaav galat (credit 3-4 guna) — unhe hataya; purani WEEKLY_IC jaanch is filter se dobara karni hai.
(17) r401 (nayi IPO data, 963 IPO 2005-26, robot ne aaj laaya): 'bade IPO pehle saal 30-60% girte' galat — sirf 27% 30% se zyada gire, saal baad 62% issue price se upar. 'QIB 100 guna bhara to baad me bhi achha' ulta — 60 din me ~6% peeche. Listing par 50%+ uchhal wale baad me nahi girte. Teeno बेकार. Jo IPO listing ke din issue price se neeche band ho, agle 60 din ~10% peeche (baad me dekha, analysis).
(18) r402: upar wale HEDGE_IC ko 15 alag roop (short ki duri × suraksha ki duri) me jaancha — beech ke 9 me se 8 me pakka munafa (t≥2) aur 2024-25 me sab 9 me munafa → niyam tikta hai (plateau). Paper ke liye sujhav: 1σ short, 150-200 point wing, 3 guna credit par stop. Asli paisa abhi nahi.
(19) r403: IPO-LH paper ke purane signal me jo IPO listing ke din issue price se neeche band hue the, unki kamai lagbhag 0 (baaki +13% 120 din me); par 2024-26 me ulta → paper niyam nahi badla, sirf alag ginti.
(19b) r404: paper wala ek-din WEEKLY_IC bhi 9 roop me se 9 me munafa (2021-23 t≥1.7, 2024-25 sab +) → tikta hai, paper niyam theek.
**23 Dec raat DEEP ka saar (kal 21:11 report ke liye):** 18 jaanch (r387–r404). (a) काम का (paper): HEDGE_IC 1σ + 150-200 point wing — 2021-24 +16 pt/hafta (t 3.9), 2024-25 +15, plateau 8/9 (r400/r402); WEEKLY_IC plateau 9/9 (r404). Sujhav d06: paper HEDGE_IC wing 300→150-200. (b) Data galti pakdi: HF option data me mahina-expiry wale hafte galat contract (credit 3-5 guna) — hataya; WEEKLY_IC ka PASS bacha. (c) Survivorship: purana 'momentum 41%/saal' asli 20% (r387). (d) PLAYBOOK nahi badli — 52w-high, quality/value, kharab-nateeja, insider/promoter bikri, FPI-switch sab FAIL (r388, r391, r393, r395, r398); M52 roop zyada kamai-zyada jokhim (analysis, Tosif se sawal r392). (e) IPO data (963 IPO) aaya: 'bade IPO 30-60% girte', 'QIB 100x achha', 'listing 50%+ baad me girta' — teeno बेकार (r401). (f) Robot: 3 paper script me 'tareekh peeche' guard; kaggle robot me IPO download. (g) Baad me: r405 dono IC saath girawat ~₹21k/lot; r406 buyback record ke baad −1.7%/20d, r407 rights ke baad −4%/20d (dono analysis); auzaar ki galti — 'bacho' dawon me kharch ghat raha tha, theek kiya. Naye idea notebook research/r01b-idea-bank-extra (i424-i428).
(20) r406: buyback ki record date ke baad share agle 20 din ~1.7% bazaar se peeche (t −2.4), teeno daur me same disha, par pehle-likhi shart (−2%) poori nahi → analysis. Galti pakdi: hamara event-auzaar 'bacho' wale dawon me bhi 0.5% kharch ghata deta tha (nuksaan thoda zyada dikhta) — ab se aise dawe bina kharch.
(21) r407: rights issue ke ex-date ke baad share pehle mahine ~4% bazaar se peeche (t −4.3), 60 din me −2.7 (shart −3 nahi) → analysis; rights wale share me jaldi kharid na karo (jaankari).
(22) r490 (doosra deep session): KARUR jaisi 'insider cluster bikri' (5 din me 3+ promoter/director/KMP bechein): agle 20 din share sirf ~1 ank peeche (t −0.9), 5+ log par −2 (t −1.7), 60 din me fark gayab, baad ke data me nahi; sirf promoter-group cluster me 0; cluster-kharid bhi kuch nahi → बेकार. Insider bikri par chautha FAIL (r312/r394/r395 ke baad).
(23) r491 (doosra deep session): YouTube wala '15-min pehli candle me ₹20cr+ turnover, phir pullback candle ka high toote to kharid, 1:4 target' — 92 din ke 5-min data (sab share) par sirf 11% saudon me target, 72% SL, kharch baad −0.11%/sauda (t −3.6), dono aadhe ghaata → बेकार. '₹20cr turnover filter' se bhi koi fark nahi (5cr/2cr jaisa) → बेकार.
(24) r492 (doosra deep session): 5-min '50 EMA > 100 EMA aur 50-VWAP > 50 EMA ka dohra cross, SL 2% target 4%' — 30,736 sauda, target sirf 2% me, kharch baad −0.10%/sauda (t −7), dono aadhe ghaata → बेकार.
(25) r493 (doosra deep session): 5 aur intraday niyam (5% tezi ke baad Fib pullback kharid, top-loser Fib short, EMA9/15 + 3 candle kharid/short, downtrend me jhootha EMA breakout short) — sab kharch ke baad 0 ya ghaata (Fib wale +0.01-0.02%, t<1; EMA wale −0.08 se −0.18%, t −6..−10) → paanchon बेकार.
(26) r494 (doosra deep session): 5 aur intraday niyam (subah ka R-Volume breakout, pite share ka gap-up reversal, VWAP pullback kharid/short, bhaari laal pehli candle ke baad short-squeeze) — sab kharch ke baad ghaate me (−0.09 se −0.67%/sauda) → बेकार. Ab tak raat me 12 intraday niyam (r491-r494) ek bhi PASS nahi: 4.5 mahine ke 5-min data par is daur me intraday kharid khud ghaate me.
**Doosre deep session ka saar (r490-r494):** 13 niyam jaanche (1 insider cluster + 12 intraday YouTube niyam) — ek bhi PASS nahi, sab बेकार; paper/PLAYBOOK kuch nahi badla. Note: 23 Dec raat do deep session saath chale (number takraav se bachne ko r490+).

## 24 Dec 2026 20:41 research run (r496-r499)
(27) r496 CHAMPION-4 (champion-3 + 25% asli G-sec debt, 31% tax): DEV 11.7%/DD −15.8%/Sharpe 0.63 vs champion-3 14.1%/−21.3%/0.69 → FAIL; bure mahino me gold +2.6%, debt +1.0%. r497 FPI charam bikri din → Nifty 20d −1.5% (t −1.3) FAIL. r498 videshi bulk/block bikri ≥500cr → 60d −2.2% (t −1.5), holdout me gayab, FAIL. r499 kamzor rupee OMC par crude asar nahi badhata, FAIL. Paper: OPT_SELL naked nayi entry band (d06). Checklist #42. 24 Dec ke scheduled robot GitHub par 6-7 ghante der se (atka nahi).

## 24 Dec 2026 21:11 source run (r500-r501)
- Robot: collector 85 source, 347 naye, 1 fail (Quant India Substack). Office-PC local AI (qwen2.5:7b): 30 ghante me 135 video padhe, 20 (15%) ka jawab Chinese me (bekaar), 42 rule nikle, zyadatar generic/purane.
- r500: Nifty monthly Heikin-Ashi timing → बेकार (har daur kamai kam, placebo 48 pctile). Nifty >20DMA timing → tax baad DEV 9.1% vs buy-hold 14.3% → बेकार (sirf girawat kam).
- r501: Dhan 3-min EMA100 cross, 10 point target (2015-26 1-min) → kharch se pehle bhi ghaata, baad −7 pt/sauda → बेकार.
- Naya data-kami: G-ADD anti-dumping duty tareekhen (SRF jaisa claim). काम का: kuch nahi. PLAYBOOK/paper nahi badla.

## 25 Dec 2026 20:41 research run (r503-r504)
- r503 (i432) भारत FY-अंत tax-loss: 15 Mar तक साल के घाटे वाले 10% शेयर → 31 Mar से अप्रैल 10 दिन +2.47%/साल (t 2.84, 21 में 14 साल), placebo से +3.08 (t 3.67), holdout 2025/26 +2.1/+8.7 → UNCLEAR+ (PASS-उम्मीदवार), forward/2027-03-fy-taxloss + d06 next_ideas. r504 US-style January effect → FAIL (−0.77%).
- d06 paper बदलाव: HEDGE_IC wing 300→200 (r400/r402; 29 Dec entry से). Stop 2x वैसा ही.
- Bug: CHAMPION-3 में 24 Dec line नहीं थी (Yahoo batch ने NIFTYBEES 24 Dec row नहीं दी) → ETF अलग fetch, robot दोबारा चलाया, 24 Dec आ गया.
- Forward f-r192-adanipower: ✗ (ADANIPOWER 8→15 Dec Nifty से +3.05%).
- Chain copper-cables गहरा (copper record, aluminium war-premium ख़त्म); event_log 4 लाइन; d07 #43.

## 25 Dec 2026 21:11 source run (r505)
- Robot: collector 85 source, 102 naye, sirf Quant India (403) fail; AI padhai chalu (rules_ai me 24-25 Dec ke 525 naye niyam).
- 525 AI-niyam dekhe, 16 claim darj (RSI2/RSI5/3-down/OI buildup/VIX-IC pehle se jaanche; broker target chhode).
- r505 T1 NDTV 'share 5 saal se har December +' (per-stock mahina mausam): kharch baad +2..+3%/saal (t<1.4), DD -70% → बेकार. Neeche-10% (kamzor mausam) holdout me -12.5%/saal t-3 par DEV t-1.2 → i436 (post-hoc).
- r505 T2 BusinessLine 'saal-ant small/mid aage': 24 Dec → Jan 3ra din small-large +1.87% (t 4.4, 85% saal), par 2024/2025 dono − → अभी analysis में; forward/2026-12-24-yearend-small (5 Jan 2027).
- r505c Laguerre RSI=0 index 2-din → बेकार.
- काम का: kuch nahi; PLAYBOOK/paper nahi badla. Naye idea i435-i437 (notebook r01b).

## 26 Dec 2026 20:41 research run (r506-r508)
- r506 CHAMPION-3 + US rate-shock overlay (10Y 63d ≥+0.5 & DXY ऊपर → शेयर आधे cash/gold): dev 13.4%/−21.3/Sh 0.65 vs champion 14.1/−21.3/0.69 → FAIL; ऐसे महीनों के बाद Nifty +1.6% (आम +1.1, chance 0.67). Champion नहीं बदला; d07 #44.
- r507 (i391) Brent झटके के बाद पिटे tyre/paint 60d वापसी → बेकार (tyre chance 0.74, paint 0.39). Chain crude-tyres गहरा.
- r508 (i438) रिकॉर्ड-कमज़ोर रुपया + FPI ख़रीद → n4, बेकार.
- BUG: r318 paper 18 Dec से ख़रीद नहीं (25 Dec छुट्टी-शुक्रवार हफ़्ता हटता था) → scripts/r318_paper.py ठीक, robot दोबारा: 15 शेयर ख़रीदे (24 Dec close).
- Loss review 24 Dec: EQ_FOCUS MAHABANK −₹6,901; GAPFADE 2 SL (दिन +₹5,444). Event log +5, i429 N/A (champion में cash नहीं), i431 आंशिक.

## 26 Dec 2026 21:11 source run (r509)
- Robot: collector 85 source, 55 naye, sirf Quant India (403) fail; AI padhai chalu (rules_ai 26 Dec 307 niyam).
- 307 AI-niyam dekhe, 15 claim darj (~90 broker/level tips chhode; straddle/IC-200/pullback/ORB pehle se jaanche).
- r509 T1 CNBC 'falling knife' (10 lagaatar laal/lower-low + 3y high se 50%+ neeche → long mat lo): 20d excess ~0 se +1.6 (median −, t<1.7), holdout bhi ~0 → बेकार (chetavani ya kharid dono saabit nahi).
- r509 T2 overnight drift Nifty: 9:15 open par dev net 25%/yr, par 9:20 par 10.9% (BH 11.9%), holdout −1.0/−5.7% vs BH −0.5 → बेकार.
- r509 T3 Hull Suite 55 Nifty timing: dev 5.9% vs BH 8.7% (n35-89 sab kam), holdout −3.7 vs +2.5 → बेकार.
- Sources +2 (CXO Advisory, Newfound). काम का: kuch nahi; PLAYBOOK/paper nahi badla.

## 27 Dec 2026 20:41 research run (r510-r511)
- r510 CHAMPION-3 + ERP valuation tilt (100/PE−10Y ya DY−10Y ka percentile; sasta 40/40/20, mehnga 25/25/50): dev +0.7%/saal (t 1.5) par holdout −3.1%/saal → FAIL. Kaaran: NSE PE aadhar 2021 me badla → 2024-26 nakli 'sasta', gold ghataya jabki gold sabse aage. Champion nahi badla; d07 #45.
- r511 (i423 jugaad) IPO supply HOT (3m issue / 36m avg ≥2): dev Nifty 3m −1.8 vs baaki (chance 0.22), small−Nifty chance 0.30; holdout small−Nifty −8.7 (chance 0.00) → UNCLEAR, forward/2026-12-27-ipo-hot (31 Mar 2027). Aaj ratio 2.1 (HOT).
- Books: sab 24/25 Dec tak update (CHAMPION-3 ₹9,90,936; r318 15 share + 4 pending; mom 10 share; COMBO-MID/PLAYBOOK 31 Dec signal ka intezaar). Loss review: 24 Dec pehle hi; 28 Dec kal.
- Event log +6, chain capital-markets (IPO supply), naye idea i439-i441 (r01b ideas_more). d07 ab naye field checklist_more/changes_more (array bahut bade).
- Data: nse_hist + universe500 branch cloud me clone kiye (champion sim ke liye zaroori).

## 27 Dec 2026 21:11 source run (r512)
- Robot: collector 87 source, 108 naye, sirf Quant India (403) fail; AI padhai chalu (rules_ai 27 Dec 183 niyam).
- 183 AI-niyam dekhe, 14 claim darj (Double Seven/RSI2 jod/IBS/Stage-2/gold Christmas pehle se jaanche; ~40 level tips chhode).
- r512 T1 VIX stretch (VIX>=1.05×SMA10 + Nifty>200DMA): +0.05%/sauda t0.3, portfolio 5.0% vs B&H 10.7 → बेकार.
- r512 T2 sector 12m ulat (pichhde 3 sector kharid): +0.8pp t0.2, holdout −1.4 → बेकार.
- r512 T3 EOM pullback (25 ke baad 2 laal din): saade TOM se kamzor → बेकार. Dhyan: saada TOM holdout me −0.28%/sauda (dev +0.70 t3.1).
- काम का: kuch nahi; PLAYBOOK/paper nahi badla. Naya idea i442 risk parity ERC vs champion.

## 28 Dec 2026 20:41 research run (r514)
- r514 CHAMPION i442 risk parity (ERC 60/120/250, masik) vs CHAMPION-3 1/3 saalana: ERC120 dev 14.4% vs 14.1% (t 0.6), holdout 10.6 vs 12.0 → FAIL. r514b i443 hisson ka momentum: RANK −0.3%/yr, TREND (12m<0 → cash) −3.1%/yr t −2.7 → FAIL. Champion vazan nahi badle; d07 #46.
- Forward psubank-fdi 5d ✗ (MAHABANK −6.8%, SBIN −0.9% vs BankNifty −0.8%); 20d 18 Jan.
- BUG/ROBOT: 28 Dec champion_paper/playbook/ipo_lh schedule (12:43-13:23 UTC) chala hi nahi → 17:47 UTC haath se dispatch, teeno 28 Dec tak update (CHAMPION-3 ₹9,90,852).
- Loss review 28 Dec: ORB short −8,105; GAPFADE 4 SL −2,120 har ek, 1 jeet +4,480. 480 GAPFADE saude: Nifty-upar din bhi +₹122 ausat → koi badlaav nahi.
- World: FPI Dec (19 Dec tak) +30,683 cr (33% primary); 21-24 Dec FII −13,805 cr; PBoC 25va mahina; Poland 700t. Event log +4, chain fii-rotation gehri, idea i444/i445 (data_gaps G-PBOC, G-NSDLSEC).

## 28 Dec 2026 21:11 source run (r515)
- Robot: collector 87 source, 315 naye (202 rakhe), sirf Quant India (403) fail; AI padhai chalu (rules_ai 28 Dec 191 niyam).
- 191 AI-niyam dekhe, 14 claim darj (~90 level tips chhode; IC/straddle/ORB family pehle se jaanchi).
- r515 T1 Moneytalks 'Nifty P/B 4 par bahar, 2.5 par andar': 2013-26 sirf 1 exit (Jan 2021), wapas kabhi nahi → 10.0% vs B&H 13.3% → बेकार.
- r515 T2 CNBC '6 hafte tezi + ATH': 60d excess DEV +3.0 (t3.7) HOLD +4.0, par ATH-bina-streak +2.35/+2.36; portfolio 49% survivorship se phoola → अभी analysis में (i446).
- r515 T3 'Bank Nifty 10DMA dip kharid': +0.15%/5d = placebo, holdout −0.55% → बेकार.
- काम का: kuch nahi; champion/PLAYBOOK/paper nahi badla.

## 29 Dec 2026 20:41 research run (r516-r517)
- r516 CHAMPION v3: r322 index model + participant OI (FII long%, FII net 1d, client/pro) → Sharpe +0.05..+0.25 par net t<1 → FAIL. Akela FII-net-1d IC 0.063 (t3.3) par sauda sirf 2013-16 me kamaata, 2021-24 ghaata → edge khatam; d07 #47.
- r517 (i447) Santa window (Dec aakhri 5 + Jan pehle 2): Sensex excess +2.36% t4.4, Nifty +1.46 t2.6, par 2012-23 ~+1%, holdout 2024 +1.4 / 2025 0.0 → UNCLEAR, forward/2026-12-29-santa (4 Jan 2027).
- Books: sab robot samay par (champion_paper 12:52 Kuwait); loss review 29 Dec: 1 intraday sauda GAPBOUNCE +570, koi ghaata nahi. Forward due aaj: koi nahi.
- World: FPI Dec +31,958 cr (primary 46%), 2026 −1.06 lakh cr. Event log +5, chain fii-rotation gehri, idea i447-i450 (r01b-idea-bank-extra).

## 29 Dec 2026 21:11 source run (r518)
- Robot: collector 87 source, 325 naye (205 rakhe), sirf Quant India (403) fail; AI padhai chalu (rules_ai 29 Dec 255 niyam).
- 255 AI-niyam dekhe, 15 claim darj (~110 level tips chhode; RSI2/sweep/short-option family pehle se jaanchi).
- r518 T1 Trading Chanakya ETF momentum (1/3/6/12m rank, top2/top6 masik): 55 index 2016-26 TOP2 9.6% / TOP6 14.1% vs Nifty 13.6%, random se behtar nahi, HOLD −2.3/−0.7 vs +2.3 → बेकार.
- r518 T2 CNBC 'F&O inclusion ghoshna par kharid': shamil se pehle 22d excess +4.1% t5.1 (DEV), momentum-matched control ke baad +1.85% t2.5, HOLD −0.44%; shamil ke baad 60d HOLD −3.6% t−2 → अभी analysis में (asli ghoshna tareekh chahiye, G-FNOADD).
- r518 T3 'bank lagataar 7-10 din gire to kharid': 5/20d excess −0.4/−0.95% (t −1.8/−2.2), bounce nahi → बेकार.
- काम का: kuch nahi; champion/PLAYBOOK/paper nahi badla.

## 30 Dec 2026 20:41 research run (r521-r522)
- r521 CHAMPION: stock-hissa COMBO20 -> B52+SECTOR H13 (survfree, tax): dev 14.8% vs 14.3%, Sh 0.74 vs 0.73, +0.5%/saal t0.45, DD -20 vs -17 → FAIL (holdout 15.0 vs 10.1 par pehle dekha holdout). fail_why: breakout dar-mahino me haarta (jeet 32-37% vs 53%). r521b 200DMA switch: 2nd aadha t0.3, placebo 94pct → FAIL. Champion nahi badla; d07 #48.
- r522 (i449) FPI palta saal: dev Nifty 3m +11.1 (n4, p.023), holdout -3.0/+1.8; bade-mid/small 3m 6 me 5 baar negative → UNCLEAR, forward/2026-12-30-fpi-turnaround (26 Feb 2027).
- Forward brent-reversal (23 Dec se, 29 Dec tak): OMC +1.63 vs Nifty ✓, INDIGO -0.9 (6 Jan).
- Books: champion 29 Dec, ipo_lh 30 Dec theek; combo_mid + m52 cash (niyam se 31 Dec signal) — 1-2 Jan pehle saude jaanchne. Loss 29 Dec: ORB long SL −8,121 (ORB kul 78 saude, jeet 55%, +1.16 lakh) → badlaav nahi.
- World: Brent $85.03 (−4.9% 1 din, 2027 surplus dar; Iraq-OPEC RUMOUR), FII cash 29 Dec +4,731 cr, gold 2026 ~−18%. Event log +5, chain crude-users gehri, idea i453/i454 (r01b). Expert item: is run me nahi (samay champion par).

## 30 Dec 2026 21:11 source run (r523)
- Robot: collector 100 source, 349 naye (241 rakhe); fail 5: Quant India (403, purana) + aaj naye BS Opinion, IE Explained Economics, IMF blog, Google News Kuwait (ek din — agle run dekhna). AI padhai chalu (rules_ai 30 Dec 267 niyam).
- 267 AI-niyam dekhe, 15 claim darj (~150 level tips chhode; ORB/crude-bank/gold-loan/GSR/PCR/ETF-momentum family pehle se jaanchi).
- r523 T1 Zee 'expiry din, pichhla close day-high par → subah uchhal becho': Nifty 1-min DEV n23 short −0.10% (t −0.9), HOLD −0.10%, placebo pct 26 → बेकार.
- r523 T2 CodeTrading ADX regime switch: Nifty DEV 1.1%/yr vs B&H 8.7%, BankNifty 5.7 vs 10.7, HOLD manfi → बेकार.
- r523 T3 CNBC Awaaz 'garmi me refrigerant gas > AC makers': Mar-May +1.4%/m vs baaki +0.2 (t~1), 14/19 saal → अभी analysis में, forward Mar-May 2027.
- काम का: kuch nahi; champion/PLAYBOOK/paper nahi badla. Notebook research/r523 + d10.last_source_summary likha.

## 30 Dec 2026 Budhvaar raat DEEP study (r524+)
- r524 HISSA 1 (B52+SECTOR mare share ke sector label ke saath, dead_sector 1011 label): sector-pata signal 40%→81%. Dev PASS: H13 23.9% vs bazaar-gate 15.3% (+7.5/saal t2.7, shuffle pct 1.00); H26+SL15 +9.1 t3.7. Holdout: H13 −1.1% (purane L0 label par 13.0% tha = look-ahead), H26 +4.5 t1.1 → अभी analysis में. GALTI pakdi: r521 ka B52SEC holdout 15% aaj ki Nifty500 list se phoola tha. KYON: dar ke daur me haarta (Nifty<200DMA jeet 36% vs 53%).
- r525 HISSA 4 fundamentals battery (results_financials, filing ke agle din se, rank 1-200 / 201-500): growth screen (sales>15% profit>20%) dev −1.1/+1.4 → बेकार; GARP PEG<1 do bucket ulti disha → बेकार; loss→profit turnaround kam saude → बेकार; dilution avoid → बेकार; P/E>100 avoid sirf MID dev −15.7 t−3.2, holdout ulta → बेकार; ghaate wali company avoid −9.3/−7.3 (t ~−1.2) → अभी analysis में.
- r526 i446 ('6 hafte tezi + ATH' vs sirf ATH, survfree sab-NSE rank 1-600): 12-hafte farq DEV +0.62% (t0.9, non-overlap −0.2), HOLD +5.2 (t1.8) → बेकार; streak kuch nahi jodta. KYON: ATH-kharid IL&FS/notebandi jaise jhatke me sabse zyada girte.
- r527 i453 (Brent 1 saal >=+30% boom ke baad pehli 20d <=-10% girawat, 12 trigger 2008-26): crude-user tokri 60d +1.5% vs aam din +2.9 (shuffle 0.30) → बेकार; aviation +6.4% (n10, post-hoc) sirf jaankari.
- r528 i436 PLAYBOOK me B5 mausam-chhanni (5 saal isi mahine sabse kamzor 10% bahar): 2017-24 −0.72%/saal (t−0.95), 2007-24 −0.53 (t−1.2), Sharpe 0-1/4 → बेकार. KYON: turnover badha (5.9→6.7), kharch kha gaya.
- r529 i439 IPO supply HOT par PLAYBOOK mid/small cash: TH2.5 −2.6/−3.6%/saal, TH2.0 −6.8 (t−2.2)/−6.0 (t−2.4), Sharpe 0/4 → बेकार (ulta). KYON: garam IPO mahine hi momentum kitaab ke kamaai ke mahine. forward ipo-hot sirf jaankari.
- r530 i440 OFS-bhaari IPO mahine: agla 3m Nifty +5.9% vs +0.4 (dawa ka ulta, pct 0.99), small−Nifty +2.9 → बेकार; 2007-15 me OFS-bhaari mahina hi nahi (daur ka ghaalmel), 2016+ me OFS lahar = tezi ka daur.
- r531 (Tosif link jYqDEE5QL-w, Zerodha+Claude video): 'share 200 EMA ke neeche to bahar' PLAYBOOK par MILI −1.10%/saal (2017-24) / −0.77 (2007-24), DD bhi 3-4 ank bura → बेकार.
- r532 r503 FY tax-loss mazbooti (Mar 2027 paper se pehle): turnover>=5/10 cr +1.7/+1.8% (t2.4), lower-circuit hata +2.6, ±1% noise 5pct +2.43, kharch dugna +2.1 — sab theek; PAR har saal top-2 uchhal hatate hi +0.85 (t1.1) → nazuk, अभी analysis में; paper me poori tokri (~40 share) rakhni.
- r533 CHAMPION-3 me COMBO20 → B52+SECTOR (imaandar L1 label, H26+SL15): dev 14.4% vs 14.3% (t0.09) → FAIL; r521 ka holdout 15% → L1 par 12.9 (H26)/10.1 (H13) = look-ahead pakka. Champion nahi badla. KYON: Nifty<200DMA mahino me B −5.5%/saal.
- r534 i427 AVOID kharch-audit (r336 insider bikri cost 0): dir+KMP >=1cr 60d −1.58% t−2.7 (pehle −2.08 t−3.4), sirf 2020-24 me; promoter bikri ~0 → verdict wahi (analysis).
- काम का (deep run): kuch naya nahi; champion/PLAYBOOK/paper nahi badla. GALTI pakdi: r521/r318 B52SEC holdout aaj ki list1000 sector label se phoola (r524/r533). Tosif se sawal (TOSIF_LIST): r318 paper me H26+SL15 shadow line. Notebook research r524-r534 likhe.

## 30 Dec 2026 Budhvaar raat DEEP — doosra hissa (r535-r536, ~23:45 Kuwait)
- r535 i437 HEDGE_IC noise (HF WEEK 1-min, paper roop 1σ+wing200+stop): BASE DEV +14.0pt/hafta t3.5, HOLD +13.9 t1.4; kharch 8pt par t2.5 (breakeven ~18pt), strike ±100 jhatka 5pct +6.6, bootstrap P 0.001 → pehle-likhe niyam se 3/4 PASS. CHETAAVNI: 9:45 entry DEV aadha (t1.5), ek din baad entry +3.6 (t1.0) — kamaai ka bada hissa naye weekly ke khulte 9:20 bhaav se (fill artifact ho sakta) → अभी analysis में; paper jaari, asli paisa nahi.
- r536 AI-043445 IBBM mahina put sell (delta<=25, 10:00, weekly hedge 5%): naked DEV +103pt t5.4 par HOLD +12 t0.15; beta hata kar HOLD −14; jeet 90% par Oct 2024 −1,380 (10x credit, Iran + record FII bikri); hedge data me ~115pt/mahina (5% budget ban hi nahi sakta) → बेकार. Naked put paper band (24 Dec) sahi tha.
- काम का: kuch naya nahi; champion/PLAYBOOK/paper nahi badla. Notebook research r535-r536.
- r537 AI-6820D9/FC-5578B9 Nifty ATM straddle 3 DTE becho → 1 DTE kaato (HF WEEK): DEV naked +9.1pt t1.2, iron fly+stop +8.6 t1.5 (PASS nahi); HOLD +36 t2.6 par kamaai sirf Jan 2024–Aug 2025 shaant daur, Sep 2025+ Tuesday expiry −8 → बेकार.
- r538 HF WEEK par 3 'fixed premium' niyam: FC-EFDC71 9:17 ₹50 strangle (stop 25/50%) DEV ~0, HOLD −1 → बेकार; AI-288FD8 joshiQuant BTST sell DEV +5.2pt t2.9 par HOLD −3.9 → बेकार; AI-29C545 BTST buy DEV +11 t2.1, HOLD −2.6 → बेकार (2024-25 FII bikri/yen crash gap ulte).
- r539 option batch (HF): AI-BD057F straddle-VWAP becho DEV −2.2pt t−5 → बेकार; AI-4A1C15 mahina iron fly ±500 DEV −4 → बेकार; AI-8FDB58 9:20 straddle 45% SL + cost-to-cost DEV +3.1pt t2.7, HOLD +4.4 t1.6 par kharch 2x par 0 → अभी analysis में (asli kharch tay karega); AI-BA3B81 'ATM ± straddle' range me expiry 70% (jaankari); AI-CE8177 'VIX<15 par IC' ULTA — HEDGE_IC VIX 15-22 +28.8 t4.9 vs <15 −1.1 → बेकार, naya idea i458 (paper VIX seema 14/15).
- r540 FC-36FF66 'tang mahina → badi chaal': 1% range kabhi nahi (min 2.4%), tang ke baad agla mahina bhi shaant (HOLD 5.3 vs 7.6%) → बेकार.
- r541 intraday option batch (HF): FC-B1AACD ghante-ghante straddle DEV −14.6pt t−9 → बेकार; AI-D53726 expiry 13:30 IC 0.4/0.2δ → बेकार; FC-D2B8A7 0DTE IC → बेकार; AI-06ECBD expiry din 10:00 straddle 30% SL + re-entry DEV +5.0 t2.0, HOLD +9.8 t2.2 par kharch 2x par ~0 → अभी analysis में ('straddle + tang SL' parivaar r539 B3 ke saath; asli kharch naap baaki).
- r542 'straddle + tang SL' asli kharch: 1 lot par ~4.4-4.8pt/straddle (test me 3pt tha) → B3 DEV +1.6, C2 DEV +3.0 t1.2-1.6 → dono bharose layak nahi, paper nahi badla.
- r543 Nifty covered call (mahina, ~0.86% premium): DEV saalana 11.8% vs sirf Nifty 15.0% (Sharpe 1.35 vs 1.15), HOLD 4.1 vs 4.6 → '12%/saal extra' galat → बेकार; 1x2 call ratio DEV −45pt → बेकार.
- काम का (deep part 2, r535-r543): kuch naya nahi; champion/PLAYBOOK/paper nahi badla. ~20 option claim HF 1-min asli bhaav se jaanche (sab बेकार ya kharch jitni kamaai). HEDGE_IC: noise 3/4 theek par edge 9:20 entry par tika (r535) — paper forward hi asli jaanch. Naya idea i458 (HEDGE_IC VIX seema 14/15). Notebook research r535-r543.

## 31 Dec 2026 Guruvaar research run (r544-r545, ~20:45 Kuwait)
- r544 i458 HEDGE_IC VIX seema walk-forward (2022-25, 151 hafte): W kul +1899pt vs BASE +1945, HOLD 607 vs 739 → FAIL (paper VIX 11-22 waisa hi); Sharpe 1.72 vs 1.46, DD −224 vs −415 — aadha-size VIX<13-14 sirf analysis.
- r545 i441 yen carry jhatka (USDJPY 20d ≤−4%, 32 trigger 2004-25): Sensex 20d +0.77 vs aam +1.27 (pct 0.32) → बेकार; India−EEM 60d −1.57 (pct 0.023, BH ke baad nahi) sirf jaankari. d07 #49.
- Forward bhare: it-decouple ✓ (excess −0.03), sector-inflation ✓ (metal−cement −0.99pp), commodity-crash 1m ausat −0.3% (3m 26 Feb).
- Books: MOM 31 Dec rebalance → cash (niyam: EW basket 200DMA neeche) theek; CHAMPION-3/IPO/breadth/intra update ho rahe; COMBO-MID, M52, PLAYBOOK 1-6 Jan ke pehle saude ka intezaar; r318 Shanivaar. Chhoti shanka: MOM value 29 Dec = 24 Dec (96,023) — basi bhaav?
- Naye idea: i459 (Feb 2026 STT badhotri HEDGE_IC kharch me), i460 (beech-mahine catch-up rebalance). Chain crude-users: Hormuz → bhaada/beema kadi; data gap G-SHIPPING. Event log +5.
- काम का: kuch naya nahi; champion/PLAYBOOK/paper nahi badla.

## 31 Dec 2026 21:11 source run (r546-r547)
- Robot: collector 100 source, 373 naye (262 rakhe); lagataar fail feeds BS Opinion, IE Explained, IMF blog, Quant India → type off, 3 Google News vikalp jode (trial). PIB fail (dekhna). AI padhai chalu (rules_ai 31 Dec 234 niyam).
- 234 AI-niyam dekhe, 14 claim-pankti darj (~60 level tips chhode; VCP/Qullamaggie/death cross/ORB short/gold-DXY/BB option parivaar pehle se jaanche).
- r546 AI-190CA4 ET 'RSI Trending Up' (RSI 50 cross + >3% din): survfree rank1-500 n36.6k, 20d excess DEV −0.47% t−5.7, HOLD −0.28; portfolio CAGR 5.4 vs EW 12.9 → बेकार (ulta, short-term palat).
- r547 AI-75526B Nifty 15-min RSI bullish divergence: DEV n550 −0.038%/saude t−2.0 jeet 31%, HOLD −0.065 → बेकार.
- Data gap naya: G-ASM (ASM/LT-ASM suchi itihaas) for AI-8788C2; AI-F2B441 G-FNOADD par ruka.
- काम का: kuch nahi; champion/PLAYBOOK/paper nahi badla. Notebook research/r546-r547 + d10.last_source_summary.

## 2027-01-01 (Shukravaar) research run r549-r550
- r549 i459 HEDGE_IC asli kharch: STT 0.10->0.15 (Apr 2026) sirf +0.05pt/hafta; slippage 1pt/leg par DEV t1.7 HOLD t0.7 -> INFO, faisla nahi badla; d07 #50.
- r550 i23 EM rotation (India vs Taiwan/Korea 20d) palatna -> बेकार (DEV chance 0.23-0.86; 2024-26 rotation jaari).
- Books: COMBO-MID cron chhoota + PLAYBOOK/M52 bhaav se pehle chala -> haath se dispatch; teeno ne 1 Jan close par 30-30 saude ✓. MOM niyam se cash. mom report me 31 Dec 'rebalance' line nahi chhapi (chhota bug).
- Forward: fii-divergence NSDL par sakriya, naya budget-prerun; RBI-surprise f20 data kami se baaki. Naye idea i461, i462. Notebook research/r549-r550, d10.last_run_summary, d07 #50.

## 2027-01-01 21:11 source run (r551)
- Robot: collector 103 source, 334 naye (207 rakhe); RBI ke 4 feed lagataar fail (404/ParseError) → notifications/speeches/publications off, Google News site:rbi.org.in + SEBI circular vikalp jode (trial). AI padhai chalu (rules_ai 1 Jan 226 niyam).
- 226 AI-niyam dekhe, 12 claim-pankti darj (~45 level/khabar tips chhode; F&O-entry, sector-hafta, naked put/IC parivaar pehle se jaanche).
- r551 Quantified Strategies 4 index/VIX daave: AI-C50170 (15d low + 10d worst din + >200DMA) Nifty DEV +0.53% t2.3 pct94, BankNifty t2.6, HOLD + par 0.25% kharch t1.4, portfolio ~2% CAGR → अभी analysis में; AI-7BB092 (VIX 20d high+RSI5>65) sirf +200DMA t2.7 → analysis; AI-4EEBD1 (VIX BB) + AI-456E20 (VIX>20DMA) → बेकार. KYON FAIL: kamaai 2021-24 se; ghaate IL&FS/notebandi jaisi chalti giravat me.
- Data gap naye: G-AUTOSALES, G-ETFPREM, G-ENCUMB.
- काम का: kuch nahi; champion/PLAYBOOK/paper nahi badla. Notebook research/r551 + d10.last_source_summary.
