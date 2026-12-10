# Packet_2026-12-04_14 - Answer

Notes: 'number not given' = the source gave no value. 'transcript may be wrong' = figure as heard in auto-captions. Items marked 'my suggestion' / 'test' are proposed test parameters, not the speaker's.

### Video 1: Option Buying Hedging Strategy in Hindi - How to Hedge Bank Nifty Option Buying? | TechTalkYT | 0C5KK_Pwvz0
Useful: PARTLY

**A. Key points**
1. Idea: turn a naked ATM call buy into a hedged bull call (debit) spread to cut theta decay. CLAIM: net theta fell from about -30 to about +0.8.
2. Example: buy ATM 23750 call (premium ~205), sell 23850 call. Gemini says the 23850 premium was also ~205. In the same expiry a higher-strike call cannot have the same premium, so either the legs were in different expiries (a diagonal) or the number is wrong. Treat it as an error.
3. Strikes near 23,750 and a lot of 25 match the NIFTY (old lot size), not Bank Nifty as the title says. The market shown is probably Nifty.
4. Use the next expiry, not the same-day expiry, so the trade has time to work.
5. Size: 2 lots x 25 = 50 qty. Stated max loss ~Rs 5,000-8,000 implies a net debit of ~100-160 points, which contradicts the 'net premium ~ 0' claim.
6. With the hedge, max loss, breakeven and margin are known before entry. The Gemini figure 'margin Rs 1-2' is not believable (number unreliable).
7. Correct formulas (fixing Gemini): max loss = net debit x qty; max profit = (strike width - net debit) x qty; breakeven = lower strike + net debit.

**B. Rules**
- **R1. Bull call debit spread instead of a naked call: buy ATM call and sell a call ~100 points higher in the same (next) expiry; close both legs together**
  - Type: options | Market: Nifty (title says Bank Nifty) | Timeframe: intraday to 1 week
  - Entry: On a bullish signal (signal not given): buy ATM CE + sell ATM+100 CE together in the next expiry
  - Stop: Underlying below breakeven (= lower strike + net debit) or loss = net debit x qty
  - Exit: Both legs together at target (number not given) or stop
  - Conditions: Avoid same-day expiry
  - Data needed: Nifty intraday option chain premiums and greeks; spot 1-min/5-min
  - Testable: yes | Claim: Net theta about -30 -> about +0.8 after the hedge | Clarity: medium
- **R2. Do not hedge-buy in same-day (0DTE) expiry; use the next expiry**
  - Type: options | Market: Nifty/Bank Nifty | Timeframe: intraday to 1 week
  - Entry: At setup time choose the next expiry
  - Stop: n/a
  - Exit: At target/stop; days before expiry to exit: number not given
  - Conditions: Compare 0DTE spreads vs next-expiry spreads on the same signals
  - Data needed: Historical option chain for both expiries
  - Testable: yes | Claim: none | Clarity: high
- **R3. Pre-trade risk sizing for the spread: max loss = net debit x qty; budget ~Rs 5,000-8,000 for 2 lots x 25 in the example**
  - Type: options | Market: Nifty | Timeframe: intraday to 1 week
  - Entry: Compute max loss before entry
  - Stop: Exit when spread value falls by the max-loss budget
  - Exit: n/a
  - Conditions: Gemini's original max-loss formula is wrong; use net debit x qty
  - Data needed: Option premiums at entry
  - Testable: partly | Claim: none | Clarity: medium

**C. Forecasts to track**
- None.

**D. Comment**
Nothing new: a standard debit spread presented as 'hedging'. The Gemini notes contain impossible numbers (the same premium at two strikes, Rs 1 margin, a wrong max-loss formula), so trust only the structure.  
Worth testing: on the same signals, compare next-expiry ATM/ATM+100 spreads against naked ATM calls.  

---

### Video 2: The Amazing 50 EMA & 200 EMA GOLDEN CROSS Strategy Nobody Talks About | Legend Of Crypto | 1yOSg-R0j0s
Useful: PARTLY

**A. Key points**
1. Signal: a 50 EMA / 200 EMA cross on the daily chart marks a trend change (golden cross = long, death cross = short).
2. Do not enter on the cross itself. Wait for price to come back and retest the cross area, then enter.
3. Stop: low of the retest candle for longs, high of the retest candle for shorts (a small stop).
4. Exit on the opposite cross, or a discretionary exit on news. No fixed target.
5. Shown on Bitcoin, said to work on any market's daily chart. Swing/positional, not intraday.
6. CLAIM: 70-80% accuracy (no sample size or period given).
7. No position size and no volume filter given.

**B. Rules**
- **R1. Golden-cross retest long: after 50 EMA crosses above 200 EMA, wait for a daily candle whose low touches the 50 EMA (or the 50-200 EMA zone) and closes above it; buy**
  - Type: swing | Market: BTC; any market (Nifty, stocks) | Timeframe: daily
  - Entry: Next open after the retest candle (retest window: number not given; test 20/40 days)
  - Stop: Low of the retest candle
  - Exit: Death cross (50 EMA below 200 EMA); news exit not testable
  - Conditions: Retest must come after the cross; 'crossover level' needs a fixed definition
  - Data needed: Daily OHLC
  - Testable: yes | Claim: 70-80% accuracy | Clarity: medium
- **R2. Death-cross retest short: mirror of the long; stop at high of the retest candle; exit on golden cross**
  - Type: swing | Market: BTC; Indian futures (cash shorts cannot be held overnight) | Timeframe: daily
  - Entry: Next open after a retest candle whose high touches the 50 EMA and closes below it
  - Stop: High of the retest candle
  - Exit: Golden cross
  - Conditions: Same retest definition as the long
  - Data needed: Daily OHLC
  - Testable: yes | Claim: 70-80% accuracy | Clarity: medium
- **R3. Filter: never enter on the crossover candle itself; only after a retest**
  - Type: swing | Market: any | Timeframe: daily
  - Entry: Only after the retest
  - Stop: as per main rule
  - Exit: as per main rule
  - Conditions: Test vs entering at the cross
  - Data needed: Daily OHLC
  - Testable: yes | Claim: Reduces false signals (no number) | Clarity: high

**C. Forecasts to track**
- None.

**D. Comment**
'Crossover level' is undefined because both EMAs keep moving, so the retest must be defined before any test.  
Golden crosses are rare, so one instrument gives very few trades and the 70-80% claim cannot be statistically meaningful. A stop under one daily candle on a trend system will be hit often, which conflicts with a high win rate.  

---

### Video 3: India's Market Rally May Not Signal A New Bull Market: Veteran Investor Shankar Sharma Explains Why | NDTV Profit | 5C7MpcUVdgs
Useful: PARTLY

**A. Key points**
1. View: the recent rally is narrow, led by a few large banks, and is not a new bull market.
2. Cooling AI hype could hurt the IT sector (no trade signal given).
3. CLAIM: global EM funds hold India at ~8% vs an ~11% market-cap weight, so foreign investors are net underweight.
4. CLAIM (as summarised by Gemini): a month with net FII inflow above Rs 1 lakh crore has historically come with a Nifty 50 rise of 13% or more. The wording ('that month' vs the following months) is unclear and may be garbled.
5. Suggests avoiding the rally-leading sectors (banks, cement, auto) and preferring technology-driven companies. This sits awkwardly with the IT warning; it probably means new-age tech businesses, not IT services (unclear).
6. A bullish view should rest on structural change, not short-term rallies.

**B. Rules**
- **R1. FII flow thrust: when monthly net FII equity inflow > Rs 1 lakh crore, measure the Nifty 50 return that month and over the next 1/3/6 months against the base rate**
  - Type: macro | Market: Nifty 50 | Timeframe: monthly
  - Entry: Test design: buy Nifty at the close of the inflow month (the speaker gave no entry)
  - Stop: number not given
  - Exit: number not given
  - Conditions: Check whether flows lead or follow price
  - Data needed: NSDL FPI monthly flows; Nifty monthly closes
  - Testable: yes | Claim: Nifty gains >=13% with/after such a month | Clarity: low
- **R2. EM allocation gap: India's ~8% weight in EM funds vs ~11% benchmark = foreign underweight; closing the gap would be a tailwind**
  - Type: macro | Market: India equities | Timeframe: quarterly
  - Entry: n/a
  - Stop: n/a
  - Exit: n/a
  - Conditions: Needs fund-positioning data
  - Data needed: EPFR / EM fund allocation reports; MSCI EM weights
  - Testable: partly | Claim: India underweight ~8% vs ~11% | Clarity: low
- **R3. Narrow-rally rotation: after a rally led by banks/cement/auto, avoid those sectors for new buys and prefer technology-driven businesses**
  - Type: investing | Market: Indian sector indices | Timeframe: monthly
  - Entry: New positions in non-rally sectors
  - Stop: number not given
  - Exit: number not given
  - Conditions: 'Narrow rally' needs a number (e.g., % of stocks above 200 DMA)
  - Data needed: Sector index returns; breadth data
  - Testable: partly | Claim: none | Clarity: low

**C. Forecasts to track**
- Shankar Sharma: the current rally is not the start of a new bull market (time frame not given; video date not given). Track from 2026-12-04: does Nifty breadth broaden, and does Nifty make sustained new highs over the next 6-12 months?

**D. Comment**
The Rs 1 lakh crore -> 13% 'rule' is striking but probably a historical anecdote with very few cases, because months that large are rare. Also check direction: flows often chase price.  
As summarised, the sector advice contradicts itself (favour tech, but AI hype is cooling).  

---

### Video 4: Why APL Apollo Crashed 29% Despite Tata Steel's Rs 2,301 Offer! | Indian Market Decoded-Hindi | 5_XCr_vaq-c
Useful: PARTLY

**A. Key points**
1. Flow data as reported: FII net buy Rs 17,630 cr, DII net buy Rs 6,330 cr (date not given).
2. On 26 Nov, FIIs held ~77% short in index futures. The speaker reads this as hedging, not a direct signal.
3. Top gainer Jupiter Wagons (Gemini wrote 'Jupiter Vagan') +17.6%; top loser APL Apollo -29%. Check fundamentals before buying dips.
4. Tata Steel offer price for APL Apollo Rs 2,301.40 vs market ~Rs 1,509: don't treat an offer price as a guaranteed exit target. (Deal and names as reported; not verified.)
5. A price that looks halved after a bonus or split is not a 50% loss; adjust quantity and reference price. This may be the real reason behind the '29% crash' headline (unclear from the notes).
6. Macro: crude, RBI policy, US tariffs. Stabilisation is likely if crude softens, banks recover and breadth improves; downside risk stays if oil is high and banks are weak.

**B. Rules**
- **R1. FII index-futures positioning extreme: log days when the FII net-short share of index futures is >= ~75% (77% on 26 Nov) and test Nifty's forward 5/10/20-day returns (contrarian test; my framing, the speaker calls it hedging)**
  - Type: macro | Market: Nifty | Timeframe: daily
  - Entry: Test design: buy Nifty at the close of an extreme-short day
  - Stop: number not given
  - Exit: Fixed 5/10/20 days (test)
  - Conditions: Threshold 75% is from the example, not the speaker
  - Data needed: NSE participant-wise OI (daily)
  - Testable: yes | Claim: none | Clarity: medium
- **R2. Regime filter: crude falling + banks recovering + breadth improving = stabilisation; crude rising + banks weak = elevated downside**
  - Type: macro | Market: Nifty | Timeframe: daily/weekly
  - Entry: n/a
  - Stop: n/a
  - Exit: n/a
  - Conditions: Needs numbers (not given): e.g., Brent 20-day change, Bank Nifty vs 50 DMA, advance/decline ratio
  - Data needed: Brent, Bank Nifty, NSE A/D data
  - Testable: partly | Claim: none | Clarity: low
- **R3. Corporate-action check: before acting on a large one-day % drop, check bonus/split ex-dates and use an adjusted price and quantity**
  - Type: other | Market: Indian stocks | Timeframe: daily
  - Entry: n/a
  - Stop: n/a
  - Exit: n/a
  - Conditions: Data hygiene for every backtest
  - Data needed: Corporate-action calendar; adjusted prices
  - Testable: yes | Claim: none | Clarity: high
- **R4. An open-offer price far above market is not a target: don't buy just because the offer price is far above the market price**
  - Type: investing | Market: Indian stocks | Timeframe: event
  - Entry: n/a
  - Stop: n/a
  - Exit: n/a
  - Conditions: Offer may fail or cover limited shares
  - Data needed: Offer documents, acceptance ratios
  - Testable: partly | Claim: none | Clarity: medium

**C. Forecasts to track**
- None.

**D. Comment**
Mostly a news recap. It is useful only for data hygiene and the FII positioning metric.  
The headline is odd: an offer at Rs 2,301 while the stock fell 29% to Rs 1,509. That suggests a corporate-action adjustment or a misread, so verify before using.  

---

### Video 5: Why This Investor Puts 85% of His Money in Just 4 Stocks | Kushal Lodha #407 | Kushal Lodha | 5gCJKCeqobg
Useful: PARTLY

**A. Key points**
1. Guest keeps ~85% of his portfolio in 4 stocks and plans to hold ~5 years (concentration principle; his personal returns left out per instructions).
2. Operating cash flow matters more than reported profit. Negative OCF with a good-looking P&L is a red flag.
3. Track cash flow vs profit continuously. Avoid 'story' stocks where the narrative is strong but the numbers are weak.
4. Less common check: compare tax actually paid (cash-flow statement) with tax expense in the P&L (cash-tax to tax-expense ratio). A ratio that stays low can signal inflated profits.
5. Check working-capital health (trend of receivables and inventory).
6. The Gemini rule 'screen out negative working capital' is probably wrong. Negative working capital is often a strength (FMCG, platforms); the real red flag is rising receivable or inventory days.

