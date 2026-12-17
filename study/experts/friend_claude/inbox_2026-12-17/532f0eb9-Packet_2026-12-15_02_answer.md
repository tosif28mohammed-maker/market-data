# Packet_2026-12-15_02 - Answer

Notes on reading this file: many transcripts have lines removed or end mid-sentence. "number not given" means the number is not in the supplied text. "Claim" is what the speaker or article says, not a verified fact. No rule here has been backtested. For articles, the ID is the article number (or page name) from the link. 

### Video 1: How to Use OI Spurts Strategy for Intraday Trading 📊 | Kushal Varshney | Prime Technical India | LsegAufpGq4
Useful: YES

**A. Key points**

1. Open NSE Market Data > change in open interest (OI Spurts) at 9:25 AM or just after, not at the open.
2. Take the top 5 stocks by OI change and skip indices. Example at 9:25: United Spirits 10%, Radico 5.5%, then RVNL, TMPV and Cochin Shipyard.
3. By noon the list had changed: Radico 69%, another stock 23%, Max Health 18%, CDSL 17% (transcript may be wrong on names).
4. Use the 5-minute chart. Plan longs only above the previous day's high (PDH) and shorts below the previous day's low (PDL). Skip stocks between the two.
5. Setup 1: two green candles closing above PDH. He does not use it here because it forms before 9:25.
6. Setup 2, low volume: ignore the first 3 candles, then find the candle with the lowest volume so far. Buy above its high, with the stop at its low.
7. Setup 3, "Vande Bharat": above PDH, a green candle followed by a red candle inside it. Buy above the green high, stop at the red low.
8. Add a small buffer. He says Rs 3.60 on a Rs 3,600 stock, heard as 1%; the arithmetic gives 0.1%.
9. First target 1:2, then move the stop to cost and hold the rest until 3:15 PM.
10. Claims: United Spirits gave more than 1:6 (later heard as "1:67"; transcript may be wrong), Radico more than 1:8, best ever 1:53, and one 1:10 to 1:20 trade each week.
11. His OI example, 500 to 1 lakh contracts, is called 100%; it is really 19,900%.

**B. Rules**

**Rule 1.1: OI spurt top-5 selection**

- Type: intraday
- Market: NSE F&O stocks
- Timeframe: 9:25 AM scan, 5m chart
- Entry: At or after 9:25 AM list the top 5 stocks by % change in OI; keep only those above PDH (long) or below PDL (short)
- Stop: Set by the entry setup
- Exit: Set by the entry setup
- Conditions: Skip indices and stocks between PDL and PDH; minimum OI change: number not given; last entry time: number not given
- Data needed: Time-stamped OI snapshots, previous day high/low, 5m OHLCV
- Testable: yes
- Claim: Momentum is likely in stocks with early OI change
- Clarity: high

**Rule 1.2: Low-volume candle breakout**

- Type: intraday
- Market: NSE F&O stocks
- Timeframe: 5m
- Entry: After the first 3 candles, the candle with the lowest volume of the day so far forms above PDH: buy above its high (short mirror below PDL)
- Stop: Low of that candle, plus about 0.1% buffer
- Exit: Part at 1:2, then stop to cost and exit the rest at 3:15 PM
- Conditions: Stock must be in the top-5 OI list
- Data needed: 5m OHLCV, PDH/PDL, OI snapshots
- Testable: yes
- Claim: More than 1:6 in United Spirits
- Clarity: high

**Rule 1.3: Green candle + red inside candle (Vande Bharat)**

- Type: intraday
- Market: NSE F&O stocks
- Timeframe: 5m
- Entry: Above PDH, a green candle is followed by a red candle fully inside it: buy above the green candle's high
- Stop: Low of the red candle, plus about 0.1% buffer
- Exit: Part at 1:2, then stop to cost and exit the rest at 3:15 PM
- Conditions: Stock in the top-5 OI list; short mirror is implied
- Data needed: 5m OHLC, PDH/PDL, OI snapshots
- Testable: yes
- Claim: More than 1:8 in Radico
- Clarity: high

**C. Forecasts to track**

- None.

**D. Comment**

One of the most complete rule sets here: scan, filter, entry, stop and exit are all given. OI change does not show direction, so the PDH/PDL filter does that work. Only one day is shown, and historical 9:25 OI snapshots must be collected or bought for a fair test.

### Video 2: The 5-Minute 9 EMA + VWAP Strategy That Catches Big Crypto Moves | CoinSwitch | MJ9ul6CdycY
Useful: YES

**A. Key points**

1. Use only the 5-minute chart with a 9-period EMA and VWAP. VWAP source is (high + low + close) / 3.
2. Long setup: 9 EMA crosses above VWAP, one candle pulls back, and the next candle moves up through the previous candle's high. Buy at that candle's close.
3. Short setup is the reverse.
4. Stop: the trigger candle's low (high for shorts) with a small buffer. If VWAP is very close, put it just beyond VWAP. If the trigger candle is too small, use the previous candle.
5. Take the first profit at 1:1.5 (sometimes 1:2). Do not trail before about 1:1 to 1:1.5.
6. After that, exit when a candle closes on the other side of the 9 EMA.
7. Re-entry is allowed after another pullback to VWAP in the same direction.
8. Try it with the smallest size (0.01 lot) for 50-60 trades first.
9. He shows losing trades as well; one move reached 1:3. No win rate is given.

**B. Rules**

**Rule 2.1: 9 EMA/VWAP cross and retest (long)**

- Type: intraday
- Market: Crypto
- Timeframe: 5m
- Entry: 9 EMA is above VWAP after a cross; one pullback candle; next candle closes above the pullback candle's high: buy at the close
- Stop: Below the trigger candle's low, or just below VWAP if near; buffer: number not given
- Exit: Part at 1:1.5 (or 1:2); exit the rest on a 5m close below 9 EMA
- Conditions: No trailing before about 1:1 to 1:1.5
- Data needed: 5m OHLCV, 9 EMA, VWAP (hlc3)
- Testable: yes
- Claim: Small stops with large targets; no win rate
- Clarity: high

**Rule 2.2: 9 EMA/VWAP cross and retest (short)**

- Type: intraday
- Market: Crypto
- Timeframe: 5m
- Entry: 9 EMA is below VWAP after a cross; one pullback candle up; next candle closes below the pullback candle's low: sell at the close
- Stop: Above the trigger candle's high, or just above VWAP if near
- Exit: Part at 1:1.5; exit the rest on a 5m close above 9 EMA
- Conditions: Same trailing rule
- Data needed: 5m OHLCV, 9 EMA, VWAP (hlc3)
- Testable: yes
- Claim: One example gave 1:3
- Clarity: high

**Rule 2.3: Re-entry at VWAP**

- Type: intraday
- Market: Crypto
- Timeframe: 5m
- Entry: After an exit, price returns to VWAP and turns again in the original direction: enter at the trigger candle's close
- Stop: Trigger candle's low/high or just beyond VWAP
- Exit: Same as the main rule
- Conditions: 9 EMA and VWAP order must be unchanged; maximum re-entries: number not given
- Data needed: 5m OHLCV, 9 EMA, VWAP
- Testable: yes
- Claim: None
- Clarity: medium

**C. Forecasts to track**

- None.

**D. Comment**

Rules are nearly complete and can be coded. Crypto trades all day, so VWAP reset time matters and must be fixed (for example 00:00 UTC). In sideways markets the 9 EMA crosses VWAP often, so costs may remove the edge.

### Video 3: Is Modern Capitalism Broken? | Patrick Boyle | Hidden Forces | MloKMQx6slo
Useful: NO - a talk about capitalism and the August 2024 fall; no method in the kept lines.

### Video 4: First Trade 9th December 2026: Zee Business Live | Share Market Live Updates | Stock Market News | Zee Business | N4r4OVvFjfE
Useful: YES

**A. Key points**

1. Programme date: 9 December 2026, the day after weekly expiry.
2. Previous-day cash flow: FII sold Rs 10,230 crore and domestic funds bought Rs 14,880 crore.
3. Nifty support 25,800-25,900; resistance about 26,000-26,150 (lower number heard as "2600"; transcript may be wrong).
4. Bank Nifty support 63,700-63,925; resistance 64,375-64,700.
5. Plan: let the market open and see which zone it reaches first. Buy near support; book profit or sell near resistance, then look to re-enter lower.
6. Fed guide: dot plot showing up to two hikes next year is good for markets, three is bad, and one means a pause. A neutral rate up 15 bps to 3.35% would be bearish.
7. Caution advised from Wednesday to Friday: Fed result at 12:30 AM IST, US CPI on Thursday (3.7% expected), US shutdown deadline on Friday.
8. Pidilite: closed near 1,570-1,571; buy; stop heard as "155", first target as "195", second target 1,610 if 1,600 is crossed. The likely stop and first target are 1,555 and 1,595 (transcript may be wrong).
9. Jindal Steel: buy after an open-equals-low day closing near the day's high; levels are cut or unclear.
10. US 10-year yield stayed above 5% for six sessions; Brent was about $90-91.

**B. Rules**

**Rule 4.1: First-touch range trade**

- Type: intraday
- Market: Nifty and Bank Nifty
- Timeframe: intraday, 9 December 2026
- Entry: If support is reached first, buy: Nifty 25,800-25,900, Bank Nifty 63,700-63,925. If resistance is reached first, sell/book: Nifty about 26,000-26,150, Bank Nifty 64,375-64,700
- Stop: number not given
- Exit: Opposite zone (implied)
- Conditions: Wait for the opening move; mixed signals after weekly expiry
- Data needed: Intraday OHLC
- Testable: yes
- Claim: None
- Clarity: high

**Rule 4.2: Open = low with close near high: next-day buy**

- Type: swing
- Market: NSE stocks (Jindal Steel example)
- Timeframe: daily
- Entry: After a day when open equals low and the close is near the high, buy the next day
- Stop: number not given (transcript ends)
- Exit: number not given (transcript ends)
- Conditions: 'Near the high' limit: number not given
- Data needed: Daily OHLC
- Testable: partly
- Claim: None
- Clarity: medium

**Rule 4.3: Pidilite momentum call**

- Type: swing
- Market: Pidilite
- Timeframe: short term, from 9 December 2026
- Entry: Buy near the 1,570-1,571 spot close
- Stop: 1,555 (heard as 155; transcript may be wrong)
- Exit: 1,595 (heard as 195), then 1,610 above 1,600
- Conditions: Some general market support is needed
- Data needed: Daily/intraday OHLC
- Testable: yes
- Claim: None
- Clarity: medium

**Rule 4.4: Fed dot-plot guide**

- Type: macro
- Market: US and global equities
- Timeframe: Fed meeting days
- Entry: Up to 2 hikes shown for next year: positive. 3 hikes: negative. 1 hike: pause
- Stop: not applicable
- Exit: not applicable
- Conditions: Neutral rate raised by 15 bps to 3.35% is negative
- Data needed: Fed projections, index returns
- Testable: partly
- Claim: None
- Clarity: medium

**C. Forecasts to track**

- 9 Dec 2026: Pidilite to 1,595 and then 1,610.
- 9 Dec 2026: Fed expected to raise by 0.25% (other articles in this packet report that it did).
- 10 Dec 2026: US CPI expected at 3.7%.
- 2027: US inflation seen falling to 2.5% by some foreign brokers.
- 2027: airline industry profit expected to fall (IATA).

**D. Comment**

The "which level first" plan is easy to score each day. Stops are missing for the index trades, and the gap between reward and risk is small if the zone breaks. Collect these daily levels for at least 50 sessions before trusting them.

### Video 5: Sushil Kedia Stocks Picks | बाजार में गिरावट कहां करें निवेश? | Big Market Voice | Anuj Singhal | CNBC Awaaz. | Nnc4H1uR5Ag
Useful: PARTLY

**A. Key points**

1. Interview date: number not given.
2. Nifty view: about 500 points of room left, toward 26,600-26,650, and about 1,500 points in Bank Nifty. He calls this a risk guide, not a forecast.
3. After that, prepare for a fall toward about 25,300 (the kept line also has "200 300"), then a possible rise to 28,500-29,000 by the Budget.
4. IT shares: take profit when correction signals appear, but do not short, even if they may fall 10-12%.
5. Claims: HCL Tech up 60% from April-May; TCS may pass 7,000 in 2 to 2.5 years; Wipro may rise another 50%.
6. Capital-market shares (Motilal Oswal, Angel One, CDSL, BSE, MCX): hold old positions, add nothing new now, and re-enter after a mild correction. One share bought at 3,200-3,300 has a target of 5,500 (name is cut).
7. Do not chase shares after a huge rise: Navin Fluorine at 11,600 against his 4,000 purchase.
8. HDFC Bank rose from 670 to 870 (30%): take profit on a signal but do not short.
9. ICICI Bank may underperform; Kotak Mahindra Bank may fall sharply.

**B. Rules**

**Rule 5.1: Do not short a strong sector in a correction**

- Type: swing
- Market: Indian IT shares
- Timeframe: 2-7 days to spot the signal
- Entry: Do not open shorts when a strong uptrend starts a 10-12% correction
- Stop: not applicable
- Exit: Take profit on longs when the corrective signal appears (signal: not stated)
- Conditions: Re-enter after the correction
- Data needed: Daily OHLC
- Testable: partly
- Claim: TCS above 7,000 in 2-2.5 years
- Clarity: low

**Rule 5.2: Wait for a pullback in capital-market shares**

