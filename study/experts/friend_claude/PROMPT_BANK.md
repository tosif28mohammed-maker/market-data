# PROMPT BANK — dost ke Claude ke liye taiyaar prompt (Tosif 26 Nov 2026)
Niyam (Tosif): prompt sirf tab dena jab Tosif maange ("prompt do"). Har prompt alag nayi chat, Web search ON. Jawab aaye -> study/experts/friend_claude/<date>_P<n>_<naam>.md me save, test, phir yahan status DONE.
Har run (research / source-study): jo kaam Claude usage bachaane ke liye bahar ho sakta hai (web research, kitab/PDF padhna, YouTube video jinka transcript nahi mila, company deep-dive) uska poora prompt yahan PENDING me jodo — saaf ROLE, GOAL, data, "think from all sides", OUTPUT FORMAT (CSV + tables), line limit, labels CONFIRMED/REPORTED/UNSURE, "no buy/sell advice". Ek prompt = ek topic (quality ke liye). YouTube: neeche 'YouTube pending' list update karte raho.

## STATUS
- 29 Nov: VIDEO PACKET AB ROBOT banata hai (scripts/friend_packet.py, workflow friend_packet.yml; roz 8 PM Kuwait + nayi transcript + Gemini run ke baad). Files: friend_claude/auto/Packet_*.txt, list LATEST.md, kaun video kis packet me: packed.csv. Jawab aaye -> auto/<packet>_answer.md save + auto/answers.csv me packet naam (LATEST se hat jaata hai). Claude haath se batch NA banaye.
- DONE 26 Nov: P1 tariff, P2 breakout, P3 afwah, P4 WCS30 kitab, P5 fundamental data, P6 social sources, P7 gold NRI, P9 holdings, P10 forecasting (files is folder me)
- PENDING (Tosif ko diye, jawab baaki): P8 events calendar Dec-Feb, P11 GCSL Gretex, P12 India research papers anomalies, P13 FII flow drivers, P14 2027 themes value chain, P15 Q3 results playbook — poora text ab file prompts_2026-11-26_P8_P11-P15.md (naam 26N-P8, 26N-P11..P15); 28 Nov 13:05 Tosif ko dobara file di.

- DIYE 28 Nov 12:50 (jawab baaki): naya set prompts_2026-11-28_P11-P18.md (Fed/jobs, afwah scorecard, Trump, war-oil, TA saboot, option buyers, bade niveshak, data sources) + video_transcripts_prompt.txt. DHYAN: 26 Nov wale P11-P15 (Gretex...) alag hain — jawab aaye to file naam me tareekh se pehchano.

