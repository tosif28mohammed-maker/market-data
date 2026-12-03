# Packet_2026-12-01_01 - Analysis

Notes: all source items were GEMINI NOTES (no raw transcripts). 'Gemini adds' = threshold present only in the AI notes, not clearly from the speaker. 'number not given' = speaker gave no number.

### Video 1: OTM Option Selling Strategy | Step by Step Guide | Trading Chanakya | Trading Chanakya | 02jhm1OMCVY
Useful: YES

**A. Key points**
1. Expiry-day gamma problem: cheap OTM options (Rs 3-10) can jump 3x-5x when the index moves 150-200 points in 15-20 minutes; tight SLs on such options get whipsawed repeatedly (CLAIM).
2. Distance rule: options >=1% away from spot (e.g. ~1000 points on Sensex) are less hit by intraday gamma spikes; CLAIM 90%+ of them expire at zero on a day without a big unexpected macro event.
3. Far-OTM expiry strangle: sell >=1% OTM CE + >=1% OTM PE; SL on EACH leg = 2 x combined premium (Rs 10 + Rs 10 = Rs 20 -> SL Rs 40 per leg).
4. SL math: if one leg hits Rs 40 (loss Rs 30) and the other goes to 0 (gain Rs 10), net loss = Rs 20 = total premium collected. CLAIM: 90% chance the other leg goes to zero when one leg is stopped.
5. Dual trend filter for directional selling: index Supertrend bullish AND the PE option's own chart below its Supertrend -> sell PE (mirror for CE).
6. Gap-up open: do not sell at 9:15; wait for index pullback to Supertrend/MA support, then sell PE when reversal starts.
7. Supertrend settings, MA period, chart timeframe for filters: number not given (Gemini notes mention 5-min for the gap-up setup).

**B. Rules**

**R1. Far-OTM expiry strangle with 2x-combined-premium SL per leg**
- Type: options | Market: Nifty / Sensex weekly index options | Timeframe: Expiry day, intraday
- Entry: Expiry-day morning (exact time number not given): sell CE and PE each >=1% OTM from spot (example Rs 10 each, combined Rs 20)
- Stop: Each leg: SL = 2 x combined premium (Rs 20 combined -> Rs 40 per leg)
- Exit: Hold to zero / expiry; 3:15 PM square-off is in Gemini notes (verify). If one leg is stopped, hold the other leg to zero
- Conditions: No scheduled macro event that day; distance >=1% of spot
- Data needed: 1-min CE/PE prices on expiry days, spot, event calendar
- Testable: yes | Claim: 90%+ of >=1% OTM options expire at zero; if one leg is stopped, 90% chance the other goes to zero so loss is capped near combined premium | Clarity: high

**R2. Dual Supertrend alignment filter for option selling**
- Type: options | Market: Index options (Nifty / BankNifty / Sensex) | Timeframe: Intraday; chart TF number not given
- Entry: Index Supertrend bullish AND PE price below its own Supertrend -> sell PE; index bearish AND CE below its own Supertrend -> sell CE
- Stop: Option price closes above its own Supertrend line
- Exit: Same as stop, or expiry decay
- Conditions: Supertrend parameters number not given
- Data needed: Index and option OHLC on same timeframe
- Testable: yes | Claim: none | Clarity: medium

**R3. Gap-up: wait for pullback to Supertrend/MA before selling PE**
- Type: options | Market: Index options | Timeframe: Intraday, 5-min (per notes)
- Entry: On gap-up open do not sell at 9:15; wait for index to pull back to Supertrend/MA support, sell PE after first reversal candle
- Stop: Index closes below Supertrend line
- Exit: Decay to zero or 3:15 PM (per notes)
- Conditions: Gap size number not given; MA period number not given; reversal candle not defined
- Data needed: Index 5-min OHLC, PE prices, previous close
- Testable: partly | Claim: Better risk-reward than selling at open | Clarity: medium

**C. Forecasts to track**
- None.

**D. Comment**
New: the 2x-combined-premium SL per leg is a neat way to cap loss near premium collected. Weakness: on a two-way whipsaw day both legs can hit SL -> loss = 3x combined premium (Rs 60 on Rs 20 collected); the 90% figures are unproven claims and 3:15 PM exit looks like a Gemini addition.

### Video 2: Weekly, Daily & 15 Min Chart se kaise karein Perfect Trade Selection? | Complete Swing Trading Strategy | HOLD with Priyank Live | 1AH3jnUBRMo
Useful: YES

**A. Key points**
1. 3 timeframes: Weekly = levels (Previous Week High PWH / Low PWL), Daily = setup confirmation, 15-min = entry/SL.
2. Logic: break above PWH traps buyers, break below PWL traps sellers (liquidity/retail trap).
3. Bearish trap: price goes above PWH, then a DAILY candle closes back below PWH -> short setup.
4. Bullish trap: price goes below PWL, then a DAILY candle closes back above PWL -> long setup.
5. Universe: F&O stocks only (Nifty 50 / Next 50 type); avoid illiquid, wide-spread stocks.
6. Screening after 4 PM daily and levels on weekends; market hours only for execution (GTT/limit).
7. T1 = 1:1 RR, book 50-60%, SL to breakeven; T2 = opposite weekly level (PWL for shorts, PWH for longs).
8. Swing lasts 8-14 days; if setup comes after the 15th of the month (Gemini: '16th' / '16-20th'), use NEXT month futures/options.
9. Options: credit spreads (sell OTM + buy further OTM) for direction; if buying naked, only ITM/ATM with far expiry.
10. Position size Rs = Capital x Risk% / SL%; never fixed-point SLs (e.g. Nifty 20 pts). Risk 1% (F&O) to 3% (cash) per trade - from Gemini rule section, not in point list (verify).

**B. Rules**

**R1. PWH failed-breakout (bearish trap) swing short**
- Type: swing | Market: NSE F&O stocks (futures/options) | Timeframe: Weekly levels, Daily close, 15-min entry
- Entry: Daily candle trades above PWH and closes back below PWH; then short on 15-min break of the swing low (below PWH) formed before the highest high
- Stop: Highest high of the false breakout
- Exit: T1 = 1R: book 50-60%, move SL to entry; rest exits at PWL
- Conditions: Liquid F&O stocks only
- Data needed: Weekly H/L, daily OHLC, 15-min OHLC
- Testable: yes | Claim: none | Clarity: high

**R2. PWL failed-breakdown (bullish trap) swing long**
- Type: swing | Market: NSE F&O stocks (futures/options) | Timeframe: Weekly levels, Daily close, 15-min entry
- Entry: Daily candle trades below PWL and closes back above PWL; then buy on 15-min break of the swing high (above PWL) formed before the lowest low
- Stop: Lowest low of the false breakdown
- Exit: T1 = 1R: book 50-60%, move SL to entry; rest exits at PWH
- Conditions: Liquid F&O stocks only
- Data needed: Weekly H/L, daily OHLC, 15-min OHLC
- Testable: yes | Claim: none | Clarity: high

**R3. Next-month contract if setup after the 15th**
- Type: futures | Market: NSE stock futures/options | Timeframe: Swing, 8-14 days
- Entry: If trigger date > 15th of month, trade next-month contract instead of current month
- Stop: Chart SL
- Exit: Chart targets
- Conditions: Expected holding 8-14 days (CLAIM)
- Data needed: Trade dates, contract expiry dates, roll cost
- Testable: partly | Claim: Typical swing takes 8-14 days | Clarity: high

**R4. Risk-% position sizing**
- Type: other | Market: Any | Timeframe: Per trade
- Entry: Position Rs = Capital x Risk% / SL%; Risk 1% for F&O, up to 3% for cash (per notes)
- Stop: Chart-based SL %
- Exit: Strategy exit
- Conditions: No fixed-point SLs
- Data needed: Capital, entry, SL
- Testable: yes | Claim: none | Clarity: high

**R5. Directional view via credit spread; naked buys only ITM/ATM far expiry**
- Type: options | Market: NSE stock/index options | Timeframe: Swing
- Entry: Bullish: sell OTM PE + buy further OTM PE; bearish: sell OTM CE + buy further OTM CE; naked buy only ITM/ATM far expiry
- Stop: Underlying chart SL
- Exit: Underlying chart target
- Conditions: Spread width / strike distance number not given
- Data needed: Option chain history
- Testable: partly | Claim: none | Clarity: medium

**C. Forecasts to track**
- None.

**D. Comment**
Clean, fully mechanical false-breakout setup - good to backtest on futures. Weakness: 'swing low before the highest high' needs a precise pivot definition (e.g. 15-min fractal of N bars, N not given), and the month-rollover date is inconsistent (15th vs 16-20th).

### Video 3: Warren Buffett Talks Reinsurance (2018) | Daily Investor Wisdom | 2e9oqd9V8Wk
Useful: PARTLY

**A. Key points**
1. Reinsurance is far more competitive than 40-50 years ago; low-entry-barrier sub-segments get price pressure because capital floods in.
2. Direct retail insurance (GEICO) grows steadily; reinsurance earnings are lumpy and volatile.
3. No fixed DCF formula: intrinsic value = qualitative moat judgement + quantitative numbers.
4. Costco example: at 12-13x P/E (while ~3x book value) it was a big mispricing given moat, culture and growth runway (CLAIM).

**B. Rules**

**R1. Wide-moat leader at 12-13x P/E even with high P/B**
- Type: investing | Market: Equities (US example; apply to Indian leaders) | Timeframe: Multi-year
- Entry: Buy sector-dominant moat company when P/E falls to ~12-13x, ignore P/B ~3x
- Stop: number not given
- Exit: number not given
- Conditions: Moat judged qualitatively
- Data needed: P/E, P/B history, market share, growth
- Testable: partly | Claim: Costco at 12-13x P/E was a big mispricing | Clarity: low

**R2. Avoid low-entry-barrier industries**
- Type: investing | Market: Equities | Timeframe: Long term
- Entry: Avoid sectors where new capital enters easily (e.g. reinsurance)
- Stop: number not given
- Exit: Exit if barriers weaken
- Conditions: Qualitative
- Data needed: Industry entry data, margins trend
- Testable: no | Claim: none | Clarity: low

**C. Forecasts to track**
- None.

**D. Comment**
Only one hard number (Costco 12-13x P/E). Gemini turned a single anecdote into a general rule; 'moat' is not defined, so not backtestable as stated.

### Video 4: Warren Buffett: Why Young Investors Should Focus On Tech Stocks | The Long-Term Investor | 2fEvzJjVWw0
Useful: PARTLY

**A. Key points**
1. Buffett/Munger: if adding a new circle of competence they would pick Tech or Energy.
2. For large capital, expertise in tiny industries barely moves the portfolio; pick sectors with large total market size.
3. Tech has wide outcome dispersion (few huge winners, many losers) so picking skill earns more alpha.
4. Oil/commodity stocks (Exxon, Chevron, Occidental, Continental) move together, so less room for stock-picking alpha.

**B. Rules**

**R1. Prefer high-dispersion sectors for stock picking**
- Type: investing | Market: Equities | Timeframe: Long term
- Entry: Focus research on sectors with high cross-sectional return dispersion (e.g. Tech) vs low-dispersion commodity sectors
- Stop: number not given
- Exit: number not given
- Conditions: Dispersion threshold number not given
- Data needed: Sector constituents' returns (e.g. 1-3 yr), dispersion stats
- Testable: partly | Claim: Picking alpha is higher in high-dispersion sectors | Clarity: medium

**R2. Large capital -> large-market-size sectors only**
- Type: investing | Market: Equities | Timeframe: Long term
- Entry: Specialise in sectors with large total market size
- Stop: number not given
- Exit: number not given
- Conditions: Size threshold number not given
- Data needed: Sector market caps
- Testable: no | Claim: none | Clarity: low

**C. Forecasts to track**
- None.

**D. Comment**
Useful idea: measure sector return dispersion before deciding where to spend research time. Weakness: high dispersion also means bigger losses for an unskilled picker - it raises the stakes, not the odds.

### Video 5: Unusual Volume Breakout Screener | How to Catch the Next Move! | Silent Trader | 3OPfKRN6lVI
Useful: YES

**A. Key points**
1. Chartink daily filters: Volume > 2 x SMA(Volume,20); Volume > volume of each of the last 5 days individually.
2. Price/liquidity: Close > previous High; Low > previous High (unfilled gap-up); Close > Rs 50; Volume > 10,00,000 shares.
3. Bullish execution: mark breakout candle high/low; buy when a 15-min candle closes above the breakout candle high (or after an inside-bar consolidation breaks up); SL = low of breakout/consolidation zone.
4. Bearish variant: huge-volume RED candle -> mark its high/low; short on break of low; if price instead breaks above high, go long for short-covering rally.
5. Targets: number not given.

**B. Rules**

**R1. Unusual-volume gap-up screener**
- Type: swing | Market: NSE cash stocks | Timeframe: Daily (scan after close)
- Entry: Vol > 2 x SMA20(Vol) AND Vol > each of Vol[1..5] AND Close > High[1] AND Low > High[1] AND Close > 50 AND Vol > 1,000,000
- Stop: number not given
- Exit: number not given
- Conditions: Candidates for next-day trades
- Data needed: Daily OHLCV
- Testable: yes | Claim: none | Clarity: high

**R2. 15-min close above breakout-candle high**
- Type: intraday | Market: Screened NSE stocks | Timeframe: 15-min (next sessions)
- Entry: 15-min candle closes above high of the screened daily breakout candle (or inside-bar breakout)
- Stop: Low of breakout candle / consolidation zone
- Exit: Target number not given (trail / follow-up rally)
- Conditions: Stock from screener above
- Data needed: Daily + 15-min OHLC
- Testable: yes | Claim: none | Clarity: medium

**R3. High-volume red candle: break low = short, break high = short-covering long**
- Type: swing | Market: NSE stocks | Timeframe: Daily zone, intraday trigger
- Entry: Short on break below the high-volume red candle's low; long on break/close above its high
- Stop: Opposite end of the candle zone
- Exit: number not given
- Conditions: Volume spike as per screener
- Data needed: Daily + intraday OHLCV
- Testable: yes | Claim: none | Clarity: medium

**C. Forecasts to track**
- None.

**D. Comment**
Very specific, fully testable screener. Note: 'Low > previous High' already forces an unfilled gap-up, so 'Close > previous High' is redundant and the list will be very short most days; no target or time-exit given.

### Video 6: Semiconductor is the next OIL & Where India Stands Today in the race? ft. Ashwini Vaishnaw | IBP 51 | Think School | 41iVKxkfxr0
Useful: NO - policy talk on India's semiconductor mission (theme only: first fab at 28 nm, ATMP to 14 nm, legacy >=24 nm nodes ~50% of a USD 600-700 bn market); no trading or stock-selection rule.

### Video 7: Big Profit Strategy For Small Traders For Free | Stock Learners | 4U9sZUw0msc
Useful: YES

