# Packet_2026-12-14_02 — Answer

15 filtered transcripts/pages + 31 Gemini notes + 1 unreadable binary (Video 11). Many items are news articles/regulatory notices, not videos; for those the 'video_id' column uses a short slug of the article. Gemini rules were checked and corrected where illogical (e.g., Videos 9, 29, 34, 36).

### Video 1: 116: Building entries without curvefitting | Better System Trader | _ispYi2y2tI
Useful: YES

**A. Key points**
1. Series context: Ep. 113 Kevin Davey 'monkey test' (compare entries/exits vs random); this episode: combining edges/filters.
2. Test each building block (bias) independently before combining — don't throw everything in at once; ~99 of 100 chart ideas fail rigorous testing.
3. Simple bias examples: close vs average close; which came first today – highest high or lowest low; where close is in the daily range; today's range vs last 3 daily ranges; 'last 3 closes down → only be a buyer' (and vice versa).
4. A commercial day-trading model = ~5 simple biases + a volume filter.

**B. Rules**
- **R1.1 Bias stack: test each simple bias alone (e.g., 3 down closes → long bias; close in bottom of range; range < last-3 ranges; close < N-day average close), keep only those with standalone edge, then combine + volume filter**  
  Type: intraday | Market: Index futures (Nifty/BankNifty) | Timeframe: daily bias, intraday execution  
  Entry: Long bias when last 3 closes down (others: thresholds not given) | Stop: number not given | Exit: number not given  
  Conditions: Each bias must work alone first; add volume filter (threshold not given) | Data needed: Daily OHLCV  
  Testable: yes | Claim: 5 simple biases + volume filter form a sellable system | Clarity: medium
- **R1.2 Monkey test: compare entry (and exit) rule against random entries with same holding/exit; keep only if clearly better**  
  Type: other | Market: Any | Timeframe: Any  
  Entry: N/A | Stop: N/A | Exit: N/A  
  Conditions: Many random runs | Data needed: Backtest engine  
  Testable: yes | Claim: Detects curve-fit entries | Clarity: high

**C. Forecasts to track**
- None given.

**D. Comment**
Good process advice with concrete bias ideas; exact thresholds missing. Pair with packet 1 robustness tests.

---

### Video 2: Effect of Dividend on Future & Options Prices | Apna Trader | ao-mbddv98g
Useful: YES

**A. Key points**
1. NSE F&O corporate-action rule (as per video, June 2023): dividend < 2% of previous close = 'ordinary' → no adjustment of futures/strikes; dividend ≥ 2% = 'extraordinary' → futures prices and option strike prices are reduced by the dividend amount on ex-date.
2. Reference price: if declared during market hours, previous day's close; if after market close, that day's close.
3. Example: HDFC 9 June 2023 ex-date, ₹48 dividend: futures (Jun/Jul/Aug) shown −2.45% pre-open (₹48 drop); his short 2100 CE strike changed to ~2052.
4. To get dividend you must hold shares the day before ex-date; on ex-date you can sell.
5. For ordinary (<2%) dividends, expect spot to fall ~dividend on ex-date and plan F&O trades accordingly.
6. Note: verify current NSE threshold — rules may have changed since 2023.

**B. Rules**
- **R2.1 Dividend F&O check: before ex-date, compute dividend/prev close; if ≥2% expect strike & futures adjustment by dividend (no P&L effect); if <2% no adjustment → options/futures price the drop in advance**  
  Type: options | Market: NSE stock F&O | Timeframe: event  
  Entry: Plan positions at dividend announcement | Stop: N/A | Exit: N/A  
  Conditions: Threshold 2% of reference close | Data needed: Corporate actions calendar, closes  
  Testable: yes | Claim: Many traders ignore it and get surprised | Clarity: high

**C. Forecasts to track**
- None given.

**D. Comment**
Correct and practical for Indian F&O. Weakness: the video's 'no change in price' for ordinary dividends is loose — futures already trade net of expected dividend. Re-check present NSE circular before relying on 2%.

---

### Video 3: iValue Infosolutions shares hit 20% upper circuit, gain 29% in a month | LiveMint markets (article) | ivalue-livemint
Useful: PARTLY

**A. Key points**
1. Gemini notes checked. 20% upper circuit with volume >150x one-week average; inverse head-and-shoulders breakout.
2. Analyst (Rajesh Bhosale): support = breakout zone + 200-DSMA ~₹245; near-term target ~₹300.
3. Q2 FY27: gross sales ₹731.6 cr (+14.1% QoQ), annuity business ₹437 cr (+47% QoQ), op. EBITDA ₹31.3 cr (+54.7% QoQ), PAT ₹23.4 cr (+48.7% QoQ), NWC 45 days. Mix: cybersecurity 51.5%, DC infra 16%, ILM 16.1%, ALM 16.4%.

**B. Rules**
- **R3.1 Generalised: buy on pattern breakout (inverse H&S) with extreme volume (≥~150x 1-week avg); stop just below breakout zone/200-DSMA; target measured move**  
  Type: swing | Market: India small caps | Timeframe: daily  
  Entry: Breakout day with volume ≥150x 1-wk avg (iValue example) | Stop: Below ₹245 (breakout zone & 200-DSMA) — Gemini wrote stop AT support; should be below it | Exit: ₹300  
  Conditions: Entry price not given → R:R unknown; 20% circuit day may be un-buyable | Data needed: Daily OHLCV  
  Testable: partly | Claim: number not given | Clarity: medium

**C. Forecasts to track**
- iValue: target ₹300, support ₹245 (Dec 2026).

**D. Comment**
Gemini rule is a single-stock tip; I rewrote it into a general volume-breakout rule. Missing entry price makes the risk-reward unknown.

---

### Video 4: Nifty ends flat on expiry day as investors await Fed decision | BusinessLine markets (article) | nifty-flat-expiry-bl
Useful: PARTLY

**A. Key points**
1. Gemini notes contradict themselves (say 'not useful' yet give rules). Judgement: PARTLY — one structural fact is useful.
2. SEBI revised settlement: expiring weekly derivative contracts settle at the VWAP of 3:00–3:30 PM (not the last traded price).
3. Nifty high 26,142.05, close 25,935.35 (flat); 26,000 is key. Bank Nifty needs to sustain above 64,800.
4. India VIX −4.17% to 14.43.
5. AMCA: Bharat Forge–Data Patterns–BEML consortium L1 in ₹15,000-cr programme → Data Patterns +10%.
6. Adani Power: 3.8% equity block → stock ~−5%. Crude near $90; weak USD supported INR.