- Type: positional
- Market: Motilal Oswal, Angel One, CDSL, BSE, MCX
- Timeframe: weeks to months
- Entry: No fresh buying after a near-100% rise; re-enter after a mild correction (size: number not given)
- Stop: number not given
- Exit: One target given: 5,500 (share name cut)
- Conditions: Existing holders can stay
- Data needed: Daily OHLC
- Testable: partly
- Claim: None
- Clarity: low

**Rule 5.3: Nifty three-stage path**

- Type: positional
- Market: Nifty
- Timeframe: until the Union Budget
- Entry: Reduce near 26,600-26,650; look to buy near 25,300
- Stop: number not given
- Exit: 28,500-29,000
- Conditions: Stage 2 must happen before stage 3
- Data needed: Daily OHLC
- Testable: yes
- Claim: 'Possible', not certain
- Clarity: medium

**C. Forecasts to track**

- Interview date not given. Nifty: 26,600-26,650, then about 25,300, then 28,500-29,000 by the Union Budget.
- Bank Nifty: about 1,500 more points up.
- TCS: above 7,000 in 2-2.5 years. Wipro: up 50% (time not given).
- ICICI Bank: underperformance; Kotak Mahindra Bank: sharp fall (time not given).

**D. Comment**

The three-stage Nifty path is specific enough to score. The speaker also says it is not a forecast, which weakens accountability. Entry signals are private and the stock views come from existing holdings.

### Video 6: Applied Portfolio Management - Class 1 - Risk & Return | Patrick Boyle | PtDzY3-7ieE
Useful: PARTLY

**A. Key points**

1. University class on risk and return; not a trading video, but some methods are testable.
2. Beta hedge: with beta 0.5, hedge $100,000 of stock by shorting $50,000 of index futures.
3. Beta can change when it matters. In the example the stock falls 7% and the index 9%, so the hedge still leaves about a $2,500 loss. The realised beta is heard as 97%, which does not match 7/9 = 78% (transcript may be wrong).
4. Choose the beta period by company history: 5 years normally, 1 year if the business changed.
5. Two-stock example: ABC 11% return and 15% risk; XYZ 25% return and 20% risk. Portfolios of 80/20 and 60/40 both show 13.7% risk.
6. My arithmetic: expected returns are 13.8% and 16.6%, so 60/40 is better at the same risk.
7. Most single-stock risk is removed with about 18-20 shares.
8. Large moves happen far more often than a normal curve suggests: a 5.12% one-day move should come once in about 67,000 years. S&P 500 fell about 12% on one day in March 2020.
9. A call 50% above the price costs more on a volatile growth share than on a water utility, because the large move is more likely.
10. Use semivariance (downside variation) when returns are uneven.

**B. Rules**

**Rule 6.1: Beta-matched futures hedge**

- Type: futures
- Market: US equities and index futures
- Timeframe: holding period of the stock
- Entry: Short index futures worth stock value x beta (example: $100,000 x 0.5 = $50,000)
- Stop: not applicable
- Exit: Close the hedge with the stock; rebalance period: number not given
- Conditions: Recalculate beta with 1 year of data if the business changed, otherwise 5 years
- Data needed: Stock and index prices
- Testable: yes
- Claim: None
- Clarity: high

**Rule 6.2: 18-20 share diversification**

- Type: investing
- Market: Equities
- Timeframe: portfolio
- Entry: Hold about 18-20 shares from different businesses
- Stop: not applicable
- Exit: not applicable
- Conditions: Benefit falls if the shares are highly correlated
- Data needed: Return history of many shares
- Testable: yes
- Claim: Most company-specific risk is gone at about 20 shares
- Clarity: high

**Rule 6.3: Fat-tail stress test**

- Type: other
- Market: Any equity index
- Timeframe: risk planning
- Entry: Size positions for moves beyond 3 standard deviations, not the normal-curve estimate
- Stop: not applicable
- Exit: not applicable
- Conditions: Example: a 5.12% one-day move
- Data needed: Daily index returns
- Testable: yes
- Claim: Normal curve says once in about 67,000 years
- Clarity: high

**C. Forecasts to track**

- None.

**D. Comment**

Useful for portfolio design, not for entries. The beta example is a good warning that hedges drift in a crash. For India, test the 18-20 share result with Nifty 500 data because sector correlation is high.

### Video 7: HIGH DIVIDEND yield stocks are DANGEROUS | TIMVESTMENTS | QQsMUZfDVUA
Useful: PARTLY

**A. Key points**

1. A high dividend yield can be caused by a fallen share price, not by a generous company.
2. If the bad news means lower future profit, the dividend may be cut, so the yield shown is temporary.
3. A 10% yield is mentioned as an example; the rest of that line is cut. No payout limit is given.

**B. Rules**

**Rule 7.1: High-yield trap filter**

- Type: investing
- Market: Dividend shares
- Timeframe: yearly review
- Entry: Do not buy for yield alone if the yield rose because price fell and profit is expected to fall
- Stop: not applicable
- Exit: Review or sell if the dividend is cut
- Conditions: Payout-ratio or cash-flow limit: number not given
- Data needed: Dividend history, EPS forecasts, price
- Testable: partly
- Claim: High-yield shares are dangerous
- Clarity: medium

**C. Forecasts to track**

- None.

**D. Comment**

Correct but common idea, without a threshold. A practical test is to compare future returns of high-yield shares with rising and falling profit. Very little of the video is in the transcript.

### Video 8: The Godfather Of Trading: My Final Warning To The Next Generation! | Titans Of Tomorrow | Qp6S0Onz_iw
Useful: YES

**A. Key points**

1. Guest: the long-time World Cup trading record holder; topics are COT data, open interest, cycles and position size.
2. COT (Commitment of Traders) shows weekly positions as of Tuesday. Use it as background, not as an entry signal.
3. He wants 3 or 4 conditions together: valuation, COT, seasonality, cycles and accumulation. Technical analysis then times the entry.
4. Very high total open interest is nearly always near an important market high, because the market is crowded.
5. Find a crowded market with COT and open interest, then wait for a trigger in the other direction.
6. Short-term cycles: closes move from the low of the daily range to the high and back; small ranges are followed by large ranges and large by small.
7. Time-cycle example: 18 or 33 days between turns, given only as an illustration.
8. Retracements: a seven-year Dow study of 38%, 50% and 62% is mentioned; he says 50% works only sometimes. The result is cut.
9. A premium in a commodity such as wheat has one cause; the explanation is cut.
10. Risk: about 4% per trade. Three losses cost about 12%, which most people can bear. He calls 1-2% too slow and 5-6% too much.
11. He says the mathematical best is about 20%, but people cannot bear it. He disagrees with cutting size during a loss period.
12. Win rate alone means little: a system may win 95% of the time and lose money, and 30% winners can still work.

**B. Rules**

**Rule 8.1: Extreme open interest as a top warning**

- Type: futures
- Market: Futures markets
- Timeframe: weekly/daily
- Entry: When total open interest is very high versus its own history, stop adding longs and prepare for a reversal
- Stop: number not given
- Exit: number not given
- Conditions: 'Very high' level: number not given; a technical trigger is also needed
- Data needed: Open interest and price history
- Testable: partly
- Claim: Almost always close to an important high
- Clarity: medium

**Rule 8.2: Multi-condition COT setup**

- Type: futures
- Market: Futures markets
- Timeframe: weekly setup, daily entry
- Entry: At least 3 of 5 conditions agree: valuation, COT, seasonality, cycles, accumulation; then enter on a technical trigger
- Stop: number not given
- Exit: number not given
- Conditions: COT is as of Tuesday and published later, so test with the publication delay
- Data needed: COT reports, seasonality, price
- Testable: partly
- Claim: COT is suggestive, not a signal alone
- Clarity: low

**Rule 8.3: Small range to large range**

- Type: swing
- Market: Futures/any liquid market
- Timeframe: daily
- Entry: After unusually small daily ranges, prepare for a large range and trade its direction
- Stop: number not given
- Exit: number not given
- Conditions: Small-range definition: number not given; direction needs another rule
- Data needed: Daily OHLC
- Testable: partly
- Claim: A natural repeating cycle
- Clarity: medium

**Rule 8.4: Close-position cycle**

- Type: swing
- Market: Futures/any liquid market
- Timeframe: daily
- Entry: Measure (close - low) / (high - low) over time; look for a turn after several closes near one end
- Stop: number not given
- Exit: number not given
- Conditions: Number of days and limit: number not given
- Data needed: Daily OHLC
- Testable: partly
- Claim: Closes cycle between the low and the high of the range
- Clarity: medium

**Rule 8.5: 4% risk per trade**

- Type: other
- Market: Futures
- Timeframe: per trade
- Entry: Size so that the stop-loss equals 4% of the account
- Stop: Trade stop
- Exit: not applicable
- Conditions: He does not reduce size in a losing period
- Data needed: Trade results
- Testable: yes
- Claim: Best balance of growth and losses people can bear
- Clarity: high

**C. Forecasts to track**

- None.

**D. Comment**

The range cycle, close position and OI extreme ideas can each be defined and tested. The 4% risk is high: ten straight losses would remove about 34% of the account, and correlated trades make it worse. The famous record used far higher risk and is not a guide.

### Video 9: The Ultimate Intraday Blueprint: PDHL + VWAP + CPR Strategy | Financial Frontline | RsS9Lcxg9xE
Useful: YES

**A. Key points**

1. Tools: central pivot range (CPR), first 15-minute range (OR15), previous day's high and low (PDH/PDL) and VWAP.
2. CPR gives the first bias, but do not trade until OR15 breaks (9:15-9:30).
3. Short: price breaks below OR15 low and stays below VWAP. Exit if a candle closes back above VWAP. The full OR15 stop is usually too wide.
4. Long: price breaks above OR15 high and is above VWAP. Target the next marked level.
5. Failed reversal: market opens above CPR and above PDH, but OR15 high never breaks. Result: no long trade. The reverse applies on the downside.
6. Trap day: CPR points up but the market opens sharply lower, or the reverse. Wait for OR15.
7. Inside-bar entry: after a failed short and a move above VWAP, buy when the mother bar's high breaks; stop below the swing low.
8. The strongest days hold one side of VWAP all day.

**B. Rules**

**Rule 9.1: OR15 break with VWAP stop (short)**

- Type: intraday
- Market: Nifty/index (index not named)
- Timeframe: 15m range
- Entry: After 9:30, price breaks OR15 low and is below VWAP: sell
- Stop: Candle close above VWAP (candle size: number not given); wider choice is OR15 high
- Exit: Next marked level below (PDL, CPR or weekly level); may hold all day while below VWAP
- Conditions: Best when the opening trap agrees with the direction
- Data needed: Intraday OHLCV, VWAP, OR15
- Testable: yes
- Claim: The stop was not hit all day on a clean reversal
- Clarity: high

**Rule 9.2: OR15 break with VWAP stop (long)**

- Type: intraday
- Market: Nifty/index (index not named)
- Timeframe: 15m range
- Entry: After 9:30, price breaks OR15 high and is above VWAP: buy
- Stop: Candle close below VWAP
- Exit: Next marked level above (PDH, CPR or weekly level)
- Conditions: Prefer open above CPR
- Data needed: Intraday OHLCV, VWAP, OR15, CPR
- Testable: yes
- Claim: None
- Clarity: high

**Rule 9.3: Failed reversal filter**

- Type: intraday
- Market: Nifty/index (index not named)
- Timeframe: session
- Entry: Open above CPR and PDH, but OR15 high does not break: take no long trade. Mirror for the downside
- Stop: not applicable
- Exit: not applicable
- Conditions: Applies until OR15 breaks
- Data needed: Daily and intraday OHLC, CPR
- Testable: yes
- Claim: '100% failed reversal' in his example
- Clarity: high

**Rule 9.4: Inside bar after a failed short**

- Type: intraday
- Market: Nifty/index (index not named)
- Timeframe: number not given
- Entry: Short idea fails, price moves above VWAP, an inside bar forms: buy above the mother bar's high
- Stop: Below the latest swing low
- Exit: number not given
- Conditions: Needs the VWAP recovery first
- Data needed: Intraday OHLCV, VWAP
- Testable: yes
- Claim: None
- Clarity: medium

**C. Forecasts to track**

- None.

**D. Comment**

The useful change from a normal range breakout is the VWAP-close stop and the no-trade filter. VWAP is often close to price early in the day, so many small losses are likely. Candle size for the close rule must be fixed before testing (5m and 15m).

### Video 10: Session 1: Class Logistics and Valuation Themes | Aswath Damodaran | Snn-sSB3LqU
Useful: NO - introduction to a valuation class; the supplied notes contain no rule or number.

### Video 11: What Are The Key Stocks & Sectors In Focus Today? | Market Cues With Pankaj Pandey Of ICICI Sec | CNBC-TV18 | TgPeXXWKFc4
Useful: PARTLY

**A. Key points**

1. Broker interview; date: number not given.
2. Indian pharma CDMO (contract manufacturing): peptides, oligonucleotides and ADCs are expected to grow 24-28% a year.
3. Encube Ethicals: gross margin about 70%, EBITDA margin about 35%; first-day gain 50%.
4. Value-added dairy: cheese/paneer market about Rs 1 lakh crore; prefer a company that avoids low-margin milk sales (name is cut).
5. Info Edge is used as an indirect way to own Eternal because it holds about 12% of it.
6. ITC's hotel business (heard as "ITC") is preferred because it trades about 30-35% below Indian Hotels on valuation.
7. An industry (the context suggests life insurance) is expected to settle at 15-18% growth in 1-2 years, with VNB margin of 25-26%.

**B. Rules**

**Rule 11.1: CDMO growth theme**

