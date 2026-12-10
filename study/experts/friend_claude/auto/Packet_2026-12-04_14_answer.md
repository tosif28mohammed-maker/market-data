# Packet_2026-12-04_14 - Answer

### Video 1: Option Buying Hedging Strategy in Hindi - How to Hedge Bank Nifty Option Buying? | TechTalkYT | 0C5KK_Pwvz0
Useful: PARTLY

**A. Key points**
1. Goal: hedge a long option so the position's net theta is close to zero (notes: net theta -30 before hedge, about +0.8 after).
2. Example: buy ATM call 23750 (premium about 205) and sell a higher call 23850 with the 'same' premium (about 205).
3. Use the next expiry, not the same-day expiry.
4. Size: 2 lots x 25 qty; stated max loss about Rs 5,000-8,000.
5. Hedge makes max loss, break-even and margin known before entry; notes say margin drops to 'Rs 1' (almost certainly wrong, see comment).
6. Strikes 23750/23850 and lot 25 match Nifty (2024-25 levels), although the title says Bank Nifty.

**B. Rules**
- **R1.1** Theta-neutral hedged call buy: buy ATM call and sell a higher-strike call of about equal premium so net premium and net theta are about 0
  - Type: options | Market: Nifty options (title says Bank Nifty) | Timeframe: multi-day; next expiry
  - Entry: Buy ATM CE (example 23750 @ ~205) + sell higher CE (example 23850) with near-equal premium
  - Stop: Exit both legs at pre-computed max loss (stated Rs 5,000-8,000 for 2 lots x 25); exact level number not given
  - Exit: Close both legs together at target or stop; target number not given
  - Conditions: Equal premium at a higher strike is only possible if the sold leg is a nearer expiry (calendar/diagonal) - verify in video
  - Data needed: Option chain with greeks for two expiries; margin calculator
  - Testable: partly | Claim: Net theta falls from -30 to ~0.8 | Clarity: low
- **R1.2** For a hedged long option use the next expiry, not the same-day (0DTE) expiry
  - Type: options | Market: Nifty/Bank Nifty options | Timeframe: expiry-based
  - Entry: At setup choose next available expiry
  - Stop: As per R1.1
  - Exit: At target/stop or before expiry; number not given
  - Conditions: None stated
  - Data needed: Historical option prices for 0DTE vs next expiry
  - Testable: yes | Claim: Next expiry gives the trade time to work | Clarity: medium
- **R1.3** Compute max loss and break-even before entry (corrected formulas): debit call spread max loss = net debit x qty; break-even = lower strike + net debit; max profit = (strike gap - net debit) x qty
  - Type: options | Market: Index options | Timeframe: any
  - Entry: Compute before order
  - Stop: Max loss as computed
  - Exit: Max profit as computed
  - Conditions: Gemini formula '(gap x lot) - net premium' is the credit-spread formula and was wrong here
  - Data needed: Option premiums
  - Testable: yes | Claim: none | Clarity: high

**C. Forecasts to track**
- None

**D. Comment:** Selling a higher strike in the same expiry at the same premium as ATM is impossible; the sold leg is probably a nearer expiry (diagonal), which also explains theta near 0. 'Margin Rs 1' is a notes/transcript error. If it really were a same-expiry vertical with zero net premium there would be no risk and no reward, so the setup must be re-checked in the video.

---

### Video 2: The Amazing 50 EMA & 200 EMA GOLDEN CROSS Strategy Nobody Talks About | Legend Of Crypto | 1yOSg-R0j0s
Useful: YES

**A. Key points**
1. 50 EMA and 200 EMA on the daily chart; the cross marks a trend change (golden cross up, death cross down).
2. No entry on the cross itself; wait for price to retest the crossover zone.
3. Stop at the extreme of the retest candle (low for longs, high for shorts).
4. Exit on the opposite crossover or on trend-reversing news; no fixed target.
5. Shown on Bitcoin; said to work on any market on daily charts; swing/positional, not intraday.
6. Claim: 70-80% accuracy (sample size and period not given).
7. No position size or volume filter given.

**B. Rules**
- **R2.1** Long after golden cross only on retest: 50 EMA crosses above 200 EMA, then price pulls back to the EMA zone (test definition: daily low touches 50 EMA or the 50-200 band) and closes back above
  - Type: swing/positional | Market: Crypto (BTC); any liquid market | Timeframe: Daily
  - Entry: Close of the retest candle (or next open)
  - Stop: Low of retest candle
  - Exit: Opposite (death) cross; optional exit on reversal news
  - Conditions: Golden cross must have occurred first; retest level not defined by speaker
  - Data needed: Daily OHLC; EMA 50/200
  - Testable: yes | Claim: 70-80% accuracy | Clarity: medium
- **R2.2** Short after death cross only on retest: 50 EMA crosses below 200 EMA, price rallies back to the EMA zone and closes back below
  - Type: swing/positional | Market: Crypto (BTC); any liquid market | Timeframe: Daily
  - Entry: Close of the retest candle (or next open)
  - Stop: High of retest candle
  - Exit: Opposite (golden) cross; optional exit on news
  - Conditions: Same as R2.1 mirrored
  - Data needed: Daily OHLC; EMA 50/200
  - Testable: yes | Claim: 70-80% accuracy | Clarity: medium
- **R2.3** Filter test: retest entry vs immediate entry on the 50/200 EMA cross
  - Type: swing/positional | Market: Any | Timeframe: Daily
  - Entry: Variant A: on cross close; Variant B: on retest per R2.1/R2.2
  - Stop: Retest candle extreme (B); number not given for A
  - Exit: Opposite cross
  - Conditions: Compare win rate, avg R, missed trades
  - Data needed: Daily OHLC
  - Testable: yes | Claim: Retest reduces false signals | Clarity: high

**C. Forecasts to track**
- None

**D. Comment:** 'Retest of the crossover level' is ambiguous: the cross is not a price level, so a test proxy (50 EMA touch or 50-200 band) is needed. A 70-80% win rate is unusually high for golden-cross systems, which usually win less often with big winners. With exit only on the opposite cross there is no trailing, so large open profits can be given back.

---

### Video 3: India's Market Rally May Not Signal A New Bull Market: Veteran Investor Shankar Sharma Explains Why | NDTV Profit | 5C7MpcUVdgs
Useful: PARTLY

**A. Key points**
1. View: the current rally is narrow, led by a few large banks; not a new bull market.
2. Cooling AI hype may hurt IT (no trade signal).
3. India is underweight in global EM funds: ~8% allocation vs ~11% market-cap weight.
4. Claim: a month of net FII inflow above Rs 1 lakh crore has historically been followed by a Nifty 50 rise of 13% or more (time window not given).
5. Prefers avoiding the rally leaders (banks, cement, auto) and favouring technology-driven companies.
6. A bullish stance should rest on structural change, not short rallies.