**A. Key points**
1. Meant for capital Rs 5,000 to Rs 5,00,000; above Rs 5 lakh slippage/liquidity issues (CLAIM).
2. CLAIM: a stock already up 5-6% on the day has the highest chance of going to 10-15% that day; trade only with the trend.
3. Universe: top gainers/losers that are Nifty 100 or midcap with market cap > Rs 5,000 Cr; avoid micro caps < Rs 500 Cr (circuit risk) and mega caps (no 10-20% moves).
4. Long setup (5-min): Fibonacci from intraday low to intraday high; consecutive red candles growing in size end in a big 'exhaustion' red candle that stops at 0.236 / 0.382 / 0.50.
5. Entry on close of the FIRST green candle after the exhaustion candle; SL Rs 2-3 below exhaustion low / Fib level.
6. Short setup mirror in top losers: Fib high to low, green exhaustion candle, short on first red candle close.
7. Max 2 entries per day, only 1 stock per day, same capital per trade.

**B. Rules**

**R1. 5-min Fib exhaustion pullback long in 5-6% gainers**
- Type: intraday | Market: NSE Nifty100/midcap stocks, mcap > Rs 5,000 Cr | Timeframe: 5-min
- Entry: Stock up >=5-6% on day; Fib low->high; after consecutive, enlarging red candles, an exhaustion red candle holds 0.236/0.382/0.50; buy on close of first green candle
- Stop: Rs 2-3 below exhaustion candle low / Fib level
- Exit: Target number not given (speaker expects move to 10-15% day gain); else EOD
- Conditions: Exhaustion candle needs a definition (e.g. largest red body of the pullback); max 2 trades/day
- Data needed: 5-min OHLC, day high/low, mcap
- Testable: yes | Claim: Stocks up 5-6% intraday most likely reach 10-15% same day | Clarity: medium

**R2. 5-min Fib exhaustion bounce short in top losers**
- Type: intraday | Market: NSE Nifty100/midcap stocks, mcap > Rs 5,000 Cr | Timeframe: 5-min
- Entry: Stock in top losers (fall % number not given); Fib high->low; after enlarging green candles and green exhaustion candle at Fib level, short on close of first red candle
- Stop: Slightly above exhaustion candle high / Fib level (Rs number not given)
- Exit: EOD or trend continuation (target number not given)
- Conditions: Same as long
- Data needed: 5-min OHLC
- Testable: yes | Claim: none | Clarity: medium

**R3. Max 2 entries, 1 stock, fixed capital per day**
- Type: intraday | Market: Any | Timeframe: Daily
- Entry: Max 2 trades/day, only best single stock, equal capital each trade
- Stop: Fixed hard SL
- Exit: Target/EOD
- Conditions: none
- Data needed: Trade log
- Testable: yes | Claim: none | Clarity: high

**C. Forecasts to track**
- None.

**D. Comment**
New: specific claim (5-6% -> 10-15%) that is easy to test on minute data. Weakness: a fixed Rs 2-3 SL is meaningless across a Rs 100 vs Rs 3,000 stock (use % or ATR), and the market-cap rule is contradictory (>Rs 5,000 Cr vs only avoiding <Rs 500 Cr).

### Video 8: NIFTY INTRADAY OPTION STRATEGY | HIGH POP | OPTION TRADING JACKPOT | Option Sailor | Option Sailor | 4lXuiW_v5j4
Useful: YES

**A. Key points**
1. Intraday option buying odds are against retail; prefer high-probability intraday selling.
2. Realistic target ~10 Nifty points per trade (~7 net after costs); ignore 'Rs 10-15k per day' claims.
3. Monthly ATM CE/PE premiums show expected range; use them plus an extra cushion to pick strikes.
4. PE strike: ATM - ATM PE premium (monthly) = level 1; then go down further by the monthly PE premium at that level -> final PE. CE strike: ATM + ATM CE premium, then up by that strike's monthly CE premium -> final CE.
5. Sell those strikes in the CURRENT WEEKLY expiry at 10:15 AM (45 min after open), 1 lot each.
6. Exit both legs at 2:00 PM (max ~4 hours); avoids overnight gap risk.
7. Stop-loss: number not given.

**B. Rules**

**R1. Monthly-premium cushioned weekly strangle 10:15-14:00**
- Type: options | Market: Nifty weekly options | Timeframe: Intraday 10:15 AM - 2:00 PM
- Entry: At 10:15: from MONTHLY chain, PE = (ATM - ATM_PE_prem) - PE_prem_at_that_strike; CE = (ATM + ATM_CE_prem) + CE_prem_at_that_strike; sell 1 lot each of these strikes in CURRENT WEEKLY expiry
- Stop: number not given (time stop 2:00 PM; manual exit if strike breached)
- Exit: Square off both legs at 2:00 PM
- Conditions: Round to nearest strike (rounding rule number not given)
- Data needed: Monthly + weekly option chain snapshot at 10:15 and 14:00
- Testable: yes | Claim: High probability of profit | Clarity: high

**R2. Intraday selling target ~10 points**
- Type: options | Market: Nifty options | Timeframe: Intraday
- Entry: Any intraday short-option trade
- Stop: number not given
- Exit: Exit at ~10 points gain (~7 net after costs)
- Conditions: Unclear if 10 points = Nifty index points or option premium points
- Data needed: Option prices, cost model
- Testable: partly | Claim: ~7 points net after costs is realistic | Clarity: low

**C. Forecasts to track**
- None.

**D. Comment**
Fully mechanical strike formula - easy to backtest with chain snapshots. Weaknesses: no stop-loss (tail risk on event days); strikes this far OTM in weekly expiry carry small premium, so a 10-point decay in 4 hours is only likely near expiry day - test by weekday.

### Video 9: 3 Simple Steps: How to Catch a Breakout Before it Happens | Stock Pro | 5-GdbmkR7Ik
Useful: YES

**A. Key points**
1. Step 1: higher lows during consolidation (no candle closes below the previous swing low) = accumulation.
2. Step 2: pullbacks/dips on LOW volume (retail selling, institutions not selling).
3. Step 3: entry when price breaks resistance with a volume surge.
4. If breakout is missed, enter on retest of breakout level.
5. Example GIC Housing Finance: post-earnings volume expansion + ~2-month low-volume base; buy above 180, SL 160, targets 200 / 220 (extended 230-240), 8-10 days.
6. Volume thresholds ('low', 'surge'): number not given.

**B. Rules**

**R1. Higher-low + low-volume pullback + volume breakout**
- Type: swing | Market: Stocks | Timeframe: Daily
- Entry: Close above resistance with volume surge after a base of higher lows and low-volume pullbacks; or buy retest of breakout level
- Stop: Below last higher low
- Exit: Next resistance; Gemini mentions 20-45% (source unclear)
- Conditions: Volume multiples number not given; base length number not given
- Data needed: Daily OHLCV
- Testable: partly | Claim: none | Clarity: medium

**R2. Post-earnings ~2-month low-volume base breakout**
- Type: swing | Market: Stocks (example GIC Housing Finance) | Timeframe: Daily, 8-10 days
- Entry: After earnings volume spike + ~2-month low-volume consolidation, buy on break above base high (example 180)
- Stop: Base low (example 160)
- Exit: T1 200, T2 220, extended 230-240; time 8-10 days
- Conditions: Earnings date within base
- Data needed: Daily OHLCV, results dates
- Testable: yes | Claim: Example: 180 -> 200/220 in 8-10 days | Clarity: medium

**C. Forecasts to track**
- GIC Housing Finance: buy above 180, SL 160, targets 200 / 220 (230-240 extended) within 8-10 trading days - video date not given, check publish date before scoring.

**D. Comment**
Logic is standard Wyckoff-style accumulation. Gemini maths is loose: 180->160 is 11.1% risk (not 10%) and 220 is +22%; 'low volume' and 'surge' must be quantified (e.g. <0.7x and >2x 20-day avg) before testing.

### Video 10: One Up On Wall Street Book Summary ! By Peter Lynch | royal stocks | 5MixcTZmZwA
Useful: PARTLY

**A. Key points**
1. Book summary of Peter Lynch; no entry/exit prices, SL or targets.
2. Before investing ask 3 personal questions (own a house? can you take losses? personal qualities).
3. Look for niche, low-visibility stocks ignored by institutions and analysts.
4. Avoid hot news stocks, very high P/E, high client concentration, serial acquirers, unrealistic business models.
5. Stocks with negative rumours but solid fundamentals can be opportunities.
6. Tax-loss selling window Oct-Dec (US calendar year).
7. Prefer simple businesses with essential products (water, waste management).

**B. Rules**

**R1. Prefer low institutional ownership**
- Type: investing | Market: Equities | Timeframe: Long term
- Entry: Institutional (FII+DII) holding low - threshold number not given
- Stop: number not given
- Exit: number not given
- Conditions: number not given
- Data needed: Shareholding pattern
- Testable: yes | Claim: Ignored stocks outperform | Clarity: medium

**R2. Prefer low analyst coverage**
- Type: investing | Market: Equities | Timeframe: Long term
- Entry: Few analysts cover the stock - number not given
- Stop: number not given
- Exit: number not given
- Conditions: number not given
- Data needed: Analyst coverage counts
- Testable: yes | Claim: none | Clarity: medium

**R3. Avoid hot news-driven stocks**
- Type: investing | Market: Equities | Timeframe: Long term
- Entry: Do not buy stocks heavily in news/social buzz
- Stop: number not given
- Exit: number not given
- Conditions: Buzz metric not defined
- Data needed: News count / search trends
- Testable: partly | Claim: none | Clarity: low

**R4. Avoid high client concentration**
- Type: investing | Market: Equities | Timeframe: Long term
- Entry: Skip if few customers give most revenue - threshold number not given
- Stop: number not given
- Exit: number not given
- Conditions: number not given
- Data needed: Annual report top-customer %
- Testable: partly | Claim: none | Clarity: medium

**R5. Avoid very high P/E**
- Type: investing | Market: Equities | Timeframe: Long term
- Entry: Skip high P/E stocks - cutoff number not given
- Stop: number not given
- Exit: number not given
- Conditions: number not given
- Data needed: P/E history
- Testable: yes | Claim: none | Clarity: low

**R6. Avoid serial acquirers**
- Type: investing | Market: Equities | Timeframe: Long term
- Entry: Skip companies doing many acquisitions - count number not given
- Stop: number not given
- Exit: number not given
- Conditions: number not given
- Data needed: M&A history
- Testable: partly | Claim: none | Clarity: low

**R7. Negative rumours + solid fundamentals = opportunity**
- Type: investing | Market: Equities | Timeframe: Long term
- Entry: Buy when sentiment is negative but fundamentals intact
- Stop: number not given
- Exit: number not given
- Conditions: Sentiment/fundamental thresholds not given
- Data needed: News sentiment, fundamentals
- Testable: partly | Claim: none | Clarity: low

**R8. Tax-loss selling season**
- Type: investing | Market: Equities | Timeframe: Seasonal
- Entry: US: losers sold Oct-Dec. India adaptation: losers sold Jan-Mar (FY ends 31 Mar) - test rebound in April
- Stop: number not given
- Exit: Sell losers in window for tax
- Conditions: Window must match local tax year
- Data needed: Monthly returns, YTD losers list
- Testable: yes | Claim: Tax-loss selling depresses losers late in tax year | Clarity: medium

**C. Forecasts to track**
- None.

**D. Comment**
Mostly known Lynch filters, no thresholds given. Important fix: the Oct-Dec tax-loss window is a US-calendar idea; for Indian stocks test the Jan-Mar window (financial year end).

### Video 11: Free Chartink Scanner For Find Breakout Stocks / sktradingzon / #stockmarketmalayalam | SK Trading Zone | 5d8J2KmKCKg
Useful: YES

**A. Key points**
1. F1: Daily High > 0.95 x Max(252, High) (within 5% of 52-week high).
2. F2: Daily High < 1.05 x Max(252, High) (not more than 5% above).
3. F3: Daily Volume > 1,00,000 shares. F4: Market cap > Rs 500 Cr (user may use 1,000/2,000 Cr).
4. F5: Daily % change > 0. F6: Latest quarter net profit > previous quarter net profit (QoQ).
5. From results pick stocks still in consolidation, set alert at range high, buy breakout (swing).
6. Reject upper/lower-circuit (manipulated/illiquid) stocks manually.
7. SL/target: number not given.

**B. Rules**

**R1. 52-week-high proximity + QoQ profit growth screener**
- Type: swing | Market: NSE/BSE stocks | Timeframe: Daily
- Entry: High > 0.95 x Max(252,High) AND Vol > 100,000 AND Mcap > 500 Cr AND %chg > 0 AND Net profit Q0 > Q-1
- Stop: number not given
- Exit: number not given
- Conditions: F2 as written is always true (see comment)
- Data needed: Daily OHLCV, mcap, quarterly PAT
- Testable: yes | Claim: none | Clarity: high

**R2. Alert-based range breakout from screener list**
- Type: swing | Market: Screened stocks | Timeframe: Daily
- Entry: Choose stocks in consolidation, alert at range high, buy on breakout
- Stop: number not given
- Exit: number not given
- Conditions: Exclude UC/LC stocks; range not defined
- Data needed: Daily OHLC, circuit data
- Testable: partly | Claim: none | Clarity: medium

**C. Forecasts to track**
- None.

**D. Comment**
Bug: Max(252, High) includes today's high, so 'High < 1.05 x Max' can never fail - use Max(252, High) of 1 day ago to really cap breakouts. QoQ PAT growth is seasonal for many sectors; YoY is cleaner. No stop or exit.

### Video 12: Find Winners of the Next Bull Run in 60 Mins | Fundamentals Research Masterclass | ft. Gautam Duggad | Moneytalks by Groww | 5lQlA5unNew
Useful: YES

**A. Key points**
1. Over 10+ years (rolling 10-yr window) index/market-cap returns converge to corporate earnings CAGR.
2. 10-yr G-Sec yield up -> equity risk premium/hurdle up -> P/E de-rates; yield down -> re-rating.
3. 100 P/E is not expensive if earnings double every 2 years (4x in 4 years -> effective P/E 25); a 10 P/E stock with no growth stays at 10 P/E and gives ~zero return.
4. Banks: RoA is the key metric; <1% RoA gets low multiples, sustained >2% RoA gets premium multiples.
5. Market re-rates an improving RoE trajectory (10% -> 15% -> 20%) more than a static high RoE (50-70%); high RoE without growth does not lift price.
6. Capex-heavy, B2G/B2B businesses with 150-200 receivable days have negative OCF and rising debt; asset-light (IT, FMCG) have FCF/PAT > 100%, allowing dividends/buybacks.
7. Very high margins without moat attract competition -> volume growth falls in 3-5 years and P/E de-rates (decorative paints example); ITC cigarettes 75-80% share = regulatory moat.
8. Old physical moats (FMCG distribution, bank branches) erode with quick commerce, D2C, apps.
9. High dividend yield (>4-7%, PSUs, commodities, oil & gas) = low growth, high payout, downside protection.
10. India nominal GDP ~10-11% -> broad index ~14-15% CAGR; top growth stocks 20-25% CAGR (long-term CLAIM).

**B. Rules**

**R1. Index return follows EPS CAGR (10-yr)**
- Type: macro | Market: Nifty / broad Indian index | Timeframe: 10-year rolling
- Entry: Gemini adds: add when EPS growth expected >20% CAGR for 2-3 yrs (number not from speaker)
- Stop: number not given
- Exit: Gemini adds: reduce when 2-yr trailing EPS growth <3-5% (number not from speaker)
- Conditions: Speaker numbers: 10-yr window only
- Data needed: Nifty EPS and price history 20+ yrs
- Testable: yes | Claim: 10-yr index CAGR ~ EPS CAGR | Clarity: medium