- Type: investing
- Market: Indian pharma CDMO shares
- Timeframe: multi-year
- Entry: Select companies with peptide, oligonucleotide or ADC exposure where market growth is 24-28% a year
- Stop: number not given
- Exit: number not given
- Conditions: Margin example: gross 70%, EBITDA 35% (Encube)
- Data needed: Segment revenue, margins, valuation
- Testable: partly
- Claim: 24-28% growth a year
- Clarity: medium

**Rule 11.2: Holding-company route to Eternal**

- Type: investing
- Market: Info Edge / Eternal
- Timeframe: positional
- Entry: Buy Info Edge instead of Eternal when Info Edge's discount to its stake value is wide (level: number not given)
- Stop: number not given
- Exit: number not given
- Conditions: Stake of about 12%; value the core business separately
- Data needed: Market caps, stake size
- Testable: yes
- Claim: None
- Clarity: medium

**Rule 11.3: Hotel valuation gap**

- Type: investing
- Market: ITC Hotels (heard as ITC) / Indian Hotels
- Timeframe: positional
- Entry: Prefer ITC's hotel business while it is 30-35% cheaper than Indian Hotels
- Stop: number not given
- Exit: Gap narrows (level: number not given)
- Conditions: Growth and margin should be similar
- Data needed: EV/EBITDA or P/E of both companies
- Testable: yes
- Claim: 30-35% discount now
- Clarity: medium

**Rule 11.4: Value-added dairy over liquid milk**

- Type: investing
- Market: Indian dairy shares
- Timeframe: multi-year
- Entry: Prefer companies selling cheese/paneer over low-margin milk
- Stop: number not given
- Exit: number not given
- Conditions: Higher margin and growth than the market
- Data needed: Segment sales and margins
- Testable: partly
- Claim: Market of about Rs 1 lakh crore
- Clarity: low

**C. Forecasts to track**

- CDMO segments: 24-28% yearly growth (end year not given).
- Insurance (context): 15-18% growth and 25-26% VNB margin in 1-2 years.

**D. Comment**

The relative-value ideas (Info Edge and the hotel gap) can be tracked with simple ratios. A discount can last for years without closing. No price, date or stop is given.

### Video 12: Nifty Intraday Expiry Option Selling Strategy | Hedged Trade Setup with Smart Adjustments | Option Seekho Academy | UWLc2W7AcG0
Useful: YES

**A. Key points**

1. Nifty weekly expiry day, entry at 10:00 AM.
2. Sell 1 lot ATM call and 1 lot ATM put. Buy 1 call and 1 put 200 points away. This is an iron fly.
3. Note both break-even points. Stop for the whole trade: 1% (the base is probably deployed capital; not stated).
4. If the market is sideways until 1:00 PM, sell the old hedges and buy new ones 100 points from ATM.
5. If either break-even is reached, sell 4 lots on the untested side, 200 points out of the money.
6. If the market then reverses, exit the 4 lots.
7. Exit everything at 2:30 PM in all cases.
8. Example 23 November: Nifty 25,650; hedges 25,450 put and 25,850 call. At 25,500, four lots of the 25,700 call were sold.
9. Claims: three example days made about Rs 1,891, Rs 1,436 (1%) and Rs 1,653 (1.2%).
10. "Sideways" has no number.

**B. Rules**

**Rule 12.1: Expiry-day iron fly**

- Type: options
- Market: Nifty weekly options
- Timeframe: expiry day, 10:00 AM-2:30 PM
- Entry: At 10:00 AM sell 1 ATM call + 1 ATM put; buy 1 call and 1 put 200 points OTM
- Stop: Total loss of 1% (base not stated; probably deployed capital)
- Exit: 2:30 PM, whatever the result
- Conditions: No other filter given
- Data needed: 1m option prices, costs, margin
- Testable: yes
- Claim: About 1-1.2% on the example days
- Clarity: high

**Rule 12.2: 1 PM hedge tightening**

- Type: options
- Market: Nifty weekly options
- Timeframe: expiry day, 1:00 PM
- Entry: If sideways to 1:00 PM, close both hedges and buy new ones 100 points from ATM
- Stop: Same 1% total stop
- Exit: 2:30 PM
- Conditions: Sideways definition: number not given. Test: neither break-even touched
- Data needed: 1m option prices
- Testable: yes
- Claim: None
- Clarity: medium

**Rule 12.3: Break-even adjustment with 4 extra lots**

- Type: options
- Market: Nifty weekly options
- Timeframe: expiry day, after a break-even is touched
- Entry: Sell 4 lots on the untested side, 200 points OTM from current price
- Stop: Exit the 4 lots if the market reverses (points: number not given); total stop 1%
- Exit: 2:30 PM
- Conditions: The 4 extra lots have no matching hedge
- Data needed: 1m option prices, margin
- Testable: yes
- Claim: 'No worry' if the fall continues
- Clarity: medium

**C. Forecasts to track**

- None.

**D. Comment**

Time, strikes and adjustments are exact, so this can be tested fully. The 4 extra lots are not hedged: a quick expiry-day reversal can lose far more than 1%, and margin rises sharply. Test the iron fly without the adjustment first; three profitable examples prove little.

### Video 13: कैसे काम करते है Top 1% ट्रेडर्स | Mark Minervini: Trade Like a Stock Market Wizard (Hindi Summary) | Decode Wealth Files | ZULYyZxY_Ew
Useful: YES

**A. Key points**

1. Summary of Minervini's method: strong company, strong chart, small stop.
2. Trend template: price above the 150- and 200-day averages; 50-day above 150-day; 150-day above 200-day.
3. 200-day average must rise for at least 1 month, preferably 4-5 months or more.
4. Price must be within 25% of its 52-week high.
5. Price must be at least 100% above its 52-week low, as stated here. I know the commonly quoted book figure as about 30% (some versions 25%); check the book and test both.
6. Only the top 5-10% of shares pass this first filter.
7. Buy only in Stage 2 (breakout, higher highs and lows). Stage 1 moves sideways around the 200-day average, Stage 3 is a wide range near the top, and Stage 4 is a falling trend.
8. Quarterly EPS growth at least 20-40%, ideally accelerating such as 20%, 35%, 60%. Sales growth 20%, 30% or 50%, with rising margins.
9. Remove one-time profit. A one-off gain can make EPS appear up 500%.
10. Stop-loss 5-7%, fixed before entry.
11. A high P/E is not a reason to avoid: P/E may expand 2-3 times (35 to 70 or 105) during a major rise.
12. Do not buy only because a share is down 70% or has a low P/E. A share down 75% can still lose another 90-100%.
13. Claims: over 50% of a share's movement comes from its industry group; turnarounds may give up to 1,000% in months.

**B. Rules**

**Rule 13.1: Stage 2 trend template**

- Type: positional
- Market: Equities
- Timeframe: daily
- Entry: All true: price > 150 DMA and 200 DMA; 50 DMA > 150 DMA > 200 DMA; 200 DMA rising for at least 1 month (prefer 4-5); price within 25% of 52-week high; price at least 100% above 52-week low (test 30% too)
- Stop: 5-7% below entry
- Exit: Trend moves to Stage 3/4, or stop
- Conditions: This is a filter; entry still needs a breakout
- Data needed: Daily OHLC, 52-week high/low
- Testable: yes
- Claim: Only 5-10% of shares pass
- Clarity: high

**Rule 13.2: Accelerating earnings filter**

- Type: positional
- Market: Equities
- Timeframe: quarterly
- Entry: Quarterly EPS growth at least 20-40% and rising (example 20%, 35%, 60%), sales growth at least 20%, margins improving
- Stop: 5-7% below entry
- Exit: Growth slows (level: number not given)
- Conditions: Exclude one-off profit
- Data needed: Quarterly EPS, sales, margins with publication dates
- Testable: yes
- Claim: A very strong signal
- Clarity: high

**Rule 13.3: Low-volatility breakout with volume**

- Type: positional
- Market: Equities
- Timeframe: daily
- Entry: Passes the two filters and breaks out of a quiet range on high volume
- Stop: 5-7% below entry, set beforehand
- Exit: number not given
- Conditions: Range length and volume multiple: number not given
- Data needed: Daily OHLCV
- Testable: partly
- Claim: Low risk at the exact entry point
- Clarity: medium

**Rule 13.4: Do not reject on high P/E**

- Type: investing
- Market: Equities
- Timeframe: positional
- Entry: Allow a breakout at high P/E (example 35) if growth filters pass
- Stop: 5-7% below entry
- Exit: P/E expansion of 2-3 times is a warning of a late stage (70-105 in the example)
- Conditions: Only with fast growth
- Data needed: P/E history, EPS, price
- Testable: yes
- Claim: P/E expands 2-3 times on average in top performers
- Clarity: medium

**Rule 13.5: Avoid Stage 4 bargains**

- Type: positional
- Market: Equities
- Timeframe: daily
- Entry: Do not buy while price is below a falling 200 DMA, even if it is 50-75% below its high
- Stop: not applicable
- Exit: Exit holdings when price starts breaking below 200 DMA
- Conditions: Wait for a new Stage 2
- Data needed: Daily OHLC
- Testable: yes
- Claim: 90% of retail investors are trapped this way
- Clarity: high

**C. Forecasts to track**

- None.

**D. Comment**

The template can be coded directly and tested on Nifty 500 data that includes delisted shares. The 100% above-low condition is much stricter than the figure I know and will remove many candidates. Returns depend heavily on market phase, so add a market filter test.

### Video 14: Lessons from Financial History and False Expectations in the Markets · Patrick Boyle | Chat With Traders | _6REqWXy6JM
Useful: NO - career and market-history anecdotes; the only statistic is that about 22% of hedge funds use a purely quantitative strategy.

### Video 15: IndusInd Bank shares jump 8% on volume surge, near 52-week high | Business Standard markets (article) | 126112000682_1
Useful: YES

**A. Key points**

1. Article date from the link and text: Friday, 20 November 2026.
2. IndusInd Bank rose over 8% with 182.05 lakh shares traded (Rs 1,786.52 crore). Price in the notes: Rs 999.90. 52-week high: Rs 1,077.85.
3. Nifty Bank made a high of 64,636, up nearly 2.5% that day and over 3% in two days.
4. Q2 FY27: loans up 11% year on year, deposits up 10%, gross bad loans down from 3.25% to 2.73%, net from 0.95% to 0.83%, provision cover 70%.
5. Chart view (Globe Capital): rising channel since May 2025, break above a 10-day range and above the 24 September 2026 gap.
6. Near-term target Rs 1,050-1,100, about 5-10% above Rs 999.90. Stop: number not given.

**B. Rules**

**Rule 15.1: 10-day range breakout through a gap zone**

- Type: swing
- Market: IndusInd Bank; can be tested on all liquid shares
- Timeframe: daily
- Entry: Close above the highest high of the last 10 days and above an earlier down-gap, in a rising channel, with a volume surge
- Stop: number not given. Suggested test: below the 10-day range low
- Exit: IndusInd: Rs 1,050-1,100 (upper channel line)
- Conditions: Volume multiple: number not given; sector index also rising
- Data needed: Daily OHLCV
- Testable: yes
- Claim: Near-term move to the upper channel line
- Clarity: medium

**C. Forecasts to track**

- From 20 Nov 2026: IndusInd Bank Rs 1,050-1,100 in the near term (exact date not given).

**D. Comment**

The range break plus gap recovery is a good general test. Entry after an 8% day means a wide stop, so reward to the first target may be poor. The target upper end is above the 52-week high.

### Video 16: Gold outlook 2027: Can the yellow metal bounce back after a disappointing 2026? | ET Markets (article) | 136725843
Useful: PARTLY

**A. Key points**

1. Scenario sizes for gold in 2027, not daily signals.
2. US 10-year yield 50 bps above market expectation: gold may fall 10%; 50 bps below: may rise 10%.
3. US dollar 2% stronger: gold may fall 3%; a weaker dollar may help.
4. Geopolitical Risk Index up 50 points and staying high: gold may rise 10%.
5. Central-bank demand up 50 tonnes: gold may rise 3%; lower buying has the opposite effect.
6. High inflation with US rates above 5% and a strong dollar: an additional 10% fall.
7. AI-share reversal, market correction or weak economy with lower rates: gold may rise 10-20%.
8. The AI notes turned these into trades. That is a weak reading: by the time yield is 50 bps higher, much of the gold move may already have happened.

**B. Rules**

**Rule 16.1: Gold sensitivity to US 10-year yield**

- Type: macro
- Market: Gold
- Timeframe: 2027
- Entry: Expect about -10% if the yield is 50 bps above expectation and +10% if 50 bps below
- Stop: not applicable
- Exit: not applicable
- Conditions: Compare same-period changes, then test next-month returns separately
- Data needed: US 10Y, expected path, gold
- Testable: yes
- Claim: 50 bps = 10%
- Clarity: medium

**Rule 16.2: Gold sensitivity to the dollar**

- Type: macro
- Market: Gold
- Timeframe: 2027
- Entry: Expect about -3% for a 2% rise in the dollar index
- Stop: not applicable
- Exit: not applicable
- Conditions: Same-period relationship, not proven as a lead signal
- Data needed: DXY, gold
- Testable: yes
- Claim: 2% dollar = 3% gold
- Clarity: high

**Rule 16.3: Gold sensitivity to geopolitical risk**

- Type: macro
- Market: Gold
- Timeframe: 2027
- Entry: Expect about +10% if the GPR index rises 50 points and stays high
- Stop: not applicable
- Exit: not applicable
- Conditions: 'Stays high' period: number not given
- Data needed: GPR index, gold
- Testable: yes
- Claim: 50 points = 10%
- Clarity: medium

**Rule 16.4: Gold sensitivity to central-bank demand**