**B. Rules**
- **R1. Cash-conversion screen: 5-year cumulative OCF / cumulative PAT >= threshold (threshold not given; test 0.8); reject negative OCF**
  - Type: investing | Market: Indian stocks | Timeframe: yearly
  - Entry: Buy stocks that pass
  - Stop: n/a
  - Exit: Exit if OCF turns negative or conversion falls below the threshold
  - Conditions: Use at least 5 years of data
  - Data needed: Annual P&L + cash flow (e.g., Screener.in)
  - Testable: yes | Claim: none | Clarity: medium
- **R2. Cash-tax check: cash taxes paid / P&L tax expense should be close to 1 over 3-5 years; a persistently low ratio is a red flag**
  - Type: investing | Market: Indian stocks | Timeframe: yearly
  - Entry: Filter only
  - Stop: n/a
  - Exit: Exit if the ratio drops sharply (number not given)
  - Conditions: Threshold number not given
  - Data needed: Cash-flow statement tax paid; P&L tax expense
  - Testable: yes | Claim: none | Clarity: medium
- **R3. Working-capital trend: avoid companies where debtor days and inventory days rise while sales growth slows**
  - Type: investing | Market: Indian stocks | Timeframe: yearly
  - Entry: Filter only
  - Stop: n/a
  - Exit: n/a
  - Conditions: number not given
  - Data needed: Debtor days, inventory days, sales growth
  - Testable: partly | Claim: none | Clarity: low
- **R4. Concentration: ~85% in 4 high-conviction stocks that pass the cash-flow checks; hold ~5 years unless the cash-flow thesis breaks**
  - Type: investing | Market: Indian stocks | Timeframe: 5 years
  - Entry: After the screens pass
  - Stop: n/a
  - Exit: At 5 years or when cash flow turns materially negative
  - Conditions: High risk; backtest vs a diversified basket from the same screen
  - Data needed: Survivorship-free fundamentals
  - Testable: partly | Claim: none | Clarity: medium

**C. Forecasts to track**
- None.

**D. Comment**
The cash-tax vs P&L-tax ratio is the one useful, less-common forensic check here.  
Drop Gemini's negative-working-capital rule. Holding 85% in 4 stocks is high-risk, so any backtest needs survivorship-free data.  

---

### Video 6: Best Multibagger Stocks to Invest in #ShareMarket | Fundamental Analysis | How to Select Stocks? | Pushkar Raj Thakur: Stock Market Educator | 5gChcFDxZt8
Useful: PARTLY

**A. Key points**
1. A Google-Sheet screener for 'multibagger' candidates: small market cap relative to strong assets or growth.
2. Filters with numbers: market cap > Rs 500 cr; total assets > Rs 1,000 cr; debt-to-equity < 2.5 (prefer < 2); current ratio > 1; market cap / total assets < 0.5.
3. Filters without numbers: low P/E, low P/B, high 5-year CAGR (number not given).
4. No entry/exit timing, stop or target; this is pre-trade screening only.

**B. Rules**
- **R1. Asset-cheap screen: market cap > Rs 500 cr AND total assets > Rs 1,000 cr AND market cap / total assets < 0.5**
  - Type: investing | Market: Indian stocks (exclude banks/NBFCs) | Timeframe: quarterly/annual
  - Entry: Buy names that pass (rebalance frequency not given)
  - Stop: n/a
  - Exit: number not given
  - Conditions: Exclude financials
  - Data needed: Market cap, total assets
  - Testable: yes | Claim: Multibagger candidates (no number) | Clarity: high
- **R2. Leverage/liquidity filter: debt-to-equity < 2.5 (prefer < 2) AND current ratio > 1**
  - Type: investing | Market: Indian stocks | Timeframe: annual
  - Entry: Filter only
  - Stop: n/a
  - Exit: n/a
  - Conditions: Combine with the asset screen
  - Data needed: Debt, equity, current assets, current liabilities
  - Testable: yes | Claim: none | Clarity: high
- **R3. Valuation/growth filter: low P/E, low P/B, high 5-year CAGR**
  - Type: investing | Market: Indian stocks | Timeframe: annual
  - Entry: Filter only
  - Stop: n/a
  - Exit: n/a
  - Conditions: Thresholds: number not given
  - Data needed: P/E, P/B, 5-year sales/profit CAGR
  - Testable: partly | Claim: none | Clarity: low

**C. Forecasts to track**
- None.

**D. Comment**
Market cap / total assets < 0.5 will mostly pick banks/NBFCs (their assets are loans) and capital-heavy value traps. Exclude financials or use P/B instead.  
D/E < 2.5 is very loose for non-financials. With market cap > 500 cr and the ratio < 0.5, the 'assets > 1,000 cr' filter is automatically met (redundant).  

---

### Video 7: Find Perfect Entry and Exit using Multi Timeframe Analysis |Price Action| Price lesson Hindi | Price Lesson हिंदी | 5mzdMWzWUSo
Useful: PARTLY

**A. Key points**
1. Three timeframes: 4H for direction, 1H for price behaviour, 15M for entry timing.
2. Trade only when all three show the same momentum.
3. Long entry: close of a strong bullish 15M candle after price closes above the recent consolidation high. Gemini mixes the '4H consolidation high' and a '15M consolidation'; this needs clarifying.
4. Stop just below the trendline or the 15M consolidation low.
5. Target: the next 4H swing high or the nearest major resistance.
6. If the 15M is still bearish, wait for it to turn.
7. For intraday or short swing trades in Indian stocks and indices.

**B. Rules**
- **R1. MTF alignment trade: all of 4H, 1H and 15M bullish (or all bearish); enter on a 15M close above the consolidation high (below the low for shorts)**
  - Type: swing | Market: Nifty / Indian stocks | Timeframe: 4H / 1H / 15M
  - Entry: Close of a strong 15M candle beyond the consolidation (momentum definition not given; suggest price > rising 20 EMA on each timeframe)
  - Stop: Just beyond the trendline or the 15M consolidation extreme
  - Exit: Next 4H swing high (long) / swing low (short)
  - Conditions: All three timeframes aligned
  - Data needed: Intraday OHLC at 15M/1H/4H
  - Testable: partly | Claim: none | Clarity: medium
- **R2. Wait rule: no entry while 15M momentum opposes the higher timeframes; enter on the first 15M candle that closes beyond the consolidation after the shift**
  - Type: intraday | Market: Nifty / Indian stocks | Timeframe: 15M
  - Entry: First candle closing beyond the consolidation after the shift
  - Stop: as main rule
  - Exit: as main rule
  - Conditions: 'Strong candle' not defined
  - Data needed: Intraday OHLC
  - Testable: partly | Claim: none | Clarity: medium

**C. Forecasts to track**
- None.

**D. Comment**
A standard top-down method. 'Momentum' and 'strong candle' are undefined, so they need working definitions before testing.  
The Indian session is ~6h15m, which gives uneven 4H candles; consider 75-min or daily bars for the top timeframe.  

---

### Video 8: Warren Buffett: The Easiest Way To Value Stocks | The Long-Term Investor | 5woO0OmKaJ8
Useful: PARTLY

**A. Key points**
1. Stay within your circle of competence and know where it ends.
2. Margin of safety: buy well below intrinsic value. The speaker gives no %; Gemini's '30%' is its own example.
3. Prefer businesses that need little or negative capital (magazines, consumer brands).
4. When buying statistically cheap stocks, hold many so one failure does not matter (Graham-style). Gemini's '~20' is its own example; number not given.
5. Avoid businesses with intense competition and no durable moat.
6. Gemini's 'bet against over-confident investors' point is unclear and probably mis-summarised; not actionable.

**B. Rules**
- **R1. Margin of safety: buy when price < intrinsic value x (1 - MOS); exit near intrinsic value**
  - Type: investing | Market: any | Timeframe: years
  - Entry: Price < IV x (1 - MOS); MOS number not given
  - Stop: n/a
  - Exit: Price >= intrinsic value
  - Conditions: Valuation method not given
  - Data needed: Fundamentals for an intrinsic-value model
  - Testable: partly | Claim: none | Clarity: low
- **R2. Capital-light preference: favour low capex/sales and low or negative working capital**
  - Type: investing | Market: any | Timeframe: annual
  - Entry: Filter only
  - Stop: n/a
  - Exit: If capital needs rise (number not given)
  - Conditions: Thresholds: number not given
  - Data needed: Capex, sales, working capital, ROCE
  - Testable: yes | Claim: none | Clarity: medium
- **R3. Cheap-basket diversification: when buying statistically cheap stocks, hold a basket rather than a few names**
  - Type: investing | Market: any | Timeframe: annual
  - Entry: Equal-weight basket of the cheapest names (count: number not given)
  - Stop: n/a
  - Exit: Periodic rebalance
  - Conditions: Applies to cheap/value baskets, not quality picks
  - Data needed: P/B or P/E deciles
  - Testable: yes | Claim: none | Clarity: medium
- **R4. Moat filter: skip businesses with intense competition and no durable advantage**
  - Type: investing | Market: any | Timeframe: n/a
  - Entry: Filter only
  - Stop: n/a
  - Exit: n/a
  - Conditions: Qualitative
  - Data needed: Industry analysis
  - Testable: no | Claim: none | Clarity: low

**C. Forecasts to track**
- None.

**D. Comment**
All well-known Buffett principles; nothing new in numbers.  
Gemini filled gaps with its own numbers (30%, capital intensity 0.1, ~20 stocks). These are removed here and marked as not given.  

---

### Video 9: Breakout Trading Strategy Explained | Advance Price Action & Volume Guide | Price Lesson हिंदी | 69eD8f11Z5g
Useful: PARTLY

**A. Key points**
1. Three breakout types: range (sideways), support/resistance and trendline. CLAIM: range and trendline breakouts give the biggest moves.
2. Confirmation: for a long, the next candle must close above the breakout candle's high; for a short, below its low.
3. Stop just below the breakout candle's low (long) or above its high (short).
4. The breakout candle must have high volume, otherwise it is treated as fake (no threshold; Gemini says 'above recent average').
5. Alternative entry: wait for a retest of the breakout level, then enter on a confirming candle. This differs from point 2; the notes mix the two.
6. Near a strong demand zone, prefer longs and avoid shorts.
7. Trendline breakouts: never enter immediately; wait for a retest and a confirming candle.
8. Reversal trades only when a trendline break AND a recent swing break happen in the same direction with a high-volume breakout candle.
9. No fixed target.

**B. Rules**
- **R1. Confirmation-candle breakout: breakout candle closes beyond the level with volume > 20-bar average (20 is my suggestion; speaker says 'high'); enter at the close of the next candle if it closes beyond the breakout candle's high/low**
  - Type: intraday | Market: any | Timeframe: timeframe not given
  - Entry: Close of the confirmation candle
  - Stop: Beyond the breakout candle's opposite extreme
  - Exit: Number not given (test 1.5R / 2R / trailing)
  - Conditions: High volume on the breakout candle
  - Data needed: OHLCV
  - Testable: yes | Claim: none | Clarity: medium
- **R2. Retest entry: after a breakout, wait for price to return to the breakout level; enter on a candle that closes back in the breakout direction**
  - Type: swing | Market: any | Timeframe: timeframe not given
  - Entry: Close of the confirming candle at the retest
  - Stop: Beyond the breakout candle's opposite extreme
  - Exit: number not given
  - Conditions: Test separately from the confirmation-candle entry
  - Data needed: OHLCV
  - Testable: yes | Claim: none | Clarity: medium
- **R3. Trendline reversal filter: require trendline break + break of the most recent swing point + high-volume breakout candle; then retest + confirming candle**
  - Type: swing | Market: any | Timeframe: timeframe not given
  - Entry: After retest and confirming candle
  - Stop: Beyond the breakout candle
  - Exit: number not given
  - Conditions: Trendline drawing is subjective
  - Data needed: OHLCV; swing-point algorithm
  - Testable: partly | Claim: none | Clarity: medium
- **R4. Demand-zone bias: if a breakout happens near a strong demand zone, take longs only**
  - Type: other | Market: any | Timeframe: n/a
  - Entry: Long only
  - Stop: as above
  - Exit: n/a
  - Conditions: 'Strong demand zone' not defined
  - Data needed: n/a
  - Testable: no | Claim: none | Clarity: low

**C. Forecasts to track**
- None.

**D. Comment**
Reasonable rules, but entries 1 and 2 conflict (immediate confirmation vs waiting for a retest), so test them separately.  
Timeframe and target are missing, and these matter most for breakout results.  

---

### Video 10: Iron Condor Adjustment in Hindi | Trade Fas Jaye To Loss Kaise Kam Karein? | Theta Gainers | Theta Gainers | 8pu3cRe8hIQ
Useful: YES

**A. Key points**
1. Nifty iron condor on the monthly expiry (example: July). Short strikes at ~28-30 delta on both the call and put sides (heard '30' and '28/29' delta).
2. Long wings heard as 27,200 (call) and '25,50' (put; probably 25,500 - transcript may be wrong).
3. Max-loss target/SL heard as Rs 12,000 (lot count unclear; '4 lots' heard - transcript may be wrong). Example: SL at expiry 6,500, remaining loss room 1,500.
4. Adjustment principle: when the put side is under pressure (IV and put premiums up), roll the call side down, but never move the short call straight to the short put strike in one step (that turns it into an iron fly at once). Roll in steps.
5. Example adjustment: short call moved to ~25,200 (heard '56 delta' - transcript may be wrong), buy hedge at ~25 delta; ATM put sold at '2550' (probably 25,500).
6. Exits: SL, TP or DT (a time-based exit; numbers not given).
7. CLAIM (backtest): a ~5% up move cost only ~Rs 1,000, while a ~5% down move cost ~Rs 4,800-4,900, because VIX/IV spikes on falls. The downside is the real risk for iron condors.
8. CLAIM: months after 'non-regular' sharp-fall months are the most profitable condor months, because IV stays high.
9. Example: a 5.28% move (= 1,371 points) from the opening day; period 11 June - 13 July with a 4-5% rally.
10. A 5-6% overnight gap cannot be adjusted away ('99.9% impossible').
11. Size: practise with 1, 2, 5, 10 lots, not 100.
12. '70% of the time' heard; context missing.

