# Packet_2026-12-02_07 — Answer

Notes: '(transcript may be wrong)' marks numbers that look misheard. 'derived' = calculated from numbers in the video, not said by speaker. CLAIM = speaker's statistic, to be tested.

### Video 1: Master Options Chain Analysis Using Open Interest (Beginner Friendly) | The Trading School | 1K5VzZbs8Yg
Useful: PARTLY

**A. Key points**
1. Source = Gemini notes; numbers below checked against Gemini's own point-by-point section.
2. High put OI strike = support; high call OI strike = resistance (index options, Nifty example).
3. Only ATM and OTM strikes are used; ITM OI is ignored.
4. Option sellers: sell OTM strikes beyond the strongest OI barrier and earn theta while price stays inside.
5. Change in OI (fresh addition at a strike) is used to confirm that a level is strengthening before selling.
6. Option buyers: do NOT use OI; buy ATM strikes on other signals; avoid overnight holding.
7. Example numbers: support 25,700 (put OI ~155k), resistance 26,000 (call OI ~193k), ~38k OI added at 25,700 during the day.
8. Example says Nifty 'around 20,569' - this cannot be right if levels are 25,700/26,000 (Gemini/transcript may be wrong; probably ~25,8xx).
9. CORRECTION: Gemini's rule thresholds '>100,000 contracts', '2 consecutive days of positive OI change', 'stop at level +/-100 pts' and '>30,000 contracts' do NOT appear in its own video summary - treat them as Gemini inventions, not speaker rules (number not given by speaker).
10. Unit of OI (contracts vs lots vs shares) not given.

