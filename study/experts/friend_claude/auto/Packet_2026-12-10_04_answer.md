# Packet_2026-12-10_04 — Answer

### Video 1: Prasol Chemicals Ltd – Acetone and phosphorus specialty chemicals | ValuePickr forum (article) | forum.valuepickr.com/t/prasol-chemicals-ltd-acetone-and-phosphorus-specialty-chemicals/225747
Useful: YES

**A. Key points**
1. Products: acetone derivatives (isophorone, DAA, hexylene glycol) and phosphorus derivatives (P2S5, ZDDP, dithiophosphates).
2. Customer stickiness: approval cycles 1–4 years (lube additives 2–2.5 years); tolerance ±0.05% vs industry ±0.2%; repeat-customer ratio 93%.
3. 'Distribute first, manufacture later': import and sell for 5–7 years, build >50% market share at 5–6% EBITDA margin, then make in-house at ~15% EBITDA margin. Target: distribution share of sales 18% → 10%.
4. Moving up the value chain (acetone → DAA → isophorone; yellow phosphorus → P2S5 → ZDDP) raises realisation per kg → 30–35% revenue growth possible with single-digit volume growth (claim).
5. Red flag: sales +22% but receivables +41% (receivable days 71 → 83). FY25-26 EBITDA ₹287 cr vs operating cash flow ₹187 cr = 65% conversion (~35% not converted). Gemini wrote '~65% uncollected' — wrong way round.
6. One-off inventory gain ~₹25 cr in Q1 from raw-material price moves; normal gross margin 30–32%.
7. ESG/regulatory: 4 deaths in 3 years, 6 criminal cases against MD, plant shut ~55 days by pollution board, MIDC lease cancellation notice.
8. IPO: ₹500 cr issue, 84% (₹420 cr) OFS, only ₹80 cr fresh; planned capex ₹500–600 cr ≈ post-IPO net worth (fresh money covers only ~13–16% of capex).

**B. Rules**
- **R1. Sticky-customer specialty-chem filter**
  - Type: investing
  - Market: Indian specialty chemicals
  - Timeframe: annual
  - Entry: Prefer companies with repeat-customer revenue ≥ 90% (example 93%) and 1–4 year customer approval cycles
  - Stop: number not given
  - Exit: Gemini's exit (top client > 15%, repeat < 85%) is NOT in the source — treat as untested suggestion
  - Conditions: Customer-concentration threshold not given in source
  - Data needed: Annual report / DRHP disclosures
  - Testable: partly
  - Claim: number not given
  - Clarity: medium
- **R2. Distribute-first then manufacture margin expansion**
  - Type: investing
  - Market: Indian chemicals
  - Timeframe: multi-year
  - Entry: Company holds > 50% share in a niche via distribution (5–6% EBITDA) and is shifting to own manufacturing (~15% EBITDA); distribution share falling (18% → 10% target)
  - Stop: number not given
  - Exit: Re-rate when margin reaches ~15% or if capacity delayed (exit trigger not in source)
  - Conditions: number not given
  - Data needed: Segment revenue mix, EBITDA margin
  - Testable: partly
  - Claim: 30–35% revenue growth with single-digit volume growth
  - Clarity: medium
- **R3. Receivables-vs-sales red flag (fixed)**
  - Type: investing
  - Market: Indian equities
  - Timeframe: annual/quarterly
  - Entry: Avoid/exit when receivables growth ≈ 2x revenue growth (example 41% vs 22%), receivable days rising (71 → 83) and OCF/EBITDA falls (example 65%)
  - Stop: number not given
  - Exit: number not given
  - Conditions: Gemini's 'OCF/EBITDA < 35–40%' would NOT flag this very example (65%) — threshold must be tested, e.g. < 70%
  - Data needed: Revenue, receivables, OCF, EBITDA history
  - Testable: yes
  - Claim: Year-end sales pushing
  - Clarity: high
- **R4. Exclude one-off inventory gains**
  - Type: investing
  - Market: Indian chemicals
  - Timeframe: quarterly
  - Entry: Value on run-rate EBITDA excluding inventory gains/losses (example ₹25 cr Q1 gain); normal gross margin 30–32%
  - Stop: number not given
  - Exit: number not given
  - Conditions: number not given
  - Data needed: Quarterly results, raw-material prices
  - Testable: partly
  - Claim: number not given
  - Clarity: medium
- **R5. Safety/ESG exclusion**
  - Type: investing
  - Market: Indian manufacturers
  - Timeframe: event
  - Entry: Exclude or heavily discount when ≥ 3–4 fatalities in 3 years, multiple criminal cases on MD, pollution-board shutdown ≥ ~50 days, or lease-cancellation notice
  - Stop: number not given
  - Exit: Exit on fatal accident leading to shutdown/charges
  - Conditions: number not given
  - Data needed: News, exchange filings, PCB orders
  - Testable: partly
  - Claim: number not given
  - Clarity: high
- **R6. OFS-heavy IPO avoid**
  - Type: investing
  - Market: Indian IPOs
  - Timeframe: event
  - Entry: Avoid IPO / listing-day buy when OFS > 80% of issue (example 84%) and fresh money covers < 20% of planned capex (example ₹80 cr vs ₹500–600 cr)
  - Stop: number not given
  - Exit: number not given
  - Conditions: number not given
  - Data needed: RHP issue structure, post-listing returns
  - Testable: yes
  - Claim: number not given
  - Clarity: high

**C. Forecasts to track**
- Company target: distribution share 18% → 10%; manufacturing EBITDA ~15% (no date).

**D. Comment**
Strong forensic case study; receivables and OFS filters are directly testable on IPO/annual data.
Gemini invented exit thresholds and set an OCF/EBITDA cut-off that contradicts its own example — fixed above.

---

### Video 2: Sources for historical NSE equity data, past constituents and bid/ask depth? | TradingQnA (article) | tradingqna.com/t/sources-for-historical-nse-equity-data-past-constituents-and-bid-ask-depth/199882
Useful: PARTLY

**A. Key points**
1. Build a security master from daily bhavcopy plus NSE circulars for symbol, name and ISIN changes.
2. Delisted stock end date = last day it appears in bhavcopy.
3. Corporate actions (splits, bonuses, demergers) from NSE export/circulars; NSE gives no adjusted prices — compute your own.
4. Past Nifty membership must be rebuilt from half-yearly review and ad-hoc replacement press releases.
5. Daily bhavcopy volume ≠ sum of minute candles (includes pre-open auction, block deals, post-close session).
6. Historical bid/ask depth or tick/order-book data is not free — buy from NSE's data arm or record live.

**B. Rules**
- **R1. Survivorship-free back-test data**
  - Type: other
  - Market: India (NSE)
  - Timeframe: n/a
  - Entry: Before testing any rule above, use point-in-time constituents, delisted stocks and self-adjusted prices
  - Stop: number not given
  - Exit: number not given
  - Conditions: Do not compare daily volume with summed intraday volume
  - Data needed: Bhavcopy archive, NSE circulars, index press releases
  - Testable: no
  - Claim: number not given
  - Clarity: high

**C. Forecasts to track**
- None.

**D. Comment**
Not a trading rule, but essential for testing the screens in this bundle without survivorship/look-ahead bias.

---

### Video 3: Weekly Tidbits #15 | Zerodha Daily Brief (article) | thedailybrief.zerodha.com/p/weekly-tidbits-15
Useful: PARTLY