**B. Rules**
- **R1. Monthly Nifty iron condor: sell ~28-30 delta call and put on the monthly expiry; buy wings (heard 27,200 / 25,500)**
  - Type: options | Market: Nifty | Timeframe: monthly expiry
  - Entry: At the start of the monthly series (entry day not given)
  - Stop: Total loss Rs 12,000 (lot count unclear)
  - Exit: TP: number not given; DT time exit: number not given
  - Conditions: Wing distance from spot: number not given
  - Data needed: Nifty option chain history with IV/greeks
  - Testable: yes | Claim: Monthly profits ~Rs 7k / 7k / 10k / 12k in the examples | Clarity: medium
- **R2. Gradual adjustment: when one side is tested, roll the untested short side toward the market in steps; never straight to the tested short strike (no instant iron fly)**
  - Type: options | Market: Nifty | Timeframe: monthly expiry
  - Entry: Adjust when the tested side's premium/IV rises (trigger: number not given)
  - Stop: as main rule
  - Exit: as main rule
  - Conditions: Step size: number not given
  - Data needed: Option chain history
  - Testable: partly | Claim: Natural behaviour '70% of the time' (context unclear) | Clarity: medium
- **R3. Downside asymmetry: give the put side more protection (wider strikes or extra puts) because an equal % fall costs ~4-5x more than a rise**
  - Type: options | Market: Nifty | Timeframe: monthly expiry
  - Entry: At entry: skew protection to the put side
  - Stop: as main rule
  - Exit: as main rule
  - Conditions: Compare P&L for +5% vs -5% monthly moves
  - Data needed: Option chain + India VIX history
  - Testable: yes | Claim: +5% move ~ -Rs 1,000 vs -5% move ~ -Rs 4,800-4,900 | Clarity: high
- **R4. IV-regime seasonality: start condors in the month after a sharp-fall month, when IV is elevated**
  - Type: options | Market: Nifty | Timeframe: monthly
  - Entry: First day of the month after a fall month (fall size: number not given; example ~5%)
  - Stop: as main rule
  - Exit: as main rule
  - Conditions: Define a 'fall month' (e.g., Nifty <= -5%)
  - Data needed: Nifty monthly returns; India VIX; condor P&L
  - Testable: yes | Claim: Post-fall months are the highest-profit months | Clarity: medium
- **R5. Gap-risk cap: a gap of 5-6% or more cannot be adjusted, so keep size small (1-10 lots)**
  - Type: options | Market: Nifty | Timeframe: monthly
  - Entry: n/a
  - Stop: Size cap
  - Exit: n/a
  - Conditions: Measure how often Nifty gaps >= 5%
  - Data needed: Daily open/close history
  - Testable: yes | Claim: Gap recovery '99.9% impossible' | Clarity: high

**C. Forecasts to track**
- None.

**D. Comment**
The +/-5% asymmetry and the post-fall-month IV claim are concrete and testable, which makes this video valuable.  
Strike and delta numbers in the transcript are garbled, and the SL/TP/DT exit values (the core of the system) are missing.  

---

### Video 11: Intraday Trading FULL COURSE For Beginners in Hindi | Intraday Trading Kaise Kare | Stock market | Neeraj joshi | 8t0_xs0399g
Useful: PARTLY

**A. Key points**
1. Intraday (MIS) gives ~5x leverage: a Rs 989 share can be bought with ~Rs 198 margin (heard 'Rs 1 7' - transcript may be wrong).
2. Square off by 3:15 PM, 15 minutes before the 3:30 close (heard '3155' - transcript may be wrong).
3. Intraday short selling is allowed; the shares must be bought back before the close.
4. Stock selection: chart patterns, moving-average crossover, breakouts.
5. Market structure: higher highs + higher lows = uptrend; lower highs + lower lows = downtrend; equal highs/lows = range.
6. Three lows at the same level = strong support (buy possible, conditions not given); repeated rejection at a level = resistance.
7. S/R can be traded two ways: bounce, or break (a support break gives a sell).
8. Mark zones with TradingView's parallel-channel tool; trendlines act as dynamic S/R.

**B. Rules**
- **R1. Triple-touch support: 3 lows within a tight band = strong support; buy near it**
  - Type: intraday | Market: Indian stocks | Timeframe: timeframe not given
  - Entry: Near the support zone (trigger not given)
  - Stop: Below the zone
  - Exit: number not given
  - Conditions: Band width: number not given
  - Data needed: OHLC; swing-low detection
  - Testable: partly | Claim: none | Clarity: low
- **R2. Support breakdown sell: when price breaks below a strong support, go short**
  - Type: intraday | Market: Indian stocks | Timeframe: timeframe not given
  - Entry: On the break below support
  - Stop: Above the zone
  - Exit: number not given
  - Conditions: Break definition not given
  - Data needed: OHLC
  - Testable: partly | Claim: none | Clarity: low
- **R3. Structure filter: long only in a HH/HL sequence, short only in a LH/LL sequence**
  - Type: intraday | Market: any | Timeframe: any
  - Entry: Direction filter
  - Stop: n/a
  - Exit: n/a
  - Conditions: Needs a swing definition (e.g., N-bar fractals)
  - Data needed: OHLC
  - Testable: yes | Claim: none | Clarity: medium
- **R4. Time exit: close all intraday positions by 3:15 PM**
  - Type: intraday | Market: NSE cash | Timeframe: intraday
  - Entry: n/a
  - Stop: n/a
  - Exit: 3:15 PM
  - Conditions: n/a
  - Data needed: Intraday OHLC
  - Testable: yes | Claim: none | Clarity: high

**C. Forecasts to track**
- None.

**D. Comment**
Beginner material; all of it is known.  
5x is the broker's MIS leverage and is subject to SEBI margin rules; check current broker limits.  

---

### Video 12: LOW RISK Directional NIFTY Option Selling Strategy? | Profit Big?, Lose Small! | THE OPTION SCHOOL | Adrq6tH1lqI
Useful: YES

**A. Key points**
1. Bearish view because Nifty is near its all-time high: spot 26,188.
2. Structure: buy 26,000 PE, sell 25,800 PE (a bear put spread), plus sell 25,600 PE, buy 25,450 PE (a bull put spread below). Together a broken-wing put condor ('hump').
3. Margin ~Rs 80,000 per set; max loss ~Rs 1,900; target 2-3% of margin (Rs 1,600-2,500; Rs 3,000 mentioned); CLAIM: risk-reward 1:5.7.
4. Breakeven at expiry (30 Dec): 25,971. Above it the trade loses; below it the trade makes money.
5. Arithmetic check (my calculation, assuming a 65-qty lot): breakeven 25,971 means a net debit of ~29 points; 29 x 65 = ~Rs 1,885, close to the stated Rs 1,900. Max profit = (200 - 29) x 65 = ~Rs 11,100 between 25,600 and 25,800, so RR ~1:5.8, which matches. Below 25,450 the profit is still ~(200 - 29 - 150) x 65 = ~Rs 1,365. Upside is the only loss zone.
6. Results claimed: +Rs 889 (>1%), 2.4% in ~9 days, 2.8% (Rs 2,983) the next day after a fall (margin rose slightly), still ~1% on expiry day.
7. Management: with 10 lots (max loss Rs 19,000 on Rs 10 lakh), book 5 lots at ~2.4% and run the rest; book once profit exceeds 2.5-3% of margin.
8. Adjustment rules are only taught in paid workshops (not given).

**B. Rules**
- **R1. Directional put broken-wing condor: with Nifty near its ATH and a bearish view, buy ~ATM-188 PE (26,000), sell -200 (25,800), sell -400 (25,600), buy -550 (25,450) on the monthly expiry**
  - Type: options | Market: Nifty | Timeframe: ~1 month to expiry
  - Entry: Bearish view near ATH (exact trigger not given); strikes relative to spot as in the example
  - Stop: Defined risk ~Rs 1,900 per lot (net debit x qty); adjustments: not given
  - Exit: Book at 2.5-3% of margin, or at expiry
  - Conditions: Loss only above breakeven (lower long strike - net debit)
  - Data needed: Nifty option chain history (monthly)
  - Testable: yes | Claim: RR 1:5.7; 2.4% of margin in 9 days | Clarity: high
- **R2. Profit-booking rule: book 50% of lots at ~2.4% of margin; book the rest at 2.5-3% of margin or on expiry day**
  - Type: options | Market: Nifty | Timeframe: ~1 month
  - Entry: n/a
  - Stop: n/a
  - Exit: 50% at 2.4%; rest at >= 2.5-3%
  - Conditions: Applies to the condor above
  - Data needed: Daily mark-to-market of the position
  - Testable: yes | Claim: none | Clarity: high
- **R3. Risk budget: keep max loss <= ~1.9% of capital (Rs 19,000 on Rs 10 lakh for 10 lots)**
  - Type: options | Market: Nifty | Timeframe: any
  - Entry: Size lots so total max loss <= 1.9% of capital
  - Stop: n/a
  - Exit: n/a
  - Conditions: n/a
  - Data needed: Capital; max loss per lot
  - Testable: yes | Claim: none | Clarity: high

**C. Forecasts to track**
- Example trade: Nifty expected below 25,971 at the 30 Dec expiry (year not stated; probably Dec 2025). Already past; verify the outcome against history.

**D. Comment**
A well-specified, defined-risk structure whose numbers check out. Unusual feature: losses only above breakeven, a small profit even on a big fall.  
Weaknesses: the bearish trigger is just 'near ATH', and the adjustments are behind a paid workshop. The 2.5-3% target is small next to the ~14% max profit on margin; test holding longer.  

---

### Video 13: Intraday Profit 32,000 | Vwap strategy power | Nifty 50 Trading | Prajwaltrades01 | AmXKcxrVhFU
Useful: PARTLY

**A. Key points**
1. Pre-market: mark levels on the 15-min chart (not 1/2/5-min). Major resistance ~23,200; level 23,282; targets heard as 23,450 / 23,500 (transcript messy).
2. Expected a gap-up 'according to overall condition' (no criteria).
3. Entry trigger: a VWAP breakout on the 5-min Nifty FUTURES chart at or near the resistance zone, then buy a call option.
4. The resistance zone is where many traders tried to short (trap idea).

**B. Rules**
- **R1. Futures-VWAP breakout at a level: mark 15-min S/R before the open; when a Nifty futures 5-min candle closes above VWAP in or after the resistance zone, buy a call**
  - Type: options | Market: Nifty | Timeframe: 15m levels + 5m trigger
  - Entry: 5m futures close above VWAP near the marked resistance (strike not given)
  - Stop: number not given
  - Exit: Next marked level (e.g., 23,450 / 23,500 in the example)
  - Conditions: Level marking is discretionary
  - Data needed: Nifty futures 5m OHLCV; option prices
  - Testable: partly | Claim: none | Clarity: low

**C. Forecasts to track**
- None.

**D. Comment**
Using the futures chart for VWAP is a sound detail, because the index spot has no volume.  
Otherwise the levels are discretionary and there is no stop, so it is not testable as given.  

---

### Video 14: Breakout Trading Made SIMPLE in 10 Minutes | MambaFx | Bh_blDiokHQ
Useful: PARTLY

**A. Key points**
1. Trade any breakout: resistance, support or trendline, up or down.
2. Prepare before the US cash open at 6:30 a.m. Pacific (9:30 ET), when volume arrives: mark S/R, trendlines and structure in advance.
3. Execute on 5-min and 15-min; drop to 1-min to see the break.
4. A level is valid S/R if many wicks have touched it (example: 8 wicks).
5. Trade 'at a specific time with a specific index' (index not named).

**B. Rules**
- **R1. Open-session breakout: mark S/R and trendlines before the cash open; trade the first clean break once open volume arrives**
  - Type: intraday | Market: US indices (adapt: Nifty from 9:15 IST) | Timeframe: 5m / 15m (1m to see the break)
  - Entry: First break after the open (window length: number not given)
  - Stop: number not given
  - Exit: number not given
  - Conditions: Compare breakouts in the first 45 min vs later in the day
  - Data needed: Intraday OHLCV
  - Testable: partly | Claim: none | Clarity: low
- **R2. Level validity: count wick touches; many touches (example 8) = valid level**
  - Type: other | Market: any | Timeframe: 5m / 15m
  - Entry: n/a
  - Stop: n/a
  - Exit: n/a
  - Conditions: Minimum touches: number not given
  - Data needed: OHLC
  - Testable: partly | Claim: none | Clarity: low

**C. Forecasts to track**
- None.

**D. Comment**
The main idea is time-of-day: breakouts work best when the open's volume arrives. For India, test 9:15-10:00 breakouts against later ones.  
No stop or target, so the method is incomplete.  

---

### Video 15: 4 BEST Intraday Trading Strategies | Perfect Entry | Intraday Trading For Beginners in Share Market | Neeraj joshi | CdXPfxB08_o
Useful: YES