**B. Rules**
- **R4.1 Expiry settlement awareness: settlement = VWAP of 15:00–15:30 on expiry day — evaluate expiry-day option/futures risk against that VWAP, not the closing tick**  
  Type: options | Market: NSE index/stock derivatives | Timeframe: expiry day  
  Entry: N/A (Gemini's 'settlement arb' idea is vague; no edge shown) | Stop: N/A | Exit: Settled at 15:00–15:30 VWAP  
  Conditions: number not given | Data needed: 1-min data 15:00–15:30  
  Testable: yes | Claim: number not given | Clarity: high
- **R4.2 Bank Nifty bullish only on sustained move above 64,800**  
  Type: intraday | Market: Bank Nifty | Timeframe: intraday/daily  
  Entry: Sustain above 64,800 (time not given) | Stop: number not given | Exit: number not given  
  Conditions: number not given | Data needed: Bank Nifty prices  
  Testable: partly | Claim: number not given | Clarity: low

**C. Forecasts to track**
- Nifty: 26,000 must hold for next leg; Bank Nifty: >64,800 for recovery (mid-Dec 2026).

**D. Comment**
VWAP settlement rule is the takeaway (affects pin/expiry trades). Index levels are one-day commentary.

---

### Video 5: RBI to conduct 14-day VRR auction on December 14, 2026 | RBI press releases (article) | rbi-vrr-64189
Useful: NO
Reason: Press release only: ₹50,000 cr 14-day VRR, 9:30–10:00 AM on 14 Dec 2026, reversal 28 Dec 2026 (signals liquidity injection). Data point, no rule.

---

### Video 6: RBI MPC Meeting LIVE: Hike decision today | LiveMint markets (article) | rbi-mpc-livemint
Useful: PARTLY

**A. Key points**
1. Gemini notes checked. 4 Dec 2026: repo +50 bps to 6.00%; MSF 6.25%; SDF 5.75%; stance 'calibrated tightening'.
2. Trigger: CPI Oct 2026 at 6.09% (above 6% upper band). FY27 GDP forecast raised to 7.5%.
3. Experts: front-loaded hike → extended pause or one more small hike in Feb 2027.
4. Pressure expected on rate-sensitives: real estate, autos, consumer durables, small NBFCs, MFIs; banks may gain from faster loan repricing; prefer short-duration bonds.
5. Gemini's rule mentions 10Y G-sec 7.25–7.50% — this number is NOT in its own point list (unsupported; treat as unverified).

**B. Rules**
- **R6.1 Event rule: after a large (≥50 bps) RBI hike, underweight rate-sensitive sectors (Realty, Auto, Consumer Durables, small NBFC/MFI) until policy pause**  
  Type: macro | Market: India sector indices | Timeframe: weeks–months  
  Entry: Trim on hike day | Stop: number not given | Exit: Re-enter when RBI signals pause  
  Conditions: Hike size ≥50 bps (single example) | Data needed: Sector index returns around policy dates  
  Testable: yes | Claim: Rate-sensitives underperform | Clarity: medium
- **R6.2 Bond duration rule: prefer short-duration debt during calibrated tightening; extend duration only when cut cycle starts**  
  Type: macro | Market: India debt funds/G-secs | Timeframe: months  
  Entry: Hold short duration | Stop: number not given | Exit: Switch at first cut  
  Conditions: number not given | Data needed: Yield curve, policy path  
  Testable: yes | Claim: number not given | Clarity: high

**C. Forecasts to track**
- RBI: pause or one more small hike in Feb 2027 (expert view, Dec 2026).

**D. Comment**
Reasonable but textbook macro. The 7.25–7.50% G-sec range in Gemini's rule is unsupported. Test sector reactions across past RBI hike cycles before using.

---

### Video 7: Minutes of the Board's discount rate meetings on October 19 and 28, 2026 | US Federal Reserve (article) | fed-discount-minutes
Useful: NO
Reason: Press-release shell only; no content.

---

### Video 8: How is a contract settled practically? | TradingQnA (article) | tradingqna-200014
Useful: NO
Reason: Gemini: no rules. Agree — discussion of settlement price vs LTP (see Video 4 for the actual VWAP settlement rule).

---

### Video 9: Sensex today: range-bound, Nifty holds 25,750 led by IT | BusinessLine markets (article) | bl-live-7dec
Useful: PARTLY

**A. Key points**
1. Gemini notes checked. IT-led gains (Tech Mahindra, HCL Tech, TCS, Infosys); second straight up day.
2. RBI 50 bps hike to 6.0% ('calibrated tightening').
3. Gold +~4% on the week despite firm USD (safe-haven + short covering).
4. Banks: RBI proposal allowing unsecured INR general-purpose bonds up to 25% of Tier-1 capital from 1 Apr 2027.
5. Levels: Nifty range 25,400–26,200; Bank Nifty 62,000–65,500. Stock calls: LICHSGFIN support 595, target 625; MAHABANK SL 96, targets 102/105.

**B. Rules**
- **R9.1 Range trade: buy near Nifty 25,400 / sell near 26,200; Bank Nifty 62,000 / 65,500**  
  Type: swing | Market: Nifty, Bank Nifty | Timeframe: days  
  Entry: Near support | Stop: Below support (buffer not given) | Exit: Near resistance  
  Conditions: Range valid only until a close outside | Data needed: Daily index  
  Testable: partly | Claim: number not given | Clarity: medium
- **R9.2 LICHSGFIN dip buy 595 → 625**  
  Type: swing | Market: LIC Housing Finance | Timeframe: days  
  Entry: ~595 | Stop: Gemini: 'below 595' = same as entry (illogical); use e.g. below recent swing low (number not given) | Exit: 625  
  Conditions: number not given | Data needed: Daily OHLC  
  Testable: partly | Claim: number not given | Clarity: low
- **R9.3 MAHABANK long, SL 96, targets 102/105**  
  Type: swing | Market: Bank of Maharashtra | Timeframe: days  
  Entry: CMP (not given) | Stop: 96 | Exit: 102 / 105  
  Conditions: number not given | Data needed: Daily OHLC  
  Testable: partly | Claim: number not given | Clarity: medium

**C. Forecasts to track**
- Nifty 25,400–26,200 range; Bank Nifty 62,000–65,500; LICHSGFIN → 625; MAHABANK → 102/105 (week of 7 Dec 2026).

**D. Comment**
Analyst levels; Gemini's LICHSGFIN stop is illogical (stop = entry). Only trackable as forecasts.

---

### Video 10: Stock market outlook today, 8 Dec: Sensex, Nifty prediction | LiveMint markets (article) | mint-outlook-8dec
Useful: PARTLY

**A. Key points**
1. Gemini notes checked. Nifty close 25,921.20 (+0.87%), Sensex 84,478.13 (+0.81%) on IT and larger-than-expected RBI hike.
2. Angel One: 1-minute, 0.1% box Point & Figure 'Triple Top Buy' on Nifty after crossing 25,800 = short-term reversal signal.
3. Choice: Sensex support 83,500–84,000, resistance 84,750–85,000; bullish above 84,000.
4. LKP: Nifty consolidating 25,500–26,000, base near 20-DMA, RSI > 60; sustained close above 26,000 negates daily negative RSI divergence.

**B. Rules**
- **R10.1 P&F Triple Top Buy (1-min, 0.1% box) on Nifty above resistance**  
  Type: intraday | Market: Nifty | Timeframe: 1-min P&F  
  Entry: Triple-top buy signal on 0.1% box/1-min P&F (reversal amount not given, usually 3-box) | Stop: Number not given (P&F: below last O column low) | Exit: number not given  
  Conditions: Above 25,800 | Data needed: 1-min Nifty  
  Testable: yes | Claim: Short-term trend reversal signal | Clarity: medium
- **R10.2 Nifty dip-buy near 25,500 or breakout on daily close > 26,000, with RSI(14) > 60 and price above 20-DMA**  
  Type: swing | Market: Nifty | Timeframe: daily  
  Entry: Near 25,500 or close > 26,000 | Stop: Below 25,500 | Exit: number not given  
  Conditions: RSI > 60, above 20-DMA | Data needed: Daily Nifty  
  Testable: yes | Claim: Close >26,000 negates bearish divergence | Clarity: medium

**C. Forecasts to track**
- Nifty 25,500–26,000 range; breakout above 26,000 next leg; Sensex bullish above 84,000 (8 Dec 2026).

**D. Comment**
The P&F rule is unusual and mechanical (testable on 1-min data); the rest is level commentary.

---

### Video 11: Measure for companies with high Promoter and non-Promoter 'Encumbrance' (SEBI SAST Reg 28(3)) | NSE circulars (article) | nse-surv77601
Useful: NO
Reason: Content is an unreadable binary ZIP/PDF — only the title is usable. Idea from title (needs the real circular): NSE surveillance measures apply to stocks with high promoter + non-promoter encumbrance — a red-flag screen worth reading in the original circular.

---

### Video 12: Stock market outlook: US Fed meeting to FII flows - 5 factors | LiveMint markets (article) | mint-5factors
Useful: PARTLY

**A. Key points**
1. Gemini notes checked. Week: Sensex +0.55% to 83,796.94, Nifty +0.36% to 25,698.90.
2. RBI +50 bps to 6%. Policy day: volatile first hour, strength after 1 hour, narrow range in second half (one observation).
3. FIIs turned net sellers Thu 3 Dec, ending >1-month buying streak; week still net +~₹6,600 cr (95% on Monday).
4. FOMC 8–9 Dec; decision 9 Dec 2 PM ET (10 Dec 12:30 AM IST).
5. Gold −$79.26 (−2.12%) to $3,654.30 (₹1,25,500/10g); silver ~−5% to $43.79 (₹1,66,500/kg); Brent $91.63, WTI $83.15; INR 93.03/USD.

**B. Rules**
- **R12.1 RBI policy-day first-hour breakout: after policy announcement, mark first-hour range; go long above its high (short below low), stop other side, exit at close**  
  Type: intraday | Market: Nifty | Timeframe: intraday  
  Entry: Break of post-announcement 1-hour high | Stop: 1-hour low | Exit: Close  
  Conditions: Gemini built this from ONE day's description — must be tested across all MPC days | Data needed: Intraday Nifty on MPC dates  
  Testable: yes | Claim: number not given | Clarity: medium
- **R12.2 FII streak-break filter: first net-sell day after >1-month (≈20+ sessions) FII buying streak → tighten stops / reduce new longs**  
  Type: macro | Market: Nifty | Timeframe: days–weeks  
  Entry: N/A | Stop: number not given | Exit: number not given  
  Conditions: Streak > ~20 sessions | Data needed: Daily FII cash flows  
  Testable: yes | Claim: Consolidation follows | Clarity: low

**C. Forecasts to track**
- Fed decision 9 Dec 2026 (hike expected) — outcome in Videos 21/27: +25 bps to 4.00–4.25%.

**D. Comment**
Both rules are hypotheses generated from a single week — fine to test (MPC-day event study; FII streak study) but no evidence yet.

---

### Video 13: Asian stocks mixed as Nvidia inquiry widens; Nikkei gains 1.6% | Business Standard markets (article) | bs-asian-stocks
Useful: NO
Reason: Gemini: no rules. Agree — news wrap (Nikkei +1.6%, Kospi +3.1%, Brent ~$95.10, USD/JPY 160.94, Thermax +11%, Crompton −8% on CFO exit).

---

### Video 14: Meesho block deal: SoftBank arm SVF Meerkat to sell 1.2% stake for ₹1,406 crore | CNBC-TV18 market (article) | meesho-block-1406
Useful: PARTLY

**A. Key points**
1. Gemini notes checked. Block: 1.2% for ₹1,406 cr, floor ₹255.60 (3% discount), 30-day seller lock-up. (URL says 5.2%; next article says ₹1,881.6 cr, 7.3 cr shares at ₹256.6 — sizes inconsistent between reports.)
2. MSCI Global Standard inclusion → est. ~$307M inflows.
3. Q2: NMV +23% to ₹12,911 cr; net loss −68% to ₹132 cr; FCF +₹345 cr; cash ₹7,048 cr; users +21% to 284 mn; orders +17% to 819 mn; festive NMV +33%.
4. Other: raw-sugar duty-free import extended 4 months; Rubicon Research US FDA clearance for Pithampur (ramp-up 2027); NTPC Green 6.3 MW wind COD.

**B. Rules**
- **R14.1 Index-inclusion event: buy on MSCI Standard inclusion announcement, exit around effective date**  
  Type: swing | Market: India stocks | Timeframe: days–weeks  
  Entry: On announcement | Stop: number not given | Exit: Exit at/before effective date (not given)  
  Conditions: Estimated passive inflow vs ADV | Data needed: MSCI announcement dates, prices  
  Testable: yes | Claim: ~$307M inflow (Meesho) | Clarity: medium
- **R14.2 Block-deal overhang: avoid fresh buying during a large holder's discounted block; reassess after 30-day lock-up**  
  Type: swing | Market: India stocks | Timeframe: 30 days  
  Entry: Avoid entry during block window | Stop: N/A | Exit: Reassess after lock-up  
  Conditions: Discount ~3% | Data needed: Block deal data  
  Testable: yes | Claim: number not given | Clarity: medium
- **R14.3 News-event longs (Gemini): raw-sugar duty-free import extension → sugar stocks; USFDA facility clearance → pharma stock**  
  Type: swing | Market: India sugar / pharma | Timeframe: days  
  Entry: On notification | Stop: number not given | Exit: number not given  
  Conditions: Single examples — logic for sugar is unclear (cheaper raw-sugar imports help refiners, not necessarily all mills) | Data needed: Event dates, prices  
  Testable: partly | Claim: number not given | Clarity: low

**C. Forecasts to track**
- Rubicon Research commercial ramp-up at Pithampur by 2027.

**D. Comment**
MSCI-inclusion and lock-up rules are testable event studies. The sugar rule's logic is weak; the FDA rule is generic.

---

### Video 15: Softbank unit likely seller in Meesho's ₹1,881 crore block deal | CNBC-TV18 market (article) | meesho-block-1881
Useful: PARTLY

**A. Key points**
1. Gemini notes checked. Block ₹1,881.6 cr: 7.3 cr shares × ₹256.6 (≈₹1,873 cr — consistent); 30-day lock-up for seller.
2. Duplicates Video 14 items (sugar duty extension, Rubicon FDA). Nifty 26,000 in focus.

**B. Rules**
- **R15.1 Same as Video 14 block-deal overhang rule (30-day lock-up tracking)**  
  Type: swing | Market: India stocks | Timeframe: 30 days  
  Entry: N/A | Stop: N/A | Exit: N/A  
  Conditions: number not given | Data needed: Block deal data  
  Testable: partly | Claim: number not given | Clarity: low

**C. Forecasts to track**
- None given.

**D. Comment**
Duplicate story; only confirms deal details (size differs from Video 14's report).

---

### Video 16: Defence stocks to buy: Nomura picks HAL, BEL and GE Vernova T&D | LiveMint markets (article) | nomura-defence
Useful: PARTLY

**A. Key points**
1. Gemini notes checked. HAL: TP ₹6,588 vs CMP ₹5,500.40 (+19.8%); trigger first LCA Mk-1A tranche delivery early 2027; EPS CAGR 19% FY26–29.
2. BEL: TP ₹520 vs CMP ₹409 (+27%); order book to double to ₹1.36 trn FY26–29; EPS CAGR ~17%.
3. GE Vernova T&D India: TP ₹6,090 vs CMP ₹4,256 (+43%); earnings CAGR 30% FY26–29 (transmission + exports).
4. Macro: central capex +14.3% FY27E, +8–10% FY28E; defence allocation +10% to ₹8.3 trn FY27; defence capex +18% to ₹2.6 trn.

**B. Rules**
- **R16.1 Broker-target tracking: record Nomura TPs and check hit within 12 months**  
  Type: investing | Market: HAL, BEL, GE Vernova T&D | Timeframe: 12 months  
  Entry: CMP at report (5,500 / 409 / 4,256) | Stop: number not given | Exit: TP 6,588 / 520 / 6,090  
  Conditions: number not given | Data needed: Prices  
  Testable: yes | Claim: +20% / +27% / +43% | Clarity: high

**C. Forecasts to track**
- HAL ₹6,588, BEL ₹520, GE Vernova T&D ₹6,090 (Nomura, Dec 2026, ~12-month horizon assumed); LCA Mk-1A first tranche early 2027; BEL OB ₹1.36 trn by FY29.

**D. Comment**
Forecasts, not rules. Useful mainly as a scoreboard for broker accuracy.

---

### Video 17: UAPA Section 51A: UNSC sanctions list — amendment of 3 entries | RBI notifications (article) | rbi-uapa-13748
Useful: NO
Reason: Sanctions-list notice; no market content.

---

### Video 18: MTAR Technologies up 33% in 5 days — Bloom Energy / SpaceX link | LiveMint markets (article) | mtar-livemint
Useful: PARTLY

**A. Key points**
1. Gemini notes checked. Bloom Energy = 55–65% of MTAR revenue (concentration risk); MTAR sole supplier of hot boxes/electrolyser units.
2. Report: SpaceX to use Bloom fuel cells for a proposed $24 bn AI data centre (Starbase) → order hopes.
3. Order book > ₹5,000 cr; management targets 80% revenue growth FY27; 6x fuel-cell capacity.
4. Technicals: crossed 20-DSMA ₹5,865, 50-DSMA ₹6,689.90, 200-DSMA ₹6,118.70 in one move; ~₹6,999; resistance ₹7,200–7,300; close > ₹7,300 → ₹7,700–8,100; supports 50-DSMA, cluster ₹5,865–6,120, floor ₹5,200–5,350.

**B. Rules**
- **R18.1 Breakout continuation: daily close > ₹7,300 → target ₹7,700–8,100**  
  Type: swing | Market: MTAR Technologies | Timeframe: daily  
  Entry: Close > 7,300 | Stop: 50-DSMA ~6,690 (−8.4% from entry) | Exit: 7,700–8,100 (+5.5% to +11%)  
  Conditions: R:R only ~0.7–1.3 — weak; tighter stop needed | Data needed: Daily OHLC  
  Testable: yes | Claim: number not given | Clarity: medium

**C. Forecasts to track**
- MTAR: 80% revenue growth FY27 (guidance); ₹7,700–8,100 if close > ₹7,300 (Dec 2026).

**D. Comment**
Gemini rule has poor risk-reward (stop far below entry relative to target). Customer concentration (55–65% Bloom) is the key fundamental risk.

---

### Video 19: Marvell stock falls after earnings: 6 key things | ET Markets (article) | marvell-et
Useful: PARTLY

**A. Key points**
1. Gemini notes checked. Q3 FY27 revenue $3.16 bn (+52% YoY); adj. EPS $1.11; data centre $2.65 bn (+75%, 84% of revenue).
2. Beat was tiny: $3.155 bn vs guidance midpoint $3.15 bn (+$5.2 mn) → stock −~4% after hours.
3. Non-GAAP GM 58.4% vs 59.7% (−1.3 pp).
4. All-stock Lumentum acquisition, implied EV $115 bn → dilution/integration worries.
5. Q4 guide: revenue $3.9 bn ±5%, adj. EPS $1.47 ±$0.09, GM 59–60%, data centre to more than double YoY.

**B. Rules**
- **R19.1 Post-earnings fade: high-expectation growth stock beats guidance midpoint by tiny margin (Gemini: <$10 mn; better: < ~0.5% of revenue) with falling gross margin → avoid/fade next day**  
  Type: swing | Market: US / India growth stocks | Timeframe: 1–5 days  
  Entry: Short/avoid at next open | Stop: Above post-results high (number not given) | Exit: number not given  
  Conditions: Single example; test across earnings history | Data needed: Earnings vs guidance, GM trend, prices  
  Testable: yes | Claim: number not given | Clarity: low
- **R19.2 Avoid acquirer on mega all-stock deal announcement (EV > $100 bn)**  
  Type: investing | Market: Stocks | Timeframe: weeks  
  Entry: Trim on announcement | Stop: number not given | Exit: number not given  
  Conditions: One example | Data needed: M&A announcements  
  Testable: partly | Claim: number not given | Clarity: low

**C. Forecasts to track**
- Marvell Q4 FY27: revenue $3.9 bn ±5%, EPS $1.47 ±0.09, GM 59–60%.

**D. Comment**
Gemini's absolute '$10 mn' threshold is overfit to one case; express surprise as % of revenue. Both rules need event-study evidence.

---

### Video 20: PC Jeweller rises 77% in 6 months | LiveMint markets (article) | pcjeweller-mint
Useful: PARTLY

**A. Key points**
1. Gemini notes checked. Q2 FY27 PAT +58% to ₹330.66 cr; revenue +28% to ₹1,054.47 cr.
2. Full settlement of ~₹3,000 cr debt with all 14 consortium banks (Sept); up to 100 large-format franchise showrooms in 12–18 months; new lightweight/lab-grown brands.
3. MCX Gold: resistance ₹1,31,300–1,32,000 then ₹1,35,000–1,36,000; support ₹1,27,300–1,28,000 then ₹1,23,000–1,24,000.
4. PC Jeweller technicals: support ₹13.80 (20-week EMA + 50% Fib); reclaimed 38.2% Fib ₹15.31; resistance ₹17.15 (23.6% Fib); target ~₹20 (prior peak); momentum trigger above ₹16.40.
5. Risks: equity dilution from debt repayment, gold volatility, low tax component in profits.

**B. Rules**
- **R20.1 MCX Gold breakout/breakdown: long on sustained move > ₹1,32,000 → ₹1,35,000–1,36,000; short on break < ₹1,27,300 → ₹1,23,000–1,24,000**  
  Type: futures | Market: MCX Gold | Timeframe: daily  
  Entry: Above 1,32,000 / below 1,27,300 | Stop: number not given | Exit: 1,35,000–1,36,000 / 1,23,000–1,24,000  
  Conditions: number not given | Data needed: MCX gold daily  
  Testable: yes | Claim: number not given | Clarity: medium
- **R20.2 PC Jeweller: hold above ₹13.80 (weekly close basis), add above ₹16.40/17.15, target ₹20**  
  Type: swing | Market: PC Jeweller | Timeframe: weekly  
  Entry: Above 16.40 or 17.15 | Stop: Weekly close < 13.80 | Exit: 17.15 / 20  
  Conditions: number not given | Data needed: Weekly OHLC  
  Testable: yes | Claim: number not given | Clarity: medium
- **R20.3 Turnaround screen: full bank-debt settlement + strong YoY profit growth + asset-light expansion → accumulate**  
  Type: investing | Market: India turnarounds | Timeframe: multi-year  
  Entry: After settlement announcement | Stop: number not given | Exit: number not given  
  Conditions: Watch dilution and tax-light profits | Data needed: Debt, P&L, equity count  
  Testable: partly | Claim: number not given | Clarity: low

**C. Forecasts to track**
- MCX Gold ₹1,35,000–1,36,000 above ₹1,32,000; PC Jeweller ₹20 (Dec 2026).

**D. Comment**
Mostly levels. Turnaround idea is sensible but profits boosted by low tax and dilution should be adjusted.

---

### Video 21: Asia markets stage relief rally after US Fed rate hike | LiveMint markets (article) | mint-asia-relief
Useful: NO
Reason: Gemini: no rules. Agree — Fed +25 bps to 4.00–4.25%, Kospi +3.5%, US 10Y 4.961%, DXY 104.70, Brent $89.83 (news only).

---

### Video 22: UAPA Section 51A: UNSC sanctions list — removal of 3 entries | RBI notifications (article) | rbi-uapa-13747
Useful: NO
Reason: Sanctions-list notice; no market content.

---

### Video 23: Kolte-Patil shares jump 11% on high volumes | LiveMint markets (article) | koltepatil-mint
Useful: PARTLY

**A. Key points**
1. Gemini notes checked. +11.4%; >30 lakh shares by 10 AM = 23x 1-week and 32x 2-week average volume.
2. Monthly-chart breakout (Anand Rathi); resistance ₹555 (prior supply); RSI bullish on all timeframes; strategy: buy on dips.
3. Fundamentals: record Sept-quarter sales ₹1,019 cr (+52% YoY); launch Vyana ₹616 cr; realisation ₹7,829/sq ft; Blackstone 40% stake; FII holding rising.

**B. Rules**
- **R23.1 Early-session volume shock + monthly breakout → buy dips; confirm on close above resistance (₹555)**  
  Type: swing | Market: India mid/small caps | Timeframe: daily/monthly  
  Entry: Volume by 10 AM ≥ ~20x 1-week average; buy on dip (dip level not given) | Stop: number not given | Exit: ₹555 resistance or trend reversal  
  Conditions: Monthly breakout | Data needed: Intraday volume, monthly OHLC  
  Testable: partly | Claim: number not given | Clarity: medium

**C. Forecasts to track**
- None given.

**D. Comment**
Gemini summary accurate. No dip level or stop given; the '≥20x volume by 10 AM' trigger is a testable scanner rule.

---

### Video 24: Hyundai Motor India back at IPO price; Morgan Stanley sees 25% upside | CNBC-TV18 market (article) | hyundai-ms
Useful: PARTLY

**A. Key points**
1. Gemini notes checked. Stock ~IPO price ₹1,960; Morgan Stanley Overweight, ~25% upside (Gemini target ₹2,438 ≈ +24.4%, consistent).
2. Valuation: ~10% P/E discount to Maruti on FY28E. Triggers: FY28 volume growth ~13%; launches (Bayon CNG, e-SUV, Creta upgrade); West Asia export rebound; margin tailwind from easing commodities.

**B. Rules**
- **R24.1 IPO-price anchor + peer discount: buy quality large-cap back at/below IPO price when it trades at ≥10% P/E discount to sector leader and product cycle improving**  
  Type: investing | Market: India large caps | Timeframe: 12 months  
  Entry: ≤ ₹1,960 (IPO price) | Stop: number not given | Exit: ₹2,438  
  Conditions: P/E discount vs Maruti FY28 ~10% | Data needed: IPO price, forward P/E  
  Testable: partly | Claim: +25% | Clarity: medium

**C. Forecasts to track**
- Hyundai Motor India ₹2,438 (Morgan Stanley, Dec 2026); FY28 volume growth 13%.

**D. Comment**
Single broker call; IPO-price anchoring has no proven edge by itself.

---

### Video 25: Nifty 50 to hit 29,000? Macquarie | LiveMint markets (article) | macquarie-29000
Useful: PARTLY

**A. Key points**
1. Gemini notes checked. Nifty target 29,000 = 20x FY28E P/E (implies FY28 Nifty EPS ≈ 1,450).
2. Financials = 37% of Nifty; expected 20% EPS growth FY27.
3. Overweight: large banks, capital-market firms, autos, power, industrials, consumer discretionary.
4. FII inflows = main re-rating catalyst; domestic flows = downside support. India MSCI EM weight ~14% vs 20% peak.
5. Supports: falling crude, INR appreciation, strong GDP, shallow hike cycle.

**B. Rules**
- **R25.1 Sector tilt per Macquarie: overweight large banks, capital-market firms, autos, power, industrials, consumer discretionary**  
  Type: investing | Market: India sectors | Timeframe: 12 months  
  Entry: Accumulate | Stop: number not given | Exit: number not given  
  Conditions: number not given | Data needed: Sector indices  
  Testable: partly | Claim: number not given | Clarity: low
- **R25.2 MSCI EM weight gauge: India weight rising from ~14% toward 20% = FII tailwind (note: weight is partly a result of outperformance — circular as a timing signal)**  
  Type: macro | Market: Nifty | Timeframe: months  
  Entry: Increase equity when weight trend rising (threshold not given) | Stop: number not given | Exit: Reduce if weight falls  
  Conditions: number not given | Data needed: MSCI EM country weights  
  Testable: partly | Claim: number not given | Clarity: low

**C. Forecasts to track**
- Nifty 29,000 (Macquarie, based on 20x FY28E; horizon ~Dec 2027 assumed).

**D. Comment**
Target is a forecast; Gemini's MSCI-weight rule is circular (weight rises because India outperforms). Track target.

---

### Video 26: US Market Crash: $1.5 trillion S&P 500 wipeout, Dow −1,500 | CNBC-TV18 market (article) | us-crash-cnbc
Useful: PARTLY

**A. Key points**
1. Gemini notes checked. Dow −1,500+; S&P −2.9% ($1.5 trn; −$6 trn from Oct peak, half from Nvidia); Nasdaq −3%; NDX −3.2%; VIX > 26.
2. KBW Bank Index −3%, −21% from mid-Aug peak → bear market for US financials.
3. Chips −4% to −9% (Nvidia, AMD, Micron, Intel, SK Hynix, Sandisk); big tech −2.5% to −4%; Broadcom +2% on strong results.
4. Cause: Fed +25 bps with hawkish guidance, then Nov CPI headline −0.1% MoM / 3.7% YoY, core +0.2% MoM / 2.9% YoY; Jan hike probability 81% (FedWatch).
5. Cross-asset: US 10Y down to 4.91%; DXY ~106 (20-month high); gold −$100+ from post-policy highs; silver < $45; Bitcoin −7% below $47,000.
6. AI financing stress: Nscale paused West Virginia data-centre build ($45 bn multi-year deal) amid cash crunch; CoreWeave −7%, Nebius −10%.

**B. Rules**
- **R26.1 Bear-market filter for a sector: if sector index ≥20% below its peak, no fresh longs until close above 50-DMA base**  
  Type: positional | Market: Sector indices (e.g., Bank Nifty) | Timeframe: daily  
  Entry: Re-enter on decisive close above 50-DMA | Stop: Above recent swing high (for shorts) | Exit: 50-DMA base breakout  
  Conditions: Drawdown ≥20% from peak | Data needed: Daily sector index  
  Testable: yes | Claim: number not given | Clarity: medium
- **R26.2 Relative-strength-on-crash-day: stock closing ≥+2% on a day its sector falls 3–4% after strong earnings → long, stop = that day's low, target +5–8%**  
  Type: swing | Market: Stocks | Timeframe: days  
  Entry: Next day after green close vs sector −3%+ | Stop: Reaction-day low | Exit: +5–8%  
  Conditions: number not given | Data needed: Daily OHLC, sector index, earnings dates  
  Testable: yes | Claim: number not given | Clarity: medium
- **R26.3 Risk-off cluster (DXY > 106 at 20-month high + VIX > 26 + hike probability > 80%): avoid simultaneous longs in equities, metals, crypto**  
  Type: macro | Market: Multi-asset | Timeframe: days–weeks  
  Entry: N/A | Stop: N/A | Exit: Resume when DXY retreats and VIX cools (levels not given)  
  Conditions: Thresholds fitted to one day — overfit risk | Data needed: DXY, VIX, FedWatch  
  Testable: partly | Claim: number not given | Clarity: low
- **R26.4 AI-capex financing stress → cut semiconductor longs**  
  Type: macro | Market: Global semis | Timeframe: weeks  
  Entry: On news of data-centre pauses | Stop: Semis above prior week high | Exit: number not given  
  Conditions: Narrative, single event | Data needed: News, prices  
  Testable: no | Claim: number not given | Clarity: low

**C. Forecasts to track**
- CME FedWatch: 81% probability of another 25 bps US hike in Jan 2027 (as of mid-Dec 2026).

**D. Comment**
Gemini built four rules from one crash day; the 20%-drawdown sector filter and RS-on-crash-day rule are generic and testable; the DXY/VIX thresholds are overfit.

---

### Video 27: US Fed Meeting LIVE: final interest-rate decision of 2026 | CNBC-TV18 market (article) | fed-live-cnbc
Useful: PARTLY

**A. Key points**
1. Gemini notes checked. FOMC +25 bps to 4.00–4.25% (second hike of 2026); signals ≥2 more hikes in 2027 (→ ~4.6%).
2. Chair Kevin Warsh: housing weak; need tighter financial conditions.
3. Oct PCE +3.8% YoY (vs 2% target); Nov payrolls −6,000; unemployment 4.0%. Bank of Canada +25 bps to 2.75%.
4. US indices fell after decision (Dow ~−235, S&P −0.5%, Nasdaq −0.4%).

**B. Rules**
- **R27.1 Hawkish-Fed reaction: after hike + guidance of more hikes, keep short-term cautious posture on US indices**  
  Type: macro | Market: US indices | Timeframe: days  
  Entry: Weakness after announcement (trigger not given) | Stop: Above recent swing high | Exit: number not given  
  Conditions: Vague — no thresholds | Data needed: Index intraday  
  Testable: partly | Claim: number not given | Clarity: low

**C. Forecasts to track**
- Fed: at least 2 more hikes in 2027, fed funds ~4.6% (FOMC signal, Dec 2026).

**D. Comment**
Macro facts are useful context; Gemini's rule is too vague to test.

---

### Video 28: Stock market outlook today, 9 Dec | LiveMint markets (article) | mint-outlook-9dec
Useful: PARTLY

**A. Key points**
1. Gemini notes checked. Kotak: Sensex fresh uptrend only above 84,700 → 85,200 / 85,500; below 84,300 → 84,000–83,800.
2. LKP: buy dips while Nifty above 20-DMA and support 25,750–25,800; sustained break above 26,100 → next leg.

**B. Rules**
- **R28.1 Sensex level breakout/breakdown: long > 84,700 (targets 85,200/85,500, stop < 84,300); short < 84,300 (target 84,000–83,800, stop > 84,700)**  
  Type: intraday | Market: Sensex | Timeframe: intraday  
  Entry: > 84,700 / < 84,300 | Stop: 84,300 / 84,700 | Exit: 85,200–85,500 / 84,000–83,800  
  Conditions: number not given | Data needed: Sensex intraday  
  Testable: yes | Claim: number not given | Clarity: high
- **R28.2 Nifty dip-buy above 20-DMA & 25,750–25,800; add on break > 26,100**  
  Type: swing | Market: Nifty | Timeframe: daily  
  Entry: 25,750–25,800 or > 26,100 | Stop: Below 25,750 | Exit: number not given  
  Conditions: Above 20-DMA | Data needed: Daily Nifty  
  Testable: yes | Claim: number not given | Clarity: medium

**C. Forecasts to track**
- Sensex 85,200/85,500 above 84,700; Nifty next leg above 26,100 (9 Dec 2026).

**D. Comment**
Level forecasts; note the stop distance (400 pts) vs first target (500 pts) is ~1.25R.

---

### Video 29: Quick Heal shares soar 54% in a week | LiveMint markets (article) | quickheal-mint
Useful: PARTLY

**A. Key points**
1. Gemini notes checked. Broke out of ₹140–160 consolidation on sharply higher volume; above 10/20-DEMA; daily RSI 83 (overbought).
2. Resistance ₹225–230; support ₹190–200; analysts: don't chase, wait for consolidation/pullback.

**B. Rules**
- **R29.1 Corrected: after an overbought breakout (RSI > 80), buy only on pullback to support ₹190–200, stop below ₹190, target ₹225–230**  
  Type: swing | Market: Quick Heal | Timeframe: daily  
  Entry: Pullback to 190–200 | Stop: Below 190 (buffer not given) | Exit: 225–230  
  Conditions: RSI > 80 = don't chase | Data needed: Daily OHLC  
  Testable: yes | Claim: number not given | Clarity: medium

**C. Forecasts to track**
- None given.

**D. Comment**
Gemini's rule is ILLOGICAL: entry 'above ₹160' with stop at ₹190–200 (stop above entry) and it contradicts the article's 'don't chase'. Rewritten above; even corrected, R:R is ~1:1–3.

---

### Video 30: Gold, silver ETFs slip ahead of US Fed decision | LiveMint markets (article) | mint-gold-etf-fed
Useful: NO
Reason: Gemini: no rules. Agree — generic: hawkish Fed hurts non-yielding gold/silver; silver more volatile; one-day spikes ≠ trend reversal.

---

### Video 31: Gold marginally higher, silver +1% on MCX as US payrolls nears | ET Markets (article) | et-gold-live-3dec
Useful: PARTLY

**A. Key points**
1. Gemini notes checked. MCX Gold must cross ₹1,30,700 to extend recovery.
2. MCX Silver: RSI rising, MACD turned positive.
3. Spot gold: breakout above $3,760, next hurdle $3,900.

**B. Rules**
- **R31.1 Gold breakout levels: long above $3,760 (MCX ₹1,30,700), first target $3,900**  
  Type: futures | Market: Gold (spot/MCX) | Timeframe: daily  
  Entry: > $3,760 / > ₹1,30,700 | Stop: number not given | Exit: $3,900  
  Conditions: number not given | Data needed: Daily gold prices  
  Testable: partly | Claim: number not given | Clarity: medium
- **R31.2 Silver momentum entry: MACD(12,26,9) crosses above zero AND RSI(14) rising (defaults assumed — parameters not given)**  
  Type: futures | Market: MCX Silver | Timeframe: daily  
  Entry: MACD > 0 with RSI up | Stop: number not given | Exit: number not given  
  Conditions: number not given | Data needed: Daily OHLC  
  Testable: yes | Claim: number not given | Clarity: low

**C. Forecasts to track**
- Gold $3,900 if > $3,760 (early Dec 2026).

**D. Comment**
Thin; levels only. MACD/RSI rule is generic.

---

### Video 32: 27 NBFCs surrender their Certificate of Registration to RBI | RBI press releases (article) | rbi-nbfc-27
Useful: NO
Reason: Regulatory list of addresses; no market content.

---

### Video 33: Global Markets: 5 key triggers investors will track this week | ET Markets (article) | et-global-triggers
Useful: PARTLY

**A. Key points**
1. Gemini notes checked. Fed decision (25 bps hike expected); US core PCE 3.3% in Oct vs 2% target; Nov CPI after Fed.
2. Broadcom earnings 9 Dec = AI-cycle barometer.
3. Cybersecurity demand may rise on encryption warnings.
4. Central banks: RBA, RBNZ, BoC, SNB; Brazil Selic 13.75%; Turkey FX reserves/repo suspensions; China Nov trade/CPI/PPI.

**B. Rules**
- **R33.1 Inflation filter: when core PCE/CPI well above target (e.g., 3.3% vs 2%), keep lower duration and lower rate-sensitive equity weight**  
  Type: macro | Market: Multi-asset | Timeframe: months  
  Entry: Adjust after each print | Stop: number not given | Exit: When inflation trends to target  
  Conditions: Thresholds not given | Data needed: PCE/CPI series  
  Testable: partly | Claim: number not given | Clarity: low

**C. Forecasts to track**
- None given.

**D. Comment**
Calendar preview; Gemini's cybersecurity rule is a narrative with no trigger definition (dropped as untestable).

---

### Video 34: Glass Wall Systems jumps 17%; 65% above IPO price | LiveMint markets (article) | glasswall-mint
Useful: PARTLY

**A. Key points**
1. Gemini notes checked. IPO ₹182 (listed 16 Sep 2026); now +65%.
2. Q2 FY27: revenue +3.3% to ₹131 cr; EBITDA +32.3% to ₹38 cr; PAT +31.2% to ₹29 cr; EBITDA margin 28.5% (22.3%); PAT margin 21.8% (17.1%) — driven by escalation claims on receivables (expenses booked earlier).
3. Adjusted EBITDA margin 30.6% after ₹9 cr export freight (recovered from customers).
4. Segments Q2: domestic façade +7% (₹78 cr), international −16% (₹37 cr), fenestration +69% (₹16 cr). H1: revenue +16% (₹239 cr), EBITDA +22% (₹60 cr, 25.3%).
5. Order book ₹957 cr (30 Sep 2026) ≈ 2x annualised H1 revenue. Mgmt: significant FY27 growth, margins ~flat YoY.

**B. Rules**
- **R34.1 Earnings-quality check: when profit growth >> revenue growth due to one-off claims/escalations, treat the margin jump as non-recurring (do NOT extrapolate)**  
  Type: investing | Market: India stocks | Timeframe: quarterly  
  Entry: N/A (filter) | Stop: N/A | Exit: N/A  
  Conditions: Profit growth ~31% vs revenue ~3% driven by claims | Data needed: Notes to accounts, segment data  
  Testable: partly | Claim: number not given | Clarity: medium

**C. Forecasts to track**
- Glass Wall: FY27 revenue 'significant growth', EBITDA margin ~in line with FY26 (management).

**D. Comment**
Gemini's rule rewards a red flag (claim-driven margins). Reversed it into an earnings-quality caution. Management itself guides flat margins.

---

### Video 35: Minutes of the FOMC, October 27-28, 2026 | US Federal Reserve (article) | fomc-minutes-oct
Useful: NO
Reason: Press-release shell only (minutes released 18 Nov 2026); no content.

---

### Video 36: Gold, silver prices crash up to 5.6% | CNBC-TV18 market (article) | gold-silver-crash-cnbc
Useful: PARTLY

**A. Key points**
1. Gemini notes checked. MCX Gold Feb ₹1,26,000/10g; Silver Mar ₹1,53,000/kg; COMEX gold $3,649.33, silver $43.45 (profit booking, long liquidation).
2. NFP is main short-term catalyst: weaker data → gold $3,760–3,800; stronger → $3,550.
3. Silver short-term range $42–46. Gold/Silver ratio up to 84 (silver underperforming).
4. RBI 50 bps hike may moderate domestic gold demand and raise realty developers' debt costs.

**B. Rules**
- **R36.1 NFP-conditional gold trade: payrolls below consensus → long gold target $3,760–3,800; above consensus → short target $3,550**  
  Type: futures | Market: Gold (COMEX/MCX) | Timeframe: 1–3 days  
  Entry: At/after NFP release (surprise size threshold not given) | Stop: number not given | Exit: $3,760–3,800 / $3,550  
  Conditions: Define 'weaker/stronger' vs consensus | Data needed: NFP actual vs consensus, gold intraday  
  Testable: yes | Claim: number not given | Clarity: medium
- **R36.2 Silver range: buy $42–43, sell/short $45.5–46**  
  Type: futures | Market: Silver | Timeframe: days–weeks  
  Entry: $42–43 (long) / $45.5–46 (short) | Stop: Outside range (buffer not given) | Exit: Opposite band  
  Conditions: Range valid until break | Data needed: Daily silver  
  Testable: yes | Claim: number not given | Clarity: medium
- **R36.3 Gold/Silver ratio ≥84 → prefer gold over silver / hedge silver longs**  
  Type: futures | Market: Gold, Silver | Timeframe: weeks  
  Entry: Ratio ≥84 | Stop: number not given | Exit: Ratio normalises (level not given)  
  Conditions: Gemini direction debatable: high ratio is often read as silver CHEAP (mean-reversion buy) | Data needed: Ratio history  
  Testable: yes | Claim: number not given | Clarity: low

**C. Forecasts to track**
- Silver $42–46 range; gold $3,760–3,800 (weak NFP) or $3,550 (strong NFP) — early Dec 2026.

**D. Comment**
NFP rule is a clean, testable event study. Gemini's GSR rule reads a high ratio as 'avoid silver' — the common mean-reversion view is the opposite; test both directions.

---

### Video 37: Data Patterns, Axis Bank, JSW Steel: top 3 stocks to buy (Jay Thakkar) | LiveMint markets (article) | jaythakkar-3stocks
Useful: YES

**A. Key points**
1. Gemini notes checked. Method: futures buys selected by derivatives data (OI build-up, Max Pain, call/put concentration) + relative strength.
2. Data Patterns fut: long build-up; call unwinding at 4,200/4,300; put adds at 4,300/4,400/4,500 → buy 4,450–4,470, SL < 4,380, T 4,650–4,750 (≈2.4–3.6R).
3. Axis Bank fut: short-covering rally then consolidation; above Max Pain 1,400; put adds 1,380/1,400 → buy 1,410–1,425, SL < 1,365, T 1,485–1,525 (≈1.3–2.1R).
4. JSW Steel fut: RS vs Nifty Metal & rising DXY; above Max Pain 1,320; range 1,300–1,350 → buy 1,340–1,345, SL < 1,310, T 1,400–1,430 (≈1.8–2.7R).
5. Nifty OI: highest put OI 25,500 (support), call OI 26,000–26,500 (resistance); close > 26,000 → 26,500; break < 25,500 → 25,000; India VIX 15–20.

**B. Rules**
- **R37.1 OI-wall range: highest put-OI strike = support, highest call-OI strike = resistance; trade breakout on daily close beyond wall toward next wall**  
  Type: options | Market: Nifty (and liquid stocks) | Timeframe: daily/weekly  
  Entry: Close > call wall (26,000) → long; close < put wall (25,500) → short | Stop: Back inside range | Exit: Next OI wall (26,500 / 25,000)  
  Conditions: VIX 15–20 | Data needed: Daily strike-wise OI, closes  
  Testable: yes | Claim: number not given | Clarity: high
- **R37.2 Stock-futures long filter: price above Max Pain + fresh put writing at/below price + call unwinding above + long OI build-up**  
  Type: futures | Market: NSE stock futures | Timeframe: swing (days)  
  Entry: Buy in entry zone (examples above) | Stop: ~1.7–3.7% below entry (examples) | Exit: Targets ~3.5–6.5% (examples)  
  Conditions: Relative strength vs sector | Data needed: Strike-wise OI, futures OI/price  
  Testable: yes | Claim: number not given | Clarity: high

**C. Forecasts to track**
- Data Patterns 4,650–4,750; Axis Bank 1,485–1,525; JSW Steel 1,400–1,430; Nifty 26,500 above 26,000 / 25,000 below 25,500 (Dec 2026).

**D. Comment**
Best-specified derivatives method in this packet; all three trades have stated stops and positive R:R. OI-wall logic needs historical strike-OI data to test.

---

### Video 38: Sensex Today LIVE: Nifty looks for support at 25,600 | CNBC-TV18 market (article) | cnbctv18-live-25600
Useful: PARTLY

**A. Key points**
1. Gemini notes checked. Jay Thakkar swing buys: Cochin Shipyard SL 1,100, T 1,250; MCX SL 3,950, T 4,400; Apollo Hospitals SL 9,100, T 9,600–9,750.
2. Entry (CMP) not given → R:R cannot be computed.

**B. Rules**
- **R38.1 Swing calls (Cochin Shipyard / MCX / Apollo)**  
  Type: swing | Market: India stocks | Timeframe: days–weeks  
  Entry: CMP (not given) | Stop: 1,100 / 3,950 / 9,100 | Exit: 1,250 / 4,400 / 9,600–9,750  
  Conditions: number not given | Data needed: Daily OHLC  
  Testable: partly | Claim: number not given | Clarity: medium

**C. Forecasts to track**
- Cochin Shipyard 1,250; MCX 4,400; Apollo 9,600–9,750 (Dec 2026).

**D. Comment**
Tips only; track as forecasts.

---

### Video 39: Minutes of the FOMC, September 15-16, 2026 | US Federal Reserve (article) | fomc-minutes-sep
Useful: NO
Reason: Press-release shell only; no content.

---

### Video 40: Multibagger small-cap rallies 12% on heavy volumes (Techno Electric) | LiveMint markets (article) | technoelectric-mint
Useful: PARTLY

**A. Key points**
1. Gemini notes checked. +12.3% on 62 lakh shares ≈ 68x 10-day average volume.
2. Reported: quarterly net profit ₹1,584 cr (+52%), revenue ₹11,079 cr (+31%), order book ₹1,01,000 cr; Q2 FY27 inflows ₹15,284 cr + ₹3,110 cr post-quarter; L1 ₹11,910 cr. THESE FIGURES LOOK WRONG for Techno Electric's size (likely another company's numbers or unit error) — verify.
3. Diversifying from EPC into power infra, smart metering, data centres.
4. Promoter 56.92%, zero pledge; DII 20.60%, FII 8.09%.

**B. Rules**
- **R40.1 Volume-shock + earnings momentum: buy on day volume ≥ ~60x 10-day average after results with profit growth > 50% and revenue growth > 30%**  
  Type: swing | Market: India small caps | Timeframe: daily  
  Entry: Close of volume-shock day | Stop: number not given | Exit: Trailing stop (not given)  
  Conditions: Zero promoter pledge; drop Gemini's '₹1 lakh cr order book' condition (unrealistic for small caps) | Data needed: Daily volume, quarterly results  
  Testable: yes | Claim: number not given | Clarity: low

**C. Forecasts to track**
- None given.

**D. Comment**
Gemini's rule embeds suspicious numbers (₹1 lakh cr OB for a small cap). Generic volume-shock-after-results rule kept; fundamentals must be re-verified.

---

### Video 41: Fed extends comment period on Regulation O proposal | US Federal Reserve (article) | fed-regO
Useful: NO
Reason: Regulatory notice (bank insider lending); no market rule.

---

### Video 42: Shiprocket shares jump 10% as winning streak extends to 4th day | LiveMint markets (article) | shiprocket-mint
Useful: PARTLY

**A. Key points**
1. Gemini notes checked. +10.3% to ₹124.30 (biggest in 3 months); volume ~11.2x weekly average (~31 mn shares); 4-day streak; +12.5% in 3 Dec sessions after −12.5% in Nov.
2. Q2 FY27: first consolidated profit ₹59.5 lakh (vs −₹20.3 cr YoY, −₹13.71 cr QoQ); revenue +34.7% YoY to ₹673 cr, +13.8% QoQ; adj. EBITDA ₹59.1 cr.
3. IPO ₹97, listed mid-Aug at ₹131 (+35%), day-1 close ₹143; now ~28% above IPO price.

**B. Rules**
- **R42.1 Newly-listed stock volume breakout: ≥11x weekly-average volume with ≥10% up day during a multi-day winning streak → long**  
  Type: swing | Market: India recent IPOs (<12 months) | Timeframe: daily  
  Entry: Close of breakout day | Stop: number not given | Exit: Trailing stop (not given)  
  Conditions: First profitable quarter as catalyst | Data needed: Daily OHLCV, listing date  
  Testable: yes | Claim: number not given | Clarity: low

**C. Forecasts to track**
- None given.

**D. Comment**
Generic; combine with Videos 3/23/40 into one volume-shock study (multiple of average volume vs forward returns).

---

### Video 43: LIVE: First Trade Strategy | Nifty & Bank Nifty | Anuj Singhal | 11th December 2026 | CNBC Awaaz. | b1MD48IFUL4
Useful: PARTLY

**A. Key points**
1. Global shock day (11 Dec 2026): Nasdaq −3% (NDX −3.2%), Dow −1,500; Kospi −4.5–5%, Taiwan ~−5%, Nikkei −3%; chips −4–9%; gold < $3,700, silver < $45 (−6.5%), Bitcoin −7%; DXY ~106 (20-month high); Jan US hike probability 81%; crude ~$88.70 (<$89). GIFT Nifty ~−180 pts.
2. INR resilient: when rupee was last at '96.96', DXY was 99; now DXY much higher yet rupee ~'90.76' (transcript may be wrong; another article quotes 93.03).
3. Decision rule stated: if Nifty closes below 25,300 and below the 20-DEMA (it already settled below 10-DEMA), accept the bullish view was wrong. Aggressive traders: month-end calls (given previous day).
4. Focus on large caps and FII-favourite stocks (FIIs still buying). India's moves are 'measured' (top-to-bottom ~15% fall) vs Kospi 5–6% daily swings; Kospi YTD +19% vs Nifty ~flat.
5. Reliance led decline: 1,400 → 1,278, −3.5% in a day, ~65 Nifty points contribution. HDFC Bank at 20-DEMA.
6. Thesis: Q3 could be one of India's best quarters because Q2 crude averaged >$100 and commodity-consumer sectors benefit from lower crude/metals; IT trend positive (AI-reversal laggard).
7. News: SAIL OFS ~7x subscribed day 1, govt selling up to 7% with green-shoe; RBI proposal: approval needed before acquiring ≥25% of an NBFC; Tata Sons listing plan to RBI (180 days after shareholder approval).

**B. Rules**
- **R43.1 View-invalidation rule: hold bullish view while Nifty closes above 25,300 and 20-DEMA; exit/flip on a close below both**  
  Type: swing | Market: Nifty | Timeframe: daily (close basis)  
  Entry: Bullish while above both | Stop: Daily close < 25,300 AND < 20-DEMA | Exit: Exit on that close  
  Conditions: Close-to-close matters, not intraday | Data needed: Daily Nifty, 20-EMA  
  Testable: yes | Claim: number not given | Clarity: high
- **R43.2 Commodity-consumer rotation: when crude falls from >$100 quarterly average, favour oil/metal consumers (OMCs, paints, auto, aluminium/copper users)**  
  Type: macro | Market: India sectors | Timeframe: quarter  
  Entry: After crude quarterly average falls (threshold: from >$100) | Stop: number not given | Exit: number not given  
  Conditions: number not given | Data needed: Crude, sector indices  
  Testable: partly | Claim: Q3 among best quarters | Clarity: medium

**C. Forecasts to track**
- Nifty: bullish view invalid on close < 25,300 & 20-DEMA (11 Dec 2026). Q3 FY27 expected to be one of the best quarters for commodity consumers.

**D. Comment**
Clear invalidation level is the most useful element. Currency figures are garbled. Same global crash as Video 26.

---

### Video 44: Options Trading | Pro Tips by Experts | Intraday | Anuj Singhal | CNBC Awaaz. | bL4NlJshoMk
Useful: PARTLY

**A. Key points**
1. Market: limited setups, buy-on-decline; pharma momentum (Aurobindo, Laurus).
2. Laurus Labs 2800 CE ~₹50 (an earlier '1167' figure is a transcript error), support/SL ₹35, target ~₹78.
3. Eicher Motors 8400 CE at ₹155–160, SL ₹130, targets ₹180 / ₹210.
4. Max Healthcare: reversal after 5-day correction with rising volume → 1080 CE at ~₹35–37, SL ₹26, target heard '5560' (likely ₹55–60; transcript may be wrong).

**B. Rules**
- **R44.1 Option buy after 5-day correction + reversal day with rising volume: buy near-OTM CE, SL ≈ −25…−30% of premium, target ≈ +50…+60%**  
  Type: options | Market: India stock options | Timeframe: intraday–swing  
  Entry: Buy CE on reversal day | Stop: −17% to −30% of premium (examples) | Exit: +15% to +60% (examples; Eicher T1 only +14%)  
  Conditions: Prior 5-day correction; volume up | Data needed: Daily OHLCV, option premiums  
  Testable: yes | Claim: number not given | Clarity: medium

**C. Forecasts to track**
- Laurus 2800 CE → ~78; Eicher 8400 CE → 180/210; Max Health 1080 CE → ~55–60 (date not given).

**D. Comment**
Eicher call's first target (+14%) vs SL (−17%) is <1R — weak. Template only testable with option history.

---

### Video 45: The Impact of Stock Market Concentration on Strategies - Quantpedia | Quantpedia | cNM81rYOhwM
Useful: YES

**A. Key points**
1. Paper (2023) on market concentration vs size premium: current concentration (2020–2023) is high, similar to the 1960s–70s.
2. When concentration moves from low → high (as after 2020), the size premium falls sharply; transitions high → low favour small caps.
3. Timing idea: hold the small-minus-big (SMB) portfolio only when its past 12-month return is negative (bet on reversal) → more predictable than always holding size.

**B. Rules**
- **R45.1 Size-factor reversal timing: hold small-minus-big only when trailing 12-month SMB return < 0; else hold neutral/large**  
  Type: investing | Market: Equities (India: Smallcap 250 − Nifty 50) | Timeframe: monthly  
  Entry: Trailing 12-m SMB return < 0 | Stop: number not given | Exit: Exit when trailing 12-m SMB > 0  
  Conditions: Concentration falling = extra tailwind | Data needed: Monthly factor/index returns  
  Testable: yes | Claim: More predictable than static size premium | Clarity: high
- **R45.2 Concentration regime filter: when top-stock market-cap concentration is rising, underweight small caps; when falling, overweight**  
  Type: investing | Market: Equities | Timeframe: monthly/annual  
  Entry: Concentration trend down | Stop: number not given | Exit: Concentration trend up  
  Conditions: Concentration measure not given (e.g., top-10 share of market cap) | Data needed: Index constituent weights  
  Testable: partly | Claim: number not given | Clarity: medium

**C. Forecasts to track**
- None given.

**D. Comment**
Concrete, simple timing rule (12-month reversal) that is easy to test on Indian small/large index pair. Combine with Packet 2 Video 1 (size factor).

---

### Video 46: Advanced NIFTY Option Selling Strategy | Low Risk | StockShodh | cTPF0fCV9qc
Useful: YES

**A. Key points**
1. '3-minute snapback': Nifty 3-min chart with Bollinger Bands (period/SD not given; default 20,2 likely).
2. Short CE setup: a candle closes outside (above) the upper band; when a later candle closes back inside, sell ATM CE at that close (entry on next candle open). Mirror for lower band → sell ATM PE.
3. Stop 10 premium points; target 40 points (1:4) on trade 1. Claimed break-even win rate 20% before costs.
4. If trade 1 stops out, trade 2 (same or opposite side) uses SL 10, target 50 → day still nets +40 if trade 2 wins.
5. Max 2 trades/day, one position at a time, max daily loss 20 points; exit everything by 15:25.
6. Optional hedge: buy a far OTM option ~1,000 points away → margin ~₹1.82 lakh drops to ~₹98,000.
7. Examples: Thursday entry 9:36 (candle 9:33); 6 Nov 2026 entry 9:21; second entry 9:30. One example's numbers garbled ('sold ₹10 call, SL 130, target 80' — likely sold ~₹120; transcript may be wrong).

**B. Rules**
- **R46.1 Bollinger snapback ATM option selling (3-min Nifty)**  
  Type: options | Market: Nifty weekly options | Timeframe: 3-min  
  Entry: Candle closes outside BB then next/later candle closes back inside → sell ATM CE (upper) / ATM PE (lower) | Stop: 10 premium points | Exit: 40 points (trade 1); 50 points (trade 2); hard exit 15:25  
  Conditions: Max 2 trades/day, 1 at a time, max loss 20 pts/day; optional far-OTM hedge (~1,000 pts) | Data needed: 3-min Nifty OHLC, ATM option premiums  
  Testable: yes | Claim: 1:4 R:R, break-even 20% win rate before costs | Clarity: high

**C. Forecasts to track**
- None given.

**D. Comment**
Fully specified and testable. Weakness: 10-point stop on ATM premium is inside normal noise/slippage (costs ~1–2 pts/trade raise break-even well above 20%); no trend filter — selling against strong trend days is the main risk.

---

### Video 47: Market Sentiment and an Overnight Anomaly - Quantpedia | Quantpedia | dSoZ8l09t1I
Useful: YES

**A. Key points**
1. Overnight anomaly: returns concentrated close-to-open.
2. Sentiment filters tested: (1) SPY above its 20-day MA; (2) VIX below its 20-day MA; (3) Brain Market Sentiment (NLP on news, 0–100) above its 20-day MA.
3. Holding overnight only when sentiment filter is positive improves performance; diversifying across several sentiment indicators improves further (they capture different information). Lookback can be varied from 20 days.

**B. Rules**
- **R47.1 Filtered overnight hold: buy index at close, sell next open, only when index > 20-DMA (or VIX < its 20-DMA, or news-sentiment > its 20-DMA); combine filters**  
  Type: swing | Market: SPY (test Nifty futures / NIFTYBEES) | Timeframe: overnight  
  Entry: Buy at close if filter(s) true | Stop: number not given | Exit: Sell at next open  
  Conditions: Any/all of 3 filters; lookback 20 (variable) | Data needed: Daily open/close, VIX/India VIX, sentiment index  
  Testable: yes | Claim: Higher performance than unfiltered overnight | Clarity: high

**C. Forecasts to track**
- None given.

**D. Comment**
Directly testable on Nifty using India VIX; transaction costs (STT/slippage on daily round trips) are the main hurdle in India — futures with low costs are the realistic vehicle.

---

## 1. Top 10 most promising rules
1. **R46.1 Bollinger snapback ATM option selling, 3-min Nifty (Video 46)** — Completely specified (entry, 10/40 SL/target, 2 trades/day, 15:25 exit); quick to backtest with option data.
2. **R47.1 Overnight hold only when index > 20-DMA / VIX < 20-DMA (Video 47)** — Simple, research-backed filter; testable on Nifty futures with India VIX.
3. **R45.1 Hold small-minus-big only after negative trailing 12-month SMB (Video 45)** — One-parameter factor timing rule; easy on Smallcap 250 vs Nifty 50.
4. **R37.1 OI-wall range/breakout on Nifty (Video 37)** — Uses India-specific derivatives data; clear entry/target/invalidations.
5. **R37.2 Stock-futures long: above Max Pain + put writing + call unwinding (Video 37)** — Systematisable from daily strike-OI; examples had positive R:R.
6. **R1.1 Test simple daily biases independently, then stack with volume filter (Video 1)** — Robust way to build an intraday index system without curve-fitting.
7. **R36.1 NFP-surprise conditional gold trade (Video 36)** — Clean macro event study with stated targets.
8. **R12.1 RBI-policy-day first-hour range breakout (Video 12)** — Cheap event study across ~6 MPC days/year; Gemini hypothesis worth verifying.
9. **R23.1 Volume-shock breakout (≥20x avg by 10 AM) — combine with Videos 3, 40, 42** — Four articles show the same pattern; one scanner study can settle whether it has edge.
10. **R2.1 + R4.1 Dividend ≥2% F&O adjustment and 15:00–15:30 VWAP settlement (Videos 2, 4)** — Structural NSE rules that prevent avoidable expiry/ex-date losses.

## 2. CSV
```csv
packet,video_id,title,rule,type,market,timeframe,entry,stop,exit,conditions,data_needed,testable,claim,clarity
Packet_2026-12-14_02,_ispYi2y2tI,116: Building entries without curvefitting,"Bias stack: test each simple bias alone (e.g., 3 down closes → long bias; close in bottom of range; range < last-3 ranges; close < N-day average close), keep only those with standalone edge, then combine + volume filter",intraday,Index futures (Nifty/BankNifty),"daily bias, intraday execution",Long bias when last 3 closes down (others: thresholds not given),number not given,number not given,Each bias must work alone first; add volume filter (threshold not given),Daily OHLCV,yes,5 simple biases + volume filter form a sellable system,medium
Packet_2026-12-14_02,_ispYi2y2tI,116: Building entries without curvefitting,Monkey test: compare entry (and exit) rule against random entries with same holding/exit; keep only if clearly better,other,Any,Any,N/A,N/A,N/A,Many random runs,Backtest engine,yes,Detects curve-fit entries,high
Packet_2026-12-14_02,ao-mbddv98g,Effect of Dividend on Future & Options Prices,"Dividend F&O check: before ex-date, compute dividend/prev close; if ≥2% expect strike & futures adjustment by dividend (no P&L effect); if <2% no adjustment → options/futures price the drop in advance",options,NSE stock F&O,event,Plan positions at dividend announcement,N/A,N/A,Threshold 2% of reference close,"Corporate actions calendar, closes",yes,Many traders ignore it and get surprised,high
Packet_2026-12-14_02,ivalue-livemint,"iValue Infosolutions shares hit 20% upper circuit, gain 29% in a month",Generalised: buy on pattern breakout (inverse H&S) with extreme volume (≥~150x 1-week avg); stop just below breakout zone/200-DSMA; target measured move,swing,India small caps,daily,Breakout day with volume ≥150x 1-wk avg (iValue example),Below ₹245 (breakout zone & 200-DSMA) — Gemini wrote stop AT support; should be below it,₹300,Entry price not given → R:R unknown; 20% circuit day may be un-buyable,Daily OHLCV,partly,number not given,medium
Packet_2026-12-14_02,nifty-flat-expiry-bl,Nifty ends flat on expiry day as investors await Fed decision,"Expiry settlement awareness: settlement = VWAP of 15:00–15:30 on expiry day — evaluate expiry-day option/futures risk against that VWAP, not the closing tick",options,NSE index/stock derivatives,expiry day,N/A (Gemini's 'settlement arb' idea is vague; no edge shown),N/A,Settled at 15:00–15:30 VWAP,number not given,1-min data 15:00–15:30,yes,number not given,high
Packet_2026-12-14_02,nifty-flat-expiry-bl,Nifty ends flat on expiry day as investors await Fed decision,"Bank Nifty bullish only on sustained move above 64,800",intraday,Bank Nifty,intraday/daily,"Sustain above 64,800 (time not given)",number not given,number not given,number not given,Bank Nifty prices,partly,number not given,low
Packet_2026-12-14_02,rbi-mpc-livemint,RBI MPC Meeting LIVE: Hike decision today,"Event rule: after a large (≥50 bps) RBI hike, underweight rate-sensitive sectors (Realty, Auto, Consumer Durables, small NBFC/MFI) until policy pause",macro,India sector indices,weeks–months,Trim on hike day,number not given,Re-enter when RBI signals pause,Hike size ≥50 bps (single example),Sector index returns around policy dates,yes,Rate-sensitives underperform,medium
Packet_2026-12-14_02,rbi-mpc-livemint,RBI MPC Meeting LIVE: Hike decision today,Bond duration rule: prefer short-duration debt during calibrated tightening; extend duration only when cut cycle starts,macro,India debt funds/G-secs,months,Hold short duration,number not given,Switch at first cut,number not given,"Yield curve, policy path",yes,number not given,high
Packet_2026-12-14_02,bl-live-7dec,"Sensex today: range-bound, Nifty holds 25,750 led by IT","Range trade: buy near Nifty 25,400 / sell near 26,200; Bank Nifty 62,000 / 65,500",swing,"Nifty, Bank Nifty",days,Near support,Below support (buffer not given),Near resistance,Range valid only until a close outside,Daily index,partly,number not given,medium
Packet_2026-12-14_02,bl-live-7dec,"Sensex today: range-bound, Nifty holds 25,750 led by IT",LICHSGFIN dip buy 595 → 625,swing,LIC Housing Finance,days,~595,Gemini: 'below 595' = same as entry (illogical); use e.g. below recent swing low (number not given),625,number not given,Daily OHLC,partly,number not given,low
Packet_2026-12-14_02,bl-live-7dec,"Sensex today: range-bound, Nifty holds 25,750 led by IT","MAHABANK long, SL 96, targets 102/105",swing,Bank of Maharashtra,days,CMP (not given),96,102 / 105,number not given,Daily OHLC,partly,number not given,medium
Packet_2026-12-14_02,mint-outlook-8dec,"Stock market outlook today, 8 Dec: Sensex, Nifty prediction","P&F Triple Top Buy (1-min, 0.1% box) on Nifty above resistance",intraday,Nifty,1-min P&F,"Triple-top buy signal on 0.1% box/1-min P&F (reversal amount not given, usually 3-box)",Number not given (P&F: below last O column low),number not given,"Above 25,800",1-min Nifty,yes,Short-term trend reversal signal,medium
Packet_2026-12-14_02,mint-outlook-8dec,"Stock market outlook today, 8 Dec: Sensex, Nifty prediction","Nifty dip-buy near 25,500 or breakout on daily close > 26,000, with RSI(14) > 60 and price above 20-DMA",swing,Nifty,daily,"Near 25,500 or close > 26,000","Below 25,500",number not given,"RSI > 60, above 20-DMA",Daily Nifty,yes,"Close >26,000 negates bearish divergence",medium
Packet_2026-12-14_02,mint-5factors,Stock market outlook: US Fed meeting to FII flows - 5 factors,"RBI policy-day first-hour breakout: after policy announcement, mark first-hour range; go long above its high (short below low), stop other side, exit at close",intraday,Nifty,intraday,Break of post-announcement 1-hour high,1-hour low,Close,Gemini built this from ONE day's description — must be tested across all MPC days,Intraday Nifty on MPC dates,yes,number not given,medium
Packet_2026-12-14_02,mint-5factors,Stock market outlook: US Fed meeting to FII flows - 5 factors,FII streak-break filter: first net-sell day after >1-month (≈20+ sessions) FII buying streak → tighten stops / reduce new longs,macro,Nifty,days–weeks,N/A,number not given,number not given,Streak > ~20 sessions,Daily FII cash flows,yes,Consolidation follows,low
Packet_2026-12-14_02,meesho-block-1406,"Meesho block deal: SoftBank arm SVF Meerkat to sell 1.2% stake for ₹1,406 crore","Index-inclusion event: buy on MSCI Standard inclusion announcement, exit around effective date",swing,India stocks,days–weeks,On announcement,number not given,Exit at/before effective date (not given),Estimated passive inflow vs ADV,"MSCI announcement dates, prices",yes,~$307M inflow (Meesho),medium
Packet_2026-12-14_02,meesho-block-1406,"Meesho block deal: SoftBank arm SVF Meerkat to sell 1.2% stake for ₹1,406 crore",Block-deal overhang: avoid fresh buying during a large holder's discounted block; reassess after 30-day lock-up,swing,India stocks,30 days,Avoid entry during block window,N/A,Reassess after lock-up,Discount ~3%,Block deal data,yes,number not given,medium
Packet_2026-12-14_02,meesho-block-1406,"Meesho block deal: SoftBank arm SVF Meerkat to sell 1.2% stake for ₹1,406 crore",News-event longs (Gemini): raw-sugar duty-free import extension → sugar stocks; USFDA facility clearance → pharma stock,swing,India sugar / pharma,days,On notification,number not given,number not given,"Single examples — logic for sugar is unclear (cheaper raw-sugar imports help refiners, not necessarily all mills)","Event dates, prices",partly,number not given,low
Packet_2026-12-14_02,meesho-block-1881,"Softbank unit likely seller in Meesho's ₹1,881 crore block deal",Same as Video 14 block-deal overhang rule (30-day lock-up tracking),swing,India stocks,30 days,N/A,N/A,N/A,number not given,Block deal data,partly,number not given,low
Packet_2026-12-14_02,nomura-defence,"Defence stocks to buy: Nomura picks HAL, BEL and GE Vernova T&D",Broker-target tracking: record Nomura TPs and check hit within 12 months,investing,"HAL, BEL, GE Vernova T&D",12 months,"CMP at report (5,500 / 409 / 4,256)",number not given,"TP 6,588 / 520 / 6,090",number not given,Prices,yes,+20% / +27% / +43%,high
Packet_2026-12-14_02,mtar-livemint,MTAR Technologies up 33% in 5 days — Bloom Energy / SpaceX link,"Breakout continuation: daily close > ₹7,300 → target ₹7,700–8,100",swing,MTAR Technologies,daily,"Close > 7,300","50-DSMA ~6,690 (−8.4% from entry)","7,700–8,100 (+5.5% to +11%)",R:R only ~0.7–1.3 — weak; tighter stop needed,Daily OHLC,yes,number not given,medium
Packet_2026-12-14_02,marvell-et,Marvell stock falls after earnings: 6 key things,Post-earnings fade: high-expectation growth stock beats guidance midpoint by tiny margin (Gemini: <$10 mn; better: < ~0.5% of revenue) with falling gross margin → avoid/fade next day,swing,US / India growth stocks,1–5 days,Short/avoid at next open,Above post-results high (number not given),number not given,Single example; test across earnings history,"Earnings vs guidance, GM trend, prices",yes,number not given,low
Packet_2026-12-14_02,marvell-et,Marvell stock falls after earnings: 6 key things,Avoid acquirer on mega all-stock deal announcement (EV > $100 bn),investing,Stocks,weeks,Trim on announcement,number not given,number not given,One example,M&A announcements,partly,number not given,low
Packet_2026-12-14_02,pcjeweller-mint,PC Jeweller rises 77% in 6 months,"MCX Gold breakout/breakdown: long on sustained move > ₹1,32,000 → ₹1,35,000–1,36,000; short on break < ₹1,27,300 → ₹1,23,000–1,24,000",futures,MCX Gold,daily,"Above 1,32,000 / below 1,27,300",number not given,"1,35,000–1,36,000 / 1,23,000–1,24,000",number not given,MCX gold daily,yes,number not given,medium
Packet_2026-12-14_02,pcjeweller-mint,PC Jeweller rises 77% in 6 months,"PC Jeweller: hold above ₹13.80 (weekly close basis), add above ₹16.40/17.15, target ₹20",swing,PC Jeweller,weekly,Above 16.40 or 17.15,Weekly close < 13.80,17.15 / 20,number not given,Weekly OHLC,yes,number not given,medium
Packet_2026-12-14_02,pcjeweller-mint,PC Jeweller rises 77% in 6 months,Turnaround screen: full bank-debt settlement + strong YoY profit growth + asset-light expansion → accumulate,investing,India turnarounds,multi-year,After settlement announcement,number not given,number not given,Watch dilution and tax-light profits,"Debt, P&L, equity count",partly,number not given,low
Packet_2026-12-14_02,koltepatil-mint,Kolte-Patil shares jump 11% on high volumes,Early-session volume shock + monthly breakout → buy dips; confirm on close above resistance (₹555),swing,India mid/small caps,daily/monthly,Volume by 10 AM ≥ ~20x 1-week average; buy on dip (dip level not given),number not given,₹555 resistance or trend reversal,Monthly breakout,"Intraday volume, monthly OHLC",partly,number not given,medium
Packet_2026-12-14_02,hyundai-ms,Hyundai Motor India back at IPO price; Morgan Stanley sees 25% upside,IPO-price anchor + peer discount: buy quality large-cap back at/below IPO price when it trades at ≥10% P/E discount to sector leader and product cycle improving,investing,India large caps,12 months,"≤ ₹1,960 (IPO price)",number not given,"₹2,438",P/E discount vs Maruti FY28 ~10%,"IPO price, forward P/E",partly,+25%,medium
Packet_2026-12-14_02,macquarie-29000,"Nifty 50 to hit 29,000? Macquarie","Sector tilt per Macquarie: overweight large banks, capital-market firms, autos, power, industrials, consumer discretionary",investing,India sectors,12 months,Accumulate,number not given,number not given,number not given,Sector indices,partly,number not given,low
Packet_2026-12-14_02,macquarie-29000,"Nifty 50 to hit 29,000? Macquarie",MSCI EM weight gauge: India weight rising from ~14% toward 20% = FII tailwind (note: weight is partly a result of outperformance — circular as a timing signal),macro,Nifty,months,Increase equity when weight trend rising (threshold not given),number not given,Reduce if weight falls,number not given,MSCI EM country weights,partly,number not given,low
Packet_2026-12-14_02,us-crash-cnbc,"US Market Crash: $1.5 trillion S&P 500 wipeout, Dow −1,500","Bear-market filter for a sector: if sector index ≥20% below its peak, no fresh longs until close above 50-DMA base",positional,"Sector indices (e.g., Bank Nifty)",daily,Re-enter on decisive close above 50-DMA,Above recent swing high (for shorts),50-DMA base breakout,Drawdown ≥20% from peak,Daily sector index,yes,number not given,medium
Packet_2026-12-14_02,us-crash-cnbc,"US Market Crash: $1.5 trillion S&P 500 wipeout, Dow −1,500","Relative-strength-on-crash-day: stock closing ≥+2% on a day its sector falls 3–4% after strong earnings → long, stop = that day's low, target +5–8%",swing,Stocks,days,Next day after green close vs sector −3%+,Reaction-day low,+5–8%,number not given,"Daily OHLC, sector index, earnings dates",yes,number not given,medium
Packet_2026-12-14_02,us-crash-cnbc,"US Market Crash: $1.5 trillion S&P 500 wipeout, Dow −1,500","Risk-off cluster (DXY > 106 at 20-month high + VIX > 26 + hike probability > 80%): avoid simultaneous longs in equities, metals, crypto",macro,Multi-asset,days–weeks,N/A,N/A,Resume when DXY retreats and VIX cools (levels not given),Thresholds fitted to one day — overfit risk,"DXY, VIX, FedWatch",partly,number not given,low
Packet_2026-12-14_02,us-crash-cnbc,"US Market Crash: $1.5 trillion S&P 500 wipeout, Dow −1,500",AI-capex financing stress → cut semiconductor longs,macro,Global semis,weeks,On news of data-centre pauses,Semis above prior week high,number not given,"Narrative, single event","News, prices",no,number not given,low
Packet_2026-12-14_02,fed-live-cnbc,US Fed Meeting LIVE: final interest-rate decision of 2026,"Hawkish-Fed reaction: after hike + guidance of more hikes, keep short-term cautious posture on US indices",macro,US indices,days,Weakness after announcement (trigger not given),Above recent swing high,number not given,Vague — no thresholds,Index intraday,partly,number not given,low
Packet_2026-12-14_02,mint-outlook-9dec,"Stock market outlook today, 9 Dec","Sensex level breakout/breakdown: long > 84,700 (targets 85,200/85,500, stop < 84,300); short < 84,300 (target 84,000–83,800, stop > 84,700)",intraday,Sensex,intraday,"> 84,700 / < 84,300","84,300 / 84,700","85,200–85,500 / 84,000–83,800",number not given,Sensex intraday,yes,number not given,high
Packet_2026-12-14_02,mint-outlook-9dec,"Stock market outlook today, 9 Dec","Nifty dip-buy above 20-DMA & 25,750–25,800; add on break > 26,100",swing,Nifty,daily,"25,750–25,800 or > 26,100","Below 25,750",number not given,Above 20-DMA,Daily Nifty,yes,number not given,medium
Packet_2026-12-14_02,quickheal-mint,Quick Heal shares soar 54% in a week,"Corrected: after an overbought breakout (RSI > 80), buy only on pullback to support ₹190–200, stop below ₹190, target ₹225–230",swing,Quick Heal,daily,Pullback to 190–200,Below 190 (buffer not given),225–230,RSI > 80 = don't chase,Daily OHLC,yes,number not given,medium
Packet_2026-12-14_02,et-gold-live-3dec,"Gold marginally higher, silver +1% on MCX as US payrolls nears","Gold breakout levels: long above $3,760 (MCX ₹1,30,700), first target $3,900",futures,Gold (spot/MCX),daily,"> $3,760 / > ₹1,30,700",number not given,"$3,900",number not given,Daily gold prices,partly,number not given,medium
Packet_2026-12-14_02,et-gold-live-3dec,"Gold marginally higher, silver +1% on MCX as US payrolls nears","Silver momentum entry: MACD(12,26,9) crosses above zero AND RSI(14) rising (defaults assumed — parameters not given)",futures,MCX Silver,daily,MACD > 0 with RSI up,number not given,number not given,number not given,Daily OHLC,yes,number not given,low
Packet_2026-12-14_02,et-global-triggers,Global Markets: 5 key triggers investors will track this week,"Inflation filter: when core PCE/CPI well above target (e.g., 3.3% vs 2%), keep lower duration and lower rate-sensitive equity weight",macro,Multi-asset,months,Adjust after each print,number not given,When inflation trends to target,Thresholds not given,PCE/CPI series,partly,number not given,low
Packet_2026-12-14_02,glasswall-mint,Glass Wall Systems jumps 17%; 65% above IPO price,"Earnings-quality check: when profit growth >> revenue growth due to one-off claims/escalations, treat the margin jump as non-recurring (do NOT extrapolate)",investing,India stocks,quarterly,N/A (filter),N/A,N/A,Profit growth ~31% vs revenue ~3% driven by claims,"Notes to accounts, segment data",partly,number not given,medium
Packet_2026-12-14_02,gold-silver-crash-cnbc,"Gold, silver prices crash up to 5.6%","NFP-conditional gold trade: payrolls below consensus → long gold target $3,760–3,800; above consensus → short target $3,550",futures,Gold (COMEX/MCX),1–3 days,At/after NFP release (surprise size threshold not given),number not given,"$3,760–3,800 / $3,550",Define 'weaker/stronger' vs consensus,"NFP actual vs consensus, gold intraday",yes,number not given,medium
Packet_2026-12-14_02,gold-silver-crash-cnbc,"Gold, silver prices crash up to 5.6%","Silver range: buy $42–43, sell/short $45.5–46",futures,Silver,days–weeks,$42–43 (long) / $45.5–46 (short),Outside range (buffer not given),Opposite band,Range valid until break,Daily silver,yes,number not given,medium
Packet_2026-12-14_02,gold-silver-crash-cnbc,"Gold, silver prices crash up to 5.6%",Gold/Silver ratio ≥84 → prefer gold over silver / hedge silver longs,futures,"Gold, Silver",weeks,Ratio ≥84,number not given,Ratio normalises (level not given),Gemini direction debatable: high ratio is often read as silver CHEAP (mean-reversion buy),Ratio history,yes,number not given,low
Packet_2026-12-14_02,jaythakkar-3stocks,"Data Patterns, Axis Bank, JSW Steel: top 3 stocks to buy (Jay Thakkar)","OI-wall range: highest put-OI strike = support, highest call-OI strike = resistance; trade breakout on daily close beyond wall toward next wall",options,Nifty (and liquid stocks),daily/weekly,"Close > call wall (26,000) → long; close < put wall (25,500) → short",Back inside range,"Next OI wall (26,500 / 25,000)",VIX 15–20,"Daily strike-wise OI, closes",yes,number not given,high
Packet_2026-12-14_02,jaythakkar-3stocks,"Data Patterns, Axis Bank, JSW Steel: top 3 stocks to buy (Jay Thakkar)",Stock-futures long filter: price above Max Pain + fresh put writing at/below price + call unwinding above + long OI build-up,futures,NSE stock futures,swing (days),Buy in entry zone (examples above),~1.7–3.7% below entry (examples),Targets ~3.5–6.5% (examples),Relative strength vs sector,"Strike-wise OI, futures OI/price",yes,number not given,high
Packet_2026-12-14_02,cnbctv18-live-25600,"Sensex Today LIVE: Nifty looks for support at 25,600",Swing calls (Cochin Shipyard / MCX / Apollo),swing,India stocks,days–weeks,CMP (not given),"1,100 / 3,950 / 9,100","1,250 / 4,400 / 9,600–9,750",number not given,Daily OHLC,partly,number not given,medium
Packet_2026-12-14_02,technoelectric-mint,Multibagger small-cap rallies 12% on heavy volumes (Techno Electric),Volume-shock + earnings momentum: buy on day volume ≥ ~60x 10-day average after results with profit growth > 50% and revenue growth > 30%,swing,India small caps,daily,Close of volume-shock day,number not given,Trailing stop (not given),Zero promoter pledge; drop Gemini's '₹1 lakh cr order book' condition (unrealistic for small caps),"Daily volume, quarterly results",yes,number not given,low
Packet_2026-12-14_02,shiprocket-mint,Shiprocket shares jump 10% as winning streak extends to 4th day,Newly-listed stock volume breakout: ≥11x weekly-average volume with ≥10% up day during a multi-day winning streak → long,swing,India recent IPOs (<12 months),daily,Close of breakout day,number not given,Trailing stop (not given),First profitable quarter as catalyst,"Daily OHLCV, listing date",yes,number not given,low
Packet_2026-12-14_02,b1MD48IFUL4,LIVE: First Trade Strategy | Nifty & Bank Nifty | Anuj Singhal | 11th December 2026,"View-invalidation rule: hold bullish view while Nifty closes above 25,300 and 20-DEMA; exit/flip on a close below both",swing,Nifty,daily (close basis),Bullish while above both,"Daily close < 25,300 AND < 20-DEMA",Exit on that close,"Close-to-close matters, not intraday","Daily Nifty, 20-EMA",yes,number not given,high
Packet_2026-12-14_02,b1MD48IFUL4,LIVE: First Trade Strategy | Nifty & Bank Nifty | Anuj Singhal | 11th December 2026,"Commodity-consumer rotation: when crude falls from >$100 quarterly average, favour oil/metal consumers (OMCs, paints, auto, aluminium/copper users)",macro,India sectors,quarter,After crude quarterly average falls (threshold: from >$100),number not given,number not given,number not given,"Crude, sector indices",partly,Q3 among best quarters,medium
Packet_2026-12-14_02,bL4NlJshoMk,Options Trading | Pro Tips by Experts | Intraday | Anuj Singhal,"Option buy after 5-day correction + reversal day with rising volume: buy near-OTM CE, SL ≈ −25…−30% of premium, target ≈ +50…+60%",options,India stock options,intraday–swing,Buy CE on reversal day,−17% to −30% of premium (examples),+15% to +60% (examples; Eicher T1 only +14%),Prior 5-day correction; volume up,"Daily OHLCV, option premiums",yes,number not given,medium
Packet_2026-12-14_02,cNM81rYOhwM,The Impact of Stock Market Concentration on Strategies - Quantpedia,Size-factor reversal timing: hold small-minus-big only when trailing 12-month SMB return < 0; else hold neutral/large,investing,Equities (India: Smallcap 250 − Nifty 50),monthly,Trailing 12-m SMB return < 0,number not given,Exit when trailing 12-m SMB > 0,Concentration falling = extra tailwind,Monthly factor/index returns,yes,More predictable than static size premium,high
Packet_2026-12-14_02,cNM81rYOhwM,The Impact of Stock Market Concentration on Strategies - Quantpedia,"Concentration regime filter: when top-stock market-cap concentration is rising, underweight small caps; when falling, overweight",investing,Equities,monthly/annual,Concentration trend down,number not given,Concentration trend up,"Concentration measure not given (e.g., top-10 share of market cap)",Index constituent weights,partly,number not given,medium
Packet_2026-12-14_02,cTPF0fCV9qc,Advanced NIFTY Option Selling Strategy | Low Risk,Bollinger snapback ATM option selling (3-min Nifty),options,Nifty weekly options,3-min,Candle closes outside BB then next/later candle closes back inside → sell ATM CE (upper) / ATM PE (lower),10 premium points,40 points (trade 1); 50 points (trade 2); hard exit 15:25,"Max 2 trades/day, 1 at a time, max loss 20 pts/day; optional far-OTM hedge (~1,000 pts)","3-min Nifty OHLC, ATM option premiums",yes,"1:4 R:R, break-even 20% win rate before costs",high
Packet_2026-12-14_02,dSoZ8l09t1I,Market Sentiment and an Overnight Anomaly - Quantpedia,"Filtered overnight hold: buy index at close, sell next open, only when index > 20-DMA (or VIX < its 20-DMA, or news-sentiment > its 20-DMA); combine filters",swing,SPY (test Nifty futures / NIFTYBEES),overnight,Buy at close if filter(s) true,number not given,Sell at next open,Any/all of 3 filters; lookback 20 (variable),"Daily open/close, VIX/India VIX, sentiment index",yes,Higher performance than unfiltered overnight,high
```

ALL VIDEOS DONE: 47
