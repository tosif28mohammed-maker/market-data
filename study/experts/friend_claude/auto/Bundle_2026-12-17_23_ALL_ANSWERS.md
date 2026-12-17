# Packet_2026-12-10_10 - Answer

Reading notes: "number not given" = the source text has no value. Text marked [ANALYST SUGGESTION] is mine, added to make a rule testable, and is NOT from the video. All performance figures are the speaker's claims. The sources are filtered transcripts; videos 2, 3, 4 and 7 end abruptly.

### Video 1: Warren Buffett: Economics Departments Teach Useless Nonsense | The Long-Term Investor | DeYQLcYLXDA
Useful: NO - only an opinion that efficient-market and modern-portfolio theory were over-taught 25 years ago; no method, number or condition to act on.

### Video 2: Hero Zero Strategy in Options | Catch Big Moves Using Price Action & Option Chain | Chart Padhna Sikho | Eudjr3-6gaA
Useful: PARTLY

**A. Key points**

1. Core idea: explosive option moves happen when option SELLERS panic and buy back (short covering). Look for them only where sellers are concentrated, i.e. strikes with very high open interest (OI).
2. Timing: expiry day and 1 day before (elsewhere "1 or 2 days before expiry"). Earlier in the week sellers have time and premium to defend, so the move is not expected.
3. Where: strikes within ATM +/-300 Nifty points that have very high OI (OI threshold: number not given).
4. Trigger: price moves FAST towards/into that strike and its OI change turns NEGATIVE (sellers leaving instead of adding).
5. Example: Nifty 23,900 -> choose the 24,200 strike, watch OI and OI change on both its CE and PE, plus price direction and any liquidity sweep on the chart.
6. Option-chain data shifts about every 3-5 minutes, so the signal can lag by that much.
7. Premium context: options at Rs 160-190 earlier in the week fall to roughly Rs 20-50 the day before expiry; slightly OTM options at Rs 20-30 are the ones that can multiply.
8. Delta guide: ATM about 0.5 (transcript says "five"), lower for OTM, higher for ITM. Example: when Nifty goes 23,900 -> 24,100, ATM shifts up 200 points; the old OTM delta is heard as 2.5 (transcript may be wrong; probably 0.25).
9. Ordinary price-action option buying is treated separately: e.g. buy at Rs 380, sell at Rs 400-500. A two-candle move of 56 points (14%) is called small, not a hero-zero move.
10. Illustration of why sellers are safe early in the week: sell the 24,000 and 23,750 strikes (a call and a put) at premiums of 145 and 100; a one-way move is partly offset by the other leg. Heard as "triangle" (transcript may be wrong; probably strangle).
11. The transcript ends mid-sentence at the chart-confirmation step. Stop-loss, target, position size and exact entry candle: number not given.

**B. Rules**

**Rule 2.1: Expiry short-covering option buy (hero-zero)**

- Type: options
- Market: Nifty index options
- Timeframe: Intraday; option chain refreshed every 3-5 min
- Entry: Buy the option on the side of the move (CE if rising, PE if falling) when price moves fast into a high-OI strike and that strike's OI change turns negative
- Stop: number not given
- Exit: number not given
- Conditions: Expiry day or 1 day before; strike within ATM +/-300 points; very high OI (threshold not given); 'fast move' not defined; optional liquidity sweep. [ANALYST SUGGESTION, not from video] high OI = highest CE or PE OI within the +/-300 band; fast = 5-min range > 2x its 20-bar average; compare several stop/exit variants
- Data needed: Nifty 1-5 min spot; strike-wise option prices and OI at 3-5 min
- Testable: partly
- Claim: Rs 5-20 options can become Rs 100-200 (Rs 10 to Rs 500 at extremes) in minutes or seconds
- Clarity: low

**Rule 2.2: No-trade filter for hero-zero**

- Type: options
- Market: Nifty index options
- Timeframe: Weekly expiry cycle
- Entry: Do not buy for an exponential move when more than 2 days remain to expiry
- Stop: not applicable
- Exit: not applicable
- Conditions: Speaker gives both '1 day before' and '1 or 2 days before' expiry; test both
- Data needed: Option prices by days to expiry
- Testable: yes
- Claim: Such fast moves mostly come near expiry, not on normal days
- Clarity: medium

**C. Forecasts to track**

- None.

**D. Comment**

- New/useful: combines location (high OI within 300 points), timing (last 1-2 days) and trigger (OI change negative). This is testable if intraday OI history is available.
- Weakness: falling OI can also be long unwinding; require option price UP + OI DOWN to call it short covering. Data lag of 3-5 min can miss most of the spike, and no stop or exit is given.
- Error in video: squaring off a bought option does not make you a seller needing Rs 1.76 lakh margin. SEBI's 9-out-of-10-lose figure is quoted by the speaker himself.

### Video 3: Best BTST Option Selling Strategy with Hedging || with No Adjustments Required || Trade with PS || | Trade with PS | TxQaKHOwHik
Useful: YES

**A. Key points**

1. Hedged overnight option structure: enter about 3:00 PM the day BEFORE expiry, exit by about 10:00 AM on expiry day.
2. Entry day: Nifty = Monday (Tuesday expiry); Sensex = Wednesday. If a holiday advances expiry, enter on the previous trading day (example: 10 Nov holiday, expiry Mon 9 Nov, entry Friday).
3. Step 1: compare ATM call and ATM put premiums. On the HIGHER-premium side go 100 points OTM and build a calendar spread, 2 lots.
4. Step 2: on the LOWER-premium side buy 1 lot (strike appears to be ATM, not stated clearly); go 200 points further OTM and sell 2 lots; go another 200 points OTM and buy 1 lot. This is a 1-2-1 butterfly.
5. Examples of ATM premium (CE / PE): 120 / 90; 103 / 76 at 25,200; 187 / 133 at 24,850. Calls were higher in all three, so the put-higher case was never shown.
6. Margin about Rs 2 lakh (Rs 1.98 lakh and Rs 1.9 lakh shown).
7. Stop = 1% of capital (about Rs 2,000). Target = 1% (about Rs 2,000). Earlier in the same video the target is given as Rs 3,000-4,000, which is a contradiction.
8. Profit zone is about +/-1% in the index. A gap larger than 1% is expected to trigger the stop.
9. Payoff tool readings: max profit 5.5% / max loss 9.9% / probability about 70%; another trade showed max profit 7% / max loss 9% / probability about 60%.
10. Margin rises on expiry day. To reduce it, buy deep-OTM options costing about Rs 2-4 on the calendar side, same quantity.
11. Sensex is said to have different rules, but its strike distances are not in the transcript: number not given. The transcript also ends mid-sentence.

**B. Rules**

**Rule 3.1: Nifty pre-expiry BTST: calendar + butterfly**

- Type: options
- Market: Nifty weekly options
- Timeframe: Overnight; 3:00 PM to 10:00 AM next day
- Entry: About 3:00 PM one trading day before expiry. Higher-premium side: 2-lot calendar spread 100 pts OTM. Lower-premium side: buy 1 lot (appears ATM), sell 2 lots 200 pts further OTM, buy 1 lot another 200 pts OTM
- Stop: 1% of capital (about Rs 2,000 on Rs 2 lakh)
- Exit: Target 1% (about Rs 2,000); else close by about 10:00 AM on expiry day
- Conditions: Best if next open is within +/-1%. Calendar leg directions and expiries are not stated (normal form: sell near expiry, buy next expiry). Alternate target Rs 3,000-4,000 also stated: test both
- Data needed: 1-5 min option prices for current and next weekly expiry; margin; charges; holiday calendar
- Testable: yes
- Claim: Payoff tool shows 60-70% probability; 3 of 3 shown trades called winners
- Clarity: medium

**Rule 3.2: Sensex pre-expiry BTST**

- Type: options
- Market: Sensex weekly options
- Timeframe: Overnight; 3:00 PM to 10:00 AM next day
- Entry: Wednesday about 3:00 PM (one day before expiry); strike distances number not given
- Stop: 1% of capital as in the general rule
- Exit: 1% of capital as in the general rule; time exit about 10:00 AM
- Conditions: Speaker says Sensex rules differ from Nifty; those details are missing from the transcript
- Data needed: Sensex 1-5 min option prices
- Testable: no
- Claim: number not given
- Clarity: low

**Rule 3.3: Expiry-day margin reducer**

- Type: options
- Market: Nifty / Sensex options
- Timeframe: Held into expiry day
- Entry: On the calendar-spread side buy deep-OTM options costing about Rs 2-4, same quantity
- Stop: not applicable
- Exit: With the main position
- Conditions: Use when margin rises on expiry day; transcript cut here
- Data needed: Broker margin calculator; deep-OTM prices
- Testable: yes
- Claim: Reduces the extra expiry-day margin
- Clarity: medium

**C. Forecasts to track**

- None (no market forecast).

**D. Comment**

- New/useful: almost fully mechanical (time, strikes, lots, stop, target), so it is the best backtest candidate in this packet.
- Weakness: the stop cannot work overnight. A big gap can jump past 1% towards the 9-9.9% max loss. At 1:1 it needs over 50% wins BEFORE costs, and 5 legs / 8 lots are traded both ways.
- Evidence is 3 hand-picked trades. Trade 2 reached only about 0.9%, so the 1% target was NOT strictly hit. Trade 1 is dated 30 Nov, later called 13 Nov (transcript may be wrong).

### Video 4: (title not given in file) | (channel not given in file) | U-0rGsmIraE
Useful: YES

**A. Key points**

1. Opening range breakout (ORB) variant: the range is ONE candle, but not automatically the day's first candle.
2. Do not mark a range in the first 10 minutes, when volatility is highest.
3. If the early candles are very large, keep waiting until the first NORMAL-size candle. In the 5-min example this was about the 4th candle.
4. Mark the range using the full high and low, including both wicks.
5. Timeframe: intraday 5-min or 3-min; swing/positional 1-hour or 15-min. 15-min is too wide for intraday, and 1-min gives many more false breakouts.
6. A breakout is valid only when a candle CLOSES outside the range; a wick outside is not enough.
7. Method 1: enter at the close of a strong breakout candle. Speaker says it has the most fake breakouts and should be avoided if possible.
8. Method 2: after the breakout, wait for a retest of the range and a bullish rejection candle (long lower wick); enter at that candle's high, stop below it. Smallest stop, best reward-to-risk of the three.
9. Method 3: after the retest, wait for a break of the previous swing high; enter at the breakout candle's high, stop below it. More confirmation but a bigger stop.
10. Shorts are the mirror image.
11. A red candle with a long lower wick closing near its high area (pin bar/hammer) still counts as bullish rejection.
12. Target, trailing and position size: number not given. The transcript ends before the smart-money example is finished.

**B. Rules**

**Rule 4.1: ORB Method 2: retest + rejection candle**

- Type: intraday
- Market: Nifty 50, Bank Nifty, stocks
- Timeframe: 5-min or 3-min (swing: 1-hour or 15-min)
- Entry: After a candle closes outside the range and price returns to retest it, buy at the high of a bullish rejection candle. Short = mirror
- Stop: Below the rejection candle low (short: above its high)
- Exit: number not given
- Conditions: Range = high-low incl. wicks of the first normal-size candle after the first 10 min. 'Normal size' not defined. [ANALYST SUGGESTION, not from video] normal = range <= 1x median 5-min range of the last 10 days; rejection = lower wick >= 2x body; test exits at 1R/2R/day close
- Data needed: 3/5-min OHLC
- Testable: partly
- Claim: Smaller stop and better reward-to-risk than Method 1
- Clarity: medium

**Rule 4.2: ORB Method 3: retest + swing-high break**

- Type: intraday
- Market: Nifty 50, Bank Nifty, stocks
- Timeframe: 5-min or 3-min (swing: 1-hour or 15-min)
- Entry: After breakout and retest, buy at the high of the candle that breaks the previous swing high. Short = mirror
- Stop: Below the breakout candle (short: above it)
- Exit: number not given
- Conditions: Same range rule as Method 2; swing high = high made after the breakout and before the retest
- Data needed: 3/5-min OHLC
- Testable: partly
- Claim: More confirmation, but larger stop and weaker reward-to-risk
- Clarity: medium

**Rule 4.3: ORB Method 1: direct breakout close**

- Type: intraday
- Market: Nifty 50, Bank Nifty, stocks
- Timeframe: 5-min or 3-min (swing: 1-hour or 15-min)
- Entry: Enter at the close of a strong candle that closes outside the range
- Stop: number not given
- Exit: number not given
- Conditions: Speaker advises avoiding it; use as the baseline to beat
- Data needed: 3/5-min OHLC
- Testable: partly
- Claim: Highest chance of fake breakouts of the three methods
- Clarity: medium

**Rule 4.4: ORB range-selection filter**

- Type: intraday
- Market: Nifty 50, Bank Nifty, stocks
- Timeframe: 5-min or 3-min
- Entry: Skip the first 10 min; mark the first normal-size candle after that, not the first candle
- Stop: not applicable
- Exit: not applicable
- Conditions: Compare against the classic first-candle range. Do not use 1-min for this setup
- Data needed: 3/5-min OHLC
- Testable: partly
- Claim: Smaller range breaks more often and avoids opening whipsaw
- Clarity: medium

**C. Forecasts to track**

- None.

**D. Comment**

- New/useful: 'first normal candle after 10 minutes' instead of the first candle, plus a clean comparison of three entries.
- Weakness: 'normal' and 'strong' are judged by eye, and no exit is given. A smaller range breaks more often, but that also means more false breaks.
- No statistics are offered. The first test should be whether the filter beats the plain first-candle ORB after costs.

### Video 5: Warren Buffett & Charlie Munger: Derivatives | The Financial Review | VrvyHr8fC9o
Useful: PARTLY

**A. Key points**

1. In the 1920s stocks could be bought with 10% margin; this was regarded as contributing to the great crash.
2. The US Fed then set margin requirements: everyone, however rich, had to put up 50%.
3. Principle: society has an interest in limiting borrowed money used to buy securities. Only this one passage is in the file; the derivatives argument itself was removed.

**B. Rules**

**Rule 5.1: Leverage risk principle (10% vs 50% margin)**

- Type: investing
- Market: US stocks (principle applies to any leveraged market)
- Timeframe: not applicable
- Entry: No entry rule: check own equity / total position value before trading; 50% is the historical regulatory benchmark in the clip
- Stop: not applicable
- Exit: not applicable
- Conditions: At 10% margin a 10% adverse move wipes out the equity; at 50% it takes a 50% move (arithmetic, not quoted from the clip)
- Data needed: Position value; own capital
- Testable: no
- Claim: 10% margins in the 1920s contributed to the crash
- Clarity: medium

**C. Forecasts to track**

- None.

**D. Comment**

- Not a trading setup; useful only as a leverage check. It matters for index futures and option selling, where margin is a small part of contract value.
- Weakness: one short historical passage, with no personal leverage limit given.

### Video 6: Warren Buffett: How I'd Position a Portfolio for Stagflation in 2026 | Boardroom Billions | mD7WdK0iVLw
Useful: PARTLY

**A. Key points**

1. 1970s history as claimed: 1973 oil shock (transcript says a price "fall", may be wrong); unemployment 9%, inflation above 12%, stocks down about 50% from the peak.
2. By 1980: inflation above 14%, mortgage rates 18%, prime rate 21%, Fed funds 20%, unemployment later near 11%. Inflation was back to 3% by 1983.
3. Stocks lost about two-thirds of value from the 1968 peak; investors lost about 70% of purchasing power.
4. Recent parallels claimed: M2 up over 40% in two years; 2022 inflation above 9%; inflation "about 3% above" the Fed target (transcript may be wrong; probably about 3%, still above target); US debt over $34 trillion, over 120% of GDP; over 10,000 Americans turn 65 daily.
5. Speaker's stagflation probability: 20-30%. Prepare because the damage would be severe, not because it is certain.
6. Hold 20-30% of the portfolio in cash or short-term Treasury bills during extreme uncertainty.
7. Pay off margin loans and debt first, so you are never a forced seller.
8. Prefer pricing power: e.g. Coca-Cola can raise prices 5% and keep most customers. Test: gross margin stays at, say, 40% while inflation accelerates.
9. Balance-sheet test: the company can still service its debt after a 30-40% fall in cash flow.
10. Utilities (power, gas, water): choose strong balance sheets, capex funded without excessive debt, favourable regulators and data-centre power demand. A dividend yield of 5-6% is mentioned, but its context was removed.
11. Insurers are favoured because premiums are collected first and invested for years or decades before claims are paid.
12. Avoid long bonds: a 30-year bond at 4% with 6% inflation loses 2% purchasing power a year. A 2-point rate rise is claimed to cut its price 30-40%.
13. 1970 example: a 6% 30-year Treasury, inflation averaging over 7% (about -1% real a year); with new issues at 15% it was worth about 40 cents on the dollar.
14. Valuation risk: a company at 40x earnings when rates are 2% may deserve only 20x at 6%, a 50% price fall with no change in the business.
15. Gold is mentioned as an inflation asset whose mined supply grows about 1-2% a year; no allocation given.
16. Avoid heavily indebted companies (double hit). Some investments can lose 80-90%; which type was removed, probably speculative ones.

**B. Rules**

**Rule 6.1: Stagflation cash buffer**

- Type: macro
- Market: US portfolio (concept usable in India)
- Timeframe: Months to years
- Entry: Raise cash / short-term T-bills to 20-30% of portfolio
- Stop: not applicable
- Exit: number not given
- Conditions: 'Extreme uncertainty' not defined. [ANALYST SUGGESTION, not from video] trigger = CPI above target AND unemployment above its 12-month average
- Data needed: CPI; unemployment; T-bill and index returns
- Testable: partly
- Claim: 20-30% cash is 'not unreasonable' in extreme uncertainty
- Clarity: medium

**Rule 6.2: Pricing-power stock screen**

- Type: investing
- Market: Stocks
- Timeframe: Yearly / multi-year
- Entry: Select companies whose gross margin holds (example 40%) while inflation accelerates
- Stop: not applicable
- Exit: Review if gross margin falls (amount: number not given)
- Conditions: 40% is an example, not a cut-off; stability matters. Customers accept price rises (example 5%)
- Data needed: 5-10 years gross margin; CPI/WPI
- Testable: yes
- Claim: Stable margin shows costs are being passed on
- Clarity: medium

**Rule 6.3: Debt stress test**

- Type: investing
- Market: Stocks
- Timeframe: Yearly
- Entry: Accept only companies that can service debt after a 30-40% fall in cash flow
- Stop: not applicable
- Exit: Exclude if the test fails
- Conditions: [ANALYST SUGGESTION, not from video] operating cash flow x 0.6 >= interest + scheduled repayments
- Data needed: Cash flow; interest; debt maturities
- Testable: yes
- Claim: Good companies pass this test
- Clarity: high

**Rule 6.4: Avoid long bonds when inflation exceeds yield**

- Type: macro
- Market: 30-year government bonds
- Timeframe: Multi-year
- Entry: Avoid or cut long bonds when inflation is above the yield (example 6% vs 4%)
- Stop: not applicable
- Exit: Re-enter condition not given
- Conditions: Prefer short-term bills
- Data needed: Bond yields; CPI
- Testable: yes
- Claim: 2% yearly real loss in the example; 30-40% price fall for a 2-point rate rise (overstated, see D)
- Clarity: high

**Rule 6.5: High-P/E compression in rising rates**

- Type: investing
- Market: Growth stocks
- Timeframe: Multi-year
- Entry: Avoid or reduce very high-P/E stocks when rates rise sharply
- Stop: not applicable
- Exit: number not given
- Conditions: Example: 40x at 2% rates to 20x at 6%
- Data needed: P/E; policy rate or 10-year yield
- Testable: partly
- Claim: 50% fall possible even if earnings meet expectations
- Clarity: medium

**Rule 6.6: Utility selection for stagflation**

- Type: investing
- Market: Power, gas, water utilities
- Timeframe: Multi-year
- Entry: Select strong balance sheet + capex funded without heavy debt + favourable regulator + exposure to data-centre demand
- Stop: not applicable
- Exit: number not given
- Conditions: Debt and return cut-offs: number not given
- Data needed: Debt; capex; regulated returns; demand mix
- Testable: partly
- Claim: Essential services keep demand in stagflation
- Clarity: low

**Rule 6.7: Insurance float theme**

- Type: investing
- Market: Insurance companies
- Timeframe: Multi-year
- Entry: Prefer insurers that collect premiums early and pay claims much later
- Stop: not applicable
- Exit: number not given
- Conditions: Underwriting quality cut-off: number not given
- Data needed: Combined ratio; float; investment yield
- Testable: partly
- Claim: Float is invested for years or decades before claims
- Clarity: low

**Rule 6.8: Deleverage before a downturn**

- Type: investing
- Market: All
- Timeframe: Any
- Entry: Repay margin loans and debt before adding risk
- Stop: not applicable
- Exit: not applicable
- Conditions: Goal: never be forced to sell
- Data needed: Own loan and margin data
- Testable: no
- Claim: Investors without margin calls can wait out the downturn
- Clarity: medium

**C. Forecasts to track**

- Stagflation in the US: 20-30% probability (title points to 2026; exact end date not given). Publication date not in file. Track: US CPI, unemployment, GDP growth.

**D. Comment**

- New/useful: three concrete tests (cash flow -30 to 40%, margin stability, yield vs inflation). The first two can go straight into an Indian stock screen.
- Caution: nothing in the file shows Buffett said this; channel and style look like a narrated script using his name. Treat as the channel's view. The debt figure also looks dated for 2026.
- Number check: a 30-year 4% bond repriced at 6% falls about 28%, not 30-40%. Insurers can also suffer from claims inflation, which is not mentioned.

### Video 7: Trading View : 200 DMA (Moving Average Trading Strategy) | Trading Chanakya | mYoalK_g7jw
Useful: YES

**A. Key points**

1. Daily chart, 200-period EMA. Buy when the candle CLOSES above it; exit when the candle closes below it. Long only as described.
2. Each trade uses the full current capital (compounding): Rs 1 lakh that becomes Rs 2 lakh means the next trade is Rs 2 lakh; if it falls to Rs 50,000, the next is Rs 50,000.
3. The speaker switched from simple to exponential MA for at least part of the test, so some figures may be for the 200 SMA.
4. First chart (name not in transcript; probably an index): drawdown about 24-25%. One trade: entry 711, exit 1208, around 1993-94. History length is garbled ("202/203 years"; probably 20+ years).
5. EMA version: about 25% of trades profitable, profit factor 2.4, max drawdown 34%. Final capital heard as both Rs 12 lakh and Rs 18 lakh (transcript may be wrong).
6. Yes Bank (heard as "S bank"): Rs 1 lakh became about Rs 25 lakh, max drawdown 31%, while a 2019-2024 holder made nothing. Exits around the crash cost about 2%, 2%, 2.5% (garbled), 5% and later 9%.
7. Voltas: Rs 1 lakh from 2000 became about Rs 3 crore, INCLUDING a trade still open; max drawdown 50%, average trade about 12%, profit factor about 3.
8. DLF: the strategy LOST; Rs 1 lakh became about Rs 60,000 with many whipsaw trades.
9. Overall only 19-25% of trades win; profit comes from a few very large trends.
10. Background: 200 is used as an approximation of the year's 252 trading days.

**B. Rules**

**Rule 7.1: 200 EMA daily close trend-following**

- Type: positional
- Market: Indices, stocks, MCX commodities
- Timeframe: 1 day
- Entry: Buy when the daily close crosses above the 200 EMA
- Stop: No separate stop; the exit signal is the stop
- Exit: Sell when the daily close crosses below the 200 EMA
- Conditions: 100% of current capital, compounded; execution price not stated. [ANALYST SUGGESTION, not from video] fill at next open, include costs and tax, compare with buy-and-hold
- Data needed: Daily adjusted OHLC; 15+ years; delisted stocks too
- Testable: yes
- Claim: 19-25% win rate; PF 2.4 to about 3; max DD 24-50%; Voltas Rs 1 lakh to about Rs 3 crore; DLF Rs 1 lakh to about Rs 60,000
- Clarity: high

**Rule 7.2: 200 SMA vs 200 EMA comparison**

- Type: positional
- Market: Indices, stocks
- Timeframe: 1 day
- Entry: Same rule using the 200 SMA
- Stop: No separate stop
- Exit: Sell when the daily close crosses below the 200 SMA
- Conditions: Unclear which displayed results used SMA; run both on identical data
- Data needed: Daily adjusted OHLC
- Testable: yes
- Claim: Index drawdown about 24-25% on one version vs 34% on EMA (attribution uncertain)
- Clarity: medium

**Rule 7.3: 200 EMA as crash exit for holdings**

- Type: investing
- Market: Stocks already held
- Timeframe: 1 day
- Entry: Not an entry rule: apply to existing holdings
- Stop: Daily close below the 200 EMA
- Exit: Re-enter on a daily close above the 200 EMA
- Conditions: Compare drawdown and final value with holding
- Data needed: Daily adjusted OHLC
- Testable: yes
- Claim: Yes Bank: strategy kept most gains while 2019-2024 holders made none
- Clarity: high

**C. Forecasts to track**

- None.

**D. Comment**

- New/useful: fully objective, and the speaker shows a failure (DLF) and the low 19-25% win rate honestly. Expect long losing streaks.
- Weakness: a few chosen stocks, all capital in one stock, no costs or tax shown, open profit included. Test on an index and the full Nifty 500 including delisted names.
- Likely improvement to test: a 1-2% band around the EMA or a 2-day close confirmation to cut whipsaws (analyst idea, not from the video).

### Video 8: 52 Week High Breakout Strategy #52weekhighstocks #breakoutstocks #breakoutstrategy #breakouttrading | STOCKCEPE 2.0 | zZWrpbKPWmk
Useful: YES

**A. Key points**

1. Scan for stocks near or above the 52-week high: current price > 52-week high x 0.9 (maximum 10% below; above is fine).
2. Weekly average volume at least 2.5 lakh shares.
3. 1-day return at least 3% (speaker says 2% or 4% is also acceptable).
4. These filters find stocks that have broken out today or may do so in the coming days. The first filter is claimed to remove almost 90% of stocks.
5. Then check the chart: there must be NO immediate resistance above the breakout.
6. Pole-and-flag: enter above the high (transcript unclear, probably the breakout candle), target = length of the pole. The stop was only pointed to on screen: number not given.
7. Horizontal resistance: wait for price to break the level, do not buy into it (example level 780).
8. Multi-year breakouts are said to be much more powerful than shorter ones.
9. Stocks still inside a box pattern go on the pre-breakout watchlist.
10. Reasoning: companies with deteriorating business do not trade near 52-week highs.

**B. Rules**

**Rule 8.1: 52-week-high breakout scanner**

- Type: swing
- Market: Indian stocks (cash)
- Timeframe: 1 day
- Entry: Shortlist when price > 0.9 x 52-week high AND 1-week average volume > 2.5 lakh shares AND 1-day return >= 3%
- Stop: number not given
- Exit: number not given
- Conditions: No immediate overhead resistance (not defined); return filter adjustable 2-4%. [ANALYST SUGGESTION, not from video] enter next open, test 10/20/60-day returns against Nifty 500
- Data needed: Daily OHLCV; 52-week high; point-in-time stock list
- Testable: partly
- Claim: First filter removes almost 90% of stocks
- Clarity: medium

**Rule 8.2: Pole-and-flag breakout near 52-week high**

- Type: swing
- Market: Indian stocks (cash)
- Timeframe: 1 day (implied, not stated)
- Entry: Buy above the high of the flag breakout candle (wording unclear)
- Stop: Shown on chart only; number not given
- Exit: Target = pole length added to the breakout
- Conditions: Stock passes the scanner; flag not defined. [ANALYST SUGGESTION, not from video] test stop at the flag low
- Data needed: Daily OHLCV; pattern rules
- Testable: partly
- Claim: Called the best kind of breakout
- Clarity: medium

**Rule 8.3: Multi-year resistance breakout**

- Type: swing
- Market: Indian stocks (cash)
- Timeframe: Daily / weekly
- Entry: Buy after price breaks a multi-year horizontal resistance
- Stop: number not given
- Exit: number not given
- Conditions: Number of years and close/intraday rule: number not given. [ANALYST SUGGESTION, not from video] daily close above the prior 3-year high
- Data needed: 5-10 years daily OHLCV
- Testable: partly
- Claim: Multi-year breakouts are much more powerful
- Clarity: low

**Rule 8.4: Pre-breakout box watchlist**

- Type: swing
- Market: Indian stocks (cash)
- Timeframe: 1 day
- Entry: Watch stocks in a box near resistance (example 780); act only after the breakout
- Stop: number not given
- Exit: number not given
- Conditions: Within 10% of the 52-week high; box size and duration: number not given
- Data needed: Daily OHLCV
- Testable: partly
- Claim: number not given
- Clarity: low

**C. Forecasts to track**

- None.

**D. Comment**

- New/useful: the scanner is exact and can be typed into a stock screener today: Current price > High price * 0.9 AND Volume 1week average > 250000 AND Return over 1day > 3.
- Weakness: the 3% one-day filter finds stocks already moving, so it misses quiet pre-breakout ones; run a second scan without it. Share count also favours low-priced stocks; use rupee turnover.
- The claim that weak companies are never near 52-week highs is too strong, and the '90% removed' figure will change with the market.

## Top 10 most promising rules

Ranked by how clearly each can be tested and how useful the answer would be, not by proven profit.

1. **200 EMA daily close trend-following (Video 7, Rule 7.1)** - fully objective, needs only daily data, and the claims can be checked directly.
2. **Nifty pre-expiry BTST: calendar + butterfly (Video 3, Rule 3.1)** - exact time, strikes, lots, stop and target; the key question is overnight gap risk after costs.
3. **52-week-high breakout scanner (Video 8, Rule 8.1)** - three numeric filters, ready to run; only the exit must be added.
4. **ORB Method 2: retest + rejection candle (Video 4, Rule 4.1)** - clear entry and tight stop, easy to compare with a plain breakout.
5. **ORB range-selection filter (Video 4, Rule 4.4)** - one simple change (skip 10 minutes, use the first normal candle) that can be tested alone.
6. **Debt stress test (Video 6, Rule 6.3)** - a 30-40% cash-flow shock is a concrete, reusable filter for Indian stocks.
7. **200 EMA as crash exit for holdings (Video 7, Rule 7.3)** - simple protection rule; tests whether drawdown falls enough to justify whipsaws.
8. **Expiry short-covering option buy (Video 2, Rule 2.1)** - sensible mechanism and location rule, but needs intraday OI data and an exit.
9. **Pole-and-flag breakout near 52-week high (Video 8, Rule 8.2)** - has a measured target; becomes testable once flag and stop are defined.
10. **Pricing-power stock screen (Video 6, Rule 6.2)** - gross-margin stability during inflation is measurable from annual accounts.

## CSV