- Type: macro
- Market: Gold
- Timeframe: quarterly
- Entry: Expect about +3% for 50 tonnes of extra demand
- Stop: not applicable
- Exit: not applicable
- Conditions: Data arrives late and is revised
- Data needed: World Gold Council demand data, gold
- Testable: yes
- Claim: 50 tonnes = 3%
- Clarity: medium

**Rule 16.5: Gold recession/AI-reversal scenario**

- Type: macro
- Market: Gold
- Timeframe: 2027
- Entry: Hold more gold if growth weakens, rates fall and the dollar weakens
- Stop: not applicable
- Exit: +10% to +20%
- Conditions: All three together
- Data needed: Growth data, rates, DXY, gold
- Testable: partly
- Claim: 10-20% rise
- Clarity: low

**C. Forecasts to track**

- 2027: gold -10%, +10% or +10-20%, depending on the scenarios above.

**D. Comment**

Good as a scenario table for gold exposure. The factors overlap (yields and the dollar move together), so the percentages must not simply be added. Do not use them as short or long entries without a lead-time test.

### Video 17: India bonds seen rangebound ahead of inflation data | BusinessLine markets (article) | 71812728
Useful: PARTLY

**A. Key points**

1. 6.94% 2036 government bond yield expected between 7.20% and 7.25% before the November CPI release.
2. CPI poll: 6.30% for November against 6.09% in October.
3. Brent fell 7.5% last week to $84.77, a four-month low. US 10-year yield fell 14 bps to 4.8830%.
4. Indian high-yield debt and domestic shares may attract foreign money if investors leave technology shares.
5. Bond price moves opposite to yield, so buying at 7.25% aims for a fall to 7.20%.

**B. Rules**

**Rule 17.1: 7.20-7.25% yield range trade**

- Type: swing
- Market: India 6.94% 2036 government bond
- Timeframe: days, before the CPI release
- Entry: Buy the bond when yield nears 7.25%
- Stop: number not given. A yield above 7.25% breaks the idea
- Exit: Yield of 7.20%
- Conditions: Close or reduce before CPI, because the range view is only until the data
- Data needed: Bond yield data
- Testable: yes
- Claim: Range expected before CPI
- Clarity: high

**Rule 17.2: India as a hedge to the AI trade**

- Type: macro
- Market: Indian bonds and domestic shares
- Timeframe: months
- Entry: Prefer India when foreign money rotates out of global technology shares
- Stop: number not given
- Exit: number not given
- Conditions: Rotation measure: number not given
- Data needed: FPI flows, Nasdaq/Nifty ratio
- Testable: partly
- Claim: None
- Clarity: low

**C. Forecasts to track**

- November 2026 CPI: 6.30% expected. (The Zerodha article in this packet reports 6.17%.)
- Mid-December 2026: yield between 7.20% and 7.25% until the data.

**D. Comment**

A clear but very small range: 5 bps is hard for a retail trader to capture after costs. The stop is missing. The later CPI result being below the poll is the useful event to study for bond reaction.

### Video 18: India's jewellery exports hit $19.98 billion in April-November: Which segments are driving growth | CNBC-TV18 market (article) | 20054580
Useful: PARTLY

**A. Key points**

1. Gem and jewellery exports April-November 2026: $19.98 billion, up 5.79%.
2. Studded gold $5.65 billion, up 28.40% (Hong Kong +156.56%, US +48.67%, Singapore +55.21%, Qatar +143.30%).
3. Silver jewellery $1.11 billion, up 18.96% (US +53.62%, Thailand +78.31%, Australia +32.07%).
4. Polished lab-grown diamonds $950.89 million, up 26.07%; volume up 35.69% to 143.16 lakh carats. Volume grew faster than value, which means lower average prices.
5. Plain gold $3.30 billion, down 7.04%. Cut and polished diamonds $7.68 billion, down 6.24%.
6. November fell 11.07% after October rose 34.44% because Diwali shipments moved earlier. Read both months together.

**B. Rules**

**Rule 18.1: Jewellery export growth filter**

- Type: investing
- Market: Indian listed jewellery exporters
- Timeframe: monthly data, positional
- Entry: Prefer companies in studded gold (growth above 20%) and silver jewellery (above 15%) when sector data is strong
- Stop: number not given
- Exit: Segment growth falls clearly (level: number not given)
- Conditions: Combine October and November; check quantity because gold price lifts value
- Data needed: GJEPC monthly exports, company segment sales
- Testable: partly
- Claim: None
- Clarity: medium

**Rule 18.2: Avoid weak export segments**

- Type: investing
- Market: Plain gold and natural diamond exporters
- Timeframe: positional
- Entry: Be careful with companies mainly in plain gold (-7.04%) or cut and polished diamonds (-6.24%)
- Stop: not applicable
- Exit: Review when growth turns positive
- Conditions: Company mix must match the segment
- Data needed: GJEPC data, annual reports
- Testable: partly
- Claim: None
- Clarity: medium

**C. Forecasts to track**

- None.

**D. Comment**

The segment split is useful because the headline growth hides big winners and losers. The thresholds (20% and 15%) were added by the AI notes. Export value is not company profit, and high gold prices inflate it.

### Video 19: Vedanta Aluminium shares jump 3%: Anil Agarwal's growth push puts stock in focus; what lies ahead? Check key levels | LiveMint markets (article) | 11797230752368
Useful: YES

**A. Key points**

1. Vedanta Aluminium plans billet capacity of 12.5 lakh tonnes a year at BALCO and launched three special billet types.
2. Q2 FY27: net profit Rs 5,167 crore (more than double), revenue Rs 22,066 crore (up 41%). Aluminium 6.49 lakh tonnes (+5%), value-added 4.32 lakh (+31%), alumina 8.95 lakh (+37%).
3. Analyst 1 (Rajesh Bhosale): support Rs 370, upside Rs 410; below Rs 370 a fall toward Rs 350.
4. Analyst 2 (Sudeep Shah): rising channel since the 26 October low of Rs 334; support Rs 345-350; resistance Rs 415-420.
5. Check: the 38.2% retracement of 537 to 334 is about Rs 411.5, not 415-420, so the two resistance levels do not match exactly.

**B. Rules**

**Rule 19.1: Support hold at Rs 370**

- Type: swing
- Market: Vedanta Aluminium
- Timeframe: daily
- Entry: Buy while price holds above Rs 370
- Stop: Close below Rs 370 (implied)
- Exit: Rs 410
- Conditions: The stop is implied by the bearish level
- Data needed: Daily OHLC
- Testable: yes
- Claim: Upside to Rs 410
- Clarity: high

**Rule 19.2: Break below Rs 370**

- Type: swing
- Market: Vedanta Aluminium
- Timeframe: daily
- Entry: Exit or short below Rs 370
- Stop: number not given
- Exit: Rs 350
- Conditions: The next support Rs 345-350 limits the reward
- Data needed: Daily OHLC
- Testable: yes
- Claim: Fall toward Rs 350
- Clarity: high

**Rule 19.3: Channel breakout above Rs 415-420**

- Type: swing
- Market: Vedanta Aluminium
- Timeframe: daily
- Entry: Buy on a close above Rs 420
- Stop: number not given. Suggested test: back below Rs 415
- Exit: number not given
- Conditions: 'Decisive' is not defined; use a daily close plus volume
- Data needed: Daily OHLCV
- Testable: yes
- Claim: Recovery may continue
- Clarity: medium

**Rule 19.4: Break below Rs 345-350**

- Type: swing
- Market: Vedanta Aluminium
- Timeframe: daily
- Entry: Exit or short on a close below Rs 345
- Stop: number not given
- Exit: number not given (earlier low: Rs 334)
- Conditions: Breaks the channel support
- Data needed: Daily OHLCV
- Testable: yes
- Claim: Weakness may grow
- Clarity: medium

**C. Forecasts to track**

- Mid-December 2026: up to Rs 410 if Rs 370 holds; Rs 350 if it breaks (date not given).

**D. Comment**

Levels are clear enough to track. The AI notes left out the Rs 370/410/350 trade, which is the most complete one. The expansion story has no valuation or time frame, so it is not a trading rule.

### Video 20: Nifty faces resistance at 26,000 yet again; ends the day flat | Zerodha Aftermarket Report (article) | nifty-faces-resistance-at-26000-yet
Useful: YES

**A. Key points**

1. Nifty opened 67 points up at 25,989, failed near 26,000, fell to 25,800 and closed flat at 25,931.50.
2. Fear & Greed index 62 (greed). Breadth was weak: 879 up and 1,531 down. Cash turnover was 11% below its 20-day median.
3. Patanjali Foods rose 6.13% on 5.9 times normal volume after calling a 16 December board meeting on a buyback. It had fallen 15% the day before.
4. Hero MotoCorp fell 4.45% on 3.1 times normal volume after draft rules for mandatory ABS on two-wheelers.
5. November CPI 6.17%, above 6% for the second month; food inflation 9.04%. Trade deficit a record $49.63 billion.
6. Company comment: quarterly CNG vehicle demand doubled from 3 lakh to 6 lakh units.

**B. Rules**

**Rule 20.1: Buyback notice after a crash**

- Type: swing
- Market: NSE shares (Patanjali Foods example)
- Timeframe: daily, days to the board meeting
- Entry: Share falls about 15% in one day, then announces a board meeting for a buyback: buy at the next available price
- Stop: Below the low of the crash day (added by the AI notes)
- Exit: Around the board-meeting date (added by the AI notes)
- Conditions: Example: +6.13% on 5.9x volume; enter only after the notice is public
- Data needed: Exchange announcements, daily OHLCV
- Testable: yes
- Claim: One example only
- Clarity: medium

**Rule 20.2: Draft regulation shock**

- Type: swing
- Market: Affected sector (two-wheelers example)
- Timeframe: daily
- Entry: Avoid or short the most affected share on the day a costly draft rule is published
- Stop: High of the announcement day (added by the AI notes)
- Exit: number not given
- Conditions: Example: -4.45% on 3.1x volume; draft rules can change
- Data needed: Government notices, daily OHLCV
- Testable: partly
- Claim: One example only
- Clarity: medium

**Rule 20.3: CNG vehicle demand shift**

- Type: investing
- Market: Indian car makers with CNG models
- Timeframe: quarters
- Entry: Prefer makers with a strong CNG range when CNG sales grow over 50% a year for several quarters (50% is from the AI notes)
- Stop: number not given
- Exit: CNG growth reverses
- Conditions: Example: 3 lakh to 6 lakh units a quarter
- Data needed: Monthly vehicle sales by fuel
- Testable: partly
- Claim: Demand has doubled
- Clarity: medium

**Rule 20.4: Weak breadth at resistance**

- Type: intraday
- Market: Nifty
- Timeframe: daily
- Entry: Do not buy near 26,000 when the index is flat but decliners are about 1.7 times advancers and turnover is 11% below median
- Stop: not applicable
- Exit: Close above 26,000 cancels the caution
- Conditions: My rule from the article's facts; not a stated trade
- Data needed: Index OHLC, advance/decline, turnover
- Testable: yes
- Claim: None
- Clarity: medium

**C. Forecasts to track**

- 16 December 2026: Patanjali Foods board decision on the buyback.

**D. Comment**

The buyback event is the best idea: dated, public and measurable across many companies. The notes' stops and exits are additions, not from the article. One example is not proof, so collect at least 30 such events.

### Video 21: US stock market this week: Oracle, Micron earnings, retail sales, producer inflation, manufacturing data in focus | LiveMint markets (article) | 11797178728150
Useful: PARTLY

**A. Key points**

1. Events in the week: Oracle and Micron results, US November retail sales, PPI, manufacturing and housing starts.
2. Retail sales above consensus normally strengthen the dollar.
3. Oracle and Micron are treated as signals for AI spending and computing demand.
4. The notes' 1-3 session exit and stop below the pre-release low look like additions by the other AI.

**B. Rules**

**Rule 21.1: Strong US retail sales, long dollar**

- Type: macro
- Market: DXY / USD pairs
- Timeframe: release day to 1-3 sessions
- Entry: Actual retail sales above consensus: buy USD after the release
- Stop: Below the swing low before the release
- Exit: After 1-3 sessions or on a reversal
- Conditions: Minimum surprise: number not given; check revisions and 'control group' data too
- Data needed: Actual and consensus data, intraday DXY
- Testable: yes
- Claim: Strong data supports the dollar
- Clarity: medium

**Rule 21.2: Oracle/Micron results as an AI signal**

- Type: swing
- Market: AI and semiconductor shares
- Timeframe: results week
- Entry: Use results and spending guidance to adjust AI exposure
- Stop: number not given
- Exit: number not given
- Conditions: No threshold given
- Data needed: Earnings, guidance, sector prices
- Testable: partly
- Claim: Important indicators for AI demand
- Clarity: low

**C. Forecasts to track**

- None.

**D. Comment**

The dollar rule can be tested with historical surprise data. The reaction usually starts within seconds, so a later entry may miss it. For a gold trader, test XAUUSD after the same surprise as well.

### Video 22: Dow Jones falls 500 points as cybersecurity worries drag bank stocks; Tech drags Nasdaq | CNBC-TV18 market (article) | 20054511
Useful: PARTLY

**A. Key points**

1. The notes do not cover the title topic (Dow down 500 points); they contain two Indian company items instead.
2. ixigo will buy 56% of Yatra Online for Rs 960 crore and announced a Rs 449 crore open offer.
3. Check: Rs 960 crore for 56% implies about Rs 1,714 crore for the company. Rs 449 crore would be similar if the offer is for 26% (offer size not given).
4. UltraTech approved Rs 13,779 crore of expansion, taking global capacity near 273 million tonnes a year.

**B. Rules**

**Rule 22.1: Open-offer gap in the target**