**R2. Bank valuation by RoA (<1% vs >2%)**
- Type: investing | Market: Indian listed banks | Timeframe: Annual
- Entry: Prefer banks with sustained RoA > 2% (premium P/B justified)
- Stop: number not given
- Exit: Exit if RoA falls below 1% (derived)
- Conditions: Asset quality stable (Gemini add)
- Data needed: Bank RoA, P/B, GNPA history
- Testable: yes | Claim: RoA <1% -> low P/B, >2% -> premium P/B | Clarity: high

**R3. High P/E acceptable only with fast EPS doubling**
- Type: investing | Market: Indian equities | Timeframe: 2-4 years
- Entry: Buy 50-100x P/E stock only if EPS can double in ~2 years (effective P/E 25 in 4 yrs)
- Stop: number not given
- Exit: Exit when growth slows sharply (Gemini: 40% -> 15-20%; speaker number not given)
- Conditions: number not given
- Data needed: Forward/trailing EPS, P/E
- Testable: yes | Claim: 100 P/E with EPS doubling every 2 yrs = 25 P/E in 4 yrs | Clarity: medium

**R4. RoE trajectory screen (improving > static high)**
- Type: investing | Market: Indian equities | Timeframe: Annual
- Entry: Buy companies whose RoE rises for consecutive years (e.g. 10% -> 15% -> 20%)
- Stop: number not given
- Exit: Exit when RoE trend flattens/turns down
- Conditions: Number of years of rise number not given
- Data needed: Annual RoE history
- Testable: yes | Claim: Market re-rates improving RoE more than static high RoE | Clarity: high

**R5. FCF conversion filter**
- Type: investing | Market: Indian equities | Timeframe: Annual
- Entry: Prefer FCF positive and FCF/PAT > 100%
- Stop: number not given
- Exit: Avoid/exit: multi-year negative OCF + receivable days 150-200 + rising debt
- Conditions: Years of negative OCF number not given
- Data needed: OCF, capex, PAT, debtor days, debt
- Testable: yes | Claim: none | Clarity: high

**R6. High margin without moat = de-rating risk**
- Type: investing | Market: Indian equities | Timeframe: 3-5 years
- Entry: Hold high-margin businesses only with regulatory moat/pricing power (ITC 75-80% share example)
- Stop: number not given
- Exit: Reduce when well-funded new entrants arrive and incumbent volume growth slows
- Conditions: Margin threshold (Gemini >30%) not from speaker
- Data needed: Margins, market share, new capacity
- Testable: partly | Claim: Competition hits in 3-5 years | Clarity: medium

**R7. 10-yr G-Sec yield direction vs equity multiples**
- Type: macro | Market: Indian equities | Timeframe: Months-years
- Entry: Raise equity weight when 10-yr G-Sec yield trends down
- Stop: number not given
- Exit: Reduce/hedge when yield spikes up
- Conditions: Trend definition number not given
- Data needed: 10-yr G-Sec yield, Nifty P/E
- Testable: yes | Claim: Yields up -> P/E down | Clarity: medium

**R8. High dividend yield 4-7% as defensive sleeve**
- Type: investing | Market: Indian PSUs/commodity stocks | Timeframe: Market regime
- Entry: Buy 4-7% dividend-yield stocks in volatile/overvalued markets
- Stop: number not given
- Exit: Rotate to high-growth (>20% EPS) in bull phase (Gemini add)
- Conditions: Regime definition not given
- Data needed: Dividend yield, drawdowns
- Testable: yes | Claim: High-DY stocks protect downside | Clarity: medium

**C. Forecasts to track**
- Long-term (no date): India nominal GDP ~10-11% -> broad index ~14-15% CAGR, top growth stocks 20-25% CAGR - track 5/10-yr Nifty CAGR.

**D. Comment**
Strong framework video; several entry/exit thresholds in Gemini notes (>20% EPS, <3-5%, 40%->15-20%, >30% margin) are AI additions, not speaker numbers. Best testable: bank RoA vs P/B, RoE-trajectory screen and FCF/PAT filter.

### Video 13: How I Pick the Right Stocks for Swing Trading (30%+ Returns). | The trading beast (Chandan rajpurohit) | 64dXs6f8Sq4
Useful: YES

**A. Key points**
1. StockEdge -> Volume & Delivery scans -> High Delivery Quantity scan.
2. Filters: market cap > Rs 100 Cr (all 3 categories); % change > 0; delivery quantity >= 10,000 shares; delivery >= 5x (versus its average; averaging period number not given).
3. Chart: confirm All-Time-High or multi-year base breakout on daily; remove circuit stocks.
4. Small/mid caps: buy immediately on ATH + 5x delivery breakout; large caps (e.g. Muthoot Finance): wait for retest of support/breakout level.
5. Target minimum 30%, holding 11-60 days; above 30% trail SL; exit if trailing SL hit on retest.
6. CLAIM: 4-5 valid trades a month; 5-10% monthly return target.

**B. Rules**

**R1. 5x delivery + ATH/base breakout swing**
- Type: swing | Market: NSE/BSE stocks mcap > Rs 100 Cr (small/mid) | Timeframe: Daily, 11-60 days
- Entry: %chg > 0 AND delivery qty >= 10,000 AND delivery >= 5x avg AND close at ATH / multi-year base breakout -> buy on breakout day
- Stop: Below breakout base (number not given)
- Exit: Minimum 30% target, then trailing SL
- Conditions: Exclude circuit stocks; avg period for 5x number not given
- Data needed: Daily OHLC, NSE delivery data (bhavcopy), mcap
- Testable: yes | Claim: 30%+ per trade in 11-60 days; 4-5 trades/month; 5-10% monthly | Clarity: medium

**R2. Large caps: wait for retest after 5x-delivery breakout**
- Type: swing | Market: NSE large caps | Timeframe: Daily
- Entry: Same screen; if large cap, buy only on pullback to breakout/support level
- Stop: Below retest support zone
- Exit: 30% target then trail
- Conditions: Large cap definition (e.g. SEBI top 100) not given
- Data needed: Daily OHLC, delivery data
- Testable: yes | Claim: Large caps retest before running | Clarity: medium

**C. Forecasts to track**
- None.

**D. Comment**
New: delivery-multiple filter with ATH breakout is concrete and backtestable from NSE bhavcopy. Weakness: liquidity floor (Rs 100 Cr mcap, 10,000 shares) is very low; stop not defined; 5-10% monthly is a strong unverified claim.

### Video 14: Shubham Agrawal's Swing Strategy Exposed!! | Strategy in minutes | 6B8SuTq1UOw
Useful: YES

**A. Key points**
1. Mid and small caps only, daily chart (large caps move too little).
2. Indicators: Supertrend (10,3) and 23 EMA.
3. Setup: Supertrend flips red -> green, then the Supertrend line stays completely FLAT for at least 5 consecutive daily candles.
4. Entry: daily close above the swing high of the flat phase; working people may use a 1-hour close above it.
5. Missed big breakout candle: enter on a 2-3% dip back toward breakout level.
6. Skip V-shape rallies where Supertrend never forms the 5-day flat base; trade only bottom consolidations, not high-level ones.
7. SL = low of the flat/consolidation phase. Targets: T1 +10%, T2 +20%; OR trail and exit fully on daily close below 23 EMA.
8. New strategy: trade only 10% of normal size for the first 6 months of live testing.

**B. Rules**

**R1. Flat Supertrend (10,3) 5-day base breakout + 23 EMA trail**
- Type: swing | Market: NSE mid/small caps | Timeframe: Daily
- Entry: Supertrend turns green, then its value is unchanged for >=5 consecutive daily bars; buy on daily close above highest high of that flat phase
- Stop: Lowest low of the flat phase
- Exit: Version A: T1 +10%, T2 +20%. Version B: exit on daily close below 23 EMA
- Conditions: Skip V-shape moves without flat base; base must be near bottom (not high-level)
- Data needed: Daily OHLC, mid/small cap list
- Testable: yes | Claim: none | Clarity: high

**R2. 1-hour trigger / 2-3% dip re-entry variant**
- Type: swing | Market: NSE mid/small caps | Timeframe: Daily setup, 1-hour trigger
- Entry: Same setup; enter on 1-hour close above flat-phase high, or on 2-3% pullback toward breakout level after a missed large breakout candle
- Stop: Flat-phase low
- Exit: Same as main rule
- Conditions: none
- Data needed: Daily + 1-hour OHLC
- Testable: yes | Claim: none | Clarity: high

**R3. Live-test new strategy at 10% size for 6 months**
- Type: other | Market: Any | Timeframe: 6 months
- Entry: Trade 10% of planned size for first 6 months of a new system
- Stop: Strategy SL
- Exit: End of test period
- Conditions: none
- Data needed: Trade log
- Testable: no | Claim: none | Clarity: high

**C. Forecasts to track**
- None.

**D. Comment**
One of the most mechanical setups in the packet: 'flat Supertrend for >=5 bars' is directly codable. Weakness: 'bottom vs high-level consolidation' is subjective - define it (e.g. base within X% of 52-week low, X not given).

### Video 15: Multibagger Stock ka matlab kya hai? Multibagger Stock janiye puri jankari | Inner_Hustlex | 6BW8bOcXo9o
Useful: PARTLY

**A. Key points**
1. Multibagger = 2x, 5x, 10x, 100x return (term popularised by Peter Lynch).
2. Needs strong top-line growth (illustration: 100 Cr -> 200 Cr -> 400 Cr) with profit growing at similar speed.
3. Sectors: AI, renewable energy, EV, defence, semiconductors, healthcare.
4. Screen: 5-year continuous sales growth, profit growth every year, minimal debt, ROE > 15%, clear moat.
5. Early signs: new technology, new product, large orders, export expansion, becoming sector leader.
6. Examples: Titan, Asian Paints, Bajaj Finance, Eicher Motors.

**B. Rules**

**R1. 5-yr growth + ROE > 15% quality screen**
- Type: investing | Market: Indian equities | Timeframe: Annual
- Entry: Sales up every year for 5 yrs AND PAT up every year AND low debt (number not given) AND ROE > 15%
- Stop: number not given
- Exit: number not given
- Conditions: Moat qualitative; 'reasonable valuation' not defined
- Data needed: 5-yr sales, PAT, D/E, ROE
- Testable: yes | Claim: none | Clarity: medium