**A. Key points**
1. Strategy 1 (VWAP + 7 EMA, 5-min): change the EMA from the default 9 to 7.
2. Long conditions on the first 5-min candle (9:15-9:20): green; VWAP passes through the candle; 7 EMA below price.
3. Entry on a break of the first candle's high; SL slightly below its low; target 2x SL or a trailing SL.
4. Short mirror: red first candle, VWAP through it, 7 EMA above price; enter on a break of the low; SL slightly above the high; target 2x SL, trailing, or exit when price closes back above the 7 EMA.
5. Only one trade per day (limitation). CLAIM: higher chance of profit (no number).
6. Strategy 2 (horizontal S/R): short when a candle closes below support; SL above the breakdown candle (or above the range top if the range is tight); target 2x SL (example SL 12 pts -> target 24). Long mirror (SL 10 -> target 20), entering on the next candle after the breakout candle closes.
7. Volume filter: breakout candle volume above the volume moving average; without it there are many fake breakouts.
8. Skip if the breakout candle is very large (more than half the move already done, stop too wide).
9. Timeframes: 5/15-min for intraday, 1H/1D for swing; 1-min gives more fake signals.
10. Strategy 3: 50 EMA / 200 EMA crossover, with rising volume as confirmation.
11. The fourth strategy is cut off in the transcript (not given).

**B. Rules**
- **R1. 9:20 VWAP + 7 EMA long: first 5-min candle green, VWAP within its range, 7 EMA below price; buy on a break of that candle's high**
  - Type: intraday | Market: Indian stocks | Timeframe: 5m
  - Entry: Buy stop at the first-candle high after 9:20
  - Stop: Slightly below the first-candle low
  - Exit: 2x risk or trailing SL
  - Conditions: One trade/day
  - Data needed: Stock 5m OHLCV; VWAP; EMA7
  - Testable: yes | Claim: High success chance (number not given) | Clarity: high
- **R2. 9:20 VWAP + 7 EMA short: first candle red, VWAP within it, 7 EMA above price; short on a break of the first candle's low**
  - Type: intraday | Market: Indian stocks | Timeframe: 5m
  - Entry: Sell stop at the first-candle low after 9:20
  - Stop: Slightly above the first-candle high
  - Exit: 2x risk, trailing, or a close above EMA7
  - Conditions: One trade/day
  - Data needed: Stock 5m OHLCV; VWAP; EMA7
  - Testable: yes | Claim: none | Clarity: high