- Type: swing
- Market: Yatra Online
- Timeframe: until the tender closes
- Entry: Buy the target only if market price is below the open-offer price by more than costs (offer price: number not given)
- Stop: Offer withdrawn or changed
- Exit: Tender in the offer
- Conditions: Allow for partial acceptance. Rewritten from the notes, which wrongly focus on buying the acquirer on dips
- Data needed: Offer document, daily prices
- Testable: yes
- Claim: None
- Clarity: medium

**Rule 22.2: UltraTech capacity growth**

- Type: investing
- Market: UltraTech Cement
- Timeframe: multi-year
- Entry: Review for purchase on dips after the Rs 13,779 crore expansion
- Stop: number not given
- Exit: number not given
- Conditions: Needs cement price, debt and use of capacity
- Data needed: Filings, capacity, debt, demand
- Testable: partly
- Claim: Capacity near 273 million tonnes
- Clarity: low

**C. Forecasts to track**

- None.

**D. Comment**

The target company, not the buyer, normally has the clearer event trade. Expansion news alone is not a reason to buy because new capacity can lower prices. Offer price and dates must be found in the filing.

### Video 23: Gold slips on Fed rate-hike fears; inflation data in focus | BusinessLine markets (article) | 71813094
Useful: YES

**A. Key points**

1. Spot gold $3,706.23 (-0.6%), US futures $3,727.30 (-0.4%).
2. Failure below resistance $3,752 points to support at $3,639, a range of $113.
3. CME FedWatch: 85% chance of a US rate rise in January.
4. Silver $43.19 (-1.3%), platinum $1,294.30 (-0.9%), palladium $902.75 (-1.1%). India WPI 11.92% in November.
5. At the quoted $3,706, a stop just above $3,752 gives only about 1:1.5 to $3,639. An entry nearer $3,752 is needed for a better ratio.

**B. Rules**

**Rule 23.1: Gold resistance failure at $3,752**

- Type: swing
- Market: Spot gold (XAUUSD)
- Timeframe: 1-5 days (time not stated)
- Entry: Sell after price tests $3,752 and fails to close above it
- Stop: number not given. Logical invalidation: close above $3,752
- Exit: $3,639
- Conditions: Rate-rise expectations support the idea (85% for January)
- Data needed: Intraday/daily gold OHLC, FedWatch
- Testable: yes
- Claim: Possible retest of $3,639
- Clarity: medium

**Rule 23.2: Break above $3,752 cancels the short**

- Type: swing
- Market: Spot gold (XAUUSD)
- Timeframe: same
- Entry: No short if price closes above $3,752
- Stop: not applicable
- Exit: not applicable
- Conditions: Implied by the failed-resistance view
- Data needed: Gold OHLC
- Testable: yes
- Claim: None
- Clarity: medium

**C. Forecasts to track**

- Mid-December 2026: spot gold to $3,639 while below $3,752 (date not given).
- January 2027: 85% market probability of a US rate rise.

**D. Comment**

Two exact levels make this easy to score. Entry timing decides the trade: chasing at $3,706 gives a poor ratio. The levels are news-agency technical analysis and have a short life.

### Video 24: Textiles shares hit new high; Indo Count, Welspun Living rally up to 8% | Business Standard markets (article) | 126112000642_1
Useful: YES

**A. Key points**

1. Article date from the link: 20 November 2026. Indo Count, Welspun Living, Pearl Global and Nitin Spinners made all-time highs and rose up to 8% on heavy volume.
2. Sector Q2 FY27 earnings growth 26%.
3. Indo Count EBITDA Rs 259 crore against Rs 123 crore (up about 111%); margin 15.3% against full-year guidance of 13%.
4. Motilal Oswal prefers Gokaldas Exports, Pearl Global, Arvind and Indo Count, using a 15% premium to average P/E.
5. Support: trade deals that remove a 10-12% duty gap in the UK and EU, and disruption in Bangladesh.

**B. Rules**

**Rule 24.1: All-time high with strong results**

- Type: positional
- Market: Indian textile shares; can be tested on all shares
- Timeframe: daily price, quarterly results
- Entry: Share makes an all-time high on a volume surge, sector earnings growth is above 25%, and company margin beats its full-year guidance
- Stop: number not given
- Exit: Momentum slows or margin returns to normal (level: number not given)
- Conditions: Volume multiple: number not given. 25% is the notes' rounding of 26%
- Data needed: Daily OHLCV, quarterly results, guidance
- Testable: partly
- Claim: None
- Clarity: medium

**Rule 24.2: Margin beats full-year guidance**

- Type: investing
- Market: Listed companies with margin guidance
- Timeframe: quarterly
- Entry: Quarterly EBITDA margin is clearly above full-year guidance (Indo Count 15.3% against 13%)
- Stop: number not given
- Exit: Margin falls back to guidance
- Conditions: Check seasonality and one-time items
- Data needed: Results, guidance statements
- Testable: yes
- Claim: None
- Clarity: high

**Rule 24.3: Textile trade-deal theme**

- Type: investing
- Market: Gokaldas Exports, Pearl Global, Arvind, Indo Count
- Timeframe: multi-quarter
- Entry: Prefer exporters that gain from removal of the 10-12% duty gap in the UK/EU
- Stop: number not given
- Exit: Trade benefit ends or Bangladesh recovers
- Conditions: Company must have UK/EU sales
- Data needed: Export mix, tariff dates, orders
- Testable: partly
- Claim: None
- Clarity: medium

**C. Forecasts to track**

- None.

**D. Comment**

Margin beating guidance is a fresh and measurable screen that can be used in any sector. Shares already at record highs and valued at a premium leave less room for error. Bangladesh disruption may be temporary.

### Video 25: Studded gold jewellery leads growth as Indian exports target new markets: GJEPC | CNBC-TV18 market (article) | 20054162
Useful: PARTLY

**A. Key points**

1. FY27 gem and jewellery exports projected up 10%, crossing $30 billion by March, with studded gold demand up 38%.
2. Check with Video 18: April-November was $19.98 billion (+5.79%), and studded gold was +28.40%. The monthly average of about $2.5 billion is just enough to reach about $30 billion.
3. Max Healthcare plans Rs 13,000 crore of expansion by FY32.
4. Macquarie prefers large caps over small caps as company investment improves.

**B. Rules**

**Rule 25.1: Large cap over small cap in an investment upturn**

- Type: macro
- Market: Indian equities
- Timeframe: quarters to years
- Entry: Hold more large caps than small caps while corporate investment is improving
- Stop: number not given
- Exit: Investment cycle peaks (measure: number not given)
- Conditions: Use a capex series such as new project orders; a broker opinion is not a trigger
- Data needed: Nifty 50/100 and Smallcap 250 returns, capex data
- Testable: partly
- Claim: None
- Clarity: medium

**Rule 25.2: Max Healthcare expansion**

- Type: investing
- Market: Max Healthcare
- Timeframe: to FY32
- Entry: Review on dips after the Rs 13,000 crore plan
- Stop: number not given
- Exit: Expansion delay or poor return on new beds
- Conditions: Bed numbers, debt and valuation are not given
- Data needed: Filings, bed capacity, ROCE
- Testable: partly
- Claim: None
- Clarity: low

**Rule 25.3: Jewellery export growth theme**

- Type: investing
- Market: Indian jewellery exporters
- Timeframe: to March 2027
- Entry: Prefer studded-jewellery exporters if growth stays near the 10% projection
- Stop: number not given
- Exit: Growth falls below projection
- Conditions: Current growth of 5.79% is below 10%
- Data needed: GJEPC data
- Testable: partly
- Claim: Studded gold +38%
- Clarity: medium

**C. Forecasts to track**

- March 2027: FY27 exports above $30 billion and 10% growth.
- FY32: Max Healthcare Rs 13,000 crore expansion complete.

**D. Comment**

The large-cap preference goes against the usual view that an investment upturn helps small companies, so it is worth testing. The export target looks less certain when compared with eight-month growth. None of the three has an entry level.

### Video 26: Govt bonds tread water as market awaits CPI data | BusinessLine markets (article) | 71812899
Useful: PARTLY

**A. Key points**

1. 6.94% 2036 bond yield 7.2279% at 10:45 AM; the new 7.21% 2036 bond 7.2014%.
2. November CPI expected at 6.30% against 6.09% in October.
3. Peak repo-rate forecasts raised to 6.50% (Bank of America, Axis Bank, Capital Economics) after a 50 bps RBI rise.
4. US market expects about 45 bps of Fed rises by November 2027. US 10-year 4.90%.
5. Overnight swap rates: 1-year 6.60%, 5-year 6.4750% (+2.75 bps). Brent $85.80 after a low of $84.77.
6. The notes' only rule, on a $500 million Black Box data-centre order, is unrelated to the article title and probably came from another item on the page.

**B. Rules**

**Rule 26.1: Large order announcement**

- Type: swing
- Market: Black Box; can be tested on all NSE companies
- Timeframe: daily
- Entry: Buy after confirmation of a very large order (Black Box: $500 million) on a breakout
- Stop: Below the recent swing low
- Exit: number not given
- Conditions: Compare order value with yearly sales and delivery time; the notes do not give them
- Data needed: Exchange filings, annual sales, daily OHLCV
- Testable: partly
- Claim: None
- Clarity: medium

**C. Forecasts to track**

- November 2026 CPI: 6.30% expected (6.17% reported in Video 20).
- RBI peak rate: 6.50% (date not given).
- By November 2027: about 45 bps of Fed rate rises priced in.

**D. Comment**

Useful mainly as a macro record. CPI came in below the poll (6.17% against 6.30%), so check how yields moved that day. The order rule needs a size filter, such as order value above 25% of yearly sales (my test suggestion).

### Video 27: Gold rebounds from one-week low, Fed rate outlook in spotlight | ET Markets (article) | 136713545
Useful: NO - daily gold news only (spot $3,744.82, Fed up 25 bps, Hong Kong gold clearing); the supplied notes contain no rule or forecast.

### Video 28: Global commodity prices plunge: These are the metals impacted and Emkay's preferred plays | CNBC-TV18 market (article) | 20037342
Useful: YES

**A. Key points**

1. Period: around 18-19 November 2026. Gold fell 3.2% overnight (-13% this year), silver 4.8% (-36%), copper 5.4%.
2. Dollar index at a 19-month high; chance of a December Fed rise over 90%.
3. Brent near $92 after a 20% fall in November; US crude stocks rose 3.38 million barrels.
4. Aluminium at a 52-week low after a 7% fall in November; zinc down 5% overnight; tin at an 8-month low despite low stocks (LME 3,885 tonnes, Shanghai 4,000); platinum down 4.25%; palladium below $1,000.
5. EV sales rose 8% in October, which lowers demand for catalyst metals.
6. Emkay bear case (aluminium $2,600, alumina $360): Vedanta Aluminium fair value Rs 449 at 6 times EV/EBITDA; Hindalco upside 7.2%; NALCO least preferred at Rs 326.
7. Indian steel sells at a 5-6% premium to Chinese imports (HSBC); safeguard duty protects makers, and strong H2 FY27 volume is expected.
8. Axis Capital: aluminium demand growth 1.2% in the first nine months of 2026, against 3% a year in 2023-25; 0.5 million tonne surplus in 2027.
9. Kpler: oil supply may exceed demand by 2.6 million barrels a day in 2027.
10. The notes cite an EIA surplus for Q2 2026, which was already past at that time; the date may be wrong.

**B. Rules**

**Rule 28.1: Aluminium relative preference**

- Type: positional
- Market: Vedanta Aluminium, Hindalco, NALCO
- Timeframe: months
- Entry: Prefer Vedanta Aluminium to NALCO; buy only well below Rs 449 (discount: number not given)
- Stop: number not given
- Exit: Rs 449 (Vedanta Aluminium); NALCO fair value Rs 326
- Conditions: Bear case: aluminium $2,600, alumina $360. The notes' 'buy at fair value' gives no upside and is wrong
- Data needed: Share prices, LME aluminium, alumina
- Testable: yes
- Claim: Upside remains even in the bear case
- Clarity: medium

**Rule 28.2: Protected domestic steel**

- Type: positional
- Market: Indian steel shares
- Timeframe: H2 FY27
- Entry: Prefer Indian steelmakers while safeguard duty is active and the local premium over Chinese imports is 5-6%
- Stop: number not given
- Exit: Duty ends, or premium becomes too high (level: number not given)
- Conditions: A higher premium attracts imports
- Data needed: Steel prices, duty dates, volumes
- Testable: partly
- Claim: Strong H2 FY27 volume
- Clarity: medium

**Rule 28.3: Strong dollar + rate rise: avoid metals**

- Type: macro
- Market: Copper, aluminium, zinc, tin, platinum, palladium
- Timeframe: weeks
- Entry: Do not buy base metals when DXY is at a 19-month high, Fed-rise probability is above 90% and demand is weak
- Stop: not applicable
- Exit: Review when DXY turns down
- Conditions: After a 5% overnight fall, a short entry may be late
- Data needed: DXY, FedWatch, metal prices
- Testable: yes
- Claim: None
- Clarity: medium

**Rule 28.4: EV growth against palladium/platinum**

- Type: macro
- Market: Palladium, platinum
- Timeframe: months to years
- Entry: Avoid long positions while EV sales growth keeps reducing catalyst demand (example 8%)
- Stop: number not given
- Exit: number not given
- Conditions: Supply cuts can reverse prices
- Data needed: EV sales, metal prices
- Testable: partly
- Claim: None
- Clarity: low

**C. Forecasts to track**

