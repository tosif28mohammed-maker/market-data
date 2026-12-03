# Packet_2026-12-01_02 — Analysis (22 videos)

Notes on method
- GEMINI NOTES were checked against internal logic. Where Gemini invented numbers that the speaker did not give, this is marked **[GEMINI-INVENTED]**.
- FILTERED TRANSCRIPT numbers are written as heard. Doubtful ones are marked "(transcript may be wrong)".
- "number not given" = the speaker/notes gave no number. Nothing was guessed.
- Market-structure caveats (check against the current NSE circulars before testing): Bank Nifty weekly options were discontinued in Nov 2024, so only monthly contracts remain. NSE moved its index-derivative expiry day to Tuesday from Sep 2025. Lot sizes have changed several times, so any "lots / margin" number in a video may be out of date.

---

### Video 1: Nifty LEAPS Option Selling Strategy | Option Selling Strategy with Hedging | IBBM Academy | 3z9uITJ_U_M
Useful: YES

A. Key points
1. Strategy name: "Deep Ocean Treasure". It is a hedged, trend-following sale of quarterly (LEAPS-style) index options.
2. Universe: Nifty, Bank Nifty, Sensex, or any underlying whose options have a tight spread. Filter: (Ask − Bid)/LTP ≤ 0.25% (the speaker says the exchange benchmark is 0.5%).
3. Chart: 2-hour timeframe, line chart (close), 21-period VWMA.
4. Check the chart only at the 2H candle closes: 11:15, 13:15 and 15:15. On NSE the 2H candles run 09:15–11:15, 11:15–13:15, 13:15–15:15, plus a 15-minute stub from 15:15 to 15:30.
5. Signal: close crosses above the 21 VWMA → sell an OTM PUT. Close crosses below → sell an OTM CALL. Always in the market (stop-and-reverse).
6. Short strike: a round strike (multiple of 500 or 1000), OTM, premium ₹250–450. Choose the one closest to ₹350.
7. Expiry roll: trade the current-quarter expiry until the 20th of the quarter's middle month, then use the next quarter's expiry. Calendar: Jan 1–Feb 20 → Mar; Feb 21–May 20 → Jun; May 21–Aug 20 → Sep; Aug 21–Nov 20 → Dec; Nov 21 onward → next Mar.
8. Hedge: never hold the short overnight unhedged. Buy a MONTHLY-expiry OTM option of the same type, at most 700 pts from the short strike, premium ₹40–60 (target ₹50). If a ₹50 hedge exists only 500 pts away, take the closer one.
9. Exit/reverse: on the opposite 2H-close crossover, close both legs and open the reverse trade.
10. Frequency: about 20 trades per quarter (6–7 per month).
11. Capital: about ₹12 lakh margin for 10 hedged lots. The lot size is not stated, so this is likely stale.
12. CLAIM: net average about 250 Nifty points per quarter after about 1.5 points of hedge and slippage cost.

B. Rules
- R1 — Rule: 2H close vs 21 VWMA stop-and-reverse. Cross above → sell OTM PE. Cross below → sell OTM CE. | Type: options | Market: Nifty/BankNifty/Sensex | Timeframe: 2H | Entry: at the 2H candle close (11:15/13:15/15:15) that crosses the 21 VWMA | Stop: no price stop; the opposite crossover close is the exit | Exit: opposite cross → square off both legs and reverse | Conditions: spread filter (R5); hedge (R4) | Data needed: 2H OHLCV of the index (volume of futures or index proxy), option chain history | Testable: yes | Claim: about 250 pts/quarter net; about 20 trades/quarter | Clarity: high
- R2 — Rule: short-strike selection. Choose a round strike (multiple of 500/1000), OTM, LTP in ₹250–450, minimising |LTP − 350|. | Type: options | Market: Nifty | Timeframe: at entry | Entry: as R1 | Stop: per R1 | Exit: per R1 | Conditions: quarterly expiry from R3 | Data needed: quarterly option chain LTPs | Testable: yes | Claim: none | Clarity: high
- R3 — Rule: quarterly expiry roll on the 20th of the quarter's middle month (calendar in A7). | Type: options | Market: Nifty | Timeframe: calendar | Entry: new trades go to the next-quarter expiry after the 20th | Stop: n/a | Exit: existing positions are exited only on reversal (the notes do not say whether open trades are rolled on the 21st; number not given) | Conditions: none | Data needed: expiry calendar | Testable: yes | Claim: none | Clarity: medium
- R4 — Rule: hedge every short with a monthly OTM option of the same type, ≤700 pts beyond the short, premium ₹40–60 (≈₹50). Prefer the closer strike if ₹50 is available at 500 pts. | Type: options | Market: Nifty | Timeframe: at entry | Entry: same time as the short | Stop: n/a | Exit: with the short leg | Conditions: when the monthly hedge expires before the quarterly short, the hedge must be re-bought for the next month (not stated) | Data needed: monthly option chain | Testable: yes | Claim: hedge cost included in "1.5 pts" | Clarity: medium
- R5 — Rule: trade only underlyings and strikes where (Ask − Bid)/LTP ≤ 0.25%. | Type: options | Market: any | Timeframe: at order | Entry: filter | Stop: n/a | Exit: n/a | Conditions: none | Data needed: live bid/ask | Testable: partly (needs historical quotes) | Claim: none | Clarity: high
- R6 — Rule: check the screen only at the 2H closes (11:15, 13:15, 15:15) and ignore intra-candle moves. | Type: options | Market: Nifty | Timeframe: 2H | Entry/Stop/Exit: per R1 | Conditions: none | Data needed: none | Testable: yes (compare with signals on any close) | Claim: none | Clarity: high

C. Forecasts to track: none.

D. Comment
- What is new: always-in-market reversal using quarterly premium decay, plus a cheap monthly hedge. The whole system is mechanical and testable.
- Weaknesses: the hedge is a calendar mismatch (a monthly long against a quarterly short), so risk is not truly defined, and a gap past the 700-pt wing can still hurt. A "1.5 points" all-in cost is implausibly low when each hedge costs about ₹50 (transcript/Gemini may be wrong). Also, a 21-VWMA crossover in a range market gives many whipsaws.

---