**B. Rules**
- **R1. Sell OTM call above the strongest call-OI strike (resistance)**
  - Type: options · Market: Nifty index options · Timeframe: intraday to weekly expiry
  - Entry: Find highest call OI among ATM+OTM strikes; when that strike's OI is rising (positive change in OI), sell CE at that strike or next OTM above it
  - Stop: Speaker: number not given. Testable version: spot closes above the resistance strike (Gemini's +100 pts is unverified)
  - Exit: Hold to expiry for theta, or exit when OI at the strike starts falling (unwinding)
  - Conditions: Ignore ITM OI; Gemini thresholds (>100k OI, 2 days positive change) are unverified - test as parameters
  - Data needed: Strike-wise OI and change-in-OI history (daily or intraday), spot, option premiums
  - Testable: partly · Claim: CLAIM: max-OI strikes act as strong barriers · Clarity: medium
- **R2. Sell OTM put below the strongest put-OI strike (support)**
  - Type: options · Market: Nifty index options · Timeframe: intraday to weekly expiry
  - Entry: Find highest put OI among ATM+OTM strikes; when its OI is rising, sell PE at that strike or next OTM below
  - Stop: Speaker: number not given. Testable version: spot closes below the support strike
  - Exit: Hold to expiry or exit on put OI unwinding at that strike
  - Conditions: Same as call rule (mirror)
  - Data needed: Strike-wise OI and change-in-OI history, spot, option premiums
  - Testable: partly · Claim: CLAIM: max put-OI strike holds as support · Clarity: medium
- **R3. Change-in-OI confirmation filter before option selling**
  - Type: options · Market: Nifty index options · Timeframe: intraday
  - Entry: Only sell at a level after fresh OI is added at that strike during the day (video example: ~38k added at 25,700)
  - Stop: n/a (filter)
  - Exit: n/a (filter)
  - Conditions: Gemini's '>30,000 contracts' cut-off is a generalisation of the one example - test several thresholds
  - Data needed: Intraday strike-wise OI snapshots
  - Testable: partly · Claim: CLAIM: rising OI = strengthening level · Clarity: medium
- **R4. Option buyers ignore OI; buy ATM only; no overnight**
  - Type: options · Market: Nifty index options · Timeframe: intraday
  - Entry: Buy ATM CE/PE on a non-OI signal (signal not given)
  - Stop: number not given
  - Exit: Same day exit (no overnight)
  - Conditions: OI not to be used for buying
  - Data needed: Intraday option prices
  - Testable: no · Claim: none · Clarity: low

**C. Forecasts to track**
- None.

**D. Comment**
Standard OI support/resistance idea; the only specific numbers (155k/193k/38k OI) are one-day examples. Gemini added thresholds that the video did not give, and the '20,569' spot level contradicts the 25,700-26,000 strikes. Weakness: max-OI levels move every day (writers roll), so a backtest needs point-in-time option-chain data, not end-of-expiry OI.

### Video 2: SMA-Based Swing Trading Strategy | Complete Backtest | joshiQuant | 8XkJ3ZKPQBA
Useful: YES

**A. Key points**
1. Idea: buy low, sell high on index using 200-day SMA (daily chart).
2. Entry: every day Nifty closes below its 200 SMA, buy a fixed rupee amount of a Nifty 50 ETF (index spot cannot be bought). Check at ~3:25 PM (said '1525 / 3:25') and buy if price is below 200 SMA.
3. Repeat buy each day it stays below; no buy on days above 200 SMA.
4. Exit: each lot is sold separately at +10% from its own buy price; no averaging, no stop-loss.
5. Backtest: data from 1 Jan 2015 to present; ₹10,000 per buy; target input 0.1 (=10%); amount, %, SMA length are user inputs.
6. Tested on Nifty and Bank Nifty; also on stocks (which stocks: number not given; 'four' mentioned).
7. CLAIM: ~34-35% XIRR after charges vs ~14-15% XIRR for a Nifty SIP over same years.
8. CLAIM: win rate 100% (no stop-loss), ~1,100-1,200 trades, average holding ~100 days (~3.5 months).
9. Charges heard as '29 lakh i.e. about ₹30,000' and net profit '₹1 lakh' over ~10 years (transcript may be wrong).
10. Few/no trades in 2021 (market far above 200 SMA); best years 2020 (Covid) and 2022.
11. Stocks version: ~36% XIRR; charges ₹25 per trade for ETF vs ~₹50 for stocks; impact of higher charges ~0.5-1% XIRR.
12. CLAIM: tuning SMA length / target % could reach ~40% XIRR.

**B. Rules**
- **R1. 200-SMA dip-buy ladder on index ETF, each lot exits at +10%**
  - Type: positional · Market: Nifty 50 ETF, Bank Nifty ETF (also stocks) · Timeframe: daily
  - Entry: At ~3:25 PM, if index is below its 200-day SMA, buy fixed amount (₹10,000 in test) of ETF; repeat every such day
  - Stop: none (no stop-loss)
  - Exit: Sell each lot individually when it is +10% above its own buy price
  - Conditions: No new buys while above 200 SMA; parameters (amount, %, SMA length) adjustable
  - Data needed: Daily OHLC of Nifty/BankNifty and ETF 2015-now; charges ₹25/order (₹50 for stocks)
  - Testable: yes · Claim: CLAIM: ~34-35% XIRR (36% stocks), 100% win, ~1,100-1,200 trades, ~100-day average hold · Clarity: high

**C. Forecasts to track**
- None (as of video: no entries in current year because Nifty far above 200 SMA).

**D. Comment**
Clear, fully testable rule. Weakness: XIRR is on deployed cash only - idle cash and the max capital needed in long falls (unbounded ladder) are ignored, so it is not comparable to SIP XIRR; 100% win just means losers are still open (needs mark-to-market and a 2008-style deep bear test). '₹1 lakh net profit' vs '35% XIRR' looks inconsistent - recheck.

### Video 3: Don't Buy EV Stocks Until You Watch This! (Complete Value Chain) | Sadhan | 9iPI3Jmam_w
Useful: PARTLY

**A. Key points**
1. EV cost split (IEA): battery pack 35-40%, motor 5-10%, power electronics 5-10%, rest of vehicle 40-50%; 'EV economics = battery economics'.
2. LFP is cheapest per kWh; NMC costlier but higher energy density (used in premium cars, e.g. Tata's Agratas for JLR).
3. More than half of batteries are LFP.
4. China: ~80% of cell manufacturing; 85-90% of cathode and anode; >98% of LFP cathode material and cell production; graphite and lithium processed there.
5. Cell makers: Reliance target ~40 GWh, aiming 100 GWh. Amara Raja (heard 'Hamara Raja') 2 GWh now, 16 GWh by FY30, first plant live Q2 FY27. Waaree (heard 'Vari BS') mainly for BESS: 3.5 GWh FY27, 20 GWh FY28.
6. Export angle: US FEOC rule - no tax credit for batteries sourced from China; creates need for ex-China qualified suppliers, India as alternate base.
7. Battery cell = 10 components (cathode active material, Al foil collector, anode, etc.).
8. Sudeep Pharma: battery-grade iron phosphate (LFP precursor) plant at Dahej, completion expected April 2027, phase-1 capacity 25,000 MT; engaged with 42+ customers; ~700 MT in last month; does NOT make cathode active material.
9. Himadri Speciality: LFP cathode active material; heard '2000 MTPA' and 'phase one 40 MTPA by FY29' (transcript may be wrong - likely 40,000 MTPA); commissioning Q3 FY27; phase-1 capex ₹1,125 cr (later said ₹1,150 cr); FY29 first full year; long-term 2 lakh MT LFP CAM (= ~100 GWh).
10. GFCL EV: aims to supply 70% of battery value via anode and cathode starting materials; capex ~₹2,300 cr in FY27, ₹6,000 cr cumulative by FY28 (~₹3,700 cr more in FY28); target asset turnover ~2x, EBITDA margin >25%; full potential by FY29; also LiPF6 salts.
11. Hindalco (heard 'Halco'): USD 100 mn battery foil facility, 25,000 t, supports ~100 GWh of cells.
12. Another company (name not given): battery-grade Al foil capex ₹25 cr; 2-3 domestic customers onboarded (May 2026 concall).
13. Anode: natural graphite cheaper, synthetic higher, silicon-carbon emerging/costly; one company invested in Sicona Battery Technologies for next-gen anode (investor name not given).

**B. Rules**
- **R1. EV battery theme: prefer Indian ex-China material suppliers with capacity milestones (FEOC export angle)**
  - Type: investing · Market: Indian stocks (Sudeep Pharma, Himadri, GFCL, Hindalco, Amara Raja, Waaree, Reliance) · Timeframe: multi-year (FY27-FY29)
  - Entry: number not given (no price/valuation trigger); speaker: 'double down when the theme matures' (2026)
  - Stop: number not given
  - Exit: number not given
  - Conditions: Track commissioning on time and customer qualifications; FY29 = first full year for Himadri/GFCL
  - Data needed: Capacity/capex timelines, concall notes, revenue vs capex
  - Testable: partly · Claim: CLAIM: 2026 is the year EV gets smoother · Clarity: low
- **R2. Capex-to-revenue check for battery material plants**
  - Type: investing · Market: Indian stocks (GFCL, Himadri) · Timeframe: annual
  - Entry: Estimate peak revenue = capex x target asset turnover (~2x) and EBITDA = revenue x >25%; compare with market cap
  - Stop: n/a
  - Exit: n/a
  - Conditions: Only once plant is commissioned (FY28-FY29)
  - Data needed: Capex, asset turnover, EBITDA margin guidance
  - Testable: partly · Claim: CLAIM: ~2x asset turnover, >25% EBITDA margin · Clarity: medium

**C. Forecasts to track**
- Amara Raja first cell plant live in Q2 FY27 (Jul-Sep 2026) - check if done; 16 GWh by FY30.
- Waaree: 3.5 GWh FY27, 20 GWh FY28.
- Reliance: ~40 GWh, aiming 100 GWh (date not given).
- Sudeep Pharma Dahej plant complete by April 2027 (25,000 MT phase 1).
- Himadri: commissioning Q3 FY27 (Oct-Dec 2026); FY29 first full year; 2 lakh MT long term (date not given).
- GFCL: ₹6,000 cr cumulative capex by FY28; full earnings potential FY29.
- Speaker: 2026 is the year EV adoption gets smoother.

**D. Comment**
Useful map of who makes what in the LFP chain, with capacity dates to track. No price, valuation or entry rule. Several capacity numbers are garbled (Himadri '40 MTPA', ₹1,125 vs ₹1,150 cr). Weakness: capacity announcements are not profits - qualification by global cell makers is the real risk.

### Video 4: Opening Range Breakout Strategy Backtested on Nifty | 6+ Years of Data | ORB Part 1 | Trading with Groww | A0PszCOfm5s
Useful: YES

**A. Key points**
1. Data: Nifty, Jan 2020 to Sep 2026, 1,668 sessions, 1-minute candles. Results in index points (no costs/slippage mentioned).
2. Opening range (OR) = high/low of first 5, 15, 30 or 60 minutes. Signals use 1-min CLOSE beyond OR high (long) / OR low (short).
3. Stop = opposite OR boundary, triggered on 1-min close beyond it; no target; exit 3:29 PM; max 1 trade/day.
4. Initial breakout results: 5-min 1,664 trades, about -742 pts; 15-min better (number not given); 30-min about +6,739 pts, win ~49%; 60-min best: win ~51%, profit factor 1.16 (total ≈ 8,346 pts on 1,579 trades - derived from the split below).
5. Retest entry: after breakout, wait for a 1-min close back inside OR, then enter on a 1-min close beyond the SAME side again; stop = opposite boundary; exit 3:29 PM. 5-min retest ≈ +6,101 pts (vs -742 on first breakout). 30-min retest gave most points; 60-min retest highest win rate but fewer points.
6. Reversal entry: after breakout and return inside, enter on 1-min close beyond the OPPOSITE boundary; stop = the first-broken boundary; exit 3:29 PM.
7. How often a reversal follows the first breakout: 5-min 53%, 15-min 42%, 30-min 32%, 60-min 22%.
8. Reversal results: 5-min 883 trades ≈ 4,069 pts; 15-min ≈ 4,030; 30-min ≈ 2,889; 60-min ≈ 2,955 pts, win ~52%, only 342 trades.
9. Chosen setups: 60-min for breakout, 30-min for retest, 5-min for reversal; filter rule: each setup must keep at least 500 trades.
10. OR size % = (OR high - OR low) / day's open x 100 (example 100/22,450 = 0.45%). Split at 0.5%.
11. 60-min breakout: OR ≤0.5% → 731 trades ≈ 892 pts; OR >0.5% → 848 trades ≈ 7,454 pts (54% of trades, 89% of points). Of >0.5%: entry before 12:00 → 648 trades ≈ 7,021 pts; 12:00 or later → 200 trades ≈ 433 pts.
12. 30-min retest: OR ≤0.5% → 857 trades ≈ 6,291 pts; OR >0.5% → 524 trades ≈ 1,045 pts. Of ≤0.5%: retest entry within 60 min of first breakout → 713 trades ≈ 6,487 pts; later → 144 trades ≈ -196 pts.
13. 5-min reversal: entry before 12:00 → 599 trades ≈ 5,424 pts; after 12:00 ≈ -1,355 pts; win ~44% in both groups.
14. Part 2 (next video) will test option structures for each setup.

**B. Rules**
- **R1. Base ORB (first breakout) - comparison of 5/15/30/60-min ranges**
  - Type: intraday · Market: Nifty (index; futures/options to trade) · Timeframe: 1-min candles, OR 5/15/30/60 min
  - Entry: Long: 1-min close above OR high; short: 1-min close below OR low; max 1 trade/day
  - Stop: Opposite OR boundary, on 1-min close beyond it
  - Exit: 3:29 PM, no target
  - Conditions: none
  - Data needed: Nifty 1-min OHLC Jan 2020-Sep 2026 (1,668 sessions)
  - Testable: yes · Claim: CLAIM: 5-min -742 pts (1,664 trades); 30-min +6,739 pts win 49%; 60-min win 51%, PF 1.16 · Clarity: high
- **R2. 60-min ORB breakout, filtered: OR >0.5% of open AND entry before 12:00**
  - Type: intraday · Market: Nifty · Timeframe: 1-min candles, 60-min OR (ends 10:15 AM)
  - Entry: 1-min close beyond 60-min OR high/low, only if (OR high-low)/open >0.5% and signal before 12:00
  - Stop: Opposite OR boundary on 1-min close
  - Exit: 3:29 PM
  - Conditions: OR size >0.5%; time <12:00; 1 trade/day
  - Data needed: Nifty 1-min OHLC Jan 2020-Sep 2026 (1,668 sessions)
  - Testable: yes · Claim: CLAIM: 648 trades ≈ +7,021 pts (~84% of unfiltered points with <half the trades) · Clarity: high
- **R3. 30-min ORB retest, filtered: OR ≤0.5% AND re-break within 60 min of first breakout**
  - Type: intraday · Market: Nifty · Timeframe: 1-min candles, 30-min OR
  - Entry: After first breakout, a 1-min close back inside OR, then 1-min close beyond the same boundary again; enter in original direction
  - Stop: Opposite OR boundary on 1-min close
  - Exit: 3:29 PM
  - Conditions: OR size ≤0.5% of open; retest entry ≤60 min after first breakout (time counted from first breakout)
  - Data needed: Nifty 1-min OHLC Jan 2020-Sep 2026 (1,668 sessions)
  - Testable: yes · Claim: CLAIM: 713 trades ≈ +6,487 pts; later entries 144 trades ≈ -196 pts · Clarity: high
- **R4. 5-min ORB reversal (failed breakout), filtered: entry before 12:00**
  - Type: intraday · Market: Nifty · Timeframe: 1-min candles, 5-min OR
  - Entry: After first breakout and a 1-min close back inside, enter opposite direction on 1-min close beyond the other boundary
  - Stop: The first-broken boundary (other side of OR) on 1-min close
  - Exit: 3:29 PM
  - Conditions: Entry time before 12:00 (time of reversal entry)
  - Data needed: Nifty 1-min OHLC Jan 2020-Sep 2026 (1,668 sessions)
  - Testable: yes · Claim: CLAIM: 599 trades ≈ +5,424 pts, win ~44%; after-noon entries ≈ -1,355 pts; 53% of 5-min breakouts reverse · Clarity: high
- **R5. Generic ORB retest (all ranges, unfiltered)**
  - Type: intraday · Market: Nifty · Timeframe: 1-min candles, OR 5/15/30/60
  - Entry: Breakout → 1-min close back inside → 1-min close beyond same side again
  - Stop: Opposite boundary
  - Exit: 3:29 PM
  - Conditions: 1 trade/day
  - Data needed: Nifty 1-min OHLC Jan 2020-Sep 2026 (1,668 sessions)
  - Testable: yes · Claim: CLAIM: 5-min retest ≈ +6,101 pts; 30-min retest highest points; 60-min highest win rate · Clarity: high
- **R6. Generic ORB reversal (all ranges, unfiltered)**
  - Type: intraday · Market: Nifty · Timeframe: 1-min candles, OR 5/15/30/60
  - Entry: Breakout → back inside → 1-min close beyond opposite side; trade opposite
  - Stop: First-broken boundary
  - Exit: 3:29 PM
  - Conditions: 1 trade/day
  - Data needed: Nifty 1-min OHLC Jan 2020-Sep 2026 (1,668 sessions)
  - Testable: yes · Claim: CLAIM: 5-min 883 trades ≈ 4,069 pts; 15-min ≈ 4,030; 30-min ≈ 2,889; 60-min ≈ 2,955 pts win ~52% (342 trades) · Clarity: high

**C. Forecasts to track**
- None (Part 2 to test option structures).

**D. Comment**
Best video in the packet: exact, reproducible rules with trade counts. New: the 0.5% OR-size split works opposite ways (big range for breakout, small range for retest) and the noon cut-off. Weakness: filters chosen on the same 2020-2026 data (in-sample, no walk-forward), results in points with no costs/slippage - ~1,600 trades x even 1-2 pts cost would erase the 5-15-min versions.

### Video 5: Only 3 Companies in the World Have This Tech | India's HVDC Boom | SOIC | Afvnr2MgINk
Useful: PARTLY

**A. Key points**
1. HVDC needed because big solar/wind sites are 900-1,200 km from consumption centres (e.g. Khavda-Nagpur ~1,200 km); 800 kV HVDC cheaper with lower losses than 765 kV AC over long distance.
2. Govt wants to double HVDC to 66 GW by FY32; long-dated order-cycle business.
3. Transmission developers: regulated, 35-year annuity tariff, capped ROE.
4. Tier 1 terminal OEMs (Hitachi Energy, GE Vernova, Siemens Energy; BHEL as consortium partner making transformers and thyristor valves locally): EBITDA 16-27%.
5. Tier 2 scarce components (reactors, bushings): EBIT 25-36%; Q Power 28% (later 28.6%), order book ₹2,010 cr.
6. Tier 3 inputs (winding wire, CTC, power semiconductors - mostly imported): EBIT 7-21%; KSH International 6.8%.
7. EPC (towers, lines): EBIT 8-12%; towers/conductors have no entry barrier. Subsea DC cable made by only 3-4 companies worldwide.
8. Entry barriers: terminals and valves very high; 800 kV DC bushings - very few factories (Yash High Voltage does not make 800 kV); air-core reactors need 3-5 year OEM audit; Transformers & Rectifiers trying to qualify converter transformers within 18 months; CTC medium.
9. Hitachi Energy India: EBIT 16%, lost last two HVDC bids, revenue heard ₹2,500 cr (transcript may be wrong).
10. GE Vernova T&D: growth 32%, EBIT 27% (best among MNC peers), order book ₹33-34k cr after Barmer-South Kalamb HVDC win (LoA 3 Nov); largest order book in industry.
11. GE Vernova catalysts: 26 GW HVDC links in execution; management expects 4-5 HVDC awards in next 12-24 months; ₹75-80k cr pipeline, ~50% addressable; double power transformer capacity by Q4 2028; data centres 1.57 GW → +8 GW.
12. Siemens Energy India: order book ~₹19,000 cr, no LCC (VSC only), exports 28% of revenue, service revenue ~₹1,200 cr (~30%), nuclear upside (India target 100 GW by 2047).
13. One unnamed company: order backlog ~₹13,500 cr, 56% transmission / 44% power generation equipment.

**B. Rules**
- **R1. HVDC value chain: prefer high-barrier tiers (terminal OEM, 800 kV components) over EPC/towers**
  - Type: investing · Market: Indian listed stocks (GE Vernova T&D, Hitachi Energy, Siemens Energy, Q Power, etc.) · Timeframe: multi-year
  - Entry: number not given (no valuation/price trigger)
  - Stop: number not given
  - Exit: number not given
  - Conditions: Margins: components 25-36% EBIT, OEM 16-27% EBITDA vs EPC 8-12%; barrier = qualification/audit years
  - Data needed: Segment margins, order books, HVDC award list
  - Testable: partly · Claim: CLAIM: high-barrier tiers keep higher margins · Clarity: medium
- **R2. HVDC award (LoA) as catalyst - event study on the winning OEM**
  - Type: investing · Market: Indian stocks · Timeframe: event (days-weeks)
  - Entry: Buy winner after LoA announcement (exact timing not given)
  - Stop: number not given
  - Exit: number not given
  - Conditions: Order size vs existing order book
  - Data needed: HVDC award dates, stock prices
  - Testable: partly · Claim: none · Clarity: low

**C. Forecasts to track**
- India HVDC capacity to 66 GW by FY32 (govt target).
- GE Vernova mgmt: 4-5 HVDC awards in 12-24 months (≈ by late 2027-2028); transformer capacity doubled by Q4 2028.
- Transformers & Rectifiers: converter-transformer qualification within ~18 months.
- Data centre power 1.57 GW → +8 GW (date not given).

**D. Comment**
Good margin-by-tier map and barrier list; useful for stock selection, not for timing. Weakness: no valuation - high-barrier stocks may already price this in; several figures garbled (Hitachi revenue). Bias: 'unique tech' story with no downside case (award delays, execution).

### Video 6: I Backtested Mahesh Kaushik Swing Trading Strategy on 7 Years of Data — Real Results | Quant Yogi | BnBz9qsfVZw
Useful: YES

**A. Key points**
1. Portfolio test: ₹10 lakh capital, ₹20,000 per transaction (capital / 50).
2. Indicators: 20-day high (blue) and 20-day low (red) channel; can be changed to 25-day.
3. Entry (as transcribed): after stock touches 20-day low, wait for it to reach 20-day high again → buy. Second entry: if it again touches 20-day low and then 20-day high.
4. FIFO version: exit all lots together at target % from average price (e.g. 10%). LIFO version (used): each lot has its own target.
5. Case 0 (original): target 6% per lot, no averaging (no re-entry until exit), no stop. Avg hold ~79-80 days; accuracy 100% (stuck trades never sold); Sharpe 1.27; max DD 28% (Covid), ~15% in 2025; CAGR ~19-20%.
6. Case 1: averaging allowed with minimum 10% gap between buys, target 15% per lot (LIFO). CAGR ~25%, max DD ~31% (2025 DD 20%).
7. Case 2: Case 1 + time stop: exit any trade held 365 days. CAGR ~22.5%, max DD ~28%, accuracy 85%.
8. CLAIM: 22% CAGR on ₹10 lakh for 10 years → ₹73 lakh (7.3x) - arithmetic correct (1.22^10 ≈ 7.30).

**B. Rules**
- **R1. 20-day channel swing (Case 0): touch 20D low, then buy at 20D high; +6% target, no stop**
  - Type: swing · Market: Indian stocks (universe not given) · Timeframe: daily
  - Entry: Buy when price returns to 20-day high after touching 20-day low; ₹20,000 per trade of ₹10 lakh
  - Stop: none
  - Exit: +6% from entry
  - Conditions: One open position per stock
  - Data needed: Daily OHLC of stock universe (universe not given), ~7 years incl. 2020
  - Testable: yes · Claim: CLAIM: CAGR ~20%, max DD 28%, Sharpe 1.27, avg hold ~80 days · Clarity: medium
- **R2. 20-day channel with averaging (Case 1): 2nd buy ≥10% lower, +15% per lot (LIFO)**
  - Type: swing · Market: Indian stocks · Timeframe: daily
  - Entry: Same entry; second entry on a repeat 20D low → 20D high cycle, only if ≥10% below first buy
  - Stop: none
  - Exit: Each lot +15% from its own price
  - Conditions: Min gap 10% between averaging buys
  - Data needed: Daily OHLC of stock universe (universe not given), ~7 years incl. 2020
  - Testable: yes · Claim: CLAIM: CAGR ~25%, max DD ~31% · Clarity: medium
- **R3. Case 1 + 365-day time stop (Case 2)**
  - Type: swing · Market: Indian stocks · Timeframe: daily
  - Entry: Same as Case 1
  - Stop: Time stop: exit after 365 days held
  - Exit: Each lot +15% or day 365
  - Conditions: Min 10% averaging gap
  - Data needed: Daily OHLC of stock universe (universe not given), ~7 years incl. 2020
  - Testable: yes · Claim: CLAIM: CAGR ~22.5%, max DD ~28%, accuracy 85% · Clarity: medium

**C. Forecasts to track**
- None.

**D. Comment**
Useful because it shows how a no-stop strategy's '100% accuracy' turns into 85% once a 365-day time stop is added. Weakness: stock universe and selection date not given (survivorship bias likely); entry wording partly lost in transcript; 7 years is mostly a bull market.

### Video 7: Natural Gas Sector Analysis | Understanding CNG & LNG complete Supply Chain | Yadnya Investment Academy | DtOJlOkbWXU
Useful: PARTLY

**A. Key points**
1. India gas: ~55% domestic production, ~45% imported as LNG (FY22; '34 BCM' heard for production).
2. LNG import sources: Qatar ~46% (was ~80% 4-5 years ago), UAE ~13%, Nigeria ~11%.
3. Domestic: ~66% offshore (costly), ~33% onshore; Oil India ~9%; Assam ~10%; Rajasthan also produces; KG basin ~30% (speaker unsure).
4. LNG terminal example: Hazira 5 MTPA; others Dabhol, Ennore (heard 'Indore').
5. GAIL is the largest pipeline owner; network ~19,000 km after commissioning.
6. City gas: ~98% of areas already allotted; exclusivity period ends → any player can enter (MGL Mumbai exclusivity ending soon) = competition risk.
7. Gas share of India energy mix ~6.3-6.7% vs global ~24%; govt target 15%.
8. Consumption: fertiliser largest (APM gas for priority sectors), city gas ~17%, power ~16.5% and falling (plants shut due to high gas prices).

**B. Rules**
- **R1. City-gas exclusivity expiry = margin/competition risk; check expiry date before buying CGD stock**
  - Type: investing · Market: Indian CGD stocks (MGL, IGL, Gujarat Gas) · Timeframe: multi-year
  - Entry: number not given
  - Stop: number not given
  - Exit: number not given
  - Conditions: Exclusivity end date of each geographic area
  - Data needed: CGD area exclusivity dates, margins per scm
  - Testable: partly · Claim: none · Clarity: low

**C. Forecasts to track**
- Gas share will rise fast but not reach 24% in next 8-10 years (speaker opinion); govt target 15% (date not given).

**D. Comment**
Mostly sector background (data dated FY22). Only actionable idea: CGD exclusivity expiry. Many numbers are hesitant ('I think') - verify with PPAC data.

### Video 8: Aerospace 10x Growth Opportunity 2030 | Defence Aerospace Sector Analysis | 360 Investing | FfIOyE9_Ouo
Useful: PARTLY

**A. Key points**
1. India aerospace market ~USD 25-30 bn; two big players ~80% share.
2. Airlines: watch passenger load factor; fuel = ~30-40% of airline cost (oil price risk; IndiGo results weak).
3. Defence exports ~₹25,000 cr → target >₹50,000 cr by 2030; defence budget ~₹7.8 lakh cr (all-time high).
4. AMCA: ~₹15,000 cr prototype allocation; ~₹2 lakh cr production programme; overall sector order book ~₹3.5 lakh cr.
5. Value-chain margins: raw material 8-10% (NALCO, MIDHANI), precision components 30-40% (Azad, Data Patterns, MTAR, Paras, PTC), platforms 15-20%, MRO 12-20%.
6. HAL ~19x FY28E P/E, order book ~₹2.5 lakh cr (execution sometimes slow). BEL order book ~₹75,000 cr, P/E ~30-32 FY28E (heard '3032').
7. MTAR: P/E ~250 trailing, ~68 two-year forward = expensive; order book ₹5,000-6,000 cr, >₹500 cr added in last month.
8. Azad Engineering quarter: revenue +30%, PAT +49%, EBITDA +35%.
9. Monitor: rate of change of order book, product mix, margin expansion/peak margins, management commentary, policy risk.

**B. Rules**
- **R1. HAL levels: support 3,500 then 3,000-3,100; resistance 5,100 and 5,600**
  - Type: positional · Market: HAL (NSE) · Timeframe: daily/weekly
  - Entry: Buy on dip to 3,500 or 3,000-3,100 zone (implied)
  - Stop: number not given
  - Exit: Resistance 5,100 / 5,600
  - Conditions: Stock consolidated for 1.5-2 years
  - Data needed: Daily prices
  - Testable: yes · Claim: none · Clarity: medium
- **R2. BEL channel: trendline support tested 4th time; resistance 460 then 470**
  - Type: positional · Market: BEL (NSE) · Timeframe: daily
  - Entry: Near channel trendline support (level not given)
  - Stop: number not given
  - Exit: 460 / 470
  - Conditions: Overall trend positive
  - Data needed: Daily prices
  - Testable: partly · Claim: none · Clarity: medium
- **R3. MTAR: wait for ₹6,000-6,500 before buying (valuation too rich)**
  - Type: positional · Market: MTAR Technologies · Timeframe: daily
  - Entry: Buy zone ₹6,000-6,500
  - Stop: number not given
  - Exit: number not given
  - Conditions: Trailing P/E ~250, forward ~68
  - Data needed: Daily prices, P/E
  - Testable: yes · Claim: none · Clarity: medium
- **R4. Paras Defence: must hold above ~800 (≈50% of rally) else risk to 700; possible inverse H&S**
  - Type: positional · Market: Paras Defence · Timeframe: daily
  - Entry: Not before trend clarity (wait and watch)
  - Stop: Below 800 = weak; bottom 700
  - Exit: number not given
  - Conditions: Support ~600 zone; price ~800 at video time
  - Data needed: Daily prices
  - Testable: partly · Claim: none · Clarity: low
- **R5. BDL: resistance ~2,100, support ~900 (transcript may be wrong)**
  - Type: positional · Market: Bharat Dynamics · Timeframe: daily
  - Entry: Near support (number uncertain)
  - Stop: number not given
  - Exit: ~2,100
  - Conditions: none
  - Data needed: Daily prices
  - Testable: partly · Claim: none · Clarity: low
- **R6. Defence value chain: prefer precision-component makers (30-40% margins) with fast order-book growth, but check P/E**
  - Type: investing · Market: Indian defence/aerospace stocks · Timeframe: multi-year
  - Entry: number not given
  - Stop: number not given
  - Exit: number not given
  - Conditions: Margin tier; order book rate of change; forward P/E
  - Data needed: Order books, margins, P/E
  - Testable: partly · Claim: none · Clarity: low

**C. Forecasts to track**
- Defence exports >₹50,000 cr by 2030.
- HAL: watch 5,100/5,600 resistance and 3,500 support (no date).
- MTAR expected to 'cool off' toward 6,000-6,500 (no date).
- BEL near-term resistance 460/470.

**D. Comment**
Mostly levels plus a margin map. BDL '900' support and some HAL numbers look garbled. Weakness: S/R levels drawn by eye with no stop/target logic, and P/E figures mix trailing/forward.

### Video 9: Backtesting a Trading Strategy | With Trading View (Hindi) | Trading Chanakya | I4W7dODu34M
Useful: PARTLY

**A. Key points**
1. Method: ask ChatGPT to write TradingView Pine strategy code, paste in Pine editor, read Strategy Tester (free plan enough).
2. Example rule: long when close crosses above 200 SMA; exit when close crosses below 200 SMA; long only.
3. Sizing: start ₹1 lakh, max quantity possible; compounding - next trade uses remaining capital (profit or loss).
4. Example InterGlobe (IndiGo) from 2016: first trade entry 950, exit 908; open trade from ~2,000 now ~4,000 still not exited.
5. Result: only ~24% trades profitable but still net profitable (big winners); whipsaws in sideways market.
6. Variant: replace 200 SMA with Supertrend (close crosses above/below).

**B. Rules**
- **R1. 200-SMA close cross trend-follow, long only, full compounding**
  - Type: positional · Market: Indian stocks (example InterGlobe) · Timeframe: daily
  - Entry: Close crosses above 200 SMA
  - Stop: Close crosses below 200 SMA (exit = stop)
  - Exit: Close crosses below 200 SMA
  - Conditions: Size = all remaining capital / close; start ₹1 lakh
  - Data needed: Daily OHLC from 2016
  - Testable: yes · Claim: CLAIM: ~24% win rate yet profitable on example · Clarity: high
- **R2. Supertrend close-cross variant**
  - Type: positional · Market: Indian stocks · Timeframe: daily
  - Entry: Close crosses above Supertrend
  - Stop: Close crosses below Supertrend
  - Exit: Same
  - Conditions: Supertrend settings: number not given
  - Data needed: Daily OHLC
  - Testable: partly · Claim: none · Clarity: medium

**C. Forecasts to track**
- None.

**D. Comment**
Mainly a how-to for TradingView/ChatGPT backtesting. The 200-SMA cross rule is classic; one stock is no evidence. Weakness: low win rate tolerable only with strict execution; TradingView default ignores Indian charges/slippage unless set.

### Video 10: Warren Buffet: 10 Timeless INVESTING Principles That Will Make You RICH! | INVESTORS SECRETS | JhOQSX8xfA4
Useful: NO
Generic Buffett quotes (margin of safety, Mr Market, know your time horizon) with no numbers or testable conditions.

### Video 11: Profitable Swing trading Strategy | Vivek Bajaj | Backtest | @StrategicStocks | Strategic Stocks | LUq9v5Z69Mw
Useful: PARTLY

**A. Key points**
1. Long-only daily swing strategy credited to Vivek Bajaj; backtest ~11-12 years; channel has tested ~100 strategies.
2. Indicators: Supertrend, Relative Strength vs Nifty (period heard '55'), RSI(14).
3. Entry: Supertrend green (buy), RS vs Nifty > 0, RSI > 60.
4. Exit: when any 2 of 3 occur - price below Supertrend (red), RS < 0, RSI < 60 (heard '16'; transcript may be wrong).
5. Original has no clear stop-loss; channel added fixed 2.5% stop and changed a filter to '>70' (indicator unclear in transcript - RSI or ROC).
6. Position size 30% of capital (₹3 lakh of ₹10 lakh); no margin used.
7. CLAIM: ~65% return (period/annualisation not given), '16.64%' figure (meaning unclear), average loss -2.5%, exposure 64%; recent year in loss.

**B. Rules**
- **R1. Supertrend + RS(55) vs Nifty + RSI(14)>60 entry; exit on 2 of 3 failing**
  - Type: swing · Market: Indian stocks (cash) · Timeframe: daily
  - Entry: Supertrend buy (green) AND RS vs Nifty >0 AND RSI(14) >60
  - Stop: Original: none. Modified: fixed 2.5%
  - Exit: Any 2 of: close below Supertrend, RS <0, RSI <60
  - Conditions: Long only; position 30% of capital; modified version uses '>70' filter (indicator unclear)
  - Data needed: Daily OHLC stocks + Nifty, ~11-12 years; Supertrend, RSI(14), relative strength vs Nifty
  - Testable: yes · Claim: CLAIM: ~65% return, avg loss -2.5%, exposure 64% · Clarity: medium

**C. Forecasts to track**
- None.

**D. Comment**
The 2-of-3 exit is a nice idea (less whipsaw than single-indicator exit). Weakness: transcript garbled (RS period, '70' filter, which 65%/16.64% figure is CAGR), Supertrend settings not given, stock universe not given.

### Video 12: Order Block Trading Strategy Explained | Complete Masterclass | Trading For Beginners | Neeraj joshi | NBN3iZOK6Ow
Useful: PARTLY

**A. Key points**
1. Logic: institutions split big orders (example 1 lakh qty into 20 blocks of 5,000) leaving zones.
2. Bullish order block (OB) = last opposite (red) candle before an impulsive up move (one big candle or two big candles count); zone = its high-low (or open-close if candle is huge).
3. Entry when price returns to OB; stop slightly below OB low (bearish: above OB high); target 1:2 or nearest swing high minus a margin.
4. Use 15m, 1h, 4h, 1D - works rarely on 1m/5m; higher-TF OB is stronger.
5. OBs revisited quickly (within ~2-12 candles) work better.
6. CISD confirmation: at the OB, draw a line at the close of the opposite candle before the last leg; wait for a candle to close beyond it, then enter on the retap of that line; stop beyond the swing high/low; target 1:2.
7. Multi-timeframe: mark 1h OB, drop to 5m for CISD entry.

**B. Rules**
- **R1. Order block retest entry**
  - Type: intraday · Market: Any (crypto/gold/index shown) · Timeframe: 15m-1D
  - Entry: Mark last opposite-colour candle before impulsive move; enter when price returns into its high-low zone
  - Stop: Slightly beyond OB low (long) / high (short); buffer number not given
  - Exit: 1:2 R:R or prior swing
  - Conditions: Impulse = 1-2 large candles (size not defined); prefer retest within ~2-12 candles; higher TF better
  - Data needed: OHLC on 15m+
  - Testable: partly · Claim: none · Clarity: medium
- **R2. Order block + CISD confirmation (1h OB, 5m entry)**
  - Type: intraday · Market: Any · Timeframe: 1h zone, 5m trigger
  - Entry: Price reaches 1h OB; on 5m, line at close of last opposite candle; candle closes beyond line (CISD); enter on retap of line
  - Stop: Beyond recent swing high/low + small buffer
  - Exit: 1:2 R:R (optionally swing high/low)
  - Conditions: CISD close required before entry
  - Data needed: 1h and 5m OHLC
  - Testable: partly · Claim: none · Clarity: medium

**C. Forecasts to track**
- None.

**D. Comment**
Standard SMC/ICT order block + CISD. 'Impulsive', 'small buffer' and 'margin' are undefined, so coding needs your own definitions (e.g. impulse candle body > 2x ATR). Examples are hand-picked winners; no statistics given.

### Video 13: Stop Chasing Popular Stocks! Understand the Sell the Shovels Investing Strategy | Neel Randeria | OA-5_5Ngvww
Useful: PARTLY

**A. Key points**
1. Idea: invest in suppliers ('shovels') to a booming theme rather than the famous main company (e.g. Data Patterns, Astra Microwave, Paras supplying BEL).
2. Shortlisting metrics: P/E 20-40x; ROCE >18%; revenue growth 15-25% YoY; order book 2-4x revenue (2-4 years visibility); diversified customers/order book.
3. EV adoption: China ~5-6 of 10 cars EV; India ~1.2-1.3 (%) - early stage.
4. CLAIM: every time Indian market had 4 consecutive negative months, the next 12 months averaged +12-25%.
5. Ola Electric example: liquidation value to equity ~₹12/share = worst-case downside; stock gave 55-60% in ~3 weeks.
6. A stock (name not given) corrected ~35-40% from all-time high over 7-8 months; midcaps/smallcaps similar.
7. GLP-1 (Mounjaro/Ozempic) generics: 50-100 equivalents soon → crowded space.
8. Uses technicals for entry/exit timing (no rule given).

**B. Rules**
- **R1. 'Sell the shovels' supplier screen**
  - Type: investing · Market: Indian stocks (supplier companies) · Timeframe: annual/quarterly rebalance
  - Entry: P/E 20-40 AND ROCE >18% AND revenue growth 15-25% YoY AND order book 2-4x revenue AND diversified customers
  - Stop: number not given
  - Exit: number not given
  - Conditions: Supplier to a growing theme (defence, EV, CDMO)
  - Data needed: P/E, ROCE, revenue growth, order book, customer concentration
  - Testable: yes · Claim: none · Clarity: high
- **R2. 4 consecutive negative months in Nifty → buy and hold 12 months**
  - Type: macro · Market: Nifty 50 · Timeframe: monthly
  - Entry: After 4 straight negative monthly closes, buy Nifty
  - Stop: number not given
  - Exit: Exit after 12 months
  - Conditions: none
  - Data needed: Nifty monthly closes (long history)
  - Testable: yes · Claim: CLAIM: next 12 months average +12-25% · Clarity: high
- **R3. Liquidation-value floor as downside estimate**
  - Type: investing · Market: Indian stocks (distressed) · Timeframe: n/a
  - Entry: Compare price with liquidation value per share after debt (Ola example ₹12)
  - Stop: number not given
  - Exit: number not given
  - Conditions: Only when business has fundamental support
  - Data needed: Balance sheet, debt
  - Testable: partly · Claim: none · Clarity: low

**C. Forecasts to track**
- After 4 negative months, market expected positive over next 12 months (+12-25% avg) - track from video date (date not given).

**D. Comment**
Screen thresholds are clear and testable. The 4-negative-months statistic has very few historical samples - check sample size before trusting. Weakness: shovel suppliers also have customer concentration risk (e.g. dependent on BEL), partly contradicting the 'diversified order book' rule.

### Video 14: Rakesh Jhunjhunwala Death || Rakesh Jhunjhunwala Story || Rakesh Jhunjhunwala Net Worth | CA Rahul Malodia | OIeMRy9i1B0
Useful: NO
Biography / net-worth story (Harshad Mehta era, Titan stake) with no rules, setups or forecasts.

### Video 15: I Track 100+ Sectors, Only THESE Breakouts Rarely Fail? | Ft. Uday Chandra | Upsurge Club | OvKG7NB4WMQ
Useful: YES

**A. Key points**
1. Most single-stock breakouts fail because the stock's sector is not breaking out; sector breakout = real money flow.
2. Build custom sub-sector indices by adding (summing) prices of all constituent stocks (e.g. all sugar stocks) in TradingView; ~100 such charts; main market has ~20-25 sectors.
3. Trade only 4 breakout patterns on these index charts: range breakout, multi-year cup (cup & handle), trendline breakout, and one more (name not given).
4. Daily timeframe. Entry on breakout or on retest.
5. Stop: below swing low; if swing low too far (example 9%), use fixed 5% stop below last candle with buffer.
6. Targets: T1 = previous resistance, T2 = next resistance; if no resistance, Fibonacci extension 1.618 and 2.618.
7. Execution: buy a basket of all sector stocks in equal quantity (example ₹10 lakh); exit all together when index stop or target hits.
8. CLAIM: stock breakouts succeed 2-3 of 10, sector breakouts ~9 of 10; chart check over 20-30 years shows 70-90% success; used for 3 years.
9. Frequency 2-4 trades per month; charges ≤10% of profit even in worst case.
10. Examples: sugar cup & handle breakout identified 4 Aug; trendline breakout hit 15% target in 2 days; recent 2-3 months ~9-10 winners and one 2-2.5% stop-loss.
11. 'Chanakya breakout' variant: from all breakouts, choose only the best 3 (discretionary).

**B. Rules**
- **R1. Custom sector-index breakout traded via equal-quantity stock basket**
  - Type: swing · Market: Indian stocks grouped into custom sub-sector indices · Timeframe: daily
  - Entry: Index (sum of constituent prices) breaks out of range / cup & handle / trendline (enter on breakout close or retest)
  - Stop: Below index swing low; if >~9% away, fixed 5% below last candle
  - Exit: T1 previous resistance, T2 next resistance; else Fib 1.618 / 2.618
  - Conditions: Buy all constituents equal quantity (matches price-sum index); exit all together on index SL/target
  - Data needed: Daily prices of all stocks per sub-sector; sector membership lists
  - Testable: yes · Claim: CLAIM: 70-90% (≈9/10) breakouts succeed; 2-4 trades/month · Clarity: medium
- **R2. Chanakya filter: trade only top 3 sector breakouts at a time**
  - Type: swing · Market: Indian stocks · Timeframe: daily
  - Entry: Pick 3 best-looking sector breakouts (discretionary)
  - Stop: As above
  - Exit: As above
  - Conditions: Max 3 concurrent
  - Data needed: As above
  - Testable: partly · Claim: none · Clarity: low

**C. Forecasts to track**
- None with dates.

**D. Comment**
New and practical: price-sum custom indices plus equal-quantity baskets (equal quantity correctly mirrors a price-weighted index). Weakness: '9 of 10 succeed' is not a real backtest (they say backtesting is 'tough'); pattern recognition is discretionary; sector membership today ≠ past membership (survivorship).

---
## 1. Top 10 most promising rules
1. V4 60-min ORB breakout, OR >0.5% and entry before 12:00 — exact rules, 648 trades, highest points (≈7,021) per trade.
2. V4 30-min ORB retest, OR ≤0.5% and re-break within 60 min — 713 trades ≈ 6,487 pts; complements #1 (works on small-range days).
3. V4 5-min ORB reversal before 12:00 — 599 trades ≈ 5,424 pts; catches failed breakouts (53% of 5-min breakouts reverse).
4. V2 200-SMA dip-buy ladder on Nifty/BankNifty ETF, +10% per lot — simple, fully coded, claims ~35% XIRR; needs capital-usage check.
5. V15 Custom sector-index breakout via equal-quantity basket — novel money-flow filter, testable with price-sum indices.
6. V6 20-day channel swing with 10% averaging gap and 365-day time stop — gives realistic accuracy (85%) and ~22.5% CAGR claim.
7. V13 4 consecutive negative Nifty months → hold 12 months — one-line rule, easy to verify on long monthly data.
8. V13 Shovel screen (P/E 20-40, ROCE >18%, revenue growth 15-25%, order book 2-4x revenue) — clear fundamental filter.
9. V11 Supertrend + RS vs Nifty + RSI>60 with 2-of-3 exit and 2.5% stop — testable momentum swing system.
10. V12 1h order block + 5m CISD entry, 1:2 target — codable SMC setup once 'impulse' is defined; fits multi-timeframe gold/index trading.

## 2. CSV
```csv
packet,video_id,title,rule,type,market,timeframe,entry,stop,exit,conditions,data_needed,testable,claim,clarity
Packet_2026-12-02_07,1K5VzZbs8Yg,Master Options Chain Analysis Using Open Interest (Beginner Friendly),Sell OTM call above the strongest call-OI strike (resistance),options,Nifty index options,intraday to weekly expiry,"Find highest call OI among ATM+OTM strikes; when that strike's OI is rising (positive change in OI), sell CE at that strike or next OTM above it",Speaker: number not given. Testable version: spot closes above the resistance strike (Gemini's +100 pts is unverified),"Hold to expiry for theta, or exit when OI at the strike starts falling (unwinding)","Ignore ITM OI; Gemini thresholds (>100k OI, 2 days positive change) are unverified - test as parameters","Strike-wise OI and change-in-OI history (daily or intraday), spot, option premiums",partly,CLAIM: max-OI strikes act as strong barriers,medium
Packet_2026-12-02_07,1K5VzZbs8Yg,Master Options Chain Analysis Using Open Interest (Beginner Friendly),Sell OTM put below the strongest put-OI strike (support),options,Nifty index options,intraday to weekly expiry,"Find highest put OI among ATM+OTM strikes; when its OI is rising, sell PE at that strike or next OTM below",Speaker: number not given. Testable version: spot closes below the support strike,Hold to expiry or exit on put OI unwinding at that strike,Same as call rule (mirror),"Strike-wise OI and change-in-OI history, spot, option premiums",partly,CLAIM: max put-OI strike holds as support,medium
Packet_2026-12-02_07,1K5VzZbs8Yg,Master Options Chain Analysis Using Open Interest (Beginner Friendly),Change-in-OI confirmation filter before option selling,options,Nifty index options,intraday,"Only sell at a level after fresh OI is added at that strike during the day (video example: ~38k added at 25,700)",n/a (filter),n/a (filter),"Gemini's '>30,000 contracts' cut-off is a generalisation of the one example - test several thresholds",Intraday strike-wise OI snapshots,partly,CLAIM: rising OI = strengthening level,medium
Packet_2026-12-02_07,1K5VzZbs8Yg,Master Options Chain Analysis Using Open Interest (Beginner Friendly),Option buyers ignore OI; buy ATM only; no overnight,options,Nifty index options,intraday,Buy ATM CE/PE on a non-OI signal (signal not given),number not given,Same day exit (no overnight),OI not to be used for buying,Intraday option prices,no,none,low
Packet_2026-12-02_07,8XkJ3ZKPQBA,SMA-Based Swing Trading Strategy | Complete Backtest,"200-SMA dip-buy ladder on index ETF, each lot exits at +10%",positional,"Nifty 50 ETF, Bank Nifty ETF (also stocks)",daily,"At ~3:25 PM, if index is below its 200-day SMA, buy fixed amount (₹10,000 in test) of ETF; repeat every such day",none (no stop-loss),Sell each lot individually when it is +10% above its own buy price,"No new buys while above 200 SMA; parameters (amount, %, SMA length) adjustable",Daily OHLC of Nifty/BankNifty and ETF 2015-now; charges ₹25/order (₹50 for stocks),yes,"CLAIM: ~34-35% XIRR (36% stocks), 100% win, ~1,100-1,200 trades, ~100-day average hold",high
Packet_2026-12-02_07,9iPI3Jmam_w,Don't Buy EV Stocks Until You Watch This! (Complete Value Chain),EV battery theme: prefer Indian ex-China material suppliers with capacity milestones (FEOC export angle),investing,"Indian stocks (Sudeep Pharma, Himadri, GFCL, Hindalco, Amara Raja, Waaree, Reliance)",multi-year (FY27-FY29),number not given (no price/valuation trigger); speaker: 'double down when the theme matures' (2026),number not given,number not given,Track commissioning on time and customer qualifications; FY29 = first full year for Himadri/GFCL,"Capacity/capex timelines, concall notes, revenue vs capex",partly,CLAIM: 2026 is the year EV gets smoother,low
Packet_2026-12-02_07,9iPI3Jmam_w,Don't Buy EV Stocks Until You Watch This! (Complete Value Chain),Capex-to-revenue check for battery material plants,investing,"Indian stocks (GFCL, Himadri)",annual,Estimate peak revenue = capex x target asset turnover (~2x) and EBITDA = revenue x >25%; compare with market cap,n/a,n/a,Only once plant is commissioned (FY28-FY29),"Capex, asset turnover, EBITDA margin guidance",partly,"CLAIM: ~2x asset turnover, >25% EBITDA margin",medium
Packet_2026-12-02_07,A0PszCOfm5s,Opening Range Breakout Strategy Backtested on Nifty | 6+ Years of Data | ORB Part 1,Base ORB (first breakout) - comparison of 5/15/30/60-min ranges,intraday,Nifty (index; futures/options to trade),"1-min candles, OR 5/15/30/60 min",Long: 1-min close above OR high; short: 1-min close below OR low; max 1 trade/day,"Opposite OR boundary, on 1-min close beyond it","3:29 PM, no target",none,"Nifty 1-min OHLC Jan 2020-Sep 2026 (1,668 sessions)",yes,"CLAIM: 5-min -742 pts (1,664 trades); 30-min +6,739 pts win 49%; 60-min win 51%, PF 1.16",high
Packet_2026-12-02_07,A0PszCOfm5s,Opening Range Breakout Strategy Backtested on Nifty | 6+ Years of Data | ORB Part 1,"60-min ORB breakout, filtered: OR >0.5% of open AND entry before 12:00",intraday,Nifty,"1-min candles, 60-min OR (ends 10:15 AM)","1-min close beyond 60-min OR high/low, only if (OR high-low)/open >0.5% and signal before 12:00",Opposite OR boundary on 1-min close,3:29 PM,OR size >0.5%; time <12:00; 1 trade/day,"Nifty 1-min OHLC Jan 2020-Sep 2026 (1,668 sessions)",yes,"CLAIM: 648 trades ≈ +7,021 pts (~84% of unfiltered points with <half the trades)",high
Packet_2026-12-02_07,A0PszCOfm5s,Opening Range Breakout Strategy Backtested on Nifty | 6+ Years of Data | ORB Part 1,"30-min ORB retest, filtered: OR ≤0.5% AND re-break within 60 min of first breakout",intraday,Nifty,"1-min candles, 30-min OR","After first breakout, a 1-min close back inside OR, then 1-min close beyond the same boundary again; enter in original direction",Opposite OR boundary on 1-min close,3:29 PM,OR size ≤0.5% of open; retest entry ≤60 min after first breakout (time counted from first breakout),"Nifty 1-min OHLC Jan 2020-Sep 2026 (1,668 sessions)",yes,"CLAIM: 713 trades ≈ +6,487 pts; later entries 144 trades ≈ -196 pts",high
Packet_2026-12-02_07,A0PszCOfm5s,Opening Range Breakout Strategy Backtested on Nifty | 6+ Years of Data | ORB Part 1,"5-min ORB reversal (failed breakout), filtered: entry before 12:00",intraday,Nifty,"1-min candles, 5-min OR","After first breakout and a 1-min close back inside, enter opposite direction on 1-min close beyond the other boundary",The first-broken boundary (other side of OR) on 1-min close,3:29 PM,Entry time before 12:00 (time of reversal entry),"Nifty 1-min OHLC Jan 2020-Sep 2026 (1,668 sessions)",yes,"CLAIM: 599 trades ≈ +5,424 pts, win ~44%; after-noon entries ≈ -1,355 pts; 53% of 5-min breakouts reverse",high
Packet_2026-12-02_07,A0PszCOfm5s,Opening Range Breakout Strategy Backtested on Nifty | 6+ Years of Data | ORB Part 1,"Generic ORB retest (all ranges, unfiltered)",intraday,Nifty,"1-min candles, OR 5/15/30/60",Breakout → 1-min close back inside → 1-min close beyond same side again,Opposite boundary,3:29 PM,1 trade/day,"Nifty 1-min OHLC Jan 2020-Sep 2026 (1,668 sessions)",yes,"CLAIM: 5-min retest ≈ +6,101 pts; 30-min retest highest points; 60-min highest win rate",high
Packet_2026-12-02_07,A0PszCOfm5s,Opening Range Breakout Strategy Backtested on Nifty | 6+ Years of Data | ORB Part 1,"Generic ORB reversal (all ranges, unfiltered)",intraday,Nifty,"1-min candles, OR 5/15/30/60",Breakout → back inside → 1-min close beyond opposite side; trade opposite,First-broken boundary,3:29 PM,1 trade/day,"Nifty 1-min OHLC Jan 2020-Sep 2026 (1,668 sessions)",yes,"CLAIM: 5-min 883 trades ≈ 4,069 pts; 15-min ≈ 4,030; 30-min ≈ 2,889; 60-min ≈ 2,955 pts win ~52% (342 trades)",high
Packet_2026-12-02_07,Afvnr2MgINk,Only 3 Companies in the World Have This Tech | India's HVDC Boom,"HVDC value chain: prefer high-barrier tiers (terminal OEM, 800 kV components) over EPC/towers",investing,"Indian listed stocks (GE Vernova T&D, Hitachi Energy, Siemens Energy, Q Power, etc.)",multi-year,number not given (no valuation/price trigger),number not given,number not given,"Margins: components 25-36% EBIT, OEM 16-27% EBITDA vs EPC 8-12%; barrier = qualification/audit years","Segment margins, order books, HVDC award list",partly,CLAIM: high-barrier tiers keep higher margins,medium
Packet_2026-12-02_07,Afvnr2MgINk,Only 3 Companies in the World Have This Tech | India's HVDC Boom,HVDC award (LoA) as catalyst - event study on the winning OEM,investing,Indian stocks,event (days-weeks),Buy winner after LoA announcement (exact timing not given),number not given,number not given,Order size vs existing order book,"HVDC award dates, stock prices",partly,none,low
Packet_2026-12-02_07,BnBz9qsfVZw,I Backtested Mahesh Kaushik Swing Trading Strategy on 7 Years of Data — Real Results,"20-day channel swing (Case 0): touch 20D low, then buy at 20D high; +6% target, no stop",swing,Indian stocks (universe not given),daily,"Buy when price returns to 20-day high after touching 20-day low; ₹20,000 per trade of ₹10 lakh",none,+6% from entry,One open position per stock,"Daily OHLC of stock universe (universe not given), ~7 years incl. 2020",yes,"CLAIM: CAGR ~20%, max DD 28%, Sharpe 1.27, avg hold ~80 days",medium
Packet_2026-12-02_07,BnBz9qsfVZw,I Backtested Mahesh Kaushik Swing Trading Strategy on 7 Years of Data — Real Results,"20-day channel with averaging (Case 1): 2nd buy ≥10% lower, +15% per lot (LIFO)",swing,Indian stocks,daily,"Same entry; second entry on a repeat 20D low → 20D high cycle, only if ≥10% below first buy",none,Each lot +15% from its own price,Min gap 10% between averaging buys,"Daily OHLC of stock universe (universe not given), ~7 years incl. 2020",yes,"CLAIM: CAGR ~25%, max DD ~31%",medium
Packet_2026-12-02_07,BnBz9qsfVZw,I Backtested Mahesh Kaushik Swing Trading Strategy on 7 Years of Data — Real Results,Case 1 + 365-day time stop (Case 2),swing,Indian stocks,daily,Same as Case 1,Time stop: exit after 365 days held,Each lot +15% or day 365,Min 10% averaging gap,"Daily OHLC of stock universe (universe not given), ~7 years incl. 2020",yes,"CLAIM: CAGR ~22.5%, max DD ~28%, accuracy 85%",medium
Packet_2026-12-02_07,DtOJlOkbWXU,Natural Gas Sector Analysis | Understanding CNG & LNG complete Supply Chain,City-gas exclusivity expiry = margin/competition risk; check expiry date before buying CGD stock,investing,"Indian CGD stocks (MGL, IGL, Gujarat Gas)",multi-year,number not given,number not given,number not given,Exclusivity end date of each geographic area,"CGD area exclusivity dates, margins per scm",partly,none,low
Packet_2026-12-02_07,FfIOyE9_Ouo,Aerospace 10x Growth Opportunity 2030 | Defence Aerospace Sector Analysis,"HAL levels: support 3,500 then 3,000-3,100; resistance 5,100 and 5,600",positional,HAL (NSE),daily/weekly,"Buy on dip to 3,500 or 3,000-3,100 zone (implied)",number not given,"Resistance 5,100 / 5,600",Stock consolidated for 1.5-2 years,Daily prices,yes,none,medium
Packet_2026-12-02_07,FfIOyE9_Ouo,Aerospace 10x Growth Opportunity 2030 | Defence Aerospace Sector Analysis,BEL channel: trendline support tested 4th time; resistance 460 then 470,positional,BEL (NSE),daily,Near channel trendline support (level not given),number not given,460 / 470,Overall trend positive,Daily prices,partly,none,medium
Packet_2026-12-02_07,FfIOyE9_Ouo,Aerospace 10x Growth Opportunity 2030 | Defence Aerospace Sector Analysis,"MTAR: wait for ₹6,000-6,500 before buying (valuation too rich)",positional,MTAR Technologies,daily,"Buy zone ₹6,000-6,500",number not given,number not given,"Trailing P/E ~250, forward ~68","Daily prices, P/E",yes,none,medium
Packet_2026-12-02_07,FfIOyE9_Ouo,Aerospace 10x Growth Opportunity 2030 | Defence Aerospace Sector Analysis,Paras Defence: must hold above ~800 (≈50% of rally) else risk to 700; possible inverse H&S,positional,Paras Defence,daily,Not before trend clarity (wait and watch),Below 800 = weak; bottom 700,number not given,Support ~600 zone; price ~800 at video time,Daily prices,partly,none,low
Packet_2026-12-02_07,FfIOyE9_Ouo,Aerospace 10x Growth Opportunity 2030 | Defence Aerospace Sector Analysis,"BDL: resistance ~2,100, support ~900 (transcript may be wrong)",positional,Bharat Dynamics,daily,Near support (number uncertain),number not given,"~2,100",none,Daily prices,partly,none,low
Packet_2026-12-02_07,FfIOyE9_Ouo,Aerospace 10x Growth Opportunity 2030 | Defence Aerospace Sector Analysis,"Defence value chain: prefer precision-component makers (30-40% margins) with fast order-book growth, but check P/E",investing,Indian defence/aerospace stocks,multi-year,number not given,number not given,number not given,Margin tier; order book rate of change; forward P/E,"Order books, margins, P/E",partly,none,low
Packet_2026-12-02_07,I4W7dODu34M,Backtesting a Trading Strategy | With Trading View (Hindi),"200-SMA close cross trend-follow, long only, full compounding",positional,Indian stocks (example InterGlobe),daily,Close crosses above 200 SMA,Close crosses below 200 SMA (exit = stop),Close crosses below 200 SMA,Size = all remaining capital / close; start ₹1 lakh,Daily OHLC from 2016,yes,CLAIM: ~24% win rate yet profitable on example,high
Packet_2026-12-02_07,I4W7dODu34M,Backtesting a Trading Strategy | With Trading View (Hindi),Supertrend close-cross variant,positional,Indian stocks,daily,Close crosses above Supertrend,Close crosses below Supertrend,Same,Supertrend settings: number not given,Daily OHLC,partly,none,medium
Packet_2026-12-02_07,LUq9v5Z69Mw,Profitable Swing trading Strategy | Vivek Bajaj | Backtest | @StrategicStocks,Supertrend + RS(55) vs Nifty + RSI(14)>60 entry; exit on 2 of 3 failing,swing,Indian stocks (cash),daily,Supertrend buy (green) AND RS vs Nifty >0 AND RSI(14) >60,Original: none. Modified: fixed 2.5%,"Any 2 of: close below Supertrend, RS <0, RSI <60",Long only; position 30% of capital; modified version uses '>70' filter (indicator unclear),"Daily OHLC stocks + Nifty, ~11-12 years; Supertrend, RSI(14), relative strength vs Nifty",yes,"CLAIM: ~65% return, avg loss -2.5%, exposure 64%",medium
Packet_2026-12-02_07,NBN3iZOK6Ow,Order Block Trading Strategy Explained | Complete Masterclass | Trading For Beginners,Order block retest entry,intraday,Any (crypto/gold/index shown),15m-1D,Mark last opposite-colour candle before impulsive move; enter when price returns into its high-low zone,Slightly beyond OB low (long) / high (short); buffer number not given,1:2 R:R or prior swing,Impulse = 1-2 large candles (size not defined); prefer retest within ~2-12 candles; higher TF better,OHLC on 15m+,partly,none,medium
Packet_2026-12-02_07,NBN3iZOK6Ow,Order Block Trading Strategy Explained | Complete Masterclass | Trading For Beginners,"Order block + CISD confirmation (1h OB, 5m entry)",intraday,Any,"1h zone, 5m trigger","Price reaches 1h OB; on 5m, line at close of last opposite candle; candle closes beyond line (CISD); enter on retap of line",Beyond recent swing high/low + small buffer,1:2 R:R (optionally swing high/low),CISD close required before entry,1h and 5m OHLC,partly,none,medium
Packet_2026-12-02_07,OA-5_5Ngvww,Stop Chasing Popular Stocks! Understand the Sell the Shovels Investing Strategy,'Sell the shovels' supplier screen,investing,Indian stocks (supplier companies),annual/quarterly rebalance,P/E 20-40 AND ROCE >18% AND revenue growth 15-25% YoY AND order book 2-4x revenue AND diversified customers,number not given,number not given,"Supplier to a growing theme (defence, EV, CDMO)","P/E, ROCE, revenue growth, order book, customer concentration",yes,none,high
Packet_2026-12-02_07,OA-5_5Ngvww,Stop Chasing Popular Stocks! Understand the Sell the Shovels Investing Strategy,4 consecutive negative months in Nifty → buy and hold 12 months,macro,Nifty 50,monthly,"After 4 straight negative monthly closes, buy Nifty",number not given,Exit after 12 months,none,Nifty monthly closes (long history),yes,CLAIM: next 12 months average +12-25%,high
Packet_2026-12-02_07,OA-5_5Ngvww,Stop Chasing Popular Stocks! Understand the Sell the Shovels Investing Strategy,Liquidation-value floor as downside estimate,investing,Indian stocks (distressed),n/a,Compare price with liquidation value per share after debt (Ola example ₹12),number not given,number not given,Only when business has fundamental support,"Balance sheet, debt",partly,none,low
Packet_2026-12-02_07,OvKG7NB4WMQ,"I Track 100+ Sectors, Only THESE Breakouts Rarely Fail? | Ft. Uday Chandra",Custom sector-index breakout traded via equal-quantity stock basket,swing,Indian stocks grouped into custom sub-sector indices,daily,Index (sum of constituent prices) breaks out of range / cup & handle / trendline (enter on breakout close or retest),"Below index swing low; if >~9% away, fixed 5% below last candle","T1 previous resistance, T2 next resistance; else Fib 1.618 / 2.618",Buy all constituents equal quantity (matches price-sum index); exit all together on index SL/target,Daily prices of all stocks per sub-sector; sector membership lists,yes,CLAIM: 70-90% (≈9/10) breakouts succeed; 2-4 trades/month,medium
Packet_2026-12-02_07,OvKG7NB4WMQ,"I Track 100+ Sectors, Only THESE Breakouts Rarely Fail? | Ft. Uday Chandra",Chanakya filter: trade only top 3 sector breakouts at a time,swing,Indian stocks,daily,Pick 3 best-looking sector breakouts (discretionary),As above,As above,Max 3 concurrent,As above,partly,none,low
```

ALL VIDEOS DONE: 15