```csv
packet,video_id,title,rule,type,market,timeframe,entry,stop,exit,conditions,data_needed,testable,claim,clarity
Packet_2026-12-10_10,Eudjr3-6gaA,Hero Zero Strategy in Options | Catch Big Moves Using Price Action & Option Chain,Expiry short-covering option buy (hero-zero),options,Nifty index options,Intraday; option chain refreshed every 3-5 min,"Buy the option on the side of the move (CE if rising, PE if falling) when price moves fast into a high-OI strike and that strike's OI change turns negative",number not given,number not given,"Expiry day or 1 day before; strike within ATM +/-300 points; very high OI (threshold not given); 'fast move' not defined; optional liquidity sweep. [ANALYST SUGGESTION, not from video] high OI = highest CE or PE OI within the +/-300 band; fast = 5-min range > 2x its 20-bar average; compare several stop/exit variants",Nifty 1-5 min spot; strike-wise option prices and OI at 3-5 min,partly,Rs 5-20 options can become Rs 100-200 (Rs 10 to Rs 500 at extremes) in minutes or seconds,low
Packet_2026-12-10_10,Eudjr3-6gaA,Hero Zero Strategy in Options | Catch Big Moves Using Price Action & Option Chain,No-trade filter for hero-zero,options,Nifty index options,Weekly expiry cycle,Do not buy for an exponential move when more than 2 days remain to expiry,not applicable,not applicable,Speaker gives both '1 day before' and '1 or 2 days before' expiry; test both,Option prices by days to expiry,yes,"Such fast moves mostly come near expiry, not on normal days",medium
Packet_2026-12-10_10,TxQaKHOwHik,Best BTST Option Selling Strategy with Hedging || with No Adjustments Required || Trade with PS ||,Nifty pre-expiry BTST: calendar + butterfly,options,Nifty weekly options,Overnight; 3:00 PM to 10:00 AM next day,"About 3:00 PM one trading day before expiry. Higher-premium side: 2-lot calendar spread 100 pts OTM. Lower-premium side: buy 1 lot (appears ATM), sell 2 lots 200 pts further OTM, buy 1 lot another 200 pts OTM","1% of capital (about Rs 2,000 on Rs 2 lakh)","Target 1% (about Rs 2,000); else close by about 10:00 AM on expiry day","Best if next open is within +/-1%. Calendar leg directions and expiries are not stated (normal form: sell near expiry, buy next expiry). Alternate target Rs 3,000-4,000 also stated: test both",1-5 min option prices for current and next weekly expiry; margin; charges; holiday calendar,yes,Payoff tool shows 60-70% probability; 3 of 3 shown trades called winners,medium
Packet_2026-12-10_10,TxQaKHOwHik,Best BTST Option Selling Strategy with Hedging || with No Adjustments Required || Trade with PS ||,Sensex pre-expiry BTST,options,Sensex weekly options,Overnight; 3:00 PM to 10:00 AM next day,Wednesday about 3:00 PM (one day before expiry); strike distances number not given,1% of capital as in the general rule,1% of capital as in the general rule; time exit about 10:00 AM,Speaker says Sensex rules differ from Nifty; those details are missing from the transcript,Sensex 1-5 min option prices,no,number not given,low
Packet_2026-12-10_10,TxQaKHOwHik,Best BTST Option Selling Strategy with Hedging || with No Adjustments Required || Trade with PS ||,Expiry-day margin reducer,options,Nifty / Sensex options,Held into expiry day,"On the calendar-spread side buy deep-OTM options costing about Rs 2-4, same quantity",not applicable,With the main position,Use when margin rises on expiry day; transcript cut here,Broker margin calculator; deep-OTM prices,yes,Reduces the extra expiry-day margin,medium
Packet_2026-12-10_10,U-0rGsmIraE,(title not given in file),ORB Method 2: retest + rejection candle,intraday,"Nifty 50, Bank Nifty, stocks",5-min or 3-min (swing: 1-hour or 15-min),"After a candle closes outside the range and price returns to retest it, buy at the high of a bullish rejection candle. Short = mirror",Below the rejection candle low (short: above its high),number not given,"Range = high-low incl. wicks of the first normal-size candle after the first 10 min. 'Normal size' not defined. [ANALYST SUGGESTION, not from video] normal = range <= 1x median 5-min range of the last 10 days; rejection = lower wick >= 2x body; test exits at 1R/2R/day close",3/5-min OHLC,partly,Smaller stop and better reward-to-risk than Method 1,medium
Packet_2026-12-10_10,U-0rGsmIraE,(title not given in file),ORB Method 3: retest + swing-high break,intraday,"Nifty 50, Bank Nifty, stocks",5-min or 3-min (swing: 1-hour or 15-min),"After breakout and retest, buy at the high of the candle that breaks the previous swing high. Short = mirror",Below the breakout candle (short: above it),number not given,Same range rule as Method 2; swing high = high made after the breakout and before the retest,3/5-min OHLC,partly,"More confirmation, but larger stop and weaker reward-to-risk",medium
Packet_2026-12-10_10,U-0rGsmIraE,(title not given in file),ORB Method 1: direct breakout close,intraday,"Nifty 50, Bank Nifty, stocks",5-min or 3-min (swing: 1-hour or 15-min),Enter at the close of a strong candle that closes outside the range,number not given,number not given,Speaker advises avoiding it; use as the baseline to beat,3/5-min OHLC,partly,Highest chance of fake breakouts of the three methods,medium
Packet_2026-12-10_10,U-0rGsmIraE,(title not given in file),ORB range-selection filter,intraday,"Nifty 50, Bank Nifty, stocks",5-min or 3-min,"Skip the first 10 min; mark the first normal-size candle after that, not the first candle",not applicable,not applicable,Compare against the classic first-candle range. Do not use 1-min for this setup,3/5-min OHLC,partly,Smaller range breaks more often and avoids opening whipsaw,medium
Packet_2026-12-10_10,VrvyHr8fC9o,Warren Buffett & Charlie Munger: Derivatives,Leverage risk principle (10% vs 50% margin),investing,US stocks (principle applies to any leveraged market),not applicable,No entry rule: check own equity / total position value before trading; 50% is the historical regulatory benchmark in the clip,not applicable,not applicable,"At 10% margin a 10% adverse move wipes out the equity; at 50% it takes a 50% move (arithmetic, not quoted from the clip)",Position value; own capital,no,10% margins in the 1920s contributed to the crash,medium
Packet_2026-12-10_10,mD7WdK0iVLw,Warren Buffett: How I'd Position a Portfolio for Stagflation in 2026,Stagflation cash buffer,macro,US portfolio (concept usable in India),Months to years,Raise cash / short-term T-bills to 20-30% of portfolio,not applicable,number not given,"'Extreme uncertainty' not defined. [ANALYST SUGGESTION, not from video] trigger = CPI above target AND unemployment above its 12-month average",CPI; unemployment; T-bill and index returns,partly,20-30% cash is 'not unreasonable' in extreme uncertainty,medium
Packet_2026-12-10_10,mD7WdK0iVLw,Warren Buffett: How I'd Position a Portfolio for Stagflation in 2026,Pricing-power stock screen,investing,Stocks,Yearly / multi-year,Select companies whose gross margin holds (example 40%) while inflation accelerates,not applicable,Review if gross margin falls (amount: number not given),"40% is an example, not a cut-off; stability matters. Customers accept price rises (example 5%)",5-10 years gross margin; CPI/WPI,yes,Stable margin shows costs are being passed on,medium
Packet_2026-12-10_10,mD7WdK0iVLw,Warren Buffett: How I'd Position a Portfolio for Stagflation in 2026,Debt stress test,investing,Stocks,Yearly,Accept only companies that can service debt after a 30-40% fall in cash flow,not applicable,Exclude if the test fails,"[ANALYST SUGGESTION, not from video] operating cash flow x 0.6 >= interest + scheduled repayments",Cash flow; interest; debt maturities,yes,Good companies pass this test,high
Packet_2026-12-10_10,mD7WdK0iVLw,Warren Buffett: How I'd Position a Portfolio for Stagflation in 2026,Avoid long bonds when inflation exceeds yield,macro,30-year government bonds,Multi-year,Avoid or cut long bonds when inflation is above the yield (example 6% vs 4%),not applicable,Re-enter condition not given,Prefer short-term bills,Bond yields; CPI,yes,"2% yearly real loss in the example; 30-40% price fall for a 2-point rate rise (overstated, see D)",high
Packet_2026-12-10_10,mD7WdK0iVLw,Warren Buffett: How I'd Position a Portfolio for Stagflation in 2026,High-P/E compression in rising rates,investing,Growth stocks,Multi-year,Avoid or reduce very high-P/E stocks when rates rise sharply,not applicable,number not given,Example: 40x at 2% rates to 20x at 6%,P/E; policy rate or 10-year yield,partly,50% fall possible even if earnings meet expectations,medium
Packet_2026-12-10_10,mD7WdK0iVLw,Warren Buffett: How I'd Position a Portfolio for Stagflation in 2026,Utility selection for stagflation,investing,"Power, gas, water utilities",Multi-year,Select strong balance sheet + capex funded without heavy debt + favourable regulator + exposure to data-centre demand,not applicable,number not given,Debt and return cut-offs: number not given,Debt; capex; regulated returns; demand mix,partly,Essential services keep demand in stagflation,low
Packet_2026-12-10_10,mD7WdK0iVLw,Warren Buffett: How I'd Position a Portfolio for Stagflation in 2026,Insurance float theme,investing,Insurance companies,Multi-year,Prefer insurers that collect premiums early and pay claims much later,not applicable,number not given,Underwriting quality cut-off: number not given,Combined ratio; float; investment yield,partly,Float is invested for years or decades before claims,low
Packet_2026-12-10_10,mD7WdK0iVLw,Warren Buffett: How I'd Position a Portfolio for Stagflation in 2026,Deleverage before a downturn,investing,All,Any,Repay margin loans and debt before adding risk,not applicable,not applicable,Goal: never be forced to sell,Own loan and margin data,no,Investors without margin calls can wait out the downturn,medium
Packet_2026-12-10_10,mYoalK_g7jw,Trading View : 200 DMA (Moving Average Trading Strategy),200 EMA daily close trend-following,positional,"Indices, stocks, MCX commodities",1 day,Buy when the daily close crosses above the 200 EMA,No separate stop; the exit signal is the stop,Sell when the daily close crosses below the 200 EMA,"100% of current capital, compounded; execution price not stated. [ANALYST SUGGESTION, not from video] fill at next open, include costs and tax, compare with buy-and-hold",Daily adjusted OHLC; 15+ years; delisted stocks too,yes,"19-25% win rate; PF 2.4 to about 3; max DD 24-50%; Voltas Rs 1 lakh to about Rs 3 crore; DLF Rs 1 lakh to about Rs 60,000",high
Packet_2026-12-10_10,mYoalK_g7jw,Trading View : 200 DMA (Moving Average Trading Strategy),200 SMA vs 200 EMA comparison,positional,"Indices, stocks",1 day,Same rule using the 200 SMA,No separate stop,Sell when the daily close crosses below the 200 SMA,Unclear which displayed results used SMA; run both on identical data,Daily adjusted OHLC,yes,Index drawdown about 24-25% on one version vs 34% on EMA (attribution uncertain),medium
Packet_2026-12-10_10,mYoalK_g7jw,Trading View : 200 DMA (Moving Average Trading Strategy),200 EMA as crash exit for holdings,investing,Stocks already held,1 day,Not an entry rule: apply to existing holdings,Daily close below the 200 EMA,Re-enter on a daily close above the 200 EMA,Compare drawdown and final value with holding,Daily adjusted OHLC,yes,Yes Bank: strategy kept most gains while 2019-2024 holders made none,high
Packet_2026-12-10_10,zZWrpbKPWmk,52 Week High Breakout Strategy #52weekhighstocks #breakoutstocks #breakoutstrategy #breakouttrading,52-week-high breakout scanner,swing,Indian stocks (cash),1 day,Shortlist when price > 0.9 x 52-week high AND 1-week average volume > 2.5 lakh shares AND 1-day return >= 3%,number not given,number not given,"No immediate overhead resistance (not defined); return filter adjustable 2-4%. [ANALYST SUGGESTION, not from video] enter next open, test 10/20/60-day returns against Nifty 500",Daily OHLCV; 52-week high; point-in-time stock list,partly,First filter removes almost 90% of stocks,medium
Packet_2026-12-10_10,zZWrpbKPWmk,52 Week High Breakout Strategy #52weekhighstocks #breakoutstocks #breakoutstrategy #breakouttrading,Pole-and-flag breakout near 52-week high,swing,Indian stocks (cash),"1 day (implied, not stated)",Buy above the high of the flag breakout candle (wording unclear),Shown on chart only; number not given,Target = pole length added to the breakout,"Stock passes the scanner; flag not defined. [ANALYST SUGGESTION, not from video] test stop at the flag low",Daily OHLCV; pattern rules,partly,Called the best kind of breakout,medium
Packet_2026-12-10_10,zZWrpbKPWmk,52 Week High Breakout Strategy #52weekhighstocks #breakoutstocks #breakoutstrategy #breakouttrading,Multi-year resistance breakout,swing,Indian stocks (cash),Daily / weekly,Buy after price breaks a multi-year horizontal resistance,number not given,number not given,"Number of years and close/intraday rule: number not given. [ANALYST SUGGESTION, not from video] daily close above the prior 3-year high",5-10 years daily OHLCV,partly,Multi-year breakouts are much more powerful,low
Packet_2026-12-10_10,zZWrpbKPWmk,52 Week High Breakout Strategy #52weekhighstocks #breakoutstocks #breakoutstrategy #breakouttrading,Pre-breakout box watchlist,swing,Indian stocks (cash),1 day,Watch stocks in a box near resistance (example 780); act only after the breakout,number not given,number not given,Within 10% of the 52-week high; box size and duration: number not given,Daily OHLCV,partly,number not given,low
```

ALL VIDEOS DONE: 8


# Packet_2026-12-11_01 - Answer

Reading notes: "number not given" = the source text has no value. Text marked [ANALYST SUGGESTION] is mine, added to make a rule testable, and is NOT from the video. All performance figures, results and targets are the speakers' claims, not checked facts or recommendations. All 15 sources are filtered transcripts, and several end abruptly or have stock names removed.

### Video 1: Learn Best Volume Trading Strategy On Youtube - Do Not Miss | nifty banknifty | forex crypto | Fearless Trader Shivam | DupgqDjxPuo
Useful: YES

**A. Key points**

1. Method: volume spread analysis (VSA). Read price first, then use volume only to confirm it. Example chart: gold, 15-min.
2. A volume bar is the number of trades/quantity executed in that bar. Green/red bars are NOT buyer and seller volume.
3. "Spread" = candle size. The transcript says high to close (may be wrong; VSA normally uses high to low).
4. Case 1: big candle + higher volume than recent candles = real move. Still wait for the next candle to break and hold beyond its high (or low).
5. Case 2: a bigger candle breaks the previous high but on LOWER volume = weak move, possible reversal.
6. Case 3, climax: one very large candle with the highest volume (often with a wick) and no follow-through = reversal or pause.
7. Case 4, stopping/absorbing volume: small candle with very high volume = the other side is absorbing; be alert for a turn.
8. Case 5: small candles + small volume = no participation, no trade. A drift on low volume over 10-20 candles (heard as "1020") may be quiet accumulation.
9. Breakdown of a pattern low with volume rising again confirms the short side.
10. Volume multiple, stop and target: number not given.

**B. Rules**

**Rule 1.1: VSA confirmed strong bar**

- Type: intraday
- Market: Gold, Nifty, Bank Nifty, forex, crypto
- Timeframe: 15-min in the example
- Entry: After a large candle with volume above the recent candles, enter when the next candle breaks and holds beyond its high (long) or low (short)
- Stop: number not given
- Exit: number not given
- Conditions: How much larger: number not given. [ANALYST SUGGESTION, not from video] range and volume both > 1.5x the 20-bar average; stop at the other end of the bar; test 1R/2R/3R
- Data needed: OHLCV; futures volume for gold and indices
- Testable: partly
- Claim: Volume confirms whether a price move is genuine
- Clarity: medium

**Rule 1.2: VSA low-volume breakout fade**

- Type: intraday
- Market: Gold, Nifty, Bank Nifty, forex, crypto
- Timeframe: 15-min in the example
- Entry: Treat a larger candle that breaks the previous high on lower volume as weak; short trigger not stated
- Stop: number not given
- Exit: number not given
- Conditions: [ANALYST SUGGESTION, not from video] short below that candle's low within 3 bars, stop above its high
- Data needed: OHLCV
- Testable: partly
- Claim: Falling volume on a breakout signals a likely reversal
- Clarity: medium

**Rule 1.3: VSA climax reversal**

- Type: intraday
- Market: Gold, Nifty, Bank Nifty, forex, crypto
- Timeframe: 15-min in the example
- Entry: After a trend, a very large candle with the highest volume and no follow-through: exit trend trades or look for reversal
- Stop: number not given
- Exit: number not given
- Conditions: Follow-through window not given. [ANALYST SUGGESTION, not from video] highest volume of 20 bars and no new extreme in the next 3 bars
- Data needed: OHLCV
- Testable: partly
- Claim: Very good sign of reversal or trend pause
- Clarity: medium

**Rule 1.4: VSA absorption alert**

- Type: intraday
- Market: Gold, Nifty, Bank Nifty, forex, crypto
- Timeframe: 15-min in the example
- Entry: Small candle with very high volume after a move: tighten or prepare for the opposite side; no direct entry given
- Stop: number not given
- Exit: number not given
- Conditions: [ANALYST SUGGESTION, not from video] volume > 2x and range < 0.7x the 20-bar average
- Data needed: OHLCV
- Testable: partly
- Claim: Large volume without price progress shows absorption
- Clarity: medium

**Rule 1.5: VSA breakdown on returning volume**

- Type: intraday
- Market: Gold, Nifty, Bank Nifty, forex, crypto
- Timeframe: 15-min in the example
- Entry: Short when a low-volume consolidation breaks its low and volume starts rising
- Stop: number not given
- Exit: number not given
- Conditions: Pattern length not defined (about 10-20 candles shown)
- Data needed: OHLCV
- Testable: partly
- Claim: Rising volume confirms the selling side
- Clarity: medium

**C. Forecasts to track**

- None.

**D. Comment**

- New/useful: four size-vs-volume combinations that can be turned into exact ratios and tested as filters on any breakout system.
- Weakness: no ratio, stop or target. 'Climax' and 'strong bar' look identical until later candles print, so watch for hindsight.
- Spot gold and forex show tick volume only, and index spot has none. Use futures volume.

### Video 2: Market Expert Outlook With Gautam Shah | 10 Ke Damdar Trades | Trading Stocks | CNBC Awaaz. | FyCBLUurMq0
Useful: PARTLY

**A. Key points**

1. Setting: Nifty day high 25,538 after a gap-down; Bank Nifty recovered from 62,600; Nifty IT up about 600 points (2%).
2. The show gives stock calls with stop and target. Those with a readable name are listed in B.
3. Two calls have no stock name in the transcript: (a) price about 1,765, stop 1,720, target 1,850; (b) stop 1,950, target 2,070-2,075. They cannot be tracked.
4. A third partly named setup (probably Persistent Systems): flat-pattern breakout, support 5,850 (day low), room to the old swing high 6,500.
5. Gautam Shah: Nifty has ranged between about 22,000 (support) and 26,000-26,500 (resistance) for 2-2.5 years.
6. Realty is his high-conviction sector, on a confirmed breakout only. IT large and midcaps: 12-15% upside. PSU/PSU-bank indices: 15-20% upside (which of the two is unclear). Auto: negative, the old high should not break soon.
7. Reliance: tactical and seasonal only; perhaps 5-7% more, then strong resistance.
8. Gold/silver: not a multi-decade top; buy as a 12-18 month investment, not a trade. The "$15 to $120 in 1.5 years" figure is spoken as gold but must be silver (transcript may be wrong).
9. Rupee: about 12% gain vs euro and pound in a month is claimed (transcript may be wrong); he expects more strength over one year.

**B. Rules**

**Rule 2.1: Tata Technologies buy**

- Type: swing
- Market: Indian stock (cash)
- Timeframe: daily chart; holding period not given
- Entry: Buy at market; price number not given
- Stop: 705
- Exit: Target 767
- Conditions: IT/engineering rebound
- Data needed: Daily OHLC from the broadcast date
- Testable: yes
- Claim: Analyst call
- Clarity: medium

**Rule 2.2: Gujarat Fluorochemicals buy**

- Type: swing
- Market: Indian stock (cash)
- Timeframe: daily chart; holding period not given
- Entry: Buy at market; price number not given
- Stop: 4,840
- Exit: Target about 5,300
- Conditions: Strong sector buying
- Data needed: Daily OHLC from the broadcast date
- Testable: yes
- Claim: Analyst call
- Clarity: medium

**Rule 2.3: Shree Cement buy**

- Type: swing
- Market: Indian stock (cash)
- Timeframe: daily chart; holding period not given
- Entry: About 25,450
- Stop: 24,700
- Exit: Target 26,900
- Conditions: Rounding bottom on the daily chart; reward:risk about 1.9
- Data needed: Daily OHLC from the broadcast date
- Testable: yes
- Claim: Analyst call
- Clarity: high

**Rule 2.4: Trent buy**

- Type: swing
- Market: Indian stock (cash)
- Timeframe: daily chart; holding period not given
- Entry: About 3,225
- Stop: 3,150
- Exit: Target 3,420
- Conditions: Heard as 'on trend', context says Trent; three-way positive crossover; reward:risk 2.6
- Data needed: Daily OHLC from the broadcast date
- Testable: yes
- Claim: Analyst call
- Clarity: high

**Rule 2.5: LIC (LICI) buy**

- Type: positional
- Market: Indian stock (cash)
- Timeframe: daily chart; holding period not given
- Entry: About 406
- Stop: 395
- Exit: Targets 425 and 430
- Conditions: Higher-bottom formation; may take time; reward:risk about 1.7-2.2
- Data needed: Daily OHLC from the broadcast date
- Testable: yes
- Claim: Analyst call
- Clarity: high

**Rule 2.6: Mphasis buy**

- Type: swing
- Market: Indian stock (cash)
- Timeframe: daily chart; holding period not given
- Entry: At market; price number not given
- Stop: 2,384
- Exit: Target 2,550
- Conditions: Price has reclaimed the 200-day MA
- Data needed: Daily OHLC from the broadcast date
- Testable: yes
- Claim: Bounce-back play
- Clarity: medium

**Rule 2.7: ICICI Lombard (ICICI GI) buy**

- Type: swing
- Market: Indian stock (cash)
- Timeframe: daily chart; holding period not given
- Entry: At market; price number not given
- Stop: 1,684
- Exit: Target 1,755
- Conditions: Held the 20-day MA and reclaimed the 200-day MA
- Data needed: Daily OHLC from the broadcast date
- Testable: yes
- Claim: Analyst call
- Clarity: medium

**Rule 2.8: Titan buy on dip**

- Type: investing
- Market: Indian stock (cash)
- Timeframe: daily chart; holding period not given
- Entry: Buy at about 4,200-4,300
- Stop: number not given
- Exit: number not given
- Conditions: Only if price falls to the zone
- Data needed: Daily OHLC from the broadcast date
- Testable: partly
- Claim: Buy on dips
- Clarity: medium

**Rule 2.9: Coforge momentum level**

- Type: swing
- Market: Indian stock (cash)
- Timeframe: daily chart; holding period not given
- Entry: Bullish while above 2,060
- Stop: Implied loss of 2,060
- Exit: Resistance 2,150, then 2,175
- Conditions: Higher bottoms, near breakout
- Data needed: Daily OHLC from the broadcast date
- Testable: yes
- Claim: Momentum continues above 2,060
- Clarity: medium

**Rule 2.10: Fortis breakout**

- Type: swing
- Market: Indian stock (cash)
- Timeframe: daily chart; holding period not given
- Entry: Crossed its 5 November high; price number not given
- Stop: number not given
- Exit: 860-865 (linked to the 200-day MA), then 900
- Conditions: Levels partly garbled in transcript
- Data needed: Daily OHLC from the broadcast date
- Testable: yes
- Claim: Room to 900
- Clarity: low

**Rule 2.11: OnEMI Technology broker target**

- Type: investing
- Market: Indian stock (cash)
- Timeframe: daily chart; holding period not given
- Entry: At market; price number not given
- Stop: number not given
- Exit: Rs 500
- Conditions: HSBC initiation with Buy; tech-led unsecured lender
- Data needed: Daily OHLC from the broadcast date
- Testable: yes
- Claim: Profit CAGR about 60% to FY29
- Clarity: medium

**Rule 2.12: BSE Realty breakout**

- Type: positional
- Market: BSE Realty index
- Timeframe: Daily; breakout expected in 7-10 days
- Entry: Buy after a confirmed move above 7,300
- Stop: number not given
- Exit: Target 9,000
- Conditions: 'Confirmed' not defined. [ANALYST SUGGESTION, not from video] daily close above 7,300, stop on close back below
- Data needed: Daily index data
- Testable: yes
- Claim: 20% upside (7,300 to 9,000 is actually 23%)
- Clarity: medium

**Rule 2.13: Reclaim of the 200-day MA after holding the 20-day MA**

- Type: swing
- Market: Indian stocks (cash)
- Timeframe: 1 day
- Entry: Buy when price, after being below, closes back above the 200-day MA and the last pullback held the 20-day MA
- Stop: Call-specific; general rule number not given
- Exit: Call-specific; general rule number not given
- Conditions: Generalised from the Mphasis and ICICI Lombard calls
- Data needed: Daily OHLC
- Testable: partly
- Claim: Used as the reason for two calls
- Clarity: medium

**Rule 2.14: Gold/silver staged investment**

- Type: investing
- Market: Gold, silver
- Timeframe: 12-18 months
- Entry: Accumulate at the levels current at broadcast; no trading positions
- Stop: number not given
- Exit: Review after 12-18 months
- Conditions: Price level not given
- Data needed: Gold and silver prices
- Testable: partly
- Claim: Correction is not a multi-decade top
- Clarity: low

**C. Forecasts to track**

- Nifty: 25,900 short term; 26,500 medium term (no dates).
- BSE Realty: breakout within 7-10 days; 9,000 if 7,300 breaks.
- IT stocks +12-15%; PSU/PSU banks +15-20%; Reliance +5-7% at most (no dates).
- Gold/silver higher in 12-18 months; rupee stronger in 12 months.
- Broadcast date is not in the file, so find it before scoring.

**D. Comment**

- Useful mainly as a scorecard: 7 named calls give both a stop and a target, so hit rates can be measured.
- Weakness: TV calls are many and simultaneous; entry prices, dates and holding periods are often missing.
- The only reusable pattern is reclaiming the 200-day MA; test it alone instead of copying the calls.

### Video 3: Trading में बस यही Follow करो! हर बार नई Strategy बदलना बंद करो | Varsity Losal | IS60SrAI4YQ
Useful: PARTLY

**A. Key points**

1. Main message: choose ONE setup and one timeframe and stay with it; all popular indicators gave the same false signals in the example.
2. Exit rule: when price crosses below the 20-period moving average, exit the long option trade without argument. Spoken as "20-day", but the chart is 3/5/10-min, so it means 20 periods.
3. Check India VIX first; 14 is the level mentioned. What to do above or below it: not given.
4. RSI changed from 14 to 9 with a smoothed moving average (length: number not given); 70/80 lines removed.
5. RSI divergence: price makes higher highs while RSI (about 75 at the open) makes lower highs = early warning of a fall.
6. Bollinger squeeze: narrowing bands mean a move is coming, not its direction.
7. Timeframe: options on 3-min or 5-min, not above 15-min. 10-min gave more potential; 3-min gave quicker exits.
8. After 3-5 days of consolidation a trade usually appears. A 48 EMA is also on the chart, with no rule.
9. When the downtrend ends, close the bearish trade and switch to the other side (exact option leg is garbled).

**B. Rules**

**Rule 3.1: 20-period MA exit for option trades**

- Type: options
- Market: Index options
- Timeframe: 3-min or 5-min (10-min also shown)
- Entry: Own setup; not specified
- Stop: The MA cross acts as the stop
- Exit: Exit when price crosses below the 20-period SMA (long); mirror for short
- Conditions: Close or touch not stated. [ANALYST SUGGESTION, not from video] use candle close
- Data needed: 3/5-min OHLC of the underlying
- Testable: yes
- Claim: A must-follow exit for option series
- Clarity: medium

**Rule 3.2: RSI(9) bearish divergence warning**

- Type: intraday
- Market: Index
- Timeframe: 5-min
- Entry: Price makes higher highs while RSI(9) makes lower highs: avoid new longs or prepare to exit
- Stop: number not given
- Exit: number not given
- Conditions: Swing definition not given; mirror for lows
- Data needed: 5-min OHLC
- Testable: partly
- Claim: RSI turned down before price
- Clarity: medium

**Rule 3.3: Bollinger squeeze alert**

- Type: intraday
- Market: Index
- Timeframe: 5-min or 15-min
- Entry: Bands narrowing: prepare for a breakout; direction not given
- Stop: number not given
- Exit: number not given
- Conditions: [ANALYST SUGGESTION, not from video] bandwidth at a 50-bar low; trade the first close outside the band
- Data needed: OHLC
- Testable: partly
- Claim: Narrow bands precede movement
- Clarity: low

**Rule 3.4: India VIX check**

- Type: options
- Market: Index options
- Timeframe: Daily
- Entry: Look at India VIX relative to 14 before trading
- Stop: not applicable
- Exit: not applicable
- Conditions: Action on either side of 14 is not stated
- Data needed: India VIX
- Testable: no
- Claim: number not given
- Clarity: low

**C. Forecasts to track**

- None.

**D. Comment**

- Useful part is the single mechanical exit; test it on top of any fixed entry.
- Error in video: VWAP is described as the average of open and high. It is volume-weighted typical price through the session.
- The '7 of 10 days go well' claim has no data, and the recommended entry is never defined.

### Video 4: Dipan Mehta Stock Picks | AI, डिफेंस और ड्रोन मैन्युफैक्चरिंग में निवेश के मौके' Big Market Voices | CNBC Awaaz. | JgLLVw8q1Ko
Useful: PARTLY

**A. Key points**

1. Dipan Mehta discloses holdings, so his views may be biased: Paytm, Eternal, Apollo Hospitals, a drone maker (heard as "IdeaForge").
2. Platform companies: strong operating leverage, so profit can grow faster than sales.
3. Defence: expensive, little margin of safety; wait for a better price. Drone manufacturing is his niche exception.
4. Sugar/ethanol: lower output in Brazil plus cane diverted to ethanol; the next few quarters should be good. He treats it as a trading opportunity.
5. Hospitals: Apollo has a demerger that may unlock value and a 30-50% capacity increase over 2-3 years. This may reduce margins first but supports growth.
6. Other names: HealthCare Global (cancer care); Dr Agarwal's (merger under way, somewhat expensive).

**B. Rules**

**Rule 4.1: Sugar cycle trade**

- Type: positional
- Market: Sugar and ethanol stocks
- Timeframe: A few quarters
- Entry: Buy when Brazil output falls and domestic cane is diverted to ethanol
- Stop: number not given
- Exit: After a few quarters; exact exit not given
- Conditions: Cyclical trade, not a long-term holding
- Data needed: Brazil (UNICA) output; sugar price; ethanol diversion
- Testable: partly
- Claim: Good results and returns over the next few quarters
- Clarity: medium

**Rule 4.2: Hospital capacity expansion**

- Type: investing
- Market: Hospital stocks
- Timeframe: 2-3 years
- Entry: Prefer chains adding 30-50% capacity with strong recent results
- Stop: number not given
- Exit: number not given
- Conditions: Expect margins to dip while new beds fill
- Data needed: Bed additions; occupancy; EBITDA margin
- Testable: partly
- Claim: Supports long-term growth
- Clarity: medium

**Rule 4.3: Demerger value unlock**

- Type: investing
- Market: Apollo Hospitals type demergers
- Timeframe: Until listing of the split business
- Entry: Hold or buy before the demerger completes
- Stop: number not given
- Exit: number not given
- Conditions: Valuation limit not given
- Data needed: Demerger dates; prices
- Testable: partly
- Claim: Value unlock expected
- Clarity: low

**Rule 4.4: Wait on expensive defence**

- Type: investing
- Market: Defence stocks
- Timeframe: Not given
- Entry: Do not chase; buy only when margin of safety returns
- Stop: not applicable
- Exit: not applicable
- Conditions: Valuation level: number not given
- Data needed: P/E; order book
- Testable: no
- Claim: Sector is somewhat expensive
- Clarity: low

**C. Forecasts to track**

- Sugar companies: good next few quarters. Apollo: capacity +30-50% in 2-3 years. Broadcast date is not in the file, so find it before scoring.

**D. Comment**

- Most testable idea: sugar stocks vs Brazil output falls.
- Weakness: no prices or valuations, and the guest owns several of the names.
- Company names are auto-captioned; confirm before using.

### Video 5: 🔴Top 20 Stocks Picks LIVE | Stock Market | Top 20 Stocks | Business News | Anuj Singhal | CNBC Awaaz | CNBC Awaaz. | KAUS_-lzDQs
Useful: PARTLY

**A. Key points**

1. Market context: GIFT Nifty +80 points (about 1/3%) after heavy selling; 24,000 is the level to watch; fall in US 10-year yields gave the relief.
2. Wires and cables are weak: RR Kabel fell 8-9% and Polycab fell for two days on new-entrant worries.
3. Unnamed stock (name removed): target raised from Rs 400 to Rs 421 after a 4% gain; broker sees at least 15% in one year even in the worst case.
4. NTPC: sideways and well off its high; expected to find support. Coal India rose 4-5%.
5. Power Grid: won a transmission project; annual charges heard as Rs 3,244 crore (transcript may be wrong, looks too high for one project); evacuates 6 GW of solar.
6. ICICI Bank raised its stake in its life insurer from 50.8% to 52.8% for Rs 1,470 crore.
7. Welspun Corp: price about 2,523, up about 196% in one year; Jefferies target 3,250 on US oil and gas capex and its US plant.
8. Jindal Saw: up only 45-50% in the year, so the host expects it to close part of the gap with Welspun.
9. Wakefit: price about 152, broker target 200; revenue growth 19% a year, EBITDA 31%, margin up to 10.3% by FY29.
10. L&T Finance: recovered 3% from the day's low and closed almost at the high. Belrise: about 12% below its all-time high, uptrend expected to resume.
11. Also green/watch: HUDCO (land and housing loans), Kirloskar Oil Engines (1.6-litre engine tie-up with Deutz), IIFL Finance (gold loan rebound), Seamec (+3.5%, all-time-high breakout), Meesho (larger block deal).
12. Page Industries: Dubai legal claim of about Rs 94 crore plus 9% interest. The transcript ends mid-sentence.

**B. Rules**

**Rule 5.1: Strong recovery close**

- Type: swing
- Market: Indian stocks (cash)
- Timeframe: 1 day; next-day trade
- Entry: Shortlist a stock that recovers about 3% from the day's low and closes near, but not exactly at, the day's high
- Stop: number not given
- Exit: number not given
- Conditions: Host says the plain 'close at day high' signal has lost accuracy. [ANALYST SUGGESTION, not from video] close in top 10% of range; buy next open, exit next close and after 5 days
- Data needed: Daily OHLC
- Testable: yes
- Claim: Used to pick L&T Finance
- Clarity: medium

**Rule 5.2: Laggard catch-up in the same theme**

- Type: swing
- Market: Stocks in one industry
- Timeframe: Weeks to months
- Entry: When the leader is up about 200% in a year and a close peer only 45-50%, buy the peer
- Stop: number not given
- Exit: When the gap narrows; amount number not given
- Conditions: Example: Welspun Corp vs Jindal Saw
- Data needed: 1-year returns by industry; valuations
- Testable: yes
- Claim: The valuation and return gap should narrow
- Clarity: medium

**Rule 5.3: Pullback from all-time high**

- Type: swing
- Market: Indian stocks (cash)
- Timeframe: 1 day
- Entry: Stock recently at an all-time high, now about 12% lower, starts to break out again
- Stop: number not given
- Exit: Prior high implied
- Conditions: Example Belrise; trigger not defined
- Data needed: Daily OHLC
- Testable: partly
- Claim: Primary uptrend should resume
- Clarity: low

**Rule 5.4: All-time-high breakout**

- Type: swing
- Market: Indian stocks (cash)
- Timeframe: 1 day
- Entry: Buy on a confirmed all-time-high breakout
- Stop: number not given
- Exit: number not given
- Conditions: Example Seamec (+3.5% on the day)
- Data needed: Daily OHLC
- Testable: partly
- Claim: Confirmed breakout
- Clarity: low

**Rule 5.5: Welspun Corp broker target**

- Type: investing
- Market: Indian stock (cash)
- Timeframe: daily chart; holding period not given
- Entry: About 2,523
- Stop: number not given
- Exit: Target 3,250 (+29%)
- Conditions: US energy capex; already +196% in one year; promoter/management selling was mentioned
- Data needed: Daily OHLC from the broadcast date
- Testable: yes
- Claim: Jefferies Buy
- Clarity: high

**Rule 5.6: Wakefit broker target**

- Type: investing
- Market: Indian stock (cash)
- Timeframe: daily chart; holding period not given
- Entry: About 152
- Stop: number not given
- Exit: Target 200 (+32%)
- Conditions: Revenue CAGR 19%, EBITDA CAGR 31%, margin 10.3% by FY29
- Data needed: Daily OHLC from the broadcast date
- Testable: yes
- Claim: Broker Buy
- Clarity: high

**Rule 5.7: Falling US yields relief**

- Type: macro
- Market: Nifty
- Timeframe: Next day
- Entry: Expect relief when the US 10-year yield falls after a spike
- Stop: not applicable
- Exit: not applicable
- Conditions: Size of fall: number not given
- Data needed: US 10-year yield; Nifty open
- Testable: partly
- Claim: Yield drop explained the positive start
- Clarity: low

**C. Forecasts to track**

- Welspun Corp 3,250; Wakefit 200 (normally 12-month targets; horizon not stated).
- Nifty attempt at 24,000 (same day).
- Broadcast date is not in the file, so find it before scoring.

**D. Comment**

- Best testable ideas: the recovery-close signal and the laggard catch-up.
- Weakness: mostly news-based 'green' picks with no stops; a good headline is often priced in by the open.
- Useful warning from the host himself: closing at the day's high has recently been less reliable.