### Video 2: 11 Manufacturing Stocks every Investor should watch! | Angel One for Investors (English) | 7E772mDH_Fw
Useful: PARTLY (a data snapshot and theme list. The Gemini "rules" are mostly NOT the speaker's.)

A. Key points (company names corrected where obvious. "EITA/AITA" = EBITDA margin.)
1. SJS Enterprises: 27 straight quarters of growth; sales +24.5% YoY; EBITDA margin 29.6%; ROE 22%; ROCE 28.6%; negligible debt; m-cap ~₹8,000 cr; P/E ~42; 66 MFs hold. Risk: raw-material inflation could cut the margin by 50–60 bps.
2. "Gervari" = Garware Hi-Tech Films (likely): 87% of revenue from high-value films; 3,000+ SKUs; EBITDA margin ~29%; no debt; revenue growth guidance 15–20%; margin 23–27% from FY27; m-cap ~₹16,800 cr; P/E ~43; 32 funds.
3. Quality Power: order book ~₹1,900 cr; revenue growth 20% in FY27, target 50% in FY28; ROCE 31.5%; ROE 25%; EBITDA margin 43%; low debt; m-cap ~₹11,000 cr; P/E ~83; 26 funds.
4. Premier Energies: solar cell/module capacity 2.3 GW / 3.6 GW, aiming for 10 GW+ integrated; revenue +34%; PAT +53%; margins >30%; order book ₹15,000 cr; ROE 42%; ROCE 33%; m-cap ~₹46,000 cr; P/E ~28; 129 funds.
5. Inox India: cryogenic equipment, customers in 100+ countries, ₹200 cr aerospace order; growth 18–20%; ROCE 33.5%; ROE 26%; m-cap ~₹19,000 cr; P/E ~75; 42 funds.
6. "Sudep" = Sudeep Pharma (likely): entering battery-grade iron phosphate; ROCE 28%; ROE 25%; m-cap ~₹13,000 cr; P/E ~71; 33 funds.
7. "Unimicrospace" = Unimech Aerospace (likely): 96% export; 4-yr CAGR >60%; m-cap ~₹7,600 cr; P/E ~106; 2 funds.
8. Mazagon Dock: m-cap ~₹1.03 lakh cr; P/E ~36; 127 funds.
9. Indo-MIM: 1,150+ customers; sales growth ~26%; ROCE 25%; ROE 23%; m-cap ~₹43,000 cr; P/E ~66; 107 funds.
10. "Serma SGS" = Syrma SGS: sales +53%; D/E 0.14; m-cap ~₹28,000 cr; P/E ~76; 97 funds.
11. "Scient" (high-reliability electronics; maybe Cyient DLM — verify): order book ₹2,600 cr; m-cap ~₹6,500 cr; P/E ~79; 23 funds.
12. Macro: manufacturing is 16–17% of GDP, with double-digit CAGR over FY23–26. Drivers: China+1, PLI, Make-in-India and the semiconductor mission.

B. Rules (rewritten. Thresholds are **[GEMINI-INVENTED]** from the list, not stated by the speaker.)
- R1 — Rule: screen manufacturing stocks with ROE ≥ 20% AND ROCE ≥ 25% AND D/E < 0.5. | Type: investing | Market: India cash | Timeframe: annual | Entry: buy all that pass at rebalance (rebalance frequency not given) | Stop: number not given | Exit: fail screen at rebalance | Conditions: manufacturing sector | Data needed: ROE, ROCE, D/E history | Testable: yes | Claim: none (Gemini) | Clarity: medium
- R2 — Rule: "Avoid P/E > 70". **The speaker's own list includes six stocks with P/E >70**, so this is NOT the speaker's rule. Test it as a separate valuation cap. | Type: investing | Market: India | Timeframe: annual | Entry: P/E ≤ 70 | Stop: n/a | Exit: n/a | Conditions: none | Data needed: P/E | Testable: yes | Claim: none | Clarity: low (source doubtful)
- R3 — Rule: "Order book ≥ ₹10,000 cr". Only 1 of 11 stocks passes, so this is a Gemini artefact. A better testable form is order book / TTM revenue ≥ 2× (number not given by the speaker). | Type: investing | Testable: yes | Clarity: low
- R4 — Rule: number of MF holders > 30 as an institutional-confidence filter. | Type: investing | Market: India | Timeframe: quarterly | Entry: MF count > 30 | Data needed: MF holding counts | Testable: yes | Claim: none | Clarity: medium
- R5 — Rule (logical): overweight Indian manufacturing (China+1, PLI). Do not chase high P/E; wait for a pullback (pullback size not given). | Type: investing/macro | Testable: partly | Clarity: low

C. Forecasts to track: Quality Power revenue growth 20% in FY27 and 50% in FY28 (company target). Garware margin 23–27% from FY27. Premier Energies 10 GW+ integrated (date not given).

D. Comment: useful as a dated fundamentals snapshot (video date not given; re-verify all numbers). The Gemini thresholds contradict the stocks shown, so do not treat them as the speaker's method.

---

### Video 3: How to Find 100 Bagger Stocks? 6-Step Process | Shankar Nath | 7as0IPzb7io
Useful: YES

A. Key points
1. EPS growth ≥ 10%/yr, preferably ≥ 20%.
2. P/E expansion is the second engine. Gemini says "P/E trending up over the past 5 years".
3. M-cap ≤ ₹10,000 cr.
4. ROC ≥ 15%.
5. Gross margin > 35% for ≥ 3 consecutive years.
6. A moat (brand, patents, switching costs, low cost, network): qualitative.
7. Owner-operator: promoter holding > 50%, and a founder or long-term owner.
(The title says 6 steps but Gemini lists 7.)

B. Rules
- R1 — Rule: 100-bagger screen: m-cap ≤ ₹10,000 cr AND 5Y EPS CAGR ≥ 20% (≥10% minimum) AND ROCE ≥ 15% AND gross margin > 35% in each of the last 3 years AND promoter holding > 50%. | Type: investing | Market: India cash | Timeframe: annual rebalance (number not given) | Entry: buy all that pass | Stop: number not given | Exit: number not given (test: fail screen) | Conditions: founder-led (manual) | Data needed: EPS history, ROCE, gross margin, promoter %, m-cap | Testable: yes | Claim: higher 100-bagger probability | Clarity: high
- R2 — Rule: P/E re-rating condition. Gemini's "P/E rising over the past 5 yrs" means buying after re-rating has already happened, which works against the idea. Test both forms: (a) current P/E ≤ 5Y median (room to expand) vs (b) P/E slope over 5Y > 0. | Type: investing | Data needed: P/E history | Testable: yes | Clarity: low (Gemini wording illogical)
- R3 — Rule: moat check (qualitative). | Type: investing | Testable: no | Clarity: low

C. Forecasts: none.

D. Comment: a clean, numeric small-cap quality screen. Gross margin > 35% excludes most manufacturers (biased to brands/IT/pharma). The P/E-trend item is probably Gemini misreading "P/E expansion potential".

---

### Video 4: India's Breakout Decade | Rakesh Jhunjhunwala, Madhusudan Kela | ET Now (2021) | 7sZwr9waTGY
Useful: PARTLY

A. Key points
1. View (2021): a 5–7 year commodity bull cycle, especially steel. Top themes: PSU banks and disinvestment candidates.
2. Example: Tata Communications at a panic bottom, a 90 lakh-share deal at ₹235 that went to ₹800–900 within a month (year not given).
3. Expected equity returns 15–24%/yr (average 18–21%). Sector bets held 5–7 years.
4. PSB count: 27 in 2015 (Gemini; the actual consolidation is usually counted from 27 in 2017) → 12 now → target 8. About ₹10 lakh cr operating profit, offset by large provisions.
5. "No fixed formulas." Uses macro, sentiment ("cocktail-party chatter") and four drivers: exports, consumption, government spending, savings.

B. Rules (Gemini's entry/stop/exit numbers — cost-to-income > 45%, 200 DMA, 15% trailing, 3× volume, 5% stop — are **[GEMINI-INVENTED]**. The speakers said there are no fixed formulas.)
- R1 — Rule: buy PSBs and announced disinvestment candidates; hold 3–4 years. | Type: investing | Market: India | Timeframe: 3–4 yrs | Entry: on a disinvestment announcement (speaker); other entry numbers not given | Stop: number not given | Exit: 3–4 yrs | Conditions: none | Data needed: disinvestment announcement dates, prices | Testable: yes (event study) | Claim: post-sale upside | Clarity: medium
- R2 — Rule: hold commodity/steel stocks for 5–7 years from 2021. | Type: investing/macro | Timeframe: 5–7 yrs | Entry: 2021 | Exit: 2026–2028 | Testable: yes (forecast check) | Clarity: medium
- R3 — Rule: buy panic bottoms with huge volume (anecdote). A testable form: daily volume ≥ X × 20-day average after an index drawdown ≥ Y%. X and Y are number not given. | Type: swing/positional | Testable: partly | Clarity: low
- R4 — Rule: prefer sectors where exports, consumption, government spending and savings are all rising. | Type: macro | Testable: partly (indicators exist; thresholds not given) | Clarity: low

C. Forecasts to track
- Commodity/steel bull run lasting 5–7 years from 2021 → check by 2026–2028 (Nifty Metal vs Nifty).
- PSB consolidation to 8 banks (date not given).
- Equity returns of 18–21% average (horizon not given).

D. Comment: the main value is a dated forecast that can be scored now (end-2026 is inside the window). Gemini filled in precise trading parameters that the speakers never gave, so those must not be tested as "RJ rules".

---

### Video 5: Zerodha Streak Algo Trading Strategy: 906% Profit with Option Buying in Bank Nifty | CashParency Tv | 80kf-dqT5eo
Useful: PARTLY

A. Key points
1. Bank Nifty, 5-min chart, no indicators.
2. Trigger: the "10-10 candle". Gemini says "the 10th 5-min candle" (09:15 + 9×5 = the 10:00–10:05 candle). It more likely means the **10:10 candle (10:10–10:15)**. Ambiguous; test both.
3. Put buy: enter when price breaks the LOW of that candle. Gemini calls a break of the HIGH the "exit", which really works as a stop/reversal.
4. SL max 40 points; target 200 points. Index or option points not given.
5. One trade per day; 10 lots fixed. CLAIM: fewer lots are unprofitable after costs (illogical, because costs scale with lots).
6. CLAIM: 906% cumulative return, max DD ~2.5%, win rate "~60% (15 wins out of 33 losses)". These numbers are inconsistent: 15/48 = 31%. Transcript/Gemini may be wrong.
7. A call-side mirror is not described (number not given).

B. Rules
- R1 — Rule: mark the high/low of the 10:10 5-min candle (alt: the 10:00 candle). Buy an ATM Bank Nifty PE when the index breaks below the low. SL = break above the candle high OR 40 pts, whichever is first. Target = 200 pts. Max 1 trade/day. Square off at EOD (time not given). | Type: intraday/options | Market: Bank Nifty | Timeframe: 5m | Entry: break of the candle low | Stop: 40 pts / candle high | Exit: +200 pts or EOD | Conditions: none | Data needed: Bank Nifty 5m index + option prices | Testable: yes | Claim: 906% return, 2.5% DD, ~60% win (inconsistent) | Clarity: medium
- R2 — Rule (mirror, untested assumption): buy CE on a break of the high. | Testable: yes | Claim: none | Clarity: low (not stated)

C. Forecasts: none.

D. Comment: cheap to backtest and well defined once the candle is fixed. A 200:40 target with only 1 trade/day means a low hit rate, so the 906% / 2.5% DD claim is very doubtful (Streak backtests often ignore option premium and slippage). Weekly BN expiries no longer exist, so premium behaviour has changed.

---

### Video 6: Buffett on the Berkshire "Compounding Machine" | Yahoo Finance | AnDRZBwPMuw
Useful: PARTLY (one principle only)

A. Key points
1. Every Berkshire unit should be a "compounding machine".
2. Size drags on performance. Buffett wrote this when he closed the partnership to new money at about $40 million; Berkshire is now "three hundred and sixty-eight" (unit cut; transcript may be wrong).
3. Energy and home-building businesses did not exist 20–30 years ago.

B. Rules
- R1 — Rule: expect returns to fall as AUM/company size grows. Prefer smaller funds/companies at equal quality. | Type: investing | Market: any | Timeframe: long | Entry/Stop/Exit: n/a | Data needed: fund AUM vs subsequent alpha | Testable: partly | Claim: size is a drag | Clarity: medium

C. Forecasts: "Berkshire will continue to do very well" (no time frame).

D. Comment: a known principle. It is testable on Indian MFs (AUM bucket vs next-3Y excess return), but it is not new.

---

### Video 7: Level 1 | How to choose a stock? | Fundamental Analysis (Tamil) | Madurai Veeran Money Coach | BD0_RMEVZqE
Useful: PARTLY

A. Key points (example company = Ratnamani Metals & Tubes, owner Prakash M. Sanghvi)
1. Segments: steel tubes/pipes 93%, bearing rings 6%, pipe auxiliary support 1%.
2. Domestic 76%, export 24%. Exporters need a tariff and shipping-route (Red Sea/Iran) risk check.
3. 5Y and 3Y sales growth are double-digit, and profit growth is double-digit.
4. Stock price CAGR 21% over 10 years.
5. FII holding 11% (e.g. Nalanda India Fund). Holders above 1% are named in the shareholding pattern; the public category is below 1%.
6. Employee cost / sales: IT companies ~53% vs this company ~5%.
7. Stock down 31% in 1 year (from "3000-something" to "200…"; transcript may be wrong).
8. ROE 16%, ROCE 21%. Rule: ROE and ROCE should be double-digit over 5 years.

B. Rules
- R1 — Rule: buy only if 5Y average ROE ≥ 10% AND 5Y average ROCE ≥ 10% AND 3Y and 5Y sales CAGR ≥ 10% AND 3Y and 5Y profit CAGR ≥ 10%. | Type: investing | Market: India | Timeframe: annual | Entry: pass screen | Stop: number not given | Exit: number not given | Conditions: none | Data needed: Screener 5Y data | Testable: yes | Claim: none | Clarity: high
- R2 — Rule: if export share ≥ ~20% (speaker's example 24%; threshold not given), check tariff/shipping-route exposure before buying. | Type: investing | Testable: partly | Clarity: low
- R3 — Rule: segment concentration check (main segment share; here 93%). | Type: investing | Testable: no (qualitative) | Clarity: low
- R4 — Rule: FII holding present (here 11%) as a quality signal. Threshold not given. | Type: investing | Testable: yes | Clarity: low

C. Forecasts: none.

D. Comment: a basic Screener walk-through. The "double-digit" thresholds are loose but testable. The employee-cost comparison is educational, not a rule.

---

### Video 8: FIIs Are Back! ₹61,000 Crore Invested in These 10 Stocks! | Grow With Abhii | DCUQ1su98gk
Useful: PARTLY

A. Key points (most stock names were removed by the filter)
1. FII stake rises (Jun → Sep quarter): 12.76% → 18.26%; 15.39% → 16.37%; Q1 5.19% → Q2 9.84%.
2. Valuations: P/E 159 (high), P/E 116, and P/E 720 (in a stock Eternal holds a stake in? transcript may be wrong).
3. One stock: price +33.03% after Q2; another −6% loss in Q2.
4. Post-Q2 performance: "Velsp Corporation" +78.53% (Welspun Corp? transcript may be wrong), Lenskart +33.3%, LIC −8.44%, "NSL India" −6.76% (NSDL? transcript may be wrong).
5. FIIs normally hold 11–15% in one of these names. A promoter holds 71.97% in another.
6. Shares added 4.72 crore. Dates mix "since Sep 2025" and "after Jun 2026" (inconsistent).
7. Risks: NPAs (for a lender), project delays → free-cash-flow stress, rapid store expansion → execution risk.

B. Rules
- R1 — Rule: buy stocks where FII holding increased ≥ X percentage points QoQ (examples +1 to +5.5 pp; X not given). Hold for 1 quarter and measure the return vs Nifty. | Type: investing/positional | Market: India | Timeframe: quarterly | Entry: after shareholding disclosure (~21 days after quarter end) | Stop: number not given | Exit: next quarter (assumed for test) | Conditions: none | Data needed: quarterly shareholding, prices | Testable: yes | Claim: winners like +78.53% and +33.3% (cherry-picked) | Clarity: medium
- R2 — Rule: warn when P/E > 100 even with FII buying. | Type: investing | Testable: yes | Clarity: low

C. Forecasts: none dated.

D. Comment: "follow FII stake increases" is testable but a known factor. The video also shows losers (LIC, NSDL), so the edge is unproven. Shareholding data is published with a lag.

---

### Video 9: How to Find Multibagger Stocks in the Small-Cap Space | Kushal Lodha Clips | DdFMUnvXyDM
Useful: PARTLY

A. Key points
1. Real risk lies in the business and management. Small caps can fall 30–40% on liquidity but recover if the business is good.
2. 279 small caps grew profit > 20% (period not given).
3. CLAIM: 10-year return of small/mid caps is 20–23% vs large caps 12–13% (looks high vs index TRI; verify).
4. Small-cap P/E: 18.8× in Apr 2023 → 32.5× in FY26. Large cap 21× and mid cap 21.9× in FY26. Removing some names would make large-cap P/E ~28–30.
5. Use PEG, not P/E. PEG on FY28 earnings: large cap 1.9, small cap 0.9. Small-cap P/E on FY28 earnings is expected at 20.4×.
6. The domestic-India story is 59% of the small-cap space vs ~33% of large cap (heard "3 टू 33%"; transcript may be wrong), excluding financials and exporters.
7. Peter Lynch analogy: he held about 200 stocks.

B. Rules
- R1 — Rule: rank or choose stocks/segments by PEG (forward P/E ÷ expected PAT growth). Prefer PEG < 1. | Type: investing | Market: India | Timeframe: annual | Entry: PEG < 1 | Stop: number not given | Exit: number not given (test: PEG > 1.5) | Conditions: none | Data needed: forward EPS estimates | Testable: partly (needs consensus estimates) | Claim: small-cap PEG 0.9 < large-cap 1.9 | Clarity: medium
- R2 — Rule: hold through 30–40% liquidity drawdowns in small caps if the business is intact. | Type: investing | Testable: partly | Clarity: low

C. Forecasts to track
- Small-cap P/E on FY28 earnings ~20.4× (implies strong small-cap earnings growth through FY28). Check in 2028.
- Small caps outperform large caps (horizon not given).

D. Comment: PEG relies on analyst forecasts, which are usually too optimistic for small caps. The 20–23% 10Y small-cap figure is likely period-selected.

---

### Video 10: Buffett & Munger: Here Are The Economic Principles To Look For (1995) | Adam J. Mead | DlpeeIzQkfI
Useful: NO — the kept lines are only the question plus a "castle invites attackers" (moat) remark. No rule and no number.

---

### Video 11: Find the Top 1% Stocks with This Screener | Build Your Own GARP Screener | Moneytalks by Groww | EkE5MPSBj0c
Useful: YES

A. Key points
1. Goal: cut about 500 stocks down to about 20.
2. Growth-stock target: about 30% growth. Some investors want 15–20%.
3. Base filters: 5Y sales growth > 15%; operating profit growth > 10%; 5Y EPS growth > 12%; 5Y average ROE > 15%; 3Y average ROCE > 15%.
4. Value variant: P/E 10–15.
5. Optional: change in FII holding > 0.5. **The speaker says "0.5 means 5%". That is wrong: 0.5 = 0.5 percentage points.**
6. Optional: m-cap ≥ ₹10,000 cr; 3Y sales growth > 10%; promoter holding ≥ 20% (or 30–40%).
7. Cash-quality check: CFO / EBITDA ≥ 65–70%. Example of failure: Gensol ("JSOL"), which had net profit but negative cash flows.
8. Red flag: 25–30% of profit not coming from operations (other income).
9. PEG: P/E "पीस" (likely 30; transcript may be wrong) ÷ 20% growth = 1.5.

B. Rules
- R1 — Rule: GARP screen: 5Y sales CAGR > 15% AND op-profit growth > 10% AND 5Y EPS CAGR > 12% AND 5Y avg ROE > 15% AND 3Y avg ROCE > 15% AND 3Y sales CAGR > 10% AND promoter ≥ 20%. | Type: investing | Market: India | Timeframe: annual | Entry: pass | Stop: number not given | Exit: fail at rebalance (assumed) | Conditions: optional m-cap ≥ ₹10,000 cr | Data needed: Screener fundamentals | Testable: yes | Claim: top 1% stocks | Clarity: high
- R2 — Rule: cash conversion filter: operating cash flow / EBITDA ≥ 65% (preferably 70%), averaged over years (period not given). | Type: investing | Testable: yes | Claim: avoids Gensol-type blowups | Clarity: high
- R3 — Rule: exclude if other (non-operating) income ≥ 25% of profit. | Type: investing | Testable: yes | Clarity: high
- R4 — Rule: value variant: P/E 10–15 plus the quality filters of R1. | Type: investing | Testable: yes | Clarity: high
- R5 — Rule: FII/DII holding increase > 0.5 pp in the last quarter. | Type: investing | Testable: yes | Clarity: medium (speaker's unit error)

C. Forecasts: none.

D. Comment: the best-specified fundamental screen in this packet. The CFO/EBITDA ≥ 65% and other-income filters are practical fraud/quality guards. Fix the 0.5-vs-5% unit error before use.

---

### Video 12: Multibagger Stocks Kaise Dhunde? 5 Powerful Tips | Pradeep Profit Engine | HflziXhy3lQ
Useful: NO — only generic advice (low debt, good business, avoid penny stocks) with no numbers.

---

### Video 13: 3 Long Term Investments – Less Risk, More Wealth | Rahul Jain – Hindi | JLwq9fjHkGk
Useful: YES (allocation templates with checkable maths)

A. Key points
1. Risk types: High = increased SIPs when the market fell. Medium = kept SIPs. Low = stopped SIPs after a 5/8/10% fall.
2. HIGH plan (₹5,000/month, 20 yrs): 40% multi-asset allocation fund (₹2,000), 30% mid cap (₹1,500), 30% small cap (₹1,500).
3. 10Y category returns (Morningstar): MAAF 10.90%, mid cap 16.63%, small cap 17.44%.
4. Corpus without step-up: 17.24 L + 28.74 L + 32.36 L = 78.34 L. **Verified: 17.24 / 28.75 / 32.37 L.**
5. With 10%/yr step-up: 35.4 + 50.69 + 55.98 = 1.42 cr. **Verified.** The portfolio return is claimed at ~16%; the computed IRR is about 15.3%.
6. Margin of safety: subtract 3% from the expected return (16 → 13%) → "~₹1 cr". The computed figure at 13% with step-up is about ₹1.11 cr.
7. Typical MAAF mix: ~70% equity, 18% debt, 9–10% gold/silver. Its large-cap weight is ~40–50%, mid cap 10–15%, small cap <10%. So no separate large-cap fund is needed.
8. Small caps fell up to 28% in the "US–Israel–Iran war" and then recovered 15%.
9. MEDIUM plan: 50% balanced advantage fund (BAF), 50% flexi cap. 10Y category returns: BAF 8.34%, flexi 13.87%. With step-up: 34.27 + 61.11 = 95.38 L (verified). Blended 12.30% − 3% = 9.30% → "72–73 L" (computed about 75 L).
10. BAF example: equity cut from 82–83% to 57%, then to 49–50% as valuations rose.
11. LOW plan: 50% Nifty 500 index fund, 50% FD/debt. Nifty 500 10Y 14.41%; FD assumed 6.5%. Corpus without step-up: 34.86 + 12.32 = ~47 L (verified).
12. CLAIM: India's GDP could be 4× in 20 years.

B. Rules
- R1 — Rule: high-risk SIP mix 40/30/30 (MAAF/mid/small) with a 10% annual step-up. Plan with 10Y category return − 3%. | Type: investing | Market: India MFs | Timeframe: 20 yrs | Entry: monthly SIP | Stop: none | Exit: 20 yrs | Conditions: increase SIP in falls | Data needed: category NAV indices | Testable: yes (rolling 10/15Y backtest) | Claim: ~16% portfolio return | Clarity: high
- R2 — Rule: medium-risk mix 50/50 BAF/flexi cap with 10% step-up. Plan at blended − 3%. | Type: investing | Testable: yes | Claim: 12.3% blended | Clarity: high
- R3 — Rule: low-risk mix 50/50 Nifty 500 index fund / FD-debt. | Type: investing | Testable: yes | Claim: 14.41% Nifty 500 10Y | Clarity: high
- R4 — Rule: planning haircut: use (historical return − 3 pp) for corpus targets. | Type: investing | Testable: partly | Clarity: high

C. Forecasts to track: India GDP ~4× within 20 years (by ~2046).

D. Comment: the corpus maths checks out (small rounding differences). The weakness is extrapolating one 10-year window. Small-cap 17.44% partly reflects the 2020–24 boom. The fixed 3% haircut is arbitrary.

---

### Video 14: Warren Buffett's Most Iconic Lecture EVER | Investor Center | JXLJkUWidFU
Useful: PARTLY

A. Key points
1. Bird-in-hand test: at 15% interest you must get "two birds out of the bush in five years" to equal one in hand. At 3% it is far easier. Valuation depends on interest rates.
2. Graham-style quant cheapness: Kansas City Life traded at < 3× earnings (≈ 35% earnings yield) while its policies assumed 2% interest. Mispricing can persist because people "behave peculiarly".
3. Dow history: 1900–1921: 66 → 71. 1921–Sep 1929: 71 → 381. 1948–1965: ~180 → ~1,000. End-1964 "864" → end-1981 "865" (actual ≈ 874 → 875; transcript may be wrong). Flat for 17 years.
4. Pension funds put a record low of 9% of new money in stocks in 1978, when stocks were cheap (vs much higher around 1970). This is a contrarian sentiment signal.
5. Avoid airline stocks (his "800 number" joke).
6. Hire for integrity over +20 IQ points. Berkshire has 13.8 people at HQ.
7. Don't sell a wonderful business just because the price looks high.
8. US per-capita output rose every decade, including the 1930s (+13%). Best decade was the 1940s (+36%).

B. Rules
- R1 — Rule: compare earnings yield (E/P) with the risk-free rate. Buy when the stock's earnings yield is many times the bond yield (example: 35% vs 2%); be cautious when rates are high (15%). | Type: investing/macro | Market: any | Timeframe: long | Entry: E/P − G-sec yield ≥ X (X not given) | Stop: n/a | Exit: n/a | Data needed: index/stock E/P, 10Y G-sec | Testable: yes | Claim: none | Clarity: medium
- R2 — Rule: contrarian sentiment: institutional equity allocation of new money at record lows = buy zone (9% in 1978). | Type: macro | Testable: partly (Indian analogue: MF equity net flows / SIP stoppage ratio) | Clarity: low
- R3 — Rule: avoid structurally poor industries (airlines). | Type: investing | Testable: partly | Clarity: medium
- R4 — Rule: don't sell outstanding businesses on valuation alone. | Type: investing | Testable: partly | Clarity: low

C. Forecasts: none.

D. Comment: R1 (rate-adjusted valuation) and R2 (allocation sentiment) are useful macro gauges. The rest is philosophy.

---

### Video 15: If I Were To Invest 5 Lacs in Quality Stocks For LONG TERM (2030) (Ft Saurabh Mukherjea) | Rahul Jain | Kb0lkFPoZeE
Useful: YES

A. Key points
1. Accounting red flags:
   - something growing faster than revenue over the last 5 years (item cut by the filter; likely receivables or other balance-sheet items — number not given);
   - promoter sits on the audit committee;
   - D/E > 1.5 → exclude;
   - board all from one community;
   - related-party transactions > 10% of cost base.
2. Fundamentals: pre-tax ROCE ≥ 15% in each of the last 5 years (previously 10 years; shortened because of Covid FY20–21). 5Y revenue growth ≥ 10% (double-digit).
3. Logic: pre-tax 15% ≈ post-tax 12%, which is roughly India's cost of capital.
4. Cyclicals: boom ROCE looks great, but in 3–4 years it can fall to 8–10%. Look for 20 years with ROCE mostly > 15%.
5. Moat test: if rivals cut prices by 20%, would customers leave?
6. Return identity: return = EPS growth + change in P/E + dividend yield. Mid-teens EPS growth + 1% dividend = 16%. Tolerate ~2%/yr de-rating (~15% cumulative over 5 years). More than that pushes returns toward 10%.
7. Valuation checks:
   - (a) current P/E vs 10Y average: OK if ≤ 10–15% above;
   - (b) premium vs history the same way;
   - (c) vs Nifty P/E (~20–21): a stock at 30 is about 1/3 above, so be careful.
8. CLAIM: India's earnings growth is at a 30-year low. Fundamentals are not better than 10 years ago.
9. He put half his wealth abroad 3.5 years ago. TransDigm example: 95% share of airline seat belts, ROCE 18–19%, EPS growth 15% (4% volume + 7% price ≈ 11% revenue, plus buyback), at P/E 15–16.
10. Fee example: a $15 benchmark ≈ 18% INR return. S&P ~14% in USD.
11. Themes if a US trade deal brings tariffs of 15–20%: light industrials, auto ancillaries, textiles, engineering, medical devices, FMCG/processed-food exports.
12. Middle-class debt CAGR close to 20% over 5 years. GST and AI job losses hurt. FMCG needs high-teens earnings growth to justify P/E 40–60.
13. RBI will have to cut if CPI is ~0.25%.

B. Rules
- R1 — Rule: exclude if D/E > 1.5, OR promoter on the audit committee, OR related-party transactions > 10% of cost base. | Type: investing | Market: India | Timeframe: annual | Entry: pass | Stop: n/a | Exit: fail | Conditions: none | Data needed: annual reports (RPT, committee composition), D/E | Testable: partly (D/E yes; others manual) | Claim: avoids accounting blowups | Clarity: high
- R2 — Rule: pre-tax ROCE ≥ 15% in EACH of the last 5 years AND 5Y revenue CAGR ≥ 10%. | Type: investing | Testable: yes | Claim: mid-teens returns to 2030 | Clarity: high
- R3 — Rule: buy only if current P/E ≤ 1.15 × 10Y average P/E; extra caution if stock P/E > 1.33 × Nifty P/E. | Type: investing | Testable: yes | Claim: limits de-rating to ≤ 15% over 5 yrs | Clarity: high
- R4 — Rule: expected 5Y return = EPS growth + dividend yield + annual P/E change. Reject if the expected return is < ~15% (threshold implied). | Type: investing | Testable: partly | Clarity: medium
- R5 — Rule: for cyclicals, require ROCE > 15% across a full cycle (~20 years mostly above 15%). | Type: investing | Testable: yes | Clarity: medium
- R6 — Rule: moat test: would customers leave if rivals cut prices 20%? | Type: investing | Testable: no | Clarity: low

C. Forecasts to track
- A quality portfolio built now should earn at least mid-teens (≈15–16%/yr) to 2030.
- If US tariffs on India are 15–20%: light industrials, auto ancillaries, textiles and medical devices gain vs China (date: after the deal).
- RBI rate cuts needed while CPI is very low (date not given).

D. Comment: the most rigorous framework in the packet. The P/E-vs-10Y-average rule and the return identity are directly testable. Weakness: "ROCE ≥ 15% in each year" removes turnarounds and young growth companies.

---

### Video 16: Introduction to the Principles of Warren Buffett | MoneyWorks4Me | L00iKMvCsnk
Useful: PARTLY (low)

A. Key points
1. CLAIM: ₹10,000 in Berkshire in 1965 → "close to ₹4 crore". The end date is not given and INR conversion is unclear (transcript may be wrong).
2. Look for understandable businesses, low debt and low capital-expenditure needs.

B. Rules
- R1 — Rule: prefer low-debt, low-capex businesses (thresholds not given; test form: capex/CFO < X). | Type: investing | Testable: partly | Clarity: low

C. Forecasts: none.

D. Comment: generic. The only extra idea is low capex intensity, and it has no number.

---

### Video 17: How to Find Multibagger Stocks Using Technical Analysis! | Definedge | L9ShfpP1mXw
Useful: YES

A. Key points
1. Multibaggers often break out after multi-year consolidation (example: 2018–2021 sideways, then a sharp move from 155; numbers partly unclear).
2. Point & Figure (P&F) removes sideways noise, so multi-month or multi-year breakouts are easy to scan.
3. Long term: 3% box P&F chart (≈ weekly/monthly view).
4. Patterns: Triple Top Buy; multi-column breakout (includes Triple Top, Diagonal Triple Top, Quadruple Top).
5. Examples: BSE breakout at 237 with a continued uptrend. HBL Engineering Triple Top at ~19–20 → 41; breakouts near 50, 60 and ~110 → 267 → 575.
6. Exit/trail: Double Bottom Sell (3% box).
7. Backtest (2005–2025), Triple Top Buy / Double Bottom Sell exit:
   - success ~47%; expectancy 1.4 ("फोर का" unclear; transcript may be wrong);
   - portfolio: max 5 open positions; capital ₹1 lakh vs "3 lakh" (inconsistent);
   - risk-reward 4.85; CAGR 9.8%.
8. Multi-column breakout: ~47% success, R:R 4.65 in the scan, 3.34 in the portfolio test (worse than Triple Top).
9. Medium term: 1% box; Double Top Buy, preferably above the bearish 45° trend line; avoid when there is a Double Bottom Sell.
10. Short term: 0.25% box (heard "25%"; transcript may be wrong); above the bearish 45° line; bullish ABC; bullish AFT (anchor-column follow-through).
11. Run the scanner every evening.

B. Rules
- R1 — Rule: P&F 3% box (close-based, reversal 3 boxes assumed; reversal not given). Buy on Triple Top Buy; exit on Double Bottom Sell; max 5 concurrent positions with equal weight. | Type: positional | Market: India cash | Timeframe: daily data, P&F 3% | Entry: Triple Top Buy | Stop: Double Bottom Sell | Exit: Double Bottom Sell | Conditions: none | Data needed: daily prices 2005–2025, P&F engine | Testable: yes | Claim: 47% win, R:R 4.85, CAGR 9.8% | Clarity: high
- R2 — Rule: same as R1 but entry on any multi-column breakout. | Type: positional | Testable: yes | Claim: 47% win, R:R 4.65 (scan) / 3.34 (portfolio) | Clarity: high
- R3 — Rule: medium-term: 1% box Double Top Buy above the bearish 45° trend line; skip if the last signal is Double Bottom Sell. | Type: swing | Testable: yes | Claim: none | Clarity: medium
- R4 — Rule: short-term: 0.25% box, price above the bearish 45° line + bullish ABC / AFT. | Type: swing | Testable: partly | Clarity: low

C. Forecasts: none.

D. Comment: a backtested, mechanical breakout system. However, the speaker's own CAGR of 9.8% is below Nifty buy-and-hold over 2005–25 (~12%), so the edge is weak as stated; it needs a stock-universe filter (e.g. with R1 from Video 11). The reversal size and position sizing were not given.

---

### Video 18: If I Had ₹2 Lakh: 5 Small Cap Stocks I'd Buy Today! (3-Year Target) | Investing with Dhan | MP9KJrXfYN4
Useful: PARTLY

A. Key points
1. Strong small caps corrected 30–40% from their peaks.
2. Stock 1 (industrial manufacturing; name not in transcript): m-cap ~₹3,600 cr; P/E 29–30; margin up from 14–15% to 16–17%; quarterly revenue ₹450–500 cr.
3. JK Paper: m-cap ~₹6,000 cr; P/E ~25; ROE 7.3 (not at peak profitability, i.e. cyclical trough).
4. Stock 3: m-cap ~₹2,000 cr; P/E ~25; operating margin ~15% in the latest quarter (some phases 4–5%).
5. Stock 4 (niche metals): m-cap ~₹3,000 cr; P/E ~29; OPM ~7% in FY19 → 16–18%; quarterly revenue ₹280–300 cr; OPM ~16%.
6. Nesco (commercial real estate/exhibitions, Mumbai land bank): m-cap ~₹8,500 cr; P/E ~21; OPM 50–65% historically, 53–57% recently, 47–57% in recent quarters; quarterly revenue ₹220–275 cr.
7. 3-year horizon; target numbers not given. (Conditional SIP feature = platform promotion, excluded.)

B. Rules
- R1 — Rule: buy small caps with operating margin expansion (OPM now ≥ OPM 5Y ago + 5 pp; threshold not given; example 7% → 16–18%) after a 30–40% drawdown from the 52-week/all-time high. | Type: investing | Market: India | Timeframe: 3 yrs | Entry: drawdown 30–40% + margin expansion | Stop: number not given | Exit: 3 yrs | Data needed: price history, quarterly OPM | Testable: yes | Claim: none | Clarity: medium
- R2 — Rule: buy cyclicals when ROE is depressed (example ROE 7.3%) at P/E ~25 — a cycle-trough idea. | Type: investing | Testable: partly | Clarity: low

C. Forecasts to track: these 5 small caps (incl. JK Paper, Nesco) over 3 years from the video date. Target not given; compare with Nifty Smallcap 250.

D. Comment: a stock-tip video with no defined method. The margin-expansion-after-drawdown idea is the only testable element.

---

### Video 19: How To Find MULTIBAGGER Stocks | Screener For Multibagger Stock | Stocks Pathshala With Anshul | NyPt0VuFbjQ
Useful: PARTLY (the filter names were partly cut out)

A. Key points (thresholds as heard; metric names in brackets are inferred where not stated)
1. [likely ROE] > 20%.
2. ROCE > 20%.
3. [unknown metric] > 20%.
4. Average ROCE over 3 years > 20%.
5. Debt filter (number cut out).
6. Sales growth over 3 years > 15%.
7. Profit growth over 3 years > 15%.
8. [likely 5Y sales or profit growth] > 15%.
9. [unknown] > 2%.
10. [unknown, maybe promoter pledge / payout / D/E] < 40%.
11. [unknown] > 2%.

B. Rules
- R1 — Rule: ROCE > 20% AND 3Y average ROCE > 20% AND [ROE] > 20% AND 3Y sales CAGR > 15% AND 3Y profit CAGR > 15% AND [5Y growth] > 15%. | Type: investing | Market: India | Timeframe: annual | Entry: pass | Stop: number not given | Exit: number not given | Conditions: debt filter (number not given) | Data needed: Screener data | Testable: yes (core part) | Claim: finds multibaggers | Clarity: medium (some metrics unknown)

C. Forecasts: none.

D. Comment: a stricter version of the Video 11 screen (20% ROCE). Several filters cannot be identified from the transcript, so watch the video to fill in the "> 2%" and "< 40%" metrics.

---

### Video 20: Multibagger Stock Secrets Revealed | Expert Investor Explains His 400x Strategy | Kushal Lodha #354 (Gaurav Sood) | NyW5VIhgcpY
Useful: PARTLY (personal story excluded)

A. Key points
1. Asset/SOTP mismatch: Unitech (2002, m-cap ₹54 cr). It owned 57–58% of a 350-room Radisson near Delhi airport, worth more than the whole m-cap, plus a 300-acre project of ~6,000 units. CLAIM: 400× by 2006.
2. Ashiana Housing: a founder who did not accept cash in real estate (a governance signal), and a new project ~10× the old scale. CLAIM: 100× by 2007.
3. Preferential warrants: pay 10% upfront, convert within 18 months. Warrant price ₹76 vs 7.6/share — conflicting; transcript may be wrong. The stock went to 300.
4. 2008: Nifty fell "40%" (the actual peak-to-trough was about 60%; transcript may be wrong). His portfolio fell 75%. A 70% concentration in one stock lost 90%. Leverage first used in Jul 2008.
5. Special situations: demergers (e.g. Vedanta), open offers (acquirer buys from the promoter, then an open offer to the public), covered calls.
6. FD after tax ~4.5% vs 6–7% pre-tax → negative real return.
7. Risk tolerance illustration: drawdown limits of 20% vs 30%.
8. CLAIM: South Korea index +74% in calendar 2025, led by Samsung and SK Hynix (>40% weight), forward P/E < 8. Memory-chip shortage. Data-centre market $5 bn in FY27 (context unclear).
9. A small oil-field services firm with ₹28–30 cr turnover won ~₹170 cr orders (Mizoram/Nagaland projects delayed).

B. Rules
- R1 — Rule: SOTP screen: buy when the market value of identifiable assets (stakes, land, hotels) ≥ 1× m-cap. | Type: investing | Market: India | Timeframe: 2–4 yrs | Entry: asset value/m-cap ≥ 1 (threshold implied) | Stop: number not given | Exit: number not given | Data needed: balance sheet, asset valuations | Testable: partly | Claim: 400× (anecdote) | Clarity: medium
- R2 — Rule: open-offer arbitrage: buy below the open-offer price after an announcement and tender the shares. | Type: special situation | Testable: yes (SEBI takeover data) | Claim: high probability, size uncertain | Clarity: medium
- R3 — Rule: demerger special situations (buy before or after the split; timing not given). | Type: special situation | Testable: partly | Clarity: low
- R4 — Rule: order-book/turnover jump: new orders ≥ 5× annual turnover (example 170/30). | Type: investing | Testable: partly | Claim: none | Clarity: low
- R5 — Rule: cap single-stock concentration and avoid leverage (lesson: 70% in one stock → −90%; caps not given). | Type: other | Testable: no | Clarity: low

C. Forecasts to track: the memory-chip shortage continuing (Samsung, SK Hynix); data-centre market $5 bn in FY27 (as heard).

D. Comment: the special-situations ideas (open offer, demerger, SOTP) are testable and less common on Indian YouTube. The multibagger stories are survivorship anecdotes.

---

### Video 21: How to Find Multibagger Stocks | Stock Screener for Long Term Picks | RSI Strategy | Investing with Harsh & Apoorva | Oo1xOb-BK6Y
Useful: YES

A. Key points
1. Monthly RSI (14) because daily/weekly RSI gives too many false signals.
2. Setup: monthly RSI touches or goes below 30, then later crosses above 70. Entry when RSI > 70 AND price above the monthly 9 EMA (entry allowed any time during the month).
3. Stay invested while monthly RSI > 70 AND the monthly candle closes above the 9 EMA. Exit if either fails, even briefly or by a small margin. Re-enter when both are restored.
4. Stray line: "RSI above 40 = strong recovery" (not used in the rules).
5. Screener: monthly RSI > 70 gave ~177 stocks; then check manually for a prior touch of 30.
6. Fundamental triggers to confirm: revenue growth up, EBITDA margin up, PAT growth up, new product/patent, capacity expansion, new orders, M&A.
7. CLAIMs (example Airfloa Rail Technology): 3,000%+ in 883 days ("33×"; 3,000% = 31×); 1,000%+ in 670 days; +30% in 2 months; other trades cost-to-cost or +6–7%.
8. Forecast: "market inflection point till March" → build positions (year not given; likely Mar 2027 — check video date).

B. Rules
- R1 — Rule: monthly RSI(14) ≤ 30 at some point, then a cross > 70. Enter when RSI > 70 and price > monthly EMA(9). Exit when RSI < 70 OR the monthly close < EMA(9). Re-enter when both conditions hold again. | Type: positional/investing | Market: India cash | Timeframe: monthly | Entry: as stated | Stop: RSI < 70 or close < 9 EMA | Exit: same | Conditions: optional fundamental trigger | Data needed: monthly OHLC, all NSE stocks | Testable: yes | Claim: 3,000% in 883 days, 1,000% in 670 days (cherry-picked) | Clarity: high
- R2 — Rule: confirm with at least one fundamental trigger (revenue growth up, margin up, PAT growth up, capex/orders). | Type: investing | Testable: partly | Clarity: medium

C. Forecasts to track: "Market inflection until March" — accumulate (year not given).

D. Comment: precise and testable. The "RSI < 70 = exit" rule is very tight on a monthly chart. Since the RSI is only final at month close, define the exit on the monthly close or there will be look-ahead/whipsaw. Survivorship bias: a 30→70 swing in monthly RSI only shows up clearly after a huge move.

---

### Video 22: How do I Analyse Stocks? | Investment Masterclass | CA Rachana Phadke Ranade | POfmy7ZQAb4
Useful: PARTLY

A. Key points
1. Watchlist on a screening site (up to 1,000 stocks in the paid version; even 50 is many).
2. Price vs 50 DMA and 200 DMA: price about to cross both from below = bullish (Britannia example).
3. Median P/E line: Britannia median P/E 44; current P/E is close to the median.
4. Britannia: gross margin almost constant ~40%; net margin 10–12%; sales rising continuously since 2006.
5. Pre-built screens: "debt-free companies expected to give good quarterly results"; "good profit growth" (~42.76%/yr average in the result list); "good ROE track record" (3Y ROE 39); 10Y median sales growth.

B. Rules
- R1 — Rule: buy when price closes above both the 50 DMA and the 200 DMA (from below). | Type: positional | Market: India | Timeframe: daily | Entry: close > both MAs | Stop: number not given | Exit: number not given (test: close < 200 DMA) | Data needed: daily prices | Testable: yes | Claim: bullish sign | Clarity: medium
- R2 — Rule: valuation check: current P/E ≤ 10Y median P/E. | Type: investing | Testable: yes | Clarity: medium
- R3 — Rule: stable gross margin (variation not given) as a pricing-power check. | Type: investing | Testable: partly | Clarity: low

C. Forecasts: none.

D. Comment: educational. The P/E-vs-median rule duplicates Video 15 R3 (Video 15 is more specific). The DMA cross is a well-known, generic signal.

---

## 1. Top 10 most promising rules

1. **V1 R1–R4** — 2H close × 21 VWMA reversal selling hedged quarterly Nifty options: fully mechanical, with defined strikes, roll and hedge, so the whole thing is backtestable.
2. **V15 R2 + R3** — pre-tax ROCE ≥ 15% in every one of 5 years, plus revenue CAGR ≥ 10%, plus P/E ≤ 1.15× 10Y average: a clear quality + valuation discipline with a stated return logic.
3. **V11 R1 + R2 + R3** — GARP screen plus CFO/EBITDA ≥ 65% and other income < 25% of profit: cash-quality guards that remove accounting-risk names.
4. **V17 R1** — P&F 3% Triple Top Buy / Double Bottom Sell with max 5 positions: already backtested 2005–25 (47% win, R:R 4.85). Worth testing with a quality-universe filter because the stated CAGR (9.8%) is weak.
5. **V21 R1** — monthly RSI 30 → 70 with 9 EMA trailing: simple, objective, covers the whole market. Test it for survivorship bias and for exits based on month-end only.
6. **V3 R1** — 100-bagger screen (m-cap ≤ ₹10k cr, EPS CAGR ≥ 20%, ROCE ≥ 15%, GPM > 35% for 3 years, promoter > 50%): specific small-cap compounding filter.
7. **V15 R1** — exclusion rules D/E > 1.5, RPT > 10% of costs, promoter on audit committee: cheap red-flag filters that work as a base for any screen.
8. **V20 R2** — open-offer arbitrage: an event-driven, high-probability structure with public SEBI data available.
9. **V5 R1** — Bank Nifty 10:10 5-min candle breakout, SL 40 / target 200: fast to falsify intraday. The claimed stats are inconsistent, so test before believing.
10. **V8 R1** — QoQ FII stake increase → next-quarter return: a quarterly factor test using public shareholding data.

## 2. CSV

```csv
packet,video_id,title,rule,type,market,timeframe,entry,stop,exit,conditions,data_needed,testable,claim,clarity
"Packet_2026-12-01_02","3z9uITJ_U_M","Nifty LEAPS Option Selling Strategy (IBBM Academy)","2H close vs 21 VWMA stop-and-reverse: cross above = sell OTM quarterly PE; cross below = sell OTM quarterly CE","options","Nifty/BankNifty/Sensex","2H","At 2H candle close (11:15/13:15/15:15) crossing 21 VWMA","Opposite crossover close (no price stop)","Opposite crossover: square off both legs and reverse","Spread filter <=0.25%; hedge per R4","2H index OHLCV; quarterly and monthly option chain history","yes","About 250 Nifty pts/quarter net; about 20 trades/quarter","high"
"Packet_2026-12-01_02","3z9uITJ_U_M","Nifty LEAPS Option Selling Strategy (IBBM Academy)","Short strike: round strike (multiple of 500/1000) OTM with LTP 250-450, choose closest to 350","options","Nifty","at entry","Strike minimising abs(LTP-350) within 250-450","Per R1","Per R1","Quarterly expiry per roll rule","Quarterly option chain","yes","none","high"
"Packet_2026-12-01_02","3z9uITJ_U_M","Nifty LEAPS Option Selling Strategy (IBBM Academy)","Expiry roll: trade current-quarter expiry until 20th of middle month; from 21st use next-quarter expiry","options","Nifty","calendar","Jan1-Feb20 Mar; Feb21-May20 Jun; May21-Aug20 Sep; Aug21-Nov20 Dec","n/a","On reversal (open-trade roll on 21st not stated)","none","Expiry calendar","yes","none","medium"
"Packet_2026-12-01_02","3z9uITJ_U_M","Nifty LEAPS Option Selling Strategy (IBBM Academy)","Hedge: buy monthly OTM option same type <=700 pts beyond short strike, premium 40-60 (target 50); take closer strike if 50 available at 500 pts","options","Nifty","at entry","Simultaneous with short leg","n/a","Exit with short leg","Monthly hedge must be renewed before quarterly short expires (not stated)","Monthly option chain","yes","Hedge+slippage about 1.5 pts (doubtful)","medium"
"Packet_2026-12-01_02","3z9uITJ_U_M","Nifty LEAPS Option Selling Strategy (IBBM Academy)","Liquidity filter: (Ask-Bid)/LTP <= 0.25%","options","any","at order","Filter before order","n/a","n/a","none","Historical bid/ask","partly","none","high"
"Packet_2026-12-01_02","3z9uITJ_U_M","Nifty LEAPS Option Selling Strategy (IBBM Academy)","Check signals only at 2H closes 11:15/13:15/15:15","options","Nifty","2H","Per R1","Per R1","Per R1","none","none","yes","none","high"
"Packet_2026-12-01_02","7E772mDH_Fw","11 Manufacturing Stocks every Investor should watch (Angel One)","Screen manufacturing stocks ROE>=20% and ROCE>=25% and D/E<0.5 (Gemini-derived, not speaker)","investing","India cash","annual","Buy all passing at rebalance","number not given","Fail screen at rebalance","Manufacturing sector","ROE ROCE D/E history","yes","none","medium"
"Packet_2026-12-01_02","7E772mDH_Fw","11 Manufacturing Stocks every Investor should watch (Angel One)","Avoid P/E>70 (Gemini; contradicts speaker list which has 6 stocks >70)","investing","India cash","annual","P/E<=70","n/a","n/a","none","P/E","yes","none","low"
"Packet_2026-12-01_02","7E772mDH_Fw","11 Manufacturing Stocks every Investor should watch (Angel One)","Order book >= 10000 cr (Gemini artefact); better form order book/TTM revenue >= 2x (number not given)","investing","India cash","annual","Order book filter","n/a","n/a","none","Order book; revenue","yes","none","low"
"Packet_2026-12-01_02","7E772mDH_Fw","11 Manufacturing Stocks every Investor should watch (Angel One)","MF holder count >30 as confidence filter","investing","India cash","quarterly","MF count >30","n/a","n/a","none","MF holding counts","yes","none","medium"
"Packet_2026-12-01_02","7E772mDH_Fw","11 Manufacturing Stocks every Investor should watch (Angel One)","Overweight Indian manufacturing (China+1, PLI); wait for pullback on high P/E (size not given)","macro","India","long","number not given","n/a","n/a","none","Sector index","partly","Manufacturing double-digit CAGR FY23-26","low"
"Packet_2026-12-01_02","7as0IPzb7io","How to Find 100 Bagger Stocks (Shankar Nath)","Mcap<=10000 cr AND 5Y EPS CAGR>=20% (min 10%) AND ROCE>=15% AND gross margin>35% each of 3 yrs AND promoter>50%","investing","India cash","annual","Buy all passing","number not given","number not given","Founder-led (manual)","EPS history; ROCE; gross margin; promoter %; mcap","yes","Higher 100-bagger probability","high"
"Packet_2026-12-01_02","7as0IPzb7io","How to Find 100 Bagger Stocks (Shankar Nath)","P/E re-rating: test (a) P/E<=5Y median vs (b) 5Y P/E slope>0 (Gemini wording illogical)","investing","India cash","annual","P/E condition","n/a","n/a","none","P/E history","yes","none","low"
"Packet_2026-12-01_02","7as0IPzb7io","How to Find 100 Bagger Stocks (Shankar Nath)","Durable moat (brand, patents, switching, low cost, network)","investing","any","long","Qualitative","n/a","n/a","none","Manual","no","none","low"
"Packet_2026-12-01_02","7sZwr9waTGY","India's Breakout Decade RJ and Kela (ET Now 2021)","Buy PSBs and announced disinvestment candidates; hold 3-4 yrs","investing","India cash","3-4 yrs","On disinvestment announcement","number not given","After 3-4 yrs","Gemini stop/exit numbers invented","Announcement dates; prices","yes","Post-sale upside","medium"
"Packet_2026-12-01_02","7sZwr9waTGY","India's Breakout Decade RJ and Kela (ET Now 2021)","Commodity/steel bull run lasting 5-7 yrs from 2021: hold metal stocks","macro","India","5-7 yrs","2021","number not given","2026-2028","none","Nifty Metal vs Nifty","yes","Commodity cycle 5-7 yrs","medium"
"Packet_2026-12-01_02","7sZwr9waTGY","India's Breakout Decade RJ and Kela (ET Now 2021)","Buy high-volume panic bottoms (volume multiple and drawdown not given)","positional","India cash","daily","Volume >= X times 20d avg after index drawdown Y% (X,Y not given)","number not given","number not given","Gemini 3x/5% invented","Daily OHLCV","partly","Tata Comm 235 to 800-900 in a month (anecdote)","low"
"Packet_2026-12-01_02","7sZwr9waTGY","India's Breakout Decade RJ and Kela (ET Now 2021)","Prefer sectors where exports, consumption, govt spending, savings all rising","macro","India","quarterly","All four rising (thresholds not given)","n/a","n/a","none","Macro data","partly","Equity returns 18-21% avg","low"
"Packet_2026-12-01_02","80kf-dqT5eo","Zerodha Streak Algo 906% Bank Nifty option buying (CashParency)","Mark 10:10 5-min candle (alt 10:00); buy ATM BankNifty PE on break of low; SL break of high or 40 pts; target 200 pts; 1 trade/day; 10 lots","intraday","Bank Nifty options","5m","Break below 10:10 candle low","40 pts or candle high","+200 pts or EOD","Index vs option points not given","BankNifty 5m index + option prices","yes","906% return, 2.5% max DD, about 60% win (inconsistent: 15 wins/33 losses)","medium"
"Packet_2026-12-01_02","80kf-dqT5eo","Zerodha Streak Algo 906% Bank Nifty option buying (CashParency)","Mirror: buy CE on break of 10:10 candle high (not stated)","intraday","Bank Nifty options","5m","Break above candle high","40 pts","+200 pts","Assumption","Same","yes","none","low"
"Packet_2026-12-01_02","AnDRZBwPMuw","Buffett on the Berkshire Compounding Machine (Yahoo Finance)","Size drags returns: prefer smaller funds/companies at equal quality","investing","any","long","n/a","n/a","n/a","none","Fund AUM vs subsequent alpha","partly","Size is a drag","medium"
"Packet_2026-12-01_02","BD0_RMEVZqE","Level 1 How to choose a stock Fundamental Analysis Tamil (Madurai Veeran)","5Y avg ROE>=10% AND 5Y avg ROCE>=10% AND 3Y and 5Y sales and profit CAGR>=10%","investing","India cash","annual","Pass screen","number not given","number not given","none","Screener 5Y data","yes","none","high"
"Packet_2026-12-01_02","BD0_RMEVZqE","Level 1 How to choose a stock Fundamental Analysis Tamil (Madurai Veeran)","If export share about 20%+ (example 24%) check tariff and shipping-route risk","investing","India cash","annual","Qualitative check","n/a","n/a","none","Segment/geography data","partly","none","low"
"Packet_2026-12-01_02","BD0_RMEVZqE","Level 1 How to choose a stock Fundamental Analysis Tamil (Madurai Veeran)","Segment concentration check (main segment 93% in example)","investing","India cash","annual","Qualitative","n/a","n/a","none","Segment revenue","no","none","low"
"Packet_2026-12-01_02","BD0_RMEVZqE","Level 1 How to choose a stock Fundamental Analysis Tamil (Madurai Veeran)","FII presence as quality signal (example 11%; threshold not given)","investing","India cash","quarterly","FII holding present","n/a","n/a","none","Shareholding","yes","none","low"
"Packet_2026-12-01_02","DCUQ1su98gk","FIIs Are Back 61000 Crore in 10 Stocks (Grow With Abhii)","Buy stocks with QoQ FII stake increase >= X pp (examples +1 to +5.5 pp); hold 1 quarter vs Nifty","positional","India cash","quarterly","After shareholding disclosure","number not given","Next quarter (test assumption)","none","Quarterly shareholding; prices","yes","Winners +78.53% and +33.3% (cherry-picked); losers LIC -8.44%","medium"
"Packet_2026-12-01_02","DCUQ1su98gk","FIIs Are Back 61000 Crore in 10 Stocks (Grow With Abhii)","Caution when P/E>100 even with FII buying","investing","India cash","quarterly","n/a","n/a","n/a","none","P/E","yes","none","low"
"Packet_2026-12-01_02","DdFMUnvXyDM","How to Find Multibagger Stocks in Small-Cap Space (Kushal Lodha Clips)","Rank by PEG (forward P/E / expected PAT growth); prefer PEG<1","investing","India cash","annual","PEG<1","number not given","number not given (test PEG>1.5)","none","Forward EPS estimates","partly","Small cap PEG 0.9 vs large cap 1.9 (FY28)","medium"
"Packet_2026-12-01_02","DdFMUnvXyDM","How to Find Multibagger Stocks in Small-Cap Space (Kushal Lodha Clips)","Hold quality small caps through 30-40% liquidity drawdowns","investing","India cash","long","n/a","n/a","n/a","Business intact","Price + fundamentals","partly","Small/mid 10Y 20-23% vs large 12-13%","low"
"Packet_2026-12-01_02","EkE5MPSBj0c","Find the Top 1% Stocks GARP Screener (Moneytalks by Groww)","5Y sales CAGR>15% AND op profit growth>10% AND 5Y EPS CAGR>12% AND 5Y avg ROE>15% AND 3Y avg ROCE>15% AND 3Y sales>10% AND promoter>=20%","investing","India cash","annual","Pass screen","number not given","Fail at rebalance","Optional mcap>=10000 cr","Screener fundamentals","yes","Top 1% stocks","high"
"Packet_2026-12-01_02","EkE5MPSBj0c","Find the Top 1% Stocks GARP Screener (Moneytalks by Groww)","Cash conversion: CFO/EBITDA >= 65% (pref 70%)","investing","India cash","annual","Filter","n/a","n/a","Period not given","CFO; EBITDA","yes","Avoids Gensol-type blowups","high"
"Packet_2026-12-01_02","EkE5MPSBj0c","Find the Top 1% Stocks GARP Screener (Moneytalks by Groww)","Exclude if other income >= 25% of profit","investing","India cash","annual","Filter","n/a","n/a","none","Other income; PAT","yes","none","high"
"Packet_2026-12-01_02","EkE5MPSBj0c","Find the Top 1% Stocks GARP Screener (Moneytalks by Groww)","Value variant: P/E 10-15 plus quality filters","investing","India cash","annual","P/E 10-15","n/a","n/a","Quality filters R1","P/E; fundamentals","yes","none","high"
"Packet_2026-12-01_02","EkE5MPSBj0c","Find the Top 1% Stocks GARP Screener (Moneytalks by Groww)","FII/DII holding increase >0.5 pp last quarter (speaker wrongly says 0.5 = 5%)","investing","India cash","quarterly","Filter","n/a","n/a","none","Shareholding","yes","none","medium"
"Packet_2026-12-01_02","HflziXhy3lQ","Multibagger Stocks Kaise Dhunde 5 Tips (Pradeep Profit Engine)","No rule: generic advice only (low debt, avoid penny stocks)","other","India","n/a","n/a","n/a","n/a","n/a","n/a","no","none","low"
"Packet_2026-12-01_02","JLwq9fjHkGk","3 Long Term Investments (Rahul Jain Hindi)","High-risk SIP: 40% multi-asset, 30% mid cap, 30% small cap; 10% annual step-up; plan at 10Y return minus 3 pp","investing","India MFs","20 yrs","Monthly SIP; add on falls","none","20 yrs","none","Category NAV indices","yes","About 16% portfolio; 1.42 cr on 5000/month step-up","high"
"Packet_2026-12-01_02","JLwq9fjHkGk","3 Long Term Investments (Rahul Jain Hindi)","Medium-risk SIP: 50% balanced advantage, 50% flexi cap; 10% step-up","investing","India MFs","20 yrs","Monthly SIP","none","20 yrs","none","Category NAV indices","yes","12.3% blended; 95.38 L","high"
"Packet_2026-12-01_02","JLwq9fjHkGk","3 Long Term Investments (Rahul Jain Hindi)","Low-risk: 50% Nifty 500 index fund, 50% FD/debt","investing","India MFs/FD","20 yrs","Monthly SIP","none","20 yrs","none","Nifty 500 TRI; FD rates","yes","Nifty 500 10Y 14.41%; about 47 L without step-up","high"
"Packet_2026-12-01_02","JLwq9fjHkGk","3 Long Term Investments (Rahul Jain Hindi)","Planning haircut: use historical return minus 3 pp","investing","any","long","n/a","n/a","n/a","none","Return history","partly","none","high"
"Packet_2026-12-01_02","JXLJkUWidFU","Warren Buffett Most Iconic Lecture (Investor Center)","Compare earnings yield with risk-free rate; buy when E/P is many times bond yield (35% vs 2% example)","macro","any","long","E/P minus G-sec >= X (X not given)","n/a","n/a","none","Index/stock E/P; 10Y G-sec","yes","none","medium"
"Packet_2026-12-01_02","JXLJkUWidFU","Warren Buffett Most Iconic Lecture (Investor Center)","Contrarian: record-low institutional equity share of new money = buy zone (9% in 1978)","macro","any","long","Allocation at record low","n/a","n/a","none","Fund flow data","partly","none","low"
"Packet_2026-12-01_02","JXLJkUWidFU","Warren Buffett Most Iconic Lecture (Investor Center)","Avoid structurally poor industries such as airlines","investing","any","long","n/a","n/a","n/a","none","Industry returns","partly","none","medium"
"Packet_2026-12-01_02","JXLJkUWidFU","Warren Buffett Most Iconic Lecture (Investor Center)","Do not sell outstanding businesses on valuation alone","investing","any","long","n/a","n/a","n/a","none","n/a","partly","none","low"
"Packet_2026-12-01_02","Kb0lkFPoZeE","Invest 5 Lacs in Quality Stocks to 2030 (Saurabh Mukherjea / Rahul Jain)","Exclude if D/E>1.5 or promoter on audit committee or related-party transactions >10% of cost base","investing","India cash","annual","Pass","n/a","Fail","none","Annual reports; D/E","partly","Avoids accounting blowups","high"
"Packet_2026-12-01_02","Kb0lkFPoZeE","Invest 5 Lacs in Quality Stocks to 2030 (Saurabh Mukherjea / Rahul Jain)","Pre-tax ROCE>=15% in each of last 5 yrs AND 5Y revenue CAGR>=10%","investing","India cash","annual","Pass","number not given","Fail at rebalance","none","ROCE history; revenue","yes","Mid-teens returns to 2030","high"
"Packet_2026-12-01_02","Kb0lkFPoZeE","Invest 5 Lacs in Quality Stocks to 2030 (Saurabh Mukherjea / Rahul Jain)","Buy only if P/E <= 1.15x 10Y average P/E; caution if P/E > 1.33x Nifty P/E","investing","India cash","annual","P/E check","n/a","n/a","Nifty P/E about 20-21","P/E history","yes","De-rating <=15% over 5 yrs","high"
"Packet_2026-12-01_02","Kb0lkFPoZeE","Invest 5 Lacs in Quality Stocks to 2030 (Saurabh Mukherjea / Rahul Jain)","Expected return = EPS growth + dividend yield + annual P/E change; reject if <15% (implied)","investing","India cash","5 yrs","Expected return >=15%","n/a","n/a","none","EPS estimates; dividend yield","partly","Mid-teens growth +1% dividend = 16%","medium"
"Packet_2026-12-01_02","Kb0lkFPoZeE","Invest 5 Lacs in Quality Stocks to 2030 (Saurabh Mukherjea / Rahul Jain)","Cyclicals: require ROCE >15% through full cycle (about 20 yrs mostly above 15%)","investing","India cash","long","Pass","n/a","n/a","none","20Y ROCE","yes","Cycle ROCE can fall to 8-10%","medium"
"Packet_2026-12-01_02","Kb0lkFPoZeE","Invest 5 Lacs in Quality Stocks to 2030 (Saurabh Mukherjea / Rahul Jain)","Moat test: would customers leave if rivals cut prices 20%","investing","any","long","Qualitative","n/a","n/a","none","Manual","no","none","low"
"Packet_2026-12-01_02","L00iKMvCsnk","Introduction to the Principles of Warren Buffett (MoneyWorks4Me)","Prefer low-debt low-capex businesses (thresholds not given)","investing","any","long","n/a","n/a","n/a","none","Capex; CFO; debt","partly","10000 rupees in Berkshire 1965 about 4 cr (date unclear)","low"
"Packet_2026-12-01_02","L9ShfpP1mXw","How to Find Multibagger Stocks Using Technical Analysis (Definedge)","P&F 3% box: buy Triple Top Buy; exit Double Bottom Sell; max 5 positions","positional","India cash","P&F 3%","Triple Top Buy","Double Bottom Sell","Double Bottom Sell","Reversal size not given","Daily prices 2005-2025","yes","47% win; R:R 4.85; CAGR 9.8%","high"
"Packet_2026-12-01_02","L9ShfpP1mXw","How to Find Multibagger Stocks Using Technical Analysis (Definedge)","P&F 3% box: buy any multi-column breakout; exit Double Bottom Sell; max 5 positions","positional","India cash","P&F 3%","Multi-column breakout","Double Bottom Sell","Double Bottom Sell","none","Daily prices 2005-2025","yes","47% win; R:R 4.65 scan / 3.34 portfolio","high"
"Packet_2026-12-01_02","L9ShfpP1mXw","How to Find Multibagger Stocks Using Technical Analysis (Definedge)","Medium-term: 1% box Double Top Buy above bearish 45 deg line; skip if last signal Double Bottom Sell","swing","India cash","P&F 1%","Double Top Buy","number not given","number not given","Above bearish 45 deg line","Daily prices","yes","none","medium"
"Packet_2026-12-01_02","L9ShfpP1mXw","How to Find Multibagger Stocks Using Technical Analysis (Definedge)","Short-term: 0.25% box above bearish 45 deg line with bullish ABC or AFT","swing","India cash","P&F 0.25%","Pattern","number not given","number not given","none","Intraday/daily prices","partly","none","low"
"Packet_2026-12-01_02","MP9KJrXfYN4","If I Had 2 Lakh 5 Small Cap Stocks 3-Year Target (Investing with Dhan)","Buy small caps with margin expansion (example OPM 7% to 16-18%) after 30-40% drawdown from peak","investing","India cash","3 yrs","Drawdown 30-40% + margin expansion","number not given","3 yrs","none","Price history; quarterly OPM","yes","none","medium"
"Packet_2026-12-01_02","MP9KJrXfYN4","If I Had 2 Lakh 5 Small Cap Stocks 3-Year Target (Investing with Dhan)","Buy cyclicals when ROE depressed (example JK Paper ROE 7.3 at P/E 25)","investing","India cash","3 yrs","Low ROE vs history","number not given","number not given","none","ROE history","partly","none","low"
"Packet_2026-12-01_02","NyPt0VuFbjQ","How To Find MULTIBAGGER Stocks Screener (Stocks Pathshala)","ROCE>20% AND 3Y avg ROCE>20% AND [ROE]>20% AND 3Y sales CAGR>15% AND 3Y profit CAGR>15% AND [5Y growth]>15%","investing","India cash","annual","Pass screen","number not given","number not given","Debt filter number not given; some metrics unknown","Screener data","yes","Finds multibaggers","medium"
"Packet_2026-12-01_02","NyW5VIhgcpY","Multibagger Stock Secrets 400x Strategy (Kushal Lodha, Gaurav Sood)","SOTP: buy when identifiable asset value >= market cap","investing","India cash","2-4 yrs","Asset value/mcap >=1 (implied)","number not given","number not given","none","Balance sheet; asset valuations","partly","Unitech 400x (anecdote)","medium"
"Packet_2026-12-01_02","NyW5VIhgcpY","Multibagger Stock Secrets 400x Strategy (Kushal Lodha, Gaurav Sood)","Open-offer arbitrage: buy below offer price after announcement and tender","special situation","India cash","weeks-months","Price < offer price","number not given","Tender in offer","Acceptance ratio risk","SEBI takeover data; prices","yes","High probability, size uncertain","medium"
"Packet_2026-12-01_02","NyW5VIhgcpY","Multibagger Stock Secrets 400x Strategy (Kushal Lodha, Gaurav Sood)","Demerger special situations (timing not given)","special situation","India cash","months","number not given","number not given","number not given","none","Corporate action data","partly","none","low"
"Packet_2026-12-01_02","NyW5VIhgcpY","Multibagger Stock Secrets 400x Strategy (Kushal Lodha, Gaurav Sood)","New orders >= 5x annual turnover as re-rating trigger (example 170 cr vs 30 cr)","investing","India cash","1-2 yrs","Order/turnover >=5","number not given","number not given","none","Order announcements; revenue","partly","none","low"
"Packet_2026-12-01_02","NyW5VIhgcpY","Multibagger Stock Secrets 400x Strategy (Kushal Lodha, Gaurav Sood)","Cap concentration and avoid leverage (70% in one stock lost 90% in 2008)","other","any","any","n/a","n/a","n/a","Caps not given","n/a","no","Portfolio DD 75% in 2008","low"
"Packet_2026-12-01_02","Oo1xOb-BK6Y","How to Find Multibagger Stocks RSI Strategy (Investing with Harsh and Apoorva)","Monthly RSI14 <=30 then >70; enter when RSI>70 and price>monthly EMA9; exit on RSI<70 or monthly close<EMA9; re-enter when both restored","positional","India cash","monthly","RSI>70 and price>EMA9 after prior RSI<=30","RSI<70 or close<EMA9","Same as stop","Optional fundamental trigger","Monthly OHLC all NSE stocks","yes","3000% in 883 days; 1000% in 670 days (cherry-picked)","high"
"Packet_2026-12-01_02","Oo1xOb-BK6Y","How to Find Multibagger Stocks RSI Strategy (Investing with Harsh and Apoorva)","Confirm with fundamental trigger (revenue growth up, margin up, PAT growth up, capex/orders, M&A)","investing","India cash","quarterly","At least one trigger","n/a","n/a","none","Quarterly results; announcements","partly","none","medium"
"Packet_2026-12-01_02","POfmy7ZQAb4","How do I Analyse Stocks Investment Masterclass (CA Rachana Ranade)","Buy when price closes above both 50 DMA and 200 DMA from below","positional","India cash","daily","Close > 50 and 200 DMA","number not given","number not given (test close<200 DMA)","none","Daily prices","yes","Bullish sign","medium"
"Packet_2026-12-01_02","POfmy7ZQAb4","How do I Analyse Stocks Investment Masterclass (CA Rachana Ranade)","Valuation: current P/E <= 10Y median P/E","investing","India cash","annual","P/E<=median","n/a","n/a","none","P/E history","yes","Britannia median P/E 44","medium"
"Packet_2026-12-01_02","POfmy7ZQAb4","How do I Analyse Stocks Investment Masterclass (CA Rachana Ranade)","Stable gross margin as pricing-power check (variation not given)","investing","India cash","annual","Qualitative","n/a","n/a","none","Gross margin history","partly","Britannia GPM about 40%","low"
```

Videos with Useful = NO: 10 (DlpeeIzQkfI) has no CSV row; 12 (HflziXhy3lQ) has one "no rule" row.

Self-check: 22/22 videos covered (1–22). All numeric rules are captured in sections B and in the CSV. Video 10 has no rule.

ALL VIDEOS DONE: 22