- H2 FY27: strong Indian steel volume.
- 2027: aluminium surplus 0.5 million tonnes.
- 2027: oil surplus 2.6 million barrels a day.
- Vedanta Aluminium fair value Rs 449; NALCO Rs 326 (date not given).

**D. Comment**

The aluminium pair view is the cleanest idea because a Vedanta Aluminium/NALCO ratio removes much of the metal-price risk. The article describes a fall that had already happened. Test entry after the conditions appear, not the same day's fall.

### Video 29: SEBI revises REIT exit offer rules; dissenting unitholders to get 5-day tender window, payment within 3 working days | BusinessLine markets (article) | 71773000
Useful: NO - a SEBI rule change on REIT exit offers (5-day tender window, payment within 3 working days); no trading rule or price effect is supplied.

### Video 30: Gold, silver fall up to 1.7% on MCX: Why silver is losing more and what’s next | CNBC-TV18 market (article) | 20054112
Useful: YES

**A. Key points**

1. MCX gold (5 Feb 2027) fell 0.92% to Rs 1.26 lakh per 10 grams; MCX silver (5 Mar 2027) fell 1.74% to Rs 1.50 lakh per kg.
2. Last week silver fell 5.4% and gold about 2%, so silver moved about 2.7 times as much.
3. Dollar index near 105.50, close to a 21-month high after 7 straight weekly gains. The Fed raised by 25 bps and signalled more in 2027.
4. Silver also depends on industrial demand, including AI and data centres.
5. Watch US PPI and retail sales on 15 December, ECB/BoE/BoJ decisions, China data and the yen.
6. Gold returns quoted: -10% in 1 year, 25.7% a year over 3 years, 13.1% a year over 20 years.
7. Portfolio of 70% equity, 15% debt, 15% gold: average 7-year rolling return 15% since 2000, and above 10% in 92% of periods.

**B. Rules**

**Rule 30.1: Strong-dollar filter for bullion longs**

- Type: swing
- Market: MCX gold and silver
- Timeframe: weekly
- Entry: Avoid new longs while DXY is near a 21-month high (about 105.50), has risen several weeks in a row (example 7), and more Fed rises are expected
- Stop: not applicable
- Exit: Review after DXY's first weekly fall (my test definition)
- Conditions: The source gives no entry, exit or stop
- Data needed: DXY weekly, Fed expectations, MCX prices
- Testable: yes
- Claim: None
- Clarity: medium

**Rule 30.2: Silver falls more than gold**

- Type: futures
- Market: MCX silver and gold
- Timeframe: days to weeks
- Entry: In a strong-dollar, weak-industry phase, avoid leveraged silver longs; silver short/gold long is the test version (mine)
- Stop: number not given
- Exit: number not given
- Conditions: Adjust size for silver's larger moves
- Data needed: MCX gold and silver prices
- Testable: yes
- Claim: Last week: silver -5.4%, gold about -2%
- Clarity: medium

**Rule 30.3: 70/15/15 portfolio**

- Type: investing
- Market: Indian equity, debt and gold
- Timeframe: 7 years or more
- Entry: Hold 70% equity, 15% debt, 15% gold
- Stop: not applicable
- Exit: not applicable
- Conditions: Rebalancing period: number not given (test yearly)
- Data needed: Nifty 50 or 500 TRI, debt index, gold in rupees since 2000
- Testable: yes
- Claim: 15% average 7-year rolling return; above 10% in 92% of periods
- Clarity: high

**Rule 30.4: Buy precious metals in parts**

- Type: investing
- Market: Gold and silver
- Timeframe: correction phase
- Entry: Split the purchase into parts during a fall (number and spacing: number not given)
- Stop: number not given
- Exit: number not given
- Conditions: Compare with buying all at once
- Data needed: Daily prices
- Testable: partly
- Claim: Lowers entry-price risk
- Clarity: low

**C. Forecasts to track**

- 15 December 2026: US PPI and retail sales.
- 2027: further Fed tightening indicated.

**D. Comment**

The 70/15/15 claim is exact and can be checked with public index data. Seven straight weekly dollar gains can also mean the move is stretched, so test both continuation and reversal. Rolling periods overlap, so 92% is not as strong as it sounds.

## Top 10 most promising rules

1. **V1 - OI spurt top 5 + low-volume candle**: complete process with fixed scan time, level filter, entry, stop and 3:15 PM exit.
2. **V13 - Stage 2 trend template + accelerating earnings**: exact filters that can be tested on many years of Indian shares.
3. **V12 - Expiry-day iron fly, 10:00 AM-2:30 PM**: fully defined times and strikes; test without the risky 4-lot adjustment first.
4. **V9 - 15-minute range break with VWAP-close stop**: small stop and a clear no-trade filter for failed reversal days.
5. **V2 - 9 EMA/VWAP cross and retest**: simple to code, with a defined first target and trailing exit.
6. **V30 - 70/15/15 equity, debt and gold**: precise long-term claim that can be checked with public data.
7. **V20 - Buyback notice after a crash**: public, dated event that can be studied across many companies.
8. **V24 - Margin beats full-year guidance**: measurable results-season screen that works for any sector.
9. **V15 - 10-day range breakout through an old gap**: generalises easily to all liquid shares; only the stop must be added.
10. **V23 - Gold failure at $3,752 toward $3,639**: exact levels that are quick to score, if entry is close to resistance.

## CSV