### Video 6: Why This Boring & Beautiful Swing Strategy Works in Both Stocks & Options | ft. Rajesh Jain | Trading Edge by PhonePe Invest | KFHUjWzuH0s
Useful: YES

**A. Key points**

1. Setup: 3-hour chart, Heikin Ashi candles, look for an indecision candle (doji/spinning top) near a previous support.
2. Step 1: a later candle breaks the high of the indecision candle. Step 2: enter when price breaks the high of THAT breaking candle. A touch is enough; no close needed.
3. Stop: low of the indecision candle. Target: at least 1:5 (example Rs 20 risk for Rs 100), or keep trailing.
4. Holding: overnight to about 2-4 days, longer if trailing. Monthly-expiry options are preferred.
5. Volume should be above average on the key candle; use futures for index volume.
6. Nifty example: indecision candle high about 22,786.7-22,790; entry heard as 24,841 (transcript may be wrong; probably 22,841) on 27 October at 12:15; later high 23,799, about 1,000 points.
7. Money check: volume x close = value traded in the candle. Example 15 Oct 2026 9:15 candle: over 4 lakh x about 23,091 = about Rs 1,000 crore. A stock example is 53,200 x a close heard as 74418 (probably 744.18).
8. The speaker warns that the stop will be hit often. CCI plus RSI or DMI are suggested as extras, with no settings.

**B. Rules**

**Rule 6.1: 3-hour Heikin Ashi indecision double-break (long)**

- Type: swing
- Market: Nifty, stocks; futures or monthly options
- Timeframe: 3-hour Heikin Ashi
- Entry: Doji/spinning top near prior support; a later candle breaks its high; buy when the high of that breaking candle is broken (intrabar)
- Stop: Low of the indecision candle
- Exit: 1:5 reward:risk, or trail
- Conditions: Volume above average. Indecision not defined. [ANALYST SUGGESTION, not from video] HA body <= 25% of range, within 0.5% of a 20-bar low; second break within 3 bars; price fills from real candles
- Data needed: 3-hour OHLCV; futures volume
- Testable: yes
- Claim: Example gained about 1,000 Nifty points
- Clarity: medium

**Rule 6.2: 3-hour HA setup with trailing stop**

- Type: swing
- Market: Nifty, stocks
- Timeframe: 3-hour Heikin Ashi
- Entry: Same entry
- Stop: Low of the indecision candle, then trail
- Exit: Trail after a large gain; method not given
- Conditions: [ANALYST SUGGESTION, not from video] trail below the prior 2-candle low after 2R
- Data needed: 3-hour OHLC
- Testable: partly
- Claim: Larger moves can be held
- Clarity: medium

**Rule 6.3: Large-money candle filter**

- Type: swing
- Market: Nifty futures, stocks
- Timeframe: 3-hour
- Entry: Mark candles with exceptional volume x close; trade only in the direction the market confirms
- Stop: not applicable
- Exit: not applicable
- Conditions: Cut-off number not given; Rs 1,000 crore is an example for one Nifty candle
- Data needed: OHLCV
- Testable: partly
- Claim: Large players pay to build such candles
- Clarity: low

**C. Forecasts to track**

- None.

**D. Comment**

- New/useful: two-step confirmation plus a stop at the pattern low. One of the better-defined setups in the packet.
- Weakness: at 1:5 it needs over 16.7% winners before costs, and no win rate is given. Overnight gaps can skip the stop.
- Heikin Ashi prices are averages; backtest fills on real prices. NSE's 3-hour bars are uneven: the last bar starts at 15:15 and is very short.

### Video 7: Seedha Sauda Picks | Stock Market | Top 20 Stocks | Business News |Anuj Singhal | CNBC Awaaz | CNBC Awaaz. | KoHUiHM-zMc
Useful: PARTLY

**A. Key points**

1. Broadcast context: start of the Q1 FY27 update season. Many stock names were removed from the transcript.
2. US coffee futures rose about 9% in a day: positive for Indian companies that import, process and export coffee.
3. MCX: broker target 3,600; undisputed leader in non-agri derivatives; about 20% annual growth expected.
4. KPIT: Q1 FY27 dollar revenue may fall about 1%, muted quarter; the stock had already dropped 6%. Read-across to Tata Elxsi and L&T Technology Services.
5. Kotak Bank: portfolio purchase brings about 1.5 lakh sticky affluent clients (heard with a rupee sign).
6. Unnamed lender: sanctions +93% but disbursements only +28% year on year; watch the gap.
7. Brokers/prop traders: bank-guarantee collateral requirement moves from 50% to 100%, negative for funding cost.
8. Technical picks (names removed): falling trend-line break near Rs 927, 27% below the swing high and 40% below the all-time high; another with a 20-month breakout; another at an all-time high.
9. Unnamed: Rs 535 crore orders in June. Real estate project 1.7 million sq ft with GDV Rs 200 crore (transcript may be wrong: only about Rs 1,180 per sq ft).

**B. Rules**

**Rule 7.1: Coffee price read-across**

- Type: swing
- Market: Indian coffee processors and exporters
- Timeframe: 1 day to a few days
- Entry: Buy after a sharp rise in US coffee futures (example 9% in one day)
- Stop: number not given
- Exit: number not given
- Conditions: Higher bean cost can also hurt margins; check pass-through
- Data needed: US coffee futures; stock prices
- Testable: yes
- Claim: Coffee-linked stocks should react
- Clarity: medium

**Rule 7.2: MCX broker target**

- Type: investing
- Market: Indian stock (cash)
- Timeframe: daily chart; holding period not given
- Entry: Price number not given
- Stop: number not given
- Exit: Target 3,600
- Conditions: Market leadership; about 20% CAGR
- Data needed: Daily OHLC from the broadcast date
- Testable: yes
- Claim: Long growth runway
- Clarity: medium

**Rule 7.3: Falling trend-line break after a deep correction**

- Type: swing
- Market: Indian stocks (cash)
- Timeframe: 1 day
- Entry: Buy when a stock about 27% below its swing high breaks a falling trend line (example near 927)
- Stop: number not given
- Exit: Previous swing high
- Conditions: Trend-line rules not given; breakout day gain about 4%
- Data needed: Daily OHLC
- Testable: partly
- Claim: Previous swing high can be reached
- Clarity: medium

**Rule 7.4: Multi-month breakout**

- Type: swing
- Market: Indian stocks (cash)
- Timeframe: 1 day / 1 week
- Entry: Buy a close above a 20-month high
- Stop: number not given
- Exit: number not given
- Conditions: [ANALYST SUGGESTION, not from video] daily close above the 400-bar high; stop 2x ATR
- Data needed: Daily OHLC
- Testable: yes
- Claim: Such stocks do not stop after one day
- Clarity: medium

**Rule 7.5: Peer read-across from a weak update**

- Type: swing
- Market: Engineering R&D / IT stocks
- Timeframe: 1-5 days
- Entry: When one company gives a weak quarterly update and falls about 6%, be cautious on close peers
- Stop: number not given
- Exit: number not given
- Conditions: KPIT to Tata Elxsi and LTTS; direction for peers not explicit
- Data needed: Update dates; prices
- Testable: yes
- Claim: Weakness can spread
- Clarity: medium

**Rule 7.6: Sanction vs disbursement gap**

- Type: investing
- Market: Lenders
- Timeframe: Quarterly
- Entry: Be cautious when sanctions grow far faster than disbursements (93% vs 28%)
- Stop: not applicable
- Exit: not applicable
- Conditions: Cut-off number not given
- Data needed: Quarterly business updates
- Testable: partly
- Claim: The gap has to be watched
- Clarity: low

**C. Forecasts to track**

- MCX 3,600 (horizon not stated). KPIT Q1 FY27 dollar revenue about -1%. Broadcast date is not in the file, so find it before scoring.

**D. Comment**

- Best testable rules: 20-month breakout and commodity read-across.
- Weakness: missing names make many picks untraceable, and no stops are given.
- After a 6% fall the bad news may already be priced in; the host notes this himself.

### Video 8: NIFTY 9:15 Option Strategy 🔥 | Best Option Trading Strategy | #trading #optiontrading #intraday | Rich Traders | OYn4cgyyOsM
Useful: YES

**A. Key points**

1. Opening-session pullback setup on a 5-min chart; only about the first 30-40 minutes are traded. Heard as "950" strategy; the title says 9:15.
2. Condition: the day must not look sideways. Avoid a first candle with wicks on both sides or a very small body.
3. Bearish day: strong red opening candle without much wick. Bullish day: opens above the previous close and the first candle is bullish.
4. Wait for a "pause" candle: small, opposite colour, with the LOWEST volume of all candles so far that day.
5. Entry: break of the pause candle's low (short) or high (long).
6. Stop: beyond the recent swing. Skip the trade if the pause candle makes the stop too large (limit: number not given).
7. Target: minimum 1:2. Examples: 25-26 points risk, 50 points target; on 16 September 20 points risk, over 1:2 reached.

**B. Rules**

**Rule 8.1: Opening pause-candle breakout, short**

- Type: intraday
- Market: Nifty, via put options
- Timeframe: 5-min; first 30-40 min
- Entry: Strong red open; then a small green candle with the lowest volume so far; enter on the break of its low
- Stop: Above the recent swing high (examples 25-26 points)
- Exit: Minimum 1:2 (about 50 points)
- Conditions: Skip sideways opens. [ANALYST SUGGESTION, not from video] first candle body >= 60% of range; pause must occur by 9:55; close any open trade at 15:15
- Data needed: 5-min Nifty futures OHLCV; option prices
- Testable: yes
- Claim: High accuracy claimed, number not given
- Clarity: medium

**Rule 8.2: Opening pause-candle breakout, long**

- Type: intraday
- Market: Nifty, via call options
- Timeframe: 5-min; first 30-40 min
- Entry: Open above the previous close and bullish first candle; then a small red candle with the lowest volume so far; enter on the break of its high
- Stop: Below the recent swing low (example 20 points)
- Exit: Minimum 1:2 (about 40 points)
- Conditions: Large gap-ups are to be avoided (size number not given)
- Data needed: 5-min Nifty futures OHLCV; option prices
- Testable: yes
- Claim: Worked on 16 September
- Clarity: medium

**Rule 8.3: Sideways-open filter**

- Type: intraday
- Market: Nifty
- Timeframe: 5-min
- Entry: No trade if the first candle has wicks on both sides or is small
- Stop: not applicable
- Exit: not applicable
- Conditions: Compare the setup with and without this filter
- Data needed: 5-min OHLC
- Testable: partly
- Claim: Such candles signal a sideways day
- Clarity: medium

**C. Forecasts to track**

- None.

**D. Comment**

- New/useful: clear trend, low-volume pause, breakout sequence with a small stop. Easy to code.
- Weakness: the first candle always has huge volume, so 'lowest volume so far' is easily met. Only winning examples are shown.
- Contradiction: gap-ups are called sideways risk, yet the long example needs an open above the previous close. A spot-point target is not an equal option-price target.

### Video 9: I Followed One Simple Strategy for 8 Days (The Results Were Shocking) | Tanisha Garg | V2kVVOpKVkk
Useful: YES

**A. Key points**

1. 5-min EMA pullback setup, reviewed on recent days (16-20 November mentioned). EMA length: number not given in this transcript (it was in the earlier video).
2. Long: a candle closes above the EMA; at least one of the NEXT TWO candles is red but still closes above the EMA; enter when any later candle breaks that red candle's high.
3. Short: a candle closes below the EMA; one of the next two is green but still closes below it; enter when its low is broken.
4. Invalid if neither of the next two candles has the opposite colour, or if it closes on the other side of the EMA.
5. Stop: a 5-min CLOSE on the other side of the EMA, not a touch. Actual loss can be 2-4 points more.
6. Target: minimum 1:3 (example 20 points risk, 60 points gain).
7. Setups appearing around 2:00 PM were ignored.
8. Results are incomplete in the transcript; at least one loss is mentioned. The speaker says it takes three straight losses to cancel one win.

**B. Rules**

**Rule 9.1: EMA two-candle pullback, long**

- Type: intraday
- Market: Index / stocks intraday
- Timeframe: 5-min
- Entry: Close above the EMA; one of the next two candles is red and closes above the EMA; buy on a break of its high by any later candle
- Stop: 5-min close below the EMA
- Exit: Minimum 1:3
- Conditions: EMA length number not given; expiry of the signal not given. [ANALYST SUGGESTION, not from video] test EMA 9, 20, 50; cancel if price closes below the EMA before entry; initial risk = entry minus EMA
- Data needed: 5-min OHLC
- Testable: partly
- Claim: Earlier video called it a profit-making machine
- Clarity: medium

**Rule 9.2: EMA two-candle pullback, short**

- Type: intraday
- Market: Index / stocks intraday
- Timeframe: 5-min
- Entry: Close below the EMA; one of the next two candles is green and closes below the EMA; sell on a break of its low by any later candle
- Stop: 5-min close above the EMA
- Exit: Minimum 1:3
- Conditions: Same definitions as the long rule
- Data needed: 5-min OHLC
- Testable: partly
- Claim: Same claim
- Clarity: medium

**Rule 9.3: Afternoon cut-off**

- Type: intraday
- Market: Index / stocks intraday
- Timeframe: 5-min
- Entry: Ignore new signals from about 2:00 PM
- Stop: not applicable
- Exit: not applicable
- Conditions: Implied by one comment, not stated as a firm rule
- Data needed: 5-min OHLC with time
- Testable: yes
- Claim: Late setups have little use
- Clarity: low

**C. Forecasts to track**

- None.

**D. Comment**

- New/useful: precise candle sequence, and a short review that includes a losing trade.
- Weakness: eight days is far too small. At 1:3, 25% winners only breaks even before costs, and sideways days will give many EMA crosses.
- The missing EMA length must be taken from the earlier video before testing.

### Video 10: Top 20 Stocks Picks LIVE | Stock Market | Top 20 Stocks | Business News | Anuj Singhal | CNBC Awaaz | CNBC Awaaz. | WSU6I6RObbs
Useful: PARTLY

**A. Key points**

1. Date clue: Monday after Q1 FY27 results, the day the new closing session began. Several stock names were removed.
2. Crude fell from about $89.4 to about $83-84 (around 4%) on easing tension: positive for oil marketing, paints (Asian Paints, Berger) and Pidlite; negative for upstream oil; Nalco's aluminium story weakens.
3. Bank Nifty: gap-up of 350-400 points expected, opening above the 200-day MA at 57,450. GIFT Nifty about +150.
4. Nifty IT: stalled near its 200-day MA, so the show booked profits there.
5. Risk rule: carry overnight long positions only with a put hedge, because weekend news can reverse the market.
6. New closing session: cash trading in F&O stocks ends 3:15 PM, then a closing session with a dynamic price band; futures trade until 3:40 PM. It replaces the last-half-hour VWAP close for those stocks.
7. Strong results (unnamed pharma, custom synthesis): revenue +28% vs 21% expected, EBITDA +72% vs 25%, margin 30% to 40.8%, profit +65% vs 20%.
8. Glenmark (probably): revenue +23%, EBITDA Rs 581 to 805 crore (+39%), margin 17.8% to 20%; expensive, but Kotak MF bought about 18.47 lakh shares.
9. CDSL quarter on quarter: revenue +27%, margin +270 bps, profit +47%. Concord Biotech: revenue +26%, exports +46%, EBITDA +34%, profit +33%.
10. Nalco: revenue +39%, EBITDA +81%, margin 39% to 51%, profit +91%. ITC weak: profit and EBITDA -27%, revenue -14%. Maruti sales +34%, entry segment +90%.
11. Blue Dart: revenue +15%, EBITDA +13%, margin +220 bps, profit +81%. These do not fit together: a higher margin needs EBITDA to grow faster than sales (transcript may be wrong).
12. Unnamed stock: target up to Rs 32, near a 4-year high. Defence company: Rs 847 crore orders since 13 July, exports to be about 10% of revenue.

**B. Rules**

**Rule 10.1: Earnings surprise continuation**

- Type: swing
- Market: Indian stocks (cash)
- Timeframe: 1-5 days after results
- Entry: Buy when revenue, EBITDA and profit all beat estimates by a wide margin (example profit +65% vs +20% expected)
- Stop: number not given
- Exit: number not given
- Conditions: Day-2 follow-through expected even after a 5.5-6% first reaction. [ANALYST SUGGESTION, not from video] enter next open, hold 5/20/60 days
- Data needed: Results, consensus estimates, prices
- Testable: yes
- Claim: Day-2 action can continue
- Clarity: medium

**Rule 10.2: Crude fall sector rotation**

- Type: swing
- Market: Oil marketing, paints, adhesives vs upstream oil
- Timeframe: 1 day to weeks
- Entry: After crude drops about 4%, favour OMCs, paints and Pidlite; avoid upstream producers
- Stop: number not given
- Exit: number not given
- Conditions: Measure gap vs after-open return separately
- Data needed: Brent; sector prices
- Testable: yes
- Claim: Lower input cost helps users, hurts producers
- Clarity: high

**Rule 10.3: Hedged overnight carry**

- Type: options
- Market: Nifty / Bank Nifty longs
- Timeframe: Overnight and weekend
- Entry: If holding longs overnight, buy puts before the close
- Stop: not applicable
- Exit: Remove or review next morning
- Conditions: Strike and ratio: number not given
- Data needed: Option prices; overnight gaps
- Testable: partly
- Claim: Protects against surprise news
- Clarity: medium

**Rule 10.4: Book profits near the 200-day MA from below**

- Type: swing
- Market: Nifty IT (index)
- Timeframe: 1 day
- Entry: Reduce longs when a rally stalls near the 200-day MA
- Stop: not applicable
- Exit: At or near the 200-day MA
- Conditions: 'Stall' not defined
- Data needed: Daily index OHLC
- Testable: partly
- Claim: Nifty IT fell the next day
- Clarity: medium

**Rule 10.5: Closing-session timing change**

- Type: other
- Market: NSE F&O stocks, stock and index futures
- Timeframe: End of day
- Entry: Adjust end-of-day orders: cash in F&O stocks to 3:15 PM, futures to 3:40 PM
- Stop: not applicable
- Exit: not applicable
- Conditions: As stated on the show; confirm in the current NSE circular
- Data needed: Exchange timings
- Testable: no
- Claim: Continuous-session and settlement times change
- Clarity: medium

**C. Forecasts to track**

- Bank Nifty open +350-400 points, above 57,450 (same day).
- Unnamed stock Rs 32: cannot be tracked.
- Broadcast date is not in the file, so find it before scoring.

**D. Comment**

- Most useful operationally: the closing-time change affects any system that uses a 3:15-3:30 exit or the closing price.
- Best testable rules: earnings surprise drift and crude-linked rotation; both effects may be mostly in the opening gap.
- Weakness: many figures without names, and no stops.

### Video 11: Tushar Pradhan Stock Picks | ‘AI से जुड़े सेक्टर में बड़ी गिरावट, नैस्डैक फिसला’ | Big Market Voices | CNBC Awaaz. | kPILepLzmfc
Useful: PARTLY

**A. Key points**

1. Tushar Pradhan: foreign money may diversify towards India, seen as a safer growth market while AI-linked markets fall.
2. GDP growth above 7% with solid corporate earnings supports this.
3. FMCG: old valuations of 70-80 times earnings are unlikely to return for long, because infrastructure, manufacturing and industrials should grow faster.
4. Keep FMCG as a defensive allocation (percentage: number not given), not as the main bet.

**B. Rules**

**Rule 11.1: Cyclicals over FMCG in high growth**

- Type: investing
- Market: Infrastructure, manufacturing, industrials vs FMCG
- Timeframe: Multi-year
- Entry: When real GDP growth is about 7%, overweight infrastructure, manufacturing and industrials relative to FMCG
- Stop: number not given
- Exit: Review if growth falls; level number not given
- Conditions: Keep some FMCG for defence
- Data needed: Sector total-return indices; GDP
- Testable: yes
- Claim: These sectors grow much faster than FMCG at 7% GDP growth
- Clarity: medium

**Rule 11.2: Avoid FMCG at 70-80x earnings**

- Type: investing
- Market: FMCG stocks
- Timeframe: Multi-year
- Entry: Do not pay for a return to 70-80x P/E
- Stop: not applicable
- Exit: not applicable
- Conditions: Acceptable P/E: number not given
- Data needed: Historical P/E; forward returns
- Testable: yes
- Claim: Case for a return to 70-80x is weak
- Clarity: medium

**Rule 11.3: India as AI-diversifier**

- Type: macro
- Market: Nifty vs Nasdaq
- Timeframe: Months
- Entry: Favour India when AI-heavy markets fall and investors diversify
- Stop: number not given
- Exit: number not given
- Conditions: Trigger not defined
- Data needed: FPI flows; Nifty and Nasdaq
- Testable: partly
- Claim: Flows may shift to India
- Clarity: low

**C. Forecasts to track**

- Possible foreign inflow shift to India (no date). FMCG not returning to 70-80x for long. Broadcast date is not in the file, so find it before scoring.

**D. Comment**

- Useful: the FMCG vs cyclicals view can be tested directly with sector indices.
- Weakness: faster sector growth does not guarantee better returns; starting valuation matters.
- In a sharp global sell-off India usually falls too, so 'safe haven' needs evidence.

### Video 12: Intraday Trading में Entry कब लें और Exit कब करें? | Price Action Strategy Masterclass | HOLD with Priyank | ki1_V3LAhyo
Useful: YES

**A. Key points**

1. Nifty replay of 30 November (gap-up day), comparing 15-min, 5-min and 1-min charts.
2. Candle-range method: let the FIRST 15-min candle close, mark its high and low, then watch the next two 15-min candles.
3. Fake-out: price goes beyond one side and returns into the range; trade towards the opposite side. Fake-out above = short, target the 15-min low; fake-out below = long, target the 15-min high.
4. True breakout: enter in the breakout direction. A lower timeframe shows it earlier but with more noise.
5. "Immediate fake-out": the candle has closed beyond the level, then enter on a pullback. The short wording is partly unclear.
6. First target is always 1:1 (or the opposite range edge); second target 2.5R. If price almost reaches 1:1, trail the stop.
7. Three-drive pattern: three successive pushes (three highs for a short, three lows for a long) at an important support/resistance, such as the 15-min level. Stop beyond the third push.
8. Swing low: the middle candle's low is below the lows of the candles on its left and right.
9. After a 15-min stop-out, stop and reassess the structure; do not look for longs on 5-min until the range is actually broken.
10. Result shown for the day: 15-min trade lost 1R; a later 5-min three-drive trade aimed for 2.5R; two 1-min trades reached both targets. The transcript ends mid-sentence.

**B. Rules**

**Rule 12.1: First 15-min range fake-out**

- Type: intraday
- Market: Nifty 50
- Timeframe: 15-min; confirm within the next two candles
- Entry: After price trades beyond the first 15-min high and closes back inside, short; mirror long below the low
- Stop: Beyond the fake-out extreme
- Exit: T1 = 1:1 or the opposite edge; T2 = 2.5R
- Conditions: 'Closes back inside' is my reading of the fake-out description. [ANALYST SUGGESTION, not from video] half off at T1, stop to entry
- Data needed: 15-min and 1-min OHLC
- Testable: yes
- Claim: Opposite edge is the target; the day's 15-min example lost 1R
- Clarity: medium

**Rule 12.2: First 15-min range breakout**

- Type: intraday
- Market: Nifty 50
- Timeframe: 15-min; 5-min for earlier entry
- Entry: Enter when a candle closes outside the first 15-min range and holds through the two-candle wait
- Stop: number not given
- Exit: T1 = 1:1; T2 = 2.5R
- Conditions: [ANALYST SUGGESTION, not from video] stop at mid-range or opposite edge
- Data needed: 15-min and 5-min OHLC
- Testable: partly
- Claim: Basic breakout plan
- Clarity: medium

**Rule 12.3: Three-drive reversal at a key level**

- Type: intraday
- Market: Nifty 50
- Timeframe: 1-min or 5-min, at a 15-min level
- Entry: After three successive highs (short) or lows (long) at support/resistance, enter at the next candle open
- Stop: Beyond the third push
- Exit: T1 = 1:1; T2 = 2.5R
- Conditions: Spacing and depth of pushes not defined. [ANALYST SUGGESTION, not from video] three swing points within 0.15%, each a new extreme, RSI divergence optional
- Data needed: 1-min and 5-min OHLC
- Testable: partly
- Claim: 1-min and 5-min examples worked that day
- Clarity: medium

**Rule 12.4: Trail when nearly at 1:1**

- Type: intraday
- Market: Nifty 50
- Timeframe: Any intraday
- Entry: Trade management only
- Stop: Move the stop closer when price almost reaches 1:1
- Exit: not applicable
- Conditions: 'Almost' not defined. [ANALYST SUGGESTION, not from video] at 0.8R move stop to -0.3R
- Data needed: Trade-level price path
- Testable: yes
- Claim: Avoids a full loss after a near miss
- Clarity: medium

**C. Forecasts to track**

- None.

**D. Comment**

- New/useful: compares three timeframes on the same day and shows a losing trade. Fake-out vs breakout logic is clear.
- Weakness: the trader already knows the day's result during replay, which is strong hindsight bias.
- Trading both fake-outs and breakouts on three timeframes means something always 'works'. Test each separately.

### Video 13: Sushant Bhansali Stock Picks | बाजार में निवेशकों के लिए बड़ा मौका?| Anuj Singhal | Big Market Voice | CNBC Awaaz. | lSHxPDn5QMI
Useful: PARTLY

**A. Key points**