- DONE 28 Nov 13:20 (jawab aaye, files 2026-11-28_*): 26N-P11 GCSL, 26N-P13 FII, 26N-P14 themes, 26N-P15 results, 28N-P16 option buyers. BAAKI: koi prompt nahi — 26N aur 28N sab DONE 28 Nov 17:15. Sirf video ke 9 naye batch baaki. (28N-P11 Fed, 28N-P13 Trump, 28N-P12 afwah, 28N-P14 tel DONE 28 Nov)
- Video: 7 purane batch (bina prompt) ke sirf saar -> video_summaries/*_old.md. Naye batch (prompt andar) se rules+CSV abhi baaki (sab 9).

- DIYE 17 Dec (Tosif ne maanga): zip Dost_Claude_17Dec.zip = P21d (8 Dec se baaki) + NAYA P31 (F&O se hate 139 share: sector + kya hua, r304 ke liye) + NAYA P32 (bonus/split ghoshna-tareekh 2015-26, r295/r296) + P26 (sirf Tickertape connector ho to) + 26 bundle (75 packet: 6 purane 10 Dec wale + 20 naye). P30 DONE 10 Dec.

## PENDING prompt saar (poora banane ke liye)
- P30 DONE 10 Dec (jawab data/events_friend/dividends_P30.csv). Purana note: dividend record/ex-date + ghoshna tareekh itihaas 2015-26 (PREEX r248 ka asli test) — poora text prompt_2026-12-10_P30_record_dates.md. Tosif ne kaha bhaari kaam dost-Claude ko de sakte.
- P8 EVENTS: 1 Dec 2026-28 Feb 2027 calendar (Fed 8-9 Dec + Jan, US CPI/PCE/jobs, USTR 301 India: comments 5 Jan, hearing 25 Jan; RBI MPC Dec/Feb, Budget ~1 Feb, GDP/CPI/IIP/GST/auto sales; expiry din, MSCI/FTSE rebalance, Nifty review, NSE chhuttiyan; Q3 results shuru; IPO/lock-in; OPEC+/BOJ/ECB; gold events). Har event type ka 2015-26 asar (Nifty din ka avg |move|, agle 5 din, % up, sector), 2-3 scenario+prob. OUTPUT CSV: date_ist,time_ist,event,country,type,importance,confirmed,scenarios_with_prob,past_day_abs_move,past_next5d,past_pct_up,sectors,source.
- P11 GCSL = Gretex Corporate Services (SME IPO merchant banker; NSE ~Sep 2025; ~Rs850): segments %, IPO count/rank, 6 quarter results (treasury vs fee), balance sheet, promoter/pledge/bulk deals, SEBI SME IPO niyam + koi SEBI order Gretex/promoter par, SME IPO cycle 2025-26, valuation vs peers, liquidity/ASM; 3 mahine scenario; weekly watch.
- P12 RESEARCH PAPERS: 25-40 India-tested anomalies (NSE/SEBI/RBI/IIM/ISB/SSRN): rule, period, result, t, after costs, baad me zinda?, data_needed, link; top-10 retest ranking; 'probably dead' list.
- P13 FII FLOWS: drivers (US yield, DXY, USDINR, Fed, US VIX, EPFR, MSCI, valuations, AI rotation, supply), leading indicators + lead time + free data, flows->Nifty history (record month, 5+ din bikri, FII bech DII khareed), SIP numbers, Nov 2026 snapshot + scenarios, daily 'FPI mausam' checklist.
- P14 2027 THEMES: 8-10 themes (defence, T&D, renewables/storage, data centre, railways, capital markets, EMS, CDMO, hospitals, housing, shipbuilding...), value chain layers, 2-4 NSE companies per layer (theme revenue %, order book/revenue, PE vs 5y, liquidity, flags), priced-in vs under-noticed, monthly lead signals, failed-theme lessons.
- P15 RESULTS SEASON Q3 FY27: India PEAD evidence, pre-result run-up, beat/miss, guidance, result-day gap continuation/fade, timing; result dates (heavyweights + holdings AJANTPHARM, GCSL, KARURVYSYA, MAHABANK, NAVINFLUOR, SANSERA, SHYAMMETL, WELCORP; HERO, MCX); 6-10 codeable rules; holders ke risk niyam (high PE >60x).

- DONE 8 Dec 16:30: P21c (POWERGRID tak, screener se), 16 packets. P26 FAIL (dost ke chat me Tickertape connector nahi tha) -> dobara, connector jod kar. Naya: P21d (POWERINDIA se).
- DIYE 7 Dec 10:25: zip Dost_sab_7Dec.zip = P21c + P26 (insider history) + 55 packets (12-03_10..12-07_05).
- DONE 3 Dec 17:10: P21b (EICHERMOT tak), P25 (deals 3,757 + insider 178) -> data/deals/. DIYE: P21c (ENRIN se).
- DONE 3 Dec 16:50: P21 (18 co. tak, BRITANNIA), P22, P23, P24 aaye. DIYE: P21b (BSE se aage), P25 (deals export).
- DIYE 3 Dec 16:45: 03Dec_P21 (Nifty100 fundamentals), P22 (8 holdings risk + KARUR kyon gira), P23 (6 strategy track record), P24 (NSE ki jagah legal data sources). Zip Dost_aur_4_prompt_3Dec.zip.
- DONE 3 Dec 16:40: 03Dec_P19 + P20 jawab aaye (files 2026-12-03_03Dec-P19/P20_*). Packets 12-03_03..09 sab DONE.
- DIYE 3 Dec 16:30: 03Dec_P19 (WCS30 PE/ROE itihaas), 03Dec_P20 (SME IPO cycle/GCSL) + packets 12-03_03..09 (zip Dost_baaki_sab_3Dec.zip). Pledge (29N-P2) aur Kuwait gold (29N-P3) pehle hi DONE.

## AGLE IDEAS (abhi Tosif ko nahi diye; jab maange tab poora prompt banao)
- WCS30 baaki tests ke liye itihaas ka PE/ROE data agar robot na la sake: dost-Claude se top-500 ke saalana PE/ROE table (sirf jahan source saaf).
- Promoter pledge/selling ka itihaas me asar (AJANTPHARM, WELCORP jaisi holdings ke liye): India studies + case list.
- SME IPO bazaar ka bubble/bust itihaas (GCSL ke liye).
- Kuwait me physical gold dealers ke asli buy-back spread (29-30 Nov gold faisle ke baad).

## YouTube pending (transcript/robot se nahi padha gaya) — robot study/experts/queue.csv se bharo
- (har run: queue.csv me status new + transcript_file khali + 7 din purana -> yahan video id, title, kyun zaroori)