**R2. Revenue doubling trajectory**
- Type: investing | Market: Indian small/mid caps | Timeframe: Annual
- Entry: Revenue ~2x YoY for 2-3 consecutive years (speaker's 100->200->400 is an illustration, not a stated rule)
- Stop: number not given
- Exit: Exit when growth slows (number not given)
- Conditions: Very rare; Gemini turned an example into a hard rule
- Data needed: Annual/quarterly revenue
- Testable: yes | Claim: none | Clarity: low

**R3. Catalyst checklist**
- Type: investing | Market: Indian small/mid caps | Timeframe: Event-based
- Entry: Track companies showing >=1 of: new technology, new product, large order win, export surge, share gain to leadership
- Stop: number not given
- Exit: number not given
- Conditions: Order size threshold number not given
- Data needed: Exchange filings / order announcements
- Testable: partly | Claim: none | Clarity: low

**R4. Sunrise sector focus**
- Type: investing | Market: Indian equities | Timeframe: Long term
- Entry: Prefer AI, renewables, EV, defence, semiconductors, healthcare
- Stop: number not given
- Exit: number not given
- Conditions: none
- Data needed: Sector classification
- Testable: partly | Claim: These sectors produce future multibaggers | Clarity: low

**C. Forecasts to track**
- None.

**D. Comment**
Mostly generic. Examples are survivorship-biased (only winners named); the 100%-YoY rule is Gemini over-reading an illustration.

### Video 16: Investing Lessons From Warren Buffet's Shareholder Meeting | Kanak Agrawal | 6DFTsscaMf4
Useful: PARTLY

**A. Key points**
1. USD 10,000 in 1994: inflation-adjusted equivalent ~USD 20,000 in 2024; in S&P 500 it became ~USD 200,000 (CLAIM).
2. Market/macro timing is futile; Buffett works bottom-up on individual businesses.
3. Active funds charge 0.5-1.5%; index funds (Vanguard) ~0.02%; 90%+ of active funds lag the index over 10-20 years (CLAIM).
4. Insurance float (premiums received before claims paid) is zero-cost capital; Berkshire float ~USD 165 bn (CLAIM).
5. Brand moat levers: trust/familiarity and social status -> pricing power.
6. Prefer productive assets (farms, rental property, businesses); avoid non-productive assets like Bitcoin.

**B. Rules**

**R1. Long-horizon index compounding vs inflation**
- Type: investing | Market: S&P 500 (test also Nifty TRI) | Timeframe: 30 years
- Entry: Hold broad index long term
- Stop: number not given
- Exit: number not given
- Conditions: none
- Data needed: Index TRI, CPI 1994-2024
- Testable: yes | Claim: USD 10k -> 200k in S&P 500 vs 20k by inflation, 1994-2024 | Clarity: high

**R2. Low-cost index fund over active funds**
- Type: investing | Market: Mutual funds | Timeframe: 10-20 years
- Entry: Prefer lowest-TER index fund (US example 0.02%) over active funds at 0.5-1.5%
- Stop: number not given
- Exit: number not given
- Conditions: Indian index fund TERs are higher than 0.02% - compare actual TER
- Data needed: Fund TERs, SPIVA India data
- Testable: yes | Claim: 90%+ active funds underperform over 10-20 yrs | Clarity: high

**R3. Insurance float business screen**
- Type: investing | Market: Insurance stocks | Timeframe: Annual
- Entry: Prefer insurers with underwriting profit (combined ratio < 100%, number implied not given) and growing float
- Stop: number not given
- Exit: Exit on underwriting losses / float decline
- Conditions: none
- Data needed: Combined ratio, float, investment book
- Testable: partly | Claim: Berkshire float ~USD 165 bn | Clarity: medium

**R4. Brand moat check (trust + status)**
- Type: investing | Market: Consumer stocks | Timeframe: Long term
- Entry: Prefer brands bought for trust or status (pricing power)
- Stop: number not given
- Exit: number not given
- Conditions: Qualitative
- Data needed: Pricing history, margins
- Testable: no | Claim: none | Clarity: low

**C. Forecasts to track**
- None.

**D. Comment**
Mostly known Buffett lessons. Gemini wording '10x inflation rate' is wrong - it means 10x the inflation-only value (200k vs 20k). The 0.02% fee is a US figure; Indian index funds cost more.

### Video 17: How to Select SUPER Intraday Stocks in Live Market | Live Intraday Trading for Beginners | Stock Investment Academy by Amar Bhatia Sir | 6VClO4SWOyE
Useful: YES

**A. Key points**
1. Tool: investing.com Stock Screener -> Technicals tab, country India; ratings on 15-min, 1-hour, daily, weekly, monthly.
2. Run scan 9:30-9:35 AM so the first 15-min candle (9:15-9:30) is included.
3. Intraday: 15-min AND 1-hour both 'Strong Buy' -> long equity/futures or buy ATM CE; both 'Strong Sell' -> short or buy ATM PE.
4. Short example: entry on second 15-min candle (~9:35), SL = high of first 15-min candle, exit 3:15-3:30 PM.
5. Swing: daily, weekly and monthly all 'Strong Buy'; if any is Sell/Neutral, skip.
6. All 5 timeframes 'Strong Sell' (Reliance example) = heavy institutional selling, continued fall (CLAIM).

**B. Rules**

**R1. investing.com 15m + 1H 'Strong' rating intraday**
- Type: intraday | Market: NSE stocks / stock futures / ATM options | Timeframe: 15-min, 9:30 AM - 3:15 PM
- Entry: At 9:30-9:35, if 15m and 1H both Strong Buy -> long (or ATM CE) on second 15-min candle; both Strong Sell -> short (or ATM PE)
- Stop: Short: first 15-min candle high; long: first 15-min candle low (long SL derived by Gemini)
- Exit: Square off 3:15-3:30 PM
- Conditions: Rating = investing.com summary of MAs + oscillators
- Data needed: Historical rating snapshots (not available) or recomputed ratings, 15m OHLC
- Testable: partly | Claim: none | Clarity: medium

**R2. Daily + weekly + monthly all 'Strong Buy' swing filter**
- Type: swing | Market: NSE stocks | Timeframe: Daily/weekly/monthly
- Entry: Go long only when all three ratings are Strong Buy
- Stop: number not given
- Exit: Exit when rating downgrades (number not given)
- Conditions: none
- Data needed: Ratings history
- Testable: partly | Claim: none | Clarity: medium

**R3. All 5 timeframes 'Strong Sell' = short only**
- Type: intraday | Market: NSE stocks | Timeframe: 15-min to monthly
- Entry: If all 5 ratings Strong Sell at 9:30-9:35, take only short / PE-buy trades
- Stop: First 15-min candle high
- Exit: 3:15-3:30 PM
- Conditions: none
- Data needed: Ratings snapshots, 15m OHLC
- Testable: partly | Claim: Stocks with 5x Strong Sell keep falling | Clarity: medium

**C. Forecasts to track**
- None.

**D. Comment**
Simple multi-timeframe alignment, but the rating is investing.com's black box and has no history, so it can only be forward-tested or approximated by rebuilding their MA/oscillator votes.

### Video 18: The Secret Formula for Picking Multibagger Stocks | Find Quality Compounders in the Stock Market | Investing with Dhan | 6s6lGzjIWm8
Useful: YES

**A. Key points**
1. Dhan ScanX quality-compounder screener (called 11 factors, but only 10 are listed in the notes).
2. Last-year ROE >= 20%; last-year ROCE >= 20%; ROA >= 10%; 10-yr average ROE >= 15% (ideal 20%).
3. Debt/Equity 0 to 0.5; 10-yr OPM >= 15%; 5-yr OPM >= 20%.
4. P/E < 30 (ideally < 25); market cap > Rs 5,000 Cr.
5. 6-month price change between -10% and -90% (quality stock in correction).
6. SLBM: lend long-term holdings to earn extra 4-6% per year (CLAIM).

**B. Rules**

**R1. Quality compounder in correction screen**
- Type: investing | Market: NSE/BSE stocks mcap > Rs 5,000 Cr | Timeframe: Quarterly/annual rebalance
- Entry: ROE(1y) >= 20 AND ROCE(1y) >= 20 AND ROA >= 10 AND avg ROE(10y) >= 15 AND D/E <= 0.5 AND OPM(10y) >= 15 AND OPM(5y) >= 20 AND P/E < 25 (or <30) AND 6m return between -10% and -90%
- Stop: number not given
- Exit: Hold long term; review fundamentals
- Conditions: 11th factor not given
- Data needed: Fundamentals 10 yrs, P/E, 6m returns
- Testable: yes | Claim: Finds future compounders | Clarity: high

**R2. SLBM lending yield on holdings**
- Type: other | Market: NSE SLBM | Timeframe: Ongoing
- Entry: Lend long-term held shares on SLBM
- Stop: number not given
- Exit: number not given
- Conditions: Only stocks with borrow demand earn fees
- Data needed: SLBM historical lending fees
- Testable: partly | Claim: Extra 4-6% per year | Clarity: medium

**C. Forecasts to track**
- None.

**D. Comment**
Good, fully specified quality+drawdown screen. Weaknesses: -90% lower bound lets in broken stories (consider capping near -40%); SLBM 4-6% p.a. looks high - real lending fees are erratic and demand-dependent, verify from NSE SLBM data.

### Video 19: India's Precision Engineering Boom: 4 Stocks to Watch Part 1 | Divitiae Investments | 75BahQQS60g
Useful: PARTLY

**A. Key points**
1. India is world's 2nd largest forging maker: 2.9 Mt production vs 4.8 Mt capacity (~40% idle).
2. Operating leverage: with idle capacity, new orders lift profit faster than sales (example revenue +27%, net profit +39%).
3. Pure forging/machining job work ~15% margin; 90%+ in-house forging + machining (selling precision) -> 31%+ operating margin.
4. European gas/energy cost rise makes hot forging (steel heated to 1200 C) costlier there -> Indian exporters gain share.
5. Forging = high-stress parts (crankshafts, axle beams, train wheels); casting = complex internal shapes (engine blocks).
6. Realisation up from Rs 245/kg to Rs 345-350/kg (~+41-43%) -> margin expansion.
7. SMEs moving from single-process job work to multi-process (forging + stamping + fabrication + assembly) have compounding potential.
8. The 4 stock names: number not given (not in notes).

**B. Rules**

**R1. Idle-capacity operating leverage screen**
- Type: investing | Market: Indian engineering/manufacturing stocks | Timeframe: Annual/quarterly
- Entry: Capacity utilisation ~60% (30-40% idle) with growing orders and no big new capex
- Stop: number not given
- Exit: Gemini adds: exit at 90%+ utilisation or when profit growth < sales growth
- Conditions: none
- Data needed: Capacity, utilisation, sales, PAT growth
- Testable: partly | Claim: Profit growth > sales growth (27% vs 39% example) | Clarity: medium

**R2. Integrated machined-component margin moat**
- Type: investing | Market: Indian forging/precision engineering | Timeframe: Annual
- Entry: Prefer 90%+ in-house forging+machining suppliers with OPM > 30% (vs ~15% job work)
- Stop: number not given
- Exit: Gemini adds: exit if OPM < 20%
- Conditions: none
- Data needed: OPM, segment mix
- Testable: yes | Claim: Integration lifts margin 15% -> 31%+ | Clarity: medium

**R3. Realisation per kg step-up**
- Type: investing | Market: Indian forging companies | Timeframe: Annual
- Entry: Accumulate when realisation/kg rises ~40%+ (e.g. Rs 245 -> 345-350)
- Stop: number not given
- Exit: Exit if realisation falls
- Conditions: none
- Data needed: Volume (tonnes) and revenue to compute Rs/kg
- Testable: yes | Claim: none | Clarity: medium

**R4. Europe energy-cost export share shift**
- Type: investing | Market: Indian forging exporters | Timeframe: Multi-year
- Entry: Prefer exporters while EU energy costs stay high; Gemini threshold export growth >30% vs domestic 25% (unverified)
- Stop: number not given
- Exit: Exit when export growth drops to single digit (Gemini)
- Conditions: none
- Data needed: EU gas prices, export revenue
- Testable: partly | Claim: none | Clarity: low

**R5. SME value-chain laddering**
- Type: investing | Market: Indian SME engineering stocks | Timeframe: Multi-year
- Entry: Companies adding processes with sales doubling even if OPM flat (~18%)
- Stop: number not given
- Exit: Exit if added capacity fails to lift sales
- Conditions: none
- Data needed: Capability additions, sales, OPM
- Testable: partly | Claim: none | Clarity: low

**C. Forecasts to track**
- None.

**D. Comment**
Good sector-economics logic (utilisation, Rs/kg). Several exit thresholds (90% utilisation, OPM <20%, export 30% vs 25%) look like Gemini additions; stock names are missing.

### Video 20: Moving Average & Exponential Moving Average | SMA- EMA Trading Strategy | Stock Market Training | Pushkar Raj Thakur: Stock Market Educator | 7ASY4PtZUTQ
Useful: PARTLY

**A. Key points**
1. SMA weights all candles equally; EMA weights recent candles more -> EMA preferred for intraday.
2. Intraday (15-min): 7 EMA (fast) + 21 EMA (slow).
3. Swing: 21 EMA + 50 EMA. Positional/investing: 50 EMA + 200 EMA (golden cross).
4. MAs act as dynamic support/resistance; in uptrend price bounces from 50 EMA.
5. Filter: avoid buying any stock trading below its 50-day EMA.

**B. Rules**

**R1. 7/21 EMA bullish cross (15-min)**
- Type: intraday | Market: NSE stocks/index | Timeframe: 15-min
- Entry: 7 EMA crosses above 21 EMA; buy on break of crossover candle high (confirmation from Gemini notes)
- Stop: Low of crossover candle
- Exit: Reverse cross or trailing SL
- Conditions: none
- Data needed: 15-min OHLC
- Testable: yes | Claim: none | Clarity: medium

**R2. 7/21 EMA bearish cross (15-min)**
- Type: intraday | Market: NSE stocks/index | Timeframe: 15-min
- Entry: 7 EMA crosses below 21 EMA -> short
- Stop: High of crossover candle
- Exit: Reverse cross or trailing SL
- Conditions: none
- Data needed: 15-min OHLC
- Testable: yes | Claim: none | Clarity: medium

**R3. 21/50 EMA swing cross**
- Type: swing | Market: NSE stocks | Timeframe: Daily (TF number not given)
- Entry: Use 21/50 EMA cross for swing (entry details number not given)
- Stop: number not given
- Exit: number not given
- Conditions: none
- Data needed: Daily OHLC
- Testable: partly | Claim: none | Clarity: low

**R4. 50/200 EMA golden cross**
- Type: positional | Market: NSE stocks/index | Timeframe: Daily
- Entry: 50 EMA crosses above 200 EMA -> buy
- Stop: number not given
- Exit: 50 EMA crosses below 200 EMA
- Conditions: none
- Data needed: Daily OHLC
- Testable: yes | Claim: none | Clarity: high

**R5. No buy below 50-day EMA filter**
- Type: investing | Market: NSE stocks | Timeframe: Daily
- Entry: Only buy when close > 50 EMA
- Stop: number not given
- Exit: number not given
- Conditions: Filter for other strategies
- Data needed: Daily OHLC
- Testable: yes | Claim: none | Clarity: high

**R6. Pullback-to-50-EMA buy in uptrend**
- Type: swing | Market: NSE stocks | Timeframe: Daily
- Entry: In uptrend, buy when price touches 50 EMA and bounces (bounce not defined)
- Stop: number not given
- Exit: number not given
- Conditions: Uptrend definition not given
- Data needed: Daily OHLC
- Testable: partly | Claim: none | Clarity: low

**C. Forecasts to track**
- None.

**D. Comment**
All textbook MA rules (known). Good as baseline/benchmark strategies. Bullish rule waits for confirmation but bearish rule does not - make them symmetric when testing; golden cross is classically on SMA, not EMA.

### Video 21: A 'shrewd' question at the 1996 Berkshire Hathaway annual meeting | The Financial Review | 7LkIx1OZ9v8
Useful: NO - history of how Berkshire's parent backing let GEICO move its float into equities; no tradable or screenable rule for an Indian retail trader.

### Video 22: A Swing Trading Strategy That Works Like Magic | 2022 | CA Rachana Ranade | CA Rachana Phadke Ranade | 7Onpd8iMXpQ
Useful: YES

**A. Key points**
1. 'RR Super Trending Strategy': Supertrend (trend) + Pivot Points (levels), daily chart.
2. Primary entry: Supertrend green AND daily candle closes above Pivot R1.
3. Secondary entry: Supertrend green AND daily close above central Pivot P (if no R1 setup).
4. Confirm with candlestick/price action/S-R/chart patterns.
5. Target +10%, SL -5% from entry.
6. Use on Nifty 50 universe; avoid sideways markets.
7. Supertrend settings and pivot type/period: number not given.

**B. Rules**

**R1. Supertrend green + daily close above Pivot R1**
- Type: swing | Market: Nifty 50 stocks | Timeframe: Daily
- Entry: Supertrend green AND daily close > R1 (pivot from previous day's H/L/C assumed)
- Stop: -5% from entry
- Exit: +10% from entry
- Conditions: Avoid sideways market (not defined); ST params not given
- Data needed: Daily OHLC
- Testable: yes | Claim: none | Clarity: high

**R2. Supertrend green + daily close above Pivot P**
- Type: swing | Market: Nifty 50 stocks | Timeframe: Daily
- Entry: Supertrend green AND daily close > central pivot P
- Stop: -5% from entry
- Exit: +10% from entry
- Conditions: Use only if no R1 setup
- Data needed: Daily OHLC
- Testable: yes | Claim: none | Clarity: high

**C. Forecasts to track**
- None.

**D. Comment**
Fixed 10%/5% makes it easy to test. Weakness: pivot timeframe not stated (daily vs weekly/monthly pivots change results a lot); +10% on Nifty 50 stocks may take many weeks - add a time stop when testing.

### Video 23: Backtest 100+ TRADING Strategy for FREE | How to Backtest A Trading Strategy | Trading for beginners | Neeraj joshi | 7Ww9ffw7kuQ
Useful: PARTLY

**A. Key points**
1. Streak platform: 100+ pre-made strategies and custom backtests.
2. Pre-made daily strategy (name number not given), 8 Sep 2019 - 12 Aug 2024, SL 15%, target 25%: cumulative +61%; some stocks +128% to +169% (CLAIM).
3. Same strategy on 5-min with SL 5% / target 10%: gross +0.41% over 5,000+ trades -> net loss after brokerage and charges (CLAIM).
4. Custom 5-min test on Tata Motors / Nifty 50: buy when 50 EMA crosses above 100 EMA and VWAP ('50 VWAP') crosses above 50 EMA; SL 2%, target 4%; exit on reverse crosses. Result number not given.
5. Backtest 5 years with transaction costs before going live.

**B. Rules**

**R1. 5-min 50/100 EMA + VWAP cross-above**
- Type: intraday | Market: Tata Motors / Nifty 50 stocks | Timeframe: 5-min
- Entry: 50 EMA crosses above 100 EMA AND VWAP crosses above 50 EMA
- Stop: 2% from entry
- Exit: 4% target, or 50 EMA < 100 EMA, or VWAP < 50 EMA
- Conditions: Both crosses on same bar is rare - define a window (number not given); '50-period VWAP' is unusual
- Data needed: 5-min OHLCV
- Testable: yes | Claim: none | Clarity: medium

**R2. Timeframe compression + cost check**
- Type: other | Market: Any strategy | Timeframe: Daily vs 5-min
- Entry: Before moving a daily strategy to intraday, backtest with full costs
- Stop: number not given
- Exit: number not given
- Conditions: none
- Data needed: Same strategy on both TFs with cost model
- Testable: yes | Claim: Daily +61% (5 yrs) vs 5-min +0.41% gross on 5,000+ trades -> net loss | Clarity: high

**C. Forecasts to track**
- None.

**D. Comment**
Valuable reminder that costs kill high-frequency versions. Weakness: the pre-made strategy is not named so the 61% result can't be reproduced; a 4% target on 5-min intraday is rarely hit before the 3:20 PM square-off.

### Video 24: Warren Buffett | Lecture | University Of Florida | 1998 | Investor Archive | 7Z6x-Ov1smU
Useful: PARTLY

**A. Key points**
1. LTCM lesson: high IQ + leverage + blind faith in sigma/Gaussian models can be ruinous.
2. Circle of competence: reject ~90% of ideas where you can't foresee the business 10 years out.
3. Moat types: GEICO (low-cost in mandatory product), See's/Disney (pricing power, share of mind), Wrigley (no tech disruption).
4. Scuttlebutt: ask competitors (1) which other company's stock would you buy and why, (2) which competitor would you eliminate and why.
5. Coca-Cola has 'no taste memory' -> can be drunk many times a day (Gemini: 5-8 times).
6. Retained earnings test: keep earnings only if each Rs 1 retained creates > Rs 1 of market value.
7. Ignore interest-rate/inflation/Fed forecasts for stock picking.
8. Concentration: a skilled business analyst needs at most ~6 outstanding businesses.

**B. Rules**

**R1. Retained-earnings $1 test**
- Type: investing | Market: Indian equities | Timeframe: 5-year window
- Entry: Prefer companies where increase in market cap over 5 yrs / cumulative retained earnings >= 1.0
- Stop: number not given
- Exit: Exit if ratio stays < 1 for consecutive periods (number not given)
- Conditions: none
- Data needed: Market cap, PAT, dividends (5 yrs)
- Testable: yes | Claim: none | Clarity: high

**R2. Max ~6 stocks for skilled investors**
- Type: investing | Market: Equities | Timeframe: Long term
- Entry: Concentrate in top ~6 highest-conviction businesses
- Stop: number not given
- Exit: Replace when quality drops
- Conditions: Only for those who can value businesses
- Data needed: Portfolio data
- Testable: partly | Claim: none | Clarity: medium

**R3. No price target while moat holds**
- Type: investing | Market: Equities | Timeframe: Long term
- Entry: Buy inside circle of competence; no fixed % target
- Stop: number not given
- Exit: Sell only on permanent moat damage or much better opportunity
- Conditions: none
- Data needed: Fundamentals
- Testable: partly | Claim: none | Clarity: low

**R4. 10-year predictability filter**
- Type: investing | Market: Equities | Timeframe: Long term
- Entry: Reject (~90% of ideas) if you cannot judge the business 10 years ahead; prefer tech-disruption-proof consumer goods
- Stop: number not given
- Exit: number not given
- Conditions: Qualitative
- Data needed: none
- Testable: no | Claim: ~90% of ideas should be rejected | Clarity: low

**R5. Competitor scuttlebutt questions**
- Type: investing | Market: Equities | Timeframe: Research step
- Entry: Ask competitors the 2 questions; buy the company most named as best/most feared
- Stop: number not given
- Exit: number not given
- Conditions: Qualitative
- Data needed: Interviews
- Testable: no | Claim: none | Clarity: low

**R6. Avoid high-yield securities of weak businesses**
- Type: investing | Market: Preferreds / convertibles / bonds | Timeframe: Long term
- Entry: Do not buy preferred/convertible/debt of a mediocre business for coupon
- Stop: number not given
- Exit: Exit on business deterioration
- Conditions: none
- Data needed: Issuer fundamentals
- Testable: no | Claim: none | Clarity: medium

**C. Forecasts to track**
- None.

**D. Comment**
Classic principles; only the retained-earnings test is cleanly testable. 'Scuttlebutt' is really Phil Fisher's method; the '5-8 times a day' Coke figure is a Gemini detail to verify.

### Video 25: How To Find NEXT MULTI BAGGER STOCKS in Indian STOCK MARKET | Fundamental & Technical Trading system | Vikas Agrawal | 7qDoi1U1XZw
Useful: YES

**A. Key points**
1. Screener.in 7 filters: Market cap > Rs 1,000 Cr; ROE > 20%; ROCE > 20%; OPM > 15%; 3-yr EPS growth > 30%; Debt/Equity < 0.25; 3-yr free cash flow > 0 (gives ~60 stocks - CLAIM).
2. Headroom: prefer market cap Rs 1,000-50,000 Cr; mega caps rarely give 10-20x.
3. Regime: buy only when Nifty 50 makes higher highs/higher lows and is above 200 DMA.
4. Daily 'Relative Strength of Stock by Bharat Trader' indicator: buy when RS crosses above 0, exit when below 0 (RS period number not given).
5. Weekly rectangle consolidation: buy on weekly close above rectangle resistance with heavy volume.
6. Cyclicals (autos, metals): low P/E = peak earnings (sell), high P/E = trough (buy).

**B. Rules**

**R1. 7-factor growth-quality screen**
- Type: investing | Market: NSE/BSE stocks mcap Rs 1,000-50,000 Cr | Timeframe: Quarterly rebalance
- Entry: Mcap > 1,000 Cr AND ROE > 20 AND ROCE > 20 AND OPM > 15 AND EPS growth 3y > 30 AND D/E < 0.25 AND FCF 3y > 0
- Stop: Fundamental breakdown
- Exit: Exit when EPS growth flattens or ROE/ROCE < 20
- Conditions: none
- Data needed: Screener.in fundamentals
- Testable: yes | Claim: ~60 stocks pass | Clarity: high

**R2. Nifty > 200 DMA + HH/HL regime filter**
- Type: investing | Market: Nifty 50 as filter | Timeframe: Daily
- Entry: Take new longs only when Nifty close > 200 DMA and structure is HH/HL
- Stop: Nifty close below 200 DMA
- Exit: Stop new buys when Nifty < 200 DMA or LH/LL
- Conditions: HH/HL pivot definition not given
- Data needed: Nifty daily OHLC
- Testable: yes | Claim: none | Clarity: high

**R3. Relative Strength zero-line cross**
- Type: swing | Market: Screened stocks vs Nifty | Timeframe: Daily
- Entry: Buy when RS (Bharat Trader) crosses above 0 and Nifty > 200 DMA
- Stop: RS back below 0 or recent swing low
- Exit: Exit when RS crosses below 0
- Conditions: RS lookback number not given
- Data needed: Stock and Nifty daily closes
- Testable: yes | Claim: none | Clarity: medium

**R4. Weekly rectangle breakout**
- Type: positional | Market: Screened growth stocks | Timeframe: Weekly
- Entry: Weekly close above rectangle resistance with heavy volume (Gemini: > 20-week avg volume, not from speaker)
- Stop: Gemini: rectangle midpoint or low (not from speaker)
- Exit: RS breakdown / weekly trend reversal
- Conditions: Rectangle min length number not given
- Data needed: Weekly OHLCV
- Testable: partly | Claim: none | Clarity: medium

**R5. Cyclical P/E inversion**
- Type: investing | Market: Indian auto/metal/commodity stocks | Timeframe: Cycle (years)
- Entry: Buy cyclicals when P/E is very high or negative (earnings trough)
- Stop: number not given
- Exit: Sell when P/E hits multi-year low (earnings peak)
- Conditions: 'High/low' P/E thresholds number not given
- Data needed: P/E and EPS history
- Testable: partly | Claim: Low P/E marks cycle peak | Clarity: medium

**C. Forecasts to track**
- None.

**D. Comment**
Best combined fundamental+technical system in the packet: screen -> market regime -> RS trigger. Weakness: RS lookback not stated; volume and stop rules for the rectangle are Gemini additions.

### Video 26: India's Rs 32 Lakh Crore Opportunity: 6 Stocks to Watch | Angel One for Investors | 7t48Ymrthek
Useful: PARTLY

**A. Key points**
1. India to be USD 10 tn economy by 2032; freight 500 crore t -> 800 crore t; logistics market Rs 22 lakh Cr -> > Rs 32 lakh Cr (FORECAST; year for freight/market number not given).
2. Cost per tonne-km: air Rs 72, road Rs 3.8, rail Rs 2, coastal waterways Rs 1.8; govt wants rail share 31% -> 45% via DFC.
3. Value chain: transport, warehousing, freight forwarding/containers, specialised (cold chain, liquid storage), last mile.
4. Mahindra Logistics: 3PL, 19,000+ pin codes, Rivigo B2B express to EBITDA breakeven by FY27 (target), P/S < 1x.
5. CONCOR: ~55% share in rail container/ICDs, DFC beneficiary, capex Rs 900-1,000 Cr per year.
6. Aegis Logistics: port/LPG/liquid terminals; India imports ~60% of LPG; P/E ~52x.
7. BlackBuck (Zinka): asset-light trucker platform, ~25-30% share; FASTag/GPS/fuel monetisation.
8. Delhivery: express parcel scale lowers per-parcel cost; turned FCF positive; acquired Ecom Express.
9. Shadowfax: last-mile / quick-commerce 3PL.

**B. Rules**

**R1. Road-to-rail modal shift beneficiary**
- Type: investing | Market: CONCOR / rail logistics | Timeframe: Multi-year
- Entry: Hold rail-container leader with >50% share while DFC volumes grow (Gemini: double-digit volume growth, unverified)
- Stop: number not given
- Exit: Exit if modal shift stalls or share/pricing erodes
- Conditions: Rail Rs 2 vs road Rs 3.8 per t-km
- Data needed: Rail freight share, CONCOR volumes
- Testable: partly | Claim: Rail share 31% -> 45% | Clarity: medium

**R2. Express logistics FCF turn**
- Type: investing | Market: Delhivery and peers | Timeframe: Quarterly
- Entry: Accumulate when company turns FCF positive after scale build-up (Gemini numbers 1 bn shipments, 18,000 pin codes, EBITDA 4% -> 7% unverified)
- Stop: FCF negative 2 quarters in a row (Gemini)
- Exit: Exit if margins turn negative / key client in-sources
- Conditions: none
- Data needed: FCF, EBITDA margin, shipments
- Testable: partly | Claim: none | Clarity: low

**R3. Strategic LPG/liquid terminal moat**
- Type: investing | Market: Aegis Logistics | Timeframe: Multi-year
- Entry: Prefer hard-to-replicate import terminals (India ~60% LPG import dependent)
- Stop: Gemini: P/E > 55x with volume growth < 10% (unverified)
- Exit: Exit on structural import fall or idle new terminals
- Conditions: P/E ~52x at video time
- Data needed: Terminal capacity, utilisation, P/E
- Testable: partly | Claim: none | Clarity: low

**R4. Asset-light platform first-profit entry**
- Type: investing | Market: BlackBuck (Zinka) | Timeframe: Annual
- Entry: Buy when platform posts first full profitable year with >25% ecosystem share
- Stop: Gemini: revenue growth < 20% (unverified)
- Exit: Exit on falling transactions/engagement
- Conditions: none
- Data needed: PAT, users, revenue growth
- Testable: partly | Claim: ~25-30% trucker share | Clarity: low

**R5. Mahindra Logistics turnaround tracker**
- Type: investing | Market: Mahindra Logistics | Timeframe: Through FY27
- Entry: Track B2B express (Rivigo) EBITDA vs breakeven target; P/S < 1x
- Stop: number not given
- Exit: Exit if FY27 breakeven missed (derived)
- Conditions: none
- Data needed: Segment EBITDA, P/S
- Testable: yes | Claim: B2B express EBITDA breakeven by FY27 | Clarity: medium

**C. Forecasts to track**
- India USD 10 trillion economy by 2032.
- Logistics market Rs 22 lakh Cr -> above Rs 32 lakh Cr (target year number not given).
- Freight 500 crore t -> 800 crore t per year (year number not given).
- Rail freight share 31% -> 45% (govt target; year number not given).
- Mahindra Logistics B2B express (Rivigo) EBITDA breakeven by FY27 - check FY27 results (Q4 FY27, around Apr-May 2027).

**D. Comment**
Theme/stock-idea video from a broker channel; real value is the cost-per-t-km numbers and the FY27 Mahindra Logistics milestone. Almost all entry/exit thresholds in Gemini rules are invented - treat as watchlist, not rules.

### Video 27: The Only Intraday Strategy You Need - Volume Breakout | vijay peswani | 7utduXDfIxA
Useful: YES

**A. Key points**
1. Use 'Volume x Price' (rupee turnover) instead of share volume to track institutional money.
2. Daily chart: prior low/dry-volume consolidation, then sudden institutional activity (thresholds number not given).
3. First 15-min candle (9:15-9:30) turnover must be > Rs 20 Cr.
4. No fresh trade in first 30 minutes (9:15-9:45).
5. After the heavy-volume candle, find the first red pullback candle; buy when a 5-min candle closes above that red candle's high.
6. SL just below the red pullback candle's low; target minimum 1:4 RR.
7. CLAIM: win rate ~40-50%, profit comes from 1:4 RR.

**B. Rules**

**R1. Rs 20 Cr first-candle turnover + red-pullback breakout long**
- Type: intraday | Market: NSE stocks | Timeframe: 15-min filter, 5-min trigger, after 9:45 AM
- Entry: First 15-min turnover > Rs 20 Cr; after 9:45, first red pullback candle; buy on 5-min close above its high
- Stop: Just below red pullback candle low
- Exit: Target = 4 x risk, or major resistance; else EOD (EOD number not given)
- Conditions: Red candle TF (5m or 15m) unclear; no long/short mirror stated
- Data needed: Intraday 5m/15m OHLCV with turnover
- Testable: yes | Claim: Win rate 40-50% with 1:4 RR | Clarity: medium

**R2. Rupee turnover instead of share volume filter**
- Type: intraday | Market: NSE stocks | Timeframe: 15-min
- Entry: Filter stocks by 15-min turnover (Volume x Price) > Rs 20 Cr
- Stop: number not given
- Exit: number not given
- Conditions: Daily dry-volume base first (number not given)
- Data needed: Intraday OHLCV
- Testable: yes | Claim: Turnover tracks institutional flow | Clarity: high

**C. Forecasts to track**
- None.

**D. Comment**
Turnover-based filter is better than share volume (comparable across prices). At 40% win rate and 1:4 RR expectancy is +1R/trade before costs - big if true; test whether 4R targets are hit before close at all.

### Video 28: TradingView Screener: Find Breakout Stocks with High Volume (Step-by-Step guide) | Fynamics | 848X_rsinkA
Useful: PARTLY

**A. Key points**
1. High-volume breakouts work better (examples BSE, Dixon with volume 2-5x normal).
2. TradingView screener: type = stock; Relative Volume >= 5; volume > 1,00,000; 10-day avg volume > 1,00,000; 30-day avg volume > 1,00,000.
3. Market cap Rs 1,000 Cr to Rs 20,000 Cr (Gemini point list says '2,000 cr (200 bn)' - typo: Rs 200 bn = Rs 20,000 Cr).
4. Price change > 1% on the day; optional P/E, P/S, D/E filters (values number not given).
5. Run daily after market close, then check S/R on each chart.
6. Entry/SL/target/timeframe: number not given.

**B. Rules**

**R1. TradingView relative-volume >= 5x breakout screener**
- Type: swing | Market: NSE stocks mcap Rs 1,000-20,000 Cr | Timeframe: Daily (after close)
- Entry: RelVol >= 5 AND Vol > 100,000 AND AvgVol10 > 100,000 AND AvgVol30 > 100,000 AND 1,000 Cr < Mcap < 20,000 Cr AND %chg > 1
- Stop: number not given
- Exit: number not given
- Conditions: Relative volume lookback = TradingView default (number not given)
- Data needed: Daily OHLCV, mcap
- Testable: yes | Claim: none | Clarity: high

**C. Forecasts to track**
- None.

**D. Comment**
Screener only - no trade plan. Combine with an entry/exit from Video 5 or 14 to make it testable; fixed Gemini's market-cap typo.

---
## 1. Top 10 most promising rules
1. V14 Flat Supertrend 5-day base breakout + 23 EMA trail - fully codable setup, defined SL and two exit versions to compare.
2. V2 PWH/PWL failed-breakout swing (futures) - clear levels, SL, partial booking and target; works on liquid F&O stocks.
3. V5 Unusual-volume gap-up screener + 15-min confirmation - every filter has a number; easy daily scan.
4. V8 Monthly-premium cushioned weekly strangle 10:15-14:00 - fully mechanical strike formula; needs a stop added and weekday test.
5. V1 Far-OTM expiry strangle with 2x-combined SL - testable risk cap; check the 90% claims and double-hit days.
6. V25 7-factor screen + Nifty > 200 DMA regime + RS zero-cross - complete fundamental-to-trigger system.
7. V27 Rs 20 Cr first-candle turnover + red-pullback 1:4 RR - specific, intraday, strong expectancy claim to verify.
8. V13 5x delivery + ATH breakout - uses NSE delivery data most retail tests ignore; 30% target, 11-60 days.
9. V18 Quality compounder in 10%+ correction screen - precise thresholds for buying quality on dips.
10. V22 Supertrend green + close above Pivot R1, +10%/-5% - simple fixed-exit swing system on Nifty 50 stocks.

## 2. CSV
```csv
packet,video_id,title,rule,type,market,timeframe,entry,stop,exit,conditions,data_needed,testable,claim,clarity
Packet_2026-12-01_01,02jhm1OMCVY,OTM Option Selling Strategy | Step by Step Guide | Trading Chanakya,Far-OTM expiry strangle with 2x-combined-premium SL per leg,options,Nifty / Sensex weekly index options,"Expiry day, intraday","Expiry-day morning (exact time number not given): sell CE and PE each >=1% OTM from spot (example Rs 10 each, combined Rs 20)",Each leg: SL = 2 x combined premium (Rs 20 combined -> Rs 40 per leg),"Hold to zero / expiry; 3:15 PM square-off is in Gemini notes (verify). If one leg is stopped, hold the other leg to zero",No scheduled macro event that day; distance >=1% of spot,"1-min CE/PE prices on expiry days, spot, event calendar",yes,"90%+ of >=1% OTM options expire at zero; if one leg is stopped, 90% chance the other goes to zero so loss is capped near combined premium",high
Packet_2026-12-01_01,02jhm1OMCVY,OTM Option Selling Strategy | Step by Step Guide | Trading Chanakya,Dual Supertrend alignment filter for option selling,options,Index options (Nifty / BankNifty / Sensex),Intraday; chart TF number not given,Index Supertrend bullish AND PE price below its own Supertrend -> sell PE; index bearish AND CE below its own Supertrend -> sell CE,Option price closes above its own Supertrend line,"Same as stop, or expiry decay",Supertrend parameters number not given,Index and option OHLC on same timeframe,yes,none,medium
Packet_2026-12-01_01,02jhm1OMCVY,OTM Option Selling Strategy | Step by Step Guide | Trading Chanakya,Gap-up: wait for pullback to Supertrend/MA before selling PE,options,Index options,"Intraday, 5-min (per notes)","On gap-up open do not sell at 9:15; wait for index to pull back to Supertrend/MA support, sell PE after first reversal candle",Index closes below Supertrend line,Decay to zero or 3:15 PM (per notes),Gap size number not given; MA period number not given; reversal candle not defined,"Index 5-min OHLC, PE prices, previous close",partly,Better risk-reward than selling at open,medium
Packet_2026-12-01_01,1AH3jnUBRMo,"Weekly, Daily & 15 Min Chart se kaise karein Perfect Trade Selection? | Complete Swing Trading Strategy",PWH failed-breakout (bearish trap) swing short,swing,NSE F&O stocks (futures/options),"Weekly levels, Daily close, 15-min entry",Daily candle trades above PWH and closes back below PWH; then short on 15-min break of the swing low (below PWH) formed before the highest high,Highest high of the false breakout,"T1 = 1R: book 50-60%, move SL to entry; rest exits at PWL",Liquid F&O stocks only,"Weekly H/L, daily OHLC, 15-min OHLC",yes,none,high
Packet_2026-12-01_01,1AH3jnUBRMo,"Weekly, Daily & 15 Min Chart se kaise karein Perfect Trade Selection? | Complete Swing Trading Strategy",PWL failed-breakdown (bullish trap) swing long,swing,NSE F&O stocks (futures/options),"Weekly levels, Daily close, 15-min entry",Daily candle trades below PWL and closes back above PWL; then buy on 15-min break of the swing high (above PWL) formed before the lowest low,Lowest low of the false breakdown,"T1 = 1R: book 50-60%, move SL to entry; rest exits at PWH",Liquid F&O stocks only,"Weekly H/L, daily OHLC, 15-min OHLC",yes,none,high
Packet_2026-12-01_01,1AH3jnUBRMo,"Weekly, Daily & 15 Min Chart se kaise karein Perfect Trade Selection? | Complete Swing Trading Strategy",Next-month contract if setup after the 15th,futures,NSE stock futures/options,"Swing, 8-14 days","If trigger date > 15th of month, trade next-month contract instead of current month",Chart SL,Chart targets,Expected holding 8-14 days (CLAIM),"Trade dates, contract expiry dates, roll cost",partly,Typical swing takes 8-14 days,high
Packet_2026-12-01_01,1AH3jnUBRMo,"Weekly, Daily & 15 Min Chart se kaise karein Perfect Trade Selection? | Complete Swing Trading Strategy",Risk-% position sizing,other,Any,Per trade,"Position Rs = Capital x Risk% / SL%; Risk 1% for F&O, up to 3% for cash (per notes)",Chart-based SL %,Strategy exit,No fixed-point SLs,"Capital, entry, SL",yes,none,high
Packet_2026-12-01_01,1AH3jnUBRMo,"Weekly, Daily & 15 Min Chart se kaise karein Perfect Trade Selection? | Complete Swing Trading Strategy",Directional view via credit spread; naked buys only ITM/ATM far expiry,options,NSE stock/index options,Swing,Bullish: sell OTM PE + buy further OTM PE; bearish: sell OTM CE + buy further OTM CE; naked buy only ITM/ATM far expiry,Underlying chart SL,Underlying chart target,Spread width / strike distance number not given,Option chain history,partly,none,medium
Packet_2026-12-01_01,2e9oqd9V8Wk,Warren Buffett Talks Reinsurance (2018),Wide-moat leader at 12-13x P/E even with high P/B,investing,Equities (US example; apply to Indian leaders),Multi-year,"Buy sector-dominant moat company when P/E falls to ~12-13x, ignore P/B ~3x",number not given,number not given,Moat judged qualitatively,"P/E, P/B history, market share, growth",partly,Costco at 12-13x P/E was a big mispricing,low
Packet_2026-12-01_01,2e9oqd9V8Wk,Warren Buffett Talks Reinsurance (2018),Avoid low-entry-barrier industries,investing,Equities,Long term,Avoid sectors where new capital enters easily (e.g. reinsurance),number not given,Exit if barriers weaken,Qualitative,"Industry entry data, margins trend",no,none,low
Packet_2026-12-01_01,2fEvzJjVWw0,Warren Buffett: Why Young Investors Should Focus On Tech Stocks,Prefer high-dispersion sectors for stock picking,investing,Equities,Long term,Focus research on sectors with high cross-sectional return dispersion (e.g. Tech) vs low-dispersion commodity sectors,number not given,number not given,Dispersion threshold number not given,"Sector constituents' returns (e.g. 1-3 yr), dispersion stats",partly,Picking alpha is higher in high-dispersion sectors,medium
Packet_2026-12-01_01,2fEvzJjVWw0,Warren Buffett: Why Young Investors Should Focus On Tech Stocks,Large capital -> large-market-size sectors only,investing,Equities,Long term,Specialise in sectors with large total market size,number not given,number not given,Size threshold number not given,Sector market caps,no,none,low
Packet_2026-12-01_01,3OPfKRN6lVI,Unusual Volume Breakout Screener | How to Catch the Next Move!,Unusual-volume gap-up screener,swing,NSE cash stocks,Daily (scan after close),"Vol > 2 x SMA20(Vol) AND Vol > each of Vol[1..5] AND Close > High[1] AND Low > High[1] AND Close > 50 AND Vol > 1,000,000",number not given,number not given,Candidates for next-day trades,Daily OHLCV,yes,none,high
Packet_2026-12-01_01,3OPfKRN6lVI,Unusual Volume Breakout Screener | How to Catch the Next Move!,15-min close above breakout-candle high,intraday,Screened NSE stocks,15-min (next sessions),15-min candle closes above high of the screened daily breakout candle (or inside-bar breakout),Low of breakout candle / consolidation zone,Target number not given (trail / follow-up rally),Stock from screener above,Daily + 15-min OHLC,yes,none,medium
Packet_2026-12-01_01,3OPfKRN6lVI,Unusual Volume Breakout Screener | How to Catch the Next Move!,"High-volume red candle: break low = short, break high = short-covering long",swing,NSE stocks,"Daily zone, intraday trigger",Short on break below the high-volume red candle's low; long on break/close above its high,Opposite end of the candle zone,number not given,Volume spike as per screener,Daily + intraday OHLCV,yes,none,medium
Packet_2026-12-01_01,4U9sZUw0msc,Big Profit Strategy For Small Traders For Free,5-min Fib exhaustion pullback long in 5-6% gainers,intraday,"NSE Nifty100/midcap stocks, mcap > Rs 5,000 Cr",5-min,"Stock up >=5-6% on day; Fib low->high; after consecutive, enlarging red candles, an exhaustion red candle holds 0.236/0.382/0.50; buy on close of first green candle",Rs 2-3 below exhaustion candle low / Fib level,Target number not given (speaker expects move to 10-15% day gain); else EOD,Exhaustion candle needs a definition (e.g. largest red body of the pullback); max 2 trades/day,"5-min OHLC, day high/low, mcap",yes,Stocks up 5-6% intraday most likely reach 10-15% same day,medium
Packet_2026-12-01_01,4U9sZUw0msc,Big Profit Strategy For Small Traders For Free,5-min Fib exhaustion bounce short in top losers,intraday,"NSE Nifty100/midcap stocks, mcap > Rs 5,000 Cr",5-min,"Stock in top losers (fall % number not given); Fib high->low; after enlarging green candles and green exhaustion candle at Fib level, short on close of first red candle",Slightly above exhaustion candle high / Fib level (Rs number not given),EOD or trend continuation (target number not given),Same as long,5-min OHLC,yes,none,medium
Packet_2026-12-01_01,4U9sZUw0msc,Big Profit Strategy For Small Traders For Free,"Max 2 entries, 1 stock, fixed capital per day",intraday,Any,Daily,"Max 2 trades/day, only best single stock, equal capital each trade",Fixed hard SL,Target/EOD,none,Trade log,yes,none,high
Packet_2026-12-01_01,4lXuiW_v5j4,NIFTY INTRADAY OPTION STRATEGY | HIGH POP | OPTION TRADING JACKPOT | Option Sailor,Monthly-premium cushioned weekly strangle 10:15-14:00,options,Nifty weekly options,Intraday 10:15 AM - 2:00 PM,"At 10:15: from MONTHLY chain, PE = (ATM - ATM_PE_prem) - PE_prem_at_that_strike; CE = (ATM + ATM_CE_prem) + CE_prem_at_that_strike; sell 1 lot each of these strikes in CURRENT WEEKLY expiry",number not given (time stop 2:00 PM; manual exit if strike breached),Square off both legs at 2:00 PM,Round to nearest strike (rounding rule number not given),Monthly + weekly option chain snapshot at 10:15 and 14:00,yes,High probability of profit,high
Packet_2026-12-01_01,4lXuiW_v5j4,NIFTY INTRADAY OPTION STRATEGY | HIGH POP | OPTION TRADING JACKPOT | Option Sailor,Intraday selling target ~10 points,options,Nifty options,Intraday,Any intraday short-option trade,number not given,Exit at ~10 points gain (~7 net after costs),Unclear if 10 points = Nifty index points or option premium points,"Option prices, cost model",partly,~7 points net after costs is realistic,low
Packet_2026-12-01_01,5-GdbmkR7Ik,3 Simple Steps: How to Catch a Breakout Before it Happens,Higher-low + low-volume pullback + volume breakout,swing,Stocks,Daily,Close above resistance with volume surge after a base of higher lows and low-volume pullbacks; or buy retest of breakout level,Below last higher low,Next resistance; Gemini mentions 20-45% (source unclear),Volume multiples number not given; base length number not given,Daily OHLCV,partly,none,medium
Packet_2026-12-01_01,5-GdbmkR7Ik,3 Simple Steps: How to Catch a Breakout Before it Happens,Post-earnings ~2-month low-volume base breakout,swing,Stocks (example GIC Housing Finance),"Daily, 8-10 days","After earnings volume spike + ~2-month low-volume consolidation, buy on break above base high (example 180)",Base low (example 160),"T1 200, T2 220, extended 230-240; time 8-10 days",Earnings date within base,"Daily OHLCV, results dates",yes,Example: 180 -> 200/220 in 8-10 days,medium
Packet_2026-12-01_01,5MixcTZmZwA,One Up On Wall Street Book Summary ! By Peter Lynch,Prefer low institutional ownership,investing,Equities,Long term,Institutional (FII+DII) holding low - threshold number not given,number not given,number not given,number not given,Shareholding pattern,yes,Ignored stocks outperform,medium
Packet_2026-12-01_01,5MixcTZmZwA,One Up On Wall Street Book Summary ! By Peter Lynch,Prefer low analyst coverage,investing,Equities,Long term,Few analysts cover the stock - number not given,number not given,number not given,number not given,Analyst coverage counts,yes,none,medium
Packet_2026-12-01_01,5MixcTZmZwA,One Up On Wall Street Book Summary ! By Peter Lynch,Avoid hot news-driven stocks,investing,Equities,Long term,Do not buy stocks heavily in news/social buzz,number not given,number not given,Buzz metric not defined,News count / search trends,partly,none,low
Packet_2026-12-01_01,5MixcTZmZwA,One Up On Wall Street Book Summary ! By Peter Lynch,Avoid high client concentration,investing,Equities,Long term,Skip if few customers give most revenue - threshold number not given,number not given,number not given,number not given,Annual report top-customer %,partly,none,medium
Packet_2026-12-01_01,5MixcTZmZwA,One Up On Wall Street Book Summary ! By Peter Lynch,Avoid very high P/E,investing,Equities,Long term,Skip high P/E stocks - cutoff number not given,number not given,number not given,number not given,P/E history,yes,none,low
Packet_2026-12-01_01,5MixcTZmZwA,One Up On Wall Street Book Summary ! By Peter Lynch,Avoid serial acquirers,investing,Equities,Long term,Skip companies doing many acquisitions - count number not given,number not given,number not given,number not given,M&A history,partly,none,low
Packet_2026-12-01_01,5MixcTZmZwA,One Up On Wall Street Book Summary ! By Peter Lynch,Negative rumours + solid fundamentals = opportunity,investing,Equities,Long term,Buy when sentiment is negative but fundamentals intact,number not given,number not given,Sentiment/fundamental thresholds not given,"News sentiment, fundamentals",partly,none,low
Packet_2026-12-01_01,5MixcTZmZwA,One Up On Wall Street Book Summary ! By Peter Lynch,Tax-loss selling season,investing,Equities,Seasonal,US: losers sold Oct-Dec. India adaptation: losers sold Jan-Mar (FY ends 31 Mar) - test rebound in April,number not given,Sell losers in window for tax,Window must match local tax year,"Monthly returns, YTD losers list",yes,Tax-loss selling depresses losers late in tax year,medium
Packet_2026-12-01_01,5d8J2KmKCKg,Free Chartink Scanner For Find Breakout Stocks / sktradingzon / #stockmarketmalayalam,52-week-high proximity + QoQ profit growth screener,swing,NSE/BSE stocks,Daily,"High > 0.95 x Max(252,High) AND Vol > 100,000 AND Mcap > 500 Cr AND %chg > 0 AND Net profit Q0 > Q-1",number not given,number not given,F2 as written is always true (see comment),"Daily OHLCV, mcap, quarterly PAT",yes,none,high
Packet_2026-12-01_01,5d8J2KmKCKg,Free Chartink Scanner For Find Breakout Stocks / sktradingzon / #stockmarketmalayalam,Alert-based range breakout from screener list,swing,Screened stocks,Daily,"Choose stocks in consolidation, alert at range high, buy on breakout",number not given,number not given,Exclude UC/LC stocks; range not defined,"Daily OHLC, circuit data",partly,none,medium
Packet_2026-12-01_01,5lQlA5unNew,Find Winners of the Next Bull Run in 60 Mins | Fundamentals Research Masterclass | ft. Gautam Duggad,Index return follows EPS CAGR (10-yr),macro,Nifty / broad Indian index,10-year rolling,Gemini adds: add when EPS growth expected >20% CAGR for 2-3 yrs (number not from speaker),number not given,Gemini adds: reduce when 2-yr trailing EPS growth <3-5% (number not from speaker),Speaker numbers: 10-yr window only,Nifty EPS and price history 20+ yrs,yes,10-yr index CAGR ~ EPS CAGR,medium
Packet_2026-12-01_01,5lQlA5unNew,Find Winners of the Next Bull Run in 60 Mins | Fundamentals Research Masterclass | ft. Gautam Duggad,Bank valuation by RoA (<1% vs >2%),investing,Indian listed banks,Annual,Prefer banks with sustained RoA > 2% (premium P/B justified),number not given,Exit if RoA falls below 1% (derived),Asset quality stable (Gemini add),"Bank RoA, P/B, GNPA history",yes,"RoA <1% -> low P/B, >2% -> premium P/B",high
Packet_2026-12-01_01,5lQlA5unNew,Find Winners of the Next Bull Run in 60 Mins | Fundamentals Research Masterclass | ft. Gautam Duggad,High P/E acceptable only with fast EPS doubling,investing,Indian equities,2-4 years,Buy 50-100x P/E stock only if EPS can double in ~2 years (effective P/E 25 in 4 yrs),number not given,Exit when growth slows sharply (Gemini: 40% -> 15-20%; speaker number not given),number not given,"Forward/trailing EPS, P/E",yes,100 P/E with EPS doubling every 2 yrs = 25 P/E in 4 yrs,medium
Packet_2026-12-01_01,5lQlA5unNew,Find Winners of the Next Bull Run in 60 Mins | Fundamentals Research Masterclass | ft. Gautam Duggad,RoE trajectory screen (improving > static high),investing,Indian equities,Annual,Buy companies whose RoE rises for consecutive years (e.g. 10% -> 15% -> 20%),number not given,Exit when RoE trend flattens/turns down,Number of years of rise number not given,Annual RoE history,yes,Market re-rates improving RoE more than static high RoE,high
Packet_2026-12-01_01,5lQlA5unNew,Find Winners of the Next Bull Run in 60 Mins | Fundamentals Research Masterclass | ft. Gautam Duggad,FCF conversion filter,investing,Indian equities,Annual,Prefer FCF positive and FCF/PAT > 100%,number not given,Avoid/exit: multi-year negative OCF + receivable days 150-200 + rising debt,Years of negative OCF number not given,"OCF, capex, PAT, debtor days, debt",yes,none,high
Packet_2026-12-01_01,5lQlA5unNew,Find Winners of the Next Bull Run in 60 Mins | Fundamentals Research Masterclass | ft. Gautam Duggad,High margin without moat = de-rating risk,investing,Indian equities,3-5 years,Hold high-margin businesses only with regulatory moat/pricing power (ITC 75-80% share example),number not given,Reduce when well-funded new entrants arrive and incumbent volume growth slows,Margin threshold (Gemini >30%) not from speaker,"Margins, market share, new capacity",partly,Competition hits in 3-5 years,medium
Packet_2026-12-01_01,5lQlA5unNew,Find Winners of the Next Bull Run in 60 Mins | Fundamentals Research Masterclass | ft. Gautam Duggad,10-yr G-Sec yield direction vs equity multiples,macro,Indian equities,Months-years,Raise equity weight when 10-yr G-Sec yield trends down,number not given,Reduce/hedge when yield spikes up,Trend definition number not given,"10-yr G-Sec yield, Nifty P/E",yes,Yields up -> P/E down,medium
Packet_2026-12-01_01,5lQlA5unNew,Find Winners of the Next Bull Run in 60 Mins | Fundamentals Research Masterclass | ft. Gautam Duggad,High dividend yield 4-7% as defensive sleeve,investing,Indian PSUs/commodity stocks,Market regime,Buy 4-7% dividend-yield stocks in volatile/overvalued markets,number not given,Rotate to high-growth (>20% EPS) in bull phase (Gemini add),Regime definition not given,"Dividend yield, drawdowns",yes,High-DY stocks protect downside,medium
Packet_2026-12-01_01,64dXs6f8Sq4,How I Pick the Right Stocks for Swing Trading (30%+ Returns).,5x delivery + ATH/base breakout swing,swing,NSE/BSE stocks mcap > Rs 100 Cr (small/mid),"Daily, 11-60 days","%chg > 0 AND delivery qty >= 10,000 AND delivery >= 5x avg AND close at ATH / multi-year base breakout -> buy on breakout day",Below breakout base (number not given),"Minimum 30% target, then trailing SL",Exclude circuit stocks; avg period for 5x number not given,"Daily OHLC, NSE delivery data (bhavcopy), mcap",yes,30%+ per trade in 11-60 days; 4-5 trades/month; 5-10% monthly,medium
Packet_2026-12-01_01,64dXs6f8Sq4,How I Pick the Right Stocks for Swing Trading (30%+ Returns).,Large caps: wait for retest after 5x-delivery breakout,swing,NSE large caps,Daily,"Same screen; if large cap, buy only on pullback to breakout/support level",Below retest support zone,30% target then trail,Large cap definition (e.g. SEBI top 100) not given,"Daily OHLC, delivery data",yes,Large caps retest before running,medium
Packet_2026-12-01_01,6B8SuTq1UOw,Shubham Agrawal's Swing Strategy Exposed!!,"Flat Supertrend (10,3) 5-day base breakout + 23 EMA trail",swing,NSE mid/small caps,Daily,"Supertrend turns green, then its value is unchanged for >=5 consecutive daily bars; buy on daily close above highest high of that flat phase",Lowest low of the flat phase,"Version A: T1 +10%, T2 +20%. Version B: exit on daily close below 23 EMA",Skip V-shape moves without flat base; base must be near bottom (not high-level),"Daily OHLC, mid/small cap list",yes,none,high
Packet_2026-12-01_01,6B8SuTq1UOw,Shubham Agrawal's Swing Strategy Exposed!!,1-hour trigger / 2-3% dip re-entry variant,swing,NSE mid/small caps,"Daily setup, 1-hour trigger","Same setup; enter on 1-hour close above flat-phase high, or on 2-3% pullback toward breakout level after a missed large breakout candle",Flat-phase low,Same as main rule,none,Daily + 1-hour OHLC,yes,none,high
Packet_2026-12-01_01,6B8SuTq1UOw,Shubham Agrawal's Swing Strategy Exposed!!,Live-test new strategy at 10% size for 6 months,other,Any,6 months,Trade 10% of planned size for first 6 months of a new system,Strategy SL,End of test period,none,Trade log,no,none,high
Packet_2026-12-01_01,6BW8bOcXo9o,Multibagger Stock ka matlab kya hai? Multibagger Stock janiye puri jankari,5-yr growth + ROE > 15% quality screen,investing,Indian equities,Annual,Sales up every year for 5 yrs AND PAT up every year AND low debt (number not given) AND ROE > 15%,number not given,number not given,Moat qualitative; 'reasonable valuation' not defined,"5-yr sales, PAT, D/E, ROE",yes,none,medium
Packet_2026-12-01_01,6BW8bOcXo9o,Multibagger Stock ka matlab kya hai? Multibagger Stock janiye puri jankari,Revenue doubling trajectory,investing,Indian small/mid caps,Annual,"Revenue ~2x YoY for 2-3 consecutive years (speaker's 100->200->400 is an illustration, not a stated rule)",number not given,Exit when growth slows (number not given),Very rare; Gemini turned an example into a hard rule,Annual/quarterly revenue,yes,none,low
Packet_2026-12-01_01,6BW8bOcXo9o,Multibagger Stock ka matlab kya hai? Multibagger Stock janiye puri jankari,Catalyst checklist,investing,Indian small/mid caps,Event-based,"Track companies showing >=1 of: new technology, new product, large order win, export surge, share gain to leadership",number not given,number not given,Order size threshold number not given,Exchange filings / order announcements,partly,none,low
Packet_2026-12-01_01,6BW8bOcXo9o,Multibagger Stock ka matlab kya hai? Multibagger Stock janiye puri jankari,Sunrise sector focus,investing,Indian equities,Long term,"Prefer AI, renewables, EV, defence, semiconductors, healthcare",number not given,number not given,none,Sector classification,partly,These sectors produce future multibaggers,low
Packet_2026-12-01_01,6DFTsscaMf4,Investing Lessons From Warren Buffet's Shareholder Meeting,Long-horizon index compounding vs inflation,investing,S&P 500 (test also Nifty TRI),30 years,Hold broad index long term,number not given,number not given,none,"Index TRI, CPI 1994-2024",yes,"USD 10k -> 200k in S&P 500 vs 20k by inflation, 1994-2024",high
Packet_2026-12-01_01,6DFTsscaMf4,Investing Lessons From Warren Buffet's Shareholder Meeting,Low-cost index fund over active funds,investing,Mutual funds,10-20 years,Prefer lowest-TER index fund (US example 0.02%) over active funds at 0.5-1.5%,number not given,number not given,Indian index fund TERs are higher than 0.02% - compare actual TER,"Fund TERs, SPIVA India data",yes,90%+ active funds underperform over 10-20 yrs,high
Packet_2026-12-01_01,6DFTsscaMf4,Investing Lessons From Warren Buffet's Shareholder Meeting,Insurance float business screen,investing,Insurance stocks,Annual,"Prefer insurers with underwriting profit (combined ratio < 100%, number implied not given) and growing float",number not given,Exit on underwriting losses / float decline,none,"Combined ratio, float, investment book",partly,Berkshire float ~USD 165 bn,medium
Packet_2026-12-01_01,6DFTsscaMf4,Investing Lessons From Warren Buffet's Shareholder Meeting,Brand moat check (trust + status),investing,Consumer stocks,Long term,Prefer brands bought for trust or status (pricing power),number not given,number not given,Qualitative,"Pricing history, margins",no,none,low
Packet_2026-12-01_01,6VClO4SWOyE,How to Select SUPER Intraday Stocks in Live Market | Live Intraday Trading for Beginners,investing.com 15m + 1H 'Strong' rating intraday,intraday,NSE stocks / stock futures / ATM options,"15-min, 9:30 AM - 3:15 PM","At 9:30-9:35, if 15m and 1H both Strong Buy -> long (or ATM CE) on second 15-min candle; both Strong Sell -> short (or ATM PE)",Short: first 15-min candle high; long: first 15-min candle low (long SL derived by Gemini),Square off 3:15-3:30 PM,Rating = investing.com summary of MAs + oscillators,"Historical rating snapshots (not available) or recomputed ratings, 15m OHLC",partly,none,medium
Packet_2026-12-01_01,6VClO4SWOyE,How to Select SUPER Intraday Stocks in Live Market | Live Intraday Trading for Beginners,Daily + weekly + monthly all 'Strong Buy' swing filter,swing,NSE stocks,Daily/weekly/monthly,Go long only when all three ratings are Strong Buy,number not given,Exit when rating downgrades (number not given),none,Ratings history,partly,none,medium
Packet_2026-12-01_01,6VClO4SWOyE,How to Select SUPER Intraday Stocks in Live Market | Live Intraday Trading for Beginners,All 5 timeframes 'Strong Sell' = short only,intraday,NSE stocks,15-min to monthly,"If all 5 ratings Strong Sell at 9:30-9:35, take only short / PE-buy trades",First 15-min candle high,3:15-3:30 PM,none,"Ratings snapshots, 15m OHLC",partly,Stocks with 5x Strong Sell keep falling,medium
Packet_2026-12-01_01,6s6lGzjIWm8,The Secret Formula for Picking Multibagger Stocks | Find Quality Compounders in the Stock Market,Quality compounder in correction screen,investing,"NSE/BSE stocks mcap > Rs 5,000 Cr",Quarterly/annual rebalance,ROE(1y) >= 20 AND ROCE(1y) >= 20 AND ROA >= 10 AND avg ROE(10y) >= 15 AND D/E <= 0.5 AND OPM(10y) >= 15 AND OPM(5y) >= 20 AND P/E < 25 (or <30) AND 6m return between -10% and -90%,number not given,Hold long term; review fundamentals,11th factor not given,"Fundamentals 10 yrs, P/E, 6m returns",yes,Finds future compounders,high
Packet_2026-12-01_01,6s6lGzjIWm8,The Secret Formula for Picking Multibagger Stocks | Find Quality Compounders in the Stock Market,SLBM lending yield on holdings,other,NSE SLBM,Ongoing,Lend long-term held shares on SLBM,number not given,number not given,Only stocks with borrow demand earn fees,SLBM historical lending fees,partly,Extra 4-6% per year,medium
Packet_2026-12-01_01,75BahQQS60g,India's Precision Engineering Boom: 4 Stocks to Watch Part 1,Idle-capacity operating leverage screen,investing,Indian engineering/manufacturing stocks,Annual/quarterly,Capacity utilisation ~60% (30-40% idle) with growing orders and no big new capex,number not given,Gemini adds: exit at 90%+ utilisation or when profit growth < sales growth,none,"Capacity, utilisation, sales, PAT growth",partly,Profit growth > sales growth (27% vs 39% example),medium
Packet_2026-12-01_01,75BahQQS60g,India's Precision Engineering Boom: 4 Stocks to Watch Part 1,Integrated machined-component margin moat,investing,Indian forging/precision engineering,Annual,Prefer 90%+ in-house forging+machining suppliers with OPM > 30% (vs ~15% job work),number not given,Gemini adds: exit if OPM < 20%,none,"OPM, segment mix",yes,Integration lifts margin 15% -> 31%+,medium
Packet_2026-12-01_01,75BahQQS60g,India's Precision Engineering Boom: 4 Stocks to Watch Part 1,Realisation per kg step-up,investing,Indian forging companies,Annual,Accumulate when realisation/kg rises ~40%+ (e.g. Rs 245 -> 345-350),number not given,Exit if realisation falls,none,Volume (tonnes) and revenue to compute Rs/kg,yes,none,medium
Packet_2026-12-01_01,75BahQQS60g,India's Precision Engineering Boom: 4 Stocks to Watch Part 1,Europe energy-cost export share shift,investing,Indian forging exporters,Multi-year,Prefer exporters while EU energy costs stay high; Gemini threshold export growth >30% vs domestic 25% (unverified),number not given,Exit when export growth drops to single digit (Gemini),none,"EU gas prices, export revenue",partly,none,low
Packet_2026-12-01_01,75BahQQS60g,India's Precision Engineering Boom: 4 Stocks to Watch Part 1,SME value-chain laddering,investing,Indian SME engineering stocks,Multi-year,Companies adding processes with sales doubling even if OPM flat (~18%),number not given,Exit if added capacity fails to lift sales,none,"Capability additions, sales, OPM",partly,none,low
Packet_2026-12-01_01,7ASY4PtZUTQ,Moving Average & Exponential Moving Average | SMA- EMA Trading Strategy | Stock Market Training,7/21 EMA bullish cross (15-min),intraday,NSE stocks/index,15-min,7 EMA crosses above 21 EMA; buy on break of crossover candle high (confirmation from Gemini notes),Low of crossover candle,Reverse cross or trailing SL,none,15-min OHLC,yes,none,medium
Packet_2026-12-01_01,7ASY4PtZUTQ,Moving Average & Exponential Moving Average | SMA- EMA Trading Strategy | Stock Market Training,7/21 EMA bearish cross (15-min),intraday,NSE stocks/index,15-min,7 EMA crosses below 21 EMA -> short,High of crossover candle,Reverse cross or trailing SL,none,15-min OHLC,yes,none,medium
Packet_2026-12-01_01,7ASY4PtZUTQ,Moving Average & Exponential Moving Average | SMA- EMA Trading Strategy | Stock Market Training,21/50 EMA swing cross,swing,NSE stocks,Daily (TF number not given),Use 21/50 EMA cross for swing (entry details number not given),number not given,number not given,none,Daily OHLC,partly,none,low
Packet_2026-12-01_01,7ASY4PtZUTQ,Moving Average & Exponential Moving Average | SMA- EMA Trading Strategy | Stock Market Training,50/200 EMA golden cross,positional,NSE stocks/index,Daily,50 EMA crosses above 200 EMA -> buy,number not given,50 EMA crosses below 200 EMA,none,Daily OHLC,yes,none,high
Packet_2026-12-01_01,7ASY4PtZUTQ,Moving Average & Exponential Moving Average | SMA- EMA Trading Strategy | Stock Market Training,No buy below 50-day EMA filter,investing,NSE stocks,Daily,Only buy when close > 50 EMA,number not given,number not given,Filter for other strategies,Daily OHLC,yes,none,high
Packet_2026-12-01_01,7ASY4PtZUTQ,Moving Average & Exponential Moving Average | SMA- EMA Trading Strategy | Stock Market Training,Pullback-to-50-EMA buy in uptrend,swing,NSE stocks,Daily,"In uptrend, buy when price touches 50 EMA and bounces (bounce not defined)",number not given,number not given,Uptrend definition not given,Daily OHLC,partly,none,low
Packet_2026-12-01_01,7Onpd8iMXpQ,A Swing Trading Strategy That Works Like Magic | 2022 | CA Rachana Ranade,Supertrend green + daily close above Pivot R1,swing,Nifty 50 stocks,Daily,Supertrend green AND daily close > R1 (pivot from previous day's H/L/C assumed),-5% from entry,+10% from entry,Avoid sideways market (not defined); ST params not given,Daily OHLC,yes,none,high
Packet_2026-12-01_01,7Onpd8iMXpQ,A Swing Trading Strategy That Works Like Magic | 2022 | CA Rachana Ranade,Supertrend green + daily close above Pivot P,swing,Nifty 50 stocks,Daily,Supertrend green AND daily close > central pivot P,-5% from entry,+10% from entry,Use only if no R1 setup,Daily OHLC,yes,none,high
Packet_2026-12-01_01,7Ww9ffw7kuQ,Backtest 100+ TRADING Strategy for FREE | How to Backtest A Trading Strategy | Trading for beginners,5-min 50/100 EMA + VWAP cross-above,intraday,Tata Motors / Nifty 50 stocks,5-min,50 EMA crosses above 100 EMA AND VWAP crosses above 50 EMA,2% from entry,"4% target, or 50 EMA < 100 EMA, or VWAP < 50 EMA",Both crosses on same bar is rare - define a window (number not given); '50-period VWAP' is unusual,5-min OHLCV,yes,none,medium
Packet_2026-12-01_01,7Ww9ffw7kuQ,Backtest 100+ TRADING Strategy for FREE | How to Backtest A Trading Strategy | Trading for beginners,Timeframe compression + cost check,other,Any strategy,Daily vs 5-min,"Before moving a daily strategy to intraday, backtest with full costs",number not given,number not given,none,Same strategy on both TFs with cost model,yes,"Daily +61% (5 yrs) vs 5-min +0.41% gross on 5,000+ trades -> net loss",high
Packet_2026-12-01_01,7Z6x-Ov1smU,Warren Buffett | Lecture | University Of Florida | 1998,Retained-earnings $1 test,investing,Indian equities,5-year window,Prefer companies where increase in market cap over 5 yrs / cumulative retained earnings >= 1.0,number not given,Exit if ratio stays < 1 for consecutive periods (number not given),none,"Market cap, PAT, dividends (5 yrs)",yes,none,high
Packet_2026-12-01_01,7Z6x-Ov1smU,Warren Buffett | Lecture | University Of Florida | 1998,Max ~6 stocks for skilled investors,investing,Equities,Long term,Concentrate in top ~6 highest-conviction businesses,number not given,Replace when quality drops,Only for those who can value businesses,Portfolio data,partly,none,medium
Packet_2026-12-01_01,7Z6x-Ov1smU,Warren Buffett | Lecture | University Of Florida | 1998,No price target while moat holds,investing,Equities,Long term,Buy inside circle of competence; no fixed % target,number not given,Sell only on permanent moat damage or much better opportunity,none,Fundamentals,partly,none,low
Packet_2026-12-01_01,7Z6x-Ov1smU,Warren Buffett | Lecture | University Of Florida | 1998,10-year predictability filter,investing,Equities,Long term,Reject (~90% of ideas) if you cannot judge the business 10 years ahead; prefer tech-disruption-proof consumer goods,number not given,number not given,Qualitative,none,no,~90% of ideas should be rejected,low
Packet_2026-12-01_01,7Z6x-Ov1smU,Warren Buffett | Lecture | University Of Florida | 1998,Competitor scuttlebutt questions,investing,Equities,Research step,Ask competitors the 2 questions; buy the company most named as best/most feared,number not given,number not given,Qualitative,Interviews,no,none,low
Packet_2026-12-01_01,7Z6x-Ov1smU,Warren Buffett | Lecture | University Of Florida | 1998,Avoid high-yield securities of weak businesses,investing,Preferreds / convertibles / bonds,Long term,Do not buy preferred/convertible/debt of a mediocre business for coupon,number not given,Exit on business deterioration,none,Issuer fundamentals,no,none,medium
Packet_2026-12-01_01,7qDoi1U1XZw,How To Find NEXT MULTI BAGGER STOCKS in Indian STOCK MARKET | Fundamental & Technical Trading system,7-factor growth-quality screen,investing,"NSE/BSE stocks mcap Rs 1,000-50,000 Cr",Quarterly rebalance,"Mcap > 1,000 Cr AND ROE > 20 AND ROCE > 20 AND OPM > 15 AND EPS growth 3y > 30 AND D/E < 0.25 AND FCF 3y > 0",Fundamental breakdown,Exit when EPS growth flattens or ROE/ROCE < 20,none,Screener.in fundamentals,yes,~60 stocks pass,high
Packet_2026-12-01_01,7qDoi1U1XZw,How To Find NEXT MULTI BAGGER STOCKS in Indian STOCK MARKET | Fundamental & Technical Trading system,Nifty > 200 DMA + HH/HL regime filter,investing,Nifty 50 as filter,Daily,Take new longs only when Nifty close > 200 DMA and structure is HH/HL,Nifty close below 200 DMA,Stop new buys when Nifty < 200 DMA or LH/LL,HH/HL pivot definition not given,Nifty daily OHLC,yes,none,high
Packet_2026-12-01_01,7qDoi1U1XZw,How To Find NEXT MULTI BAGGER STOCKS in Indian STOCK MARKET | Fundamental & Technical Trading system,Relative Strength zero-line cross,swing,Screened stocks vs Nifty,Daily,Buy when RS (Bharat Trader) crosses above 0 and Nifty > 200 DMA,RS back below 0 or recent swing low,Exit when RS crosses below 0,RS lookback number not given,Stock and Nifty daily closes,yes,none,medium
Packet_2026-12-01_01,7qDoi1U1XZw,How To Find NEXT MULTI BAGGER STOCKS in Indian STOCK MARKET | Fundamental & Technical Trading system,Weekly rectangle breakout,positional,Screened growth stocks,Weekly,"Weekly close above rectangle resistance with heavy volume (Gemini: > 20-week avg volume, not from speaker)",Gemini: rectangle midpoint or low (not from speaker),RS breakdown / weekly trend reversal,Rectangle min length number not given,Weekly OHLCV,partly,none,medium
Packet_2026-12-01_01,7qDoi1U1XZw,How To Find NEXT MULTI BAGGER STOCKS in Indian STOCK MARKET | Fundamental & Technical Trading system,Cyclical P/E inversion,investing,Indian auto/metal/commodity stocks,Cycle (years),Buy cyclicals when P/E is very high or negative (earnings trough),number not given,Sell when P/E hits multi-year low (earnings peak),'High/low' P/E thresholds number not given,P/E and EPS history,partly,Low P/E marks cycle peak,medium
Packet_2026-12-01_01,7t48Ymrthek,India's Rs 32 Lakh Crore Opportunity: 6 Stocks to Watch,Road-to-rail modal shift beneficiary,investing,CONCOR / rail logistics,Multi-year,"Hold rail-container leader with >50% share while DFC volumes grow (Gemini: double-digit volume growth, unverified)",number not given,Exit if modal shift stalls or share/pricing erodes,Rail Rs 2 vs road Rs 3.8 per t-km,"Rail freight share, CONCOR volumes",partly,Rail share 31% -> 45%,medium
Packet_2026-12-01_01,7t48Ymrthek,India's Rs 32 Lakh Crore Opportunity: 6 Stocks to Watch,Express logistics FCF turn,investing,Delhivery and peers,Quarterly,"Accumulate when company turns FCF positive after scale build-up (Gemini numbers 1 bn shipments, 18,000 pin codes, EBITDA 4% -> 7% unverified)",FCF negative 2 quarters in a row (Gemini),Exit if margins turn negative / key client in-sources,none,"FCF, EBITDA margin, shipments",partly,none,low
Packet_2026-12-01_01,7t48Ymrthek,India's Rs 32 Lakh Crore Opportunity: 6 Stocks to Watch,Strategic LPG/liquid terminal moat,investing,Aegis Logistics,Multi-year,Prefer hard-to-replicate import terminals (India ~60% LPG import dependent),Gemini: P/E > 55x with volume growth < 10% (unverified),Exit on structural import fall or idle new terminals,P/E ~52x at video time,"Terminal capacity, utilisation, P/E",partly,none,low
Packet_2026-12-01_01,7t48Ymrthek,India's Rs 32 Lakh Crore Opportunity: 6 Stocks to Watch,Asset-light platform first-profit entry,investing,BlackBuck (Zinka),Annual,Buy when platform posts first full profitable year with >25% ecosystem share,Gemini: revenue growth < 20% (unverified),Exit on falling transactions/engagement,none,"PAT, users, revenue growth",partly,~25-30% trucker share,low
Packet_2026-12-01_01,7t48Ymrthek,India's Rs 32 Lakh Crore Opportunity: 6 Stocks to Watch,Mahindra Logistics turnaround tracker,investing,Mahindra Logistics,Through FY27,Track B2B express (Rivigo) EBITDA vs breakeven target; P/S < 1x,number not given,Exit if FY27 breakeven missed (derived),none,"Segment EBITDA, P/S",yes,B2B express EBITDA breakeven by FY27,medium
Packet_2026-12-01_01,7utduXDfIxA,The Only Intraday Strategy You Need - Volume Breakout,Rs 20 Cr first-candle turnover + red-pullback breakout long,intraday,NSE stocks,"15-min filter, 5-min trigger, after 9:45 AM","First 15-min turnover > Rs 20 Cr; after 9:45, first red pullback candle; buy on 5-min close above its high",Just below red pullback candle low,"Target = 4 x risk, or major resistance; else EOD (EOD number not given)",Red candle TF (5m or 15m) unclear; no long/short mirror stated,Intraday 5m/15m OHLCV with turnover,yes,Win rate 40-50% with 1:4 RR,medium
Packet_2026-12-01_01,7utduXDfIxA,The Only Intraday Strategy You Need - Volume Breakout,Rupee turnover instead of share volume filter,intraday,NSE stocks,15-min,Filter stocks by 15-min turnover (Volume x Price) > Rs 20 Cr,number not given,number not given,Daily dry-volume base first (number not given),Intraday OHLCV,yes,Turnover tracks institutional flow,high
Packet_2026-12-01_01,848X_rsinkA,TradingView Screener: Find Breakout Stocks with High Volume (Step-by-Step guide),TradingView relative-volume >= 5x breakout screener,swing,"NSE stocks mcap Rs 1,000-20,000 Cr",Daily (after close),"RelVol >= 5 AND Vol > 100,000 AND AvgVol10 > 100,000 AND AvgVol30 > 100,000 AND 1,000 Cr < Mcap < 20,000 Cr AND %chg > 1",number not given,number not given,Relative volume lookback = TradingView default (number not given),"Daily OHLCV, mcap",yes,none,high
```

ALL VIDEOS DONE: 28