1. Sushant Bhansali: bank margins weakened after rate cuts began in February of the previous year; he expects improvement for the next 2-3 quarters.
2. Public-sector banks have recovered over 5-6 years and now have strong balance sheets.
3. Telecom: positive for 2-3 years because the market has consolidated to about 2.5 players; a large IPO is ahead.
4. Two big themes: goods exports (India's world share under 2%, rank about 19-20) and import substitution.

**B. Rules**

**Rule 13.1: Bank margin recovery**

- Type: positional
- Market: Banks, especially PSU banks
- Timeframe: 2-3 quarters
- Entry: Overweight banks as net interest margins stop falling after a rate-cut cycle
- Stop: number not given
- Exit: After 2-3 quarters or when margins stop improving
- Conditions: Entry level not given
- Data needed: Quarterly NIM; repo rate; prices
- Testable: yes
- Claim: Margins to rise for 2-3 quarters
- Clarity: medium

**Rule 13.2: Consolidated-industry theme**

- Type: investing
- Market: Telecom
- Timeframe: Multi-year
- Entry: Prefer industries reduced to about 2-3 strong players with pricing power
- Stop: number not given
- Exit: number not given
- Conditions: Valuation limit not given
- Data needed: Market share; ARPU; return on capital
- Testable: partly
- Claim: Positive on telecom for 2-3 years
- Clarity: medium

**Rule 13.3: Exports and import substitution**

- Type: investing
- Market: Indian manufacturers
- Timeframe: Multi-year
- Entry: Select companies gaining export share or replacing imports
- Stop: number not given
- Exit: number not given
- Conditions: [ANALYST SUGGESTION, not from video] export sales growth > 15% for 3 years
- Data needed: Export revenue; customs data
- Testable: partly
- Claim: India has under 2% share, so there is room
- Clarity: low

**C. Forecasts to track**

- Bank margins improve over the next 2-3 quarters. Broadcast date is not in the file, so find it before scoring.

**D. Comment**

- Most trackable point: NIM direction in the next 2-3 quarterly results.
- Weakness: no valuations or stock names. After rate cuts, margins usually keep falling until deposits reprice.
- A large telecom IPO can also pull money away from listed telecom stocks.

### Video 14: AI Bubble Will Burst! Aswath Damodaran Explains What Could Trigger The Next Market Correction | ET Now | urf0KbYU4mI
Useful: YES

**A. Key points**

1. Aswath Damodaran: IPOs are traded, not invested in; prices are driven by mood, so do not treat an IPO as a value purchase.
2. Gold: poor long-term investment but a useful hedge. If about 80% of your money is in financial assets, put part of the other 20% in gold against inflation and debt worries.
3. Gold hit about $5,300 in January and was more than 20% below that at the time of the interview.
4. Young earners: your future income (human capital) is about 80% of your real wealth. Build that first and use index funds meanwhile.
5. As savings of 5-10% of income come in, move gradually from the index fund to other investments.
6. Biggest investor problem: acting in real time (for example moving everything from stocks to Bitcoin in a lunch break).
7. AI: "definitely a bubble", though not automatically bad. AI products earn about $250 billion against about $3 trillion capex; AI capex is about 4% of US GDP vs 2.5% for railroads.
8. Warning sign: a company fell 4% during its call as the CFO described higher AI capex; markets are starting to punish spending.
9. Common valuation mistake: projecting the last 10 years' growth and margins forward.

**B. Rules**

**Rule 14.1: Gold as a small hedge**

- Type: investing
- Market: Multi-asset portfolio
- Timeframe: Long term
- Entry: With about 80% in financial assets, place part of the remaining 20% in gold
- Stop: not applicable
- Exit: Rebalance; frequency number not given
- Conditions: Exact gold share: number not given. [ANALYST SUGGESTION, not from video] test 0%, 5%, 10%, 15% with yearly rebalancing
- Data needed: Equity, bond and gold total returns; CPI
- Testable: yes
- Claim: Poor long-term return, useful short-term hedge
- Clarity: medium

**Rule 14.2: Index core, gradual active**

- Type: investing
- Market: Equity portfolio
- Timeframe: Long term
- Entry: Start with index funds; direct new savings (5-10% of income) step by step to chosen investments
- Stop: not applicable
- Exit: not applicable
- Conditions: Pace not given
- Data needed: Fund returns
- Testable: partly
- Claim: Passive is accessible and better for most
- Clarity: medium

**Rule 14.3: IPO is a trade**

- Type: investing
- Market: IPOs
- Timeframe: Listing to 1 year
- Entry: Do not buy IPOs as long-term value investments
- Stop: not applicable
- Exit: Sell on listing/mood if traded; exact exit not given
- Conditions: [ANALYST SUGGESTION, not from video] compare listing-day exit with 6 and 12-month holding vs index
- Data needed: IPO prices; index
- Testable: yes
- Claim: IPOs are priced on mood
- Clarity: medium

**Rule 14.4: AI capex reaction signal**

- Type: macro
- Market: US large-cap technology
- Timeframe: Quarterly
- Entry: Reduce AI exposure when markets repeatedly punish higher capex guidance
- Stop: number not given
- Exit: number not given
- Conditions: Single example: -4% on the call. [ANALYST SUGGESTION, not from video] average 1-day reaction to capex increases across big tech
- Data needed: Earnings dates; capex guidance; prices
- Testable: partly
- Claim: Could be an early sign that the bubble is under strain
- Clarity: medium

**Rule 14.5: Avoid extrapolating growth and margins**

- Type: investing
- Market: Stock valuation
- Timeframe: 10-year forecast
- Entry: Do not use the past 10-year growth and margin as the default for the next 10
- Stop: not applicable
- Exit: not applicable
- Conditions: [ANALYST SUGGESTION, not from video] fade growth towards nominal GDP
- Data needed: Financial statements
- Testable: partly
- Claim: A common error in valuation
- Clarity: medium

**C. Forecasts to track**

- AI bubble correction: no date. Track AI revenue ($250 billion) vs capex ($3 trillion) and capex share of GDP (4%). Broadcast date is not in the file, so find it before scoring.

**D. Comment**

- Useful: balanced on gold and AI, and gives two numbers to track. Capex is about 12 times current AI revenue.
- Weakness: no timing for the bubble. Revenue is yearly while capex is probably cumulative, so the ratio overstates the gap.
- The hedge percentage is open; test several weights.

### Video 15: Gold & Silver to EXPLODE When This Happens — Frank Holmes Warning | Wall Street Bullion | zsfD9ho0noo
Useful: PARTLY

**A. Key points**

1. Frank Holmes runs a fund company with gold and airline products, so he has an interest in these views.
2. Signal: when price falls two standard deviations below normal, he claims a 98% chance of a big rally.
3. Second stage: buying expands when price moves above the 50-day moving average.
4. He says data-centre, Nvidia and semiconductor stocks had fallen more than two standard deviations.
5. Stock selection for miners: growth in revenue per share, cash flow or operating income, and free cash flow. About a decade ago fewer than 20 companies had free cash flow.
6. Seasonality: airlines positive in the fourth quarter about 80% of the time; gold positive year on year about 80% of the time this century.
7. Typical rebound from lows: up to 18%.
8. Gold stocks' rally expected to last until year-end. He links more gains to a change in control of the US Congress on 3 January and higher spending.

**B. Rules**

**Rule 15.1: Two-standard-deviation oversold rebound**

- Type: swing
- Market: Gold, gold miners, sector indices
- Timeframe: Period not given
- Entry: Buy when price or return is two standard deviations below its mean
- Stop: number not given
- Exit: Typical rebound up to 18%
- Conditions: Look-back period missing. [ANALYST SUGGESTION, not from video] 20-day and 60-day rolling z-score <= -2; hold 20/60 days; compare with all days
- Data needed: Daily prices
- Testable: partly
- Claim: 98% probability of a big rally
- Clarity: low

**Rule 15.2: 50-day MA second buying wave**

- Type: swing
- Market: Gold, gold miners, sector indices
- Timeframe: 1 day
- Entry: Add when price, after an oversold low, closes above the 50-day MA
- Stop: Implied: below the 50-day MA
- Exit: number not given
- Conditions: Use after the previous rule
- Data needed: Daily prices
- Testable: yes
- Claim: Another group of buyers enters
- Clarity: medium

**Rule 15.3: Airlines in Q4**

- Type: positional
- Market: US airline stocks / ETF
- Timeframe: October to December
- Entry: Buy at the end of September
- Stop: number not given
- Exit: Sell at the end of December
- Conditions: Compare with the index in the same quarter
- Data needed: Daily or monthly prices
- Testable: yes
- Claim: Positive about 80% of fourth quarters
- Clarity: high

**Rule 15.4: Gold miner fundamental screen**

- Type: investing
- Market: Gold mining stocks
- Timeframe: Quarterly
- Entry: Rank by growth in revenue per share, operating cash flow and free cash flow per share
- Stop: number not given
- Exit: Rebalance quarterly [ANALYST SUGGESTION, not from video]
- Conditions: Weights and cut-offs: number not given
- Data needed: Company financials; share count
- Testable: partly
- Claim: Basis of his smart-beta approach
- Clarity: medium

**Rule 15.5: Gold yearly base rate**

- Type: investing
- Market: Gold
- Timeframe: 1 year
- Entry: Hold gold for calendar years
- Stop: not applicable
- Exit: Year-end
- Conditions: Base rate, not a timing signal
- Data needed: Gold yearly returns since 2000
- Testable: yes
- Claim: Positive about 80% of years this century
- Clarity: high

**C. Forecasts to track**

- Gold stocks rally until year-end. Further support after 3 January from US policy (his political view). Broadcast date is not in the file, so find it before scoring.

**D. Comment**

- Best testable: Q4 airlines and the gold base rate; both need only price data.
- Weakness: the 98% claim is doubtful. Two standard deviations describes how RARE a move is, not the chance of a rebound.
- An 80% positive rate means little unless it beats the stock index in the same quarters.

## Top 10 most promising rules

Ranked by how clearly each can be tested and how useful the answer would be, not by proven profit.

1. **Opening pause-candle breakout, short (Video 8, Rule 8.1)** - exact sequence, short window and small stop; needs only 5-min futures data.
2. **3-hour Heikin Ashi indecision double-break (long) (Video 6, Rule 6.1)** - clear two-step trigger and stop on a 3-hour chart; the 1:5 claim is easy to check.
3. **First 15-min range fake-out (Video 12, Rule 12.1)** - well-known range logic with fixed targets; test separately from the breakout version.
4. **EMA two-candle pullback, long (Video 9, Rule 9.1)** - precise candle rules; becomes fully testable once the EMA length is known.
5. **Earnings surprise continuation (Video 10, Rule 10.1)** - earnings surprise drift is measurable with public results and estimates.
6. **Multi-month breakout (Video 7, Rule 7.4)** - simple 20-month breakout, testable on all stocks.
7. **Crude fall sector rotation (Video 10, Rule 10.2)** - clear cause and sectors; shows whether anything is left after the opening gap.
8. **Airlines in Q4 (Video 15, Rule 15.3)** - one calendar rule with a stated 80% claim; quick to verify.
9. **Strong recovery close (Video 5, Rule 5.1)** - daily-data signal, and it can be compared with the weaker 'close at high' version.
10. **Gold as a small hedge (Video 14, Rule 14.1)** - directly useful for allocation; test several gold weights.

## CSV

```csv
packet,video_id,title,rule,type,market,timeframe,entry,stop,exit,conditions,data_needed,testable,claim,clarity
Packet_2026-12-11_01,DupgqDjxPuo,Learn Best Volume Trading Strategy On Youtube - Do Not Miss | nifty banknifty | forex crypto,VSA confirmed strong bar,intraday,"Gold, Nifty, Bank Nifty, forex, crypto",15-min in the example,"After a large candle with volume above the recent candles, enter when the next candle breaks and holds beyond its high (long) or low (short)",number not given,number not given,"How much larger: number not given. [ANALYST SUGGESTION, not from video] range and volume both > 1.5x the 20-bar average; stop at the other end of the bar; test 1R/2R/3R",OHLCV; futures volume for gold and indices,partly,Volume confirms whether a price move is genuine,medium
Packet_2026-12-11_01,DupgqDjxPuo,Learn Best Volume Trading Strategy On Youtube - Do Not Miss | nifty banknifty | forex crypto,VSA low-volume breakout fade,intraday,"Gold, Nifty, Bank Nifty, forex, crypto",15-min in the example,Treat a larger candle that breaks the previous high on lower volume as weak; short trigger not stated,number not given,number not given,"[ANALYST SUGGESTION, not from video] short below that candle's low within 3 bars, stop above its high",OHLCV,partly,Falling volume on a breakout signals a likely reversal,medium
Packet_2026-12-11_01,DupgqDjxPuo,Learn Best Volume Trading Strategy On Youtube - Do Not Miss | nifty banknifty | forex crypto,VSA climax reversal,intraday,"Gold, Nifty, Bank Nifty, forex, crypto",15-min in the example,"After a trend, a very large candle with the highest volume and no follow-through: exit trend trades or look for reversal",number not given,number not given,"Follow-through window not given. [ANALYST SUGGESTION, not from video] highest volume of 20 bars and no new extreme in the next 3 bars",OHLCV,partly,Very good sign of reversal or trend pause,medium
Packet_2026-12-11_01,DupgqDjxPuo,Learn Best Volume Trading Strategy On Youtube - Do Not Miss | nifty banknifty | forex crypto,VSA absorption alert,intraday,"Gold, Nifty, Bank Nifty, forex, crypto",15-min in the example,Small candle with very high volume after a move: tighten or prepare for the opposite side; no direct entry given,number not given,number not given,"[ANALYST SUGGESTION, not from video] volume > 2x and range < 0.7x the 20-bar average",OHLCV,partly,Large volume without price progress shows absorption,medium
Packet_2026-12-11_01,DupgqDjxPuo,Learn Best Volume Trading Strategy On Youtube - Do Not Miss | nifty banknifty | forex crypto,VSA breakdown on returning volume,intraday,"Gold, Nifty, Bank Nifty, forex, crypto",15-min in the example,Short when a low-volume consolidation breaks its low and volume starts rising,number not given,number not given,Pattern length not defined (about 10-20 candles shown),OHLCV,partly,Rising volume confirms the selling side,medium
Packet_2026-12-11_01,FyCBLUurMq0,Market Expert Outlook With Gautam Shah | 10 Ke Damdar Trades | Trading Stocks,Tata Technologies buy,swing,Indian stock (cash),daily chart; holding period not given,Buy at market; price number not given,705,Target 767,IT/engineering rebound,Daily OHLC from the broadcast date,yes,Analyst call,medium
Packet_2026-12-11_01,FyCBLUurMq0,Market Expert Outlook With Gautam Shah | 10 Ke Damdar Trades | Trading Stocks,Gujarat Fluorochemicals buy,swing,Indian stock (cash),daily chart; holding period not given,Buy at market; price number not given,"4,840","Target about 5,300",Strong sector buying,Daily OHLC from the broadcast date,yes,Analyst call,medium
Packet_2026-12-11_01,FyCBLUurMq0,Market Expert Outlook With Gautam Shah | 10 Ke Damdar Trades | Trading Stocks,Shree Cement buy,swing,Indian stock (cash),daily chart; holding period not given,"About 25,450","24,700","Target 26,900",Rounding bottom on the daily chart; reward:risk about 1.9,Daily OHLC from the broadcast date,yes,Analyst call,high
Packet_2026-12-11_01,FyCBLUurMq0,Market Expert Outlook With Gautam Shah | 10 Ke Damdar Trades | Trading Stocks,Trent buy,swing,Indian stock (cash),daily chart; holding period not given,"About 3,225","3,150","Target 3,420","Heard as 'on trend', context says Trent; three-way positive crossover; reward:risk 2.6",Daily OHLC from the broadcast date,yes,Analyst call,high
Packet_2026-12-11_01,FyCBLUurMq0,Market Expert Outlook With Gautam Shah | 10 Ke Damdar Trades | Trading Stocks,LIC (LICI) buy,positional,Indian stock (cash),daily chart; holding period not given,About 406,395,Targets 425 and 430,Higher-bottom formation; may take time; reward:risk about 1.7-2.2,Daily OHLC from the broadcast date,yes,Analyst call,high
Packet_2026-12-11_01,FyCBLUurMq0,Market Expert Outlook With Gautam Shah | 10 Ke Damdar Trades | Trading Stocks,Mphasis buy,swing,Indian stock (cash),daily chart; holding period not given,At market; price number not given,"2,384","Target 2,550",Price has reclaimed the 200-day MA,Daily OHLC from the broadcast date,yes,Bounce-back play,medium
Packet_2026-12-11_01,FyCBLUurMq0,Market Expert Outlook With Gautam Shah | 10 Ke Damdar Trades | Trading Stocks,ICICI Lombard (ICICI GI) buy,swing,Indian stock (cash),daily chart; holding period not given,At market; price number not given,"1,684","Target 1,755",Held the 20-day MA and reclaimed the 200-day MA,Daily OHLC from the broadcast date,yes,Analyst call,medium
Packet_2026-12-11_01,FyCBLUurMq0,Market Expert Outlook With Gautam Shah | 10 Ke Damdar Trades | Trading Stocks,Titan buy on dip,investing,Indian stock (cash),daily chart; holding period not given,"Buy at about 4,200-4,300",number not given,number not given,Only if price falls to the zone,Daily OHLC from the broadcast date,partly,Buy on dips,medium
Packet_2026-12-11_01,FyCBLUurMq0,Market Expert Outlook With Gautam Shah | 10 Ke Damdar Trades | Trading Stocks,Coforge momentum level,swing,Indian stock (cash),daily chart; holding period not given,"Bullish while above 2,060","Implied loss of 2,060","Resistance 2,150, then 2,175","Higher bottoms, near breakout",Daily OHLC from the broadcast date,yes,"Momentum continues above 2,060",medium
Packet_2026-12-11_01,FyCBLUurMq0,Market Expert Outlook With Gautam Shah | 10 Ke Damdar Trades | Trading Stocks,Fortis breakout,swing,Indian stock (cash),daily chart; holding period not given,Crossed its 5 November high; price number not given,number not given,"860-865 (linked to the 200-day MA), then 900",Levels partly garbled in transcript,Daily OHLC from the broadcast date,yes,Room to 900,low
Packet_2026-12-11_01,FyCBLUurMq0,Market Expert Outlook With Gautam Shah | 10 Ke Damdar Trades | Trading Stocks,OnEMI Technology broker target,investing,Indian stock (cash),daily chart; holding period not given,At market; price number not given,number not given,Rs 500,HSBC initiation with Buy; tech-led unsecured lender,Daily OHLC from the broadcast date,yes,Profit CAGR about 60% to FY29,medium
Packet_2026-12-11_01,FyCBLUurMq0,Market Expert Outlook With Gautam Shah | 10 Ke Damdar Trades | Trading Stocks,BSE Realty breakout,positional,BSE Realty index,Daily; breakout expected in 7-10 days,"Buy after a confirmed move above 7,300",number not given,"Target 9,000","'Confirmed' not defined. [ANALYST SUGGESTION, not from video] daily close above 7,300, stop on close back below",Daily index data,yes,"20% upside (7,300 to 9,000 is actually 23%)",medium
Packet_2026-12-11_01,FyCBLUurMq0,Market Expert Outlook With Gautam Shah | 10 Ke Damdar Trades | Trading Stocks,Reclaim of the 200-day MA after holding the 20-day MA,swing,Indian stocks (cash),1 day,"Buy when price, after being below, closes back above the 200-day MA and the last pullback held the 20-day MA",Call-specific; general rule number not given,Call-specific; general rule number not given,Generalised from the Mphasis and ICICI Lombard calls,Daily OHLC,partly,Used as the reason for two calls,medium
Packet_2026-12-11_01,FyCBLUurMq0,Market Expert Outlook With Gautam Shah | 10 Ke Damdar Trades | Trading Stocks,Gold/silver staged investment,investing,"Gold, silver",12-18 months,Accumulate at the levels current at broadcast; no trading positions,number not given,Review after 12-18 months,Price level not given,Gold and silver prices,partly,Correction is not a multi-decade top,low
Packet_2026-12-11_01,IS60SrAI4YQ,Trading में बस यही Follow करो! हर बार नई Strategy बदलना बंद करो,20-period MA exit for option trades,options,Index options,3-min or 5-min (10-min also shown),Own setup; not specified,The MA cross acts as the stop,Exit when price crosses below the 20-period SMA (long); mirror for short,"Close or touch not stated. [ANALYST SUGGESTION, not from video] use candle close",3/5-min OHLC of the underlying,yes,A must-follow exit for option series,medium
Packet_2026-12-11_01,IS60SrAI4YQ,Trading में बस यही Follow करो! हर बार नई Strategy बदलना बंद करो,RSI(9) bearish divergence warning,intraday,Index,5-min,Price makes higher highs while RSI(9) makes lower highs: avoid new longs or prepare to exit,number not given,number not given,Swing definition not given; mirror for lows,5-min OHLC,partly,RSI turned down before price,medium
Packet_2026-12-11_01,IS60SrAI4YQ,Trading में बस यही Follow करो! हर बार नई Strategy बदलना बंद करो,Bollinger squeeze alert,intraday,Index,5-min or 15-min,Bands narrowing: prepare for a breakout; direction not given,number not given,number not given,"[ANALYST SUGGESTION, not from video] bandwidth at a 50-bar low; trade the first close outside the band",OHLC,partly,Narrow bands precede movement,low
Packet_2026-12-11_01,IS60SrAI4YQ,Trading में बस यही Follow करो! हर बार नई Strategy बदलना बंद करो,India VIX check,options,Index options,Daily,Look at India VIX relative to 14 before trading,not applicable,not applicable,Action on either side of 14 is not stated,India VIX,no,number not given,low
Packet_2026-12-11_01,JgLLVw8q1Ko,"Dipan Mehta Stock Picks | AI, डिफेंस और ड्रोन मैन्युफैक्चरिंग में निवेश के मौके' Big Market Voices",Sugar cycle trade,positional,Sugar and ethanol stocks,A few quarters,Buy when Brazil output falls and domestic cane is diverted to ethanol,number not given,After a few quarters; exact exit not given,"Cyclical trade, not a long-term holding",Brazil (UNICA) output; sugar price; ethanol diversion,partly,Good results and returns over the next few quarters,medium
Packet_2026-12-11_01,JgLLVw8q1Ko,"Dipan Mehta Stock Picks | AI, डिफेंस और ड्रोन मैन्युफैक्चरिंग में निवेश के मौके' Big Market Voices",Hospital capacity expansion,investing,Hospital stocks,2-3 years,Prefer chains adding 30-50% capacity with strong recent results,number not given,number not given,Expect margins to dip while new beds fill,Bed additions; occupancy; EBITDA margin,partly,Supports long-term growth,medium
Packet_2026-12-11_01,JgLLVw8q1Ko,"Dipan Mehta Stock Picks | AI, डिफेंस और ड्रोन मैन्युफैक्चरिंग में निवेश के मौके' Big Market Voices",Demerger value unlock,investing,Apollo Hospitals type demergers,Until listing of the split business,Hold or buy before the demerger completes,number not given,number not given,Valuation limit not given,Demerger dates; prices,partly,Value unlock expected,low
Packet_2026-12-11_01,JgLLVw8q1Ko,"Dipan Mehta Stock Picks | AI, डिफेंस और ड्रोन मैन्युफैक्चरिंग में निवेश के मौके' Big Market Voices",Wait on expensive defence,investing,Defence stocks,Not given,Do not chase; buy only when margin of safety returns,not applicable,not applicable,Valuation level: number not given,P/E; order book,no,Sector is somewhat expensive,low
Packet_2026-12-11_01,KAUS_-lzDQs,🔴Top 20 Stocks Picks LIVE | Stock Market | Top 20 Stocks | Business News | Anuj Singhal | CNBC Awaaz,Strong recovery close,swing,Indian stocks (cash),1 day; next-day trade,"Shortlist a stock that recovers about 3% from the day's low and closes near, but not exactly at, the day's high",number not given,number not given,"Host says the plain 'close at day high' signal has lost accuracy. [ANALYST SUGGESTION, not from video] close in top 10% of range; buy next open, exit next close and after 5 days",Daily OHLC,yes,Used to pick L&T Finance,medium
Packet_2026-12-11_01,KAUS_-lzDQs,🔴Top 20 Stocks Picks LIVE | Stock Market | Top 20 Stocks | Business News | Anuj Singhal | CNBC Awaaz,Laggard catch-up in the same theme,swing,Stocks in one industry,Weeks to months,"When the leader is up about 200% in a year and a close peer only 45-50%, buy the peer",number not given,When the gap narrows; amount number not given,Example: Welspun Corp vs Jindal Saw,1-year returns by industry; valuations,yes,The valuation and return gap should narrow,medium
Packet_2026-12-11_01,KAUS_-lzDQs,🔴Top 20 Stocks Picks LIVE | Stock Market | Top 20 Stocks | Business News | Anuj Singhal | CNBC Awaaz,Pullback from all-time high,swing,Indian stocks (cash),1 day,"Stock recently at an all-time high, now about 12% lower, starts to break out again",number not given,Prior high implied,Example Belrise; trigger not defined,Daily OHLC,partly,Primary uptrend should resume,low
Packet_2026-12-11_01,KAUS_-lzDQs,🔴Top 20 Stocks Picks LIVE | Stock Market | Top 20 Stocks | Business News | Anuj Singhal | CNBC Awaaz,All-time-high breakout,swing,Indian stocks (cash),1 day,Buy on a confirmed all-time-high breakout,number not given,number not given,Example Seamec (+3.5% on the day),Daily OHLC,partly,Confirmed breakout,low
Packet_2026-12-11_01,KAUS_-lzDQs,🔴Top 20 Stocks Picks LIVE | Stock Market | Top 20 Stocks | Business News | Anuj Singhal | CNBC Awaaz,Welspun Corp broker target,investing,Indian stock (cash),daily chart; holding period not given,"About 2,523",number not given,"Target 3,250 (+29%)",US energy capex; already +196% in one year; promoter/management selling was mentioned,Daily OHLC from the broadcast date,yes,Jefferies Buy,high
Packet_2026-12-11_01,KAUS_-lzDQs,🔴Top 20 Stocks Picks LIVE | Stock Market | Top 20 Stocks | Business News | Anuj Singhal | CNBC Awaaz,Wakefit broker target,investing,Indian stock (cash),daily chart; holding period not given,About 152,number not given,Target 200 (+32%),"Revenue CAGR 19%, EBITDA CAGR 31%, margin 10.3% by FY29",Daily OHLC from the broadcast date,yes,Broker Buy,high
Packet_2026-12-11_01,KAUS_-lzDQs,🔴Top 20 Stocks Picks LIVE | Stock Market | Top 20 Stocks | Business News | Anuj Singhal | CNBC Awaaz,Falling US yields relief,macro,Nifty,Next day,Expect relief when the US 10-year yield falls after a spike,not applicable,not applicable,Size of fall: number not given,US 10-year yield; Nifty open,partly,Yield drop explained the positive start,low
Packet_2026-12-11_01,KFHUjWzuH0s,Why This Boring & Beautiful Swing Strategy Works in Both Stocks & Options | ft. Rajesh Jain,3-hour Heikin Ashi indecision double-break (long),swing,"Nifty, stocks; futures or monthly options",3-hour Heikin Ashi,Doji/spinning top near prior support; a later candle breaks its high; buy when the high of that breaking candle is broken (intrabar),Low of the indecision candle,"1:5 reward:risk, or trail","Volume above average. Indecision not defined. [ANALYST SUGGESTION, not from video] HA body <= 25% of range, within 0.5% of a 20-bar low; second break within 3 bars; price fills from real candles",3-hour OHLCV; futures volume,yes,"Example gained about 1,000 Nifty points",medium
Packet_2026-12-11_01,KFHUjWzuH0s,Why This Boring & Beautiful Swing Strategy Works in Both Stocks & Options | ft. Rajesh Jain,3-hour HA setup with trailing stop,swing,"Nifty, stocks",3-hour Heikin Ashi,Same entry,"Low of the indecision candle, then trail",Trail after a large gain; method not given,"[ANALYST SUGGESTION, not from video] trail below the prior 2-candle low after 2R",3-hour OHLC,partly,Larger moves can be held,medium
Packet_2026-12-11_01,KFHUjWzuH0s,Why This Boring & Beautiful Swing Strategy Works in Both Stocks & Options | ft. Rajesh Jain,Large-money candle filter,swing,"Nifty futures, stocks",3-hour,Mark candles with exceptional volume x close; trade only in the direction the market confirms,not applicable,not applicable,"Cut-off number not given; Rs 1,000 crore is an example for one Nifty candle",OHLCV,partly,Large players pay to build such candles,low
Packet_2026-12-11_01,KoHUiHM-zMc,Seedha Sauda Picks | Stock Market | Top 20 Stocks | Business News |Anuj Singhal | CNBC Awaaz,Coffee price read-across,swing,Indian coffee processors and exporters,1 day to a few days,Buy after a sharp rise in US coffee futures (example 9% in one day),number not given,number not given,Higher bean cost can also hurt margins; check pass-through,US coffee futures; stock prices,yes,Coffee-linked stocks should react,medium
Packet_2026-12-11_01,KoHUiHM-zMc,Seedha Sauda Picks | Stock Market | Top 20 Stocks | Business News |Anuj Singhal | CNBC Awaaz,MCX broker target,investing,Indian stock (cash),daily chart; holding period not given,Price number not given,number not given,"Target 3,600",Market leadership; about 20% CAGR,Daily OHLC from the broadcast date,yes,Long growth runway,medium
Packet_2026-12-11_01,KoHUiHM-zMc,Seedha Sauda Picks | Stock Market | Top 20 Stocks | Business News |Anuj Singhal | CNBC Awaaz,Falling trend-line break after a deep correction,swing,Indian stocks (cash),1 day,Buy when a stock about 27% below its swing high breaks a falling trend line (example near 927),number not given,Previous swing high,Trend-line rules not given; breakout day gain about 4%,Daily OHLC,partly,Previous swing high can be reached,medium
Packet_2026-12-11_01,KoHUiHM-zMc,Seedha Sauda Picks | Stock Market | Top 20 Stocks | Business News |Anuj Singhal | CNBC Awaaz,Multi-month breakout,swing,Indian stocks (cash),1 day / 1 week,Buy a close above a 20-month high,number not given,number not given,"[ANALYST SUGGESTION, not from video] daily close above the 400-bar high; stop 2x ATR",Daily OHLC,yes,Such stocks do not stop after one day,medium
Packet_2026-12-11_01,KoHUiHM-zMc,Seedha Sauda Picks | Stock Market | Top 20 Stocks | Business News |Anuj Singhal | CNBC Awaaz,Peer read-across from a weak update,swing,Engineering R&D / IT stocks,1-5 days,"When one company gives a weak quarterly update and falls about 6%, be cautious on close peers",number not given,number not given,KPIT to Tata Elxsi and LTTS; direction for peers not explicit,Update dates; prices,yes,Weakness can spread,medium
Packet_2026-12-11_01,KoHUiHM-zMc,Seedha Sauda Picks | Stock Market | Top 20 Stocks | Business News |Anuj Singhal | CNBC Awaaz,Sanction vs disbursement gap,investing,Lenders,Quarterly,Be cautious when sanctions grow far faster than disbursements (93% vs 28%),not applicable,not applicable,Cut-off number not given,Quarterly business updates,partly,The gap has to be watched,low
Packet_2026-12-11_01,OYn4cgyyOsM,NIFTY 9:15 Option Strategy 🔥 | Best Option Trading Strategy | #trading #optiontrading #intraday,"Opening pause-candle breakout, short",intraday,"Nifty, via put options",5-min; first 30-40 min,Strong red open; then a small green candle with the lowest volume so far; enter on the break of its low,Above the recent swing high (examples 25-26 points),Minimum 1:2 (about 50 points),"Skip sideways opens. [ANALYST SUGGESTION, not from video] first candle body >= 60% of range; pause must occur by 9:55; close any open trade at 15:15",5-min Nifty futures OHLCV; option prices,yes,"High accuracy claimed, number not given",medium
Packet_2026-12-11_01,OYn4cgyyOsM,NIFTY 9:15 Option Strategy 🔥 | Best Option Trading Strategy | #trading #optiontrading #intraday,"Opening pause-candle breakout, long",intraday,"Nifty, via call options",5-min; first 30-40 min,Open above the previous close and bullish first candle; then a small red candle with the lowest volume so far; enter on the break of its high,Below the recent swing low (example 20 points),Minimum 1:2 (about 40 points),Large gap-ups are to be avoided (size number not given),5-min Nifty futures OHLCV; option prices,yes,Worked on 16 September,medium
Packet_2026-12-11_01,OYn4cgyyOsM,NIFTY 9:15 Option Strategy 🔥 | Best Option Trading Strategy | #trading #optiontrading #intraday,Sideways-open filter,intraday,Nifty,5-min,No trade if the first candle has wicks on both sides or is small,not applicable,not applicable,Compare the setup with and without this filter,5-min OHLC,partly,Such candles signal a sideways day,medium
Packet_2026-12-11_01,V2kVVOpKVkk,I Followed One Simple Strategy for 8 Days (The Results Were Shocking),"EMA two-candle pullback, long",intraday,Index / stocks intraday,5-min,Close above the EMA; one of the next two candles is red and closes above the EMA; buy on a break of its high by any later candle,5-min close below the EMA,Minimum 1:3,"EMA length number not given; expiry of the signal not given. [ANALYST SUGGESTION, not from video] test EMA 9, 20, 50; cancel if price closes below the EMA before entry; initial risk = entry minus EMA",5-min OHLC,partly,Earlier video called it a profit-making machine,medium
Packet_2026-12-11_01,V2kVVOpKVkk,I Followed One Simple Strategy for 8 Days (The Results Were Shocking),"EMA two-candle pullback, short",intraday,Index / stocks intraday,5-min,Close below the EMA; one of the next two candles is green and closes below the EMA; sell on a break of its low by any later candle,5-min close above the EMA,Minimum 1:3,Same definitions as the long rule,5-min OHLC,partly,Same claim,medium
Packet_2026-12-11_01,V2kVVOpKVkk,I Followed One Simple Strategy for 8 Days (The Results Were Shocking),Afternoon cut-off,intraday,Index / stocks intraday,5-min,Ignore new signals from about 2:00 PM,not applicable,not applicable,"Implied by one comment, not stated as a firm rule",5-min OHLC with time,yes,Late setups have little use,low
Packet_2026-12-11_01,WSU6I6RObbs,Top 20 Stocks Picks LIVE | Stock Market | Top 20 Stocks | Business News | Anuj Singhal | CNBC Awaaz,Earnings surprise continuation,swing,Indian stocks (cash),1-5 days after results,"Buy when revenue, EBITDA and profit all beat estimates by a wide margin (example profit +65% vs +20% expected)",number not given,number not given,"Day-2 follow-through expected even after a 5.5-6% first reaction. [ANALYST SUGGESTION, not from video] enter next open, hold 5/20/60 days","Results, consensus estimates, prices",yes,Day-2 action can continue,medium
Packet_2026-12-11_01,WSU6I6RObbs,Top 20 Stocks Picks LIVE | Stock Market | Top 20 Stocks | Business News | Anuj Singhal | CNBC Awaaz,Crude fall sector rotation,swing,"Oil marketing, paints, adhesives vs upstream oil",1 day to weeks,"After crude drops about 4%, favour OMCs, paints and Pidlite; avoid upstream producers",number not given,number not given,Measure gap vs after-open return separately,Brent; sector prices,yes,"Lower input cost helps users, hurts producers",high
Packet_2026-12-11_01,WSU6I6RObbs,Top 20 Stocks Picks LIVE | Stock Market | Top 20 Stocks | Business News | Anuj Singhal | CNBC Awaaz,Hedged overnight carry,options,Nifty / Bank Nifty longs,Overnight and weekend,"If holding longs overnight, buy puts before the close",not applicable,Remove or review next morning,Strike and ratio: number not given,Option prices; overnight gaps,partly,Protects against surprise news,medium
Packet_2026-12-11_01,WSU6I6RObbs,Top 20 Stocks Picks LIVE | Stock Market | Top 20 Stocks | Business News | Anuj Singhal | CNBC Awaaz,Book profits near the 200-day MA from below,swing,Nifty IT (index),1 day,Reduce longs when a rally stalls near the 200-day MA,not applicable,At or near the 200-day MA,'Stall' not defined,Daily index OHLC,partly,Nifty IT fell the next day,medium
Packet_2026-12-11_01,WSU6I6RObbs,Top 20 Stocks Picks LIVE | Stock Market | Top 20 Stocks | Business News | Anuj Singhal | CNBC Awaaz,Closing-session timing change,other,"NSE F&O stocks, stock and index futures",End of day,"Adjust end-of-day orders: cash in F&O stocks to 3:15 PM, futures to 3:40 PM",not applicable,not applicable,As stated on the show; confirm in the current NSE circular,Exchange timings,no,Continuous-session and settlement times change,medium
Packet_2026-12-11_01,kPILepLzmfc,"Tushar Pradhan Stock Picks | ‘AI से जुड़े सेक्टर में बड़ी गिरावट, नैस्डैक फिसला’ | Big Market Voices",Cyclicals over FMCG in high growth,investing,"Infrastructure, manufacturing, industrials vs FMCG",Multi-year,"When real GDP growth is about 7%, overweight infrastructure, manufacturing and industrials relative to FMCG",number not given,Review if growth falls; level number not given,Keep some FMCG for defence,Sector total-return indices; GDP,yes,These sectors grow much faster than FMCG at 7% GDP growth,medium
Packet_2026-12-11_01,kPILepLzmfc,"Tushar Pradhan Stock Picks | ‘AI से जुड़े सेक्टर में बड़ी गिरावट, नैस्डैक फिसला’ | Big Market Voices",Avoid FMCG at 70-80x earnings,investing,FMCG stocks,Multi-year,Do not pay for a return to 70-80x P/E,not applicable,not applicable,Acceptable P/E: number not given,Historical P/E; forward returns,yes,Case for a return to 70-80x is weak,medium
Packet_2026-12-11_01,kPILepLzmfc,"Tushar Pradhan Stock Picks | ‘AI से जुड़े सेक्टर में बड़ी गिरावट, नैस्डैक फिसला’ | Big Market Voices",India as AI-diversifier,macro,Nifty vs Nasdaq,Months,Favour India when AI-heavy markets fall and investors diversify,number not given,number not given,Trigger not defined,FPI flows; Nifty and Nasdaq,partly,Flows may shift to India,low
Packet_2026-12-11_01,ki1_V3LAhyo,Intraday Trading में Entry कब लें और Exit कब करें? | Price Action Strategy Masterclass,First 15-min range fake-out,intraday,Nifty 50,15-min; confirm within the next two candles,"After price trades beyond the first 15-min high and closes back inside, short; mirror long below the low",Beyond the fake-out extreme,T1 = 1:1 or the opposite edge; T2 = 2.5R,"'Closes back inside' is my reading of the fake-out description. [ANALYST SUGGESTION, not from video] half off at T1, stop to entry",15-min and 1-min OHLC,yes,Opposite edge is the target; the day's 15-min example lost 1R,medium
Packet_2026-12-11_01,ki1_V3LAhyo,Intraday Trading में Entry कब लें और Exit कब करें? | Price Action Strategy Masterclass,First 15-min range breakout,intraday,Nifty 50,15-min; 5-min for earlier entry,Enter when a candle closes outside the first 15-min range and holds through the two-candle wait,number not given,T1 = 1:1; T2 = 2.5R,"[ANALYST SUGGESTION, not from video] stop at mid-range or opposite edge",15-min and 5-min OHLC,partly,Basic breakout plan,medium
Packet_2026-12-11_01,ki1_V3LAhyo,Intraday Trading में Entry कब लें और Exit कब करें? | Price Action Strategy Masterclass,Three-drive reversal at a key level,intraday,Nifty 50,"1-min or 5-min, at a 15-min level","After three successive highs (short) or lows (long) at support/resistance, enter at the next candle open",Beyond the third push,T1 = 1:1; T2 = 2.5R,"Spacing and depth of pushes not defined. [ANALYST SUGGESTION, not from video] three swing points within 0.15%, each a new extreme, RSI divergence optional",1-min and 5-min OHLC,partly,1-min and 5-min examples worked that day,medium
Packet_2026-12-11_01,ki1_V3LAhyo,Intraday Trading में Entry कब लें और Exit कब करें? | Price Action Strategy Masterclass,Trail when nearly at 1:1,intraday,Nifty 50,Any intraday,Trade management only,Move the stop closer when price almost reaches 1:1,not applicable,"'Almost' not defined. [ANALYST SUGGESTION, not from video] at 0.8R move stop to -0.3R",Trade-level price path,yes,Avoids a full loss after a near miss,medium
Packet_2026-12-11_01,lSHxPDn5QMI,Sushant Bhansali Stock Picks | बाजार में निवेशकों के लिए बड़ा मौका?| Anuj Singhal | Big Market Voice,Bank margin recovery,positional,"Banks, especially PSU banks",2-3 quarters,Overweight banks as net interest margins stop falling after a rate-cut cycle,number not given,After 2-3 quarters or when margins stop improving,Entry level not given,Quarterly NIM; repo rate; prices,yes,Margins to rise for 2-3 quarters,medium
Packet_2026-12-11_01,lSHxPDn5QMI,Sushant Bhansali Stock Picks | बाजार में निवेशकों के लिए बड़ा मौका?| Anuj Singhal | Big Market Voice,Consolidated-industry theme,investing,Telecom,Multi-year,Prefer industries reduced to about 2-3 strong players with pricing power,number not given,number not given,Valuation limit not given,Market share; ARPU; return on capital,partly,Positive on telecom for 2-3 years,medium
Packet_2026-12-11_01,lSHxPDn5QMI,Sushant Bhansali Stock Picks | बाजार में निवेशकों के लिए बड़ा मौका?| Anuj Singhal | Big Market Voice,Exports and import substitution,investing,Indian manufacturers,Multi-year,Select companies gaining export share or replacing imports,number not given,number not given,"[ANALYST SUGGESTION, not from video] export sales growth > 15% for 3 years",Export revenue; customs data,partly,"India has under 2% share, so there is room",low
Packet_2026-12-11_01,urf0KbYU4mI,AI Bubble Will Burst! Aswath Damodaran Explains What Could Trigger The Next Market Correction,Gold as a small hedge,investing,Multi-asset portfolio,Long term,"With about 80% in financial assets, place part of the remaining 20% in gold",not applicable,Rebalance; frequency number not given,"Exact gold share: number not given. [ANALYST SUGGESTION, not from video] test 0%, 5%, 10%, 15% with yearly rebalancing","Equity, bond and gold total returns; CPI",yes,"Poor long-term return, useful short-term hedge",medium
Packet_2026-12-11_01,urf0KbYU4mI,AI Bubble Will Burst! Aswath Damodaran Explains What Could Trigger The Next Market Correction,"Index core, gradual active",investing,Equity portfolio,Long term,Start with index funds; direct new savings (5-10% of income) step by step to chosen investments,not applicable,not applicable,Pace not given,Fund returns,partly,Passive is accessible and better for most,medium
Packet_2026-12-11_01,urf0KbYU4mI,AI Bubble Will Burst! Aswath Damodaran Explains What Could Trigger The Next Market Correction,IPO is a trade,investing,IPOs,Listing to 1 year,Do not buy IPOs as long-term value investments,not applicable,Sell on listing/mood if traded; exact exit not given,"[ANALYST SUGGESTION, not from video] compare listing-day exit with 6 and 12-month holding vs index",IPO prices; index,yes,IPOs are priced on mood,medium
Packet_2026-12-11_01,urf0KbYU4mI,AI Bubble Will Burst! Aswath Damodaran Explains What Could Trigger The Next Market Correction,AI capex reaction signal,macro,US large-cap technology,Quarterly,Reduce AI exposure when markets repeatedly punish higher capex guidance,number not given,number not given,"Single example: -4% on the call. [ANALYST SUGGESTION, not from video] average 1-day reaction to capex increases across big tech",Earnings dates; capex guidance; prices,partly,Could be an early sign that the bubble is under strain,medium
Packet_2026-12-11_01,urf0KbYU4mI,AI Bubble Will Burst! Aswath Damodaran Explains What Could Trigger The Next Market Correction,Avoid extrapolating growth and margins,investing,Stock valuation,10-year forecast,Do not use the past 10-year growth and margin as the default for the next 10,not applicable,not applicable,"[ANALYST SUGGESTION, not from video] fade growth towards nominal GDP",Financial statements,partly,A common error in valuation,medium
Packet_2026-12-11_01,zsfD9ho0noo,Gold & Silver to EXPLODE When This Happens — Frank Holmes Warning,Two-standard-deviation oversold rebound,swing,"Gold, gold miners, sector indices",Period not given,Buy when price or return is two standard deviations below its mean,number not given,Typical rebound up to 18%,"Look-back period missing. [ANALYST SUGGESTION, not from video] 20-day and 60-day rolling z-score <= -2; hold 20/60 days; compare with all days",Daily prices,partly,98% probability of a big rally,low
Packet_2026-12-11_01,zsfD9ho0noo,Gold & Silver to EXPLODE When This Happens — Frank Holmes Warning,50-day MA second buying wave,swing,"Gold, gold miners, sector indices",1 day,"Add when price, after an oversold low, closes above the 50-day MA",Implied: below the 50-day MA,number not given,Use after the previous rule,Daily prices,yes,Another group of buyers enters,medium
Packet_2026-12-11_01,zsfD9ho0noo,Gold & Silver to EXPLODE When This Happens — Frank Holmes Warning,Airlines in Q4,positional,US airline stocks / ETF,October to December,Buy at the end of September,number not given,Sell at the end of December,Compare with the index in the same quarter,Daily or monthly prices,yes,Positive about 80% of fourth quarters,high
Packet_2026-12-11_01,zsfD9ho0noo,Gold & Silver to EXPLODE When This Happens — Frank Holmes Warning,Gold miner fundamental screen,investing,Gold mining stocks,Quarterly,"Rank by growth in revenue per share, operating cash flow and free cash flow per share",number not given,"Rebalance quarterly [ANALYST SUGGESTION, not from video]",Weights and cut-offs: number not given,Company financials; share count,partly,Basis of his smart-beta approach,medium
Packet_2026-12-11_01,zsfD9ho0noo,Gold & Silver to EXPLODE When This Happens — Frank Holmes Warning,Gold yearly base rate,investing,Gold,1 year,Hold gold for calendar years,not applicable,Year-end,"Base rate, not a timing signal",Gold yearly returns since 2000,yes,Positive about 80% of years this century,high
```

ALL VIDEOS DONE: 15


# Packet_2026-12-11_02 - Answer

Reading notes: "number not given" = the source has no value. Text marked [ANALYST SUGGESTION] is mine, added to make a rule testable, and is NOT from the source. Corrections to the earlier AI notes are stated openly. All performance figures and targets are the speakers' or authors' claims, not checked facts or recommendations. Articles have no YouTube ID, so their web address is used instead.

### Video 1: ✨ Extreme Silver Revaluation! They Are Using Price To Misdirect Everyone | Andy Schectman Silver | Smart Silver Trends | 57B37iWsnOs
Useful: NO - opinion only. Its two 'facts' (gold/silver ratio above 90, copper +15% in 3 months) are identical to those in video 5, where they are labelled as examples, so they are probably template text and not from this video.

### Video 2: RSI 2 Strategy Backtested on the S&P 500: 70% Win Rate (Honest Results) | Forex Take Profit | AHOFbru9L4w
Useful: YES

**A. Key points**

1. RSI(2) pullback system on SPY, January 2000 to November 2026.
2. Trend filter: daily close above the 200-day SMA.
3. Entry: RSI(2) closes below 10; buy at the next day's open.
4. Exit: daily close above the 5-day SMA; sell at the next day's open. No stop-loss.
5. Sizing: one trade at a time, whole account, no leverage; cost 0.05% per side.
6. Claimed result: 204 trades, 70.1% winners, profit factor 1.83, maximum drawdown 15%.
7. Cost sensitivity: total return +96.1% at 0.05% cost, only +59.9% at 0.10%.

**B. Rules**

**Rule 2.1: RSI(2) pullback, next-open execution**

- Type: swing
- Market: SPY / S&P 500
- Timeframe: 1 day
- Entry: Close > 200 SMA and RSI(2) < 10; buy next open
- Stop: None (number not given)
- Exit: Close > 5 SMA; sell next open
- Conditions: 100% of account, one trade at a time, 0.05% cost per side
- Data needed: Daily OHLC from 1999 (200-day warm-up)
- Testable: yes
- Claim: 204 trades; 70.1% wins; PF 1.83; max DD 15%; +96.1% total return
- Clarity: high

**Rule 2.2: Cost-sensitivity check**

- Type: other
- Market: Any short-term system
- Timeframe: Any
- Entry: Re-run the backtest with double the assumed cost
- Stop: not applicable
- Exit: not applicable
- Conditions: Doubling cost from 0.05% to 0.10% per side cut return from 96.1% to 59.9%
- Data needed: Trade list
- Testable: yes
- Claim: A small edge is very sensitive to cost
- Clarity: high

**C. Forecasts to track**

- None.

**D. Comment**

- Best-documented RSI(2) version here: exact rules, costs and trade count.
- Weakness: +96.1% over almost 27 years is only about 2.5% a year. Compare with buy-and-hold and add interest on idle cash.
- Same RSI(2) family as videos 2, 9, 10, 32, 34, 35 and 41: run one test grid, not seven separate tests.

### Video 3: One Up On Wall Street by Peter Lynch | Book Summary & Investing Lessons | Financial Freedom | Atw28vp3joI
Useful: PARTLY

**A. Key points**

1. Peter Lynch's fund is credited with about 29% average yearly return.
2. Stalwarts: medium to large established companies growing earnings about 10-12% a year.
3. Fast growers: companies growing about 20-25% a year or more.
4. Compare the current valuation with its own normal level: is it unusually high or low?
5. Two-minute test: if you cannot explain in simple words what the company does and why you own it, do not own it.
6. Small investors are free of fund rules such as forced diversification and benchmark hugging.

**B. Rules**

**Rule 3.1: Lynch growth buckets**

- Type: investing
- Market: Stocks
- Timeframe: Yearly
- Entry: Classify by earnings growth: stalwart 10-12%, fast grower 20-25% or more
- Stop: number not given
- Exit: number not given
- Conditions: Compare P/E with the stock's own history (cut-off number not given). [ANALYST SUGGESTION, not from video] P/E below its 5-year median
- Data needed: 5+ years EPS and P/E
- Testable: partly
- Claim: Lynch earned about 29% a year
- Clarity: medium

**Rule 3.2: Two-minute explanation test**

- Type: investing
- Market: Stocks
- Timeframe: Before purchase
- Entry: Buy only if the business and reason can be explained in 2 minutes
- Stop: not applicable
- Exit: Sell when the stated reason is no longer true (my reading, not in the clip)
- Conditions: Qualitative checklist
- Data needed: Written investment note
- Testable: no
- Claim: Filters out stocks you do not understand
- Clarity: high

**C. Forecasts to track**

- None.

**D. Comment**

- Useful as a classification step before valuation; video 38 adds PEG and debt checks.
- Weakness: book summary with few numbers. Lynch's 1977-1990 fund return cannot be credited to these two filters.

### Video 4: How to Build a Permanent Portfolio: The Ivy Method | The Global OCI Investor | GaYwU_dcBP4
Useful: YES

**A. Key points**

1. Ivy portfolio: 20% each in domestic shares, international shares, intermediate bonds, REITs and commodities.
2. Commodities named: gold, silver, lithium, oil.
3. At each month-end compare every asset with its own 10-month SMA. Above = hold; below = sell that 20% and stay in cash.
4. Buy back only when the month-end price is above the 10-month SMA again.
5. Once a year, rebalance back to 20% each.

**B. Rules**

**Rule 4.1: Ivy 5-asset 10-month SMA timing**

- Type: positional
- Market: Domestic and foreign equity, bonds, REITs, commodities (ETFs)
- Timeframe: Monthly
- Entry: Hold or buy an asset when its month-end price is above its 10-month SMA
- Stop: Exit signal acts as the stop
- Exit: Move that 20% to cash when the month-end price is below its 10-month SMA
- Conditions: Check only at month-end; rebalance yearly to 20% each
- Data needed: Monthly total returns; cash rate
- Testable: yes
- Claim: number not given
- Clarity: high

**Rule 4.2: Equal 20% portfolio without timing (baseline)**

- Type: investing
- Market: Same five assets
- Timeframe: Yearly
- Entry: Buy 20% of each
- Stop: None
- Exit: Yearly rebalance: trim winners, add to laggards
- Conditions: Use as the comparison for the timing rule
- Data needed: Monthly total returns
- Testable: yes
- Claim: Balanced growth, income and inflation protection
- Clarity: high

**C. Forecasts to track**

- None.

**D. Comment**

- New/useful: simple, rule-based, one check a month. Main benefit to test is lower drawdown, not higher return.
- India adaptation to test: Nifty 500, an international fund, gilt/target-maturity fund, REITs, gold. Indian REIT history is short.
- Weakness: whipsaws in sideways markets, plus tax on each exit. The notes give no performance data. Title says 'Permanent Portfolio', which is a different four-asset design.

### Video 5: The Man Who Found Titan For The Big Bull | Ft. Utpal Sheth #2 | Konversation with Kushal | KpN7-yJzRWU
Useful: NO - personal stories. The only numbers are marked 'example' (udaharan) in the notes and match video 1, so they are probably template text, not video content.

### Video 6: 5 Best Swing Trading Strategies 2026 (Backtests And Rules) | Quantified Strategies | KuXV0LRfJx8
Useful: YES

**A. Key points**

1. Five daily mean-reversion setups with the same exit: sell at the close when today's close is above yesterday's high. Assumed cost 0.03% per trade.
2. 1. SPY closes below a band (10-day high minus the 25-day average daily range) AND IBS < 0.3.
3. 2. Turnaround Tuesday: buy Monday's close if it is the second lower close in a row.
4. 3. SPY closes below the lowest low of the previous 5 days.
5. 4. Today's range is smaller than each of the previous 6 days AND 5-day ADX > 40.
6. 5. Today's high is above the previous 10-day high AND IBS < 0.15 (new high, but a weak close).
7. The notes contain no win rates or returns.

**B. Rules**

**Rule 6.1: Lower band + IBS**

- Type: swing
- Market: SPY / S&P 500
- Timeframe: 1 day
- Entry: Close < (10-day high - 25-day average of high-low) and IBS < 0.3; buy at close
- Stop: None (number not given)
- Exit: Sell at the close when today's close > yesterday's high
- Conditions: IBS = (close - low) / (high - low). No trend filter or stop is given; 0.03% slippage and commission per trade. A multiplier on the average range seems to be missing (I know this setup with 2.5x): test 1x and 2.5x
- Data needed: Daily OHLC
- Testable: yes
- Claim: number not given
- Clarity: medium

**Rule 6.2: Turnaround Tuesday**

- Type: swing
- Market: SPY / S&P 500
- Timeframe: 1 day
- Entry: Monday close lower than Friday, and Friday lower than Thursday; buy Monday's close
- Stop: None (number not given)
- Exit: Sell at the close when today's close > yesterday's high
- Conditions: No stop; 0.03% cost
- Data needed: Daily OHLC
- Testable: yes
- Claim: number not given
- Clarity: high

**Rule 6.3: 5-day low close**

- Type: swing
- Market: SPY / S&P 500
- Timeframe: 1 day
- Entry: Close < lowest low of the previous 5 days; buy at close
- Stop: None (number not given)
- Exit: Sell at the close when today's close > yesterday's high
- Conditions: No stop; 0.03% cost
- Data needed: Daily OHLC
- Testable: yes
- Claim: number not given
- Clarity: high

**Rule 6.4: Narrow range 7 + ADX**

- Type: swing
- Market: SPY (assumed; not stated for this setup)
- Timeframe: 1 day
- Entry: Range smaller than each of the last 6 days and ADX(5) > 40; buy at close
- Stop: None (number not given)
- Exit: Sell at the close when today's close > yesterday's high
- Conditions: ADX shows strength, not direction; test up and down trends separately
- Data needed: Daily OHLC
- Testable: yes
- Claim: number not given
- Clarity: medium

**Rule 6.5: New high with weak close**

- Type: swing
- Market: SPY (assumed; not stated for this setup)
- Timeframe: 1 day
- Entry: High > previous 10-day high and IBS < 0.15; buy at close
- Stop: None (number not given)
- Exit: Sell at the close when today's close > yesterday's high
- Conditions: IBS = (close - low) / (high - low). No trend filter or stop is given; 0.03% slippage and commission per trade
- Data needed: Daily OHLC
- Testable: yes
- Claim: number not given
- Clarity: high

**C. Forecasts to track**

- None.

**D. Comment**

- New/useful: five exact rules needing only daily OHLC; quick to test on Nifty as well.
- Weakness: no stop, so one crash can erase many small wins. Close-based signals need execution in the last minutes.
- The common exit itself creates a high win rate (see video 34). Compare every setup with random entries using the same exit.

### Video 7: The 4 backtesting techniques behind WINNING strategies. | Unbiased Trading | W722Ca8tS7g
Useful: YES

**A. Key points**

1. Parameter sensitivity: nudge settings (MA 20 to 22, RSI length by 1-2). A real edge changes smoothly; a single perfect value suggests overfitting.
2. Walk-forward: optimise on a training window, test on the next unseen window, then roll forward. The rule note uses 1 year training and 0.5 year testing as an example.
3. Stress test: crashes such as 2008 and 2020, double commissions, higher slippage and 1-5 days of execution delay. Slippage levels differ in the notes: 0.01% up to 1% or even 10%, and "triple".
4. Monte Carlo: shuffle the trade order thousands of times to see the range of possible drawdowns, then check if the position size survives.

**B. Rules**

**Rule 7.1: Parameter sensitivity test**

- Type: other
- Market: Any strategy
- Timeframe: Any
- Entry: not applicable
- Stop: not applicable
- Exit: Reject if results collapse with small changes
- Conditions: Change lengths by 1-2 units or about 10%. [ANALYST SUGGESTION, not from video] require at least 70% of neighbouring settings to stay profitable
- Data needed: Strategy code and price data
- Testable: yes
- Claim: Finds overfitting
- Clarity: high

**Rule 7.2: Walk-forward test**

- Type: other
- Market: Any strategy
- Timeframe: Rolling, e.g. 1 year train / 0.5 year test
- Entry: not applicable
- Stop: not applicable
- Exit: Reject if unseen periods fail
- Conditions: Window lengths are examples; slow systems need longer ones
- Data needed: Long price history
- Testable: yes
- Claim: Separates edge from curve fitting
- Clarity: high

**Rule 7.3: Friction and delay stress test**

- Type: other
- Market: Any strategy
- Timeframe: Any
- Entry: not applicable
- Stop: not applicable
- Exit: Reject if profit disappears under reasonable friction
- Conditions: 2x commission, 3x slippage, 1-5 day delay. A 1-5 day delay is unfair to 1-3 day systems: use 1 bar
- Data needed: Trade list; prices
- Testable: yes
- Claim: Shows practical robustness
- Clarity: high

**Rule 7.4: Monte Carlo drawdown**

- Type: other
- Market: Any strategy
- Timeframe: Any
- Entry: not applicable
- Stop: not applicable
- Exit: Cut size if the bad-case drawdown is too large
- Conditions: Thousands of reshuffles. [ANALYST SUGGESTION, not from video] size for the 95th-percentile drawdown
- Data needed: Trade returns
- Testable: yes
- Claim: Reveals realistic worst drawdown
- Clarity: high

**C. Forecasts to track**

- None.

**D. Comment**

- Most useful methods video in this packet: apply it to every rule you test.
- Weakness: shuffling trades assumes they are independent, so it understates losing streaks that cluster in crashes. Shuffle blocks of trades as well.

### Video 8: FULL: Raamdeo Agrawal's Stock Market Prediction, His View On LTCG & Why He Remains A Perma Bull | NDTV Profit | WThioYYuNPM
Useful: NO - the notes contain only a general remark on long-term investing; no rule, number or forecast was captured although the title promises a prediction.

### Video 9: Boost Your Trading Success with 2 Period RSI Strategy By Larry Connors | Rayna Insights | WUn3uV6v6UI
Useful: YES

**A. Key points**

1. Three indicators: 200 SMA (trend), RSI(2) (stretch), 5 SMA (trigger and exit).
2. Long: price above 200 SMA, RSI(2) < 10 and price below 5 SMA; enter at that candle's close; exit when price crosses above 5 SMA.
3. Short: price below 200 SMA, RSI(2) > 90 and price above 5 SMA; enter at the close; exit when price crosses below 5 SMA.
4. Here it is applied to 5-minute charts of volatile large caps or small caps. No stop or target.

**B. Rules**

**Rule 9.1: RSI(2) intraday long**

- Type: intraday
- Market: Volatile large-cap and small-cap stocks
- Timeframe: 5-min
- Entry: Price > 200 SMA, RSI(2) < 10, price < 5 SMA; buy at candle close
- Stop: None
- Exit: Price crosses above 5 SMA
- Conditions: [ANALYST SUGGESTION, not from video] exit all by 15:15; add a 2x ATR stop as a variant
- Data needed: 5-min OHLC; spread
- Testable: yes
- Claim: number not given
- Clarity: high

**Rule 9.2: RSI(2) intraday short**

- Type: intraday
- Market: Volatile large-cap and small-cap stocks
- Timeframe: 5-min
- Entry: Price < 200 SMA, RSI(2) > 90, price > 5 SMA; sell at candle close
- Stop: None
- Exit: Price crosses below 5 SMA
- Conditions: Mirror of the long rule
- Data needed: 5-min OHLC; spread
- Testable: yes
- Claim: number not given
- Clarity: high

**C. Forecasts to track**

- None.

**D. Comment**

- Different from the other RSI(2) videos: 5-min chart and a short side.
- Weakness: the known results are for DAILY index data and do not carry over to 5-min stocks. Average gain is tiny, so costs may take it all.
- Same RSI(2) family as videos 2, 9, 10, 32, 34, 35 and 41: run one test grid, not seven separate tests.

### Video 10: RSI2 Mean Reversion Strategy | Jonee de Leon | Y2EyofO7V1E
Useful: YES

**A. Key points**

1. RSI(2) variant for trending markets: Germany 40, Nasdaq, S&P, gold, silver, oil. Long trades only when price is above the 200 EMA.
2. Entry: most of the candle body closes below the 10 EMA and RSI(2) is below 15. Enter at the next open, or 15 minutes before that candle's close.
3. Stop: 5% from entry.
4. When price reaches the recent swing high, move the stop to break-even and trail using later swing highs.
5. After that, exit when price closes below the 10 EMA.

**B. Rules**

**Rule 10.1: RSI(2) < 15 with 10 EMA and swing-high trail**

- Type: swing
- Market: DAX, Nasdaq, S&P 500, gold, silver, oil
- Timeframe: Daily (implied by the timing rule, not stated)
- Entry: Price > 200 EMA, more than half of the body below 10 EMA, RSI(2) < 15; buy next open
- Stop: 5% below entry; break-even after the prior swing high is reached
- Exit: After the swing high is reached, close below 10 EMA
- Conditions: Trade starts below the 10 EMA, so the EMA exit must be inactive until the swing high is reached. [ANALYST SUGGESTION, not from video] swing high = highest high of the last 10 bars; add a 20-bar time exit
- Data needed: Daily OHLC
- Testable: yes
- Claim: number not given
- Clarity: medium

**C. Forecasts to track**

- None.

**D. Comment**

- Useful difference: has a stop and lets winners run, unlike the standard 5 SMA exit.
- Weakness: if price never reaches the swing high, only the 5% stop closes the trade. 'Trail using swing highs' is unclear; swing lows are normal for a long.
- Same RSI(2) family as videos 2, 9, 10, 32, 34, 35 and 41: run one test grid, not seven separate tests.

### Video 11: How Mark Minervini Made +334.8% (and the Leverage Behind It) | ChampionSetups | _Y3eazPkHD0
Useful: YES

**A. Key points**

1. Trend template: price above 50, 150 and 200-day MAs; 50-day above both others; 150 above 200; 200-day rising for at least 1 month.
2. Price at least 30% above the 52-week low and within 25% of the 52-week high. Relative strength rank at least 70.
3. VCP base: each pullback is smaller than the last (example 25%, 12%, 5%) while volume dries up.
4. Buy when price passes the pivot, i.e. the top of the last tight contraction, ideally on above-average volume.
5. Stop just under the last contraction low, usually 5-7%. One note says to sell into strength at twice the risk.
6. Progressive exposure: begin with 5-10% positions; add only when recent trades are profitable; cut to 10%, 5% or 0% in losing periods.
7. The video says up to 4x account leverage was used in one stock during winning periods.

**B. Rules**

**Rule 11.1: Minervini trend template (1-month version)**

- Type: swing
- Market: Stocks
- Timeframe: 1 day
- Entry: Filter only: Price > 50, 150 and 200-day MA; 50 > 150 and 200; 150 > 200; 200-day rising at least 1 month; price >= 30% above 52-week low and within 25% of high; RS rank >= 70
- Stop: not applicable
- Exit: not applicable
- Conditions: Not a buy signal by itself. [ANALYST SUGGESTION, not from video] RS = percentile of 12-month return in Nifty 500
- Data needed: Daily adjusted OHLC; universe history
- Testable: yes
- Claim: number not given
- Clarity: high

**Rule 11.2: VCP pivot breakout**

- Type: swing
- Market: Stocks passing the template
- Timeframe: 1 day
- Entry: Buy above the top of the last contraction on above-average volume
- Stop: Just under the last contraction low (about 5-7%)
- Exit: Sell into strength at 2x risk
- Conditions: [ANALYST SUGGESTION, not from video] at least 2 contractions, each <= 60% of the previous; last <= 8%; volume >= 1.4x 50-day average
- Data needed: Daily OHLCV
- Testable: partly
- Claim: Headline return of 334.8% is for the trader, not this rule
- Clarity: medium

**Rule 11.3: Progressive exposure**

- Type: other
- Market: Any swing system
- Timeframe: Trade by trade
- Entry: Start at 5-10% per position; increase only after profitable trades
- Stop: not applicable
- Exit: Cut to 10%, 5% or 0% when trades lose
- Conditions: [ANALYST SUGGESTION, not from video] raise size when the last 5 trades are net positive, halve when negative; compare with fixed size
- Data needed: Trade list
- Testable: partly
- Claim: Keeps exposure small in bad periods
- Clarity: medium

**Rule 11.4: Leverage only in winning periods**

- Type: other
- Market: Single stocks
- Timeframe: Trade by trade
- Entry: Use margin (up to 4x claimed) only while trades are working
- Stop: Strict stop per trade
- Exit: Cut leverage at once when results weaken
- Conditions: Recorded for completeness, not recommended: see D
- Data needed: Trade list
- Testable: partly
- Claim: Part of a 334.8% year
- Clarity: low

**C. Forecasts to track**

- None.

**D. Comment**

- Useful: the template is exact and easy to scan. Videos 31 and 33 cover the same system with slightly different numbers.
- Risk: 4x leverage in one stock with a 5-7% stop loses 20-28% of the account per stop-out, and much more on a gap.
- VCP is judged by eye, so code it before testing. Contest results come from exceptional winners (survivorship).

### Video 12: Fed Decision और Nifty 26,000: FIIs फिर बेचेंगे या Market पलटेगा? #bulltrack | BullTrack | agd9E97IrFA
Useful: PARTLY

**A. Key points**

1. Nifty closed at 25,963 just before the Fed decision. 26,000 is the key level; earlier rallies above it met selling, and FIIs tend to sell there.
2. Upside: a close above 26,000, not just a touch, would be a better sign for further gains.
3. Downside: below 25,600 a meaningful correction may start; 25,200 is the next level.
4. The notes also say Nifty had gone above 26,000 "convincingly". This contradicts the 25,963 close and looks wrong.

**B. Rules**

**Rule 12.1: Nifty close above 26,000**

- Type: swing
- Market: Nifty 50
- Timeframe: 1 day
- Entry: Buy after a daily close above 26,000
- Stop: number not given
- Exit: number not given
- Conditions: [ANALYST SUGGESTION, not from video] stop on a close below 25,600
- Data needed: Daily OHLC
- Testable: partly
- Claim: Some more upside likely
- Clarity: medium

**Rule 12.2: Nifty breakdown below 25,600**

- Type: swing
- Market: Nifty 50
- Timeframe: 1 day
- Entry: Reduce longs or hedge below 25,600
- Stop: number not given
- Exit: Next level 25,200
- Conditions: Close or intraday not stated
- Data needed: Daily OHLC
- Testable: partly
- Claim: Meaningful correction possible
- Clarity: medium

**C. Forecasts to track**

- Nifty: above 26,000 = more upside; below 25,600, then 25,200 = correction. Set around the December 2026 Fed decision (same 25,963 close as video 21).

**D. Comment**

- Useful only as dated levels for a forecast log.
- Weakness: no stop, target or holding period. The FII claim can be tested with daily FII data around round numbers.

### Video 13: Reliance steals the show as stellar earnings propel Nifty past 23,400 | Zerodha Aftermarket Report (article) | https://aftermarketreport.zerodha.com/p/reliance-steals-the-show-as-stellar
Useful: NO - daily market recap with no entry or exit rule. Only level: Nifty 100-DMA at 23,692 as resistance, with the close at 23,440.80.

### Video 14: Fed’s hawkish outlook triggers sell-off; Nifty closes near 25,700 | Zerodha Aftermarket Report (article) | https://aftermarketreport.zerodha.com/p/feds-hawkish-outlook-triggers-sell
Useful: YES

**A. Key points**

1. Fed raised rates by 25 bps to 4.00-4.25% and signalled 2-3 more hikes in 2027. Nifty closed at its low, 25,719.45.
2. Sector leaders (IT, PSU Bank, Healthcare) beat Nifty 500 by over 1 point across both 20 and 60 sessions.
3. Options for the 15 December expiry price a move of about 320 points: 25,450 to 26,091. Highest put OI 25,000; highest call OI 26,000. PCR fell from 1.00 to 0.77.
4. Nifty futures roll cost 9.0% a year vs a usual 6.2%: longs are paying more than normal.
5. Delivery value was 11% below normal on the down day; 810 advances vs 1,586 declines.
6. FIIs bought Rs 4,986 crore and DIIs Rs 3,944 crore in cash.
7. November equity fund inflow fell 79% to Rs 6,929 crore; large-cap funds had Rs 3,521 crore outflow.

**B. Rules**

**Rule 14.1: Sector leadership, 20 and 60 sessions (1-point version)**

- Type: positional
- Market: NSE sector indices / ETFs
- Timeframe: 1 day
- Entry: Hold sectors beating Nifty 500 by at least 1 percentage point over BOTH 20 and 60 sessions
- Stop: number not given
- Exit: When the lead over either window falls to zero
- Conditions: [ANALYST SUGGESTION, not from video] weekly rebalance, equal weight, max 3 sectors
- Data needed: Daily sector and Nifty 500 total returns
- Testable: yes
- Claim: number not given
- Clarity: high

**Rule 14.2: Implied-range credit spread**

- Type: options
- Market: Nifty weekly options
- Timeframe: To weekly expiry
- Entry: Sell defined-risk spreads outside the expected range (here 25,450-26,091) and near the highest-OI strikes (25,000 put, 26,000 call)
- Stop: When Nifty crosses the sold strike
- Exit: Expiry, or on a breach
- Conditions: Corrected: the 26,000 call strike lies INSIDE the range, so selling it is not a safe boundary. Use spreads, not naked options
- Data needed: Option prices, OI, IV history
- Testable: yes
- Claim: number not given
- Clarity: medium

**Rule 14.3: High futures roll cost**

- Type: futures
- Market: Nifty futures
- Timeframe: 1 day
- Entry: Flag when annualised roll cost is well above normal (9.0% vs 6.2%)
- Stop: not applicable
- Exit: When it returns to normal or after expiry
- Conditions: Direction is NOT given: it shows crowded longs. [ANALYST SUGGESTION, not from video] test next 5/20-day returns by roll-cost decile
- Data needed: Near and next futures; spot; dividends
- Testable: yes
- Claim: Shows strong demand for leveraged longs
- Clarity: medium

**Rule 14.4: Low-delivery sell-off filter**

- Type: swing
- Market: Nifty / NSE cash
- Timeframe: 1 day
- Entry: On a down day with delivery value at least 11% below its 20-session median, avoid new aggressive shorts
- Stop: not applicable
- Exit: When delivery returns to normal
- Conditions: 11% is that day's value, not a tested cut-off
- Data needed: NSE delivery data
- Testable: yes
- Claim: Suggests no institutional panic
- Clarity: medium

**Rule 14.5: Rate-cycle allocation**

- Type: macro
- Market: Equities
- Timeframe: Months to years
- Entry: Be defensive while central banks raise rates; add risk when cuts begin
- Stop: not applicable
- Exit: When the policy direction changes
- Conditions: Allocation size: number not given. [ANALYST SUGGESTION, not from video] test Nifty returns by RBI and Fed cycle
- Data needed: Policy rates; index returns
- Testable: partly
- Claim: Higher rates hurt through competition from yields, borrowing cost and valuation
- Clarity: medium

**C. Forecasts to track**

- Nifty within 25,450-26,091 by 15 December 2026 expiry (option-implied, not a prediction).
- Fed: 2-3 more hikes in 2027.

**D. Comment**

- Best idea: two-window sector strength. Same sector rule appears in videos 14, 16 and 25 with different cut-offs (1, 10 and 7 points); the cut-offs look like that day's data, not researched values.
- Weakness: many 'rules' were built by the note-writing AI from one day's data, so their thresholds have no evidence.
- The roll-cost figure also contains interest and expected dividends; compare it with money-market rates, not only with its own average.

### Video 15: Auction of State Government Securities | RBI press releases (article) | https://www.rbi.org.in/scripts/BS_PressReleaseDisplay.aspx?prid=64131
Useful: NO - RBI notice: state government bond auction of Rs 31,960 crore on 8 December 2026, payment 9 December. No trading rule.

### Video 16: Nifty slips below 25,250 as profit booking kicks in amid shaky global cues | Zerodha Aftermarket Report (article) | https://aftermarketreport.zerodha.com/p/nifty-slips-below-25250-as-profit
Useful: YES

**A. Key points**

1. Nifty closed at 25,227.95 after opening at 25,323. Note error: this is about -0.38% from the open, not -0.2%.
2. 20-DMA at 24,095. Option-implied range for the 23 November expiry: 24,910-25,573. Highest put OI 24,000; highest call OI 26,000; PCR 1.07 to 0.94.
3. Divergence: Fear & Greed rose from 70 to 72 while 1,734 stocks fell and 642 rose (2.7:1). Stocks above the 50-DMA dropped 5.9 points to 51.9%.
4. FII net long in index futures cut to 32.5%.
5. PSU Banks lead over 20 and 60 sessions; IT trails Nifty 500 by 11.8 points over 20 sessions.
6. Unusual activity: INOX India +7.81% on 18x volume; Neogen Chemicals delivery 92% vs a usual 42%.
7. Policy: SEBI proposed linking margin trading (MTF) limits to free float; oil and gas production contracts may run for the field's economic life.

**B. Rules**

**Rule 16.1: Greed vs breadth divergence warning**

- Type: swing
- Market: Nifty
- Timeframe: 1 day
- Entry: Book part of index longs or hedge when Fear & Greed > 70, declines/advances > 2.5 and the share of Nifty 500 stocks above 50-DMA falls more than 5 points in a day
- Stop: Index falls decisively below its 20-DMA (note's wording)
- Exit: When breadth recovers; level number not given
- Conditions: Three conditions from one day; likely rare. Test each alone first
- Data needed: Fear & Greed history; advances/declines; 50-DMA breadth
- Testable: yes
- Claim: Narrowing rally may be near a pause
- Clarity: medium

**Rule 16.2: Sector rotation, 20 and 60 sessions (10-point avoid version)**

- Type: positional
- Market: NSE sector indices
- Timeframe: 1 day
- Entry: Own sectors leading over 20 and 60 sessions; avoid those trailing Nifty 500 by more than 10 points over 20 sessions
- Stop: number not given
- Exit: When 20-session relative return falls below zero
- Conditions: Shorting deep laggards can fail: short-term losers often rebound
- Data needed: Daily sector returns
- Testable: yes
- Claim: number not given
- Clarity: high

**Rule 16.3: Delivery and volume spike scan**

- Type: swing
- Market: NSE stocks
- Timeframe: 1 day
- Entry: Shortlist when volume is far above normal (18x example) or delivery share doubles (92% vs 42% example)
- Stop: number not given
- Exit: number not given
- Conditions: Not a rule in the notes; taken from the data points. [ANALYST SUGGESTION, not from video] volume > 10x or delivery > 2x its 20-day average, with price up
- Data needed: Bhavcopy with delivery
- Testable: yes
- Claim: number not given
- Clarity: low

**Rule 16.4: MTF cap risk**

- Type: investing
- Market: Exchanges and brokers
- Timeframe: Event
- Entry: Avoid or hedge new longs in brokers/exchanges after a proposal to cap margin funding
- Stop: number not given
- Exit: When final rules are clear
- Conditions: Event-based, few past cases
- Data needed: SEBI papers; stock prices
- Testable: no
- Claim: Lower leveraged volume could hurt revenue
- Clarity: medium

**Rule 16.5: Oil field contract extension**

- Type: investing
- Market: Upstream oil and gas (HOEC, Vedanta named)
- Timeframe: Multi-year
- Entry: Accumulate after official relaxation of contract extension rules
- Stop: number not given
- Exit: Policy reversal or reserve decline
- Conditions: Check how much value lies in fields near expiry
- Data needed: Policy notices; reserves
- Testable: no
- Claim: Longer field life adds value
- Clarity: medium

**C. Forecasts to track**

- Nifty within 24,910-25,573 by 23 November 2026 expiry (option-implied).

**D. Comment**

- Best idea: sentiment high while breadth falls sharply; build a history before trusting the cut-offs.
- Same sector rule appears in videos 14, 16 and 25 with different cut-offs (1, 10 and 7 points); the cut-offs look like that day's data, not researched values.
- The MTF and oil rules are news opinions written as rules; do not count them as strategies.

### Video 17: Don’t Mix What Should Be Separated: Why Combining Value and Momentum Signals Destroys Alpha | Quantpedia (article) | https://quantpedia.com/dont-mix-what-should-be-separated-why-combining-value-and-momentum-signals-destroys-alpha/
Useful: YES

**A. Key points**

1. Value and momentum long/short returns have a correlation of -0.349, so they diversify each other.
2. Alone: value 4.07% a year with 6.97% volatility; momentum only 0.61% with 11.47% volatility and -51.29% drawdown.
3. Method A, one combined score: 3.01% a year, 7.71% volatility, Sharpe 0.157, drawdown -26.61%.
4. Method B, separate portfolios (sleeves): 2.73% a year, 5.51% volatility, Sharpe 0.168, drawdown -17.48%.
5. At equal risk: B 2.73% vs A 2.21% a year; $100 becomes $207 vs $180.
6. Design: largest 1,000 US stocks, 100 long and 100 short per sleeve, dollar-neutral, monthly rebalance.
7. Risks: higher turnover and sudden momentum reversals.

**B. Rules**

**Rule 17.1: Separate value and momentum sleeves**

- Type: investing
- Market: Top 1,000 US stocks (test on Nifty 500)
- Timeframe: Monthly
- Entry: Build two independent books: top 100 long / bottom 100 short by value, and the same by momentum; combine at capital level
- Stop: None (number not given)
- Exit: Monthly rebalance; close names that leave the top/bottom 100
- Conditions: Sleeve weights not stated; 50/50 assumed. [ANALYST SUGGESTION, not from video] Indian long-only version: 25 value + 25 momentum stocks vs 50 by combined score
- Data needed: Fundamentals and prices without survivorship bias; costs
- Testable: yes
- Claim: 2.73% a year, DD -17.48%, vs 2.21% for combined at equal risk
- Clarity: high

**C. Forecasts to track**

- None.

**D. Comment**

- New/useful: portfolio construction rule, practical even for long-only investors.
- Weakness: the Sharpe gap (0.168 vs 0.157) is tiny, and both returns are poor; value alone earned more (4.07%). Costs and short fees may erase the gap.
- 'Destroys alpha' in the title is too strong: raw return of the combined score was higher; the gain from sleeves is lower risk.

### Video 18: India's market cap counts about ₹33 lakh Cr twice — 7% of the total | ValuePickr forum (article) | https://forum.valuepickr.com/t/indias-market-cap-counts-about-33-lakh-cr-twice-7-of-the-total/225854
Useful: PARTLY

**A. Key points**

1. India's headline market value counts listed subsidiaries twice when the parent is also listed: about Rs 33.3 lakh crore, or 7.1% (the figure includes Jio), across 2,434 mainboard companies.
2. A headline market-cap-to-GDP ratio of 130% is really about 121%.
3. Nifty and Sensex are not affected because they use free-float weights.
4. Unlisted or foreign parents cause no double count (TCS under Tata Sons is counted once).

**B. Rules**

**Rule 18.1: Adjusted market-cap-to-GDP**

- Type: macro
- Market: Indian equities
- Timeframe: Yearly / quarterly
- Entry: Multiply the headline ratio by about 0.93 before judging valuation
- Stop: not applicable
- Exit: not applicable
- Conditions: Compare with history only after adjusting past years too; the overlap changes over time
- Data needed: Market cap; GDP; parent holdings in listed subsidiaries
- Testable: yes
- Claim: 130% becomes about 121%
- Clarity: high

**C. Forecasts to track**

- None.

**D. Comment**

- Useful correction that few people apply. The arithmetic checks out: 130 x 0.929 = about 121.
- Weakness: it changes the level, not the timing. Applying 7% only to today would make the market look falsely cheap against its past.

### Video 19: Brace for impact | Zerodha Z-Connect (article) | https://zerodha.com/z-connect/general/brace-for-impact
Useful: PARTLY

**A. Key points**

1. Nifty about 14% below its January high; Nifty 500 about 12% below its September 2024 peak; over two years of sideways movement.
2. September inflation: wholesale 11.4%, retail 5.5%, food 7.7%.
3. Brent rose from about $71 to $138, then settled near $115. The rule note also gives a yearly average of $67 to $92 (+37%).
4. US 10-year yield 5.31% on 5 October, the highest since 2002.
5. Rupee moved from 83.6 to 95.2 per dollar (about 12% weaker), roughly 6% a year.
6. Since October 2024: foreign investors sold Rs 7.6 lakh crore; domestic investors bought Rs 16 lakh crore.
7. Foreign investors pay 20% short-term and 12.5% long-term capital gains tax, plus surcharge and cess.

**B. Rules**

**Rule 19.1: Crude shock caution**

- Type: macro
- Market: Indian equities, rupee, bonds
- Timeframe: Yearly average
- Entry: Turn cautious when average crude is about 37% higher than the previous year
- Stop: number not given
- Exit: number not given
- Conditions: 37% is one observation. [ANALYST SUGGESTION, not from video] test Nifty next 6/12-month return when 12-month average Brent rises > 30%
- Data needed: Brent; CPI; repo rate; Nifty
- Testable: partly
- Claim: Raises inflation and rate-hike risk
- Clarity: medium

**Rule 19.2: Rupee drag on dollar returns**

- Type: macro
- Market: Indian equities for foreign investors
- Timeframe: Yearly
- Entry: Subtract expected rupee fall (recently about 6% a year) and tax from expected return
- Stop: not applicable
- Exit: not applicable
- Conditions: My reading of the data points, not a stated rule
- Data needed: USD/INR; tax rates
- Testable: yes
- Claim: Rupee fell about 12% from the September 2024 peak
- Clarity: medium

**C. Forecasts to track**

- No dated forecast. Track Brent, US 10-year yield and USD/INR.

**D. Comment**

- Useful background on flows: domestic buying was about twice foreign selling.
- Weakness: no trigger or action. Later reports in this packet show Nifty near 26,000 and Brent near $92, so conditions have already changed.

### Video 20: RBI releases data on ECB / FCCB / RDB for October 2026 | RBI press releases (article) | https://www.rbi.org.in/scripts/BS_PressReleaseDisplay.aspx?prid=64139
Useful: NO - RBI release of October 2026 overseas borrowing data; the notes contain no figures and no rule.

### Video 21: Caution prevails ahead of Fed decision; Nifty closes near 25,950 | Zerodha Aftermarket Report (article) | https://aftermarketreport.zerodha.com/p/caution-prevails-ahead-of-fed-decision
Useful: YES

**A. Key points**

1. Nifty closed at 25,963.35 (range 25,840-26,025) before the Fed decision. Breadth 1,042 up and 1,361 down.
2. Option-implied range for 15 December: plus/minus 368 points, 25,624-26,360. Highest put OI 25,700; highest call OI 27,500. Futures roll 9.1% a year vs 6.2% normal.
3. November net equity fund inflow fell 79% to Rs 6,929 crore while SIPs stayed near Rs 32,000 crore. Heavy redemptions are hidden behind the SIP headline.
4. Swiggy Instamart left 10 smaller cities and reduced discounts; DMart rose over 2%.
5. Backtest checklist: costs and slippage, number of trades, consistency by month and year, drawdown vs profit, and unseen data.
6. PhonePe profit of Rs 201.2 crore is labelled Q2 FY26 (may be wrong; probably Q2 FY27).

**B. Rules**

**Rule 21.1: Net fund inflow vs SIP gap**

- Type: macro
- Market: Nifty, mid and small caps
- Timeframe: Monthly
- Entry: Reduce leverage when net equity fund inflow drops more than 70% in a month while SIPs stay stable
- Stop: number not given
- Exit: When net inflow recovers
- Conditions: One-month data is noisy. [ANALYST SUGGESTION, not from video] use 3-month average of net inflow / SIP and test next 3-month returns
- Data needed: AMFI monthly data
- Testable: yes
- Claim: The domestic buying cushion is thinner than SIP data suggests
- Clarity: medium

**Rule 21.2: Five-step backtest checklist**

- Type: other
- Market: Any strategy
- Timeframe: Before going live
- Entry: Trade only if the edge survives costs, enough trades, yearly consistency, drawdown review and unseen data
- Stop: not applicable
- Exit: Stop if live drawdown exceeds the backtest maximum
- Conditions: Video 25 uses 2x the maximum instead; minimum trade count number not given. [ANALYST SUGGESTION, not from video] at least 100 trades
- Data needed: Full trade list
- Testable: yes
- Claim: Protects against misleading points-profit claims
- Clarity: high

**Rule 21.3: Quick-commerce pullback helps DMart**

- Type: investing
- Market: Avenue Supermarts
- Timeframe: Quarters
- Entry: Accumulate when quick-commerce firms leave smaller cities, cut discounts and raise delivery thresholds
- Stop: number not given
- Exit: If aggressive expansion returns
- Conditions: Check DMart same-store growth first
- Data needed: Store counts; same-store sales
- Testable: no
- Claim: Stock rose over 2% on the news
- Clarity: medium

**C. Forecasts to track**

- Nifty within 25,624-26,360 by 15 December 2026 expiry (option-implied).

**D. Comment**

- Best idea: look at NET equity inflow, not the SIP headline.
- Weakness: the 70% cut-off is taken from a single 79% fall; the drop may also reflect lump-sum timing or new fund launches.
- The DMart idea rests on one event and a one-day move.

### Video 22: Nifty swings between gains and losses, but manages to hold above 25,000 | Zerodha Aftermarket Report (article) | https://aftermarketreport.zerodha.com/p/nifty-swings-between-gains-and-losses
Useful: PARTLY

**A. Key points**

1. Post-results option selling: sell a straddle or iron fly right after results and hold 0-5 trading days to gain from falling implied volatility.
2. Foreign buying of fully accessible (FAR) government bonds of about Rs 8,000 crore in a week supports the rupee and lowers 10-year yields.
3. China producer prices +5.7% year on year, mining +27.9%: strong commodity price momentum.
4. Weight-loss (GLP-1) drugs create long-term demand for peptide suppliers such as Divi's Labs.
5. No results of the option backtest are in the notes.

**B. Rules**

**Rule 22.1: Post-results volatility crush**

- Type: options
- Market: NSE F&O stocks
- Timeframe: 0-5 trading days
- Entry: After results, sell an iron fly (the source also mentions a naked straddle)
- Stop: number not given
- Exit: Same day up to 5 trading days
- Conditions: Most of the IV fall happens at the FIRST open after results, so entry time decides everything. [ANALYST SUGGESTION, not from video] test entry before results, at next open and at next close; iron fly only
- Data needed: Stock option prices around results; result timestamps
- Testable: yes
- Claim: number not given
- Clarity: medium

**Rule 22.2: FAR bond inflow signal**

- Type: macro
- Market: USD/INR, 10-year G-Sec
- Timeframe: Weekly
- Entry: After weekly FAR buying of about Rs 8,000 crore or more, favour a stronger rupee and lower yields
- Stop: number not given
- Exit: number not given
- Conditions: RBI intervention can cancel the currency effect
- Data needed: CCIL FAR holdings; USD/INR; yields
- Testable: yes
- Claim: Strong driver for rupee and bonds
- Clarity: medium

**Rule 22.3: China PPI acceleration**

- Type: macro
- Market: Metals and mining
- Timeframe: Monthly
- Entry: Favour metals and mining when China PPI growth exceeds about 5.5% and mining prices 25% (data: 5.7% and 27.9%)
- Stop: number not given
- Exit: number not given
- Conditions: PPI follows commodity prices, so it may be a late signal; test next-month returns
- Data needed: China PPI; metal index
- Testable: yes
- Claim: Signals strong industrial demand
- Clarity: medium

**Rule 22.4: GLP-1 peptide suppliers**

- Type: investing
- Market: API / contract manufacturers
- Timeframe: Multi-year
- Entry: Invest in makers with 20+ years of peptide experience after new capacity is announced
- Stop: number not given
- Exit: number not given
- Conditions: Valuation and client concentration not covered
- Data needed: Capex plans; order data
- Testable: no
- Claim: Long-term structural demand
- Clarity: low

**C. Forecasts to track**

- Themes only: stronger rupee and lower yields with FAR inflows; no date or level. Publication date is not in the file; confirm it before scoring.

**D. Comment**

- Best idea: the post-results IV crush; a real effect, but it must be measured with actual option prices.
- Danger: a naked straddle has unlimited loss, and stocks often keep moving after results. Use defined risk only.
- The macro thresholds are simply that week's numbers rounded by the note writer.

### Video 23: Indian Banks: Deposit Franchise and CASA | ValuePickr forum (article) | https://forum.valuepickr.com/t/indian-banks-deposit-franchise-and-casa/225687
Useful: YES

**A. Key points**

1. When RBI raised rates from 4.0% to 6.5% (2022-24), customers moved money from low-cost CASA to fixed deposits at all banks.
2. Older PSU and large private banks hold 37-50% CASA; newer, smaller and small-finance banks 19-30%.
3. High CASA + high margin: Kotak, ICICI, IDFC First. High CASA + low margin: SBI, Bank of India, Central Bank.
4. Low CASA + high margin: Jana, Equitas, ESAF (margins above 7% from riskier loans). Low CASA + low margin: CSB, DCB (below 3.7%), the weakest position.
5. Warning: deposits +26% while CASA grows only 4% means growth is funded by costly term and bulk deposits (Rs 3 crore and above).

**B. Rules**

**Rule 23.1: CASA-NIM bank screen**

- Type: investing
- Market: Indian listed banks
- Timeframe: Quarterly
- Entry: Prefer CASA > 37% with NIM > 4.2%; or small-finance banks with NIM > 7%; avoid CASA < 25% with NIM < 3.8%
- Stop: Deposit cost up more than 150 bps without matching loan yields
- Exit: CASA < 25%, NIM < 3.8% and deposit cost > 6%
- Conditions: Cut-offs come partly from the note writer (the post shows 3.7% for the weak group). Add bad-loan and credit-cost checks
- Data needed: Quarterly CASA, NIM, deposit cost, GNPA
- Testable: yes
- Claim: Cheap deposits give pricing power
- Clarity: high

**Rule 23.2: Deposit vs CASA growth gap**

- Type: investing
- Market: Indian listed banks
- Timeframe: Quarterly (year-on-year)
- Entry: Avoid or underweight when deposits grow > 20% but CASA < 5%, or the gap exceeds 15-20 points
- Stop: Reassess if deposit cost rises faster than loan yield for 2 quarters
- Exit: For an underweight: after NIM has already fallen more than 50 bps
- Conditions: High-yield loans such as gold loans can offset the effect
- Data needed: Quarterly deposits, CASA, NIM
- Testable: yes
- Claim: Leads to margin compression
- Clarity: high

**C. Forecasts to track**

- Banks with a large deposit-CASA gap should show lower NIM in later quarters (no date).

**D. Comment**

- New/useful: two numeric screens from public data; the growth-gap rule may warn before margins fall.
- Weakness: small-finance banks' high NIM pays for high credit losses. Screening by NIM alone would favour the riskiest lenders.
- Test on margin change first, then on stock returns: a good bank can still be an expensive stock.

### Video 24: SEBI reduces margin requirements for agricultural commodity derivatives | TradingQnA (article) | https://tradingqna.com/t/sebi-reduces-margin-requirements-for-agricultural-commodity-derivatives/199784
Useful: NO - regulatory news, no setup. Note for traders: lower agri-commodity derivative margins apply from 1 December 2026 for one year, so leverage available (and risk) is higher.

### Video 25: Bank Nifty scales fresh record highs; Nifty tests 25,500 before closing near 25,400 | Zerodha Aftermarket Report (article) | https://aftermarketreport.zerodha.com/p/bank-nifty-scales-fresh-record-highs
Useful: YES

**A. Key points**

1. Nifty moved between 25,277 and 25,500; resistance near 25,500; 200-DMA 23,991.
2. Uneven rally: 57.8% of Nifty 500 stocks are above their 50-DMA, but only 41.9% of NSE stocks are above their 200-DMA. Fear & Greed 70; 1,080 up and 1,295 down.
3. FII index futures long share 33.4%; retail/HNI 60% net long.
4. Kill-switch: stop a systematic strategy when live drawdown reaches 2x the worst backtest drawdown.
5. Barbell: keep most capital safe and spend a small regular budget on far-OTM Nifty puts.
6. Sector leaders over 20 and 60 sessions: PSU Banks, Financial Services, Banks. IT trails by 7.6% over 20 sessions.

**B. Rules**

**Rule 25.1: Strategy kill-switch at 2x drawdown**

- Type: other
- Market: Any systematic strategy
- Timeframe: Continuous
- Entry: not applicable
- Stop: Live drawdown = 2x the maximum backtest drawdown
- Exit: Stop the strategy and review it
- Conditions: 2x can be too late if the backtest drawdown is already large. [ANALYST SUGGESTION, not from video] halve size at 1.25x, stop at 1.5-2x
- Data needed: Live equity curve; backtest
- Testable: yes
- Claim: Detects a broken strategy
- Clarity: high

**Rule 25.2: Barbell tail hedge**

- Type: options
- Market: Nifty puts plus safe assets or core equity
- Timeframe: Monthly / quarterly roll
- Entry: Keep most capital in the core; regularly buy far-OTM Nifty puts
- Stop: Premium paid is the maximum loss
- Exit: Sell puts in a crash, otherwise let them expire
- Conditions: Budget, strike and expiry: number not given. [ANALYST SUGGESTION, not from video] 0.1-0.25% of portfolio monthly, 10-15% OTM
- Data needed: Long-dated Nifty option prices incl. 2008 and 2020
- Testable: yes
- Claim: Protects against a crash
- Clarity: medium

**Rule 25.3: Sector strength, 20 and 60 sessions (7-point avoid version)**

- Type: positional
- Market: NSE sector indices
- Timeframe: 1 day
- Entry: Buy sectors beating Nifty 500 over both 20 and 60 sessions; avoid those trailing by more than 7% over 20 sessions
- Stop: number not given
- Exit: When 20-session relative return turns negative
- Conditions: Shorting laggards is not recommended without a test
- Data needed: Daily sector returns
- Testable: yes
- Claim: number not given
- Clarity: high

**C. Forecasts to track**

- Nifty resistance near 25,500 (exceeded later according to other reports in this packet).

**D. Comment**

- Best idea: a written kill-switch BEFORE going live. Video 21 uses a stricter 1x limit; choose one in advance.
- Same sector rule appears in videos 14, 16 and 25 with different cut-offs (1, 10 and 7 points); the cut-offs look like that day's data, not researched values.
- Regular far-OTM put buying loses money in most years. Judge it on whole-portfolio return and drawdown, not on the puts alone.

### Video 26: Strong foreign inflows & softer crude prices fuel Nifty’s comeback above 25,800 | Zerodha Aftermarket Report (article) | https://aftermarketreport.zerodha.com/p/strong-foreign-inflows-and-softer
Useful: YES

**A. Key points**

1. Nifty +1.85% to 25,819.25 after a 309-point gap-up, but 1,445 stocks fell and 946 rose: a narrow, heavyweight-led rally.
2. The average Nifty 500 stock gained only 0.22%. The note says Nifty 50 rose 1.17%; that contradicts +1.85% and is probably the Nifty 500 index.
3. Low Volatility 30 gained 1.92% vs High Beta 50 only 0.24%: defensive buying.
4. 1 December expiry: plus/minus 440 points, 25,394-26,274; highest put OI 25,500, highest call OI 26,000. 20-DMA 24,679.
5. FIIs bought for the 17th straight session (Rs 4,479 crore); DIIs bought Rs 4,019 crore. Rupee 92.24; Brent about $92.

**B. Rules**

**Rule 26.1: Narrow-rally filter**

- Type: swing
- Market: Midcaps and small caps
- Timeframe: 1 day
- Entry: Do not add aggressive mid/small-cap longs when Nifty gains > 1.5%, decliners/advancers >= 1.5 and the average Nifty 500 stock gains <= 0.25%
- Stop: not applicable
- Exit: number not given
- Conditions: How long to wait: number not given. [ANALYST SUGGESTION, not from video] test next 5/10/20-day midcap returns
- Data needed: Advances/declines; constituent returns
- Testable: yes
- Claim: Rally driven by a few large stocks
- Clarity: high

**Rule 26.2: Low-volatility vs high-beta rotation**

- Type: positional
- Market: FMCG, pharma
- Timeframe: 1 day
- Entry: Favour FMCG and pharma when Low Volatility 30 beats High Beta 50 by more than 1.5 points on an index up day with elevated India VIX
- Stop: number not given
- Exit: number not given
- Conditions: 'Elevated' VIX not defined. One-day spread is noisy; test a 20-day spread too
- Data needed: NSE factor indices; India VIX
- Testable: partly
- Claim: Institutions are becoming defensive
- Clarity: medium

**Rule 26.3: Max-OI support and resistance**

- Type: options
- Market: Nifty weekly options
- Timeframe: To weekly expiry
- Entry: Go long near the highest put OI strike (25,500) or short near the highest call OI strike (26,000)
- Stop: Outside the implied range (25,394-26,274)
- Exit: Opposite OI strike or expiry
- Conditions: OI shifts during the day: use a fixed snapshot time
- Data needed: Strike-wise OI history; spot
- Testable: yes
- Claim: OI strikes act as floor and ceiling
- Clarity: medium

**C. Forecasts to track**

- Nifty within 25,394-26,274 by 1 December 2026 expiry (option-implied).

**D. Comment**

- Best idea: combine index gain with breadth; video 29 gives the opposite case (index down, breadth positive). Test both together.
- Weakness: thresholds fit one day exactly. Foreign inflow can also start with large caps and spread later, so a narrow day is not always bearish.
- Max-OI levels: writers can be trapped, and strong trends break them (see the hero-zero logic in Packet_2026-12-10_10, video 2).

### Video 27: Bhavcopy report analysis | TradingQnA (article) | https://tradingqna.com/t/bhavcopy-report-analysis/199786
Useful: YES

**A. Key points**

1. Bhavcopy and delivery data are published after the close, so test signals only from the NEXT session's open.
2. Adjust old prices and volumes for splits, bonuses and demergers. Keep raw and adjusted data separately.
3. Avoid survivorship bias: use the index members as they were on each past date.
4. Keep part of the data (e.g. the last 6 months) untouched and check it only once at the end.
5. Include brokerage, tax and slippage, and at least one rough market period.
6. ISINs and symbols change (example: Interarch after its Rs 10 to Rs 2 split on 30 November 2026). Give each company your own permanent ID with a mapping table and valid dates.
7. In combined data use NSE prices first and BSE as fallback. Follow exchange circulars for ISIN changes.
8. Large-cap indices are said to be close to random; patterns are more likely in mid/small caps and derivatives.

**B. Rules**

**Rule 27.1: No look-ahead with bhavcopy data**

- Type: other
- Market: NSE/BSE stocks
- Timeframe: 1 day
- Entry: Signal from day T data; earliest trade at the open of T+1
- Stop: not applicable
- Exit: not applicable
- Conditions: Applies to delivery, OI and breadth signals too
- Data needed: Bhavcopy; delivery files
- Testable: yes
- Claim: Prevents false backtest profit
- Clarity: high

**Rule 27.2: Point-in-time universe**

- Type: other
- Market: NSE/BSE stocks
- Timeframe: 1 day
- Entry: Use index or sector members as of each test date
- Stop: not applicable
- Exit: not applicable
- Conditions: Include delisted and merged companies
- Data needed: Historical index constituents
- Testable: yes
- Claim: Prevents survivorship bias
- Clarity: high

**Rule 27.3: Corporate-action adjustment and ID map**

- Type: other
- Market: NSE/BSE stocks
- Timeframe: 1 day
- Entry: Adjust price and volume on ex-dates; map id, symbol, ISIN, valid from, valid to
- Stop: not applicable
- Exit: not applicable
- Conditions: Keep the raw file unchanged
- Data needed: Corporate actions; ISIN circulars
- Testable: yes
- Claim: Prevents false price jumps
- Clarity: high

**Rule 27.4: Locked final test period**

- Type: other
- Market: Any strategy
- Timeframe: Last 6 months (example)
- Entry: Check the idea on untouched data only once
- Stop: not applicable
- Exit: Reject if it fails
- Conditions: Six months is short for slow systems; use 2-3 years if possible
- Data needed: Price history
- Testable: yes
- Claim: Prevents tuning to the test data
- Clarity: high

**C. Forecasts to track**

- None.

**D. Comment**

- Very useful: this is the correct data base for testing most Indian rules in these packets.
- Weakness: 'patterns in small caps' may be only illiquidity. Check that the traded value could really be filled.

### Video 28: Nifty holds firm despite global uncertainty; Fifth straight gain takes it past 23,950 | Zerodha Aftermarket Report (article) | https://aftermarketreport.zerodha.com/p/nifty-holds-firm-despite-global-uncertainty
Useful: NO - daily recap without a setup. Levels only: 200-DMA 24,004 as hurdle; implied range 23,605-24,257; close 23,960.60.

### Video 29: Defence stocks surge as heavyweights slide; Nifty falls 1.07% to close at 25,607 | Zerodha Aftermarket Report (article) | https://aftermarketreport.zerodha.com/p/defence-stocks-surge-as-heavyweights
Useful: YES

**A. Key points**

1. Nifty fell 1.07% to 25,607.20, yet 1,418 stocks rose and 973 fell; Smallcap 250 +0.53%, Microcap 250 +0.83%. The fall was limited to heavyweights.
2. Nifty is still above its 20, 50, 100 and 200-day averages; 20-DMA 24,973 (about 2.5% lower). Average daily move over 20 sessions is 0.98%.
3. Fear & Greed rose to 72; downside puts became unusually cheap; IV fell from 14.5% to 13.7%.
4. PCR fell from 1.09 to 0.74: call OI +50.3%, put OI +2.0%. Highest call OI 27,000; highest put OI 25,000.
5. FIIs bought cash for 19 sessions but sold index futures; long share 22.1% vs retail/HNI 69%.
6. BEML: +15% on 27x volume and a 52-week high after raising FY27 growth guidance from 25-30% to 35%; Q2 order inflow +130% to Rs 6,230 crore; order book Rs 21,400 crore.
7. Defence theme +3.33%; IT -1.88%.

**B. Rules**

**Rule 29.1: Index down, breadth up filter**

- Type: swing
- Market: Midcaps and small caps
- Timeframe: 1 day
- Entry: When Nifty falls > 1% but advances > declines and small/microcap indices close higher, hold or add to strong mid/small caps on pullbacks
- Stop: Stock swing low or 20/50-DMA (the source leaves the choice open)
- Exit: When declines exceed advances
- Conditions: [ANALYST SUGGESTION, not from video] test next 5/20-day Smallcap 250 return vs all days
- Data needed: Advances/declines; index data
- Testable: yes
- Claim: The fall is not market-wide panic
- Clarity: high

**Rule 29.2: Guidance upgrade + 52-week high breakout**

- Type: swing
- Market: NSE stocks
- Timeframe: 1 day
- Entry: Buy the 52-week high close when guidance is raised, order inflow grows > 100% and volume is very high (10-25x in one line, > 20x in another)
- Stop: Breakout candle low or previous close
- Exit: number not given
- Conditions: Volume cut-off is inconsistent. [ANALYST SUGGESTION, not from video] volume >= 5x, enter next open, exit on a close below the 20-DMA or after 60 days
- Data needed: Announcements; OHLCV; 52-week highs
- Testable: partly
- Claim: BEML +15% on 27x volume
- Clarity: medium

**Rule 29.3: Cheap put hedge**

- Type: options
- Market: Nifty OTM puts
- Timeframe: Days to weeks
- Entry: Buy OTM puts as portfolio insurance when Fear & Greed > 70, puts are unusually cheap and Nifty is well above its 20-DMA
- Stop: Premium paid
- Exit: When IV jumps or Nifty tests its 20-DMA
- Conditions: 'Cheap' not defined. [ANALYST SUGGESTION, not from video] IV or put skew in its lowest 20% of one year
- Data needed: Option IV and skew history; Fear & Greed
- Testable: partly
- Claim: Cheap puts show complacency
- Clarity: medium

**C. Forecasts to track**

- No dated forecast. Reference levels: 20-DMA 24,973; OI 25,000 put and 27,000 call. Publication date is not in the file; confirm it before scoring.

**D. Comment**

- Best idea: guidance upgrade + breakout + volume joins a real business change with price. Few signals, but worth testing.
- Weakness: a stock already up 15% has a wide stop and may gap; smaller-size entries or waiting for a pullback should be compared.
- The breadth filter and video 26's filter are two sides of one test.

### Video 30: IT stocks power Nifty past 25,900 amid late-session buying | Zerodha Aftermarket Report (article) | https://aftermarketreport.zerodha.com/p/it-stocks-power-nifty-past-25900
Useful: NO - daily recap. Its backtest checklist is already covered as a rule in video 21; implied range 25,702-26,059 for that Tuesday's expiry.

### Video 31: The Single Trading Pattern That Made Mark Minervini 33,500% Return | Trading Notes | bYzEZEhyTlU
Useful: YES

**A. Key points**

1. Same Minervini trend template, but the 200-day MA must rise for at least 4 months; price within 25% of the 52-week high; RS above 70, preferably 80-90.
2. VCP example: pullbacks of 20-25%, then 12-15%, then 4-5%, with volume drying up.
3. Entry: break of the pivot with volume 40-50% above average.
4. Stop: just below the final contraction low, usually 7-8% from the ENTRY. The rule note says 7-8% below the contraction low, which would be too wide and looks like an error.
5. Risk 1-2% of the account per trade. Shares = (account x risk %) / (entry - stop).
6. Raise the stop after a gain of 2-3 times the initial risk; final exit on a clear close below a major average such as the 200-day.
7. Fundamentals: earnings growth accelerating to 25% or more, rising sales growth and strong margins.

**B. Rules**

**Rule 31.1: Minervini trend template (4-month version)**

- Type: swing
- Market: Stocks
- Timeframe: 1 day
- Entry: Filter: price > 150 and 200 SMA; 150 > 200; 200 SMA rising >= 4 months; within 25% of 52-week high; RS > 70
- Stop: not applicable
- Exit: Trend breakdown
- Conditions: Test 1-month (video 11) vs 4-month slope
- Data needed: Daily adjusted OHLC
- Testable: yes
- Claim: number not given
- Clarity: high

**Rule 31.2: VCP breakout with 40-50% volume surge**

- Type: swing
- Market: Stocks passing the template
- Timeframe: 1 day
- Entry: Buy above the pivot when volume is 40-50% above average
- Stop: Just below the last contraction low, about 7-8% from entry
- Exit: Trail after 2-3R; final exit on a close below a major MA
- Conditions: Use the same coded VCP definition as video 11
- Data needed: Daily OHLCV
- Testable: partly
- Claim: Title return of 33,500% is for the trader, not this rule
- Clarity: medium

**Rule 31.3: Risk-based position size**

- Type: other
- Market: Any
- Timeframe: Any
- Entry: Shares = (equity x 1-2%) / (entry - stop)
- Stop: not applicable
- Exit: not applicable
- Conditions: Also cap the position value. [ANALYST SUGGESTION, not from video] max 20-25% per stock
- Data needed: Account value; entry; stop
- Testable: yes
- Claim: Limits loss per trade
- Clarity: high

**Rule 31.4: Three accelerating fundamentals**

- Type: investing
- Market: Stocks
- Timeframe: Quarterly
- Entry: Earnings growth >= 25% and accelerating, sales growth accelerating, margins improving
- Stop: not applicable
- Exit: When these deteriorate
- Conditions: [ANALYST SUGGESTION, not from video] latest quarter growth above the previous quarter's, and margin higher than a year ago
- Data needed: Quarterly results with publication dates
- Testable: yes
- Claim: Common in big winners
- Clarity: high

**C. Forecasts to track**

- None.

**D. Comment**

- Useful additions to video 11: exact volume surge and the size formula.
- Weakness: waiting for a close below the 200-day MA gives back a very large part of the gain; test a 50-day exit.
- Studying only past winners hides stocks that met the same criteria and failed.

### Video 32: Hacking Connors RSI 2 Strategy for More Profit | The Transparent Trader | by7epWo6dOE
Useful: YES

**A. Key points**

1. RSI(2) on the S&P 500, long only: buy when RSI(2) crosses below 10 and price is above the 200-period MA. Original exit: RSI above 70.
2. Changed exit (Larry Williams' bail-out): leave at the first close showing at least 30 ticks profit.
3. A fixed stop of 110 ticks slightly reduces performance but defines the risk. Without it, the equity curve made new highs.
4. If this is the E-mini contract (0.25-point tick), 30 ticks = 7.5 points and 110 ticks = 27.5 points. The instrument is not stated.

**B. Rules**

**Rule 32.1: RSI(2) with first-profit exit**

- Type: swing
- Market: S&P 500 (contract not stated)
- Timeframe: Timeframe not stated
- Entry: RSI(2) crosses below 10 and price > 200 MA; buy
- Stop: Optional 110 ticks
- Exit: First close with at least 30 ticks profit, or RSI(2) > 70
- Conditions: Fixed ticks mean different things at different index levels. [ANALYST SUGGESTION, not from video] use 0.15% profit and 0.5% stop, or ATR multiples
- Data needed: OHLC of the traded contract
- Testable: yes
- Claim: Higher profit than the original exit
- Clarity: medium

**Rule 32.2: RSI(2) with vs without a stop**

- Type: swing
- Market: S&P 500
- Timeframe: Timeframe not stated
- Entry: Same entry
- Stop: 110 ticks vs none
- Exit: Same exits
- Conditions: Compare worst trade and drawdown, not only profit
- Data needed: OHLC of the traded contract
- Testable: yes
- Claim: Stop lowers profit a little
- Clarity: medium

**C. Forecasts to track**

- None.

**D. Comment**

- Useful: isolates the effect of the exit and the stop.
- Weakness: tiny profit exit with a 110-tick stop risks 3.7 times the minimum gain, so it needs about 79% winners before costs if gains stay near the minimum.
- Same RSI(2) family as videos 2, 9, 10, 32, 34, 35 and 41: run one test grid, not seven separate tests.

### Video 33: How Mark Ritchie II Turned $100K Into $20 MILLION With SIMPLE VCP Setup (Minervini Traders) | Zero to Alpha | cgR_uOuU7lM
Useful: YES

**A. Key points**

1. Stage 2 filter: price above the 50, 150 and 200-day SMAs, averages stacked 50 > 150 > 200, and the 200-day rising.
2. Classic VCP: 2-6 pullbacks, each about half the previous (example 22%, 11%, 6%, 2.5-3%) with rising lows.
3. Last contraction: volume 40-50% below the 50-day average. Breakout: volume 1.4-1.5 times the 50-day average.
4. Micro VCP: in an uptrend, 3 days with the daily range halving (8.4%, 4.1%, 2.1%) and falling volume below average. A volume surge is not needed (1.09x was accepted).
5. Size: 20-25% of capital per stock with a 2.5-3.7% stop, i.e. about 0.5-0.9% account risk (claimed 0.69-0.74%).
6. Profit taking: one third at 2-2.5R (+8 to +20%), one third on a strong rally (+11 to +50%), the last third when overextended.
7. Overextended: 22-47% above the 50-day SMA, or 13% above the 21-day MA. Sell, or trail under the previous day's low.
8. Earnings: never hold an overweight position within 5 days before results.

**B. Rules**

**Rule 33.1: Micro VCP 3-day pullback**

- Type: swing
- Market: Stocks in a Stage 2 uptrend
- Timeframe: 1 day
- Entry: MAs stacked 10 > 21 > 50 > 150 > 200; 3 days of range about halving and volume falling below average; buy stop above the 3-day contraction pivot
- Stop: Below the last contraction day's low (about 3.5-3.7% or 1.2 ATR)
- Exit: 1/3 at 2R (about +8%), 1/3 at 3R (about +11%), 1/3 when price is > 22% above the 50 SMA
- Conditions: [ANALYST SUGGESTION, not from video] each day's range <= 65% of the day before; pivot = day-3 high; cancel after 3 days
- Data needed: Daily OHLCV
- Testable: yes
- Claim: number not given
- Clarity: high

**Rule 33.2: Classic VCP, numeric version**

- Type: swing
- Market: Stage 2 stocks
- Timeframe: 1 day
- Entry: 2-6 contractions, each about half the previous, higher lows; last-contraction volume 40-50% below the 50-day average; buy the breakout at 1.4-1.5x volume
- Stop: Below the final contraction low
- Exit: Staggered thirds as above
- Conditions: Best VCP definition among videos 11, 31 and 33
- Data needed: Daily OHLCV
- Testable: partly
- Claim: number not given
- Clarity: high

**Rule 33.3: Overextension exit**

- Type: swing
- Market: Momentum stocks
- Timeframe: 1 day
- Entry: Existing long only
- Stop: Trail under the previous day's low
- Exit: Sell the last part when price is >= 22% above the 50 SMA (swing), 40-47% (multi-week), or > 13% above the 21-day MA
- Conditions: Compare with a simple 21-day or 50-day MA exit
- Data needed: Daily OHLC
- Testable: yes
- Claim: Locks in gains near climax
- Clarity: high

**Rule 33.4: Pre-earnings size cut**

- Type: other
- Market: Swing positions
- Timeframe: 5 days before results
- Entry: not applicable
- Stop: Existing stop
- Exit: Cut an overweight position by 50% or more (the 50% is from the rule note)
- Conditions: Event risk: a stop does not protect against a gap
- Data needed: Result dates
- Testable: yes
- Claim: Avoids a large earnings gap
- Clarity: high

**Rule 33.5: 20-25% position with tight stop**

- Type: other
- Market: Swing stocks
- Timeframe: Per trade
- Entry: Allocate 20-25% of capital per stock
- Stop: 2.5-3.7% from entry at the pattern low
- Exit: As per target
- Conditions: Planned risk 0.5-0.93% of the account; a 10% gap would cost 2-2.5%
- Data needed: Trade list; gap history
- Testable: yes
- Claim: Keeps a stop-out under 1%
- Clarity: high

**C. Forecasts to track**

- None.

**D. Comment**

- New/useful: the most exact VCP rules of the three Minervini-style videos, and the micro VCP can be coded directly.
- Weakness: tight 2.5-3.7% stops are hit often by normal noise and by gaps. Indian small caps can also lock at circuit limits.
- The $100K to $20 million story is a survivor example and says nothing about average results.

### Video 34: I Tested Larry Connors' Famous RSI(2) Strategy on Nifty: The Win-Rate Trap | Proof Not Tips | ehZvbatB-wc
Useful: YES

**A. Key points**

1. Rules tested: index above 200-DMA, RSI(2) below 10, buy at the close; sell at the first close above the 5-DMA; no stop.
2. SPY 1993-2024: 76.6% winners, 0.63% average per trade, profit factor 2.98; better than 5,000 random-entry runs.
3. Nifty 2007-2024: 154 trades, 63.6% winners, only 0.26% average after costs. Rs 1 became Rs 1.46 vs Rs 5.18 for buy-and-hold, before tax.
4. Bank Nifty lost money: one trade lost 35.11% in 19 trading days in the 2020 crash.
5. 100 large Indian stocks (2021-24): the edge vanished once trades on the same day were grouped.
6. Win-rate trap: selling above the 5-DMA gives about 60% winners even with RANDOM entries.
7. With next-morning entry, the Nifty profit disappears if costs reach 0.18% per side.
8. The cost figures conflict: 0.5% per side for Nifty futures and 0.4% for SPY are far above the 0.18% break-even. They may be 0.05% and 0.04% (note may be wrong).

**B. Rules**

**Rule 34.1: RSI(2) on Nifty, close execution**

- Type: swing
- Market: Nifty 50 / Sensex
- Timeframe: 1 day
- Entry: Close > 200 DMA and RSI(2) < 10; buy at the close
- Stop: None
- Exit: First close > 5 DMA; sell at the close
- Conditions: Use futures costs and compare with buy-and-hold. [ANALYST SUGGESTION, not from video] add a 5% disaster stop as a variant
- Data needed: Daily OHLC; futures costs
- Testable: yes
- Claim: 154 trades; 63.6% wins; 0.26% per trade; Rs 1 to Rs 1.46 vs Rs 5.18 buy-and-hold
- Clarity: high

**Rule 34.2: Random-entry benchmark**

- Type: other
- Market: Any strategy
- Timeframe: Any
- Entry: Run thousands of random entries with the SAME exit and holding rules
- Stop: not applicable
- Exit: not applicable
- Conditions: Accept a setup only if it clearly beats the random results. [ANALYST SUGGESTION, not from video] beats the 95th percentile
- Data needed: Price data; code
- Testable: yes
- Claim: About 60% win rate comes from the 5 DMA exit alone
- Clarity: high

**Rule 34.3: Local-market retest**

- Type: other
- Market: Any foreign strategy used in India
- Timeframe: Any
- Entry: Trade only after testing on Indian data with local tax, costs and fills
- Stop: not applicable
- Exit: not applicable
- Conditions: Group trades opened on the same day: they are not independent
- Data needed: Indian price and cost data
- Testable: yes
- Claim: SPY edge shrank on Nifty and failed on Bank Nifty
- Clarity: high

**C. Forecasts to track**

- None.

**D. Comment**

- Most valuable video in this packet: it disproves a popular claim with local data and shows how to detect a false edge.
- Practical conclusion: do NOT trade plain RSI(2) on Bank Nifty or Indian stocks on the basis of its win rate.
- Fair note: the strategy is in cash most of the time, so also compare return per day invested, with interest on idle cash.

### Video 35: Does Larry Connors' RSI-2 Strategy Actually Work on SPY? | BacktestedHub | f-WJMtSPevs
Useful: PARTLY

**A. Key points**

1. RSI(2) on SPY, July 2016 to July 2026.
2. Buy when price is above the 200 DMA and RSI(2) is below 10, or below 5 for a stricter entry.
3. Exit when RSI(2) rises above 70 or price closes above a short-term MA (length: number not given).
4. The backtest results are missing from the notes.

**B. Rules**

**Rule 35.1: RSI(2) with RSI 70 exit**

- Type: swing
- Market: SPY / S&P 500
- Timeframe: 1 day
- Entry: Price > 200 DMA and RSI(2) < 10 (strict: < 5)
- Stop: None (number not given)
- Exit: RSI(2) > 70, or close above a short-term MA
- Conditions: Compare entry 5 vs 10 and exit RSI 70 vs 5 SMA
- Data needed: Daily OHLC
- Testable: yes
- Claim: number not given
- Clarity: high

**C. Forecasts to track**

- None.

**D. Comment**

- Only new element: entry 5 vs 10 and the RSI 70 exit. Add both to the common grid.
- Weakness: ten years from 2016 is mostly a bull market, and no results are recorded.
- Same RSI(2) family as videos 2, 9, 10, 32, 34, 35 and 41: run one test grid, not seven separate tests.

### Video 36: Traders Hotline | Portfolio Tips: बाजार में कहां लगाएं पैसा? देखिए Experts की राय! | Share Market | CNBC Awaaz. | kVRsbMSPZcA
Useful: PARTLY

**A. Key points**

1. Broadcast after the Ganesh Chaturthi holiday (probably 15 September 2026). Nifty slipped 225 points from its high to below 23,400; Nifty IT +4%, its biggest rise in 16 months.
2. Pawan Maheshwari on Nifty: support near the recent low of 23,226. Intraday long with a 120-point stop and 200-250 points target.
3. Named stock views with levels are listed in B.
4. A stock at about 1,000 times earnings (name garbled): sell on any rise.
5. Unnamed stock, down 40%: support broken, may fall to 300; positive only above 550-560. Another unnamed stock: weekly stop 102.
6. News: Tata Chemicals hit a 20% upper circuit and Tata Investment rose 11% on hopes of a Tata Sons listing.
7. SEBI consulted on using a blended VWAP for expiry-day settlement, market timing and limits on order cancellation.

**B. Rules**

**Rule 36.1: Nifty intraday long from support**

- Type: intraday
- Market: Nifty 50
- Timeframe: Same day
- Entry: Long near the level at broadcast (about 23,400); support 23,226
- Stop: 120 points
- Exit: 200-250 points, then trail
- Conditions: Depends on softer crude; reward:risk about 1.7-2.1
- Data needed: Intraday Nifty data
- Testable: yes
- Claim: Multiple supports below
- Clarity: medium

**Rule 36.2: Tata Motors PV hold**

- Type: positional
- Market: Indian stock (cash)
- Timeframe: Daily chart; holding period not given
- Entry: Existing holding (caller's average about 385)
- Stop: 290-295
- Exit: 390 in the first stage
- Conditions: Cyclical; may need long holding
- Data needed: Daily OHLC from the broadcast date
- Testable: yes
- Claim: Analyst view
- Clarity: high

**Rule 36.3: HAL exit and re-enter**

- Type: positional
- Market: Indian stock (cash)
- Timeframe: Daily chart; holding period not given
- Entry: Buy back near 4,300 (caller bought at 4,971)
- Stop: number not given
- Exit: 5,500 for long-term holders
- Conditions: Near its all-time high; garbled as 55500 / 555 in the transcript
- Data needed: Daily OHLC from the broadcast date
- Testable: yes
- Claim: Analyst view
- Clarity: medium

**Rule 36.4: Jio Financial hold**

- Type: positional
- Market: Indian stock (cash)
- Timeframe: Daily chart; holding period not given
- Entry: About 230; support zone 200-220
- Stop: 190 or 200 (both are said)
- Exit: 290-300
- Conditions: Broadcaster disclosed a group link
- Data needed: Daily OHLC from the broadcast date
- Testable: yes
- Claim: Rebounds from this zone each time
- Clarity: medium

**Rule 36.5: SBI hold**

- Type: positional
- Market: Indian stock (cash)
- Timeframe: Daily chart; holding period not given
- Entry: Existing holding
- Stop: 930
- Exit: 1,100
- Conditions: Below 930 the view turns negative
- Data needed: Daily OHLC from the broadcast date
- Testable: yes
- Claim: Analyst view
- Clarity: high

**Rule 36.6: PFC hold**

- Type: positional
- Market: Indian stock (cash)
- Timeframe: Daily chart; holding period not given
- Entry: About 348-350 (viewer bought at 390)
- Stop: 315 on a closing basis
- Exit: About 400 (past rebounds reached 400 and 500)
- Conditions: Support near 320
- Data needed: Daily OHLC from the broadcast date
- Testable: yes
- Claim: Rebounds from 320
- Clarity: medium

**Rule 36.7: Piramal Pharma trail**

- Type: positional
- Market: Indian stock (cash)
- Timeframe: Daily chart; holding period not given
- Entry: Existing holding
- Stop: 185-186, trailing
- Exit: 250
- Conditions: +50% in six months; bullish after consolidation
- Data needed: Daily OHLC from the broadcast date
- Testable: yes
- Claim: Analyst view
- Clarity: high

**C. Forecasts to track**

- Nifty +200-250 points intraday. Tata Motors PV 390, HAL 4,300 then 5,500, Jio Financial 290-300, SBI 1,100, Piramal Pharma 250 (no dates).
- Broadcast date probably 15 September 2026; confirm before scoring.

**D. Comment**

- Useful as a scorecard: each view has levels that can be checked now.
- Weakness: these are answers to people already holding losses, so 'hold' is the default and entry prices are old.
- A good checklist item: the PFC stop is on a closing basis, which differs from an intraday stop.

### Video 37: This Scalping Strategy Works Everyday (Stupid Simple And Proven) | Jesse Rogers | Casper Trading | mzFXoK2pbNE
Useful: YES

**A. Key points**

1. The notes first say there are no rules, then give a full setup. The setup is used here.
2. Mark the high and low of the first 5-min candle at 9:30 AM New York time.
3. On the 1-min chart wait for a candle BODY to close outside the range; a wick is not enough.
4. Enter when a fair value gap (FVG) forms with the break: a three-candle move where candles 1 and 3 do not overlap.
5. Target 2:1 reward to risk.
6. The note puts the stop ABOVE the candle that broke the high. For a long this is impossible; it must be below that candle.

**B. Rules**

**Rule 37.1: First 5-min range break with FVG**

- Type: intraday
- Market: US index futures/stocks (market not stated); test on Nifty with the 9:15-9:20 candle
- Timeframe: 5-min range, 1-min entry
- Entry: 1-min candle closes its body outside the first 5-min range and an FVG forms in the same direction; enter
- Stop: Corrected: below the breakout candle for a long, above it for a short
- Exit: 2R
- Conditions: Enter at once or on a return into the gap: not clear; test both. [ANALYST SUGGESTION, not from video] one trade a day, no entry after 60 minutes
- Data needed: 1-min OHLC; costs
- Testable: yes
- Claim: Title says it works every day
- Clarity: medium

**C. Forecasts to track**

- None.

**D. Comment**

- Useful: ORB plus an objective momentum condition (FVG), easy to code.
- Weakness: at 2:1 it needs over 33.3% winners before costs; 1-min stops are small, so costs and slippage weigh heavily.
- 'Works every day' is not credible. Compare with the plain ORB in Packet_2026-12-10_10, video 4.

### Video 38: One Up On Wall Street Book Summary | Peter Lynch | Stock Market Investment Strategies | Books Pulse | qweodzxWSc8
Useful: PARTLY

**A. Key points**

1. Peter Lynch summary: begin with products you know, but check the accounts before buying.
2. Look for steady growth in both revenue and profit, stable margins, healthy cash flow and low debt.
3. Rising revenue without rising profit is a warning. Fast growth with heavy debt or weak cash flow is risky.
4. PEG ratio (P/E divided by growth) below 1 may mean the stock is undervalued.
5. Slow growers pay better dividends; stalwarts grow faster than slow growers; fast growers have high risk and high potential.
6. Avoid stocks based only on a temporary trend, and avoid owning too many stocks (number not given).

**B. Rules**

**Rule 38.1: PEG below 1 with low debt**

- Type: investing
- Market: Stocks
- Timeframe: Yearly / quarterly
- Entry: PEG < 1, revenue and profit both growing steadily, low debt-to-equity
- Stop: number not given
- Exit: number not given
- Conditions: Debt and growth cut-offs: number not given. [ANALYST SUGGESTION, not from video] 3-year growth 15-30%, D/E < 0.5, positive operating cash flow, yearly rebalance
- Data needed: P/E; 3-5 year EPS and sales growth; D/E
- Testable: yes
- Claim: PEG under 1 may signal undervaluation
- Clarity: medium

**Rule 38.2: Revenue up, profit not up**

- Type: investing
- Market: Stocks
- Timeframe: Yearly
- Entry: Avoid when revenue grows but profit does not
- Stop: not applicable
- Exit: Review holdings showing this
- Conditions: [ANALYST SUGGESTION, not from video] 2 years of sales growth > 10% with flat or lower profit
- Data needed: Annual results
- Testable: yes
- Claim: Sign of a business problem
- Clarity: medium

**C. Forecasts to track**

- None.

**D. Comment**

- Useful: PEG + debt + cash flow makes a simple screen and completes video 3.
- Weakness: PEG is unreliable for cyclicals and when growth comes from a low base. Use normalised growth.

### Video 39: BEST MACD Trading Strategy [86% Win Rate] | TradingLab | rf_EQvubKlk
Useful: YES

**A. Key points**

1. MACD with a 200-day moving average as trend filter; trade only longs above it.
2. Correction: the note says "MACD lines cross below the zero line". The usual rule is: the MACD line crosses ABOVE its signal line while both are BELOW zero. As written, it would buy falling momentum.
3. Better entries are at a support or resistance level that price has reached again.
4. Stop below the 200-day MA; target 1.5 times the risk.
5. 86% win rate is claimed in the title; no test details are in the notes.

**B. Rules**

**Rule 39.1: MACD cross below zero with 200 MA**

- Type: swing
- Market: Not stated
- Timeframe: Chart timeframe not stated; 200-day MA mentioned
- Entry: Price > 200 MA; MACD line crosses above its signal line while both are below zero (corrected reading)
- Stop: Below the 200 MA
- Exit: 1.5x risk
- Conditions: MACD settings not given. [ANALYST SUGGESTION, not from video] 12/26/9; skip if the stop is more than 5% away
- Data needed: OHLC
- Testable: yes
- Claim: 86% win rate in the title
- Clarity: medium

**Rule 39.2: MACD cross at a key level**

- Type: swing
- Market: Not stated
- Timeframe: Not stated
- Entry: Same signal while price retests a known support/resistance level
- Stop: Below the 200 MA
- Exit: 1.5x risk
- Conditions: Level definition not given. [ANALYST SUGGESTION, not from video] within 0.5% of a level touched at least twice in 100 bars
- Data needed: OHLC
- Testable: partly
- Claim: Improves the basic signal
- Clarity: low

**C. Forecasts to track**

- None.

**D. Comment**

- Useful only after the correction; then it is a simple pullback-in-uptrend rule.
- Weakness: at 1.5R the break-even win rate is 40%; 86% would be extraordinary and needs proof, including the number of trades.
- A stop below the 200 MA can be very far away, making the 1.5x target unrealistic.

### Video 40: I Backtested a Momentum Strategy During the 2020 COVID Crash - Shocking Results | Quantinuous | sCUbS607SLg
Useful: YES

**A. Key points**

1. Monthly momentum on the Nifty LargeMidcap 250: hold the top 10 stocks by relative momentum.
2. Stock filter: price within 10% of its 52-week high (at least 90% of it).
3. Market filter: new positions only when Nifty is above its 100-day EMA.
4. In February 2020 Nifty fell below the 100-day EMA; the system stopped new buying for the whole crash and restarted after Nifty recovered above it.
5. The momentum formula, returns and drawdown: number not given.

**B. Rules**

**Rule 40.1: Top-10 monthly momentum with Nifty EMA filter**

- Type: positional
- Market: Nifty LargeMidcap 250
- Timeframe: Monthly
- Entry: Rank by relative momentum; buy the top 10 that are at >= 90% of the 52-week high, only if Nifty > 100 EMA
- Stop: number not given
- Exit: Monthly rebalance when a stock loses its rank; below the 100 EMA no new entries
- Conditions: What happens to EXISTING holdings below the EMA is not stated: test hold vs sell. [ANALYST SUGGESTION, not from video] rank = average of 6 and 12-month return, equal weight, sell below rank 20
- Data needed: Daily adjusted prices; historical constituents; Nifty
- Testable: yes
- Claim: No new positions during the 2020 crash
- Clarity: medium

**C. Forecasts to track**

- None.

**D. Comment**

- Strong candidate for India: simple, monthly, with a market filter and a clear universe.
- Weakness: blocking new entries does not protect stocks already held; the shown benefit depends on normal exits happening quickly.
- One crash is one example. Include 2008, 2011, 2018 and 2022, tax on short-term gains and slippage.

### Video 41: Connors RSI(2) Mean Reversion | Backtest Video | S&P 500 (SPY) | Backtested Strategies | va_Qf9dyZHY
Useful: PARTLY

**A. Key points**

1. RSI(2) on SPY, 1996-2024, daily bars.
2. Buy at the next open when close > 200 SMA, close < 5 SMA and RSI(2) < 10.
3. Sell at the next open after a close above the 5 SMA.
4. Assumptions: $10,000 start, 100% of equity, 1 basis point cost per side, no interest on cash.
5. The results are missing from the notes.

**B. Rules**

**Rule 41.1: RSI(2) with below-5-SMA condition**

- Type: swing
- Market: SPY / S&P 500
- Timeframe: 1 day
- Entry: Close > 200 SMA, close < 5 SMA, RSI(2) < 10; buy next open
- Stop: None (number not given)
- Exit: Close > 5 SMA; sell next open
- Conditions: 1 bp cost per side, 0% cash interest; adds the 5 SMA condition to video 2
- Data needed: Daily OHLC
- Testable: yes
- Claim: number not given
- Clarity: high

**C. Forecasts to track**

- None.

**D. Comment**

- Fully specified, so it can be used to check your own backtest code against video 2.
- Weakness: 0.01% cost is optimistic; video 2 shows how quickly higher cost reduces profit.
- Same RSI(2) family as videos 2, 9, 10, 32, 34, 35 and 41: run one test grid, not seven separate tests.

### Video 42: 🔴Top 20 Stocks Picks LIVE | Stock Market | Top 20 Stocks | Business News | Anuj Singhal | CNBC Awaaz | CNBC Awaaz. | z2xZlNo5NSs
Useful: NO - the notes are empty: no key points and no rules were supplied. The video needs to be summarised again if you want it covered.

## Top 10 most promising rules

Ranked by how clearly each can be tested and how useful the answer would be, not by proven profit.

1. **Random-entry benchmark (Video 34, Rule 34.2)** - the best filter for everything else: it shows whether an entry adds anything beyond its exit.
2. **Top-10 monthly momentum with Nifty EMA filter (Video 40, Rule 40.1)** - clear Indian universe, monthly work only, and a market filter.
3. **Ivy 5-asset 10-month SMA timing (Video 4, Rule 4.1)** - one check per month with exact rules; tests whether drawdown falls.
4. **Micro VCP 3-day pullback (Video 33, Rule 33.1)** - numeric pullback rule with defined entry, stop and exits.
5. **RSI(2) on Nifty, close execution (Video 34, Rule 34.1)** - confirms or rejects the RSI(2) claim on Nifty; a negative result also saves money.
6. **Sector leadership, 20 and 60 sessions (1-point version) (Video 14, Rule 14.1)** - simple two-window sector strength; test one version with several cut-offs.
7. **Guidance upgrade + 52-week high breakout (Video 29, Rule 29.2)** - joins improving business, price strength and volume.
8. **5-day low close (Video 6, Rule 6.3)** - very simple daily rule; easy to run on Nifty against random entries.
9. **Deposit vs CASA growth gap (Video 23, Rule 23.2)** - public quarterly numbers that may warn before bank margins fall.
10. **Index down, breadth up filter (Video 29, Rule 29.1)** - breadth divergence, to be tested together with rule 26.1.

## CSV

```csv
packet,video_id,title,rule,type,market,timeframe,entry,stop,exit,conditions,data_needed,testable,claim,clarity
Packet_2026-12-11_02,AHOFbru9L4w,RSI 2 Strategy Backtested on the S&P 500: 70% Win Rate (Honest Results),"RSI(2) pullback, next-open execution",swing,SPY / S&P 500,1 day,Close > 200 SMA and RSI(2) < 10; buy next open,None (number not given),Close > 5 SMA; sell next open,"100% of account, one trade at a time, 0.05% cost per side",Daily OHLC from 1999 (200-day warm-up),yes,204 trades; 70.1% wins; PF 1.83; max DD 15%; +96.1% total return,high
Packet_2026-12-11_02,AHOFbru9L4w,RSI 2 Strategy Backtested on the S&P 500: 70% Win Rate (Honest Results),Cost-sensitivity check,other,Any short-term system,Any,Re-run the backtest with double the assumed cost,not applicable,not applicable,Doubling cost from 0.05% to 0.10% per side cut return from 96.1% to 59.9%,Trade list,yes,A small edge is very sensitive to cost,high
Packet_2026-12-11_02,Atw28vp3joI,One Up On Wall Street by Peter Lynch | Book Summary & Investing Lessons,Lynch growth buckets,investing,Stocks,Yearly,"Classify by earnings growth: stalwart 10-12%, fast grower 20-25% or more",number not given,number not given,"Compare P/E with the stock's own history (cut-off number not given). [ANALYST SUGGESTION, not from video] P/E below its 5-year median",5+ years EPS and P/E,partly,Lynch earned about 29% a year,medium
Packet_2026-12-11_02,Atw28vp3joI,One Up On Wall Street by Peter Lynch | Book Summary & Investing Lessons,Two-minute explanation test,investing,Stocks,Before purchase,Buy only if the business and reason can be explained in 2 minutes,not applicable,"Sell when the stated reason is no longer true (my reading, not in the clip)",Qualitative checklist,Written investment note,no,Filters out stocks you do not understand,high
Packet_2026-12-11_02,GaYwU_dcBP4,How to Build a Permanent Portfolio: The Ivy Method,Ivy 5-asset 10-month SMA timing,positional,"Domestic and foreign equity, bonds, REITs, commodities (ETFs)",Monthly,Hold or buy an asset when its month-end price is above its 10-month SMA,Exit signal acts as the stop,Move that 20% to cash when the month-end price is below its 10-month SMA,Check only at month-end; rebalance yearly to 20% each,Monthly total returns; cash rate,yes,number not given,high
Packet_2026-12-11_02,GaYwU_dcBP4,How to Build a Permanent Portfolio: The Ivy Method,Equal 20% portfolio without timing (baseline),investing,Same five assets,Yearly,Buy 20% of each,None,"Yearly rebalance: trim winners, add to laggards",Use as the comparison for the timing rule,Monthly total returns,yes,"Balanced growth, income and inflation protection",high
Packet_2026-12-11_02,KuXV0LRfJx8,5 Best Swing Trading Strategies 2026 (Backtests And Rules),Lower band + IBS,swing,SPY / S&P 500,1 day,Close < (10-day high - 25-day average of high-low) and IBS < 0.3; buy at close,None (number not given),Sell at the close when today's close > yesterday's high,IBS = (close - low) / (high - low). No trend filter or stop is given; 0.03% slippage and commission per trade. A multiplier on the average range seems to be missing (I know this setup with 2.5x): test 1x and 2.5x,Daily OHLC,yes,number not given,medium
Packet_2026-12-11_02,KuXV0LRfJx8,5 Best Swing Trading Strategies 2026 (Backtests And Rules),Turnaround Tuesday,swing,SPY / S&P 500,1 day,"Monday close lower than Friday, and Friday lower than Thursday; buy Monday's close",None (number not given),Sell at the close when today's close > yesterday's high,No stop; 0.03% cost,Daily OHLC,yes,number not given,high
Packet_2026-12-11_02,KuXV0LRfJx8,5 Best Swing Trading Strategies 2026 (Backtests And Rules),5-day low close,swing,SPY / S&P 500,1 day,Close < lowest low of the previous 5 days; buy at close,None (number not given),Sell at the close when today's close > yesterday's high,No stop; 0.03% cost,Daily OHLC,yes,number not given,high
Packet_2026-12-11_02,KuXV0LRfJx8,5 Best Swing Trading Strategies 2026 (Backtests And Rules),Narrow range 7 + ADX,swing,SPY (assumed; not stated for this setup),1 day,Range smaller than each of the last 6 days and ADX(5) > 40; buy at close,None (number not given),Sell at the close when today's close > yesterday's high,"ADX shows strength, not direction; test up and down trends separately",Daily OHLC,yes,number not given,medium
Packet_2026-12-11_02,KuXV0LRfJx8,5 Best Swing Trading Strategies 2026 (Backtests And Rules),New high with weak close,swing,SPY (assumed; not stated for this setup),1 day,High > previous 10-day high and IBS < 0.15; buy at close,None (number not given),Sell at the close when today's close > yesterday's high,IBS = (close - low) / (high - low). No trend filter or stop is given; 0.03% slippage and commission per trade,Daily OHLC,yes,number not given,high
Packet_2026-12-11_02,W722Ca8tS7g,The 4 backtesting techniques behind WINNING strategies.,Parameter sensitivity test,other,Any strategy,Any,not applicable,not applicable,Reject if results collapse with small changes,"Change lengths by 1-2 units or about 10%. [ANALYST SUGGESTION, not from video] require at least 70% of neighbouring settings to stay profitable",Strategy code and price data,yes,Finds overfitting,high
Packet_2026-12-11_02,W722Ca8tS7g,The 4 backtesting techniques behind WINNING strategies.,Walk-forward test,other,Any strategy,"Rolling, e.g. 1 year train / 0.5 year test",not applicable,not applicable,Reject if unseen periods fail,Window lengths are examples; slow systems need longer ones,Long price history,yes,Separates edge from curve fitting,high
Packet_2026-12-11_02,W722Ca8tS7g,The 4 backtesting techniques behind WINNING strategies.,Friction and delay stress test,other,Any strategy,Any,not applicable,not applicable,Reject if profit disappears under reasonable friction,"2x commission, 3x slippage, 1-5 day delay. A 1-5 day delay is unfair to 1-3 day systems: use 1 bar",Trade list; prices,yes,Shows practical robustness,high
Packet_2026-12-11_02,W722Ca8tS7g,The 4 backtesting techniques behind WINNING strategies.,Monte Carlo drawdown,other,Any strategy,Any,not applicable,not applicable,Cut size if the bad-case drawdown is too large,"Thousands of reshuffles. [ANALYST SUGGESTION, not from video] size for the 95th-percentile drawdown",Trade returns,yes,Reveals realistic worst drawdown,high
Packet_2026-12-11_02,WUn3uV6v6UI,Boost Your Trading Success with 2 Period RSI Strategy By Larry Connors,RSI(2) intraday long,intraday,Volatile large-cap and small-cap stocks,5-min,"Price > 200 SMA, RSI(2) < 10, price < 5 SMA; buy at candle close",None,Price crosses above 5 SMA,"[ANALYST SUGGESTION, not from video] exit all by 15:15; add a 2x ATR stop as a variant",5-min OHLC; spread,yes,number not given,high
Packet_2026-12-11_02,WUn3uV6v6UI,Boost Your Trading Success with 2 Period RSI Strategy By Larry Connors,RSI(2) intraday short,intraday,Volatile large-cap and small-cap stocks,5-min,"Price < 200 SMA, RSI(2) > 90, price > 5 SMA; sell at candle close",None,Price crosses below 5 SMA,Mirror of the long rule,5-min OHLC; spread,yes,number not given,high
Packet_2026-12-11_02,Y2EyofO7V1E,RSI2 Mean Reversion Strategy,RSI(2) < 15 with 10 EMA and swing-high trail,swing,"DAX, Nasdaq, S&P 500, gold, silver, oil","Daily (implied by the timing rule, not stated)","Price > 200 EMA, more than half of the body below 10 EMA, RSI(2) < 15; buy next open",5% below entry; break-even after the prior swing high is reached,"After the swing high is reached, close below 10 EMA","Trade starts below the 10 EMA, so the EMA exit must be inactive until the swing high is reached. [ANALYST SUGGESTION, not from video] swing high = highest high of the last 10 bars; add a 20-bar time exit",Daily OHLC,yes,number not given,medium
Packet_2026-12-11_02,_Y3eazPkHD0,How Mark Minervini Made +334.8% (and the Leverage Behind It),Minervini trend template (1-month version),swing,Stocks,1 day,"Filter only: Price > 50, 150 and 200-day MA; 50 > 150 and 200; 150 > 200; 200-day rising at least 1 month; price >= 30% above 52-week low and within 25% of high; RS rank >= 70",not applicable,not applicable,"Not a buy signal by itself. [ANALYST SUGGESTION, not from video] RS = percentile of 12-month return in Nifty 500",Daily adjusted OHLC; universe history,yes,number not given,high
Packet_2026-12-11_02,_Y3eazPkHD0,How Mark Minervini Made +334.8% (and the Leverage Behind It),VCP pivot breakout,swing,Stocks passing the template,1 day,Buy above the top of the last contraction on above-average volume,Just under the last contraction low (about 5-7%),Sell into strength at 2x risk,"[ANALYST SUGGESTION, not from video] at least 2 contractions, each <= 60% of the previous; last <= 8%; volume >= 1.4x 50-day average",Daily OHLCV,partly,"Headline return of 334.8% is for the trader, not this rule",medium
Packet_2026-12-11_02,_Y3eazPkHD0,How Mark Minervini Made +334.8% (and the Leverage Behind It),Progressive exposure,other,Any swing system,Trade by trade,Start at 5-10% per position; increase only after profitable trades,not applicable,"Cut to 10%, 5% or 0% when trades lose","[ANALYST SUGGESTION, not from video] raise size when the last 5 trades are net positive, halve when negative; compare with fixed size",Trade list,partly,Keeps exposure small in bad periods,medium
Packet_2026-12-11_02,_Y3eazPkHD0,How Mark Minervini Made +334.8% (and the Leverage Behind It),Leverage only in winning periods,other,Single stocks,Trade by trade,Use margin (up to 4x claimed) only while trades are working,Strict stop per trade,Cut leverage at once when results weaken,"Recorded for completeness, not recommended: see D",Trade list,partly,Part of a 334.8% year,low
Packet_2026-12-11_02,agd9E97IrFA,"Fed Decision और Nifty 26,000: FIIs फिर बेचेंगे या Market पलटेगा? #bulltrack","Nifty close above 26,000",swing,Nifty 50,1 day,"Buy after a daily close above 26,000",number not given,number not given,"[ANALYST SUGGESTION, not from video] stop on a close below 25,600",Daily OHLC,partly,Some more upside likely,medium
Packet_2026-12-11_02,agd9E97IrFA,"Fed Decision और Nifty 26,000: FIIs फिर बेचेंगे या Market पलटेगा? #bulltrack","Nifty breakdown below 25,600",swing,Nifty 50,1 day,"Reduce longs or hedge below 25,600",number not given,"Next level 25,200",Close or intraday not stated,Daily OHLC,partly,Meaningful correction possible,medium
Packet_2026-12-11_02,https://aftermarketreport.zerodha.com/p/feds-hawkish-outlook-triggers-sell,"Fed’s hawkish outlook triggers sell-off; Nifty closes near 25,700","Sector leadership, 20 and 60 sessions (1-point version)",positional,NSE sector indices / ETFs,1 day,Hold sectors beating Nifty 500 by at least 1 percentage point over BOTH 20 and 60 sessions,number not given,When the lead over either window falls to zero,"[ANALYST SUGGESTION, not from video] weekly rebalance, equal weight, max 3 sectors",Daily sector and Nifty 500 total returns,yes,number not given,high
Packet_2026-12-11_02,https://aftermarketreport.zerodha.com/p/feds-hawkish-outlook-triggers-sell,"Fed’s hawkish outlook triggers sell-off; Nifty closes near 25,700",Implied-range credit spread,options,Nifty weekly options,To weekly expiry,"Sell defined-risk spreads outside the expected range (here 25,450-26,091) and near the highest-OI strikes (25,000 put, 26,000 call)",When Nifty crosses the sold strike,"Expiry, or on a breach","Corrected: the 26,000 call strike lies INSIDE the range, so selling it is not a safe boundary. Use spreads, not naked options","Option prices, OI, IV history",yes,number not given,medium
Packet_2026-12-11_02,https://aftermarketreport.zerodha.com/p/feds-hawkish-outlook-triggers-sell,"Fed’s hawkish outlook triggers sell-off; Nifty closes near 25,700",High futures roll cost,futures,Nifty futures,1 day,Flag when annualised roll cost is well above normal (9.0% vs 6.2%),not applicable,When it returns to normal or after expiry,"Direction is NOT given: it shows crowded longs. [ANALYST SUGGESTION, not from video] test next 5/20-day returns by roll-cost decile",Near and next futures; spot; dividends,yes,Shows strong demand for leveraged longs,medium
Packet_2026-12-11_02,https://aftermarketreport.zerodha.com/p/feds-hawkish-outlook-triggers-sell,"Fed’s hawkish outlook triggers sell-off; Nifty closes near 25,700",Low-delivery sell-off filter,swing,Nifty / NSE cash,1 day,"On a down day with delivery value at least 11% below its 20-session median, avoid new aggressive shorts",not applicable,When delivery returns to normal,"11% is that day's value, not a tested cut-off",NSE delivery data,yes,Suggests no institutional panic,medium
Packet_2026-12-11_02,https://aftermarketreport.zerodha.com/p/feds-hawkish-outlook-triggers-sell,"Fed’s hawkish outlook triggers sell-off; Nifty closes near 25,700",Rate-cycle allocation,macro,Equities,Months to years,Be defensive while central banks raise rates; add risk when cuts begin,not applicable,When the policy direction changes,"Allocation size: number not given. [ANALYST SUGGESTION, not from video] test Nifty returns by RBI and Fed cycle",Policy rates; index returns,partly,"Higher rates hurt through competition from yields, borrowing cost and valuation",medium
Packet_2026-12-11_02,https://aftermarketreport.zerodha.com/p/nifty-slips-below-25250-as-profit,"Nifty slips below 25,250 as profit booking kicks in amid shaky global cues",Greed vs breadth divergence warning,swing,Nifty,1 day,"Book part of index longs or hedge when Fear & Greed > 70, declines/advances > 2.5 and the share of Nifty 500 stocks above 50-DMA falls more than 5 points in a day",Index falls decisively below its 20-DMA (note's wording),When breadth recovers; level number not given,Three conditions from one day; likely rare. Test each alone first,Fear & Greed history; advances/declines; 50-DMA breadth,yes,Narrowing rally may be near a pause,medium
Packet_2026-12-11_02,https://aftermarketreport.zerodha.com/p/nifty-slips-below-25250-as-profit,"Nifty slips below 25,250 as profit booking kicks in amid shaky global cues","Sector rotation, 20 and 60 sessions (10-point avoid version)",positional,NSE sector indices,1 day,Own sectors leading over 20 and 60 sessions; avoid those trailing Nifty 500 by more than 10 points over 20 sessions,number not given,When 20-session relative return falls below zero,Shorting deep laggards can fail: short-term losers often rebound,Daily sector returns,yes,number not given,high
Packet_2026-12-11_02,https://aftermarketreport.zerodha.com/p/nifty-slips-below-25250-as-profit,"Nifty slips below 25,250 as profit booking kicks in amid shaky global cues",Delivery and volume spike scan,swing,NSE stocks,1 day,Shortlist when volume is far above normal (18x example) or delivery share doubles (92% vs 42% example),number not given,number not given,"Not a rule in the notes; taken from the data points. [ANALYST SUGGESTION, not from video] volume > 10x or delivery > 2x its 20-day average, with price up",Bhavcopy with delivery,yes,number not given,low
Packet_2026-12-11_02,https://aftermarketreport.zerodha.com/p/nifty-slips-below-25250-as-profit,"Nifty slips below 25,250 as profit booking kicks in amid shaky global cues",MTF cap risk,investing,Exchanges and brokers,Event,Avoid or hedge new longs in brokers/exchanges after a proposal to cap margin funding,number not given,When final rules are clear,"Event-based, few past cases",SEBI papers; stock prices,no,Lower leveraged volume could hurt revenue,medium
Packet_2026-12-11_02,https://aftermarketreport.zerodha.com/p/nifty-slips-below-25250-as-profit,"Nifty slips below 25,250 as profit booking kicks in amid shaky global cues",Oil field contract extension,investing,"Upstream oil and gas (HOEC, Vedanta named)",Multi-year,Accumulate after official relaxation of contract extension rules,number not given,Policy reversal or reserve decline,Check how much value lies in fields near expiry,Policy notices; reserves,no,Longer field life adds value,medium
Packet_2026-12-11_02,https://quantpedia.com/dont-mix-what-should-be-separated-why-combining-value-and-momentum-signals-destroys-alpha/,Don’t Mix What Should Be Separated: Why Combining Value and Momentum Signals Destroys Alpha,Separate value and momentum sleeves,investing,"Top 1,000 US stocks (test on Nifty 500)",Monthly,"Build two independent books: top 100 long / bottom 100 short by value, and the same by momentum; combine at capital level",None (number not given),Monthly rebalance; close names that leave the top/bottom 100,"Sleeve weights not stated; 50/50 assumed. [ANALYST SUGGESTION, not from video] Indian long-only version: 25 value + 25 momentum stocks vs 50 by combined score",Fundamentals and prices without survivorship bias; costs,yes,"2.73% a year, DD -17.48%, vs 2.21% for combined at equal risk",high
Packet_2026-12-11_02,https://forum.valuepickr.com/t/indias-market-cap-counts-about-33-lakh-cr-twice-7-of-the-total/225854,India's market cap counts about ₹33 lakh Cr twice — 7% of the total,Adjusted market-cap-to-GDP,macro,Indian equities,Yearly / quarterly,Multiply the headline ratio by about 0.93 before judging valuation,not applicable,not applicable,Compare with history only after adjusting past years too; the overlap changes over time,Market cap; GDP; parent holdings in listed subsidiaries,yes,130% becomes about 121%,high
Packet_2026-12-11_02,https://zerodha.com/z-connect/general/brace-for-impact,Brace for impact,Crude shock caution,macro,"Indian equities, rupee, bonds",Yearly average,Turn cautious when average crude is about 37% higher than the previous year,number not given,number not given,"37% is one observation. [ANALYST SUGGESTION, not from video] test Nifty next 6/12-month return when 12-month average Brent rises > 30%",Brent; CPI; repo rate; Nifty,partly,Raises inflation and rate-hike risk,medium
Packet_2026-12-11_02,https://zerodha.com/z-connect/general/brace-for-impact,Brace for impact,Rupee drag on dollar returns,macro,Indian equities for foreign investors,Yearly,Subtract expected rupee fall (recently about 6% a year) and tax from expected return,not applicable,not applicable,"My reading of the data points, not a stated rule",USD/INR; tax rates,yes,Rupee fell about 12% from the September 2024 peak,medium
Packet_2026-12-11_02,https://aftermarketreport.zerodha.com/p/caution-prevails-ahead-of-fed-decision,"Caution prevails ahead of Fed decision; Nifty closes near 25,950",Net fund inflow vs SIP gap,macro,"Nifty, mid and small caps",Monthly,Reduce leverage when net equity fund inflow drops more than 70% in a month while SIPs stay stable,number not given,When net inflow recovers,"One-month data is noisy. [ANALYST SUGGESTION, not from video] use 3-month average of net inflow / SIP and test next 3-month returns",AMFI monthly data,yes,The domestic buying cushion is thinner than SIP data suggests,medium
Packet_2026-12-11_02,https://aftermarketreport.zerodha.com/p/caution-prevails-ahead-of-fed-decision,"Caution prevails ahead of Fed decision; Nifty closes near 25,950",Five-step backtest checklist,other,Any strategy,Before going live,"Trade only if the edge survives costs, enough trades, yearly consistency, drawdown review and unseen data",not applicable,Stop if live drawdown exceeds the backtest maximum,"Video 25 uses 2x the maximum instead; minimum trade count number not given. [ANALYST SUGGESTION, not from video] at least 100 trades",Full trade list,yes,Protects against misleading points-profit claims,high
Packet_2026-12-11_02,https://aftermarketreport.zerodha.com/p/caution-prevails-ahead-of-fed-decision,"Caution prevails ahead of Fed decision; Nifty closes near 25,950",Quick-commerce pullback helps DMart,investing,Avenue Supermarts,Quarters,"Accumulate when quick-commerce firms leave smaller cities, cut discounts and raise delivery thresholds",number not given,If aggressive expansion returns,Check DMart same-store growth first,Store counts; same-store sales,no,Stock rose over 2% on the news,medium
Packet_2026-12-11_02,https://aftermarketreport.zerodha.com/p/nifty-swings-between-gains-and-losses,"Nifty swings between gains and losses, but manages to hold above 25,000",Post-results volatility crush,options,NSE F&O stocks,0-5 trading days,"After results, sell an iron fly (the source also mentions a naked straddle)",number not given,Same day up to 5 trading days,"Most of the IV fall happens at the FIRST open after results, so entry time decides everything. [ANALYST SUGGESTION, not from video] test entry before results, at next open and at next close; iron fly only",Stock option prices around results; result timestamps,yes,number not given,medium
Packet_2026-12-11_02,https://aftermarketreport.zerodha.com/p/nifty-swings-between-gains-and-losses,"Nifty swings between gains and losses, but manages to hold above 25,000",FAR bond inflow signal,macro,"USD/INR, 10-year G-Sec",Weekly,"After weekly FAR buying of about Rs 8,000 crore or more, favour a stronger rupee and lower yields",number not given,number not given,RBI intervention can cancel the currency effect,CCIL FAR holdings; USD/INR; yields,yes,Strong driver for rupee and bonds,medium
Packet_2026-12-11_02,https://aftermarketreport.zerodha.com/p/nifty-swings-between-gains-and-losses,"Nifty swings between gains and losses, but manages to hold above 25,000",China PPI acceleration,macro,Metals and mining,Monthly,Favour metals and mining when China PPI growth exceeds about 5.5% and mining prices 25% (data: 5.7% and 27.9%),number not given,number not given,"PPI follows commodity prices, so it may be a late signal; test next-month returns",China PPI; metal index,yes,Signals strong industrial demand,medium
Packet_2026-12-11_02,https://aftermarketreport.zerodha.com/p/nifty-swings-between-gains-and-losses,"Nifty swings between gains and losses, but manages to hold above 25,000",GLP-1 peptide suppliers,investing,API / contract manufacturers,Multi-year,Invest in makers with 20+ years of peptide experience after new capacity is announced,number not given,number not given,Valuation and client concentration not covered,Capex plans; order data,no,Long-term structural demand,low
Packet_2026-12-11_02,https://forum.valuepickr.com/t/indian-banks-deposit-franchise-and-casa/225687,Indian Banks: Deposit Franchise and CASA,CASA-NIM bank screen,investing,Indian listed banks,Quarterly,Prefer CASA > 37% with NIM > 4.2%; or small-finance banks with NIM > 7%; avoid CASA < 25% with NIM < 3.8%,Deposit cost up more than 150 bps without matching loan yields,"CASA < 25%, NIM < 3.8% and deposit cost > 6%",Cut-offs come partly from the note writer (the post shows 3.7% for the weak group). Add bad-loan and credit-cost checks,"Quarterly CASA, NIM, deposit cost, GNPA",yes,Cheap deposits give pricing power,high
Packet_2026-12-11_02,https://forum.valuepickr.com/t/indian-banks-deposit-franchise-and-casa/225687,Indian Banks: Deposit Franchise and CASA,Deposit vs CASA growth gap,investing,Indian listed banks,Quarterly (year-on-year),"Avoid or underweight when deposits grow > 20% but CASA < 5%, or the gap exceeds 15-20 points",Reassess if deposit cost rises faster than loan yield for 2 quarters,For an underweight: after NIM has already fallen more than 50 bps,High-yield loans such as gold loans can offset the effect,"Quarterly deposits, CASA, NIM",yes,Leads to margin compression,high
Packet_2026-12-11_02,https://aftermarketreport.zerodha.com/p/bank-nifty-scales-fresh-record-highs,"Bank Nifty scales fresh record highs; Nifty tests 25,500 before closing near 25,400",Strategy kill-switch at 2x drawdown,other,Any systematic strategy,Continuous,not applicable,Live drawdown = 2x the maximum backtest drawdown,Stop the strategy and review it,"2x can be too late if the backtest drawdown is already large. [ANALYST SUGGESTION, not from video] halve size at 1.25x, stop at 1.5-2x",Live equity curve; backtest,yes,Detects a broken strategy,high
Packet_2026-12-11_02,https://aftermarketreport.zerodha.com/p/bank-nifty-scales-fresh-record-highs,"Bank Nifty scales fresh record highs; Nifty tests 25,500 before closing near 25,400",Barbell tail hedge,options,Nifty puts plus safe assets or core equity,Monthly / quarterly roll,Keep most capital in the core; regularly buy far-OTM Nifty puts,Premium paid is the maximum loss,"Sell puts in a crash, otherwise let them expire","Budget, strike and expiry: number not given. [ANALYST SUGGESTION, not from video] 0.1-0.25% of portfolio monthly, 10-15% OTM",Long-dated Nifty option prices incl. 2008 and 2020,yes,Protects against a crash,medium
Packet_2026-12-11_02,https://aftermarketreport.zerodha.com/p/bank-nifty-scales-fresh-record-highs,"Bank Nifty scales fresh record highs; Nifty tests 25,500 before closing near 25,400","Sector strength, 20 and 60 sessions (7-point avoid version)",positional,NSE sector indices,1 day,Buy sectors beating Nifty 500 over both 20 and 60 sessions; avoid those trailing by more than 7% over 20 sessions,number not given,When 20-session relative return turns negative,Shorting laggards is not recommended without a test,Daily sector returns,yes,number not given,high
Packet_2026-12-11_02,https://aftermarketreport.zerodha.com/p/strong-foreign-inflows-and-softer,"Strong foreign inflows & softer crude prices fuel Nifty’s comeback above 25,800",Narrow-rally filter,swing,Midcaps and small caps,1 day,"Do not add aggressive mid/small-cap longs when Nifty gains > 1.5%, decliners/advancers >= 1.5 and the average Nifty 500 stock gains <= 0.25%",not applicable,number not given,"How long to wait: number not given. [ANALYST SUGGESTION, not from video] test next 5/10/20-day midcap returns",Advances/declines; constituent returns,yes,Rally driven by a few large stocks,high
Packet_2026-12-11_02,https://aftermarketreport.zerodha.com/p/strong-foreign-inflows-and-softer,"Strong foreign inflows & softer crude prices fuel Nifty’s comeback above 25,800",Low-volatility vs high-beta rotation,positional,"FMCG, pharma",1 day,Favour FMCG and pharma when Low Volatility 30 beats High Beta 50 by more than 1.5 points on an index up day with elevated India VIX,number not given,number not given,'Elevated' VIX not defined. One-day spread is noisy; test a 20-day spread too,NSE factor indices; India VIX,partly,Institutions are becoming defensive,medium
Packet_2026-12-11_02,https://aftermarketreport.zerodha.com/p/strong-foreign-inflows-and-softer,"Strong foreign inflows & softer crude prices fuel Nifty’s comeback above 25,800",Max-OI support and resistance,options,Nifty weekly options,To weekly expiry,"Go long near the highest put OI strike (25,500) or short near the highest call OI strike (26,000)","Outside the implied range (25,394-26,274)",Opposite OI strike or expiry,OI shifts during the day: use a fixed snapshot time,Strike-wise OI history; spot,yes,OI strikes act as floor and ceiling,medium
Packet_2026-12-11_02,https://tradingqna.com/t/bhavcopy-report-analysis/199786,Bhavcopy report analysis,No look-ahead with bhavcopy data,other,NSE/BSE stocks,1 day,Signal from day T data; earliest trade at the open of T+1,not applicable,not applicable,"Applies to delivery, OI and breadth signals too",Bhavcopy; delivery files,yes,Prevents false backtest profit,high
Packet_2026-12-11_02,https://tradingqna.com/t/bhavcopy-report-analysis/199786,Bhavcopy report analysis,Point-in-time universe,other,NSE/BSE stocks,1 day,Use index or sector members as of each test date,not applicable,not applicable,Include delisted and merged companies,Historical index constituents,yes,Prevents survivorship bias,high
Packet_2026-12-11_02,https://tradingqna.com/t/bhavcopy-report-analysis/199786,Bhavcopy report analysis,Corporate-action adjustment and ID map,other,NSE/BSE stocks,1 day,"Adjust price and volume on ex-dates; map id, symbol, ISIN, valid from, valid to",not applicable,not applicable,Keep the raw file unchanged,Corporate actions; ISIN circulars,yes,Prevents false price jumps,high
Packet_2026-12-11_02,https://tradingqna.com/t/bhavcopy-report-analysis/199786,Bhavcopy report analysis,Locked final test period,other,Any strategy,Last 6 months (example),Check the idea on untouched data only once,not applicable,Reject if it fails,Six months is short for slow systems; use 2-3 years if possible,Price history,yes,Prevents tuning to the test data,high
Packet_2026-12-11_02,https://aftermarketreport.zerodha.com/p/defence-stocks-surge-as-heavyweights,"Defence stocks surge as heavyweights slide; Nifty falls 1.07% to close at 25,607","Index down, breadth up filter",swing,Midcaps and small caps,1 day,"When Nifty falls > 1% but advances > declines and small/microcap indices close higher, hold or add to strong mid/small caps on pullbacks",Stock swing low or 20/50-DMA (the source leaves the choice open),When declines exceed advances,"[ANALYST SUGGESTION, not from video] test next 5/20-day Smallcap 250 return vs all days",Advances/declines; index data,yes,The fall is not market-wide panic,high
Packet_2026-12-11_02,https://aftermarketreport.zerodha.com/p/defence-stocks-surge-as-heavyweights,"Defence stocks surge as heavyweights slide; Nifty falls 1.07% to close at 25,607",Guidance upgrade + 52-week high breakout,swing,NSE stocks,1 day,"Buy the 52-week high close when guidance is raised, order inflow grows > 100% and volume is very high (10-25x in one line, > 20x in another)",Breakout candle low or previous close,number not given,"Volume cut-off is inconsistent. [ANALYST SUGGESTION, not from video] volume >= 5x, enter next open, exit on a close below the 20-DMA or after 60 days",Announcements; OHLCV; 52-week highs,partly,BEML +15% on 27x volume,medium
Packet_2026-12-11_02,https://aftermarketreport.zerodha.com/p/defence-stocks-surge-as-heavyweights,"Defence stocks surge as heavyweights slide; Nifty falls 1.07% to close at 25,607",Cheap put hedge,options,Nifty OTM puts,Days to weeks,"Buy OTM puts as portfolio insurance when Fear & Greed > 70, puts are unusually cheap and Nifty is well above its 20-DMA",Premium paid,When IV jumps or Nifty tests its 20-DMA,"'Cheap' not defined. [ANALYST SUGGESTION, not from video] IV or put skew in its lowest 20% of one year",Option IV and skew history; Fear & Greed,partly,Cheap puts show complacency,medium
Packet_2026-12-11_02,bYzEZEhyTlU,"The Single Trading Pattern That Made Mark Minervini 33,500% Return",Minervini trend template (4-month version),swing,Stocks,1 day,Filter: price > 150 and 200 SMA; 150 > 200; 200 SMA rising >= 4 months; within 25% of 52-week high; RS > 70,not applicable,Trend breakdown,Test 1-month (video 11) vs 4-month slope,Daily adjusted OHLC,yes,number not given,high
Packet_2026-12-11_02,bYzEZEhyTlU,"The Single Trading Pattern That Made Mark Minervini 33,500% Return",VCP breakout with 40-50% volume surge,swing,Stocks passing the template,1 day,Buy above the pivot when volume is 40-50% above average,"Just below the last contraction low, about 7-8% from entry",Trail after 2-3R; final exit on a close below a major MA,Use the same coded VCP definition as video 11,Daily OHLCV,partly,"Title return of 33,500% is for the trader, not this rule",medium
Packet_2026-12-11_02,bYzEZEhyTlU,"The Single Trading Pattern That Made Mark Minervini 33,500% Return",Risk-based position size,other,Any,Any,Shares = (equity x 1-2%) / (entry - stop),not applicable,not applicable,"Also cap the position value. [ANALYST SUGGESTION, not from video] max 20-25% per stock",Account value; entry; stop,yes,Limits loss per trade,high
Packet_2026-12-11_02,bYzEZEhyTlU,"The Single Trading Pattern That Made Mark Minervini 33,500% Return",Three accelerating fundamentals,investing,Stocks,Quarterly,"Earnings growth >= 25% and accelerating, sales growth accelerating, margins improving",not applicable,When these deteriorate,"[ANALYST SUGGESTION, not from video] latest quarter growth above the previous quarter's, and margin higher than a year ago",Quarterly results with publication dates,yes,Common in big winners,high
Packet_2026-12-11_02,by7epWo6dOE,Hacking Connors RSI 2 Strategy for More Profit,RSI(2) with first-profit exit,swing,S&P 500 (contract not stated),Timeframe not stated,RSI(2) crosses below 10 and price > 200 MA; buy,Optional 110 ticks,"First close with at least 30 ticks profit, or RSI(2) > 70","Fixed ticks mean different things at different index levels. [ANALYST SUGGESTION, not from video] use 0.15% profit and 0.5% stop, or ATR multiples",OHLC of the traded contract,yes,Higher profit than the original exit,medium
Packet_2026-12-11_02,by7epWo6dOE,Hacking Connors RSI 2 Strategy for More Profit,RSI(2) with vs without a stop,swing,S&P 500,Timeframe not stated,Same entry,110 ticks vs none,Same exits,"Compare worst trade and drawdown, not only profit",OHLC of the traded contract,yes,Stop lowers profit a little,medium
Packet_2026-12-11_02,cgR_uOuU7lM,How Mark Ritchie II Turned $100K Into $20 MILLION With SIMPLE VCP Setup (Minervini Traders),Micro VCP 3-day pullback,swing,Stocks in a Stage 2 uptrend,1 day,MAs stacked 10 > 21 > 50 > 150 > 200; 3 days of range about halving and volume falling below average; buy stop above the 3-day contraction pivot,Below the last contraction day's low (about 3.5-3.7% or 1.2 ATR),"1/3 at 2R (about +8%), 1/3 at 3R (about +11%), 1/3 when price is > 22% above the 50 SMA","[ANALYST SUGGESTION, not from video] each day's range <= 65% of the day before; pivot = day-3 high; cancel after 3 days",Daily OHLCV,yes,number not given,high
Packet_2026-12-11_02,cgR_uOuU7lM,How Mark Ritchie II Turned $100K Into $20 MILLION With SIMPLE VCP Setup (Minervini Traders),"Classic VCP, numeric version",swing,Stage 2 stocks,1 day,"2-6 contractions, each about half the previous, higher lows; last-contraction volume 40-50% below the 50-day average; buy the breakout at 1.4-1.5x volume",Below the final contraction low,Staggered thirds as above,"Best VCP definition among videos 11, 31 and 33",Daily OHLCV,partly,number not given,high
Packet_2026-12-11_02,cgR_uOuU7lM,How Mark Ritchie II Turned $100K Into $20 MILLION With SIMPLE VCP Setup (Minervini Traders),Overextension exit,swing,Momentum stocks,1 day,Existing long only,Trail under the previous day's low,"Sell the last part when price is >= 22% above the 50 SMA (swing), 40-47% (multi-week), or > 13% above the 21-day MA",Compare with a simple 21-day or 50-day MA exit,Daily OHLC,yes,Locks in gains near climax,high
Packet_2026-12-11_02,cgR_uOuU7lM,How Mark Ritchie II Turned $100K Into $20 MILLION With SIMPLE VCP Setup (Minervini Traders),Pre-earnings size cut,other,Swing positions,5 days before results,not applicable,Existing stop,Cut an overweight position by 50% or more (the 50% is from the rule note),Event risk: a stop does not protect against a gap,Result dates,yes,Avoids a large earnings gap,high
Packet_2026-12-11_02,cgR_uOuU7lM,How Mark Ritchie II Turned $100K Into $20 MILLION With SIMPLE VCP Setup (Minervini Traders),20-25% position with tight stop,other,Swing stocks,Per trade,Allocate 20-25% of capital per stock,2.5-3.7% from entry at the pattern low,As per target,Planned risk 0.5-0.93% of the account; a 10% gap would cost 2-2.5%,Trade list; gap history,yes,Keeps a stop-out under 1%,high
Packet_2026-12-11_02,ehZvbatB-wc,I Tested Larry Connors' Famous RSI(2) Strategy on Nifty: The Win-Rate Trap,"RSI(2) on Nifty, close execution",swing,Nifty 50 / Sensex,1 day,Close > 200 DMA and RSI(2) < 10; buy at the close,None,First close > 5 DMA; sell at the close,"Use futures costs and compare with buy-and-hold. [ANALYST SUGGESTION, not from video] add a 5% disaster stop as a variant",Daily OHLC; futures costs,yes,154 trades; 63.6% wins; 0.26% per trade; Rs 1 to Rs 1.46 vs Rs 5.18 buy-and-hold,high
Packet_2026-12-11_02,ehZvbatB-wc,I Tested Larry Connors' Famous RSI(2) Strategy on Nifty: The Win-Rate Trap,Random-entry benchmark,other,Any strategy,Any,Run thousands of random entries with the SAME exit and holding rules,not applicable,not applicable,"Accept a setup only if it clearly beats the random results. [ANALYST SUGGESTION, not from video] beats the 95th percentile",Price data; code,yes,About 60% win rate comes from the 5 DMA exit alone,high
Packet_2026-12-11_02,ehZvbatB-wc,I Tested Larry Connors' Famous RSI(2) Strategy on Nifty: The Win-Rate Trap,Local-market retest,other,Any foreign strategy used in India,Any,"Trade only after testing on Indian data with local tax, costs and fills",not applicable,not applicable,Group trades opened on the same day: they are not independent,Indian price and cost data,yes,SPY edge shrank on Nifty and failed on Bank Nifty,high
Packet_2026-12-11_02,f-WJMtSPevs,Does Larry Connors' RSI-2 Strategy Actually Work on SPY?,RSI(2) with RSI 70 exit,swing,SPY / S&P 500,1 day,Price > 200 DMA and RSI(2) < 10 (strict: < 5),None (number not given),"RSI(2) > 70, or close above a short-term MA",Compare entry 5 vs 10 and exit RSI 70 vs 5 SMA,Daily OHLC,yes,number not given,high
Packet_2026-12-11_02,kVRsbMSPZcA,Traders Hotline | Portfolio Tips: बाजार में कहां लगाएं पैसा? देखिए Experts की राय! | Share Market,Nifty intraday long from support,intraday,Nifty 50,Same day,"Long near the level at broadcast (about 23,400); support 23,226",120 points,"200-250 points, then trail",Depends on softer crude; reward:risk about 1.7-2.1,Intraday Nifty data,yes,Multiple supports below,medium
Packet_2026-12-11_02,kVRsbMSPZcA,Traders Hotline | Portfolio Tips: बाजार में कहां लगाएं पैसा? देखिए Experts की राय! | Share Market,Tata Motors PV hold,positional,Indian stock (cash),Daily chart; holding period not given,Existing holding (caller's average about 385),290-295,390 in the first stage,Cyclical; may need long holding,Daily OHLC from the broadcast date,yes,Analyst view,high
Packet_2026-12-11_02,kVRsbMSPZcA,Traders Hotline | Portfolio Tips: बाजार में कहां लगाएं पैसा? देखिए Experts की राय! | Share Market,HAL exit and re-enter,positional,Indian stock (cash),Daily chart; holding period not given,"Buy back near 4,300 (caller bought at 4,971)",number not given,"5,500 for long-term holders",Near its all-time high; garbled as 55500 / 555 in the transcript,Daily OHLC from the broadcast date,yes,Analyst view,medium
Packet_2026-12-11_02,kVRsbMSPZcA,Traders Hotline | Portfolio Tips: बाजार में कहां लगाएं पैसा? देखिए Experts की राय! | Share Market,Jio Financial hold,positional,Indian stock (cash),Daily chart; holding period not given,About 230; support zone 200-220,190 or 200 (both are said),290-300,Broadcaster disclosed a group link,Daily OHLC from the broadcast date,yes,Rebounds from this zone each time,medium
Packet_2026-12-11_02,kVRsbMSPZcA,Traders Hotline | Portfolio Tips: बाजार में कहां लगाएं पैसा? देखिए Experts की राय! | Share Market,SBI hold,positional,Indian stock (cash),Daily chart; holding period not given,Existing holding,930,"1,100",Below 930 the view turns negative,Daily OHLC from the broadcast date,yes,Analyst view,high
Packet_2026-12-11_02,kVRsbMSPZcA,Traders Hotline | Portfolio Tips: बाजार में कहां लगाएं पैसा? देखिए Experts की राय! | Share Market,PFC hold,positional,Indian stock (cash),Daily chart; holding period not given,About 348-350 (viewer bought at 390),315 on a closing basis,About 400 (past rebounds reached 400 and 500),Support near 320,Daily OHLC from the broadcast date,yes,Rebounds from 320,medium
Packet_2026-12-11_02,kVRsbMSPZcA,Traders Hotline | Portfolio Tips: बाजार में कहां लगाएं पैसा? देखिए Experts की राय! | Share Market,Piramal Pharma trail,positional,Indian stock (cash),Daily chart; holding period not given,Existing holding,"185-186, trailing",250,+50% in six months; bullish after consolidation,Daily OHLC from the broadcast date,yes,Analyst view,high
Packet_2026-12-11_02,mzFXoK2pbNE,This Scalping Strategy Works Everyday (Stupid Simple And Proven),First 5-min range break with FVG,intraday,US index futures/stocks (market not stated); test on Nifty with the 9:15-9:20 candle,"5-min range, 1-min entry",1-min candle closes its body outside the first 5-min range and an FVG forms in the same direction; enter,"Corrected: below the breakout candle for a long, above it for a short",2R,"Enter at once or on a return into the gap: not clear; test both. [ANALYST SUGGESTION, not from video] one trade a day, no entry after 60 minutes",1-min OHLC; costs,yes,Title says it works every day,medium
Packet_2026-12-11_02,qweodzxWSc8,One Up On Wall Street Book Summary | Peter Lynch | Stock Market Investment Strategies,PEG below 1 with low debt,investing,Stocks,Yearly / quarterly,"PEG < 1, revenue and profit both growing steadily, low debt-to-equity",number not given,number not given,"Debt and growth cut-offs: number not given. [ANALYST SUGGESTION, not from video] 3-year growth 15-30%, D/E < 0.5, positive operating cash flow, yearly rebalance",P/E; 3-5 year EPS and sales growth; D/E,yes,PEG under 1 may signal undervaluation,medium
Packet_2026-12-11_02,qweodzxWSc8,One Up On Wall Street Book Summary | Peter Lynch | Stock Market Investment Strategies,"Revenue up, profit not up",investing,Stocks,Yearly,Avoid when revenue grows but profit does not,not applicable,Review holdings showing this,"[ANALYST SUGGESTION, not from video] 2 years of sales growth > 10% with flat or lower profit",Annual results,yes,Sign of a business problem,medium
Packet_2026-12-11_02,rf_EQvubKlk,BEST MACD Trading Strategy [86% Win Rate],MACD cross below zero with 200 MA,swing,Not stated,Chart timeframe not stated; 200-day MA mentioned,Price > 200 MA; MACD line crosses above its signal line while both are below zero (corrected reading),Below the 200 MA,1.5x risk,"MACD settings not given. [ANALYST SUGGESTION, not from video] 12/26/9; skip if the stop is more than 5% away",OHLC,yes,86% win rate in the title,medium
Packet_2026-12-11_02,rf_EQvubKlk,BEST MACD Trading Strategy [86% Win Rate],MACD cross at a key level,swing,Not stated,Not stated,Same signal while price retests a known support/resistance level,Below the 200 MA,1.5x risk,"Level definition not given. [ANALYST SUGGESTION, not from video] within 0.5% of a level touched at least twice in 100 bars",OHLC,partly,Improves the basic signal,low
Packet_2026-12-11_02,sCUbS607SLg,I Backtested a Momentum Strategy During the 2020 COVID Crash - Shocking Results,Top-10 monthly momentum with Nifty EMA filter,positional,Nifty LargeMidcap 250,Monthly,"Rank by relative momentum; buy the top 10 that are at >= 90% of the 52-week high, only if Nifty > 100 EMA",number not given,Monthly rebalance when a stock loses its rank; below the 100 EMA no new entries,"What happens to EXISTING holdings below the EMA is not stated: test hold vs sell. [ANALYST SUGGESTION, not from video] rank = average of 6 and 12-month return, equal weight, sell below rank 20",Daily adjusted prices; historical constituents; Nifty,yes,No new positions during the 2020 crash,medium
Packet_2026-12-11_02,va_Qf9dyZHY,Connors RSI(2) Mean Reversion | Backtest Video | S&P 500 (SPY),RSI(2) with below-5-SMA condition,swing,SPY / S&P 500,1 day,"Close > 200 SMA, close < 5 SMA, RSI(2) < 10; buy next open",None (number not given),Close > 5 SMA; sell next open,"1 bp cost per side, 0% cash interest; adds the 5 SMA condition to video 2",Daily OHLC,yes,number not given,high
```

ALL VIDEOS DONE: 42