**A. Key points**
1. US proposed import duties up to 25% on goods from India and 13 other economies (textiles, machinery, chemicals).
2. Copper bounced > 4% on 27 Nov to above $12,300/t after an 11-month low.
3. Huawei plans HBM chips for AI (presentation in February) vs Samsung/SK Hynix.
4. Finance Ministry: departments must justify cost increases > 10% on capital projects > ₹5 cr.
5. SEBI proposes removing extra disclosure rules for foreign funds with large/concentrated stakes.
6. RBI moved 60 t of gold home (Apr–Sep 2026); 84% now stored domestically.
7. NSE got RBI approval for corporate-bond futures (after SEBI's October clearance).
8. Draft: rooftop solar users may be charged for exporting power; systems > 10 kW must include batteries by April 2028.
9. PNGRB: pipeline tariffs on 14% post-tax ROE. Hetero shipping generic lenacapavir to 3 African countries, 10 more planned.
10. NSEL released ₹1,950 cr (funded by 63 Moons) to ~5,700 investors; Adani Enterprises & Adani Power plan public bonds ≥ ₹2,000 cr.

**B. Rules**
- No rule given.

**C. Forecasts to track**
- Rooftop solar > 10 kW battery mandate by April 2028 (draft).
- Adani group public bond issues ≥ ₹2,000 cr (timing not given).

**D. Comment**
News digest. Gemini's three 'rules' are policy facts, not trading rules — not carried into the CSV.
Possible themes (14% regulated ROE for gas pipelines; battery storage) but no trade logic given.

---

### Video 4: Financials lead the way as Nifty ends in green near 25,700 despite steep RBI rate hike | Zerodha Aftermarket Report (article) | aftermarketreport.zerodha.com/p/financials-lead-the-way-as-nifty
Useful: PARTLY

**A. Key points**
1. RBI MPC raised repo by 50 bp to 6%; Nifty dipped to 25,460 right after, recovered to 25,800, closed green near 25,700; financials led.
2. Expected weekly move ~276 points (futures range 25,492–26,045); max call OI 27,000, max put OI 25,000; PCR 0.89 → 0.99.
3. Fear & Greed inputs include Nifty 500 vs 125-DMA and FII net index-futures positioning.
4. Back-test evaluation: judge strategies by slippage, costs, month/year consistency, out-of-sample results and max drawdown — not total points.

**B. Rules**
- **R1. Policy-shock dip recovery (observation to test)**
  - Type: intraday
  - Market: Nifty
  - Timeframe: event day
  - Entry: On a hawkish RBI surprise, note whether the first dip (here to 25,460) is bought back within the session
  - Stop: number not given
  - Exit: number not given
  - Conditions: Single observation; article gives no rule
  - Data needed: RBI policy dates, Nifty 1-min data
  - Testable: yes
  - Claim: Market recovered from 25,460 to 25,800
  - Clarity: low
- **R2. Expiry range from options expected move**
  - Type: options
  - Market: Nifty
  - Timeframe: weekly
  - Entry: Use ±expected move (example ±276 pts, 25,492–26,045) as range for the coming expiry
  - Stop: number not given
  - Exit: number not given
  - Conditions: PCR ~0.99
  - Data needed: ATM straddle, futures
  - Testable: yes
  - Claim: number not given
  - Clarity: medium

**C. Forecasts to track**
- Nifty expiry range 25,492–26,045 (expiry after this report; date not given).

**D. Comment**
Gemini called it useless; the expected-move range and evaluation checklist are useful for testing.

---

### Video 5: DCF based investment strategies | ValuePickr forum (article) | forum.valuepickr.com/t/dcf-based-investment-strategies/225982
Useful: PARTLY

**A. Key points**
1. Sustainable growth = average ROIC × average retention ratio.
2. Incremental ROIC = ΔNOPAT ÷ Δ(debt + equity − cash); incremental-ROIC growth = incremental ROIC × retention.
3. Observed growth = maximum selected historical growth rate; terminal value by Gordon growth, discounted to per-share intrinsic value.
4. Beta: unlever peer betas, take median, relever at target capital structure.
5. Waaree Renewable: −15% over 10 sessions, then +19% to ₹818 (hit 20% upper circuit) on a 120 MWp solar EPC order; then −4% to ₹792. Order book > ₹5,500 cr (> ₹3,300 cr solar EPC + BESS); management sees margins > 15%.

**B. Rules**
- **R1. Sustainable-growth cross-check for DCF**
  - Type: investing
  - Market: Equities
  - Timeframe: annual
  - Entry: Cap DCF growth input at avg ROIC × avg retention (and check vs incremental ROIC × retention)
  - Stop: number not given
  - Exit: number not given
  - Conditions: number not given
  - Data needed: NOPAT, invested capital, payout history
  - Testable: partly
  - Claim: number not given
  - Clarity: high
- **R2. Order-win surge after 10-day drawdown (rewritten)**
  - Type: swing
  - Market: Indian small/mid caps
  - Timeframe: daily/event
  - Entry: Event: fresh order announced after ≥ 15% fall in 10 sessions → measure next-day and 5-day returns before buying the surge
  - Stop: number not given (Gemini's '(transcript galat ho sakti hai)' is meaningless — source is an article)
  - Exit: Example cooled −4% next day
  - Conditions: number not given
  - Data needed: Order announcements, daily OHLC
  - Testable: yes
  - Claim: +19% surge, then −4% cooling
  - Clarity: low

**C. Forecasts to track**
- Waaree Renewable margins > 15% (management, no date).

**D. Comment**
Formulas are useful sanity checks. The Waaree 'setup' is one anecdote; chasing the upper circuit was followed by −4% — test before trusting.

---

### Video 6: MSMEs as Catalysts for Building a Resilient and Inclusive Economy – Address by Shri Sanjay Malhotra, Governor at the SME Finance & Investment Summit o | RBI speeches (article) | rbi.org.in/scripts/BS_SpeechesView.aspx?id=1593
Useful: PARTLY

**A. Key points**
1. MSME bank credit ~19% CAGR Sep 2021 → Sep 2026 (₹17.97 → ₹42.89 lakh cr; arithmetic checks).
2. MSME credit +27% YoY (12 months to Sep 2026) vs 19.4% for total bank credit.
3. From 1 Apr 2026 collateral-free limit for micro & small units ₹10 lakh → ₹20 lakh (₹25 lakh with good track record).
4. Account Aggregator enabled ~₹3.5 lakh cr loans in FY26; Budget 2026-27 SME Growth Fund ₹10,000 cr; CGS guarantee ceiling ₹5 cr → ₹10 cr.

**B. Rules**
- **R1. MSME-credit momentum theme (rewritten)**
  - Type: macro
  - Market: India (MSME lenders, small manufacturers)
  - Timeframe: quarterly
  - Entry: Overweight MSME-focused lenders/suppliers while MSME credit growth > total bank credit growth (27% vs 19.4% now)
  - Stop: number not given (Gemini's '8–10% trailing stop' is not in source)
  - Exit: Reduce when MSME credit growth falls below system credit growth
  - Conditions: Gemini's '> 25% YoY' trigger is its own number
  - Data needed: RBI sectoral credit data monthly
  - Testable: partly
  - Claim: number not given
  - Clarity: medium

**C. Forecasts to track**
- None.

**D. Comment**
Good macro data; the investment rule is Gemini's construction, not the Governor's.

---

### Video 7: Sources of Variation in India’s Foreign Exchange Reserves during April-September 2026 | RBI press releases (article) | rbi.org.in/scripts/BS_PressReleaseDisplay.aspx?prid=64094
Useful: PARTLY

**A. Key points**
1. Apr–Sep 2026 FX reserves: +$66.8 bn on BoP basis (vs −$6.4 bn a year ago); +$46.7 bn nominal (vs +$31.8 bn).
2. Valuation loss $20.1 bn (higher bond yields, lower gold) vs +$38.2 bn gain a year ago. Figures reconcile (66.8 − 20.1 = 46.7).

**B. Rules**
- No rule given.

**C. Forecasts to track**
- None.

**D. Comment**
Data only; Gemini's 'track BoP data' rule has no trigger — not a rule. Useful context: falling gold prices in 2026.

---

### Video 8: Developments in India’s Balance of Payments during the Second Quarter (July-September) of 2026-27 | RBI press releases (article) | rbi.org.in/scripts/BS_PressReleaseDisplay.aspx?prid=64095
Useful: PARTLY

**A. Key points**
1. Q2 FY27 CAD $19.2 bn = 2.0% of GDP (vs $18.8 bn, 2.1%).
2. Merchandise trade deficit $88.6 bn; net services $53.9 bn.
3. Net FDI $6.1 bn (vs $2.5 bn); FPI net +$0.3 bn (vs −$5.7 bn); reserves +$74.9 bn on BoP basis in Q2.

**B. Rules**
- **R1. CAD caution threshold (Gemini's numbers)**
  - Type: macro
  - Market: India
  - Timeframe: quarterly
  - Entry: Turn cautious on Indian equities/INR if CAD > 2.5–3.0% of GDP (threshold is Gemini's, not RBI's)
  - Stop: number not given
  - Exit: number not given
  - Conditions: Now 2.0% → no caution
  - Data needed: RBI BoP quarterly
  - Testable: partly
  - Claim: number not given
  - Clarity: low

**C. Forecasts to track**
- None.

**D. Comment**
Data only. The 2.5–3% CAD trigger is a common rule of thumb added by Gemini; test vs Nifty/INR returns.

---

### Video 9: Result: First Conversion/Switch Auction of State Government Securities | RBI press releases (article) | rbi.org.in/scripts/BS_PressReleaseDisplay.aspx?prid=64049
Useful: NO — SDL conversion/switch auction results (MP, Punjab, Rajasthan, TN, UP); no trading content.

---

### Video 10: Government Stock - Auction Results: Cut-off | RBI press releases (article) | rbi.org.in/scripts/BS_PressReleaseDisplay.aspx?prid=64055
Useful: NO — G-sec auction cut-offs (27 Nov 2026: 6.20% GS 2029, 6.57% GS 2033, 7.63% GS 2056, 7.50% SGrB 2056); data only, no rule.

---

### Video 11: Treasury Bills: Full Auction Result | RBI press releases (article) | rbi.org.in/scripts/BS_PressReleaseDisplay.aspx?prid=64040
Useful: NO — T-bill auction data only (25 Nov 2026 cut-off YTM: 91-day 5.8846%, 182-day 6.5288%, 364-day 6.6387%; notified ₹8,000/8,000/7,000 cr); no rule.

---

### Video 12: Fed policy jitters cap gains as Nifty fails to sustain above 26,100 | Zerodha Aftermarket Report (article) | aftermarketreport.zerodha.com/p/fed-policy-jitters-cap-gains-as-nifty
Useful: PARTLY

**A. Key points**
1. Nifty: 36-pt gap-down open at 25,885 → reclaimed 26,000 by 10:15 → high 26,140 at 11:30 → close 25,935.35.
2. Breadth: 1,176 up / 1,218 down of 2,433; 87 rose > 5%, 22 fell > 5%; avg Nifty 500 stock +0.37% vs index +0.21%.
3. Cash turnover ₹1.43 lakh cr (18% above 20-session median); delivery value 26% above norm.
4. Sectors: Consumer Durables +2.19%, Realty +2.03%, Chemicals +1.80%, Auto +1.02%; Media −0.98%, PSU Bank −0.35%, Pvt Bank −0.24%.
5. AMCA prototype: consortium (Bharat Forge, BEML, Data Patterns) lowest bidder — Data Patterns +9.61% on 7.1x volume (52-wk high), Bharat Forge +6.80% on 8.5x volume.
6. Adani Power −5.47% on 69x volume: GQG funds sold ~56 cr shares at ₹181.12 (~₹10,153 cr) in block deals.
7. FII net sold ₹10,230 cr; DII net bought ₹14,879 cr. India VIX −3.54% to 14.43; PCR 1.19 → 0.95 (call OI +39.6% vs put +10.6%); OI walls: puts 25,000, calls 27,000; biggest additions calls 26,300, puts 26,000.
8. USD/INR 92.54 (rupee +18 paise); WTI ~$82; gold ~$3,780.
9. EV retail Jan–Nov 32.1 lakh units = 10.4% of vehicles (7.9% last year); Nov record 3.45 lakh. JSW Steel Nov crude steel +16% YoY to 24.40 lakh t; India capacity use 90%.
10. L&T Energy GreenTech (51%) + Torrent Power (49%, ₹129.72 cr) JV for green hydrogen/ammonia, 10,000 t plant at Panipat. UPL withdrew restructuring.

**B. Rules**
- **R1. Defence order-win volume momentum (rewritten)**
  - Type: swing
  - Market: Indian defence stocks
  - Timeframe: daily/event
  - Entry: Buy on day of major defence order/L1 news if stock rises ≥ 5% on ≥ 7x average volume (examples 7.1x/+9.61%, 8.5x/+6.8%)
  - Stop: Gemini: previous day's low (not in source)
  - Exit: number not given
  - Conditions: Thresholds fitted to 2 examples
  - Data needed: Order news, daily OHLCV
  - Testable: yes
  - Claim: number not given
  - Clarity: medium
- **R2. Institutional block-dump avoid**
  - Type: swing
  - Market: Indian equities
  - Timeframe: event
  - Entry: Avoid/exit longs when a large holder sells via block deal and stock falls > 5% on > 50x volume (example GQG, 69x, −5.47%)
  - Stop: number not given
  - Exit: number not given (test 5/20-day returns after event)
  - Conditions: One example
  - Data needed: Block deal data, daily OHLCV
  - Testable: yes
  - Claim: number not given
  - Clarity: medium
- **R3. EV penetration > 10% theme**
  - Type: investing
  - Market: Indian autos/EV
  - Timeframe: monthly
  - Entry: Overweight EV-heavy autos/components while EV share of retail sales > 10% and monthly records continue
  - Stop: number not given
  - Exit: number not given
  - Conditions: Threshold from one data point (10.4%)
  - Data needed: Vahan monthly data
  - Testable: partly
  - Claim: number not given
  - Clarity: low
- **R4. Steel utilisation ≥ 90% + output growth**
  - Type: investing
  - Market: Indian steel
  - Timeframe: monthly
  - Entry: Buy primary steel makers when industry utilisation ≥ 90% and company crude output ≥ 15% YoY (example JSW +16%)
  - Stop: number not given
  - Exit: number not given
  - Conditions: Gemini thresholds from one data point
  - Data needed: JPC data, company production updates
  - Testable: partly
  - Claim: number not given
  - Clarity: low

**C. Forecasts to track**
- OI walls: support 25,000, resistance 27,000; new call writing at 26,300 (next expiry).

**D. Comment**
Rich data day. Gemini's rules are curve-fitted to single examples — keep only as event-study hypotheses. Green-JV rule dropped (no testable trigger).

---

### Video 13: Asia rebounds as US tariffs look milder than feared; Nifty edges up to close at 25,884 | Zerodha Aftermarket Report (article) | aftermarketreport.zerodha.com/p/asia-rebounds-as-us-tariffs-look
Useful: PARTLY

**A. Key points**
1. FII index futures: net selling; long share ~23% (i.e. ~77% short); retail/HNI ~66% long.
2. FIIs net buyers in cash for 18th straight session (₹5,843 cr provisional).
3. Volume breakouts: Prestige Estates, Action Construction Equipment, Jupiter Wagons at 10–22x usual volume on 52-week highs.
4. Schaeffler parent sold 6.5% stake via block deals at ~3% discount, with volume surge.
5. IT and realty led; consumer durables, FMCG, auto lagged.

**B. Rules**
- **R1. FII futures long-share sentiment (corrected)**
  - Type: positional
  - Market: Nifty
  - Timeframe: daily
  - Entry: Treat FII long share ~23% as BEARISH positioning (most contracts short), not bullish; contrarian signal when retail ~66% long
  - Stop: number not given
  - Exit: number not given
  - Conditions: Gemini read '>20% long' as bullish — illogical; test both directions
  - Data needed: NSE participant-wise OI daily
  - Testable: yes
  - Claim: number not given
  - Clarity: medium
- **R2. 10x volume at 52-week high breakout**
  - Type: swing
  - Market: Indian equities
  - Timeframe: daily
  - Entry: Buy when daily volume ≥ 10x average and close at a 52-week high (examples 10–22x)
  - Stop: number not given
  - Exit: number not given
  - Conditions: number not given
  - Data needed: Daily OHLCV
  - Testable: yes
  - Claim: number not given
  - Clarity: high
- **R3. Parent block sale at small discount (rewritten)**
  - Type: swing
  - Market: Indian MNC subsidiaries
  - Timeframe: event
  - Entry: Event: foreign parent sells stake via block at ≤ 3% discount with volume surge → test next 5/20-day returns
  - Stop: number not given
  - Exit: number not given
  - Conditions: Gemini's '4x volume' and 'MF buying' are not in source
  - Data needed: Block deals, daily OHLCV
  - Testable: yes
  - Claim: number not given
  - Clarity: low

**C. Forecasts to track**
- None.

**D. Comment**
The 10x-volume 52-week-high screen is clean. Gemini misread FII 23% long as bullish.

---

### Video 14: Auction of State Government Securities | RBI press releases (article) | rbi.org.in/scripts/BS_PressReleaseDisplay.aspx?prid=64060
Useful: PARTLY

**A. Key points**
1. SGS auction ₹21,200 cr on 1 Dec 2026 (Tuesday), E-Kuber; results 1 Dec, payment 2 Dec.
2. Non-competitive bids 10:30–11:00 am (retail via RBI Retail Direct); competitive 10:30–11:30 am.
3. Up to 10% of each stock reserved for non-competitive; single bid ≤ 1% of notified amount; minimum ₹10,000 and multiples.
4. SLR-eligible for banks; eligible for repo (ready forward).

**B. Rules**
- **R1. Retail SDL purchase via non-competitive bid**
  - Type: other
  - Market: India (state govt bonds)
  - Timeframe: event
  - Entry: Bid via RBI Retail Direct 10:30–11:00 am on auction day; min ₹10,000
  - Stop: number not given
  - Exit: Hold to maturity or sell in secondary market
  - Conditions: number not given
  - Data needed: RBI auction calendar
  - Testable: no
  - Claim: number not given
  - Clarity: high

**C. Forecasts to track**
- None.

**D. Comment**
Procedural; Gemini's bank-SLR 'rule' is not relevant to a retail trader and was dropped.

---

### Video 15: Cooling oil prices keep Nifty's winning momentum alive; Index closes above 25,250 | Zerodha Aftermarket Report (article) | aftermarketreport.zerodha.com/p/cooling-oil-prices-keep-niftys-winning
Useful: PARTLY

**A. Key points**
1. Fertiliser/chemical stocks rose on ~30x normal volume.
2. MTAR Technologies delivery % rose from usual ~20% to ~60% (delivery spike).

**B. Rules**
- **R1. 30x volume sector momentum**
  - Type: swing
  - Market: Indian equities
  - Timeframe: daily
  - Entry: Buy when stock rises on ≥ 30x average volume (fertiliser/chemicals example)
  - Stop: Gemini: previous day's low (not in source)
  - Exit: number not given
  - Conditions: number not given
  - Data needed: Daily OHLCV
  - Testable: yes
  - Claim: number not given
  - Clarity: low
- **R2. Delivery-% spike watch**
  - Type: swing
  - Market: Indian equities
  - Timeframe: daily
  - Entry: Flag when delivery % jumps from ~20% norm to ≥ 60%
  - Stop: number not given
  - Exit: number not given
  - Conditions: Direction filter not given
  - Data needed: NSE delivery data
  - Testable: yes
  - Claim: number not given
  - Clarity: medium

**C. Forecasts to track**
- None.

**D. Comment**
Two clean screens; stops/exits were added by Gemini, not the article.

---

### Video 16: Gold & Silver Are Crashing. Here's What Nobody Wants to Admit | brand me | gtw0hTvgFY8
Useful: PARTLY

**A. Key points**
1. Historical drawdowns: gold 34–49%, silver up to 58% or more from peaks.
2. Retail FOMO + margin leverage unwind violently when exchanges raise margins.
3. Opportunity cost: recoveries can take years or decades.
4. Headwinds: rising rates, strong local currency vs USD, industrial substitution away from expensive metal.

**B. Rules**
- **R1. Exchange margin-hike de-risk**
  - Type: futures
  - Market: Gold/silver (COMEX/MCX)
  - Timeframe: event
  - Entry: Cut leveraged precious-metal longs when exchange raises margins during a speculative run-up
  - Stop: number not given
  - Exit: number not given
  - Conditions: Size of margin hike not given
  - Data needed: CME/MCX margin-change history, prices
  - Testable: yes
  - Claim: Margin hikes trigger violent unwinds
  - Clarity: medium

**C. Forecasts to track**
- None.

**D. Comment**
Margin-hike dates are public — this is an easy event study. Drawdown base rates useful for position sizing.

---

### Video 17: 2027 Predictions से ₹1 करोड़ तक! Jai Madaan के साथ Anil Singhvi का धमाकेदार Rapid Fire | Zee Business | hm32UxQF9ew
Useful: NO — Astrology chat (2027 split into phases, Jan–Mar 'swinging' due to Mars/Jupiter retrograde); no testable market method.

---

### Video 18: 🔴Volume + PRICE ACTION Strategy 📊 ‼️Price action Mastery ‼️Pkr Trading | Pkr Trading | jfKzgbgUIlA
Useful: PARTLY

**A. Key points**
1. Price move is valid only with volume support; price up on low volume = weak/fake breakout.
2. Effort vs result: price move should match volume; big volume with little price move = weakness.
3. Wicks: upper wick then fall = resistance; lower wick then rise = support. Small body with equal wicks = confusion, avoid.
4. Bull power: candle dips first then closes above prior candle's high.
5. Trend: candles getting bigger must come with step-by-step rising volume; otherwise possible manipulation (same for downtrend).
6. At support: long lower wicks + strong volume = valid rejection; long wicks + small volume = fake, skip.
7. Breakout trade: breakout on high volume → pullback on falling volume to broken level → bullish reversal candle (e.g. pin bar) → go long. Works better in trending markets.

**B. Rules**
- **R1. Volume breakout, low-volume pullback, reversal-candle entry**
  - Type: swing
  - Market: Any market
  - Timeframe: any timeframe
  - Entry: Level broken on high volume; pullback to level on declining volume; enter long on bullish reversal candle (pin bar) at level
  - Stop: number not given
  - Exit: number not given
  - Conditions: Prefer trending market; volume thresholds not given
  - Data needed: OHLCV
  - Testable: partly
  - Claim: Higher accuracy in trends
  - Clarity: medium
- **R2. Support rejection needs volume**
  - Type: swing
  - Market: Any market
  - Timeframe: any
  - Entry: Long at support only if rejection candles (long lower wicks) come with strong volume; skip if volume small
  - Stop: number not given
  - Exit: number not given
  - Conditions: 'Strong' not quantified
  - Data needed: OHLCV
  - Testable: partly
  - Claim: Low-volume rejections often fail
  - Clarity: medium
- **R3. Avoid indecision candles**
  - Type: other
  - Market: Any market
  - Timeframe: any
  - Entry: Skip signals on candles with small body and nearly equal wicks
  - Stop: number not given
  - Exit: number not given
  - Conditions: number not given
  - Data needed: OHLC
  - Testable: yes
  - Claim: number not given
  - Clarity: medium

**C. Forecasts to track**
- None.

**D. Comment**
Standard VSA ideas, no numbers. To test, define e.g. 'high volume' = > 1.5x 20-bar average (my suggestion).

---

### Video 19: NIFTY 50 EXPIRY DAY! நாளை BIG MOVE வரப்போகுதா? 😱 | முக்கிய SUPPORT & RESISTANCE LEVELS | Next Generation Traders | kIEMA0BQ0iw
Useful: PARTLY

**A. Key points**
1. Tuesday = Nifty expiry day. Slight gap-down open near prior close; bullish engulfing mid-session; option premium hit 1:2 target; a 70-point premium target was possible.
2. Strong rise after 2:30 pm; 5-min chart gave confirmations; day close +222 pts (+0.87%).
3. Earlier gap-up at this year's all-time high turned into continuous selling.
4. Key level 25,993 ≈ 26,000 psychological resistance; selling from there should not sustain above the high.
5. Plan (15-min): if support holds, target '860' (likely 25,860); on gap-up, expect a pullback toward previous close for support; need a reversal candle (5- or 15-min) around '797' (likely 25,797).

**B. Rules**
- **R1. Gap-up pullback-to-prior-close reversal buy**
  - Type: intraday
  - Market: Nifty (options)
  - Timeframe: 5/15-min
  - Entry: After a gap-up, wait for pullback toward prior close (~25,797) and a 5- or 15-min bullish reversal candle
  - Stop: number not given
  - Exit: ~25,860 (transcript '860'); premium 1:2 or ~70 points
  - Conditions: Expiry day (Tuesday)
  - Data needed: Index 5/15-min OHLC
  - Testable: yes
  - Claim: number not given
  - Clarity: medium
- **R2. Short rejection at 26,000**
  - Type: intraday
  - Market: Nifty (options)
  - Timeframe: 5/15-min
  - Entry: Sell when price rejects 25,993–26,000 with a reversal candle
  - Stop: Above the day's high (implied)
  - Exit: Break of day low
  - Conditions: number not given
  - Data needed: Index 5/15-min OHLC
  - Testable: partly
  - Claim: number not given
  - Clarity: low

**C. Forecasts to track**
- Nifty expiry day (date not given, Tuesday): resistance 25,993/26,000, support ~25,797, upside target ~25,860.

**D. Comment**
Reasonable level-plus-reversal-candle plan; levels partly garbled (only last 3 digits heard).

---

### Video 20: IT Index 9 महीने के High पर, IT Stocks में तगड़ी खरीदारी क्यों? | Zee Business | nURwsRerjiI
Useful: NO — News only: US tech fell (Oracle −9.5%, AMD/Nvidia/Broadcom −7–8%, Intel/Micron/Microsoft −3–7%) on report OpenAI annualised revenue ~$50 bn in Nov, 20% below internal target; no rule.

---

### Video 21: Fed Meeting: Gold-Silver में भूचाल? Fed के फैसले से टूटेंगे भाव या आएगी तेजी | 25 bps Rate Hike | Zee Business | q6FXSUGjk8M
Useful: PARTLY

**A. Key points**
1. Profit booking in gold/silver before Fed meeting — traders avoid big positions into the event.
2. Expected 25 bp hike; probability of a larger hike only ~4% ('two basis points' heard — transcript may be wrong, likely 50 bp). Dovish statement would support metals.
3. MCX gold: support ₹1,25,000 (≈ $3,600), resistance ₹1,35,000 (≈ $3,900). MCX silver: support ₹1,52,000 (heard '1,520,000' — transcript may be wrong), resistance ₹1,65,000.
4. International silver: support '$2' (transcript may be wrong), resistance $50.

**B. Rules**
- **R1. Reduce precious-metal size before FOMC**
  - Type: futures
  - Market: MCX gold/silver
  - Timeframe: event
  - Entry: Book part profit / cut size before Fed decision
  - Stop: number not given
  - Exit: number not given
  - Conditions: Event uncertainty
  - Data needed: FOMC dates, MCX prices
  - Testable: yes
  - Claim: number not given
  - Clarity: medium

**C. Forecasts to track**
- MCX gold range ₹1,25,000–1,35,000; MCX silver ₹1,52,000–1,65,000 around the Dec 2026 Fed meeting.
- Fed hikes 25 bp (Dec 2026).

**D. Comment**
Event-risk sizing rule is simple and testable (metal volatility around FOMC). Several levels garbled.

---

### Video 22: सुपरट्रेंड & EMA का अद्भुत सेटअप|This Supertrend+EMA Strategy Works Fantastic|Supertrend & EMA Combo | Analyse with Rajesh | rbgPU1ySRAY
Useful: YES

**A. Key points**
1. Indicators: MA length 3 with source OHLC (OHLC4), MA length 12, Supertrend length 1 factor 1.
2. Long: Supertrend buy signal AND Supertrend line moves above the 12 MA AND 3 MA above Supertrend.
3. Short: Supertrend sell signal AND Supertrend moves below the 12 MA (once says '20 MA' — transcript may be wrong).
4. Signals while Supertrend stays on the wrong side of the 12 MA are skipped — the 12 MA 'protects'.
5. Exit when 3 MA crosses back through Supertrend; trailing stop at swing lows/highs.
6. Check higher timeframe first, trade lower; lower TF = more whipsaw. Example BTC on 4-hour: 4,000–5,000 point moves.

**B. Rules**
- **R1. Supertrend(1,1) + MA3(OHLC4) + MA12 long**
  - Type: swing
  - Market: Crypto (BTC) / any
  - Timeframe: 4-hour preferred
  - Entry: Supertrend flips buy AND Supertrend above MA12 AND MA3 above Supertrend
  - Stop: Trailing stop at swing low
  - Exit: MA3 crosses below Supertrend
  - Conditions: Confirm on higher timeframe
  - Data needed: OHLC
  - Testable: yes
  - Claim: Few trades fail without profit on 4h
  - Clarity: high
- **R2. Supertrend(1,1) + MA3 + MA12 short**
  - Type: swing
  - Market: Crypto (BTC) / any
  - Timeframe: 4-hour preferred
  - Entry: Supertrend flips sell AND Supertrend below MA12 AND MA3 below Supertrend
  - Stop: Trailing stop at swing high
  - Exit: MA3 crosses above Supertrend
  - Conditions: number not given
  - Data needed: OHLC
  - Testable: yes
  - Claim: number not given
  - Clarity: high

**C. Forecasts to track**
- None.

**D. Comment**
Fully parameterised and easy to code. Supertrend(1,1) is very sensitive — expect many trades; MA type (EMA/SMA) not specified.

---

### Video 23: Is This the Right Time to Invest? Sunil Singhania on Market Cycles, Corrections & Long-Term Gains | ET Now | tcag171Hi8M
Useful: PARTLY

**A. Key points**
1. Crises (Russia-Ukraine, COVID, energy spikes) were better entry points; markets bounce fast once events settle.
2. Expects Indian corporate profit growth back to 15–18% once supply/energy issues normalise.
3. Crude: every $10 rise widens India's CAD by ~$15 bn a year (Gemini wrote '$15' — missing 'bn') and adds inflation; hurts banks, infra, real estate; yields up.
4. IT and pharma defensive in crude/inflation shocks; +1–2% tailwind from rupee depreciation.
5. Themes: Middle East rebuilding, supply chains/pipelines away from Strait of Hormuz, renewables/solar.
6. Sell a small cap when: valuation above comfort, business misses expectations, or better use of capital. Portfolio churn 10–15% a year → average holding ≥ 5 years.

**B. Rules**
- **R1. Deploy in macro-shock corrections**
  - Type: investing
  - Market: Indian equities
  - Timeframe: multi-year
  - Entry: Add equity during geopolitical/pandemic-driven corrections
  - Stop: number not given
  - Exit: Hold 3–5 years
  - Conditions: Drawdown size not given
  - Data needed: Nifty history around shocks
  - Testable: partly
  - Claim: Outsized returns made in adversity
  - Clarity: low
- **R2. Crude-shock rotation to IT/pharma**
  - Type: macro
  - Market: India sectors
  - Timeframe: months
  - Entry: When crude and inflation spike, overweight IT and pharma; underweight banks/infra/realty
  - Stop: number not given
  - Exit: Rebalance when energy shock fades
  - Conditions: Crude-spike size not given
  - Data needed: Brent, sector indices
  - Testable: yes
  - Claim: INR depreciation adds 1–2% to IT/pharma
  - Clarity: medium
- **R3. Low-churn holding discipline**
  - Type: investing
  - Market: Indian equities
  - Timeframe: multi-year
  - Entry: Keep annual churn 10–15% (≈ 5+ year average holding)
  - Stop: number not given
  - Exit: Exit only on excess valuation, thesis failure, better opportunity
  - Conditions: number not given
  - Data needed: Portfolio turnover
  - Testable: partly
  - Claim: number not given
  - Clarity: medium

**C. Forecasts to track**
- Indian corporate profit growth returns to 15–18% (no date).

**D. Comment**
Crude-shock sector rotation is the most testable idea. Gemini's '$15 CAD' unit error fixed. Solar/Hormuz theme rule dropped (no trigger).

---

### Video 24: Gold-Silver Update: Gold Silver में बड़ी तेजी! Axis का नया Target, अब ₹1.32 लाख तक जाएगा सोना? | Zee Business | uT5l2QDSOLs
Useful: PARTLY

**A. Key points**
1. Axis Securities report dated 7 Dec 2026: MCX gold +3.8% last week, close heard as '₹1359' (transcript may be wrong); silver +6.1% to ₹1,62,101/kg.
2. Gold: key resistance heard '13,31,000' (likely ₹1,31,000 — transcript may be wrong); weekly close above → next ~'13,35,000'; stop below '13,25,000' (likely ₹1,25,000); trading target ₹1,32,000.
3. Silver: resistance ₹1,69,000; weekly close above → ~₹1,79,000; stop below ₹1,50,000; targets heard '₹1,62,000' and ₹1,66,000.
4. Gold close and target conflict in transcript (target ₹1.32 lakh vs any close near ₹1.36 lakh) — check report.

**B. Rules**
- **R1. Weekly-close-above-resistance breakout (MCX metals)**
  - Type: positional
  - Market: MCX gold/silver
  - Timeframe: weekly
  - Entry: Buy after weekly close above resistance (silver ₹1,69,000; gold ~₹1,31,000 — transcript unclear)
  - Stop: Silver below ₹1,50,000; gold below ~₹1,25,000
  - Exit: Silver ₹1,79,000 after breakout; report targets gold ₹1,32,000, silver ₹1,66,000
  - Conditions: number not given
  - Data needed: MCX weekly OHLC
  - Testable: yes
  - Claim: number not given
  - Clarity: medium

**C. Forecasts to track**
- Axis (7 Dec 2026): MCX gold ₹1,32,000, silver ₹1,66,000; silver ₹1,79,000 if weekly close > ₹1,69,000.

**D. Comment**
Clear weekly-close breakout logic, but gold numbers are garbled — verify from the Axis report before use.

---

### Video 25: Stocks In News : AU Small Finance, Fortis Healthcare, BEML समेत किन शेयरों में रहेगा Action? | Zee Business | w9x_nvsvOok
Useful: PARTLY

**A. Key points**
1. IPO final-day subscription: watch QIB portion > 100x and retail demand.
2. QIP with floor price at a premium to market price (size ₹4,000–6,000 cr mentioned).
3. Promoter share-swap to buy ~99.2% of a subsidiary plus preferential issue earmarked for debt reduction.
4. Large defence consortium orders (fighter jets, heavy equipment) involving PSUs (BEML).

**B. Rules**
- **R1. QIB > 100x IPO subscription**
  - Type: swing
  - Market: Indian IPOs
  - Timeframe: listing
  - Entry: Apply / track listing when QIB portion > 100x on final day
  - Stop: number not given
  - Exit: number not given
  - Conditions: Retail threshold not given
  - Data needed: IPO subscription data, listing returns
  - Testable: yes
  - Claim: number not given
  - Clarity: medium
- **R2. QIP priced at premium to market**
  - Type: swing
  - Market: Indian equities
  - Timeframe: event
  - Entry: Event: QIP floor/issue price at premium to CMP → test post-issue returns
  - Stop: number not given
  - Exit: number not given
  - Conditions: Gemini's entry/exit vague
  - Data needed: QIP data, prices
  - Testable: yes
  - Claim: number not given
  - Clarity: low
- **R3. Promoter swap + preferential for debt reduction**
  - Type: investing
  - Market: Indian equities
  - Timeframe: event
  - Entry: Event: promoter swaps ~99% subsidiary into listed co and infuses fresh capital to cut debt → test returns
  - Stop: number not given
  - Exit: number not given
  - Conditions: Related-party risk
  - Data needed: Announcements, balance sheet
  - Testable: partly
  - Claim: number not given
  - Clarity: low

**C. Forecasts to track**
- None.

**D. Comment**
Gemini rules were vague tracking ideas; rewritten as event studies. QIB > 100x is the only crisp threshold.

---

### Video 26: TRC New Rules: विदेशी निवेशकों को बड़ी राहत, क्या बढ़ेगा FIIs का भरोसा? | Feroze Azeez | Zee Business | wA3ML0_iY_w
Useful: NO — Tax-policy discussion (pre-2017 investments protected from indirect-transfer changes; TRC/documents for treaty relief; Tiger Global/Flipkart ₹15,000 cr case); no trading rule.

---

### Video 27: Stock In Action : बाजार की सुस्ती में किन शेयरों में तगड़ा Action? Coforge, Wockhardt समेत 12 Stocks | Zee Business | wv38yP4NGtc
Useful: PARTLY

**A. Key points**
1. Contra IT call (likely Coforge) up ~54% from 2 Jun to 2 Dec; IT was at 'lifetime-low valuations' when recommended.
2. Birlasoft +9% from ₹276; Tata Elxsi +10% ('opening hero'); Tanla Platforms +5–6%; another pick still −25–26% despite buyback.
3. Pharma 'guru stock' (likely Wockhardt) recommended 4 Sep, ~+30%; minimum target ₹5,000, don't sell there — review.
4. Warned on SpiceJet at QIP (18 Sep 2024) — now hitting lower circuits; negative on Hitachi Energy (AI-stock pressure), capital-market stocks, FirstCry.
5. Asymmetry argument: losers cost 25–50%, winners can give 500–1,000%.

**B. Rules**
- **R1. Contra sector buy at lifetime-low valuations**
  - Type: investing
  - Market: Indian sectors (IT example)
  - Timeframe: months
  - Entry: Buy sector leaders when sector valuation is at multi-year/lifetime low and sentiment is very negative
  - Stop: number not given
  - Exit: number not given
  - Conditions: Valuation metric/threshold not given
  - Data needed: Sector P/E history
  - Testable: yes
  - Claim: IT pick +54% in 6 months
  - Clarity: low

**C. Forecasts to track**
- Wockhardt (likely) target ≥ ₹5,000 (no date).

**D. Comment**
Mostly a scorecard of past calls (selection bias). Only the contra-valuation idea generalises.

---

### Video 28: The ONLY VWAP Strategy You Need to Master Intraday (Full Blueprint) | Divya Biharini Das | yKT_bTG9XaI
Useful: YES

**A. Key points**
1. VWAP = volume-weighted 'fair value'; price returning to VWAP often meets volume again.
2. Day filter: watch first 4–6 candles (5/15-min). If VWAP is flat and price circles it → range day: no directional trades (option-selling day).
3. Condition 1: VWAP must be directional (sloped). Condition 2: price breaks VWAP, then retests it with a strong candle closing near its high (long) / low (short).
4. Long entry above retest candle's high, stop at its low; short entry below its low, stop at its high. Alternative: entry on break of swing high, stop at swing low.
5. Targets = levels; exit by trailing stop.
6. If the first stop-loss hits, no re-entry for 10–15 min and treat the day as sideways (max one SL per day implied).
7. Example Nifty: ~506-point one-way move from ~25,180 (transcript garbled). Anchored VWAP can be used for swing/positional option selling (no details).

**B. Rules**
- **R1. VWAP slope + break-and-retest**
  - Type: intraday
  - Market: Nifty / liquid stocks
  - Timeframe: 5-min or 15-min
  - Entry: VWAP sloped after first 4–6 candles; price breaks VWAP and retests with strong candle (close near extreme); buy above its high (short below its low)
  - Stop: Retest candle's low (long) / high (short)
  - Exit: Next levels; trail stop
  - Conditions: Skip day if VWAP flat; stop trading after first SL
  - Data needed: Intraday OHLCV, VWAP
  - Testable: yes
  - Claim: High win rate on first entry
  - Clarity: high
- **R2. Flat-VWAP no-trade day filter**
  - Type: intraday
  - Market: Nifty
  - Timeframe: 5/15-min
  - Entry: If VWAP flat during first 4–6 candles with price around it → no directional trades
  - Stop: number not given
  - Exit: number not given
  - Conditions: Slope threshold not given
  - Data needed: Intraday VWAP
  - Testable: partly
  - Claim: number not given
  - Clarity: medium

**C. Forecasts to track**
- None.

**D. Comment**
Clear, codeable entry/stop; needs a numeric definition of 'flat' VWAP slope. Workshop promotion excluded.

---

### Video 29: The Best Volume Profile Strategy (That Actually Works) | Jesse Rogers | Casper Trading | z3Qn3fBoe2I
Useful: PARTLY

**A. Key points**
1. Point of control (POC) = price with most volume — key for entries/exits.
2. Low-volume nodes (LVN) = little resistance → fast moves; high-volume nodes (HVN) = areas to watch.
3. A failed P-shaped profile leaves a thin low-volume area below → quick drop possible. (Gemini gave no point-by-point notes.)

**B. Rules**
- **R1. Failed P-profile short through LVN**
  - Type: intraday
  - Market: Any liquid market
  - Timeframe: session profile
  - Entry: When a P-shaped profile fails (price falls below POC and bears control it), short
  - Stop: number not given
  - Exit: Through the LVN toward the next HVN (implied)
  - Conditions: Definitions of 'failure' not given
  - Data needed: Volume profile per session
  - Testable: partly
  - Claim: number not given
  - Clarity: low

**C. Forecasts to track**
- None.

**D. Comment**
Gemini summary is thin; rule rewritten with implied target. Needs the video for exact triggers.

---

## 1. Top 10 most promising rules
1. **VWAP slope + break-and-retest, one SL per day** (Video 28) — Precise entry/stop with a day-type filter — codeable on 5-min data.
2. **Supertrend(1,1) + MA3(OHLC4) + MA12** (Video 22) — Every parameter given; easy to back-test on any market.
3. **10x volume at 52-week high** (Video 13) — Simple, objective breakout screen with clear examples.
4. **Receivables growth ≈ 2x sales + falling OCF/EBITDA red flag** (Video 1) — Forensic filter that would have caught the case study; fixed Gemini's wrong threshold.
5. **OFS > 80% IPO avoid** (Video 1) — Objective from RHP data; tests IPO quality.
6. **High-volume breakout → low-volume pullback → reversal candle** (Video 18) — Classic setup with clear sequence; only volume thresholds needed.
7. **Institutional block-dump (> 50x vol, > 5% fall) avoid** (Video 12) — Public block-deal data makes an easy event study.
8. **Weekly close above resistance in MCX metals** (Video 24) — Clean weekly trigger with defined stop and target.
9. **De-risk precious metals on exchange margin hikes** (Video 16) — Margin-change dates are public; tests a well-known unwind effect.
10. **Crude-shock rotation to IT/pharma** (Video 23) — Macro rule testable with Brent and sector index history.

## 2. CSV
```csv
packet,video_id,title,rule,type,market,timeframe,entry,stop,exit,conditions,data_needed,testable,claim,clarity
Packet_2026-12-10_04,forum.valuepickr.com/t/prasol-chemicals-ltd-acetone-and-phosphorus-specialty-chemicals/225747,Prasol Chemicals Ltd – Acetone and phosphorus specialty chemicals,Sticky-customer specialty-chem filter,investing,Indian specialty chemicals,annual,Prefer companies with repeat-customer revenue ≥ 90% (example 93%) and 1–4 year customer approval cycles,number not given,"Gemini's exit (top client > 15%, repeat < 85%) is NOT in the source — treat as untested suggestion",Customer-concentration threshold not given in source,Annual report / DRHP disclosures,partly,number not given,medium
Packet_2026-12-10_04,forum.valuepickr.com/t/prasol-chemicals-ltd-acetone-and-phosphorus-specialty-chemicals/225747,Prasol Chemicals Ltd – Acetone and phosphorus specialty chemicals,Distribute-first then manufacture margin expansion,investing,Indian chemicals,multi-year,Company holds > 50% share in a niche via distribution (5–6% EBITDA) and is shifting to own manufacturing (~15% EBITDA); distribution share falling (18% → 10% target),number not given,Re-rate when margin reaches ~15% or if capacity delayed (exit trigger not in source),number not given,"Segment revenue mix, EBITDA margin",partly,30–35% revenue growth with single-digit volume growth,medium
Packet_2026-12-10_04,forum.valuepickr.com/t/prasol-chemicals-ltd-acetone-and-phosphorus-specialty-chemicals/225747,Prasol Chemicals Ltd – Acetone and phosphorus specialty chemicals,Receivables-vs-sales red flag (fixed),investing,Indian equities,annual/quarterly,"Avoid/exit when receivables growth ≈ 2x revenue growth (example 41% vs 22%), receivable days rising (71 → 83) and OCF/EBITDA falls (example 65%)",number not given,number not given,"Gemini's 'OCF/EBITDA < 35–40%' would NOT flag this very example (65%) — threshold must be tested, e.g. < 70%","Revenue, receivables, OCF, EBITDA history",yes,Year-end sales pushing,high
Packet_2026-12-10_04,forum.valuepickr.com/t/prasol-chemicals-ltd-acetone-and-phosphorus-specialty-chemicals/225747,Prasol Chemicals Ltd – Acetone and phosphorus specialty chemicals,Exclude one-off inventory gains,investing,Indian chemicals,quarterly,Value on run-rate EBITDA excluding inventory gains/losses (example ₹25 cr Q1 gain); normal gross margin 30–32%,number not given,number not given,number not given,"Quarterly results, raw-material prices",partly,number not given,medium
Packet_2026-12-10_04,forum.valuepickr.com/t/prasol-chemicals-ltd-acetone-and-phosphorus-specialty-chemicals/225747,Prasol Chemicals Ltd – Acetone and phosphorus specialty chemicals,Safety/ESG exclusion,investing,Indian manufacturers,event,"Exclude or heavily discount when ≥ 3–4 fatalities in 3 years, multiple criminal cases on MD, pollution-board shutdown ≥ ~50 days, or lease-cancellation notice",number not given,Exit on fatal accident leading to shutdown/charges,number not given,"News, exchange filings, PCB orders",partly,number not given,high
Packet_2026-12-10_04,forum.valuepickr.com/t/prasol-chemicals-ltd-acetone-and-phosphorus-specialty-chemicals/225747,Prasol Chemicals Ltd – Acetone and phosphorus specialty chemicals,OFS-heavy IPO avoid,investing,Indian IPOs,event,Avoid IPO / listing-day buy when OFS > 80% of issue (example 84%) and fresh money covers < 20% of planned capex (example ₹80 cr vs ₹500–600 cr),number not given,number not given,number not given,"RHP issue structure, post-listing returns",yes,number not given,high
Packet_2026-12-10_04,tradingqna.com/t/sources-for-historical-nse-equity-data-past-constituents-and-bid-ask-depth/199882,"Sources for historical NSE equity data, past constituents and bid/ask depth?",Survivorship-free back-test data,other,India (NSE),n/a,"Before testing any rule above, use point-in-time constituents, delisted stocks and self-adjusted prices",number not given,number not given,Do not compare daily volume with summed intraday volume,"Bhavcopy archive, NSE circulars, index press releases",no,number not given,high
Packet_2026-12-10_04,aftermarketreport.zerodha.com/p/financials-lead-the-way-as-nifty,"Financials lead the way as Nifty ends in green near 25,700 despite steep RBI rate hike",Policy-shock dip recovery (observation to test),intraday,Nifty,event day,"On a hawkish RBI surprise, note whether the first dip (here to 25,460) is bought back within the session",number not given,number not given,Single observation; article gives no rule,"RBI policy dates, Nifty 1-min data",yes,"Market recovered from 25,460 to 25,800",low
Packet_2026-12-10_04,aftermarketreport.zerodha.com/p/financials-lead-the-way-as-nifty,"Financials lead the way as Nifty ends in green near 25,700 despite steep RBI rate hike",Expiry range from options expected move,options,Nifty,weekly,"Use ±expected move (example ±276 pts, 25,492–26,045) as range for the coming expiry",number not given,number not given,PCR ~0.99,"ATM straddle, futures",yes,number not given,medium
Packet_2026-12-10_04,forum.valuepickr.com/t/dcf-based-investment-strategies/225982,DCF based investment strategies,Sustainable-growth cross-check for DCF,investing,Equities,annual,Cap DCF growth input at avg ROIC × avg retention (and check vs incremental ROIC × retention),number not given,number not given,number not given,"NOPAT, invested capital, payout history",partly,number not given,high
Packet_2026-12-10_04,forum.valuepickr.com/t/dcf-based-investment-strategies/225982,DCF based investment strategies,Order-win surge after 10-day drawdown (rewritten),swing,Indian small/mid caps,daily/event,Event: fresh order announced after ≥ 15% fall in 10 sessions → measure next-day and 5-day returns before buying the surge,number not given (Gemini's '(transcript galat ho sakti hai)' is meaningless — source is an article),Example cooled −4% next day,number not given,"Order announcements, daily OHLC",yes,"+19% surge, then −4% cooling",low
Packet_2026-12-10_04,rbi.org.in/scripts/BS_SpeechesView.aspx?id=1593,"MSMEs as Catalysts for Building a Resilient and Inclusive Economy – Address by Shri Sanjay Malhotra, Governor at the SME Finance & Investment Summit o",MSME-credit momentum theme (rewritten),macro,"India (MSME lenders, small manufacturers)",quarterly,Overweight MSME-focused lenders/suppliers while MSME credit growth > total bank credit growth (27% vs 19.4% now),number not given (Gemini's '8–10% trailing stop' is not in source),Reduce when MSME credit growth falls below system credit growth,Gemini's '> 25% YoY' trigger is its own number,RBI sectoral credit data monthly,partly,number not given,medium
Packet_2026-12-10_04,rbi.org.in/scripts/BS_PressReleaseDisplay.aspx?prid=64095,Developments in India’s Balance of Payments during the Second Quarter (July-September) of 2026-27,CAD caution threshold (Gemini's numbers),macro,India,quarterly,"Turn cautious on Indian equities/INR if CAD > 2.5–3.0% of GDP (threshold is Gemini's, not RBI's)",number not given,number not given,Now 2.0% → no caution,RBI BoP quarterly,partly,number not given,low
Packet_2026-12-10_04,aftermarketreport.zerodha.com/p/fed-policy-jitters-cap-gains-as-nifty,"Fed policy jitters cap gains as Nifty fails to sustain above 26,100",Defence order-win volume momentum (rewritten),swing,Indian defence stocks,daily/event,"Buy on day of major defence order/L1 news if stock rises ≥ 5% on ≥ 7x average volume (examples 7.1x/+9.61%, 8.5x/+6.8%)",Gemini: previous day's low (not in source),number not given,Thresholds fitted to 2 examples,"Order news, daily OHLCV",yes,number not given,medium
Packet_2026-12-10_04,aftermarketreport.zerodha.com/p/fed-policy-jitters-cap-gains-as-nifty,"Fed policy jitters cap gains as Nifty fails to sustain above 26,100",Institutional block-dump avoid,swing,Indian equities,event,"Avoid/exit longs when a large holder sells via block deal and stock falls > 5% on > 50x volume (example GQG, 69x, −5.47%)",number not given,number not given (test 5/20-day returns after event),One example,"Block deal data, daily OHLCV",yes,number not given,medium
Packet_2026-12-10_04,aftermarketreport.zerodha.com/p/fed-policy-jitters-cap-gains-as-nifty,"Fed policy jitters cap gains as Nifty fails to sustain above 26,100",EV penetration > 10% theme,investing,Indian autos/EV,monthly,Overweight EV-heavy autos/components while EV share of retail sales > 10% and monthly records continue,number not given,number not given,Threshold from one data point (10.4%),Vahan monthly data,partly,number not given,low
Packet_2026-12-10_04,aftermarketreport.zerodha.com/p/fed-policy-jitters-cap-gains-as-nifty,"Fed policy jitters cap gains as Nifty fails to sustain above 26,100",Steel utilisation ≥ 90% + output growth,investing,Indian steel,monthly,Buy primary steel makers when industry utilisation ≥ 90% and company crude output ≥ 15% YoY (example JSW +16%),number not given,number not given,Gemini thresholds from one data point,"JPC data, company production updates",partly,number not given,low
Packet_2026-12-10_04,aftermarketreport.zerodha.com/p/asia-rebounds-as-us-tariffs-look,"Asia rebounds as US tariffs look milder than feared; Nifty edges up to close at 25,884",FII futures long-share sentiment (corrected),positional,Nifty,daily,"Treat FII long share ~23% as BEARISH positioning (most contracts short), not bullish; contrarian signal when retail ~66% long",number not given,number not given,Gemini read '>20% long' as bullish — illogical; test both directions,NSE participant-wise OI daily,yes,number not given,medium
Packet_2026-12-10_04,aftermarketreport.zerodha.com/p/asia-rebounds-as-us-tariffs-look,"Asia rebounds as US tariffs look milder than feared; Nifty edges up to close at 25,884",10x volume at 52-week high breakout,swing,Indian equities,daily,Buy when daily volume ≥ 10x average and close at a 52-week high (examples 10–22x),number not given,number not given,number not given,Daily OHLCV,yes,number not given,high
Packet_2026-12-10_04,aftermarketreport.zerodha.com/p/asia-rebounds-as-us-tariffs-look,"Asia rebounds as US tariffs look milder than feared; Nifty edges up to close at 25,884",Parent block sale at small discount (rewritten),swing,Indian MNC subsidiaries,event,Event: foreign parent sells stake via block at ≤ 3% discount with volume surge → test next 5/20-day returns,number not given,number not given,Gemini's '4x volume' and 'MF buying' are not in source,"Block deals, daily OHLCV",yes,number not given,low
Packet_2026-12-10_04,rbi.org.in/scripts/BS_PressReleaseDisplay.aspx?prid=64060,Auction of State Government Securities,Retail SDL purchase via non-competitive bid,other,India (state govt bonds),event,"Bid via RBI Retail Direct 10:30–11:00 am on auction day; min ₹10,000",number not given,Hold to maturity or sell in secondary market,number not given,RBI auction calendar,no,number not given,high
Packet_2026-12-10_04,aftermarketreport.zerodha.com/p/cooling-oil-prices-keep-niftys-winning,"Cooling oil prices keep Nifty's winning momentum alive; Index closes above 25,250",30x volume sector momentum,swing,Indian equities,daily,Buy when stock rises on ≥ 30x average volume (fertiliser/chemicals example),Gemini: previous day's low (not in source),number not given,number not given,Daily OHLCV,yes,number not given,low
Packet_2026-12-10_04,aftermarketreport.zerodha.com/p/cooling-oil-prices-keep-niftys-winning,"Cooling oil prices keep Nifty's winning momentum alive; Index closes above 25,250",Delivery-% spike watch,swing,Indian equities,daily,Flag when delivery % jumps from ~20% norm to ≥ 60%,number not given,number not given,Direction filter not given,NSE delivery data,yes,number not given,medium
Packet_2026-12-10_04,gtw0hTvgFY8,Gold & Silver Are Crashing. Here's What Nobody Wants to Admit,Exchange margin-hike de-risk,futures,Gold/silver (COMEX/MCX),event,Cut leveraged precious-metal longs when exchange raises margins during a speculative run-up,number not given,number not given,Size of margin hike not given,"CME/MCX margin-change history, prices",yes,Margin hikes trigger violent unwinds,medium
Packet_2026-12-10_04,jfKzgbgUIlA,🔴Volume + PRICE ACTION Strategy 📊 ‼️Price action Mastery ‼️Pkr Trading,"Volume breakout, low-volume pullback, reversal-candle entry",swing,Any market,any timeframe,Level broken on high volume; pullback to level on declining volume; enter long on bullish reversal candle (pin bar) at level,number not given,number not given,Prefer trending market; volume thresholds not given,OHLCV,partly,Higher accuracy in trends,medium
Packet_2026-12-10_04,jfKzgbgUIlA,🔴Volume + PRICE ACTION Strategy 📊 ‼️Price action Mastery ‼️Pkr Trading,Support rejection needs volume,swing,Any market,any,Long at support only if rejection candles (long lower wicks) come with strong volume; skip if volume small,number not given,number not given,'Strong' not quantified,OHLCV,partly,Low-volume rejections often fail,medium
Packet_2026-12-10_04,jfKzgbgUIlA,🔴Volume + PRICE ACTION Strategy 📊 ‼️Price action Mastery ‼️Pkr Trading,Avoid indecision candles,other,Any market,any,Skip signals on candles with small body and nearly equal wicks,number not given,number not given,number not given,OHLC,yes,number not given,medium
Packet_2026-12-10_04,kIEMA0BQ0iw,NIFTY 50 EXPIRY DAY! நாளை BIG MOVE வரப்போகுதா? 😱 | முக்கிய SUPPORT & RESISTANCE LEVELS,Gap-up pullback-to-prior-close reversal buy,intraday,Nifty (options),5/15-min,"After a gap-up, wait for pullback toward prior close (~25,797) and a 5- or 15-min bullish reversal candle",number not given,"~25,860 (transcript '860'); premium 1:2 or ~70 points",Expiry day (Tuesday),Index 5/15-min OHLC,yes,number not given,medium
Packet_2026-12-10_04,kIEMA0BQ0iw,NIFTY 50 EXPIRY DAY! நாளை BIG MOVE வரப்போகுதா? 😱 | முக்கிய SUPPORT & RESISTANCE LEVELS,"Short rejection at 26,000",intraday,Nifty (options),5/15-min,"Sell when price rejects 25,993–26,000 with a reversal candle",Above the day's high (implied),Break of day low,number not given,Index 5/15-min OHLC,partly,number not given,low
Packet_2026-12-10_04,q6FXSUGjk8M,Fed Meeting: Gold-Silver में भूचाल? Fed के फैसले से टूटेंगे भाव या आएगी तेजी | 25 bps Rate Hike,Reduce precious-metal size before FOMC,futures,MCX gold/silver,event,Book part profit / cut size before Fed decision,number not given,number not given,Event uncertainty,"FOMC dates, MCX prices",yes,number not given,medium
Packet_2026-12-10_04,rbgPU1ySRAY,सुपरट्रेंड & EMA का अद्भुत सेटअप|This Supertrend+EMA Strategy Works Fantastic|Supertrend & EMA Combo,"Supertrend(1,1) + MA3(OHLC4) + MA12 long",swing,Crypto (BTC) / any,4-hour preferred,Supertrend flips buy AND Supertrend above MA12 AND MA3 above Supertrend,Trailing stop at swing low,MA3 crosses below Supertrend,Confirm on higher timeframe,OHLC,yes,Few trades fail without profit on 4h,high
Packet_2026-12-10_04,rbgPU1ySRAY,सुपरट्रेंड & EMA का अद्भुत सेटअप|This Supertrend+EMA Strategy Works Fantastic|Supertrend & EMA Combo,"Supertrend(1,1) + MA3 + MA12 short",swing,Crypto (BTC) / any,4-hour preferred,Supertrend flips sell AND Supertrend below MA12 AND MA3 below Supertrend,Trailing stop at swing high,MA3 crosses above Supertrend,number not given,OHLC,yes,number not given,high
Packet_2026-12-10_04,tcag171Hi8M,"Is This the Right Time to Invest? Sunil Singhania on Market Cycles, Corrections & Long-Term Gains",Deploy in macro-shock corrections,investing,Indian equities,multi-year,Add equity during geopolitical/pandemic-driven corrections,number not given,Hold 3–5 years,Drawdown size not given,Nifty history around shocks,partly,Outsized returns made in adversity,low
Packet_2026-12-10_04,tcag171Hi8M,"Is This the Right Time to Invest? Sunil Singhania on Market Cycles, Corrections & Long-Term Gains",Crude-shock rotation to IT/pharma,macro,India sectors,months,"When crude and inflation spike, overweight IT and pharma; underweight banks/infra/realty",number not given,Rebalance when energy shock fades,Crude-spike size not given,"Brent, sector indices",yes,INR depreciation adds 1–2% to IT/pharma,medium
Packet_2026-12-10_04,tcag171Hi8M,"Is This the Right Time to Invest? Sunil Singhania on Market Cycles, Corrections & Long-Term Gains",Low-churn holding discipline,investing,Indian equities,multi-year,Keep annual churn 10–15% (≈ 5+ year average holding),number not given,"Exit only on excess valuation, thesis failure, better opportunity",number not given,Portfolio turnover,partly,number not given,medium
Packet_2026-12-10_04,uT5l2QDSOLs,"Gold-Silver Update: Gold Silver में बड़ी तेजी! Axis का नया Target, अब ₹1.32 लाख तक जाएगा सोना?",Weekly-close-above-resistance breakout (MCX metals),positional,MCX gold/silver,weekly,"Buy after weekly close above resistance (silver ₹1,69,000; gold ~₹1,31,000 — transcript unclear)","Silver below ₹1,50,000; gold below ~₹1,25,000","Silver ₹1,79,000 after breakout; report targets gold ₹1,32,000, silver ₹1,66,000",number not given,MCX weekly OHLC,yes,number not given,medium
Packet_2026-12-10_04,w9x_nvsvOok,"Stocks In News : AU Small Finance, Fortis Healthcare, BEML समेत किन शेयरों में रहेगा Action?",QIB > 100x IPO subscription,swing,Indian IPOs,listing,Apply / track listing when QIB portion > 100x on final day,number not given,number not given,Retail threshold not given,"IPO subscription data, listing returns",yes,number not given,medium
Packet_2026-12-10_04,w9x_nvsvOok,"Stocks In News : AU Small Finance, Fortis Healthcare, BEML समेत किन शेयरों में रहेगा Action?",QIP priced at premium to market,swing,Indian equities,event,Event: QIP floor/issue price at premium to CMP → test post-issue returns,number not given,number not given,Gemini's entry/exit vague,"QIP data, prices",yes,number not given,low
Packet_2026-12-10_04,w9x_nvsvOok,"Stocks In News : AU Small Finance, Fortis Healthcare, BEML समेत किन शेयरों में रहेगा Action?",Promoter swap + preferential for debt reduction,investing,Indian equities,event,Event: promoter swaps ~99% subsidiary into listed co and infuses fresh capital to cut debt → test returns,number not given,number not given,Related-party risk,"Announcements, balance sheet",partly,number not given,low
Packet_2026-12-10_04,wv38yP4NGtc,"Stock In Action : बाजार की सुस्ती में किन शेयरों में तगड़ा Action? Coforge, Wockhardt समेत 12 Stocks",Contra sector buy at lifetime-low valuations,investing,Indian sectors (IT example),months,Buy sector leaders when sector valuation is at multi-year/lifetime low and sentiment is very negative,number not given,number not given,Valuation metric/threshold not given,Sector P/E history,yes,IT pick +54% in 6 months,low
Packet_2026-12-10_04,yKT_bTG9XaI,The ONLY VWAP Strategy You Need to Master Intraday (Full Blueprint),VWAP slope + break-and-retest,intraday,Nifty / liquid stocks,5-min or 15-min,VWAP sloped after first 4–6 candles; price breaks VWAP and retests with strong candle (close near extreme); buy above its high (short below its low),Retest candle's low (long) / high (short),Next levels; trail stop,Skip day if VWAP flat; stop trading after first SL,"Intraday OHLCV, VWAP",yes,High win rate on first entry,high
Packet_2026-12-10_04,yKT_bTG9XaI,The ONLY VWAP Strategy You Need to Master Intraday (Full Blueprint),Flat-VWAP no-trade day filter,intraday,Nifty,5/15-min,If VWAP flat during first 4–6 candles with price around it → no directional trades,number not given,number not given,Slope threshold not given,Intraday VWAP,partly,number not given,medium
Packet_2026-12-10_04,z3Qn3fBoe2I,The Best Volume Profile Strategy (That Actually Works),Failed P-profile short through LVN,intraday,Any liquid market,session profile,"When a P-shaped profile fails (price falls below POC and bears control it), short",number not given,Through the LVN toward the next HVN (implied),Definitions of 'failure' not given,Volume profile per session,partly,number not given,low
```

ALL VIDEOS DONE: 29