```csv
packet,video_id,title,rule,type,market,timeframe,entry,stop,exit,conditions,data_needed,testable,claim,clarity
Packet_2026-12-15_02,LsegAufpGq4,How to Use OI Spurts Strategy for Intraday Trading 📊 | Kushal Varshney,OI spurt top-5 selection,intraday,NSE F&O stocks,"9:25 AM scan, 5m chart",At or after 9:25 AM list the top 5 stocks by % change in OI; keep only those above PDH (long) or below PDL (short),Set by the entry setup,Set by the entry setup,Skip indices and stocks between PDL and PDH; minimum OI change: number not given; last entry time: number not given,"Time-stamped OI snapshots, previous day high/low, 5m OHLCV",yes,Momentum is likely in stocks with early OI change,high
Packet_2026-12-15_02,LsegAufpGq4,How to Use OI Spurts Strategy for Intraday Trading 📊 | Kushal Varshney,Low-volume candle breakout,intraday,NSE F&O stocks,5m,"After the first 3 candles, the candle with the lowest volume of the day so far forms above PDH: buy above its high (short mirror below PDL)","Low of that candle, plus about 0.1% buffer","Part at 1:2, then stop to cost and exit the rest at 3:15 PM",Stock must be in the top-5 OI list,"5m OHLCV, PDH/PDL, OI snapshots",yes,More than 1:6 in United Spirits,high
Packet_2026-12-15_02,LsegAufpGq4,How to Use OI Spurts Strategy for Intraday Trading 📊 | Kushal Varshney,Green candle + red inside candle (Vande Bharat),intraday,NSE F&O stocks,5m,"Above PDH, a green candle is followed by a red candle fully inside it: buy above the green candle's high","Low of the red candle, plus about 0.1% buffer","Part at 1:2, then stop to cost and exit the rest at 3:15 PM",Stock in the top-5 OI list; short mirror is implied,"5m OHLC, PDH/PDL, OI snapshots",yes,More than 1:8 in Radico,high
Packet_2026-12-15_02,MJ9ul6CdycY,The 5-Minute 9 EMA + VWAP Strategy That Catches Big Crypto Moves,9 EMA/VWAP cross and retest (long),intraday,Crypto,5m,9 EMA is above VWAP after a cross; one pullback candle; next candle closes above the pullback candle's high: buy at the close,"Below the trigger candle's low, or just below VWAP if near; buffer: number not given",Part at 1:1.5 (or 1:2); exit the rest on a 5m close below 9 EMA,No trailing before about 1:1 to 1:1.5,"5m OHLCV, 9 EMA, VWAP (hlc3)",yes,Small stops with large targets; no win rate,high
Packet_2026-12-15_02,MJ9ul6CdycY,The 5-Minute 9 EMA + VWAP Strategy That Catches Big Crypto Moves,9 EMA/VWAP cross and retest (short),intraday,Crypto,5m,9 EMA is below VWAP after a cross; one pullback candle up; next candle closes below the pullback candle's low: sell at the close,"Above the trigger candle's high, or just above VWAP if near",Part at 1:1.5; exit the rest on a 5m close above 9 EMA,Same trailing rule,"5m OHLCV, 9 EMA, VWAP (hlc3)",yes,One example gave 1:3,high
Packet_2026-12-15_02,MJ9ul6CdycY,The 5-Minute 9 EMA + VWAP Strategy That Catches Big Crypto Moves,Re-entry at VWAP,intraday,Crypto,5m,"After an exit, price returns to VWAP and turns again in the original direction: enter at the trigger candle's close",Trigger candle's low/high or just beyond VWAP,Same as the main rule,9 EMA and VWAP order must be unchanged; maximum re-entries: number not given,"5m OHLCV, 9 EMA, VWAP",yes,None,medium
Packet_2026-12-15_02,N4r4OVvFjfE,First Trade 9th December 2026: Zee Business Live | Share Market Live Updates | Stock Market News,First-touch range trade,intraday,Nifty and Bank Nifty,"intraday, 9 December 2026","If support is reached first, buy: Nifty 25,800-25,900, Bank Nifty 63,700-63,925. If resistance is reached first, sell/book: Nifty about 26,000-26,150, Bank Nifty 64,375-64,700",number not given,Opposite zone (implied),Wait for the opening move; mixed signals after weekly expiry,Intraday OHLC,yes,None,high
Packet_2026-12-15_02,N4r4OVvFjfE,First Trade 9th December 2026: Zee Business Live | Share Market Live Updates | Stock Market News,Open = low with close near high: next-day buy,swing,NSE stocks (Jindal Steel example),daily,"After a day when open equals low and the close is near the high, buy the next day",number not given (transcript ends),number not given (transcript ends),'Near the high' limit: number not given,Daily OHLC,partly,None,medium
Packet_2026-12-15_02,N4r4OVvFjfE,First Trade 9th December 2026: Zee Business Live | Share Market Live Updates | Stock Market News,Pidilite momentum call,swing,Pidilite,"short term, from 9 December 2026","Buy near the 1,570-1,571 spot close","1,555 (heard as 155; transcript may be wrong)","1,595 (heard as 195), then 1,610 above 1,600",Some general market support is needed,Daily/intraday OHLC,yes,None,medium
Packet_2026-12-15_02,N4r4OVvFjfE,First Trade 9th December 2026: Zee Business Live | Share Market Live Updates | Stock Market News,Fed dot-plot guide,macro,US and global equities,Fed meeting days,Up to 2 hikes shown for next year: positive. 3 hikes: negative. 1 hike: pause,not applicable,not applicable,Neutral rate raised by 15 bps to 3.35% is negative,"Fed projections, index returns",partly,None,medium
Packet_2026-12-15_02,Nnc4H1uR5Ag,Sushil Kedia Stocks Picks | बाजार में गिरावट कहां करें निवेश? | Big Market Voice | Anuj Singhal,Do not short a strong sector in a correction,swing,Indian IT shares,2-7 days to spot the signal,Do not open shorts when a strong uptrend starts a 10-12% correction,not applicable,Take profit on longs when the corrective signal appears (signal: not stated),Re-enter after the correction,Daily OHLC,partly,"TCS above 7,000 in 2-2.5 years",low
Packet_2026-12-15_02,Nnc4H1uR5Ag,Sushil Kedia Stocks Picks | बाजार में गिरावट कहां करें निवेश? | Big Market Voice | Anuj Singhal,Wait for a pullback in capital-market shares,positional,"Motilal Oswal, Angel One, CDSL, BSE, MCX",weeks to months,No fresh buying after a near-100% rise; re-enter after a mild correction (size: number not given),number not given,"One target given: 5,500 (share name cut)",Existing holders can stay,Daily OHLC,partly,None,low
Packet_2026-12-15_02,Nnc4H1uR5Ag,Sushil Kedia Stocks Picks | बाजार में गिरावट कहां करें निवेश? | Big Market Voice | Anuj Singhal,Nifty three-stage path,positional,Nifty,until the Union Budget,"Reduce near 26,600-26,650; look to buy near 25,300",number not given,"28,500-29,000",Stage 2 must happen before stage 3,Daily OHLC,yes,"'Possible', not certain",medium
Packet_2026-12-15_02,PtDzY3-7ieE,Applied Portfolio Management - Class 1 - Risk & Return,Beta-matched futures hedge,futures,US equities and index futures,holding period of the stock,"Short index futures worth stock value x beta (example: $100,000 x 0.5 = $50,000)",not applicable,Close the hedge with the stock; rebalance period: number not given,"Recalculate beta with 1 year of data if the business changed, otherwise 5 years",Stock and index prices,yes,None,high
Packet_2026-12-15_02,PtDzY3-7ieE,Applied Portfolio Management - Class 1 - Risk & Return,18-20 share diversification,investing,Equities,portfolio,Hold about 18-20 shares from different businesses,not applicable,not applicable,Benefit falls if the shares are highly correlated,Return history of many shares,yes,Most company-specific risk is gone at about 20 shares,high
Packet_2026-12-15_02,PtDzY3-7ieE,Applied Portfolio Management - Class 1 - Risk & Return,Fat-tail stress test,other,Any equity index,risk planning,"Size positions for moves beyond 3 standard deviations, not the normal-curve estimate",not applicable,not applicable,Example: a 5.12% one-day move,Daily index returns,yes,"Normal curve says once in about 67,000 years",high
Packet_2026-12-15_02,QQsMUZfDVUA,HIGH DIVIDEND yield stocks are DANGEROUS,High-yield trap filter,investing,Dividend shares,yearly review,Do not buy for yield alone if the yield rose because price fell and profit is expected to fall,not applicable,Review or sell if the dividend is cut,Payout-ratio or cash-flow limit: number not given,"Dividend history, EPS forecasts, price",partly,High-yield shares are dangerous,medium
Packet_2026-12-15_02,Qp6S0Onz_iw,The Godfather Of Trading: My Final Warning To The Next Generation!,Extreme open interest as a top warning,futures,Futures markets,weekly/daily,"When total open interest is very high versus its own history, stop adding longs and prepare for a reversal",number not given,number not given,'Very high' level: number not given; a technical trigger is also needed,Open interest and price history,partly,Almost always close to an important high,medium
Packet_2026-12-15_02,Qp6S0Onz_iw,The Godfather Of Trading: My Final Warning To The Next Generation!,Multi-condition COT setup,futures,Futures markets,"weekly setup, daily entry","At least 3 of 5 conditions agree: valuation, COT, seasonality, cycles, accumulation; then enter on a technical trigger",number not given,number not given,"COT is as of Tuesday and published later, so test with the publication delay","COT reports, seasonality, price",partly,"COT is suggestive, not a signal alone",low
Packet_2026-12-15_02,Qp6S0Onz_iw,The Godfather Of Trading: My Final Warning To The Next Generation!,Small range to large range,swing,Futures/any liquid market,daily,"After unusually small daily ranges, prepare for a large range and trade its direction",number not given,number not given,Small-range definition: number not given; direction needs another rule,Daily OHLC,partly,A natural repeating cycle,medium
Packet_2026-12-15_02,Qp6S0Onz_iw,The Godfather Of Trading: My Final Warning To The Next Generation!,Close-position cycle,swing,Futures/any liquid market,daily,Measure (close - low) / (high - low) over time; look for a turn after several closes near one end,number not given,number not given,Number of days and limit: number not given,Daily OHLC,partly,Closes cycle between the low and the high of the range,medium
Packet_2026-12-15_02,Qp6S0Onz_iw,The Godfather Of Trading: My Final Warning To The Next Generation!,4% risk per trade,other,Futures,per trade,Size so that the stop-loss equals 4% of the account,Trade stop,not applicable,He does not reduce size in a losing period,Trade results,yes,Best balance of growth and losses people can bear,high
Packet_2026-12-15_02,RsS9Lcxg9xE,The Ultimate Intraday Blueprint: PDHL + VWAP + CPR Strategy,OR15 break with VWAP stop (short),intraday,Nifty/index (index not named),15m range,"After 9:30, price breaks OR15 low and is below VWAP: sell",Candle close above VWAP (candle size: number not given); wider choice is OR15 high,"Next marked level below (PDL, CPR or weekly level); may hold all day while below VWAP",Best when the opening trap agrees with the direction,"Intraday OHLCV, VWAP, OR15",yes,The stop was not hit all day on a clean reversal,high
Packet_2026-12-15_02,RsS9Lcxg9xE,The Ultimate Intraday Blueprint: PDHL + VWAP + CPR Strategy,OR15 break with VWAP stop (long),intraday,Nifty/index (index not named),15m range,"After 9:30, price breaks OR15 high and is above VWAP: buy",Candle close below VWAP,"Next marked level above (PDH, CPR or weekly level)",Prefer open above CPR,"Intraday OHLCV, VWAP, OR15, CPR",yes,None,high
Packet_2026-12-15_02,RsS9Lcxg9xE,The Ultimate Intraday Blueprint: PDHL + VWAP + CPR Strategy,Failed reversal filter,intraday,Nifty/index (index not named),session,"Open above CPR and PDH, but OR15 high does not break: take no long trade. Mirror for the downside",not applicable,not applicable,Applies until OR15 breaks,"Daily and intraday OHLC, CPR",yes,'100% failed reversal' in his example,high
Packet_2026-12-15_02,RsS9Lcxg9xE,The Ultimate Intraday Blueprint: PDHL + VWAP + CPR Strategy,Inside bar after a failed short,intraday,Nifty/index (index not named),number not given,"Short idea fails, price moves above VWAP, an inside bar forms: buy above the mother bar's high",Below the latest swing low,number not given,Needs the VWAP recovery first,"Intraday OHLCV, VWAP",yes,None,medium
Packet_2026-12-15_02,TgPeXXWKFc4,What Are The Key Stocks & Sectors In Focus Today? | Market Cues With Pankaj Pandey Of ICICI Sec,CDMO growth theme,investing,Indian pharma CDMO shares,multi-year,"Select companies with peptide, oligonucleotide or ADC exposure where market growth is 24-28% a year",number not given,number not given,"Margin example: gross 70%, EBITDA 35% (Encube)","Segment revenue, margins, valuation",partly,24-28% growth a year,medium
Packet_2026-12-15_02,TgPeXXWKFc4,What Are The Key Stocks & Sectors In Focus Today? | Market Cues With Pankaj Pandey Of ICICI Sec,Holding-company route to Eternal,investing,Info Edge / Eternal,positional,Buy Info Edge instead of Eternal when Info Edge's discount to its stake value is wide (level: number not given),number not given,number not given,Stake of about 12%; value the core business separately,"Market caps, stake size",yes,None,medium
Packet_2026-12-15_02,TgPeXXWKFc4,What Are The Key Stocks & Sectors In Focus Today? | Market Cues With Pankaj Pandey Of ICICI Sec,Hotel valuation gap,investing,ITC Hotels (heard as ITC) / Indian Hotels,positional,Prefer ITC's hotel business while it is 30-35% cheaper than Indian Hotels,number not given,Gap narrows (level: number not given),Growth and margin should be similar,EV/EBITDA or P/E of both companies,yes,30-35% discount now,medium
Packet_2026-12-15_02,TgPeXXWKFc4,What Are The Key Stocks & Sectors In Focus Today? | Market Cues With Pankaj Pandey Of ICICI Sec,Value-added dairy over liquid milk,investing,Indian dairy shares,multi-year,Prefer companies selling cheese/paneer over low-margin milk,number not given,number not given,Higher margin and growth than the market,Segment sales and margins,partly,Market of about Rs 1 lakh crore,low
Packet_2026-12-15_02,UWLc2W7AcG0,Nifty Intraday Expiry Option Selling Strategy | Hedged Trade Setup with Smart Adjustments,Expiry-day iron fly,options,Nifty weekly options,"expiry day, 10:00 AM-2:30 PM",At 10:00 AM sell 1 ATM call + 1 ATM put; buy 1 call and 1 put 200 points OTM,Total loss of 1% (base not stated; probably deployed capital),"2:30 PM, whatever the result",No other filter given,"1m option prices, costs, margin",yes,About 1-1.2% on the example days,high
Packet_2026-12-15_02,UWLc2W7AcG0,Nifty Intraday Expiry Option Selling Strategy | Hedged Trade Setup with Smart Adjustments,1 PM hedge tightening,options,Nifty weekly options,"expiry day, 1:00 PM","If sideways to 1:00 PM, close both hedges and buy new ones 100 points from ATM",Same 1% total stop,2:30 PM,Sideways definition: number not given. Test: neither break-even touched,1m option prices,yes,None,medium
Packet_2026-12-15_02,UWLc2W7AcG0,Nifty Intraday Expiry Option Selling Strategy | Hedged Trade Setup with Smart Adjustments,Break-even adjustment with 4 extra lots,options,Nifty weekly options,"expiry day, after a break-even is touched","Sell 4 lots on the untested side, 200 points OTM from current price",Exit the 4 lots if the market reverses (points: number not given); total stop 1%,2:30 PM,The 4 extra lots have no matching hedge,"1m option prices, margin",yes,'No worry' if the fall continues,medium
Packet_2026-12-15_02,ZULYyZxY_Ew,कैसे काम करते है Top 1% ट्रेडर्स | Mark Minervini: Trade Like a Stock Market Wizard (Hindi Summary),Stage 2 trend template,positional,Equities,daily,All true: price > 150 DMA and 200 DMA; 50 DMA > 150 DMA > 200 DMA; 200 DMA rising for at least 1 month (prefer 4-5); price within 25% of 52-week high; price at least 100% above 52-week low (test 30% too),5-7% below entry,"Trend moves to Stage 3/4, or stop",This is a filter; entry still needs a breakout,"Daily OHLC, 52-week high/low",yes,Only 5-10% of shares pass,high
Packet_2026-12-15_02,ZULYyZxY_Ew,कैसे काम करते है Top 1% ट्रेडर्स | Mark Minervini: Trade Like a Stock Market Wizard (Hindi Summary),Accelerating earnings filter,positional,Equities,quarterly,"Quarterly EPS growth at least 20-40% and rising (example 20%, 35%, 60%), sales growth at least 20%, margins improving",5-7% below entry,Growth slows (level: number not given),Exclude one-off profit,"Quarterly EPS, sales, margins with publication dates",yes,A very strong signal,high
Packet_2026-12-15_02,ZULYyZxY_Ew,कैसे काम करते है Top 1% ट्रेडर्स | Mark Minervini: Trade Like a Stock Market Wizard (Hindi Summary),Low-volatility breakout with volume,positional,Equities,daily,Passes the two filters and breaks out of a quiet range on high volume,"5-7% below entry, set beforehand",number not given,Range length and volume multiple: number not given,Daily OHLCV,partly,Low risk at the exact entry point,medium
Packet_2026-12-15_02,ZULYyZxY_Ew,कैसे काम करते है Top 1% ट्रेडर्स | Mark Minervini: Trade Like a Stock Market Wizard (Hindi Summary),Do not reject on high P/E,investing,Equities,positional,Allow a breakout at high P/E (example 35) if growth filters pass,5-7% below entry,P/E expansion of 2-3 times is a warning of a late stage (70-105 in the example),Only with fast growth,"P/E history, EPS, price",yes,P/E expands 2-3 times on average in top performers,medium
Packet_2026-12-15_02,ZULYyZxY_Ew,कैसे काम करते है Top 1% ट्रेडर्स | Mark Minervini: Trade Like a Stock Market Wizard (Hindi Summary),Avoid Stage 4 bargains,positional,Equities,daily,"Do not buy while price is below a falling 200 DMA, even if it is 50-75% below its high",not applicable,Exit holdings when price starts breaking below 200 DMA,Wait for a new Stage 2,Daily OHLC,yes,90% of retail investors are trapped this way,high
Packet_2026-12-15_02,126112000682_1,"IndusInd Bank shares jump 8% on volume surge, near 52-week high",10-day range breakout through a gap zone,swing,IndusInd Bank; can be tested on all liquid shares,daily,"Close above the highest high of the last 10 days and above an earlier down-gap, in a rising channel, with a volume surge",number not given. Suggested test: below the 10-day range low,"IndusInd: Rs 1,050-1,100 (upper channel line)",Volume multiple: number not given; sector index also rising,Daily OHLCV,yes,Near-term move to the upper channel line,medium
Packet_2026-12-15_02,136725843,Gold outlook 2027: Can the yellow metal bounce back after a disappointing 2026?,Gold sensitivity to US 10-year yield,macro,Gold,2027,Expect about -10% if the yield is 50 bps above expectation and +10% if 50 bps below,not applicable,not applicable,"Compare same-period changes, then test next-month returns separately","US 10Y, expected path, gold",yes,50 bps = 10%,medium
Packet_2026-12-15_02,136725843,Gold outlook 2027: Can the yellow metal bounce back after a disappointing 2026?,Gold sensitivity to the dollar,macro,Gold,2027,Expect about -3% for a 2% rise in the dollar index,not applicable,not applicable,"Same-period relationship, not proven as a lead signal","DXY, gold",yes,2% dollar = 3% gold,high
Packet_2026-12-15_02,136725843,Gold outlook 2027: Can the yellow metal bounce back after a disappointing 2026?,Gold sensitivity to geopolitical risk,macro,Gold,2027,Expect about +10% if the GPR index rises 50 points and stays high,not applicable,not applicable,'Stays high' period: number not given,"GPR index, gold",yes,50 points = 10%,medium
Packet_2026-12-15_02,136725843,Gold outlook 2027: Can the yellow metal bounce back after a disappointing 2026?,Gold sensitivity to central-bank demand,macro,Gold,quarterly,Expect about +3% for 50 tonnes of extra demand,not applicable,not applicable,Data arrives late and is revised,"World Gold Council demand data, gold",yes,50 tonnes = 3%,medium
Packet_2026-12-15_02,136725843,Gold outlook 2027: Can the yellow metal bounce back after a disappointing 2026?,Gold recession/AI-reversal scenario,macro,Gold,2027,"Hold more gold if growth weakens, rates fall and the dollar weakens",not applicable,+10% to +20%,All three together,"Growth data, rates, DXY, gold",partly,10-20% rise,low
Packet_2026-12-15_02,71812728,India bonds seen rangebound ahead of inflation data,7.20-7.25% yield range trade,swing,India 6.94% 2036 government bond,"days, before the CPI release",Buy the bond when yield nears 7.25%,number not given. A yield above 7.25% breaks the idea,Yield of 7.20%,"Close or reduce before CPI, because the range view is only until the data",Bond yield data,yes,Range expected before CPI,high
Packet_2026-12-15_02,71812728,India bonds seen rangebound ahead of inflation data,India as a hedge to the AI trade,macro,Indian bonds and domestic shares,months,Prefer India when foreign money rotates out of global technology shares,number not given,number not given,Rotation measure: number not given,"FPI flows, Nasdaq/Nifty ratio",partly,None,low
Packet_2026-12-15_02,20054580,India's jewellery exports hit $19.98 billion in April-November: Which segments are driving growth,Jewellery export growth filter,investing,Indian listed jewellery exporters,"monthly data, positional",Prefer companies in studded gold (growth above 20%) and silver jewellery (above 15%) when sector data is strong,number not given,Segment growth falls clearly (level: number not given),Combine October and November; check quantity because gold price lifts value,"GJEPC monthly exports, company segment sales",partly,None,medium
Packet_2026-12-15_02,20054580,India's jewellery exports hit $19.98 billion in April-November: Which segments are driving growth,Avoid weak export segments,investing,Plain gold and natural diamond exporters,positional,Be careful with companies mainly in plain gold (-7.04%) or cut and polished diamonds (-6.24%),not applicable,Review when growth turns positive,Company mix must match the segment,"GJEPC data, annual reports",partly,None,medium
Packet_2026-12-15_02,11797230752368,Vedanta Aluminium shares jump 3%: Anil Agarwal's growth push puts stock in focus; what lies ahead? Check key levels,Support hold at Rs 370,swing,Vedanta Aluminium,daily,Buy while price holds above Rs 370,Close below Rs 370 (implied),Rs 410,The stop is implied by the bearish level,Daily OHLC,yes,Upside to Rs 410,high
Packet_2026-12-15_02,11797230752368,Vedanta Aluminium shares jump 3%: Anil Agarwal's growth push puts stock in focus; what lies ahead? Check key levels,Break below Rs 370,swing,Vedanta Aluminium,daily,Exit or short below Rs 370,number not given,Rs 350,The next support Rs 345-350 limits the reward,Daily OHLC,yes,Fall toward Rs 350,high
Packet_2026-12-15_02,11797230752368,Vedanta Aluminium shares jump 3%: Anil Agarwal's growth push puts stock in focus; what lies ahead? Check key levels,Channel breakout above Rs 415-420,swing,Vedanta Aluminium,daily,Buy on a close above Rs 420,number not given. Suggested test: back below Rs 415,number not given,'Decisive' is not defined; use a daily close plus volume,Daily OHLCV,yes,Recovery may continue,medium
Packet_2026-12-15_02,11797230752368,Vedanta Aluminium shares jump 3%: Anil Agarwal's growth push puts stock in focus; what lies ahead? Check key levels,Break below Rs 345-350,swing,Vedanta Aluminium,daily,Exit or short on a close below Rs 345,number not given,number not given (earlier low: Rs 334),Breaks the channel support,Daily OHLCV,yes,Weakness may grow,medium
Packet_2026-12-15_02,nifty-faces-resistance-at-26000-yet,"Nifty faces resistance at 26,000 yet again; ends the day flat",Buyback notice after a crash,swing,NSE shares (Patanjali Foods example),"daily, days to the board meeting","Share falls about 15% in one day, then announces a board meeting for a buyback: buy at the next available price",Below the low of the crash day (added by the AI notes),Around the board-meeting date (added by the AI notes),Example: +6.13% on 5.9x volume; enter only after the notice is public,"Exchange announcements, daily OHLCV",yes,One example only,medium
Packet_2026-12-15_02,nifty-faces-resistance-at-26000-yet,"Nifty faces resistance at 26,000 yet again; ends the day flat",Draft regulation shock,swing,Affected sector (two-wheelers example),daily,Avoid or short the most affected share on the day a costly draft rule is published,High of the announcement day (added by the AI notes),number not given,Example: -4.45% on 3.1x volume; draft rules can change,"Government notices, daily OHLCV",partly,One example only,medium
Packet_2026-12-15_02,nifty-faces-resistance-at-26000-yet,"Nifty faces resistance at 26,000 yet again; ends the day flat",CNG vehicle demand shift,investing,Indian car makers with CNG models,quarters,Prefer makers with a strong CNG range when CNG sales grow over 50% a year for several quarters (50% is from the AI notes),number not given,CNG growth reverses,Example: 3 lakh to 6 lakh units a quarter,Monthly vehicle sales by fuel,partly,Demand has doubled,medium
Packet_2026-12-15_02,nifty-faces-resistance-at-26000-yet,"Nifty faces resistance at 26,000 yet again; ends the day flat",Weak breadth at resistance,intraday,Nifty,daily,"Do not buy near 26,000 when the index is flat but decliners are about 1.7 times advancers and turnover is 11% below median",not applicable,"Close above 26,000 cancels the caution",My rule from the article's facts; not a stated trade,"Index OHLC, advance/decline, turnover",yes,None,medium
Packet_2026-12-15_02,11797178728150,"US stock market this week: Oracle, Micron earnings, retail sales, producer inflation, manufacturing data in focus","Strong US retail sales, long dollar",macro,DXY / USD pairs,release day to 1-3 sessions,Actual retail sales above consensus: buy USD after the release,Below the swing low before the release,After 1-3 sessions or on a reversal,Minimum surprise: number not given; check revisions and 'control group' data too,"Actual and consensus data, intraday DXY",yes,Strong data supports the dollar,medium
Packet_2026-12-15_02,11797178728150,"US stock market this week: Oracle, Micron earnings, retail sales, producer inflation, manufacturing data in focus",Oracle/Micron results as an AI signal,swing,AI and semiconductor shares,results week,Use results and spending guidance to adjust AI exposure,number not given,number not given,No threshold given,"Earnings, guidance, sector prices",partly,Important indicators for AI demand,low
Packet_2026-12-15_02,20054511,Dow Jones falls 500 points as cybersecurity worries drag bank stocks; Tech drags Nasdaq,Open-offer gap in the target,swing,Yatra Online,until the tender closes,Buy the target only if market price is below the open-offer price by more than costs (offer price: number not given),Offer withdrawn or changed,Tender in the offer,"Allow for partial acceptance. Rewritten from the notes, which wrongly focus on buying the acquirer on dips","Offer document, daily prices",yes,None,medium
Packet_2026-12-15_02,20054511,Dow Jones falls 500 points as cybersecurity worries drag bank stocks; Tech drags Nasdaq,UltraTech capacity growth,investing,UltraTech Cement,multi-year,"Review for purchase on dips after the Rs 13,779 crore expansion",number not given,number not given,"Needs cement price, debt and use of capacity","Filings, capacity, debt, demand",partly,Capacity near 273 million tonnes,low
Packet_2026-12-15_02,71813094,Gold slips on Fed rate-hike fears; inflation data in focus,"Gold resistance failure at $3,752",swing,Spot gold (XAUUSD),1-5 days (time not stated),"Sell after price tests $3,752 and fails to close above it","number not given. Logical invalidation: close above $3,752","$3,639",Rate-rise expectations support the idea (85% for January),"Intraday/daily gold OHLC, FedWatch",yes,"Possible retest of $3,639",medium
Packet_2026-12-15_02,71813094,Gold slips on Fed rate-hike fears; inflation data in focus,"Break above $3,752 cancels the short",swing,Spot gold (XAUUSD),same,"No short if price closes above $3,752",not applicable,not applicable,Implied by the failed-resistance view,Gold OHLC,yes,None,medium
Packet_2026-12-15_02,126112000642_1,"Textiles shares hit new high; Indo Count, Welspun Living rally up to 8%",All-time high with strong results,positional,Indian textile shares; can be tested on all shares,"daily price, quarterly results","Share makes an all-time high on a volume surge, sector earnings growth is above 25%, and company margin beats its full-year guidance",number not given,Momentum slows or margin returns to normal (level: number not given),Volume multiple: number not given. 25% is the notes' rounding of 26%,"Daily OHLCV, quarterly results, guidance",partly,None,medium
Packet_2026-12-15_02,126112000642_1,"Textiles shares hit new high; Indo Count, Welspun Living rally up to 8%",Margin beats full-year guidance,investing,Listed companies with margin guidance,quarterly,Quarterly EBITDA margin is clearly above full-year guidance (Indo Count 15.3% against 13%),number not given,Margin falls back to guidance,Check seasonality and one-time items,"Results, guidance statements",yes,None,high
Packet_2026-12-15_02,126112000642_1,"Textiles shares hit new high; Indo Count, Welspun Living rally up to 8%",Textile trade-deal theme,investing,"Gokaldas Exports, Pearl Global, Arvind, Indo Count",multi-quarter,Prefer exporters that gain from removal of the 10-12% duty gap in the UK/EU,number not given,Trade benefit ends or Bangladesh recovers,Company must have UK/EU sales,"Export mix, tariff dates, orders",partly,None,medium
Packet_2026-12-15_02,20054162,Studded gold jewellery leads growth as Indian exports target new markets: GJEPC,Large cap over small cap in an investment upturn,macro,Indian equities,quarters to years,Hold more large caps than small caps while corporate investment is improving,number not given,Investment cycle peaks (measure: number not given),Use a capex series such as new project orders; a broker opinion is not a trigger,"Nifty 50/100 and Smallcap 250 returns, capex data",partly,None,medium
Packet_2026-12-15_02,20054162,Studded gold jewellery leads growth as Indian exports target new markets: GJEPC,Max Healthcare expansion,investing,Max Healthcare,to FY32,"Review on dips after the Rs 13,000 crore plan",number not given,Expansion delay or poor return on new beds,"Bed numbers, debt and valuation are not given","Filings, bed capacity, ROCE",partly,None,low
Packet_2026-12-15_02,20054162,Studded gold jewellery leads growth as Indian exports target new markets: GJEPC,Jewellery export growth theme,investing,Indian jewellery exporters,to March 2027,Prefer studded-jewellery exporters if growth stays near the 10% projection,number not given,Growth falls below projection,Current growth of 5.79% is below 10%,GJEPC data,partly,Studded gold +38%,medium
Packet_2026-12-15_02,71812899,Govt bonds tread water as market awaits CPI data,Large order announcement,swing,Black Box; can be tested on all NSE companies,daily,Buy after confirmation of a very large order (Black Box: $500 million) on a breakout,Below the recent swing low,number not given,Compare order value with yearly sales and delivery time; the notes do not give them,"Exchange filings, annual sales, daily OHLCV",partly,None,medium
Packet_2026-12-15_02,20037342,Global commodity prices plunge: These are the metals impacted and Emkay's preferred plays,Aluminium relative preference,positional,"Vedanta Aluminium, Hindalco, NALCO",months,Prefer Vedanta Aluminium to NALCO; buy only well below Rs 449 (discount: number not given),number not given,Rs 449 (Vedanta Aluminium); NALCO fair value Rs 326,"Bear case: aluminium $2,600, alumina $360. The notes' 'buy at fair value' gives no upside and is wrong","Share prices, LME aluminium, alumina",yes,Upside remains even in the bear case,medium
Packet_2026-12-15_02,20037342,Global commodity prices plunge: These are the metals impacted and Emkay's preferred plays,Protected domestic steel,positional,Indian steel shares,H2 FY27,Prefer Indian steelmakers while safeguard duty is active and the local premium over Chinese imports is 5-6%,number not given,"Duty ends, or premium becomes too high (level: number not given)",A higher premium attracts imports,"Steel prices, duty dates, volumes",partly,Strong H2 FY27 volume,medium
Packet_2026-12-15_02,20037342,Global commodity prices plunge: These are the metals impacted and Emkay's preferred plays,Strong dollar + rate rise: avoid metals,macro,"Copper, aluminium, zinc, tin, platinum, palladium",weeks,"Do not buy base metals when DXY is at a 19-month high, Fed-rise probability is above 90% and demand is weak",not applicable,Review when DXY turns down,"After a 5% overnight fall, a short entry may be late","DXY, FedWatch, metal prices",yes,None,medium
Packet_2026-12-15_02,20037342,Global commodity prices plunge: These are the metals impacted and Emkay's preferred plays,EV growth against palladium/platinum,macro,"Palladium, platinum",months to years,Avoid long positions while EV sales growth keeps reducing catalyst demand (example 8%),number not given,number not given,Supply cuts can reverse prices,"EV sales, metal prices",partly,None,low
Packet_2026-12-15_02,20054112,"Gold, silver fall up to 1.7% on MCX: Why silver is losing more and what’s next",Strong-dollar filter for bullion longs,swing,MCX gold and silver,weekly,"Avoid new longs while DXY is near a 21-month high (about 105.50), has risen several weeks in a row (example 7), and more Fed rises are expected",not applicable,Review after DXY's first weekly fall (my test definition),"The source gives no entry, exit or stop","DXY weekly, Fed expectations, MCX prices",yes,None,medium
Packet_2026-12-15_02,20054112,"Gold, silver fall up to 1.7% on MCX: Why silver is losing more and what’s next",Silver falls more than gold,futures,MCX silver and gold,days to weeks,"In a strong-dollar, weak-industry phase, avoid leveraged silver longs; silver short/gold long is the test version (mine)",number not given,number not given,Adjust size for silver's larger moves,MCX gold and silver prices,yes,"Last week: silver -5.4%, gold about -2%",medium
Packet_2026-12-15_02,20054112,"Gold, silver fall up to 1.7% on MCX: Why silver is losing more and what’s next",70/15/15 portfolio,investing,"Indian equity, debt and gold",7 years or more,"Hold 70% equity, 15% debt, 15% gold",not applicable,not applicable,Rebalancing period: number not given (test yearly),"Nifty 50 or 500 TRI, debt index, gold in rupees since 2000",yes,15% average 7-year rolling return; above 10% in 92% of periods,high
Packet_2026-12-15_02,20054112,"Gold, silver fall up to 1.7% on MCX: Why silver is losing more and what’s next",Buy precious metals in parts,investing,Gold and silver,correction phase,Split the purchase into parts during a fall (number and spacing: number not given),number not given,number not given,Compare with buying all at once,Daily prices,partly,Lowers entry-price risk,low
```

ALL VIDEOS DONE: 30