**B. Rules**
- **R3.1** If monthly net FII equity inflow exceeds Rs 1 lakh crore, expect Nifty 50 to rise 13% or more (window not given; Gemini's 'same month' is probably wrong)
  - Type: macro | Market: India - Nifty 50 | Timeframe: Monthly
  - Entry: Buy Nifty at end of qualifying month (test 3/6/12-month windows)
  - Stop: number not given
  - Exit: number not given (test fixed horizons)
  - Conditions: Qualifying months are rare - small sample
  - Data needed: NSDL monthly FPI flows; Nifty monthly closes
  - Testable: yes | Claim: Rise of 13% or more follows | Clarity: medium
- **R3.2** After a narrow rally, avoid rally-leading sectors (banks, cement, auto) and prefer technology-driven companies
  - Type: investing | Market: India equities | Timeframe: Months
  - Entry: Rotate new money away from leaders; number not given for how to rank leaders
  - Stop: number not given
  - Exit: number not given
  - Conditions: Narrow rally (breadth weak); definition number not given
  - Data needed: Sector index returns; breadth data
  - Testable: partly | Claim: none | Clarity: low
- **R3.3** India's EM-fund weight (~8%) moving up toward its ~11% benchmark weight should add flow support / reduce bearish bias
  - Type: macro | Market: India | Timeframe: Quarterly
  - Entry: Bullish bias as gap closes; trigger number not given
  - Stop: number not given
  - Exit: number not given
  - Conditions: Weight gap 8% vs 11%
  - Data needed: EM fund allocation data (EPFR or fund factsheets)
  - Testable: partly | Claim: none | Clarity: low

**C. Forecasts to track**
- Rally is not the start of a new bull market - time frame not given; check against video date (track Nifty breadth and new highs).
- Cooling AI hype may weigh on Indian IT - time frame not given.

**D. Comment:** The Rs 1 lakh crore/13% claim is stated without the number of cases; such months are rare, so the sample is tiny and the forward window is unknown. Recommending technology-driven companies while warning that cooling AI hype hurts IT is a tension unless he means non-IT tech.

---

### Video 4: Why APL Apollo Crashed 29% Despite Tata Steel's Rs 2,301 Offer! | Indian Market Decoded-Hindi | 5_XCr_vaq-c
Useful: PARTLY

**A. Key points**
1. Flows quoted: FII net buy Rs 17,630 cr, DII net buy Rs 6,330 cr (period not given).
2. On 26 Nov FIIs were ~77% short in index futures - speaker reads it as hedging, not a signal.
3. Top gainer 'Jupiter Vagan' (likely Jupiter Wagons; transcript may be wrong) +17.6%; top loser APL Apollo -29%.
4. Tata Steel 'offer' of Rs 2,301.40 for APL Apollo vs market about Rs 1,509: do not treat the offer price as a guaranteed exit.
5. Stabilisation likely if crude softens, banks recover and breadth improves; downside risk if oil stays high and banks stay weak.
6. After a bonus/split the price looks halved; that is not a 50% loss - adjust quantity and cost.

**B. Rules**
- **R4.1** Positioning gauge: when FII short share in index futures reaches ~77% or more, treat as heavily hedged/short positioning (test as contrarian long signal)
  - Type: macro/futures | Market: Nifty index futures | Timeframe: Daily
  - Entry: Test: buy Nifty when FII index-futures long share is 23% or less
  - Stop: number not given
  - Exit: number not given (test 5/10/20-day forward returns)
  - Conditions: Speaker says it is hedging, not a direct signal
  - Data needed: NSE participant-wise OI (FII long/short index futures)
  - Testable: yes | Claim: none (speaker warns it is not a signal) | Clarity: low
- **R4.2** Open-offer caution: do not buy assuming the offer price (Rs 2,301.40 vs ~Rs 1,509 market) will be paid; check conditions and acceptance ratio
  - Type: investing/other | Market: India stocks under open offer | Timeframe: Event
  - Entry: Only after reading offer terms
  - Stop: number not given
  - Exit: number not given
  - Conditions: Offer conditional/partial acceptance
  - Data needed: Offer letter; SEBI filings
  - Testable: partly | Claim: none | Clarity: medium
- **R4.3** Macro regime: crude falling + bank index recovering + advance/decline improving = stabilisation; crude rising + banks weak = downside risk
  - Type: macro | Market: India equities | Timeframe: Weeks
  - Entry: number not given
  - Stop: number not given
  - Exit: number not given
  - Conditions: Thresholds number not given
  - Data needed: Brent; Bank Nifty; NSE advance/decline
  - Testable: partly | Claim: none | Clarity: low

**C. Forecasts to track**
- Market stabilises if crude softens, banks recover and breadth improves; downside persists if oil high and banks weak - conditional, time frame not given.

**D. Comment:** The headline is illogical as stated: a stock falling 29% while a buyer offers ~52% above market suggests the 'offer' is conditional, for a different stake/entity, or misreported - verify before using. FII cash buying alongside ~77% futures shorts is consistent with hedging; the 77% figure is the most usable data point.

---

### Video 5: Why This Investor Puts 85% of His Money in Just 4 Stocks | Kushal Lodha #407 | Kushal Lodha | 5gCJKCeqobg
Useful: PARTLY

**A. Key points**
1. Guest keeps ~85% of his portfolio in 4 stocks and plans to stay invested about 5 years.
2. Operating cash flow matters more than reported profit; negative operating cash flow with a good P&L is a red flag.
3. Track cash flow vs profit continuously; avoid 'story' stocks whose numbers are weak.
4. Screening checks: operating cash flow, cash flow vs tax expense (is tax actually paid in cash in line with reported profit), working-capital health.

**B. Rules**
- **R5.1** Earnings-quality filter: require positive operating cash flow and CFO close to PAT over several years (CFO/PAT threshold number not given)
  - Type: investing | Market: India equities | Timeframe: Annual
  - Entry: Only buy stocks passing filter
  - Stop: number not given
  - Exit: Exit on material cash-flow deterioration; number not given
  - Conditions: Years of history number not given
  - Data needed: Cash-flow statements; P&L
  - Testable: yes | Claim: none | Clarity: medium
- **R5.2** Tax cross-check: compare income tax actually paid (cash-flow statement) with tax expense in P&L; persistent large gap = red flag (gap threshold number not given)
  - Type: investing | Market: India equities | Timeframe: Annual
  - Entry: Filter before buying
  - Stop: number not given
  - Exit: number not given
  - Conditions: None
  - Data needed: Cash-flow statement tax paid; P&L tax expense
  - Testable: yes | Claim: none | Clarity: medium
- **R5.3** Concentrated portfolio: ~85% of capital in 4 stocks passing cash-flow screens, intended holding about 5 years
  - Type: investing | Market: India equities | Timeframe: Years
  - Entry: After screens pass
  - Stop: None given
  - Exit: On material negative cash-flow change (Gemini's 'exit after 5 years' is not what was said)
  - Conditions: High conviction only
  - Data needed: Fundamentals
  - Testable: partly | Claim: none | Clarity: medium

**C. Forecasts to track**
- None

**D. Comment:** Cash-flow vs tax check is a useful forensic test. Gemini's rule 'screen out negative working capital' is wrong as a blanket filter: negative working capital is often a strength (FMCG, retail, platforms paid upfront); the real check is receivables/inventory rising faster than sales. 85% in 4 stocks has no sizing logic.

---

### Video 6: Best Multibagger Stocks to Invest in #ShareMarket | Fundamental Analysis | How to Select Stocks? | Pushkar Raj Thakur: Stock Market Educator | 5gChcFDxZt8
Useful: PARTLY

**A. Key points**
1. Google-Sheet screener on market cap, total assets, current assets, liabilities, debt/equity, CAGR, P/E, P/B.
2. Aim: small market cap relative to assets or growth = potential multibagger.
3. Numeric filters (per notes): market cap > Rs 500 cr; total assets > Rs 1,000 cr; D/E < 2.5 (preferably < 2); current ratio > 1; market cap / total assets < 0.5.
4. P/E low, P/B low, 5-year CAGR high - number not given.
5. No entry timing, stop or target.
6. Notes say numbers were given 'jaise' (for example) - verify they are the speaker's, not Gemini's.

**B. Rules**
- **R6.1** Screen: market cap > Rs 500 cr AND total assets > Rs 1,000 cr AND D/E < 2.5 (pref < 2) AND current ratio > 1 AND market cap/total assets < 0.5
  - Type: investing | Market: India equities (exclude banks/NBFCs) | Timeframe: Annual
  - Entry: Buy shortlist; timing number not given
  - Stop: number not given
  - Exit: number not given
  - Conditions: Exclude financials (asset base makes ratio meaningless)
  - Data needed: Balance sheet; market cap
  - Testable: yes | Claim: Finds multibagger candidates | Clarity: medium
- **R6.2** Rank screen passers by low P/E, low P/B and high 5-year CAGR
  - Type: investing | Market: India equities | Timeframe: Annual
  - Entry: Top-ranked; thresholds number not given
  - Stop: number not given
  - Exit: number not given
  - Conditions: After R6.1
  - Data needed: P/E, P/B, 5y sales/profit CAGR
  - Testable: partly | Claim: none | Clarity: low

**C. Forecasts to track**
- None

**D. Comment:** Market cap < 0.5x total assets mostly finds leveraged or value-trap companies, because total assets include debt-funded assets, and D/E < 2.5 is a loose cap. Financials always pass and must be excluded. No quality filter (ROE, cash flow) - pair with R5.1 or R19.1.

---

### Video 7: Find Perfect Entry and Exit using Multi Timeframe Analysis |Price Action| Price lesson Hindi | Price Lesson हिंदी | 5mzdMWzWUSo
Useful: YES

**A. Key points**
1. 4H for direction, 1H for price behaviour, 15m for entry timing.
2. Trade only when all three timeframes show the same momentum.
3. Long entry: close of a strong bullish 15m candle after price closes above the consolidation high (notes: high of the 4H consolidation).
4. Stop just below the trendline or the low of the 15m consolidation.
5. Target: next 4H swing high or nearest major resistance.
6. If 15m is still bearish, wait for a shift to bullish.
7. For intraday/short swing in Indian stocks or indices.

**B. Rules**
- **R7.1** Multi-timeframe alignment: trade only if 4H, 1H and 15m momentum agree (test proxy: price above/below rising/falling 20 EMA on each; speaker's definition number not given)
  - Type: swing/intraday | Market: India stocks and indices | Timeframe: 4H/1H/15m
  - Entry: Close of strong 15m candle beyond consolidation high (long) / low (short)
  - Stop: Just beyond 15m consolidation low/high or trendline
  - Exit: Next 4H swing high (long) / swing low (short)
  - Conditions: All three TFs aligned
  - Data needed: Intraday OHLC 15m/1H/4H
  - Testable: partly | Claim: none | Clarity: medium
- **R7.2** Do not enter while 15m momentum still opposes; enter on first 15m candle that closes beyond consolidation after the shift
  - Type: swing/intraday | Market: India stocks and indices | Timeframe: 15m
  - Entry: First candle closing above consolidation high after bearish phase (mirror for shorts)
  - Stop: As R7.1
  - Exit: As R7.1
  - Conditions: Higher TFs already aligned
  - Data needed: 15m OHLC
  - Testable: partly | Claim: none | Clarity: medium

**C. Forecasts to track**
- None

**D. Comment:** Not new. 'Momentum', 'strong candle' and 'consolidation' are undefined, so proxies are needed. Entry uses a 4H level but stop a 15m level: if the 4H swing high is close, reward/risk can be poor - add a minimum-R check when testing.

---

### Video 8: Warren Buffett: The Easiest Way To Value Stocks | The Long-Term Investor | 5woO0OmKaJ8
Useful: PARTLY

**A. Key points**
1. Stay inside your circle of competence and know its perimeter.
2. Margin of safety: buy only well below intrinsic value (discount % not given).
3. Prefer businesses with low or negative capital needs (examples: magazines, consumer brands).
4. Diversify across many cheap, margin-of-safety stocks so one failure hurts less (number of stocks not given).
5. Avoid intense competition with no durable advantage.
6. Line about betting against an overconfident investor is vague - likely a misreading.

**B. Rules**
- **R8.1** Margin of safety: buy when price < intrinsic value x (1 - MOS); MOS number not given (Gemini's 30% is invented)
  - Type: investing | Market: Any equities | Timeframe: Years
  - Entry: Price below discounted intrinsic value
  - Stop: None (a lower price raises the margin unless intrinsic value fell)
  - Exit: Price reaches intrinsic value
  - Conditions: Needs intrinsic value model
  - Data needed: Financials; valuation model
  - Testable: partly | Claim: none | Clarity: medium
- **R8.2** Prefer low capital-requirement businesses: low capex/sales and low or negative net working capital (thresholds number not given; Gemini's 0.1 invented)
  - Type: investing | Market: Any equities | Timeframe: Annual
  - Entry: Filter
  - Stop: number not given
  - Exit: If capital intensity rises; number not given
  - Conditions: None
  - Data needed: Capex, sales, working capital
  - Testable: yes | Claim: none | Clarity: medium
- **R8.3** Diversify across many cheap margin-of-safety stocks (basket size number not given; Gemini's ~20 invented)
  - Type: investing | Market: Any equities | Timeframe: Annual
  - Entry: Equal-weight basket
  - Stop: number not given
  - Exit: Sell when price reaches value
  - Conditions: None
  - Data needed: Valuation screen
  - Testable: yes | Claim: none | Clarity: low

**C. Forecasts to track**
- None

**D. Comment:** Gemini added numbers that the video did not give (30%, 0.1, ~20) - removed. Gemini's stop 'sell if price falls to a deeper discount' contradicts margin-of-safety logic. Content is classic Buffett/Graham; nothing new.

---

### Video 9: Breakout Trading Strategy Explained | Advance Price Action & Volume Guide | Price Lesson हिंदी | 69eD8f11Z5g
Useful: YES

**A. Key points**
1. Three breakout types: sideways range, support/resistance, trendline; range and trendline breakouts give the biggest moves (claim).
2. Confirmation: the candle after the breakout candle must close above its high (long) / below its low (short).
3. Stop just below breakout candle low (long) / above high (short).
4. No fixed target; exit on price action or failed retest.
5. Breakout candle volume must be high (above recent average; lookback not given); otherwise treat as fake.
6. Alternative: wait for a retest of the broken level before entry.
7. Near a strong demand zone prefer longs.
8. Trendline breaks: wait for retest + confirming candle.
9. Reversal trades only when trendline break and recent swing break agree, with a high-volume breakout candle.

**B. Rules**
- **R9.1** Confirmation-candle breakout: enter when the candle after a high-volume breakout candle closes beyond the breakout candle's high (long) / low (short)
  - Type: swing/intraday | Market: Any | Timeframe: TF number not given
  - Entry: Close of confirmation candle
  - Stop: Beyond breakout candle low (long) / high (short)
  - Exit: number not given (test 2R or trailing)
  - Conditions: Breakout candle volume > average (lookback number not given; test 20)
  - Data needed: OHLCV
  - Testable: yes | Claim: Low-volume breakouts are fakes | Clarity: medium
- **R9.2** Retest entry: after a high-volume breakout, wait for price to retest the broken level and enter on a confirming close
  - Type: swing/intraday | Market: Any | Timeframe: TF number not given
  - Entry: Close of confirming candle at retest
  - Stop: Beyond breakout candle extreme
  - Exit: number not given
  - Conditions: Volume filter as R9.1
  - Data needed: OHLCV
  - Testable: yes | Claim: none | Clarity: medium
- **R9.3** Trendline reversal: trade only if trendline break + break of latest swing high/low in same direction + high-volume breakout candle; enter after retest and confirming candle
  - Type: swing/intraday | Market: Any | Timeframe: TF number not given
  - Entry: Confirming candle after trendline retest
  - Stop: Beyond breakout candle extreme
  - Exit: number not given
  - Conditions: Trendline drawing subjective
  - Data needed: OHLCV; swing points
  - Testable: partly | Claim: Range and trendline breakouts give biggest moves | Clarity: low

**C. Forecasts to track**
- None

**D. Comment:** R9.1 and R9.2 are competing entries (immediate confirmation vs retest) - test separately; retest-only misses strong breakouts. Timeframe, volume lookback and target are all missing.

---

### Video 10: Iron Condor Adjustment in Hindi | Trade Fas Jaye To Loss Kaise Kam Karein? | Theta Gainers | Theta Gainers | 8pu3cRe8hIQ
Useful: YES

**A. Key points**
1. Iron condor on Nifty using monthly expiry (example: July expiry; levels ~24,000-27,200).
2. Short strikes about 28-30 delta each side (transcript: '30 ... 28 delta ... 19 29 delta' - transcript may be wrong); if put side is further away, move call side up to balance.
3. Wings (bought strikes) example 27,200 upper and '25,50' lower (likely 25,500 - transcript may be wrong).
4. Stop = total loss target about Rs 12,000 (lot count unclear).
5. Exit on SL, TP or 'DT' (likely a days-to-expiry time exit - transcript may be wrong), whichever first; TP and DT values not given.
6. When the put side is tested and IV is rising, never move the call side straight to the put short strike (that makes an iron fly in one step); adjust gradually.
7. Example adjustment: sell call near 25,200 ('56 delta' - transcript may be wrong), buy ~25 delta call hedge (cost Rs 3,000); sell ATM put 25,500; later sell 24,000 put; put side booked Rs 16,000 / earned Rs 8,000.
8. Move from opening day 5.28% = 1,371 points.
9. Backtest example (11 Jun - 13 Jul): a 5% up move cost only ~Rs 1,000; a 5% down move cost ~Rs 4,800-4,900 because VIX/IV spikes on falls.
10. Claim: 'non-regular' falling months are followed by the highest-profit months because IV is higher.
11. Claim: something happens '70% of the time' (what exactly is unclear); recovering to profit after a 6% move is '99.9% impossible'; a 5% gap cannot be managed.
12. Size: practise with 1, 2, 5, 10 lots - not 100.

**B. Rules**
- **R10.1** Monthly Nifty iron condor: sell ~28-30 delta call and put, buy wings further out (example 27,200 / ~25,500); exit at total loss Rs 12,000, TP, or time exit
  - Type: options | Market: Nifty options | Timeframe: Monthly expiry
  - Entry: Sell ~28-30 delta CE and PE; buy wings (wing distance number not given)
  - Stop: Total loss ~Rs 12,000 (per how many lots number not given)
  - Exit: TP number not given; time exit 'DT' number not given
  - Conditions: Avoid oversizing (1-10 lots); 5-6% gap is unmanageable
  - Data needed: Nifty option chain with greeks and IV history
  - Testable: partly | Claim: Exits at SL/TP/DT keep losses small | Clarity: medium
- **R10.2** Adjustment: when put side is tested and IV rising, roll the untested call down in steps, not straight to the put short strike (no instant iron fly); buy a ~25 delta call hedge
  - Type: options | Market: Nifty options | Timeframe: Monthly expiry
  - Entry: Sell new call closer (example 25,200) + buy ~25 delta call
  - Stop: Overall SL Rs 12,000
  - Exit: As R10.1
  - Conditions: IV rising after a fall
  - Data needed: Option chain, IV
  - Testable: partly | Claim: Gradual adjustment loses less | Clarity: low
- **R10.3** Claim test: for equal 5% moves, a down move costs the condor ~4.8-4.9x more than an up move (Rs 4,800-4,900 vs Rs 1,000)
  - Type: options | Market: Nifty options | Timeframe: Monthly
  - Entry: Same condor; compare up vs down months
  - Stop: As R10.1
  - Exit: As R10.1
  - Conditions: Need many 5% months
  - Data needed: Historical Nifty option prices
  - Testable: yes | Claim: Put-side loss ~5x call-side loss | Clarity: medium
- **R10.4** Claim test: the month after a big down month is the most profitable month for condors (higher IV)
  - Type: options | Market: Nifty options | Timeframe: Monthly
  - Entry: Open condor in the month after a down month (size of fall number not given)
  - Stop: As R10.1
  - Exit: As R10.1
  - Conditions: Prior month fell
  - Data needed: Nifty monthly returns; VIX; option prices
  - Testable: yes | Claim: Post-fall months are highest-profit months | Clarity: medium

**C. Forecasts to track**
- None

**D. Comment:** Most useful number: the up/down asymmetry (Rs 1,000 vs ~Rs 4,900 for equal 5% moves) - argues for a wider or smaller put side. The '56 delta' call sale contradicts condor logic and is probably a caption error; TP and time-exit values are missing, and lot count behind Rs 12,000 is unclear.

---

### Video 11: Intraday Trading FULL COURSE For Beginners in Hindi | Intraday Trading Kaise Kare | Stock market | Neeraj joshi | 8t0_xs0399g
Useful: PARTLY

**A. Key points**
1. Intraday (MIS) leverage about 5x: a Rs 989 share can be bought with about one-fifth margin ('Rs 1 7' - transcript may be wrong).
2. Square off by 3:15 PM, 15 minutes before the 3:30 close ('3155' - transcript may be wrong).
3. Intraday short selling allowed; must buy back before close.
4. Uptrend = higher highs + higher lows; downtrend = lower highs + lower lows; equal highs/lows = range.
5. Three lows at the same level = strong support (buy, with conditions not given); repeated rejection at a level = resistance.
6. Trade S/R by reversal at the level or by breakout/breakdown; break below strong support = sell.
7. Mark zones with the parallel-channel tool; trendlines act as dynamic S/R.

**B. Rules**
- **R11.1** Triple-touch support: a level touched 3 times is strong support - buy near it; a break below it is a short signal
  - Type: intraday | Market: India stocks | Timeframe: TF number not given
  - Entry: Buy near level (trigger number not given); short on break below
  - Stop: Stop number not given
  - Exit: number not given
  - Conditions: Touch tolerance number not given
  - Data needed: Intraday OHLC
  - Testable: partly | Claim: none | Clarity: low

**C. Forecasts to track**
- None

**D. Comment:** Beginner course; nothing new. Leverage of 5x multiplies losses 5x; most rupee examples are garbled by captions.

---

### Video 12: LOW RISK Directional NIFTY Option Selling Strategy? | Profit Big?, Lose Small! | THE OPTION SCHOOL | Adrq6tH1lqI
Useful: YES

**A. Key points**
1. Bearish view near all-time high; Nifty spot 26,188.
2. Structure: buy 26,000 PE, sell 25,800 PE (bear put debit spread) + sell 25,600 PE, buy 25,450 PE (lower credit spread) = broken-wing put condor.
3. Target 2-3% return on ~Rs 80,000 margin (Rs 1,600-2,500; 3% of 80,000 is actually Rs 2,400).
4. Max risk about Rs 1,900 per set; stated reward:risk 1:5.7.
5. Expiry 30 Dec (year not stated): loss if Nifty > 25,971 at expiry, profit below.
6. P&L path: Rs 889 (>1%), then 2.4% within 9 days; next day Rs 2,983 (2.8%) after a fall; margin rose slightly.
7. 10 lots: max loss Rs 19,000 on Rs 10 lakh capital.
8. Book profit when gain exceeds 2.5-3% of margin; partial: book half the lots at 2.4%, hold the rest.
9. Even on expiry day the trade still showed ~1%.

**B. Rules**
- **R12.1** Directional broken-wing put condor: buy put just below spot (example 26,000 with spot 26,188), sell put 200 pts lower, sell put 400 pts lower, buy put 550 pts lower
  - Type: options | Market: Nifty options | Timeframe: Expiry-based (entry days before expiry number not given)
  - Entry: Open all 4 legs together; bearish view near ATH
  - Stop: Defined max loss ~Rs 1,900/set (no active stop given)
  - Exit: Book at 2.5-3% of margin; else hold to expiry
  - Conditions: Bearish bias; break-even 25,971 (= 26,000 - ~29 pts net debit)
  - Data needed: Nifty option chain; margin calculator
  - Testable: yes | Claim: Reward:risk 1:5.7; 2.4% in 9 days | Clarity: high
- **R12.2** Profit booking: book 50% of lots at about 2.4% of margin, rest at 2.5-3% or hold
  - Type: options | Market: Nifty options | Timeframe: Expiry-based
  - Entry: As R12.1
  - Stop: As R12.1
  - Exit: 50% at ~2.4%; remainder at 2.5-3% or expiry
  - Conditions: Multiple lots
  - Data needed: Option prices; margin
  - Testable: yes | Claim: none | Clarity: high

**C. Forecasts to track**
- Implied view: Nifty below 25,971 at the 30 Dec expiry (year not stated; spot 26,188 suggests late 2025).

**D. Comment:** 1:5.7 is max profit vs max loss (a ~29-pt debit against ~171 pts max profit at 25,600-25,800), not the 2-3% target, which is only ~0.8-1.3x the risk. Returns are quoted on margin, not on risk. Below 25,450 the lower credit spread caps gains at ~21 pts, so a crash gives only a small profit.

---

### Video 13: Intraday Profit 32,000 | Vwap strategy power | Nifty 50 Trading | Prajwaltrades01 | AmXKcxrVhFU
Useful: PARTLY

**A. Key points**
1. Mark levels on 15m (not 1/2/5m): major resistance 23,200; extra level 23,282 (several touches).
2. Expected gap-up; a break of 23,200 targets 23,450-23,500 first.
3. Entry trigger: VWAP breakout on the 5m Nifty futures chart in the resistance area, then buy a call option.
4. Stop, strike and lot size not given.

**B. Rules**
- **R13.1** Level + futures VWAP breakout: mark resistance on 15m; when a 5m Nifty futures candle breaks above VWAP at/near resistance, buy a call; target next 15m level
  - Type: intraday/options | Market: Nifty (futures chart, call options) | Timeframe: 15m levels / 5m trigger
  - Entry: Buy CE on 5m futures VWAP breakout (strike number not given)
  - Stop: number not given
  - Exit: Next 15m level (example 23,450-23,500)
  - Conditions: Gap-up expected; level with multiple touches (count number not given)
  - Data needed: Nifty futures 5m OHLCV + VWAP; option prices
  - Testable: partly | Claim: none | Clarity: low

**C. Forecasts to track**
- None

**D. Comment:** Using the futures chart for VWAP is correct (index has no volume). No stop, strike or exit rule; essentially a single-day P&L showcase.

---

### Video 14: Breakout Trading Made SIMPLE in 10 Minutes | MambaFx | Bh_blDiokHQ
Useful: PARTLY

**A. Key points**
1. Takes any breakout: resistance, support or trendline, up or down.
2. Prepare levels before 6:30 AM (Pacific = US cash open 9:30 ET) when volume arrives.
3. Timeframes 5m and 15m, sometimes 1m to see the break.
4. A level is valid S/R when many wicks reject it (example: 8 touches).
5. Trades breaks at a specific time on a specific index (US indices).

**B. Rules**
- **R14.1** Opening-volume breakout: mark S/R and trendlines before the cash open; trade the first break after the open in its direction on 5m/15m
  - Type: intraday | Market: US indices (Indian test: 9:15 IST open) | Timeframe: 5m/15m (1m to time)
  - Entry: On break of marked level after open
  - Stop: number not given
  - Exit: number not given
  - Conditions: Level with multiple touches (example 8; minimum number not given)
  - Data needed: Intraday OHLCV
  - Testable: partly | Claim: none | Clarity: low

**C. Forecasts to track**
- None

**D. Comment:** Generic; the only specific element is trading the opening volume window. No stop or target, so a test needs assumed R multiples.

---

### Video 15: 4 BEST Intraday Trading Strategies | Perfect Entry | Intraday Trading For Beginners in Share Market | Neeraj joshi | CdXPfxB08_o
Useful: YES

**A. Key points**
1. Strategy 1 (5m, VWAP + 7 EMA instead of default 9): first 5m candle (9:15-9:20) green, VWAP passes through it, 7 EMA below price = long setup.
2. Entry on break of first candle high; stop slightly below its low; target 2x stop or trailing stop.
3. Bearish mirror: first candle red, VWAP through it, 7 EMA above price; short/buy put on break of low; stop above high; target 2x stop, trailing, or when price closes back above the EMA.
4. Only one trade per day with this method; claimed high win chance (number not given).
5. Strategy 2 (horizontal level): enter on candle close beyond the level; stop beyond the breakout candle (or beyond range edge if candles are tiny); target 2x stop (12 pts stop -> 24 pts; 10 -> 20).
6. Volume must be above its moving average (period not given) or breakouts are often fake.
7. Avoid entry when the breakout candle is very large (half the move done, stop too wide).
8. Timeframes: 5m/15m intraday; 1H/1D swing; 1m gives more fake signals.
9. Strategy 3: 50 EMA crossing above 200 EMA = buy, below = sell, confirmed by rising volume.
10. (Strategy 4 cut off in transcript.)

**B. Rules**
- **R15.1** First-5m VWAP + 7 EMA: first candle green, VWAP inside it, 7 EMA below price -> buy break of its high (mirror for short)
  - Type: intraday | Market: NSE stocks / options | Timeframe: 5m
  - Entry: Buy-stop above first 5m candle high (sell-stop below low)
  - Stop: Slightly beyond the opposite end of the first candle
  - Exit: 2x stop, trailing stop, or close back across 7 EMA
  - Conditions: Only one trade/day
  - Data needed: 5m OHLCV; VWAP; EMA 7
  - Testable: yes | Claim: High chance of profit (number not given) | Clarity: high
- **R15.2** Range break with volume: enter after a candle closes beyond a horizontal level with volume above its moving average
  - Type: intraday | Market: NSE stocks / indices | Timeframe: 5m/15m
  - Entry: Next candle after breakout close
  - Stop: Beyond breakout candle (or range edge if candles tiny)
  - Exit: 2x stop (e.g. 12->24 pts)
  - Conditions: Skip if breakout candle very large (size number not given); volume MA period number not given
  - Data needed: OHLCV
  - Testable: yes | Claim: Volume above MA makes breakouts sustain | Clarity: medium
- **R15.3** 50/200 EMA crossover with rising volume: 50 above 200 = buy; below = sell
  - Type: intraday/swing | Market: Any | Timeframe: 5m/15m intraday; 1H/1D swing
  - Entry: On cross with volume rise
  - Stop: number not given
  - Exit: number not given
  - Conditions: Volume rising number not given
  - Data needed: OHLCV; EMA 50/200
  - Testable: yes | Claim: none | Clarity: medium

**C. Forecasts to track**
- None

**D. Comment:** Strategy 1's 'VWAP passes through the first candle' is almost always true for the first bar (its VWAP sits inside its range), so it is not a real filter; V20's screener version (open < VWAP < close) is better. Here the EMA must be below price, in V20 below VWAP - test both.

---

### Video 16: Master Scalping || How to work on small Stop loss || ~ Mayank Raj | The Trade Room | DsZ0mYyQXec
Useful: PARTLY

**A. Key points**
1. Use the 15m chart to judge whether buyers or sellers dominate; trade only with the dominant side.
2. After a gap-up wait for a pullback; find the buyer zone on the 1m chart and scalp from there.
3. Example: Nifty 20,700 CE bought ~97.7 with stop 94 (~3.7 pts) via cover order; 20 lots (1,000 qty, lot 50).
4. Trail stop to the low of a strong 1m bullish candle (the 2:34 candle).
5. Added 20 more lots at ~98 with stop 96 (2,000 qty total).
6. Target 1:3 reward:risk; move stop to cost once the local high breaks; booked ~104 (price later hit 112-113 - no regret, follow rules).
7. Time ~2:34-2:43 PM; planned a 3 PM 'zero-hero' trade but found no setup by 3:08.
8. Margin used ~Rs 97,000 (about Rs 2 lakh total).

**B. Rules**
- **R16.1** 15m bias + 1m pullback scalp: with 15m buyer dominance, wait for pullback, buy near-ATM call on a 1m bullish candle at the buyer zone; stop at that candle's low; target 3R; stop to cost after prior high breaks
  - Type: intraday/options scalping | Market: Nifty options | Timeframe: 15m bias / 1m entry
  - Entry: Buy CE on 1m bullish candle at pullback zone
  - Stop: Low of 1m signal candle (example 2-4 option pts)
  - Exit: 3R target; trail to cost after prior high break
  - Conditions: 15m dominance (definition number not given); may add equal size if stop can be raised
  - Data needed: 1m option + index OHLC
  - Testable: partly | Claim: none | Clarity: medium

**C. Forecasts to track**
- None

**D. Comment:** 2-4 point stops on 2,000 qty are very sensitive to spread and slippage; 'dominance' is undefined. Adding size and tightening the stop on the add is the only unusual element. Broker promotion excluded.

---

### Video 17: Warren Buffett on The David Rubenstein Show - Nov. 2, 2016 | David Rubenstein | E-BBfZ8NIHs
Useful: PARTLY

**A. Key points**
1. 1973: the whole Washington Post Co. was valued at ~$80 million while owning the paper, 4 large TV stations, Newsweek and other assets, with almost no debt - buy when market value is far below asset value.
2. Reads annual reports routinely and values businesses himself.
3. Can judge within 2-3 minutes whether a deal is likely; makes fast cash offers (example: $100/share offer, contract signed within a weekend).
4. A large acquisition funded with ~$32-33 billion cash plus ~$4 billion debt (company not named in transcript).
5. Bought 80% of a company for $4 billion, later the remaining 20% (company not named in transcript).
6. Macro: US growth ~2% recently; with population growth slightly under 1%, per-capita GDP adds about $18-19k over 25 years; people 20 years later will live far better.

**B. Rules**
- **R17.1** Sum-of-parts discount: buy when market cap is far below a conservative value of owned assets and debt is near zero
  - Type: investing | Market: Any equities | Timeframe: Years
  - Entry: Market cap < asset value (discount number not given)
  - Stop: number not given
  - Exit: number not given
  - Conditions: Debt near zero
  - Data needed: Segment/asset values; balance sheet
  - Testable: partly | Claim: none | Clarity: low

**C. Forecasts to track**
- (Nov 2016) US real growth around 2%/year; per-capita GDP up ~$18-19k over 25 years (by ~2041).
- (Nov 2016) Americans will live far better in 20 years (by ~2036) - qualitative.

**D. Comment:** Mostly biography and opinion; the Washington Post example is the only investing lesson and is already well known. The GDP forecast is trackable against BEA data.

---

### Video 18: Intraday Trading Strategies | Pivot Point Trading Strategy | CPR Trading Strategy | Neeraj joshi | F1S6OF5LFV8
Useful: YES

**A. Key points**
1. Pivot P = (previous high + low + close)/3; weekly/monthly use previous week/month; R1-R3 and S1-S3 around it.
2. Open above P = bullish day bias; below P = bearish.
3. Long when price is between P and R1: target 1 = R1, target 2 = R2; short between P and S1: target 1 = S1, target 2 = S2.
4. Above R2 = overbought: no fresh longs or targets beyond R2; below S2 = oversold: no fresh shorts.
5. CPR (top, pivot, bottom lines): wide CPR (lines clearly apart) = sideways day, avoid; narrow CPR (lines almost merge) = trending day.
6. Virgin CPR (price never touched it) - extend to next day; it acts as strong S/R.
7. Price returning to the previous day's CPR reversed there (resistance).
8. Still gives fake signals; combine with price action/candles.

**B. Rules**
- **R18.1** Narrow CPR + open vs pivot: if CPR is narrow and open > P go long (T1 R1, T2 R2); if open < P go short (T1 S1, T2 S2)
  - Type: intraday | Market: India stocks/indices | Timeframe: Daily levels; 5-15m execution
  - Entry: At/after open in bias direction (trigger number not given)
  - Stop: number not given (test: other side of CPR)
  - Exit: T1 R1/S1, T2 R2/S2
  - Conditions: CPR width threshold number not given (test percentile of width/price)
  - Data needed: Previous-day OHLC; intraday OHLC
  - Testable: yes | Claim: Narrow CPR = trending day | Clarity: medium
- **R18.2** Wide CPR = expected sideways day: no directional trade
  - Type: intraday | Market: India stocks/indices | Timeframe: Daily
  - Entry: None
  - Stop: None
  - Exit: None
  - Conditions: Width threshold number not given
  - Data needed: Previous-day OHLC
  - Testable: yes | Claim: Wide CPR = sideways day | Clarity: medium
- **R18.3** No fresh longs above R2 and no fresh shorts below S2 (reversal risk)
  - Type: intraday | Market: India stocks/indices | Timeframe: Daily levels
  - Entry: Filter
  - Stop: -
  - Exit: -
  - Conditions: None
  - Data needed: Pivot levels
  - Testable: yes | Claim: Reversal likely beyond R2/S2 | Clarity: medium
- **R18.4** Virgin CPR: if price never touched the day's CPR, extend it to the next day as strong S/R
  - Type: intraday | Market: India stocks/indices | Timeframe: Daily
  - Entry: Fade first test next day (test)
  - Stop: number not given
  - Exit: number not given
  - Conditions: CPR untouched whole day
  - Data needed: Intraday OHLC
  - Testable: yes | Claim: Virgin CPR acts as strong S/R | Clarity: medium

**C. Forecasts to track**
- None

**D. Comment:** Classic material; the key missing number is the CPR width that separates 'narrow' from 'wide', and no stop is given anywhere. CPR line formulas (BC = (H+L)/2, TC = 2P - BC) are standard but were not stated.

---

### Video 19: Multibagger Small Cap Stocks for Next 10 Years? | Markets Decoded | Grow With Abhii | FOwBR3nlDj8
Useful: YES

**A. Key points**
1. Claim: when retail starts building positions, the stock often crashes ~30% from its all-time high.
2. Screen: operating profit margin > 10%; ROE > 15%; promoter holding about 50% or more; pledged shares minimal; 5-year sales CAGR > 10%; 5-year profit CAGR > 15%; FII and DII holding in a building phase (rising).
3. Themes: water treatment (government focus; reuse of water around data centres); medical device exports (market-size/export limits).
4. Working-capital logic: money stuck in working capital cannot compound (FD 6% example).
5. Risk example: product mix not growing cash flow.
6. Example valuations: one stock P/E 81.1, another P/E 9.2; DIIs trimmed in one; promoter stake healthy (names not in transcript).

**B. Rules**
- **R19.1** Small-cap quality screen: OPM > 10%, ROE > 15%, promoter about 50% or more, minimal pledge, 5y sales CAGR > 10%, 5y profit CAGR > 15%, FII+DII holding rising
  - Type: investing | Market: India small caps | Timeframe: Annual/quarterly
  - Entry: Buy passing stocks (timing number not given)
  - Stop: number not given
  - Exit: number not given
  - Conditions: Pledge threshold number not given; 'rising' = QoQ increase (test)
  - Data needed: Financials; shareholding pattern
  - Testable: yes | Claim: Multibagger candidates for 10 years | Clarity: high
- **R19.2** Entry timing: buy screen passers after a ~30% fall from all-time high
  - Type: investing | Market: India small caps | Timeframe: Months
  - Entry: Price 30% below ATH
  - Stop: number not given
  - Exit: number not given
  - Conditions: Pass R19.1
  - Data needed: Price history
  - Testable: yes | Claim: Stocks fall ~30% from ATH as retail enters | Clarity: medium
- **R19.3** Theme watchlist: water treatment (data-centre reuse) and medical device exports
  - Type: investing | Market: India equities | Timeframe: Years
  - Entry: number not given
  - Stop: number not given
  - Exit: number not given
  - Conditions: None
  - Data needed: Order books; sector data
  - Testable: no | Claim: Water treatment is a big current theme | Clarity: low

**C. Forecasts to track**
- Water treatment and medical-device exports to grow as themes in India - time frame ~10 years (from title).

**D. Comment:** Thresholds are standard but clean and fully testable. The 30%-crash-on-retail-entry claim is anecdotal. No valuation cap - one example passes quality at P/E 81.1.

---

### Video 20: Intraday Trading Strategies | 9.20 am Intraday Strategy - VWAP + MA Strategy | Neeraj joshi | GXSNSC3LHZY
Useful: YES

**A. Key points**
1. First check whether Nifty opened gap-up (bullish) or gap-down (bearish).
2. 5m chart with VWAP and 7-period EMA.
3. Long conditions: first 5m candle (9:15-9:20) green; VWAP inside that candle; 7 EMA below VWAP.
4. At 9:20 draw lines at the first candle high and low; buy when any later candle breaks the high; stop = first candle low.
5. No fixed target - trail. Example Adani Ports: buy Rs 893, stop Rs 885; move stop to Rs 893 (cost) as price rises (trigger not clear); at Rs 905 stop Rs 900; at Rs 910 stop Rs 905 ('95' - transcript may be wrong).
6. Short: Nifty gap-down/bearish; first candle red; VWAP inside the body; 7 EMA above VWAP; short on break of low; stop = first candle high.
7. Screener filters: first 5m close > open; first 5m open < VWAP; first 5m close > VWAP.
8. Only one trade per day.

**B. Rules**
- **R20.1** 9:20 long: Nifty gap-up; first 5m candle green with open < VWAP < close; 7 EMA < VWAP -> buy break of first candle high
  - Type: intraday | Market: NSE stocks | Timeframe: 5m
  - Entry: Buy-stop at first 5m candle high after 9:20
  - Stop: First 5m candle low
  - Exit: Trailing stop (example: to cost, then ~Rs 5 below each new high step); no fixed target
  - Conditions: Nifty gap-up (gap size number not given)
  - Data needed: 5m OHLCV; VWAP; EMA 7; Nifty open vs previous close
  - Testable: yes | Claim: none | Clarity: high
- **R20.2** 9:20 short: Nifty gap-down; first 5m candle red with open > VWAP > close; 7 EMA > VWAP -> short break of first candle low
  - Type: intraday | Market: NSE stocks | Timeframe: 5m
  - Entry: Sell-stop at first 5m candle low after 9:20
  - Stop: First 5m candle high
  - Exit: Trailing stop; no fixed target
  - Conditions: Nifty gap-down (gap size number not given)
  - Data needed: 5m OHLCV; VWAP; EMA 7
  - Testable: yes | Claim: none | Clarity: high

**C. Forecasts to track**
- None

**D. Comment:** The screener form (open below VWAP, close above) is the meaningful filter; 'VWAP inside the candle' alone is nearly always true on bar 1. At 9:20 the 7 EMA is mostly previous-day candles. Gap size threshold and trailing trigger are not given.

---

### Video 21: Candle Range Strategy समझो बिलकुल आसान तरीके से! Intraday Strategy by Priyank Sharma | HOLD with Priyank | HqkQjPZyplM
Useful: YES

**A. Key points**
1. Range = first 15m candle (9:15-9:30) high/low; setup appears within the first ~30 minutes.
2. Better when the first 15m candle is bigger than an average candle (how much not given).
3. Execute on 5m (or 3m/1m); range can also use 30m/1H/3H/daily - bigger range = fewer setups (15m: 1-2 setups/week; daily candle: once in 20-50 days).
4. Breakout: never on one candle - first a close beyond the range, then the next candle trades beyond that candle's high (long) -> entry; stop below breakout candle low.
5. Target 1 at least 1.5R ('1.5 आवर' = 1.5R - transcript may be wrong) or the range-side high/low; target 2 previous-day high/low, higher-TF level or liquidity.
6. Fakeout: a candle closes above range high then closes back inside -> wait for the first low formed after re-entry; short on its break; stop slightly above fakeout high; T1 1.5R; T2 left-side higher-TF low (mirror for range low).
7. Example target 22,498 (Nifty).
8. Beginners: stick to one execution timeframe.

**B. Rules**
- **R21.1** First-15m range breakout: candle closes beyond range high, next candle breaks its high -> long (mirror for range low)
  - Type: intraday | Market: Nifty / NSE stocks | Timeframe: 15m range; 5m (3m/1m) execution
  - Entry: Break of the breakout candle's high (2-candle confirmation)
  - Stop: Below breakout candle low
  - Exit: T1 >= 1.5R; T2 previous-day high / HTF level
  - Conditions: First 15m candle larger than average (size number not given)
  - Data needed: Intraday OHLC; previous-day levels
  - Testable: yes | Claim: 15m version gives 1-2 setups/week | Clarity: high
- **R21.2** First-15m range fakeout: candle closes above range high then closes back inside -> short on break of the first low after re-entry (mirror below range low)
  - Type: intraday | Market: Nifty / NSE stocks | Timeframe: 15m range; 5m execution
  - Entry: Break of first swing low after re-entry
  - Stop: Slightly above fakeout high
  - Exit: T1 1.5R; T2 left-side HTF low / range low
  - Conditions: Fakeout = close outside then close back inside
  - Data needed: Intraday OHLC
  - Testable: yes | Claim: none | Clarity: high

**C. Forecasts to track**
- None

**D. Comment:** Clear and mechanical; the fakeout leg is the less common part. Preferring a large first candle is the opposite of V24's 'narrow ORB' preference - test both splits.

---

### Video 22: VWAP + 9 EMA + 21 EMA Strategy: 5-Minute Intraday Setup | SAHI | Hwq7wsAHjZo
Useful: YES

**A. Key points**
1. 5m chart with VWAP, 9 EMA (fast) and 21 EMA (slow).
2. Long: price above VWAP and 9 EMA crosses above 21 EMA; short: price below VWAP and 9 crosses below 21.
3. Enter only when both indicators agree; wait one more candle to confirm price does not move back across VWAP.
4. Stop just beyond the signal candle; target 1:2; optional trailing stop (1-point trail moves stop 1 point per 1 point favourable).
5. Options: the conditions must hold on both the underlying and the option's own 5m chart (for put buying: put chart above VWAP with bullish 9/21 cross); if only the underlying qualifies, no trade.

**B. Rules**
- **R22.1** VWAP + 9/21 EMA: long when price > VWAP and 9 EMA crosses above 21; short when price < VWAP and 9 crosses below 21; enter after one confirming candle
  - Type: intraday | Market: Nifty / stocks | Timeframe: 5m
  - Entry: After next candle confirms price stays on same side of VWAP
  - Stop: Just beyond signal candle
  - Exit: 2R; optional trailing
  - Conditions: Both indicators agree
  - Data needed: 5m OHLCV; VWAP; EMA 9/21
  - Testable: yes | Claim: none | Clarity: high
- **R22.2** Option dual-chart filter: buy an option only if R22.1 conditions hold on both the underlying chart and the option premium chart
  - Type: options | Market: Nifty options | Timeframe: 5m
  - Entry: Buy CE/PE when both charts qualify
  - Stop: Just beyond signal candle on option chart
  - Exit: 2R; trailing
  - Conditions: Underlying and option charts both meet conditions
  - Data needed: 5m option OHLCV + VWAP
  - Testable: yes | Claim: High-probability setup when both agree | Clarity: medium

**C. Forecasts to track**
- None

**D. Comment:** The dual-chart filter for options is worth testing. EMA crosses plus VWAP lag and whipsaw on sideways days; no range/ADX filter. Broker promotion excluded.

---

### Video 23: The Best 5-Minute Scalping Strategy (Simple & Profitable) | Tanisha Garg | KjPH6Fv1T6M
Useful: YES

**A. Key points**
1. 5m chart, 20-period EMA.
2. Long step 1: a green candle closes from below to above the 20 EMA.
3. Step 2: within the next 2 candles, a red candle that still closes above the EMA.
4. Step 3: enter immediately when price breaks that red candle's high (not on close).
5. Stop = EMA level at entry (or a candle close below the EMA); target 1:3.
6. Short mirror: red candle closes from above to below EMA; within next 2 candles a green candle closing below EMA; enter on break of its low; stop at EMA; target 1:3.
7. No trade if the pullback candle closes beyond the EMA or the trigger is not hit before price closes back beyond the EMA.

**B. Rules**
- **R23.1** 20 EMA reclaim + pullback trigger: green candle closes above 20 EMA from below; within next 2 candles a red candle closes still above EMA; buy on break of red candle high (mirror for shorts)
  - Type: intraday scalping | Market: Any liquid instrument (Nifty, stocks) | Timeframe: 5m
  - Entry: Buy-stop at pullback candle high (sell-stop at low for shorts)
  - Stop: EMA value at entry / candle close beyond EMA
  - Exit: 3R
  - Conditions: Pullback candle must close on the trend side of EMA; setup valid 2 candles
  - Data needed: 5m OHLC; EMA 20
  - Testable: yes | Claim: none | Clarity: high

**C. Forecasts to track**
- None

**D. Comment:** Clean and fully mechanical. A 3R target with an EMA stop probably means a low win rate - test win rate and expectancy. The speaker once says '15 minute' while the title says 5 minutes.

---

### Video 24: ORB + VWAP Trading Strategy in Hindi | Simple Intraday Setup for Nifty & Bank Nifty | Ecom Udaan | Kq3d-BemmRI
Useful: YES

**A. Key points**
1. ORB = first 15m high/low (or three 5m candles, 9:15-9:30); trade on 1m/3m/5m.
2. Use only when: strong open, clear ORB, VWAP respected; a narrow ORB is preferred.
3. ADX filter: no entry if ADX < 20 (example 13 = no trade; ADX period not given).
4. Long: candle closes above ORB high AND above VWAP; VWAP sloping up; check volume. Stop below ORB low/15m candle or at VWAP. Minimum reward:risk 1:2 ('12' = 1:2 - transcript may be wrong); trail at previous candle high/low.
5. Long early exit: strong red candle closes below VWAP; failed ORB retest; price stretched far from VWAP (distance not given).
6. Short: close below ORB low with a volume spike; enter below confirmation candle low; stop at VWAP; target previous support or 1:2; exit on strong green candle above VWAP or failed retest.
7. Risk 1-1.5% of capital per trade; stop for the day after 2 consecutive stop-losses.
8. If in doubt about two conditions, exit.

**B. Rules**
- **R24.1** ORB15 + VWAP long: 5m candle closes above first-15m high and above rising VWAP, ADX >= 20 -> long (short mirror below ORB low with volume spike)
  - Type: intraday | Market: Nifty / Bank Nifty | Timeframe: 15m range; 1-5m execution
  - Entry: Close above ORB high and VWAP (short: below low of confirmation candle)
  - Stop: Below ORB low or at VWAP (short: VWAP)
  - Exit: Minimum 2R; trail previous candle; early exit on strong opposite candle across VWAP or failed retest
  - Conditions: ADX >= 20 (period number not given); VWAP slope; volume spike (size number not given)
  - Data needed: Intraday OHLCV; VWAP; ADX
  - Testable: yes | Claim: High success probability (number not given) | Clarity: high
- **R24.2** Daily risk cap: 1-1.5% of capital risk per trade; stop trading for the day after 2 consecutive stop-losses
  - Type: other | Market: Any intraday | Timeframe: Daily
  - Entry: -
  - Stop: 2 consecutive SL = stop for day
  - Exit: -
  - Conditions: None
  - Data needed: Trade log
  - Testable: yes | Claim: none | Clarity: high

**C. Forecasts to track**
- None

**D. Comment:** The ADX >= 20 sideways filter and the 2-loss daily cut-off are concrete and testable. Stop choice ('ORB low or VWAP') is ambiguous - test both. 'Narrow ORB preferred' conflicts with V21's large-first-candle preference.

---

### Video 25: Sirf 1 Habit aur 21 Days - आपकी पूरी ट्रेडिंग बदल जाएगी | Trading Psychology Secret! | Stock Will | MpZBIseUUlg
Useful: NO - Generic psychology (stick to one exit method, journal 5 min nightly / 30 min Sunday); only numbers are 1:3 RR, 21 days and an untestable 'accuracy +70%' claim.

---

## 1. Top 10 most promising rules
1. **R20.1/R20.2 (V20)** - 9:20 first-5m candle with open < VWAP < close + gap filter is fully mechanical and screener-ready.
2. **R21.1/R21.2 (V21)** - First-15m range breakout and fakeout with 2-candle confirmation and 1.5R target - clear entries, stops and targets.
3. **R24.1 (V24)** - ORB15 + VWAP with ADX >= 20 sideways filter - adds a concrete regime filter missing from most ORB rules.
4. **R18.1/R18.2 (V18)** - CPR width as trend/sideways day filter - simple to compute daily; only the width threshold needs optimising.
5. **R23.1 (V23)** - 20 EMA reclaim + pullback-candle break with EMA stop and 3R - every step is defined.
6. **R22.2 (V22)** - Requiring the option premium chart to confirm the underlying signal is an unusual, cheap-to-test filter for option buyers.
7. **R10.3/R10.4 (V10)** - Quantified condor skew (5% down move ~5x costlier than 5% up) and post-fall-month claim - directly testable with option history.
8. **R2.3 (V2)** - Retest vs immediate golden-cross entry - a clean A/B test of a widely used signal with a 70-80% accuracy claim to check.
9. **R19.1 (V19)** - Small-cap screen with all thresholds given (OPM 10, ROE 15, promoter 50, 10/15% CAGR, rising FII/DII) - easy to backtest.
10. **R3.1 (V3)** - Monthly FII inflow > Rs 1 lakh crore -> Nifty +13% claim is cheap to verify with NSDL data, even if the sample is small.

## 2. CSV

```csv
packet,video_id,title,rule,type,market,timeframe,entry,stop,exit,conditions,data_needed,testable,claim,clarity
Packet_2026-12-04_14,0C5KK_Pwvz0,Option Buying Hedging Strategy in Hindi - How to Hedge Bank Nifty Option Buying?,R1.1: Theta-neutral hedged call buy: buy ATM call and sell a higher-strike call of about equal premium so net premium and net theta are about 0,options,Nifty options (title says Bank Nifty),multi-day; next expiry,Buy ATM CE (example 23750 @ ~205) + sell higher CE (example 23850) with near-equal premium,"Exit both legs at pre-computed max loss (stated Rs 5,000-8,000 for 2 lots x 25); exact level number not given",Close both legs together at target or stop; target number not given,Equal premium at a higher strike is only possible if the sold leg is a nearer expiry (calendar/diagonal) - verify in video,Option chain with greeks for two expiries; margin calculator,partly,Net theta falls from -30 to ~0.8,low
Packet_2026-12-04_14,0C5KK_Pwvz0,Option Buying Hedging Strategy in Hindi - How to Hedge Bank Nifty Option Buying?,"R1.2: For a hedged long option use the next expiry, not the same-day (0DTE) expiry",options,Nifty/Bank Nifty options,expiry-based,At setup choose next available expiry,As per R1.1,At target/stop or before expiry; number not given,None stated,Historical option prices for 0DTE vs next expiry,yes,Next expiry gives the trade time to work,medium
Packet_2026-12-04_14,0C5KK_Pwvz0,Option Buying Hedging Strategy in Hindi - How to Hedge Bank Nifty Option Buying?,R1.3: Compute max loss and break-even before entry (corrected formulas): debit call spread max loss = net debit x qty; break-even = lower strike + net debit; max profit = (strike gap - net debit) x qty,options,Index options,any,Compute before order,Max loss as computed,Max profit as computed,Gemini formula '(gap x lot) - net premium' is the credit-spread formula and was wrong here,Option premiums,yes,none,high
Packet_2026-12-04_14,1yOSg-R0j0s,The Amazing 50 EMA & 200 EMA GOLDEN CROSS Strategy Nobody Talks About,"R2.1: Long after golden cross only on retest: 50 EMA crosses above 200 EMA, then price pulls back to the EMA zone (test definition: daily low touches 50 EMA or the 50-200 band) and closes back above",swing/positional,Crypto (BTC); any liquid market,Daily,Close of the retest candle (or next open),Low of retest candle,Opposite (death) cross; optional exit on reversal news,Golden cross must have occurred first; retest level not defined by speaker,Daily OHLC; EMA 50/200,yes,70-80% accuracy,medium
Packet_2026-12-04_14,1yOSg-R0j0s,The Amazing 50 EMA & 200 EMA GOLDEN CROSS Strategy Nobody Talks About,"R2.2: Short after death cross only on retest: 50 EMA crosses below 200 EMA, price rallies back to the EMA zone and closes back below",swing/positional,Crypto (BTC); any liquid market,Daily,Close of the retest candle (or next open),High of retest candle,Opposite (golden) cross; optional exit on news,Same as R2.1 mirrored,Daily OHLC; EMA 50/200,yes,70-80% accuracy,medium
Packet_2026-12-04_14,1yOSg-R0j0s,The Amazing 50 EMA & 200 EMA GOLDEN CROSS Strategy Nobody Talks About,R2.3: Filter test: retest entry vs immediate entry on the 50/200 EMA cross,swing/positional,Any,Daily,Variant A: on cross close; Variant B: on retest per R2.1/R2.2,Retest candle extreme (B); number not given for A,Opposite cross,"Compare win rate, avg R, missed trades",Daily OHLC,yes,Retest reduces false signals,high
Packet_2026-12-04_14,5C7MpcUVdgs,India's Market Rally May Not Signal A New Bull Market: Veteran Investor Shankar Sharma Explains Why,"R3.1: If monthly net FII equity inflow exceeds Rs 1 lakh crore, expect Nifty 50 to rise 13% or more (window not given; Gemini's 'same month' is probably wrong)",macro,India - Nifty 50,Monthly,Buy Nifty at end of qualifying month (test 3/6/12-month windows),number not given,number not given (test fixed horizons),Qualifying months are rare - small sample,NSDL monthly FPI flows; Nifty monthly closes,yes,Rise of 13% or more follows,medium
Packet_2026-12-04_14,5C7MpcUVdgs,India's Market Rally May Not Signal A New Bull Market: Veteran Investor Shankar Sharma Explains Why,"R3.2: After a narrow rally, avoid rally-leading sectors (banks, cement, auto) and prefer technology-driven companies",investing,India equities,Months,Rotate new money away from leaders; number not given for how to rank leaders,number not given,number not given,Narrow rally (breadth weak); definition number not given,Sector index returns; breadth data,partly,none,low
Packet_2026-12-04_14,5C7MpcUVdgs,India's Market Rally May Not Signal A New Bull Market: Veteran Investor Shankar Sharma Explains Why,R3.3: India's EM-fund weight (~8%) moving up toward its ~11% benchmark weight should add flow support / reduce bearish bias,macro,India,Quarterly,Bullish bias as gap closes; trigger number not given,number not given,number not given,Weight gap 8% vs 11%,EM fund allocation data (EPFR or fund factsheets),partly,none,low
Packet_2026-12-04_14,5_XCr_vaq-c,"Why APL Apollo Crashed 29% Despite Tata Steel's Rs 2,301 Offer!","R4.1: Positioning gauge: when FII short share in index futures reaches ~77% or more, treat as heavily hedged/short positioning (test as contrarian long signal)",macro/futures,Nifty index futures,Daily,Test: buy Nifty when FII index-futures long share is 23% or less,number not given,number not given (test 5/10/20-day forward returns),"Speaker says it is hedging, not a direct signal",NSE participant-wise OI (FII long/short index futures),yes,none (speaker warns it is not a signal),low
Packet_2026-12-04_14,5_XCr_vaq-c,"Why APL Apollo Crashed 29% Despite Tata Steel's Rs 2,301 Offer!","R4.2: Open-offer caution: do not buy assuming the offer price (Rs 2,301.40 vs ~Rs 1,509 market) will be paid; check conditions and acceptance ratio",investing/other,India stocks under open offer,Event,Only after reading offer terms,number not given,number not given,Offer conditional/partial acceptance,Offer letter; SEBI filings,partly,none,medium
Packet_2026-12-04_14,5_XCr_vaq-c,"Why APL Apollo Crashed 29% Despite Tata Steel's Rs 2,301 Offer!",R4.3: Macro regime: crude falling + bank index recovering + advance/decline improving = stabilisation; crude rising + banks weak = downside risk,macro,India equities,Weeks,number not given,number not given,number not given,Thresholds number not given,Brent; Bank Nifty; NSE advance/decline,partly,none,low
Packet_2026-12-04_14,5gCJKCeqobg,Why This Investor Puts 85% of His Money in Just 4 Stocks | Kushal Lodha #407,R5.1: Earnings-quality filter: require positive operating cash flow and CFO close to PAT over several years (CFO/PAT threshold number not given),investing,India equities,Annual,Only buy stocks passing filter,number not given,Exit on material cash-flow deterioration; number not given,Years of history number not given,Cash-flow statements; P&L,yes,none,medium
Packet_2026-12-04_14,5gCJKCeqobg,Why This Investor Puts 85% of His Money in Just 4 Stocks | Kushal Lodha #407,R5.2: Tax cross-check: compare income tax actually paid (cash-flow statement) with tax expense in P&L; persistent large gap = red flag (gap threshold number not given),investing,India equities,Annual,Filter before buying,number not given,number not given,None,Cash-flow statement tax paid; P&L tax expense,yes,none,medium
Packet_2026-12-04_14,5gCJKCeqobg,Why This Investor Puts 85% of His Money in Just 4 Stocks | Kushal Lodha #407,"R5.3: Concentrated portfolio: ~85% of capital in 4 stocks passing cash-flow screens, intended holding about 5 years",investing,India equities,Years,After screens pass,None given,On material negative cash-flow change (Gemini's 'exit after 5 years' is not what was said),High conviction only,Fundamentals,partly,none,medium
Packet_2026-12-04_14,5gChcFDxZt8,Best Multibagger Stocks to Invest in #ShareMarket | Fundamental Analysis | How to Select Stocks?,"R6.1: Screen: market cap > Rs 500 cr AND total assets > Rs 1,000 cr AND D/E < 2.5 (pref < 2) AND current ratio > 1 AND market cap/total assets < 0.5",investing,India equities (exclude banks/NBFCs),Annual,Buy shortlist; timing number not given,number not given,number not given,Exclude financials (asset base makes ratio meaningless),Balance sheet; market cap,yes,Finds multibagger candidates,medium
Packet_2026-12-04_14,5gChcFDxZt8,Best Multibagger Stocks to Invest in #ShareMarket | Fundamental Analysis | How to Select Stocks?,"R6.2: Rank screen passers by low P/E, low P/B and high 5-year CAGR",investing,India equities,Annual,Top-ranked; thresholds number not given,number not given,number not given,After R6.1,"P/E, P/B, 5y sales/profit CAGR",partly,none,low
Packet_2026-12-04_14,5mzdMWzWUSo,Find Perfect Entry and Exit using Multi Timeframe Analysis |Price Action| Price lesson Hindi,"R7.1: Multi-timeframe alignment: trade only if 4H, 1H and 15m momentum agree (test proxy: price above/below rising/falling 20 EMA on each; speaker's definition number not given)",swing/intraday,India stocks and indices,4H/1H/15m,Close of strong 15m candle beyond consolidation high (long) / low (short),Just beyond 15m consolidation low/high or trendline,Next 4H swing high (long) / swing low (short),All three TFs aligned,Intraday OHLC 15m/1H/4H,partly,none,medium
Packet_2026-12-04_14,5mzdMWzWUSo,Find Perfect Entry and Exit using Multi Timeframe Analysis |Price Action| Price lesson Hindi,R7.2: Do not enter while 15m momentum still opposes; enter on first 15m candle that closes beyond consolidation after the shift,swing/intraday,India stocks and indices,15m,First candle closing above consolidation high after bearish phase (mirror for shorts),As R7.1,As R7.1,Higher TFs already aligned,15m OHLC,partly,none,medium
Packet_2026-12-04_14,5woO0OmKaJ8,Warren Buffett: The Easiest Way To Value Stocks,R8.1: Margin of safety: buy when price < intrinsic value x (1 - MOS); MOS number not given (Gemini's 30% is invented),investing,Any equities,Years,Price below discounted intrinsic value,None (a lower price raises the margin unless intrinsic value fell),Price reaches intrinsic value,Needs intrinsic value model,Financials; valuation model,partly,none,medium
Packet_2026-12-04_14,5woO0OmKaJ8,Warren Buffett: The Easiest Way To Value Stocks,R8.2: Prefer low capital-requirement businesses: low capex/sales and low or negative net working capital (thresholds number not given; Gemini's 0.1 invented),investing,Any equities,Annual,Filter,number not given,If capital intensity rises; number not given,None,"Capex, sales, working capital",yes,none,medium
Packet_2026-12-04_14,5woO0OmKaJ8,Warren Buffett: The Easiest Way To Value Stocks,R8.3: Diversify across many cheap margin-of-safety stocks (basket size number not given; Gemini's ~20 invented),investing,Any equities,Annual,Equal-weight basket,number not given,Sell when price reaches value,None,Valuation screen,yes,none,low
Packet_2026-12-04_14,69eD8f11Z5g,Breakout Trading Strategy Explained | Advance Price Action & Volume Guide,R9.1: Confirmation-candle breakout: enter when the candle after a high-volume breakout candle closes beyond the breakout candle's high (long) / low (short),swing/intraday,Any,TF number not given,Close of confirmation candle,Beyond breakout candle low (long) / high (short),number not given (test 2R or trailing),Breakout candle volume > average (lookback number not given; test 20),OHLCV,yes,Low-volume breakouts are fakes,medium
Packet_2026-12-04_14,69eD8f11Z5g,Breakout Trading Strategy Explained | Advance Price Action & Volume Guide,"R9.2: Retest entry: after a high-volume breakout, wait for price to retest the broken level and enter on a confirming close",swing/intraday,Any,TF number not given,Close of confirming candle at retest,Beyond breakout candle extreme,number not given,Volume filter as R9.1,OHLCV,yes,none,medium
Packet_2026-12-04_14,69eD8f11Z5g,Breakout Trading Strategy Explained | Advance Price Action & Volume Guide,R9.3: Trendline reversal: trade only if trendline break + break of latest swing high/low in same direction + high-volume breakout candle; enter after retest and confirming candle,swing/intraday,Any,TF number not given,Confirming candle after trendline retest,Beyond breakout candle extreme,number not given,Trendline drawing subjective,OHLCV; swing points,partly,Range and trendline breakouts give biggest moves,low
Packet_2026-12-04_14,8pu3cRe8hIQ,Iron Condor Adjustment in Hindi | Trade Fas Jaye To Loss Kaise Kam Karein? | Theta Gainers,"R10.1: Monthly Nifty iron condor: sell ~28-30 delta call and put, buy wings further out (example 27,200 / ~25,500); exit at total loss Rs 12,000, TP, or time exit",options,Nifty options,Monthly expiry,Sell ~28-30 delta CE and PE; buy wings (wing distance number not given),"Total loss ~Rs 12,000 (per how many lots number not given)",TP number not given; time exit 'DT' number not given,Avoid oversizing (1-10 lots); 5-6% gap is unmanageable,Nifty option chain with greeks and IV history,partly,Exits at SL/TP/DT keep losses small,medium
Packet_2026-12-04_14,8pu3cRe8hIQ,Iron Condor Adjustment in Hindi | Trade Fas Jaye To Loss Kaise Kam Karein? | Theta Gainers,"R10.2: Adjustment: when put side is tested and IV rising, roll the untested call down in steps, not straight to the put short strike (no instant iron fly); buy a ~25 delta call hedge",options,Nifty options,Monthly expiry,"Sell new call closer (example 25,200) + buy ~25 delta call","Overall SL Rs 12,000",As R10.1,IV rising after a fall,"Option chain, IV",partly,Gradual adjustment loses less,low
Packet_2026-12-04_14,8pu3cRe8hIQ,Iron Condor Adjustment in Hindi | Trade Fas Jaye To Loss Kaise Kam Karein? | Theta Gainers,"R10.3: Claim test: for equal 5% moves, a down move costs the condor ~4.8-4.9x more than an up move (Rs 4,800-4,900 vs Rs 1,000)",options,Nifty options,Monthly,Same condor; compare up vs down months,As R10.1,As R10.1,Need many 5% months,Historical Nifty option prices,yes,Put-side loss ~5x call-side loss,medium
Packet_2026-12-04_14,8pu3cRe8hIQ,Iron Condor Adjustment in Hindi | Trade Fas Jaye To Loss Kaise Kam Karein? | Theta Gainers,R10.4: Claim test: the month after a big down month is the most profitable month for condors (higher IV),options,Nifty options,Monthly,Open condor in the month after a down month (size of fall number not given),As R10.1,As R10.1,Prior month fell,Nifty monthly returns; VIX; option prices,yes,Post-fall months are highest-profit months,medium
Packet_2026-12-04_14,8t0_xs0399g,Intraday Trading FULL COURSE For Beginners in Hindi | Intraday Trading Kaise Kare | Stock market,R11.1: Triple-touch support: a level touched 3 times is strong support - buy near it; a break below it is a short signal,intraday,India stocks,TF number not given,Buy near level (trigger number not given); short on break below,Stop number not given,number not given,Touch tolerance number not given,Intraday OHLC,partly,none,low
Packet_2026-12-04_14,Adrq6tH1lqI,"LOW RISK Directional NIFTY Option Selling Strategy? | Profit Big?, Lose Small!","R12.1: Directional broken-wing put condor: buy put just below spot (example 26,000 with spot 26,188), sell put 200 pts lower, sell put 400 pts lower, buy put 550 pts lower",options,Nifty options,Expiry-based (entry days before expiry number not given),Open all 4 legs together; bearish view near ATH,"Defined max loss ~Rs 1,900/set (no active stop given)",Book at 2.5-3% of margin; else hold to expiry,"Bearish bias; break-even 25,971 (= 26,000 - ~29 pts net debit)",Nifty option chain; margin calculator,yes,Reward:risk 1:5.7; 2.4% in 9 days,high
Packet_2026-12-04_14,Adrq6tH1lqI,"LOW RISK Directional NIFTY Option Selling Strategy? | Profit Big?, Lose Small!","R12.2: Profit booking: book 50% of lots at about 2.4% of margin, rest at 2.5-3% or hold",options,Nifty options,Expiry-based,As R12.1,As R12.1,50% at ~2.4%; remainder at 2.5-3% or expiry,Multiple lots,Option prices; margin,yes,none,high
Packet_2026-12-04_14,AmXKcxrVhFU,"Intraday Profit 32,000 | Vwap strategy power | Nifty 50 Trading","R13.1: Level + futures VWAP breakout: mark resistance on 15m; when a 5m Nifty futures candle breaks above VWAP at/near resistance, buy a call; target next 15m level",intraday/options,"Nifty (futures chart, call options)",15m levels / 5m trigger,Buy CE on 5m futures VWAP breakout (strike number not given),number not given,"Next 15m level (example 23,450-23,500)",Gap-up expected; level with multiple touches (count number not given),Nifty futures 5m OHLCV + VWAP; option prices,partly,none,low
Packet_2026-12-04_14,Bh_blDiokHQ,Breakout Trading Made SIMPLE in 10 Minutes,R14.1: Opening-volume breakout: mark S/R and trendlines before the cash open; trade the first break after the open in its direction on 5m/15m,intraday,US indices (Indian test: 9:15 IST open),5m/15m (1m to time),On break of marked level after open,number not given,number not given,Level with multiple touches (example 8; minimum number not given),Intraday OHLCV,partly,none,low
Packet_2026-12-04_14,CdXPfxB08_o,4 BEST Intraday Trading Strategies | Perfect Entry | Intraday Trading For Beginners in Share Market,"R15.1: First-5m VWAP + 7 EMA: first candle green, VWAP inside it, 7 EMA below price -> buy break of its high (mirror for short)",intraday,NSE stocks / options,5m,Buy-stop above first 5m candle high (sell-stop below low),Slightly beyond the opposite end of the first candle,"2x stop, trailing stop, or close back across 7 EMA",Only one trade/day,5m OHLCV; VWAP; EMA 7,yes,High chance of profit (number not given),high
Packet_2026-12-04_14,CdXPfxB08_o,4 BEST Intraday Trading Strategies | Perfect Entry | Intraday Trading For Beginners in Share Market,R15.2: Range break with volume: enter after a candle closes beyond a horizontal level with volume above its moving average,intraday,NSE stocks / indices,5m/15m,Next candle after breakout close,Beyond breakout candle (or range edge if candles tiny),2x stop (e.g. 12->24 pts),Skip if breakout candle very large (size number not given); volume MA period number not given,OHLCV,yes,Volume above MA makes breakouts sustain,medium
Packet_2026-12-04_14,CdXPfxB08_o,4 BEST Intraday Trading Strategies | Perfect Entry | Intraday Trading For Beginners in Share Market,R15.3: 50/200 EMA crossover with rising volume: 50 above 200 = buy; below = sell,intraday/swing,Any,5m/15m intraday; 1H/1D swing,On cross with volume rise,number not given,number not given,Volume rising number not given,OHLCV; EMA 50/200,yes,none,medium
Packet_2026-12-04_14,DsZ0mYyQXec,Master Scalping || How to work on small Stop loss || ~ Mayank Raj,"R16.1: 15m bias + 1m pullback scalp: with 15m buyer dominance, wait for pullback, buy near-ATM call on a 1m bullish candle at the buyer zone; stop at that candle's low; target 3R; stop to cost after prior high breaks",intraday/options scalping,Nifty options,15m bias / 1m entry,Buy CE on 1m bullish candle at pullback zone,Low of 1m signal candle (example 2-4 option pts),3R target; trail to cost after prior high break,15m dominance (definition number not given); may add equal size if stop can be raised,1m option + index OHLC,partly,none,medium
Packet_2026-12-04_14,E-BBfZ8NIHs,"Warren Buffett on The David Rubenstein Show - Nov. 2, 2016",R17.1: Sum-of-parts discount: buy when market cap is far below a conservative value of owned assets and debt is near zero,investing,Any equities,Years,Market cap < asset value (discount number not given),number not given,number not given,Debt near zero,Segment/asset values; balance sheet,partly,none,low
Packet_2026-12-04_14,F1S6OF5LFV8,Intraday Trading Strategies | Pivot Point Trading Strategy | CPR Trading Strategy,"R18.1: Narrow CPR + open vs pivot: if CPR is narrow and open > P go long (T1 R1, T2 R2); if open < P go short (T1 S1, T2 S2)",intraday,India stocks/indices,Daily levels; 5-15m execution,At/after open in bias direction (trigger number not given),number not given (test: other side of CPR),"T1 R1/S1, T2 R2/S2",CPR width threshold number not given (test percentile of width/price),Previous-day OHLC; intraday OHLC,yes,Narrow CPR = trending day,medium
Packet_2026-12-04_14,F1S6OF5LFV8,Intraday Trading Strategies | Pivot Point Trading Strategy | CPR Trading Strategy,R18.2: Wide CPR = expected sideways day: no directional trade,intraday,India stocks/indices,Daily,None,None,None,Width threshold number not given,Previous-day OHLC,yes,Wide CPR = sideways day,medium
Packet_2026-12-04_14,F1S6OF5LFV8,Intraday Trading Strategies | Pivot Point Trading Strategy | CPR Trading Strategy,R18.3: No fresh longs above R2 and no fresh shorts below S2 (reversal risk),intraday,India stocks/indices,Daily levels,Filter,-,-,None,Pivot levels,yes,Reversal likely beyond R2/S2,medium
Packet_2026-12-04_14,F1S6OF5LFV8,Intraday Trading Strategies | Pivot Point Trading Strategy | CPR Trading Strategy,"R18.4: Virgin CPR: if price never touched the day's CPR, extend it to the next day as strong S/R",intraday,India stocks/indices,Daily,Fade first test next day (test),number not given,number not given,CPR untouched whole day,Intraday OHLC,yes,Virgin CPR acts as strong S/R,medium
Packet_2026-12-04_14,FOwBR3nlDj8,Multibagger Small Cap Stocks for Next 10 Years? | Markets Decoded,"R19.1: Small-cap quality screen: OPM > 10%, ROE > 15%, promoter about 50% or more, minimal pledge, 5y sales CAGR > 10%, 5y profit CAGR > 15%, FII+DII holding rising",investing,India small caps,Annual/quarterly,Buy passing stocks (timing number not given),number not given,number not given,Pledge threshold number not given; 'rising' = QoQ increase (test),Financials; shareholding pattern,yes,Multibagger candidates for 10 years,high
Packet_2026-12-04_14,FOwBR3nlDj8,Multibagger Small Cap Stocks for Next 10 Years? | Markets Decoded,R19.2: Entry timing: buy screen passers after a ~30% fall from all-time high,investing,India small caps,Months,Price 30% below ATH,number not given,number not given,Pass R19.1,Price history,yes,Stocks fall ~30% from ATH as retail enters,medium
Packet_2026-12-04_14,FOwBR3nlDj8,Multibagger Small Cap Stocks for Next 10 Years? | Markets Decoded,R19.3: Theme watchlist: water treatment (data-centre reuse) and medical device exports,investing,India equities,Years,number not given,number not given,number not given,None,Order books; sector data,no,Water treatment is a big current theme,low
Packet_2026-12-04_14,GXSNSC3LHZY,Intraday Trading Strategies | 9.20 am Intraday Strategy - VWAP + MA Strategy,R20.1: 9:20 long: Nifty gap-up; first 5m candle green with open < VWAP < close; 7 EMA < VWAP -> buy break of first candle high,intraday,NSE stocks,5m,Buy-stop at first 5m candle high after 9:20,First 5m candle low,"Trailing stop (example: to cost, then ~Rs 5 below each new high step); no fixed target",Nifty gap-up (gap size number not given),5m OHLCV; VWAP; EMA 7; Nifty open vs previous close,yes,none,high
Packet_2026-12-04_14,GXSNSC3LHZY,Intraday Trading Strategies | 9.20 am Intraday Strategy - VWAP + MA Strategy,R20.2: 9:20 short: Nifty gap-down; first 5m candle red with open > VWAP > close; 7 EMA > VWAP -> short break of first candle low,intraday,NSE stocks,5m,Sell-stop at first 5m candle low after 9:20,First 5m candle high,Trailing stop; no fixed target,Nifty gap-down (gap size number not given),5m OHLCV; VWAP; EMA 7,yes,none,high
Packet_2026-12-04_14,HqkQjPZyplM,Candle Range Strategy समझो बिलकुल आसान तरीके से! Intraday Strategy by Priyank Sharma,"R21.1: First-15m range breakout: candle closes beyond range high, next candle breaks its high -> long (mirror for range low)",intraday,Nifty / NSE stocks,15m range; 5m (3m/1m) execution,Break of the breakout candle's high (2-candle confirmation),Below breakout candle low,T1 >= 1.5R; T2 previous-day high / HTF level,First 15m candle larger than average (size number not given),Intraday OHLC; previous-day levels,yes,15m version gives 1-2 setups/week,high
Packet_2026-12-04_14,HqkQjPZyplM,Candle Range Strategy समझो बिलकुल आसान तरीके से! Intraday Strategy by Priyank Sharma,R21.2: First-15m range fakeout: candle closes above range high then closes back inside -> short on break of the first low after re-entry (mirror below range low),intraday,Nifty / NSE stocks,15m range; 5m execution,Break of first swing low after re-entry,Slightly above fakeout high,T1 1.5R; T2 left-side HTF low / range low,Fakeout = close outside then close back inside,Intraday OHLC,yes,none,high
Packet_2026-12-04_14,Hwq7wsAHjZo,VWAP + 9 EMA + 21 EMA Strategy: 5-Minute Intraday Setup,R22.1: VWAP + 9/21 EMA: long when price > VWAP and 9 EMA crosses above 21; short when price < VWAP and 9 crosses below 21; enter after one confirming candle,intraday,Nifty / stocks,5m,After next candle confirms price stays on same side of VWAP,Just beyond signal candle,2R; optional trailing,Both indicators agree,5m OHLCV; VWAP; EMA 9/21,yes,none,high
Packet_2026-12-04_14,Hwq7wsAHjZo,VWAP + 9 EMA + 21 EMA Strategy: 5-Minute Intraday Setup,R22.2: Option dual-chart filter: buy an option only if R22.1 conditions hold on both the underlying chart and the option premium chart,options,Nifty options,5m,Buy CE/PE when both charts qualify,Just beyond signal candle on option chart,2R; trailing,Underlying and option charts both meet conditions,5m option OHLCV + VWAP,yes,High-probability setup when both agree,medium
Packet_2026-12-04_14,KjPH6Fv1T6M,The Best 5-Minute Scalping Strategy (Simple & Profitable),R23.1: 20 EMA reclaim + pullback trigger: green candle closes above 20 EMA from below; within next 2 candles a red candle closes still above EMA; buy on break of red candle high (mirror for shorts),intraday scalping,"Any liquid instrument (Nifty, stocks)",5m,Buy-stop at pullback candle high (sell-stop at low for shorts),EMA value at entry / candle close beyond EMA,3R,Pullback candle must close on the trend side of EMA; setup valid 2 candles,5m OHLC; EMA 20,yes,none,high
Packet_2026-12-04_14,Kq3d-BemmRI,ORB + VWAP Trading Strategy in Hindi | Simple Intraday Setup for Nifty & Bank Nifty,"R24.1: ORB15 + VWAP long: 5m candle closes above first-15m high and above rising VWAP, ADX >= 20 -> long (short mirror below ORB low with volume spike)",intraday,Nifty / Bank Nifty,15m range; 1-5m execution,Close above ORB high and VWAP (short: below low of confirmation candle),Below ORB low or at VWAP (short: VWAP),Minimum 2R; trail previous candle; early exit on strong opposite candle across VWAP or failed retest,ADX >= 20 (period number not given); VWAP slope; volume spike (size number not given),Intraday OHLCV; VWAP; ADX,yes,High success probability (number not given),high
Packet_2026-12-04_14,Kq3d-BemmRI,ORB + VWAP Trading Strategy in Hindi | Simple Intraday Setup for Nifty & Bank Nifty,R24.2: Daily risk cap: 1-1.5% of capital risk per trade; stop trading for the day after 2 consecutive stop-losses,other,Any intraday,Daily,-,2 consecutive SL = stop for day,-,None,Trade log,yes,none,high
```

ALL VIDEOS DONE: 25