- **R3. Horizontal S/R breakout with volume: a candle closes beyond the level with volume > volume MA; enter on the next candle; target 2x SL**
  - Type: intraday | Market: Indian stocks / indices | Timeframe: 5m / 15m (1H / 1D for swing)
  - Entry: Open of the candle after the breakout close
  - Stop: Beyond the breakout candle (or beyond the range's other side if the range is tight)
  - Exit: 2x the stop distance
  - Conditions: Volume MA period not given (test 20); skip if the breakout candle is very large (size: number not given; test > 2x ATR)
  - Data needed: OHLCV
  - Testable: yes | Claim: none | Clarity: medium
- **R4. 50/200 EMA crossover with rising volume as confirmation**
  - Type: intraday | Market: any | Timeframe: 5m / 15m intraday; 1H / 1D swing
  - Entry: On the cross with volume rising
  - Stop: number not given
  - Exit: number not given
  - Conditions: Volume rule not numeric
  - Data needed: OHLCV
  - Testable: yes | Claim: none | Clarity: medium

**C. Forecasts to track**
- None.

**D. Comment**
Strategy 1 is the same as Video 20 but with a different third condition (EMA below price here, EMA below VWAP in Video 20), so test both.  
'VWAP through the first candle' is almost always true because VWAP starts inside the first bar; the real filters are candle colour and the EMA.  

---

### Video 16: Master Scalping || How to work on small Stop loss || ~ Mayank Raj | The Trade Room | DsZ0mYyQXec
Useful: PARTLY

**A. Key points**
1. Use the 15-min chart to judge whether buyers or sellers dominate (a gap-up day where pullbacks get bought).
2. Wait for a pullback; on the 1-min chart find a buyer zone; scalp in the direction of 15-min dominance.
3. Example: Nifty 20,700 CE (lot-50 era), bought ~97.7 with SL 94 (~3.7 pts), 20 lots = 1,000 qty; added 20 lots at ~98 with SL 96 (2,000 qty total).
4. SL at the low of a strong 1-min bullish candle on the option chart.
5. Target 1:3 risk-reward; trail the SL to cost when the recent high breaks.
6. Booked at ~104 (premium later reached 112-113); no regret because the trade was rule-based.
7. Timing: trades around 2:34-2:43 PM; planned a 3:00 PM 'zero hero' expiry trade; no setup by 3:08.
8. Broker promotion and margin details left out.

**B. Rules**
- **R1. 15m-bias / 1m-pullback option scalp: when the 15m chart shows buyer dominance, buy a near-ATM call on a strong 1-min bullish candle in the buyer zone after a pullback**
  - Type: options | Market: Nifty | Timeframe: 15m bias + 1m entry
  - Entry: On a strong 1-min bullish option candle after the pullback
  - Stop: Low of that 1-min candle (~2-4 premium points in the example)
  - Exit: 3R; move SL to cost after the previous high breaks
  - Conditions: 'Buyer dominance' not defined
  - Data needed: Nifty 15m OHLC; option 1m OHLC
  - Testable: partly | Claim: none | Clarity: medium
- **R2. Pyramiding: add the same size only when the SL can be raised so combined risk stays about the same (example SL 94 -> 96)**
  - Type: options | Market: Nifty | Timeframe: 1m
  - Entry: Add when price moves in favour
  - Stop: Raise SL on all lots
  - Exit: as above
  - Conditions: n/a
  - Data needed: Option 1m OHLC
  - Testable: partly | Claim: none | Clarity: medium
- **R3. Late-session expiry 'zero hero' trade around 3:00 PM**
  - Type: options | Market: Nifty | Timeframe: 1m
  - Entry: Around 3:00 PM on expiry (setup not given)
  - Stop: number not given
  - Exit: number not given
  - Conditions: n/a
  - Data needed: Option 1m OHLC
  - Testable: no | Claim: none | Clarity: low

**C. Forecasts to track**
- None.

**D. Comment**
Very small premium stops (2-4 points) on large quantity only work with excellent liquidity; slippage will matter in a backtest.  
'Buyer dominance' is undefined.  

---

### Video 17: Warren Buffett on The David Rubenstein Show - Nov. 2, 2016 | David Rubenstein | E-BBfZ8NIHs
Useful: PARTLY

**A. Key points**
1. Mostly biography (left out).
2. Bought businesses the market viewed as 'fossils' while they were cheap: the whole Washington Post Co. was valued at ~$80M in 1973, with almost no debt, while owning the paper, 4 TV stations and Newsweek.
3. Fast deal decisions: he can usually tell in 2-3 minutes whether a deal is likely; one deal was agreed at $100/share over a weekend.
4. Acquisition examples: ~$32-33B cash plus ~$4B debt (company not named in the transcript); another where 80% was bought for $4B and the remaining 20% later.
5. Macro view: US growth ~2% with population growth below 1% means real per-capita GDP adds ~$18-19k over 25 years (heard 'for a family of 4-5'; unit unclear - transcript may be wrong). People will live better in 20 years.
6. His tax opinion (people earning millions should pay >= 30% combined payroll + income tax) is a policy view, not a trading rule.

**B. Rules**
- **R1. Unloved-sector value: buy dominant, low-debt businesses when the market treats them as obsolete and the whole company trades below the value of its assets**
  - Type: investing | Market: any | Timeframe: years
  - Entry: When market value < sum of the assets' value (discount: number not given)
  - Stop: n/a
  - Exit: number not given
  - Conditions: Low debt
  - Data needed: Sum-of-parts valuation data
  - Testable: partly | Claim: none | Clarity: low

**C. Forecasts to track**
- Buffett (Nov 2016): US trend growth ~2%; per-capita GDP +~$18-19k over 25 years (by ~2041); living standards higher in 20 years (by ~2036). Track US real GDP per capita.

**D. Comment**
Thin investment content. The main takeaway is buying quality businesses when they are labelled obsolete.  
Not a trading source.  

---

### Video 18: Intraday Trading Strategies | Pivot Point Trading Strategy | CPR Trading Strategy | Neeraj joshi | F1S6OF5LFV8
Useful: YES

**A. Key points**
1. Pivot P = (previous High + Low + Close) / 3. Weekly/monthly pivots use the prior week's/month's H, L, C. R1-R3 and S1-S3 come from the standard indicator.
2. Open above P = bullish bias; open below P = bearish bias.
3. Open between P and R1: buy; T1 = R1, T2 = R2.
4. Open between P and S1: short or buy puts; T1 = S1, T2 = S2.
5. Above R2 = overbought, so don't buy; at or below S2 = oversold, so don't short. Don't set targets beyond R2/S2 (reversal likely).
6. CPR (3 lines): a wide gap between the lines means a sideways day, so no trade. A very narrow CPR (lines almost merge) means a trending day.
7. Narrow CPR + open above P: long (calls). Narrow CPR + open below P: short (puts). Targets R1 -> R2 or S1 -> S2.
8. Virgin CPR: if price never touches a day's CPR, extend it forward; it acts as strong S/R on later days.
9. The previous day's CPR acts as resistance or support when price returns to it.
10. Combine with price action or candles; fake signals still happen.

**B. Rules**
- **R1. Pivot open-location long: open between P and R1 (preferably with a narrow CPR); buy; T1 = R1, T2 = R2; never buy above R2**
  - Type: intraday | Market: Nifty / Indian stocks | Timeframe: daily levels, 5m execution
  - Entry: At or after the open (exact trigger not given)
  - Stop: Number not given (test: below P or below BC)
  - Exit: T1 R1, T2 R2
  - Conditions: No long above R2
  - Data needed: Daily H/L/C; intraday OHLC
  - Testable: yes | Claim: none | Clarity: medium
- **R2. Pivot open-location short: open between P and S1; short or buy puts; T1 = S1, T2 = S2; never short at or below S2**
  - Type: intraday | Market: Nifty / Indian stocks | Timeframe: daily levels, 5m execution
  - Entry: At or after the open (trigger not given)
  - Stop: Number not given (test: above P or above TC)
  - Exit: T1 S1, T2 S2
  - Conditions: No short at/below S2
  - Data needed: Daily H/L/C; intraday OHLC
  - Testable: yes | Claim: none | Clarity: medium
- **R3. CPR width filter: wide CPR = skip the day; narrow CPR = trend day, trade in the direction of the open vs P**
  - Type: intraday | Market: Nifty / Indian stocks | Timeframe: daily
  - Entry: Narrow CPR + open above P -> long; below P -> short
  - Stop: number not given
  - Exit: R1/R2 or S1/S2
  - Conditions: Width threshold not given (test: CPR width % of price in the bottom 20% of the last 20 days). Standard formulas, not stated in the video: BC = (H+L)/2, TC = 2P - BC
  - Data needed: Daily H/L/C
  - Testable: yes | Claim: Narrow CPR -> trending day | Clarity: medium
- **R4. Virgin CPR: if a day's CPR is never touched, extend it; on later days it acts as S/R (fade the first touch)**
  - Type: intraday | Market: Nifty / Indian stocks | Timeframe: daily levels
  - Entry: First touch of the untouched CPR on a later day
  - Stop: number not given
  - Exit: number not given
  - Conditions: n/a
  - Data needed: Daily H/L/C; intraday OHLC
  - Testable: yes | Claim: Acts as strong S/R | Clarity: medium
- **R5. Previous-day CPR as resistance: when price rallies into the prior day's CPR from below, short**
  - Type: intraday | Market: Nifty / Indian stocks | Timeframe: daily levels
  - Entry: Touch of the prior-day CPR from below
  - Stop: number not given
  - Exit: number not given
  - Conditions: Mirror for support from above
  - Data needed: Daily H/L/C; intraday OHLC
  - Testable: yes | Claim: none | Clarity: medium

**C. Forecasts to track**
- None.

**D. Comment**
The levels are fully computable, so this is easy to backtest.  
Weaknesses: there is no stop and no entry trigger after the open, and 'wide/narrow' CPR needs a numeric threshold.  

---

### Video 19: Multibagger Small Cap Stocks for Next 10 Years? | Markets Decoded | Grow With Abhii | FOwBR3nlDj8
Useful: YES

**A. Key points**
1. CLAIM: by the time retail investors start building positions, the stock has often already fallen ~30% from its all-time high.
2. Screen: operating profit margin > 10%; ROE > 15%; promoter holding at least ~50%; pledged holding minimal; 5-year sales CAGR > 10%; 5-year profit CAGR > 15%; FII + DII holding rising ('building phase').
3. Themes: water treatment (government focus; data centres need water reuse); medical-device exports (the domestic market alone limits growth).
4. Working-capital logic: an FD at 6% earns 6% a year, while capital that turns over faster earns 6% several times. Stuck working capital caps returns.
5. Risk example: a product mix that is not growing cash flow.
6. Example valuations: P/E ~81.1 and ~9.2 (stock names not in the transcript); DIIs trimmed one position.

**B. Rules**
- **R1. Small-cap quality-growth screen: OPM > 10%, ROE > 15%, promoter >= 50%, pledge ~0, 5y sales CAGR > 10%, 5y PAT CAGR > 15%, FII + DII % rising**
  - Type: investing | Market: Indian small caps | Timeframe: quarterly
  - Entry: Buy names that pass (rebalance: not given; test quarterly)
  - Stop: n/a
  - Exit: When criteria fail (my suggestion; speaker gave no exit)
  - Conditions: Max pledge %: number not given; quarters of FII/DII rise: number not given
  - Data needed: Fundamentals + quarterly shareholding
  - Testable: yes | Claim: Multibaggers over 10 years (no number) | Clarity: high
- **R2. Retail entry lag: stocks are ~30% below their ATH when retail starts buying**
  - Type: investing | Market: Indian small caps | Timeframe: quarterly
  - Entry: n/a
  - Stop: n/a
  - Exit: n/a
  - Conditions: Compare retail shareholding change with drawdown from ATH
  - Data needed: Shareholding pattern; price history
  - Testable: partly | Claim: ~30% fall from ATH as retail builds positions | Clarity: low
- **R3. Theme watchlist: water treatment / wastewater reuse tied to data centres; medical-device exporters**
  - Type: investing | Market: Indian stocks | Timeframe: years
  - Entry: n/a
  - Stop: n/a
  - Exit: n/a
  - Conditions: Qualitative
  - Data needed: Order books; export data
  - Testable: no | Claim: none | Clarity: medium
- **R4. Working-capital turnover: prefer a low or falling cash conversion cycle**
  - Type: investing | Market: Indian stocks | Timeframe: annual
  - Entry: Filter only
  - Stop: n/a
  - Exit: n/a
  - Conditions: Threshold: number not given
  - Data needed: Debtor, inventory and payable days
  - Testable: yes | Claim: none | Clarity: medium

**C. Forecasts to track**
- Theme: Indian water-treatment demand grows with the data-centre build-out (time frame not given; title says 'next 10 years'). Track water-treatment company order books 2027-2030.

**D. Comment**
A concrete screen with sensible thresholds.  
There is no valuation cap, so a stock at P/E 81 passes; add a P/E or PEG limit. 'FII/DII building' needs a numeric definition.  

---

### Video 20: Intraday Trading Strategies | 9.20 am Intraday Strategy - VWAP + MA Strategy | Neeraj joshi | GXSNSC3LHZY
Useful: YES

**A. Key points**
1. Step 0: check whether Nifty opened gap-up (bullish) or gap-down (bearish). Trade longs on gap-up days and shorts on gap-down days (gap size: number not given).
2. 5-min chart with VWAP and a 7-period EMA.
3. Long conditions on the first 5-min candle (9:15-9:20): green; VWAP inside the candle; 7 EMA below VWAP.
4. At 9:20 draw lines at the first candle's high and low; buy when a later candle breaks the high; SL at the first candle's low.
5. No fixed target; use a trailing SL. Example: buy Rs 893, SL Rs 885; move SL to entry (893) as price rises (trigger: number not given); at Rs 905 SL -> Rs 900; at Rs 910 SL -> Rs 905 (heard 'Rs 95' - transcript may be wrong).
6. Short: Nifty gap-down; first candle red; VWAP inside the body; 7 EMA above VWAP; short on a break of the first candle's low; SL at its high.
7. Scanner filters for longs: first 5-min close > first 5-min open; first 5-min open < VWAP; first 5-min close > VWAP.
8. Limitation: only one trade per day; trailing SL recommended.

**B. Rules**
- **R1. 9:20 long: Nifty gap-up; first 5-min candle green with open < VWAP < close; 7 EMA below VWAP; buy on a break of the first candle's high**
  - Type: intraday | Market: Indian stocks | Timeframe: 5m
  - Entry: Buy stop at the first-candle high after 9:20
  - Stop: First-candle low
  - Exit: Trailing SL (example: ~Rs 5 behind each Rs 5-7 gain; not exact) or end of day
  - Conditions: Gap size: number not given
  - Data needed: Nifty open vs prior close; stock 5m OHLCV; VWAP; EMA7
  - Testable: yes | Claim: none | Clarity: high
- **R2. 9:20 short: Nifty gap-down; first candle red with VWAP inside; 7 EMA above VWAP; short on a break of the first candle's low**
  - Type: intraday | Market: Indian stocks | Timeframe: 5m
  - Entry: Sell stop at the first-candle low after 9:20
  - Stop: First-candle high
  - Exit: Trailing SL or end of day
  - Conditions: Gap size: number not given
  - Data needed: as above
  - Testable: yes | Claim: none | Clarity: high
- **R3. Scanner: first-5-min close > open AND open < VWAP AND close > VWAP (longs); the reverse for shorts**
  - Type: intraday | Market: Indian stocks | Timeframe: 5m
  - Entry: Filter at 9:20
  - Stop: n/a
  - Exit: n/a
  - Conditions: Run on the whole F&O stock list
  - Data needed: 5m OHLCV for all stocks
  - Testable: yes | Claim: none | Clarity: high

**C. Forecasts to track**
- None.

**D. Comment**
Clear, mechanical and testable.  
On the first bar VWAP is roughly the typical price, so 'VWAP inside the candle' is nearly automatic, and 7 EMA vs VWAP on bar 1 mostly reflects yesterday's closes. The open < VWAP < close filter is the real condition. The gap threshold is missing.  

---

### Video 21: Candle Range Strategy समझो बिलकुल आसान तरीके से! Intraday Strategy by Priyank Sharma | HOLD with Priyank | HqkQjPZyplM
Useful: YES

**A. Key points**
1. Candle range: the first 15-min candle (9:15-9:30) high = RH, low = RL. Do nothing in the first 15 minutes.
2. The setup is better if the first 15-min candle is bigger than average (multiplier not given).
3. Execute on 5-min (or 3-min / 1-min). Range timeframe is 15m; a 30m/1h/3h range also works but gives fewer setups.
4. Breakout setup: a 5-min candle closes above RH. Never use one candle alone: the next candle must trade above that candle's high; enter on that break. SL below the breakout candle's low. T1 at least 1.5R (heard '1.5 आवर' = 1.5R - transcript may be wrong); T2 = previous day's high, a higher-timeframe level or liquidity.
5. Fakeout setup: a candle closes above RH, then a candle closes back inside the range. Short on a break of the first low formed after re-entry, or on a close below the breakout candle's low. SL just above. T1 1.5R; T2 the opposite side or a higher-timeframe low. Mirror at RL.
6. CLAIM on frequency: a 15m range gives 1-2 setups per week; a 30m range fewer; 'once in 20-50 days' was also mentioned for some setting (unclear which).
7. Example target 22,498 (Nifty).
8. Win rate not given ('find it by practising').

**B. Rules**
- **R1. 15m candle-range breakout: after a 5m close beyond RH (RL), enter when the next candle breaks the breakout candle's high (low)**
  - Type: intraday | Market: Nifty / Bank Nifty / stocks | Timeframe: 15m range, 5m entry (3m/1m ok)
  - Entry: Stop order at the breakout candle's high (long) / low (short)
  - Stop: Beyond the breakout candle's other extreme
  - Exit: T1 1.5R; T2 previous day's high/low or higher-timeframe level; add an end-of-day exit (not given)
  - Conditions: Prefer a first 15m candle larger than average
  - Data needed: Intraday 5m and 15m OHLC
  - Testable: yes | Claim: 1-2 setups per week on 15m | Clarity: high
- **R2. 15m candle-range fakeout: a 5m candle closes beyond RH, then one closes back inside; short on a break of the first swing low after re-entry (mirror at RL)**
  - Type: intraday | Market: Nifty / Bank Nifty / stocks | Timeframe: 15m range, 5m entry
  - Entry: Break of the first low after re-entry, or a close below the breakout candle's low
  - Stop: Just above the fakeout high
  - Exit: T1 1.5R; T2 RL or a higher-timeframe level
  - Conditions: n/a
  - Data needed: Intraday 5m and 15m OHLC
  - Testable: yes | Claim: none | Clarity: medium
- **R3. Range-size filter: trade only when the first 15m candle's range > the average 15m range**
  - Type: intraday | Market: Nifty / stocks | Timeframe: 15m
  - Entry: Filter only
  - Stop: n/a
  - Exit: n/a
  - Conditions: Lookback and multiplier not given (test 20 days, 1.2x)
  - Data needed: 15m OHLC
  - Testable: yes | Claim: Bigger first candle = better setup | Clarity: medium

**C. Forecasts to track**
- None.

**D. Comment**
A clear two-sided opening-range method with a fakeout variant; good for backtesting both on Nifty and Bank Nifty.  
No time stop is given; add an end-of-day exit.  

---

### Video 22: VWAP + 9 EMA + 21 EMA Strategy: 5-Minute Intraday Setup | SAHI | Hwq7wsAHjZo
Useful: YES

**A. Key points**
1. 5-min chart: VWAP + 9 EMA (fast) + 21 EMA (slow).
2. Long: price above VWAP and 9 EMA crosses above 21 EMA. Short: price below VWAP and 9 EMA crosses below 21 EMA.
3. Take a trade only when both indicators agree, and wait for the next candle's confirmation (for a short, price must not move back above VWAP).
4. SL slightly beyond the signal candle; target 1:2; then a trailing SL (example: a 1-point trail).
5. Options: the conditions must hold on BOTH the underlying and the option's own chart. For buying puts on a falling Nifty, the put chart must be above VWAP with a bullish 9/21 cross. If only the underlying qualifies, skip.
6. Platform promotion left out.

**B. Rules**
- **R1. VWAP + 9/21 EMA cross: long when price > VWAP and 9 EMA crosses above 21 EMA; short on the mirror; enter after a confirming next candle**
  - Type: intraday | Market: Nifty / Indian stocks | Timeframe: 5m
  - Entry: Next candle after the cross, if it confirms
  - Stop: Slightly beyond the signal candle
  - Exit: 2R, then trailing SL
  - Conditions: Both indicators must agree
  - Data needed: 5m OHLCV; VWAP; EMA9/21
  - Testable: yes | Claim: none | Clarity: high
- **R2. Dual-chart option filter: buy a CE/PE only if the option's own 5m chart also shows price > VWAP and 9 EMA > 21 EMA**
  - Type: options | Market: Nifty | Timeframe: 5m
  - Entry: Only when the underlying and the option chart both qualify
  - Stop: Slightly beyond the signal candle (option chart)
  - Exit: 2R, then trailing
  - Conditions: Skip if only the underlying qualifies
  - Data needed: Underlying + option 5m OHLCV
  - Testable: yes | Claim: High-probability setup (no number) | Clarity: high

**C. Forecasts to track**
- None.

**D. Comment**
A standard combination. The useful twist is requiring confirmation on the option's own chart, which filters out days when IV or theta drag the premium.  
The 'confirmation' candle is loosely defined.  

---

### Video 23: The Best 5-Minute Scalping Strategy (Simple & Profitable) | Tanisha Garg | KjPH6Fv1T6M
Useful: YES

**A. Key points**
1. 5-min chart with a 20 EMA.
2. Long step 1: a green candle closes from below to above the 20 EMA.
3. Step 2: within the next 2 candles, at least one red candle that still closes above the EMA.
4. Step 3: enter immediately when any later candle breaks that red candle's high (not on the close).
5. SL at the EMA level at entry (exit if a candle closes below the EMA); target 1:3.
6. Short mirror: a red candle closes from above to below the EMA; within the next 2 candles a green candle that closes below the EMA; enter on a break of its low; SL at the EMA; target 1:3.
7. The setup is invalid if a candle closes back across the EMA before the trigger.
8. Note: her free TradingView data was delayed 15 minutes; be careful with live data.

**B. Rules**
- **R1. 20 EMA cross-pullback long: green candle closes from below to above EMA20; one of the next 2 candles is red and closes above EMA20; buy on a break of that red candle's high**
  - Type: intraday | Market: any (Nifty / stocks) | Timeframe: 5m
  - Entry: Buy stop at the red candle's high
  - Stop: EMA20 value at entry (or a close below EMA20)
  - Exit: 3R
  - Conditions: Invalid if a close crosses back below EMA20 before the trigger
  - Data needed: 5m OHLC; EMA20
  - Testable: yes | Claim: none | Clarity: high
- **R2. 20 EMA cross-pullback short: red candle closes from above to below EMA20; one of the next 2 candles is green and closes below EMA20; short on a break of its low**
  - Type: intraday | Market: any (Nifty / stocks) | Timeframe: 5m
  - Entry: Sell stop at the green candle's low
  - Stop: EMA20 value at entry (or a close above EMA20)
  - Exit: 3R
  - Conditions: Invalid if a close crosses back above EMA20 before the trigger
  - Data needed: 5m OHLC; EMA20
  - Testable: yes | Claim: none | Clarity: high

**C. Forecasts to track**
- None.

**D. Comment**
Fully mechanical and well specified, a good backtest candidate.  
A 1:3 target on 5-min with the stop at the EMA is ambitious, so expect a low win rate; also test 1.5R and 2R.  

---

### Video 24: ORB + VWAP Trading Strategy in Hindi | Simple Intraday Setup for Nifty & Bank Nifty | Ecom Udaan | Kq3d-BemmRI
Useful: YES

**A. Key points**
1. ORB = the first 15-min candle's high and low (or the first three 5-min candles) on Nifty / Bank Nifty; trade on 1/3/5-min.
2. Market filters: strong opening, clear ORB, price respecting VWAP, narrow opening range preferred. ADX < 20 = no trade (example ADX 13 = skip); ADX period not given.
3. Long: a candle closes above the ORB high AND above VWAP; VWAP sloping up; check volume.
4. SL below the ORB (15-min low) or at VWAP. Minimum risk-reward 1:2 (heard '12' - transcript may be wrong).
5. Exits: a strong red candle closing below VWAP; a failed ORB retest; price stretched far from VWAP (distance not given); or trail to the previous candle's high/low.
6. Short: a candle closes below the ORB low with a volume spike; enter below the confirmation candle's low; SL at VWAP; target prior support or 1:2; exit on a strong green close above VWAP or a failed retest.
7. Risk per trade at most 1-1.5% of capital; stop trading for the day after 2 stop-losses in a row.
8. Exit if 2 of the conditions are in doubt.
9. CLAIM: success probability 'quite high' in the right conditions (no number).

**B. Rules**
- **R1. ORB + VWAP long: a 5m candle closes above the 15m ORB high and above an upward-sloping VWAP; enter**
  - Type: intraday | Market: Nifty / Bank Nifty | Timeframe: 15m ORB, 1/3/5m entry
  - Entry: On the 5m close above the ORB high and VWAP
  - Stop: VWAP or the ORB low
  - Exit: 2R; trail to the previous candle's low; exit on a strong red close below VWAP or a failed ORB retest
  - Conditions: ADX >= 20; volume confirmation
  - Data needed: 5m OHLCV (index futures for volume); VWAP; ADX
  - Testable: yes | Claim: High success probability (no number) | Clarity: high
- **R2. ORB + VWAP short: a candle closes below the ORB low with a volume spike; sell below the confirmation candle's low**
  - Type: intraday | Market: Nifty / Bank Nifty | Timeframe: 15m ORB, 5m entry
  - Entry: Break below the confirmation candle's low
  - Stop: VWAP
  - Exit: Prior support or 2R; exit on a strong green close above VWAP or a failed retest
  - Conditions: Volume spike size: number not given (test > 1.5x 20-bar average)
  - Data needed: 5m OHLCV; VWAP
  - Testable: yes | Claim: none | Clarity: medium
- **R3. ADX filter: skip ORB trades when ADX < 20**
  - Type: intraday | Market: Nifty / Bank Nifty | Timeframe: 5m or 15m (not given)
  - Entry: Filter only
  - Stop: n/a
  - Exit: n/a
  - Conditions: ADX period not given (test 14)
  - Data needed: OHLC; ADX
  - Testable: yes | Claim: none | Clarity: medium
- **R4. Daily loss stop: risk at most 1-1.5% per trade; stop for the day after 2 consecutive stop-losses**
  - Type: intraday | Market: any | Timeframe: daily
  - Entry: n/a
  - Stop: 1-1.5% of capital per trade
  - Exit: Stop trading after 2 straight losses
  - Conditions: n/a
  - Data needed: Trade log
  - Testable: yes | Claim: none | Clarity: high

**C. Forecasts to track**
- None.

**D. Comment**
Combines ORB, VWAP and ADX, and is testable.  
ADX at 9:30 mostly reflects the previous day's bars, so the ADX timeframe needs clarifying. The 'far from VWAP' exit needs a number (e.g., > 1 ATR).  

---

### Video 25: Sirf 1 Habit aur 21 Days - आपकी पूरी ट्रेडिंग बदल जाएगी | Trading Psychology Secret! | Stock Will | MpZBIseUUlg
Useful: NO - Generic psychology (stick to one exit method, 1:3 RR, 5-min nightly journal, 30-min Sunday review) with unsupported claims (+70% accuracy, 95% lose); no specific setup or unusual number.

---

## 1. Top 10 most promising rules
1. Video 20 R1/R3 (9:20 first-candle VWAP + 7 EMA with open < VWAP < close scanner): Fully mechanical, with exact scanner filters; can be run on all F&O stocks in a day.
2. Video 21 R1 (15m candle-range breakout, 2-candle confirmation, 1.5R): A clear opening-range rule with a built-in false-break filter and fixed targets.
3. Video 24 R1+R3 (ORB + VWAP with ADX >= 20 filter): Adds a measurable chop filter and a daily loss stop to a classic ORB.
4. Video 23 R1/R2 (20 EMA cross + pullback-candle break, 3R): Every step is defined, with no subjective drawing; easy to code.
5. Video 18 R3 (CPR width trend-day filter): Levels are computable from daily data; tests whether narrow CPR really predicts trend days.
6. Video 12 R1 (Nifty put broken-wing condor near ATH): Defined upside risk of ~Rs 1,900/lot; the speaker's numbers check out (RR ~1:5.7).
7. Video 10 R4 (start condors in the month after a sharp-fall month): A concrete IV-regime claim that can be checked with VIX and monthly returns.
8. Video 10 R3 (put-side asymmetry: -5% costs ~5x more than +5%): A quantified risk insight that should change how condor hedges are placed.
9. Video 22 R2 (option-chart confirmation for option buys): A simple filter against premium decay that most strategies ignore.
10. Video 19 R1 (small-cap OPM/ROE/promoter/growth screen): Clear numeric thresholds; easy to backtest on yearly fundamentals (add a valuation cap).

## 2. CSV
```csv
packet,video_id,title,rule,type,market,timeframe,entry,stop,exit,conditions,data_needed,testable,claim,clarity
Packet_2026-12-04_14,0C5KK_Pwvz0,Option Buying Hedging Strategy in Hindi - How to Hedge Bank Nifty Option Buying?,Bull call debit spread instead of a naked call: buy ATM call and sell a call ~100 points higher in the same (next) expiry; close both legs together,options,Nifty (title says Bank Nifty),intraday to 1 week,On a bullish signal (signal not given): buy ATM CE + sell ATM+100 CE together in the next expiry,Underlying below breakeven (= lower strike + net debit) or loss = net debit x qty,Both legs together at target (number not given) or stop,Avoid same-day expiry,Nifty intraday option chain premiums and greeks; spot 1-min/5-min,yes,Net theta about -30 -> about +0.8 after the hedge,medium
Packet_2026-12-04_14,0C5KK_Pwvz0,Option Buying Hedging Strategy in Hindi - How to Hedge Bank Nifty Option Buying?,Do not hedge-buy in same-day (0DTE) expiry; use the next expiry,options,Nifty/Bank Nifty,intraday to 1 week,At setup time choose the next expiry,n/a,At target/stop; days before expiry to exit: number not given,Compare 0DTE spreads vs next-expiry spreads on the same signals,Historical option chain for both expiries,yes,none,high
Packet_2026-12-04_14,0C5KK_Pwvz0,Option Buying Hedging Strategy in Hindi - How to Hedge Bank Nifty Option Buying?,"Pre-trade risk sizing for the spread: max loss = net debit x qty; budget ~Rs 5,000-8,000 for 2 lots x 25 in the example",options,Nifty,intraday to 1 week,Compute max loss before entry,Exit when spread value falls by the max-loss budget,n/a,Gemini's original max-loss formula is wrong; use net debit x qty,Option premiums at entry,partly,none,medium
Packet_2026-12-04_14,1yOSg-R0j0s,The Amazing 50 EMA & 200 EMA GOLDEN CROSS Strategy Nobody Talks About,"Golden-cross retest long: after 50 EMA crosses above 200 EMA, wait for a daily candle whose low touches the 50 EMA (or the 50-200 EMA zone) and closes above it; buy",swing,"BTC; any market (Nifty, stocks)",daily,Next open after the retest candle (retest window: number not given; test 20/40 days),Low of the retest candle,Death cross (50 EMA below 200 EMA); news exit not testable,Retest must come after the cross; 'crossover level' needs a fixed definition,Daily OHLC,yes,70-80% accuracy,medium
Packet_2026-12-04_14,1yOSg-R0j0s,The Amazing 50 EMA & 200 EMA GOLDEN CROSS Strategy Nobody Talks About,Death-cross retest short: mirror of the long; stop at high of the retest candle; exit on golden cross,swing,BTC; Indian futures (cash shorts cannot be held overnight),daily,Next open after a retest candle whose high touches the 50 EMA and closes below it,High of the retest candle,Golden cross,Same retest definition as the long,Daily OHLC,yes,70-80% accuracy,medium
Packet_2026-12-04_14,1yOSg-R0j0s,The Amazing 50 EMA & 200 EMA GOLDEN CROSS Strategy Nobody Talks About,Filter: never enter on the crossover candle itself; only after a retest,swing,any,daily,Only after the retest,as per main rule,as per main rule,Test vs entering at the cross,Daily OHLC,yes,Reduces false signals (no number),high
Packet_2026-12-04_14,5C7MpcUVdgs,India's Market Rally May Not Signal A New Bull Market: Veteran Investor Shankar Sharma Explains Why,"FII flow thrust: when monthly net FII equity inflow > Rs 1 lakh crore, measure the Nifty 50 return that month and over the next 1/3/6 months against the base rate",macro,Nifty 50,monthly,Test design: buy Nifty at the close of the inflow month (the speaker gave no entry),number not given,number not given,Check whether flows lead or follow price,NSDL FPI monthly flows; Nifty monthly closes,yes,Nifty gains >=13% with/after such a month,low
Packet_2026-12-04_14,5C7MpcUVdgs,India's Market Rally May Not Signal A New Bull Market: Veteran Investor Shankar Sharma Explains Why,EM allocation gap: India's ~8% weight in EM funds vs ~11% benchmark = foreign underweight; closing the gap would be a tailwind,macro,India equities,quarterly,n/a,n/a,n/a,Needs fund-positioning data,EPFR / EM fund allocation reports; MSCI EM weights,partly,India underweight ~8% vs ~11%,low
Packet_2026-12-04_14,5C7MpcUVdgs,India's Market Rally May Not Signal A New Bull Market: Veteran Investor Shankar Sharma Explains Why,"Narrow-rally rotation: after a rally led by banks/cement/auto, avoid those sectors for new buys and prefer technology-driven businesses",investing,Indian sector indices,monthly,New positions in non-rally sectors,number not given,number not given,"'Narrow rally' needs a number (e.g., % of stocks above 200 DMA)",Sector index returns; breadth data,partly,none,low
Packet_2026-12-04_14,5_XCr_vaq-c,"Why APL Apollo Crashed 29% Despite Tata Steel's Rs 2,301 Offer!","FII index-futures positioning extreme: log days when the FII net-short share of index futures is >= ~75% (77% on 26 Nov) and test Nifty's forward 5/10/20-day returns (contrarian test; my framing, the speaker calls it hedging)",macro,Nifty,daily,Test design: buy Nifty at the close of an extreme-short day,number not given,Fixed 5/10/20 days (test),"Threshold 75% is from the example, not the speaker",NSE participant-wise OI (daily),yes,none,medium
Packet_2026-12-04_14,5_XCr_vaq-c,"Why APL Apollo Crashed 29% Despite Tata Steel's Rs 2,301 Offer!",Regime filter: crude falling + banks recovering + breadth improving = stabilisation; crude rising + banks weak = elevated downside,macro,Nifty,daily/weekly,n/a,n/a,n/a,"Needs numbers (not given): e.g., Brent 20-day change, Bank Nifty vs 50 DMA, advance/decline ratio","Brent, Bank Nifty, NSE A/D data",partly,none,low
Packet_2026-12-04_14,5_XCr_vaq-c,"Why APL Apollo Crashed 29% Despite Tata Steel's Rs 2,301 Offer!","Corporate-action check: before acting on a large one-day % drop, check bonus/split ex-dates and use an adjusted price and quantity",other,Indian stocks,daily,n/a,n/a,n/a,Data hygiene for every backtest,Corporate-action calendar; adjusted prices,yes,none,high
Packet_2026-12-04_14,5_XCr_vaq-c,"Why APL Apollo Crashed 29% Despite Tata Steel's Rs 2,301 Offer!",An open-offer price far above market is not a target: don't buy just because the offer price is far above the market price,investing,Indian stocks,event,n/a,n/a,n/a,Offer may fail or cover limited shares,"Offer documents, acceptance ratios",partly,none,medium
Packet_2026-12-04_14,5gCJKCeqobg,Why This Investor Puts 85% of His Money in Just 4 Stocks | Kushal Lodha #407,Cash-conversion screen: 5-year cumulative OCF / cumulative PAT >= threshold (threshold not given; test 0.8); reject negative OCF,investing,Indian stocks,yearly,Buy stocks that pass,n/a,Exit if OCF turns negative or conversion falls below the threshold,Use at least 5 years of data,"Annual P&L + cash flow (e.g., Screener.in)",yes,none,medium
Packet_2026-12-04_14,5gCJKCeqobg,Why This Investor Puts 85% of His Money in Just 4 Stocks | Kushal Lodha #407,Cash-tax check: cash taxes paid / P&L tax expense should be close to 1 over 3-5 years; a persistently low ratio is a red flag,investing,Indian stocks,yearly,Filter only,n/a,Exit if the ratio drops sharply (number not given),Threshold number not given,Cash-flow statement tax paid; P&L tax expense,yes,none,medium
Packet_2026-12-04_14,5gCJKCeqobg,Why This Investor Puts 85% of His Money in Just 4 Stocks | Kushal Lodha #407,Working-capital trend: avoid companies where debtor days and inventory days rise while sales growth slows,investing,Indian stocks,yearly,Filter only,n/a,n/a,number not given,"Debtor days, inventory days, sales growth",partly,none,low
Packet_2026-12-04_14,5gCJKCeqobg,Why This Investor Puts 85% of His Money in Just 4 Stocks | Kushal Lodha #407,Concentration: ~85% in 4 high-conviction stocks that pass the cash-flow checks; hold ~5 years unless the cash-flow thesis breaks,investing,Indian stocks,5 years,After the screens pass,n/a,At 5 years or when cash flow turns materially negative,High risk; backtest vs a diversified basket from the same screen,Survivorship-free fundamentals,partly,none,medium
Packet_2026-12-04_14,5gChcFDxZt8,Best Multibagger Stocks to Invest in #ShareMarket | Fundamental Analysis | How to Select Stocks?,"Asset-cheap screen: market cap > Rs 500 cr AND total assets > Rs 1,000 cr AND market cap / total assets < 0.5",investing,Indian stocks (exclude banks/NBFCs),quarterly/annual,Buy names that pass (rebalance frequency not given),n/a,number not given,Exclude financials,"Market cap, total assets",yes,Multibagger candidates (no number),high
Packet_2026-12-04_14,5gChcFDxZt8,Best Multibagger Stocks to Invest in #ShareMarket | Fundamental Analysis | How to Select Stocks?,Leverage/liquidity filter: debt-to-equity < 2.5 (prefer < 2) AND current ratio > 1,investing,Indian stocks,annual,Filter only,n/a,n/a,Combine with the asset screen,"Debt, equity, current assets, current liabilities",yes,none,high
Packet_2026-12-04_14,5gChcFDxZt8,Best Multibagger Stocks to Invest in #ShareMarket | Fundamental Analysis | How to Select Stocks?,"Valuation/growth filter: low P/E, low P/B, high 5-year CAGR",investing,Indian stocks,annual,Filter only,n/a,n/a,Thresholds: number not given,"P/E, P/B, 5-year sales/profit CAGR",partly,none,low
Packet_2026-12-04_14,5mzdMWzWUSo,Find Perfect Entry and Exit using Multi Timeframe Analysis |Price Action| Price lesson Hindi,"MTF alignment trade: all of 4H, 1H and 15M bullish (or all bearish); enter on a 15M close above the consolidation high (below the low for shorts)",swing,Nifty / Indian stocks,4H / 1H / 15M,Close of a strong 15M candle beyond the consolidation (momentum definition not given; suggest price > rising 20 EMA on each timeframe),Just beyond the trendline or the 15M consolidation extreme,Next 4H swing high (long) / swing low (short),All three timeframes aligned,Intraday OHLC at 15M/1H/4H,partly,none,medium
Packet_2026-12-04_14,5mzdMWzWUSo,Find Perfect Entry and Exit using Multi Timeframe Analysis |Price Action| Price lesson Hindi,Wait rule: no entry while 15M momentum opposes the higher timeframes; enter on the first 15M candle that closes beyond the consolidation after the shift,intraday,Nifty / Indian stocks,15M,First candle closing beyond the consolidation after the shift,as main rule,as main rule,'Strong candle' not defined,Intraday OHLC,partly,none,medium
Packet_2026-12-04_14,5woO0OmKaJ8,Warren Buffett: The Easiest Way To Value Stocks,Margin of safety: buy when price < intrinsic value x (1 - MOS); exit near intrinsic value,investing,any,years,Price < IV x (1 - MOS); MOS number not given,n/a,Price >= intrinsic value,Valuation method not given,Fundamentals for an intrinsic-value model,partly,none,low
Packet_2026-12-04_14,5woO0OmKaJ8,Warren Buffett: The Easiest Way To Value Stocks,Capital-light preference: favour low capex/sales and low or negative working capital,investing,any,annual,Filter only,n/a,If capital needs rise (number not given),Thresholds: number not given,"Capex, sales, working capital, ROCE",yes,none,medium
Packet_2026-12-04_14,5woO0OmKaJ8,Warren Buffett: The Easiest Way To Value Stocks,"Cheap-basket diversification: when buying statistically cheap stocks, hold a basket rather than a few names",investing,any,annual,Equal-weight basket of the cheapest names (count: number not given),n/a,Periodic rebalance,"Applies to cheap/value baskets, not quality picks",P/B or P/E deciles,yes,none,medium
Packet_2026-12-04_14,5woO0OmKaJ8,Warren Buffett: The Easiest Way To Value Stocks,Moat filter: skip businesses with intense competition and no durable advantage,investing,any,n/a,Filter only,n/a,n/a,Qualitative,Industry analysis,no,none,low
Packet_2026-12-04_14,69eD8f11Z5g,Breakout Trading Strategy Explained | Advance Price Action & Volume Guide,Confirmation-candle breakout: breakout candle closes beyond the level with volume > 20-bar average (20 is my suggestion; speaker says 'high'); enter at the close of the next candle if it closes beyond the breakout candle's high/low,intraday,any,timeframe not given,Close of the confirmation candle,Beyond the breakout candle's opposite extreme,Number not given (test 1.5R / 2R / trailing),High volume on the breakout candle,OHLCV,yes,none,medium
Packet_2026-12-04_14,69eD8f11Z5g,Breakout Trading Strategy Explained | Advance Price Action & Volume Guide,"Retest entry: after a breakout, wait for price to return to the breakout level; enter on a candle that closes back in the breakout direction",swing,any,timeframe not given,Close of the confirming candle at the retest,Beyond the breakout candle's opposite extreme,number not given,Test separately from the confirmation-candle entry,OHLCV,yes,none,medium
Packet_2026-12-04_14,69eD8f11Z5g,Breakout Trading Strategy Explained | Advance Price Action & Volume Guide,Trendline reversal filter: require trendline break + break of the most recent swing point + high-volume breakout candle; then retest + confirming candle,swing,any,timeframe not given,After retest and confirming candle,Beyond the breakout candle,number not given,Trendline drawing is subjective,OHLCV; swing-point algorithm,partly,none,medium
Packet_2026-12-04_14,69eD8f11Z5g,Breakout Trading Strategy Explained | Advance Price Action & Volume Guide,"Demand-zone bias: if a breakout happens near a strong demand zone, take longs only",other,any,n/a,Long only,as above,n/a,'Strong demand zone' not defined,n/a,no,none,low
Packet_2026-12-04_14,8pu3cRe8hIQ,Iron Condor Adjustment in Hindi | Trade Fas Jaye To Loss Kaise Kam Karein? | Theta Gainers,"Monthly Nifty iron condor: sell ~28-30 delta call and put on the monthly expiry; buy wings (heard 27,200 / 25,500)",options,Nifty,monthly expiry,At the start of the monthly series (entry day not given),"Total loss Rs 12,000 (lot count unclear)",TP: number not given; DT time exit: number not given,Wing distance from spot: number not given,Nifty option chain history with IV/greeks,yes,Monthly profits ~Rs 7k / 7k / 10k / 12k in the examples,medium
Packet_2026-12-04_14,8pu3cRe8hIQ,Iron Condor Adjustment in Hindi | Trade Fas Jaye To Loss Kaise Kam Karein? | Theta Gainers,"Gradual adjustment: when one side is tested, roll the untested short side toward the market in steps; never straight to the tested short strike (no instant iron fly)",options,Nifty,monthly expiry,Adjust when the tested side's premium/IV rises (trigger: number not given),as main rule,as main rule,Step size: number not given,Option chain history,partly,Natural behaviour '70% of the time' (context unclear),medium
Packet_2026-12-04_14,8pu3cRe8hIQ,Iron Condor Adjustment in Hindi | Trade Fas Jaye To Loss Kaise Kam Karein? | Theta Gainers,Downside asymmetry: give the put side more protection (wider strikes or extra puts) because an equal % fall costs ~4-5x more than a rise,options,Nifty,monthly expiry,At entry: skew protection to the put side,as main rule,as main rule,Compare P&L for +5% vs -5% monthly moves,Option chain + India VIX history,yes,"+5% move ~ -Rs 1,000 vs -5% move ~ -Rs 4,800-4,900",high
Packet_2026-12-04_14,8pu3cRe8hIQ,Iron Condor Adjustment in Hindi | Trade Fas Jaye To Loss Kaise Kam Karein? | Theta Gainers,"IV-regime seasonality: start condors in the month after a sharp-fall month, when IV is elevated",options,Nifty,monthly,First day of the month after a fall month (fall size: number not given; example ~5%),as main rule,as main rule,"Define a 'fall month' (e.g., Nifty <= -5%)",Nifty monthly returns; India VIX; condor P&L,yes,Post-fall months are the highest-profit months,medium
Packet_2026-12-04_14,8pu3cRe8hIQ,Iron Condor Adjustment in Hindi | Trade Fas Jaye To Loss Kaise Kam Karein? | Theta Gainers,"Gap-risk cap: a gap of 5-6% or more cannot be adjusted, so keep size small (1-10 lots)",options,Nifty,monthly,n/a,Size cap,n/a,Measure how often Nifty gaps >= 5%,Daily open/close history,yes,Gap recovery '99.9% impossible',high
Packet_2026-12-04_14,8t0_xs0399g,Intraday Trading FULL COURSE For Beginners in Hindi | Intraday Trading Kaise Kare | Stock market,Triple-touch support: 3 lows within a tight band = strong support; buy near it,intraday,Indian stocks,timeframe not given,Near the support zone (trigger not given),Below the zone,number not given,Band width: number not given,OHLC; swing-low detection,partly,none,low
Packet_2026-12-04_14,8t0_xs0399g,Intraday Trading FULL COURSE For Beginners in Hindi | Intraday Trading Kaise Kare | Stock market,"Support breakdown sell: when price breaks below a strong support, go short",intraday,Indian stocks,timeframe not given,On the break below support,Above the zone,number not given,Break definition not given,OHLC,partly,none,low
Packet_2026-12-04_14,8t0_xs0399g,Intraday Trading FULL COURSE For Beginners in Hindi | Intraday Trading Kaise Kare | Stock market,"Structure filter: long only in a HH/HL sequence, short only in a LH/LL sequence",intraday,any,any,Direction filter,n/a,n/a,"Needs a swing definition (e.g., N-bar fractals)",OHLC,yes,none,medium
Packet_2026-12-04_14,8t0_xs0399g,Intraday Trading FULL COURSE For Beginners in Hindi | Intraday Trading Kaise Kare | Stock market,Time exit: close all intraday positions by 3:15 PM,intraday,NSE cash,intraday,n/a,n/a,3:15 PM,n/a,Intraday OHLC,yes,none,high
Packet_2026-12-04_14,Adrq6tH1lqI,"LOW RISK Directional NIFTY Option Selling Strategy? | Profit Big?, Lose Small!","Directional put broken-wing condor: with Nifty near its ATH and a bearish view, buy ~ATM-188 PE (26,000), sell -200 (25,800), sell -400 (25,600), buy -550 (25,450) on the monthly expiry",options,Nifty,~1 month to expiry,Bearish view near ATH (exact trigger not given); strikes relative to spot as in the example,"Defined risk ~Rs 1,900 per lot (net debit x qty); adjustments: not given","Book at 2.5-3% of margin, or at expiry",Loss only above breakeven (lower long strike - net debit),Nifty option chain history (monthly),yes,RR 1:5.7; 2.4% of margin in 9 days,high
Packet_2026-12-04_14,Adrq6tH1lqI,"LOW RISK Directional NIFTY Option Selling Strategy? | Profit Big?, Lose Small!",Profit-booking rule: book 50% of lots at ~2.4% of margin; book the rest at 2.5-3% of margin or on expiry day,options,Nifty,~1 month,n/a,n/a,50% at 2.4%; rest at >= 2.5-3%,Applies to the condor above,Daily mark-to-market of the position,yes,none,high
Packet_2026-12-04_14,Adrq6tH1lqI,"LOW RISK Directional NIFTY Option Selling Strategy? | Profit Big?, Lose Small!","Risk budget: keep max loss <= ~1.9% of capital (Rs 19,000 on Rs 10 lakh for 10 lots)",options,Nifty,any,Size lots so total max loss <= 1.9% of capital,n/a,n/a,n/a,Capital; max loss per lot,yes,none,high
Packet_2026-12-04_14,AmXKcxrVhFU,"Intraday Profit 32,000 | Vwap strategy power | Nifty 50 Trading","Futures-VWAP breakout at a level: mark 15-min S/R before the open; when a Nifty futures 5-min candle closes above VWAP in or after the resistance zone, buy a call",options,Nifty,15m levels + 5m trigger,5m futures close above VWAP near the marked resistance (strike not given),number not given,"Next marked level (e.g., 23,450 / 23,500 in the example)",Level marking is discretionary,Nifty futures 5m OHLCV; option prices,partly,none,low
Packet_2026-12-04_14,Bh_blDiokHQ,Breakout Trading Made SIMPLE in 10 Minutes,Open-session breakout: mark S/R and trendlines before the cash open; trade the first clean break once open volume arrives,intraday,US indices (adapt: Nifty from 9:15 IST),5m / 15m (1m to see the break),First break after the open (window length: number not given),number not given,number not given,Compare breakouts in the first 45 min vs later in the day,Intraday OHLCV,partly,none,low
Packet_2026-12-04_14,Bh_blDiokHQ,Breakout Trading Made SIMPLE in 10 Minutes,Level validity: count wick touches; many touches (example 8) = valid level,other,any,5m / 15m,n/a,n/a,n/a,Minimum touches: number not given,OHLC,partly,none,low
Packet_2026-12-04_14,CdXPfxB08_o,4 BEST Intraday Trading Strategies | Perfect Entry | Intraday Trading For Beginners in Share Market,"9:20 VWAP + 7 EMA long: first 5-min candle green, VWAP within its range, 7 EMA below price; buy on a break of that candle's high",intraday,Indian stocks,5m,Buy stop at the first-candle high after 9:20,Slightly below the first-candle low,2x risk or trailing SL,One trade/day,Stock 5m OHLCV; VWAP; EMA7,yes,High success chance (number not given),high
Packet_2026-12-04_14,CdXPfxB08_o,4 BEST Intraday Trading Strategies | Perfect Entry | Intraday Trading For Beginners in Share Market,"9:20 VWAP + 7 EMA short: first candle red, VWAP within it, 7 EMA above price; short on a break of the first candle's low",intraday,Indian stocks,5m,Sell stop at the first-candle low after 9:20,Slightly above the first-candle high,"2x risk, trailing, or a close above EMA7",One trade/day,Stock 5m OHLCV; VWAP; EMA7,yes,none,high
Packet_2026-12-04_14,CdXPfxB08_o,4 BEST Intraday Trading Strategies | Perfect Entry | Intraday Trading For Beginners in Share Market,Horizontal S/R breakout with volume: a candle closes beyond the level with volume > volume MA; enter on the next candle; target 2x SL,intraday,Indian stocks / indices,5m / 15m (1H / 1D for swing),Open of the candle after the breakout close,Beyond the breakout candle (or beyond the range's other side if the range is tight),2x the stop distance,Volume MA period not given (test 20); skip if the breakout candle is very large (size: number not given; test > 2x ATR),OHLCV,yes,none,medium
Packet_2026-12-04_14,CdXPfxB08_o,4 BEST Intraday Trading Strategies | Perfect Entry | Intraday Trading For Beginners in Share Market,50/200 EMA crossover with rising volume as confirmation,intraday,any,5m / 15m intraday; 1H / 1D swing,On the cross with volume rising,number not given,number not given,Volume rule not numeric,OHLCV,yes,none,medium
Packet_2026-12-04_14,DsZ0mYyQXec,Master Scalping || How to work on small Stop loss || ~ Mayank Raj,"15m-bias / 1m-pullback option scalp: when the 15m chart shows buyer dominance, buy a near-ATM call on a strong 1-min bullish candle in the buyer zone after a pullback",options,Nifty,15m bias + 1m entry,On a strong 1-min bullish option candle after the pullback,Low of that 1-min candle (~2-4 premium points in the example),3R; move SL to cost after the previous high breaks,'Buyer dominance' not defined,Nifty 15m OHLC; option 1m OHLC,partly,none,medium
Packet_2026-12-04_14,DsZ0mYyQXec,Master Scalping || How to work on small Stop loss || ~ Mayank Raj,Pyramiding: add the same size only when the SL can be raised so combined risk stays about the same (example SL 94 -> 96),options,Nifty,1m,Add when price moves in favour,Raise SL on all lots,as above,n/a,Option 1m OHLC,partly,none,medium
Packet_2026-12-04_14,DsZ0mYyQXec,Master Scalping || How to work on small Stop loss || ~ Mayank Raj,Late-session expiry 'zero hero' trade around 3:00 PM,options,Nifty,1m,Around 3:00 PM on expiry (setup not given),number not given,number not given,n/a,Option 1m OHLC,no,none,low
Packet_2026-12-04_14,E-BBfZ8NIHs,"Warren Buffett on The David Rubenstein Show - Nov. 2, 2016","Unloved-sector value: buy dominant, low-debt businesses when the market treats them as obsolete and the whole company trades below the value of its assets",investing,any,years,When market value < sum of the assets' value (discount: number not given),n/a,number not given,Low debt,Sum-of-parts valuation data,partly,none,low
Packet_2026-12-04_14,F1S6OF5LFV8,Intraday Trading Strategies | Pivot Point Trading Strategy | CPR Trading Strategy,"Pivot open-location long: open between P and R1 (preferably with a narrow CPR); buy; T1 = R1, T2 = R2; never buy above R2",intraday,Nifty / Indian stocks,"daily levels, 5m execution",At or after the open (exact trigger not given),Number not given (test: below P or below BC),"T1 R1, T2 R2",No long above R2,Daily H/L/C; intraday OHLC,yes,none,medium
Packet_2026-12-04_14,F1S6OF5LFV8,Intraday Trading Strategies | Pivot Point Trading Strategy | CPR Trading Strategy,"Pivot open-location short: open between P and S1; short or buy puts; T1 = S1, T2 = S2; never short at or below S2",intraday,Nifty / Indian stocks,"daily levels, 5m execution",At or after the open (trigger not given),Number not given (test: above P or above TC),"T1 S1, T2 S2",No short at/below S2,Daily H/L/C; intraday OHLC,yes,none,medium
Packet_2026-12-04_14,F1S6OF5LFV8,Intraday Trading Strategies | Pivot Point Trading Strategy | CPR Trading Strategy,"CPR width filter: wide CPR = skip the day; narrow CPR = trend day, trade in the direction of the open vs P",intraday,Nifty / Indian stocks,daily,Narrow CPR + open above P -> long; below P -> short,number not given,R1/R2 or S1/S2,"Width threshold not given (test: CPR width % of price in the bottom 20% of the last 20 days). Standard formulas, not stated in the video: BC = (H+L)/2, TC = 2P - BC",Daily H/L/C,yes,Narrow CPR -> trending day,medium
Packet_2026-12-04_14,F1S6OF5LFV8,Intraday Trading Strategies | Pivot Point Trading Strategy | CPR Trading Strategy,"Virgin CPR: if a day's CPR is never touched, extend it; on later days it acts as S/R (fade the first touch)",intraday,Nifty / Indian stocks,daily levels,First touch of the untouched CPR on a later day,number not given,number not given,n/a,Daily H/L/C; intraday OHLC,yes,Acts as strong S/R,medium
Packet_2026-12-04_14,F1S6OF5LFV8,Intraday Trading Strategies | Pivot Point Trading Strategy | CPR Trading Strategy,"Previous-day CPR as resistance: when price rallies into the prior day's CPR from below, short",intraday,Nifty / Indian stocks,daily levels,Touch of the prior-day CPR from below,number not given,number not given,Mirror for support from above,Daily H/L/C; intraday OHLC,yes,none,medium
Packet_2026-12-04_14,FOwBR3nlDj8,Multibagger Small Cap Stocks for Next 10 Years? | Markets Decoded,"Small-cap quality-growth screen: OPM > 10%, ROE > 15%, promoter >= 50%, pledge ~0, 5y sales CAGR > 10%, 5y PAT CAGR > 15%, FII + DII % rising",investing,Indian small caps,quarterly,Buy names that pass (rebalance: not given; test quarterly),n/a,When criteria fail (my suggestion; speaker gave no exit),Max pledge %: number not given; quarters of FII/DII rise: number not given,Fundamentals + quarterly shareholding,yes,Multibaggers over 10 years (no number),high
Packet_2026-12-04_14,FOwBR3nlDj8,Multibagger Small Cap Stocks for Next 10 Years? | Markets Decoded,Retail entry lag: stocks are ~30% below their ATH when retail starts buying,investing,Indian small caps,quarterly,n/a,n/a,n/a,Compare retail shareholding change with drawdown from ATH,Shareholding pattern; price history,partly,~30% fall from ATH as retail builds positions,low
Packet_2026-12-04_14,FOwBR3nlDj8,Multibagger Small Cap Stocks for Next 10 Years? | Markets Decoded,Theme watchlist: water treatment / wastewater reuse tied to data centres; medical-device exporters,investing,Indian stocks,years,n/a,n/a,n/a,Qualitative,Order books; export data,no,none,medium
Packet_2026-12-04_14,FOwBR3nlDj8,Multibagger Small Cap Stocks for Next 10 Years? | Markets Decoded,Working-capital turnover: prefer a low or falling cash conversion cycle,investing,Indian stocks,annual,Filter only,n/a,n/a,Threshold: number not given,"Debtor, inventory and payable days",yes,none,medium
Packet_2026-12-04_14,GXSNSC3LHZY,Intraday Trading Strategies | 9.20 am Intraday Strategy - VWAP + MA Strategy,9:20 long: Nifty gap-up; first 5-min candle green with open < VWAP < close; 7 EMA below VWAP; buy on a break of the first candle's high,intraday,Indian stocks,5m,Buy stop at the first-candle high after 9:20,First-candle low,Trailing SL (example: ~Rs 5 behind each Rs 5-7 gain; not exact) or end of day,Gap size: number not given,Nifty open vs prior close; stock 5m OHLCV; VWAP; EMA7,yes,none,high
Packet_2026-12-04_14,GXSNSC3LHZY,Intraday Trading Strategies | 9.20 am Intraday Strategy - VWAP + MA Strategy,9:20 short: Nifty gap-down; first candle red with VWAP inside; 7 EMA above VWAP; short on a break of the first candle's low,intraday,Indian stocks,5m,Sell stop at the first-candle low after 9:20,First-candle high,Trailing SL or end of day,Gap size: number not given,as above,yes,none,high
Packet_2026-12-04_14,GXSNSC3LHZY,Intraday Trading Strategies | 9.20 am Intraday Strategy - VWAP + MA Strategy,Scanner: first-5-min close > open AND open < VWAP AND close > VWAP (longs); the reverse for shorts,intraday,Indian stocks,5m,Filter at 9:20,n/a,n/a,Run on the whole F&O stock list,5m OHLCV for all stocks,yes,none,high
Packet_2026-12-04_14,HqkQjPZyplM,Candle Range Strategy समझो बिलकुल आसान तरीके से! Intraday Strategy by Priyank Sharma,"15m candle-range breakout: after a 5m close beyond RH (RL), enter when the next candle breaks the breakout candle's high (low)",intraday,Nifty / Bank Nifty / stocks,"15m range, 5m entry (3m/1m ok)",Stop order at the breakout candle's high (long) / low (short),Beyond the breakout candle's other extreme,T1 1.5R; T2 previous day's high/low or higher-timeframe level; add an end-of-day exit (not given),Prefer a first 15m candle larger than average,Intraday 5m and 15m OHLC,yes,1-2 setups per week on 15m,high
Packet_2026-12-04_14,HqkQjPZyplM,Candle Range Strategy समझो बिलकुल आसान तरीके से! Intraday Strategy by Priyank Sharma,"15m candle-range fakeout: a 5m candle closes beyond RH, then one closes back inside; short on a break of the first swing low after re-entry (mirror at RL)",intraday,Nifty / Bank Nifty / stocks,"15m range, 5m entry","Break of the first low after re-entry, or a close below the breakout candle's low",Just above the fakeout high,T1 1.5R; T2 RL or a higher-timeframe level,n/a,Intraday 5m and 15m OHLC,yes,none,medium
Packet_2026-12-04_14,HqkQjPZyplM,Candle Range Strategy समझो बिलकुल आसान तरीके से! Intraday Strategy by Priyank Sharma,Range-size filter: trade only when the first 15m candle's range > the average 15m range,intraday,Nifty / stocks,15m,Filter only,n/a,n/a,"Lookback and multiplier not given (test 20 days, 1.2x)",15m OHLC,yes,Bigger first candle = better setup,medium
Packet_2026-12-04_14,Hwq7wsAHjZo,VWAP + 9 EMA + 21 EMA Strategy: 5-Minute Intraday Setup,VWAP + 9/21 EMA cross: long when price > VWAP and 9 EMA crosses above 21 EMA; short on the mirror; enter after a confirming next candle,intraday,Nifty / Indian stocks,5m,"Next candle after the cross, if it confirms",Slightly beyond the signal candle,"2R, then trailing SL",Both indicators must agree,5m OHLCV; VWAP; EMA9/21,yes,none,high
Packet_2026-12-04_14,Hwq7wsAHjZo,VWAP + 9 EMA + 21 EMA Strategy: 5-Minute Intraday Setup,Dual-chart option filter: buy a CE/PE only if the option's own 5m chart also shows price > VWAP and 9 EMA > 21 EMA,options,Nifty,5m,Only when the underlying and the option chart both qualify,Slightly beyond the signal candle (option chart),"2R, then trailing",Skip if only the underlying qualifies,Underlying + option 5m OHLCV,yes,High-probability setup (no number),high
Packet_2026-12-04_14,KjPH6Fv1T6M,The Best 5-Minute Scalping Strategy (Simple & Profitable),20 EMA cross-pullback long: green candle closes from below to above EMA20; one of the next 2 candles is red and closes above EMA20; buy on a break of that red candle's high,intraday,any (Nifty / stocks),5m,Buy stop at the red candle's high,EMA20 value at entry (or a close below EMA20),3R,Invalid if a close crosses back below EMA20 before the trigger,5m OHLC; EMA20,yes,none,high
Packet_2026-12-04_14,KjPH6Fv1T6M,The Best 5-Minute Scalping Strategy (Simple & Profitable),20 EMA cross-pullback short: red candle closes from above to below EMA20; one of the next 2 candles is green and closes below EMA20; short on a break of its low,intraday,any (Nifty / stocks),5m,Sell stop at the green candle's low,EMA20 value at entry (or a close above EMA20),3R,Invalid if a close crosses back above EMA20 before the trigger,5m OHLC; EMA20,yes,none,high
Packet_2026-12-04_14,Kq3d-BemmRI,ORB + VWAP Trading Strategy in Hindi | Simple Intraday Setup for Nifty & Bank Nifty,ORB + VWAP long: a 5m candle closes above the 15m ORB high and above an upward-sloping VWAP; enter,intraday,Nifty / Bank Nifty,"15m ORB, 1/3/5m entry",On the 5m close above the ORB high and VWAP,VWAP or the ORB low,2R; trail to the previous candle's low; exit on a strong red close below VWAP or a failed ORB retest,ADX >= 20; volume confirmation,5m OHLCV (index futures for volume); VWAP; ADX,yes,High success probability (no number),high
Packet_2026-12-04_14,Kq3d-BemmRI,ORB + VWAP Trading Strategy in Hindi | Simple Intraday Setup for Nifty & Bank Nifty,ORB + VWAP short: a candle closes below the ORB low with a volume spike; sell below the confirmation candle's low,intraday,Nifty / Bank Nifty,"15m ORB, 5m entry",Break below the confirmation candle's low,VWAP,Prior support or 2R; exit on a strong green close above VWAP or a failed retest,Volume spike size: number not given (test > 1.5x 20-bar average),5m OHLCV; VWAP,yes,none,medium
Packet_2026-12-04_14,Kq3d-BemmRI,ORB + VWAP Trading Strategy in Hindi | Simple Intraday Setup for Nifty & Bank Nifty,ADX filter: skip ORB trades when ADX < 20,intraday,Nifty / Bank Nifty,5m or 15m (not given),Filter only,n/a,n/a,ADX period not given (test 14),OHLC; ADX,yes,none,medium
Packet_2026-12-04_14,Kq3d-BemmRI,ORB + VWAP Trading Strategy in Hindi | Simple Intraday Setup for Nifty & Bank Nifty,Daily loss stop: risk at most 1-1.5% per trade; stop for the day after 2 consecutive stop-losses,intraday,any,daily,n/a,1-1.5% of capital per trade,Stop trading after 2 straight losses,n/a,Trade log,yes,none,high
```

ALL VIDEOS DONE: 25
