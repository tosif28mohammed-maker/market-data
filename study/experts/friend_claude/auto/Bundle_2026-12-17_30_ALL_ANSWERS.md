# Bundle_2026-12-17_30 - All answers

# Packet_2026-12-13_02 - Answer

**Reading notes**
- Only the filtered lines in the bundle were used; the videos themselves were not watched.
- "Analyst's test form" or "test:" marks a value added to make a rule testable. The speaker did not give it.
- All five transcripts end mid-sentence in the source file, and Video 1 stops at 10,000 characters. Some rules may be missing.

### Video 1: 049: Linda Raschke on trading edges, modelling markets and day trading techniques. [AUDIO ONLY] | Better System Trader | mszybq33TqI

Useful: YES

**A. Key points**

1. Persistence model: count consecutive closes above or below the 5-period SMA. Seven closes on one side is the key event. She says it happens about 9 to 12 times a year and is significant.
2. The test she describes: enter on the close of day 7, use no stop, and measure exits on days 8, 9, 10 and 12, read like an insurance (actuarial) table rather than as a full system.
3. A discretionary trader's instinct at day 7 is the opposite. Example: natural gas oversold for seven closes below the 5 SMA, where the instinct is to buy for a 2-3 day bounce to the average. She uses it to show when NOT to take mean reversion.
4. Extreme case: she found every market has had runs of 24 to 28 closes on one side of the 5 SMA.
5. First-hour range: when she began this work, 45% of the day's range was made in the first hour; she says it is now 60%.
6. On days that were going to be bullish, the low of the day often came about 25 or 30 minutes after the open.
7. In a strong trend the first hour always gives an opportunity in the trend's direction.
8. Mean-reversion day trades work better early in the day, roughly the first four hours. Afternoon trends are clearer, and counter-trend trades then are less forgiving and usually lack the same edge.
9. She takes a 7:00 am Central Time reading to set the day's bias, because 8:00 am is when bond traders reach their New York institutional desks. The market soon shows whether the plan is right.
10. Before the day starts she classifies it: breakout, swing reversal, mean reversion, or trend extension. The method follows the class.
11. Most S&P day-trading models enter either on a breakout function (for example a break of a 5-minute or 15-minute bar) or, for mean reversion, after waiting for a small move the other way.
12. Simple short-term volatility-breakout systems will, in her view, always keep an edge.
13. She also modelled buying on the first day the 2-period rate of change turns. The result is not in the surviving text.
14. A third programme trades rare daily/weekly chart formations, held from 4 days to 4 weeks.
15. Profit distribution: 90% of the time trades are small steps forward and back; 10% of trades give about 60% of profits. Pressing size on those few is a neglected part of money management.
16. Every trend follower at some point faces a drawdown of up to 40%. She thinks trend following does not suit an individual, as results now depend on only one or two markets.
17. Do not pool 10 years of data and optimise. Separate by regime and day type (trend, double-distribution, normal, neutral), by gap relative to the prior close, and by behaviour after the opening price.
18. A system that took a fixed profit target worked until the 1997 Asian crisis, when gaps broke it. (The text also says the strategy still works today, so this is inconsistent; transcript may be wrong.)
19. Early timing inputs: put-call ratio, McClellan oscillator, breadth ratio. Models built on derivatives of price were not very successful.
20. Trading from 5-minute bar charts alone is a very hard way to make a living. Market Profile is useful for beginners to get context, though she does not rely on it herself.

**B. Rules**

**Rule 1.1: Seven closes on one side of the 5 SMA = persistence. Trade with the run, not against it**

- Type: swing
- Market: Any liquid futures/index (speaker: all markets)
- Timeframe: Daily
- Entry: At the close of the 7th consecutive close above (long) or below (short) the 5-period SMA. Direction WITH the run is inferred; not stated outright in the surviving text
- Stop: None (tested without a stop)
- Exit: Time exit: test close of day 8, 9, 10 and 12 separately
- Conditions: First time the count reaches 7; run ends when a close crosses the SMA
- Data needed: Daily OHLC, 10+ years
- Testable: yes
- Claim: Event occurs 9-12 times a year
- Clarity: medium

**Rule 1.2: Mean-reversion block: do not fade a market that has 7+ closes on one side of the 5 SMA**

- Type: swing
- Market: Any liquid futures/index
- Timeframe: Daily
- Entry: No counter-trend entry while count >= 7
- Stop: not applicable
- Exit: Block ends at the first close on the other side of the 5 SMA
- Conditions: Compare fading results at count < 7 against count >= 7
- Data needed: Daily OHLC
- Testable: yes
- Claim: Runs have reached 24-28 closes in every market
- Clarity: high

**Rule 1.3: Fade at day 7 (the discretionary instinct she warns about) - test as the opposing case**

- Type: swing
- Market: Natural gas (her example)
- Timeframe: Daily
- Entry: Buy at the 7th straight close below the 5 SMA
- Stop: number not given
- Exit: Touch of the 5 SMA, or after 2-3 days
- Conditions: Run as a control against the with-trend version
- Data needed: Daily OHLC
- Testable: yes
- Claim: No success rate given
- Clarity: medium

**Rule 1.4: First-hour range projection: the first hour makes about 60% of the day's range**

- Type: intraday
- Market: S&P futures (market inferred; not named in the line)
- Timeframe: First 60 minutes vs full day
- Entry: Not an entry. Projected day range = first-hour range / 0.60
- Stop: not applicable
- Exit: Use the projected high/low as a target or as a warning against chasing
- Conditions: Test by year, and separately for gap days and expiry days
- Data needed: 1-minute or 5-minute OHLC
- Testable: yes
- Claim: First hour was 45% of the day's range earlier, 60% now
- Clarity: high

**Rule 1.5: On bullish days the low forms about 25-30 minutes after the open**

- Type: intraday
- Market: S&P futures (market inferred)
- Timeframe: Intraday
- Entry: Long after 25-30 minutes if price turns up from the session low; exact trigger number not given
- Stop: Below the session low (analyst's test form; speaker: number not given)
- Exit: number not given
- Conditions: Bullish bias must be fixed BEFORE the open
- Data needed: 1-minute or 5-minute OHLC plus a pre-open bias rule
- Testable: partly
- Claim: Low 'often' comes 25-30 minutes after the open
- Clarity: medium

**Rule 1.6: In a strong trend, trade the first hour in the trend's direction**

- Type: intraday
- Market: Stock index futures
- Timeframe: First 60 minutes
- Entry: In the direction of the higher-timeframe trend; trigger number not given (test: break of the first 5-min or 15-min bar)
- Stop: number not given
- Exit: number not given
- Conditions: Strong trend day class; definition not given (test: 5+ closes on one side of the 5 SMA)
- Data needed: 5-min and daily OHLC
- Testable: partly
- Claim: First hour 'always' gives an opportunity in a strong trend
- Clarity: medium

**Rule 1.7: Opening-bar breakout entry with a time-of-day split**

- Type: intraday
- Market: S&P futures
- Timeframe: 5-min or 15-min bar
- Entry: Break of the high (long) or low (short) of the 5-min or 15-min bar
- Stop: number not given
- Exit: number not given
- Conditions: Record results by the hour in which the break happens
- Data needed: 5-min OHLC
- Testable: partly
- Claim: None; only says outcomes were modelled by time of day
- Clarity: medium

**Rule 1.8: Mean-reversion day trades only in about the first four hours; no counter-trend trades in the afternoon**

- Type: intraday
- Market: Stock index futures, crude oil
- Timeframe: Intraday
- Entry: Mean-reversion signal of your choice (number not given) within about 4 hours of the open
- Stop: number not given
- Exit: number not given
- Conditions: After 4 hours allow trend-direction trades only
- Data needed: 5-min OHLC with timestamps
- Testable: yes
- Claim: Higher chance of success early; afternoon lacks the same edge
- Clarity: medium

**Rule 1.9: Pre-open bias reading at 7:00 am Central Time**

- Type: intraday
- Market: S&P futures
- Timeframe: Once daily, 7:00 am CT
- Entry: Set long/short bias from the 7:00 reading; what is read is not given
- Stop: Drop the bias if the market quickly disproves it; number not given
- Exit: number not given
- Conditions: 8:00 am is when bond traders reach their desks
- Data needed: Overnight futures data
- Testable: partly
- Claim: None
- Clarity: low

**Rule 1.10: Volatility-breakout system**

- Type: swing
- Market: Broad basket of futures
- Timeframe: Short-term; number not given
- Entry: Break of a volatility band; formula and multiple not given
- Stop: number not given
- Exit: number not given
- Conditions: Must be run across all markets and sessions, including night opens
- Data needed: Daily/intraday OHLC, several markets
- Testable: partly
- Claim: Will always keep an edge
- Clarity: low

**Rule 1.11: 2-period rate of change: buy the first day it turns up**

- Type: swing
- Market: Futures (market not named)
- Timeframe: Daily
- Entry: Buy on the first day the 2-period ROC changes from down to up
- Stop: number not given
- Exit: number not given (test: 1, 2 and 3 days)
- Conditions: None given
- Data needed: Daily OHLC
- Testable: yes
- Claim: Result not in the surviving text
- Clarity: medium

**Rule 1.12: Rare daily/weekly formation trade**

- Type: positional
- Market: Not named
- Timeframe: Daily/weekly
- Entry: Formation not named in the surviving text
- Stop: number not given
- Exit: Hold 4 days to 4 weeks
- Conditions: Rare setups only
- Data needed: Daily/weekly OHLC
- Testable: no
- Claim: None
- Clarity: low

**Rule 1.13: Press size on the top 10% of trades**

- Type: other
- Market: All
- Timeframe: All
- Entry: Add size when a trade is working strongly; amount not given
- Stop: number not given
- Exit: number not given
- Conditions: Check on your own trade log: share of profit from the best 10% of trades
- Data needed: Own trade log
- Testable: partly
- Claim: 10% of trades give about 60% of profits
- Clarity: low

**Rule 1.14: Trend-following drawdown budget of 40%**

- Type: other
- Market: Trend-following portfolio
- Timeframe: Multi-year
- Entry: Do not start unless a 40% drawdown is survivable
- Stop: not applicable
- Exit: not applicable
- Conditions: Needs many markets; profits now come from 1-2 of them
- Data needed: Strategy equity curve
- Testable: yes
- Claim: Every trend follower faces up to a 40% drawdown at some time
- Clarity: medium

**Rule 1.15: Split backtests by regime and day type instead of pooling 10 years**

- Type: other
- Market: All
- Timeframe: All
- Entry: not applicable
- Stop: not applicable
- Exit: not applicable
- Conditions: Trend / double-distribution / normal / neutral day; gap vs prior close; action after the opening price
- Data needed: Intraday OHLC with day-type labels
- Testable: partly
- Claim: Pooled data handles sharp condition changes badly
- Clarity: medium

**C. Forecasts to track**

- None dated. Standing opinion only: volatility breakouts will always keep an edge.

**D. Comment**

- New: an exact persistence count (7 closes / 5 SMA) tested with time exits and no stop. The best idea in this packet.
- Weak: '25-30 minute low on bullish days' is hindsight unless the bias is fixed first. On the first-hour claim, pure random movement already gives about 39% of a 6.5-hour day's range, so test against that, not zero.
- The source text stops mid-sentence at 10,000 characters, so later rules are missing. NSE equivalents to test: first hour 09:15-10:15, low window 09:40-09:45, first four hours to 13:15.

---

### Video 2: (title not given in file) | (channel not given in file) | qu7MlOA-2Bk

Useful: PARTLY

**A. Key points**

1. Claim: all crises created trends, but each crisis was very different.
2. What marked this crisis (coronavirus) was how fast equity markets fell; the low interest-rate environment also makes it very different from 2008.
3. Trends still developed in this crisis.
4. Managed futures should be a strategic (permanent) part of the portfolio, not a tactical addition.
5. A performance comparison since 2000 between the S&P 500 and another asset begins, but the text is cut before any number appears.
6. The speaker's group wrote a paper on 'crisis or correction' and the coronavirus about a month before the recording.

**B. Rules**

**Rule 2.1: Hold trend following (managed futures) as a permanent allocation, not a crisis trade**

- Type: investing
- Market: Global multi-asset futures alongside equities
- Timeframe: Multi-year
- Entry: Fixed allocation at all times; percentage number not given
- Stop: not applicable
- Exit: No exit; rebalance interval number not given
- Conditions: Compare equity-only with equity + trend since 2000
- Data needed: S&P 500 total return and a managed-futures index, monthly, from 2000
- Testable: yes
- Claim: Comparison since 2000 is cut off; number not given
- Clarity: medium

**Rule 2.2: Crisis = trend: trend following should earn in equity crises**

- Type: macro
- Market: Equities, bonds, currencies, commodities
- Timeframe: Crisis window; number not given
- Entry: Long/short by trend signal; lookback number not given
- Stop: number not given
- Exit: number not given
- Conditions: Crisis definition number not given (test: equity index down 20% or more from its peak)
- Data needed: Multi-asset daily futures data including 2008 and 2020
- Testable: partly
- Claim: All crises created trends
- Clarity: low

**C. Forecasts to track**

- None.

**D. Comment**

- Useful idea: judge trend following by its behaviour in crises, not by stand-alone return.
- Weak: 'all crises created trends' is easy to say afterwards. A very fast fall, which the speaker notes here, is the hardest case for slow trend signals.
- Title and channel are blank in the file and the text ends mid-sentence, so the key statistic is missing.

---

### Video 3: Buy and Hold or Follow the Trends? Meb Faber's Approach | Anthony Pompliano | smUdcvY-I08

Useful: YES

**A. Key points**

1. Basic trend rule: be invested when a market is rising and out when it is falling, for example using a 200-day moving average.
2. The version studied: a 10-month moving average, updated once a month, on stocks, foreign stocks, bonds, REITs and commodities. Each asset is exited separately when it is in a downtrend.
3. Position going into March (2020): 'would have been a hundred percent...'. The line is cut, so whether this means 100% cash or something else is not confirmed.
4. Valuation scenarios from a starting P/E of 32: drift back to average gives about 4% or 1% a year; it could also rise to 45; it could fall to 5, with stocks down 80%.
5. Hold two opposite scenarios at once: recovery, or a second wave in the fall with another 50% drop.
6. Combine buy-and-hold with trend following: managed futures were mostly having a good year in 2020 while other assets were weak.
7. Skin-in-the-game check: depending on category, 50 to 90% of mutual fund managers have nothing invested in their own funds.

**B. Rules**

**Rule 3.1: 10-month SMA timing on five asset classes**

- Type: positional
- Market: US stocks, foreign stocks, bonds, REITs, commodities
- Timeframe: Monthly
- Entry: At month-end, hold an asset if its close is above its 10-month SMA
- Stop: No separate stop; the monthly signal is the only exit
- Exit: At month-end, exit an asset if its close is below its 10-month SMA
- Conditions: Check once a month only; each asset judged separately; equal 20% weights is the analyst's test form (weight number not given)
- Data needed: Monthly total-return series for 5 assets
- Testable: yes
- Claim: Avoided assets in a downtrend going into March 2020; exact figure cut off
- Clarity: high

**Rule 3.2: 200-day moving average filter**

- Type: positional
- Market: Any broad index
- Timeframe: Daily
- Entry: Invested while price is above the 200-day MA
- Stop: not applicable
- Exit: Out when price is below the 200-day MA
- Conditions: Compare daily checks with month-end checks to count false signals
- Data needed: Daily OHLC
- Testable: yes
- Claim: None
- Clarity: high

**Rule 3.3: Half buy-and-hold, half trend (Trinity idea)**

- Type: investing
- Market: Global multi-asset
- Timeframe: Multi-year
- Entry: Hold a buy-and-hold basket plus a trend-following sleeve; split number not given in the text (test 50/50)
- Stop: not applicable
- Exit: Trend sleeve exits by its own signal
- Conditions: Judge by maximum drawdown and worst year, not return alone
- Data needed: Monthly multi-asset returns
- Testable: yes
- Claim: Managed futures mostly up in 2020
- Clarity: medium

**Rule 3.4: Starting-valuation stress test**

- Type: investing
- Market: US stocks (apply to any index)
- Timeframe: Long term; years number not given
- Entry: Before investing, write down outcomes for P/E returning to average, rising to 45 and falling to 5
- Stop: not applicable
- Exit: not applicable
- Conditions: Starting P/E 32
- Data needed: Long-term P/E history and index returns
- Testable: partly
- Claim: Mean reversion gives 4% or 1% a year; P/E of 5 means an 80% fall
- Clarity: medium

**Rule 3.5: Fund selection: check the manager's own investment**

- Type: investing
- Market: Mutual funds
- Timeframe: Before buying and once a year
- Entry: Prefer funds whose manager holds a meaningful amount; amount number not given
- Stop: not applicable
- Exit: number not given
- Conditions: Read the manager-holding disclosure
- Data needed: Fund disclosures
- Testable: partly
- Claim: 50-90% of managers have zero in their own funds
- Clarity: medium

**C. Forecasts to track**

- 2020 (year inferred from the COVID context): markets could rise over the summer, then fall another 50% if the virus returned in the fall. Given as a possibility, not a prediction. Window has passed.
- US stocks from P/E 32: about 4% or 1% a year if valuation returns to average. Time frame number not given.

**D. Comment**

- Unusual: the rule is checked only once a month, which cuts trading costs and false signals compared with a daily 200-day rule.
- Arithmetic check: P/E 32 to 5 is a fall of about 84% with flat earnings, so the '80%' claim is consistent.
- Weak: a month-end rule can sit through a fast crash inside the month, and Indian tax on each switch must be included in the test.

---

### Video 4: Can Trend Following Strategy Reduce Risk and Volatility? with Meb Faber, Host of Meb Faber Podcast | Planet MicroCap | t-xFJeHjN1w

Useful: PARTLY

**A. Key points**

1. Long-term P/E ratio: the historical average across countries is about 17. The US has been as low as 5 and as high as 45 (December 1999).
2. Starting valuation is fairly predictive of the next ten years' return, not of the next quarter.
3. Bubble examples: Japan in the late 1980s (its P/E number is cut off); India, China and the BRICS in the mid-2000s at P/Es in the 40s and 60s, followed by terrible returns.
4. Buying a country at a P/E of 50 is called a horrible idea.
5. Weakness of market-cap weighting: it would have put most of a global portfolio in Japan in the 1980s, when it was the most expensive.
6. Famous asset allocations differ hugely (25% gold or 0%; 90% stocks or only a quarter), yet a fee of 1% a year takes the best allocation below the worst one.
7. The ETF version of such a portfolio costs about 0.05% a year in total.
8. Worst-case planning: 50% losses happen; in the Great Depression stocks lost 80%.
9. The 1970s were a hard period for investors because of high inflation, although the assets or portfolios discussed generally rose while zigging and zagging. (Which ones is cut from the text.)
10. Strategy filter: use an idea only if a fair amount of academic or practitioner research supports it. Prefer automated rules so that behaviour does not interfere.
11. Equity style mentioned: high-quality companies that are cheap and return cash through dividends and other distributions. US names lean larger; foreign names lean smaller.
12. Compounding: money left for 50 years has the opportunity to grow 100x.

**B. Rules**

**Rule 4.1: Country valuation rule: favour low long-term P/E countries and avoid very high ones**

- Type: investing
- Market: Country equity indices or ETFs
- Timeframe: 10-year horizon
- Entry: Favour countries well below the long-term average P/E of 17; exact cut-off number not given
- Stop: not applicable
- Exit: Review yearly (analyst's test form); speaker: number not given
- Conditions: Not a timing tool for the next quarter
- Data needed: 10-year average P/E by country; index total returns
- Testable: yes
- Claim: Starting valuation is fairly predictive of 10-year returns
- Clarity: medium

**Rule 4.2: Avoid any country index at a long-term P/E of 50 or more**

- Type: investing
- Market: Country equity indices
- Timeframe: 10-year horizon
- Entry: No fresh buying at P/E >= 50
- Stop: not applicable
- Exit: number not given
- Conditions: Examples: Japan late 1980s; India/China/BRICS mid-2000s in the 40s-60s
- Data needed: 10-year average P/E by country
- Testable: yes
- Claim: Buyers at these levels had terrible returns
- Clarity: high

**Rule 4.3: Do not weight countries by market cap alone**

- Type: investing
- Market: Global equity
- Timeframe: Yearly rebalance (analyst's test form)
- Entry: Weight by valuation, or equally, instead of by market cap
- Stop: not applicable
- Exit: not applicable
- Conditions: Compare with a cap-weighted global index from the 1980s onward
- Data needed: Country market cap, P/E and returns
- Testable: yes
- Claim: Cap weighting put most money in Japan at its 1980s peak
- Clarity: medium

**Rule 4.4: Fees matter more than the exact allocation**

- Type: investing
- Market: Multi-asset portfolio
- Timeframe: Multi-decade
- Entry: Choose any sensible fixed allocation at the lowest cost
- Stop: not applicable
- Exit: not applicable
- Conditions: Compare famous allocations after a 0.05% fee and after a 1% fee
- Data needed: Asset class returns from the 1970s
- Testable: yes
- Claim: 1% a year makes the best allocation worse than the worst one; ETF version costs about 0.05%
- Clarity: high

**Rule 4.5: Worst-case sizing: plan for an 80% equity loss**

- Type: investing
- Market: Equity portfolio
- Timeframe: Life of portfolio
- Entry: Set the equity share so that an 80% fall in it is survivable
- Stop: not applicable
- Exit: not applicable
- Conditions: Equity share x 80% must be below your tolerable loss
- Data needed: Personal finances; long-term drawdown data
- Testable: yes
- Claim: Great Depression loss was 80%
- Clarity: high

**Rule 4.6: Cheap, high-quality companies that distribute cash**

- Type: investing
- Market: US and foreign stocks
- Timeframe: Yearly (analyst's test form)
- Entry: Rank by cash distributed to shareholders, then by valuation and quality; cut-offs number not given
- Stop: not applicable
- Exit: number not given
- Conditions: US selection leans large; foreign selection leans smaller
- Data needed: Dividends, buybacks, P/E, ROE
- Testable: partly
- Claim: None in the surviving text
- Clarity: low

**C. Forecasts to track**

- No dated forecast. Standing claim: high starting P/E means weak returns over the following ten years.

**D. Comment**

- Unusual: the fee test, where cost outweighs the choice between very different allocations. It is easy to check.
- Check: 100x in 50 years needs about 9.65% a year, before inflation and tax, so it is possible but not assured.
- Weak: P/E can stay high for years. For India, NSE changed Nifty P/E from standalone to consolidated earnings in 2021, so do not join old and new data without adjustment.

---

### Video 5: Trading Success Story From The Pit - Linda Raschke | Trader Interview | Etienne Crete - Desire To TRADE | ym-j3Ia6I6g

Useful: PARTLY

**A. Key points**

1. Core process: support and resistance, momentum or loss of momentum, and chart formations, in the heavier-volume markets.
2. Always watch for signs of continuation or loss of momentum, using swing highs, swing lows and the size of the move between them.
3. At the open she watches how price trades around the opening price and where it is relative to the previous day's high and low.
4. The higher-timeframe chart (60, 120 or 240 minutes) gives direction. A 5-minute continuation pattern or a 15-minute chart can give the entry.
5. Trade where the movement is. She compares a market moving 30 handles with corn moving about five cents. (Transcript may be wrong.)
6. The daily game plan is written straight after the close. She also scans the high-volume stocks.
7. Non-confirmation signal from the 1980s-90s: the S&P makes a higher high but the bond market does not, so it is a sell.
8. That stock-bond relation inverted around 2014 with a deflationary mentality.
9. A mechanical breakout system on a basket of 16 markets made money every year, she says. She also mentions 'twenty percent'; the line is cut, possibly a drawdown. (Transcript may be wrong.)

**B. Rules**

**Rule 5.1: Higher-timeframe direction with a 5-minute continuation entry**

- Type: intraday
- Market: High-volume futures and stocks
- Timeframe: Direction: 60, 120 or 240 min. Entry: 5 min (or 15 min)
- Entry: With the higher-timeframe move, on a 5-min continuation pattern; pattern definition number not given (test: break of a 3-bar pause)
- Stop: number not given (test: other side of the pause)
- Exit: number not given
- Conditions: Higher timeframe must agree with the trade
- Data needed: 5-min OHLC resampled to 60/120/240 min
- Testable: partly
- Claim: None
- Clarity: medium

**Rule 5.2: Opening grid: opening price plus previous day's high/low**

- Type: intraday
- Market: Index futures and liquid stocks
- Timeframe: First part of the session; number not given
- Entry: Long bias above the opening price and above the previous day's high; short bias below the opening price and below the previous day's low (mapping is the analyst's test form)
- Stop: Back through the opening price (analyst's test form; speaker: number not given)
- Exit: number not given
- Conditions: Between the previous high and low: wait for a test of one of them
- Data needed: 5-min OHLC and previous day's high/low
- Testable: yes
- Claim: None
- Clarity: medium

**Rule 5.3: Stock-bond non-confirmation**

- Type: macro
- Market: S&P 500 and US bonds
- Timeframe: Daily; swing highs
- Entry: Sell equities when the index makes a higher high and bonds do not; lookback number not given (test: 20 days)
- Stop: number not given
- Exit: number not given
- Conditions: Use only when the stock-bond correlation is positive; she says the relation inverted around 2014
- Data needed: Daily index and bond futures
- Testable: partly
- Claim: Worked in the 1980s-90s when rates fell from 14% to 6%
- Clarity: medium

**Rule 5.4: Mechanical breakout on a basket of 16 markets**

- Type: swing
- Market: 16 futures markets (list not given)
- Timeframe: number not given
- Entry: Breakout; lookback or volatility number not given
- Stop: number not given
- Exit: number not given
- Conditions: Must trade every market and every signal
- Data needed: Daily OHLC for 16 futures markets
- Testable: partly
- Claim: Made money every year; 'twenty percent' mentioned, meaning unclear (transcript may be wrong)
- Clarity: low

**Rule 5.5: Loss-of-momentum swing check**

- Type: swing
- Market: High-volume markets
- Timeframe: Any
- Entry: Compare the length of the latest swing with the previous swing in the same direction: longer = continuation, shorter = loss of momentum (the comparison is the analyst's test form)
- Stop: Beyond the last swing high/low (analyst's test form)
- Exit: number not given
- Conditions: Swing definition number not given (test: 3-bar pivots)
- Data needed: OHLC
- Testable: partly
- Claim: None
- Clarity: medium

**Rule 5.6: Trade only where range and volume are highest**

- Type: other
- Market: Stocks and futures
- Timeframe: Daily scan after the close
- Entry: Choose from the highest-volume names; number not given (test: top 10 by value traded with range above its 20-day average)
- Stop: not applicable
- Exit: not applicable
- Conditions: Write the plan right after the close
- Data needed: Daily volume and range
- Testable: partly
- Claim: None
- Clarity: medium

**C. Forecasts to track**

- None.

**D. Comment**

- Useful: the stock-bond signal comes with its own failure condition (the correlation flipped), which speakers rarely admit.
- Weak: 'made money every year' has no entry rule, dates or costs, so it cannot be checked. Many studies place the stock-bond flip near 2000, not 2014.
- Her methods are mostly discretionary. The opening grid is the easiest part to turn into an exact Nifty/BankNifty test.

---

## Top 10 most promising rules

1. **Seven closes on one side of the 5 SMA, time exits on days 8/9/10/12** (V1) - exact, no hidden settings, and needs only daily data.
2. **Block mean-reversion trades once the count reaches 7** (V1) - works as a simple filter on top of an existing strategy.
3. **10-month SMA on five asset classes, checked monthly** (V3) - fully mechanical, very few trades, long history available.
4. **First hour makes about 60% of the day's range** (V1) - one clear number to check on Nifty and BankNifty, useful for targets.
5. **Mean reversion only in about the first four hours** (V1) - a time filter that can be tested on any intraday system.
6. **Opening price plus previous day's high/low grid** (V5) - clear levels known in advance, so no hindsight.
7. **Bullish-day low at 25-30 minutes after the open** (V1) - an exact time window, provided the bias is fixed before the open.
8. **Avoid country indices at long-term P/E of 50 or more** (V4) - simple limit that protects long-term money.
9. **Buy-and-hold plus trend following** (V3) - two parts that tend to fail at different times; judge by drawdown.
10. **1% yearly fee outweighs the choice of allocation** (V4) - easy to verify and can be used immediately in fund selection.

## CSV

```csv
packet,video_id,title,rule,type,market,timeframe,entry,stop,exit,conditions,data_needed,testable,claim,clarity
Packet_2026-12-13_02,mszybq33TqI,"049: Linda Raschke on trading edges, modelling markets and day trading techniques. [AUDIO ONLY]","Seven closes on one side of the 5 SMA = persistence. Trade with the run, not against it",swing,Any liquid futures/index (speaker: all markets),Daily,At the close of the 7th consecutive close above (long) or below (short) the 5-period SMA. Direction WITH the run is inferred; not stated outright in the surviving text,None (tested without a stop),"Time exit: test close of day 8, 9, 10 and 12 separately",First time the count reaches 7; run ends when a close crosses the SMA,"Daily OHLC, 10+ years",yes,Event occurs 9-12 times a year,medium
Packet_2026-12-13_02,mszybq33TqI,"049: Linda Raschke on trading edges, modelling markets and day trading techniques. [AUDIO ONLY]",Mean-reversion block: do not fade a market that has 7+ closes on one side of the 5 SMA,swing,Any liquid futures/index,Daily,No counter-trend entry while count >= 7,not applicable,Block ends at the first close on the other side of the 5 SMA,Compare fading results at count < 7 against count >= 7,Daily OHLC,yes,Runs have reached 24-28 closes in every market,high
Packet_2026-12-13_02,mszybq33TqI,"049: Linda Raschke on trading edges, modelling markets and day trading techniques. [AUDIO ONLY]",Fade at day 7 (the discretionary instinct she warns about) - test as the opposing case,swing,Natural gas (her example),Daily,Buy at the 7th straight close below the 5 SMA,number not given,"Touch of the 5 SMA, or after 2-3 days",Run as a control against the with-trend version,Daily OHLC,yes,No success rate given,medium
Packet_2026-12-13_02,mszybq33TqI,"049: Linda Raschke on trading edges, modelling markets and day trading techniques. [AUDIO ONLY]",First-hour range projection: the first hour makes about 60% of the day's range,intraday,S&P futures (market inferred; not named in the line),First 60 minutes vs full day,Not an entry. Projected day range = first-hour range / 0.60,not applicable,Use the projected high/low as a target or as a warning against chasing,"Test by year, and separately for gap days and expiry days",1-minute or 5-minute OHLC,yes,"First hour was 45% of the day's range earlier, 60% now",high
Packet_2026-12-13_02,mszybq33TqI,"049: Linda Raschke on trading edges, modelling markets and day trading techniques. [AUDIO ONLY]",On bullish days the low forms about 25-30 minutes after the open,intraday,S&P futures (market inferred),Intraday,Long after 25-30 minutes if price turns up from the session low; exact trigger number not given,Below the session low (analyst's test form; speaker: number not given),number not given,Bullish bias must be fixed BEFORE the open,1-minute or 5-minute OHLC plus a pre-open bias rule,partly,Low 'often' comes 25-30 minutes after the open,medium
Packet_2026-12-13_02,mszybq33TqI,"049: Linda Raschke on trading edges, modelling markets and day trading techniques. [AUDIO ONLY]","In a strong trend, trade the first hour in the trend's direction",intraday,Stock index futures,First 60 minutes,In the direction of the higher-timeframe trend; trigger number not given (test: break of the first 5-min or 15-min bar),number not given,number not given,Strong trend day class; definition not given (test: 5+ closes on one side of the 5 SMA),5-min and daily OHLC,partly,First hour 'always' gives an opportunity in a strong trend,medium
Packet_2026-12-13_02,mszybq33TqI,"049: Linda Raschke on trading edges, modelling markets and day trading techniques. [AUDIO ONLY]",Opening-bar breakout entry with a time-of-day split,intraday,S&P futures,5-min or 15-min bar,Break of the high (long) or low (short) of the 5-min or 15-min bar,number not given,number not given,Record results by the hour in which the break happens,5-min OHLC,partly,None; only says outcomes were modelled by time of day,medium
Packet_2026-12-13_02,mszybq33TqI,"049: Linda Raschke on trading edges, modelling markets and day trading techniques. [AUDIO ONLY]",Mean-reversion day trades only in about the first four hours; no counter-trend trades in the afternoon,intraday,"Stock index futures, crude oil",Intraday,Mean-reversion signal of your choice (number not given) within about 4 hours of the open,number not given,number not given,After 4 hours allow trend-direction trades only,5-min OHLC with timestamps,yes,Higher chance of success early; afternoon lacks the same edge,medium
Packet_2026-12-13_02,mszybq33TqI,"049: Linda Raschke on trading edges, modelling markets and day trading techniques. [AUDIO ONLY]",Pre-open bias reading at 7:00 am Central Time,intraday,S&P futures,"Once daily, 7:00 am CT",Set long/short bias from the 7:00 reading; what is read is not given,Drop the bias if the market quickly disproves it; number not given,number not given,8:00 am is when bond traders reach their desks,Overnight futures data,partly,None,low
Packet_2026-12-13_02,mszybq33TqI,"049: Linda Raschke on trading edges, modelling markets and day trading techniques. [AUDIO ONLY]",Volatility-breakout system,swing,Broad basket of futures,Short-term; number not given,Break of a volatility band; formula and multiple not given,number not given,number not given,"Must be run across all markets and sessions, including night opens","Daily/intraday OHLC, several markets",partly,Will always keep an edge,low
Packet_2026-12-13_02,mszybq33TqI,"049: Linda Raschke on trading edges, modelling markets and day trading techniques. [AUDIO ONLY]",2-period rate of change: buy the first day it turns up,swing,Futures (market not named),Daily,Buy on the first day the 2-period ROC changes from down to up,number not given,"number not given (test: 1, 2 and 3 days)",None given,Daily OHLC,yes,Result not in the surviving text,medium
Packet_2026-12-13_02,mszybq33TqI,"049: Linda Raschke on trading edges, modelling markets and day trading techniques. [AUDIO ONLY]",Rare daily/weekly formation trade,positional,Not named,Daily/weekly,Formation not named in the surviving text,number not given,Hold 4 days to 4 weeks,Rare setups only,Daily/weekly OHLC,no,None,low
Packet_2026-12-13_02,mszybq33TqI,"049: Linda Raschke on trading edges, modelling markets and day trading techniques. [AUDIO ONLY]",Press size on the top 10% of trades,other,All,All,Add size when a trade is working strongly; amount not given,number not given,number not given,Check on your own trade log: share of profit from the best 10% of trades,Own trade log,partly,10% of trades give about 60% of profits,low
Packet_2026-12-13_02,mszybq33TqI,"049: Linda Raschke on trading edges, modelling markets and day trading techniques. [AUDIO ONLY]",Trend-following drawdown budget of 40%,other,Trend-following portfolio,Multi-year,Do not start unless a 40% drawdown is survivable,not applicable,not applicable,Needs many markets; profits now come from 1-2 of them,Strategy equity curve,yes,Every trend follower faces up to a 40% drawdown at some time,medium
Packet_2026-12-13_02,mszybq33TqI,"049: Linda Raschke on trading edges, modelling markets and day trading techniques. [AUDIO ONLY]",Split backtests by regime and day type instead of pooling 10 years,other,All,All,not applicable,not applicable,not applicable,Trend / double-distribution / normal / neutral day; gap vs prior close; action after the opening price,Intraday OHLC with day-type labels,partly,Pooled data handles sharp condition changes badly,medium
Packet_2026-12-13_02,qu7MlOA-2Bk,(title not given in file),"Hold trend following (managed futures) as a permanent allocation, not a crisis trade",investing,Global multi-asset futures alongside equities,Multi-year,Fixed allocation at all times; percentage number not given,not applicable,No exit; rebalance interval number not given,Compare equity-only with equity + trend since 2000,"S&P 500 total return and a managed-futures index, monthly, from 2000",yes,Comparison since 2000 is cut off; number not given,medium
Packet_2026-12-13_02,qu7MlOA-2Bk,(title not given in file),Crisis = trend: trend following should earn in equity crises,macro,"Equities, bonds, currencies, commodities",Crisis window; number not given,Long/short by trend signal; lookback number not given,number not given,number not given,Crisis definition number not given (test: equity index down 20% or more from its peak),Multi-asset daily futures data including 2008 and 2020,partly,All crises created trends,low
Packet_2026-12-13_02,smUdcvY-I08,Buy and Hold or Follow the Trends? Meb Faber's Approach,10-month SMA timing on five asset classes,positional,"US stocks, foreign stocks, bonds, REITs, commodities",Monthly,"At month-end, hold an asset if its close is above its 10-month SMA",No separate stop; the monthly signal is the only exit,"At month-end, exit an asset if its close is below its 10-month SMA",Check once a month only; each asset judged separately; equal 20% weights is the analyst's test form (weight number not given),Monthly total-return series for 5 assets,yes,Avoided assets in a downtrend going into March 2020; exact figure cut off,high
Packet_2026-12-13_02,smUdcvY-I08,Buy and Hold or Follow the Trends? Meb Faber's Approach,200-day moving average filter,positional,Any broad index,Daily,Invested while price is above the 200-day MA,not applicable,Out when price is below the 200-day MA,Compare daily checks with month-end checks to count false signals,Daily OHLC,yes,None,high
Packet_2026-12-13_02,smUdcvY-I08,Buy and Hold or Follow the Trends? Meb Faber's Approach,"Half buy-and-hold, half trend (Trinity idea)",investing,Global multi-asset,Multi-year,Hold a buy-and-hold basket plus a trend-following sleeve; split number not given in the text (test 50/50),not applicable,Trend sleeve exits by its own signal,"Judge by maximum drawdown and worst year, not return alone",Monthly multi-asset returns,yes,Managed futures mostly up in 2020,medium
Packet_2026-12-13_02,smUdcvY-I08,Buy and Hold or Follow the Trends? Meb Faber's Approach,Starting-valuation stress test,investing,US stocks (apply to any index),Long term; years number not given,"Before investing, write down outcomes for P/E returning to average, rising to 45 and falling to 5",not applicable,not applicable,Starting P/E 32,Long-term P/E history and index returns,partly,Mean reversion gives 4% or 1% a year; P/E of 5 means an 80% fall,medium
Packet_2026-12-13_02,smUdcvY-I08,Buy and Hold or Follow the Trends? Meb Faber's Approach,Fund selection: check the manager's own investment,investing,Mutual funds,Before buying and once a year,Prefer funds whose manager holds a meaningful amount; amount number not given,not applicable,number not given,Read the manager-holding disclosure,Fund disclosures,partly,50-90% of managers have zero in their own funds,medium
Packet_2026-12-13_02,t-xFJeHjN1w,"Can Trend Following Strategy Reduce Risk and Volatility? with Meb Faber, Host of Meb Faber Podcast",Country valuation rule: favour low long-term P/E countries and avoid very high ones,investing,Country equity indices or ETFs,10-year horizon,Favour countries well below the long-term average P/E of 17; exact cut-off number not given,not applicable,Review yearly (analyst's test form); speaker: number not given,Not a timing tool for the next quarter,10-year average P/E by country; index total returns,yes,Starting valuation is fairly predictive of 10-year returns,medium
Packet_2026-12-13_02,t-xFJeHjN1w,"Can Trend Following Strategy Reduce Risk and Volatility? with Meb Faber, Host of Meb Faber Podcast",Avoid any country index at a long-term P/E of 50 or more,investing,Country equity indices,10-year horizon,No fresh buying at P/E >= 50,not applicable,number not given,Examples: Japan late 1980s; India/China/BRICS mid-2000s in the 40s-60s,10-year average P/E by country,yes,Buyers at these levels had terrible returns,high
Packet_2026-12-13_02,t-xFJeHjN1w,"Can Trend Following Strategy Reduce Risk and Volatility? with Meb Faber, Host of Meb Faber Podcast",Do not weight countries by market cap alone,investing,Global equity,Yearly rebalance (analyst's test form),"Weight by valuation, or equally, instead of by market cap",not applicable,not applicable,Compare with a cap-weighted global index from the 1980s onward,"Country market cap, P/E and returns",yes,Cap weighting put most money in Japan at its 1980s peak,medium
Packet_2026-12-13_02,t-xFJeHjN1w,"Can Trend Following Strategy Reduce Risk and Volatility? with Meb Faber, Host of Meb Faber Podcast",Fees matter more than the exact allocation,investing,Multi-asset portfolio,Multi-decade,Choose any sensible fixed allocation at the lowest cost,not applicable,not applicable,Compare famous allocations after a 0.05% fee and after a 1% fee,Asset class returns from the 1970s,yes,1% a year makes the best allocation worse than the worst one; ETF version costs about 0.05%,high
Packet_2026-12-13_02,t-xFJeHjN1w,"Can Trend Following Strategy Reduce Risk and Volatility? with Meb Faber, Host of Meb Faber Podcast",Worst-case sizing: plan for an 80% equity loss,investing,Equity portfolio,Life of portfolio,Set the equity share so that an 80% fall in it is survivable,not applicable,not applicable,Equity share x 80% must be below your tolerable loss,Personal finances; long-term drawdown data,yes,Great Depression loss was 80%,high
Packet_2026-12-13_02,t-xFJeHjN1w,"Can Trend Following Strategy Reduce Risk and Volatility? with Meb Faber, Host of Meb Faber Podcast","Cheap, high-quality companies that distribute cash",investing,US and foreign stocks,Yearly (analyst's test form),"Rank by cash distributed to shareholders, then by valuation and quality; cut-offs number not given",not applicable,number not given,US selection leans large; foreign selection leans smaller,"Dividends, buybacks, P/E, ROE",partly,None in the surviving text,low
Packet_2026-12-13_02,ym-j3Ia6I6g,Trading Success Story From The Pit - Linda Raschke | Trader Interview,Higher-timeframe direction with a 5-minute continuation entry,intraday,High-volume futures and stocks,"Direction: 60, 120 or 240 min. Entry: 5 min (or 15 min)","With the higher-timeframe move, on a 5-min continuation pattern; pattern definition number not given (test: break of a 3-bar pause)",number not given (test: other side of the pause),number not given,Higher timeframe must agree with the trade,5-min OHLC resampled to 60/120/240 min,partly,None,medium
Packet_2026-12-13_02,ym-j3Ia6I6g,Trading Success Story From The Pit - Linda Raschke | Trader Interview,Opening grid: opening price plus previous day's high/low,intraday,Index futures and liquid stocks,First part of the session; number not given,Long bias above the opening price and above the previous day's high; short bias below the opening price and below the previous day's low (mapping is the analyst's test form),Back through the opening price (analyst's test form; speaker: number not given),number not given,Between the previous high and low: wait for a test of one of them,5-min OHLC and previous day's high/low,yes,None,medium
Packet_2026-12-13_02,ym-j3Ia6I6g,Trading Success Story From The Pit - Linda Raschke | Trader Interview,Stock-bond non-confirmation,macro,S&P 500 and US bonds,Daily; swing highs,Sell equities when the index makes a higher high and bonds do not; lookback number not given (test: 20 days),number not given,number not given,Use only when the stock-bond correlation is positive; she says the relation inverted around 2014,Daily index and bond futures,partly,Worked in the 1980s-90s when rates fell from 14% to 6%,medium
Packet_2026-12-13_02,ym-j3Ia6I6g,Trading Success Story From The Pit - Linda Raschke | Trader Interview,Mechanical breakout on a basket of 16 markets,swing,16 futures markets (list not given),number not given,Breakout; lookback or volatility number not given,number not given,number not given,Must trade every market and every signal,Daily OHLC for 16 futures markets,partly,"Made money every year; 'twenty percent' mentioned, meaning unclear (transcript may be wrong)",low
Packet_2026-12-13_02,ym-j3Ia6I6g,Trading Success Story From The Pit - Linda Raschke | Trader Interview,Loss-of-momentum swing check,swing,High-volume markets,Any,"Compare the length of the latest swing with the previous swing in the same direction: longer = continuation, shorter = loss of momentum (the comparison is the analyst's test form)",Beyond the last swing high/low (analyst's test form),number not given,Swing definition number not given (test: 3-bar pivots),OHLC,partly,None,medium
Packet_2026-12-13_02,ym-j3Ia6I6g,Trading Success Story From The Pit - Linda Raschke | Trader Interview,Trade only where range and volume are highest,other,Stocks and futures,Daily scan after the close,Choose from the highest-volume names; number not given (test: top 10 by value traded with range above its 20-day average),not applicable,not applicable,Write the plan right after the close,Daily volume and range,partly,None,medium
```

ALL VIDEOS DONE: 5


=====

# Packet_2026-12-13_03 - Answer

**Reading notes**

- Packet note: this file covers 77 items. Many are articles, not videos. Only the notes and filtered lines in the bundle were used; nothing was watched or opened.
- "Analyst's test form" or "test:" marks a value added to make a rule testable. The source did not give it.
- **Leaked example text:** Videos 5, 10, 12, 74 and 77 contain the same stock phrases (gold/silver ratio 90, copper 15% in 3 months, Nifty + gold 50/50 with a 10-month SMA). These are from the note-maker's prompt, not the videos, and are kept out of the CSV. Those five should be summarised again.
- Where one article shows what happened after another article's forecast, the comment says so (for example V53 after V39, V66 and V70).
- Price levels from news articles expire within days. Use them to score the forecaster, not as standing rules.

### Video 1: Probando Estrategia de Trading Con RSI 2 Periodos De Larry Connors | Trading Zone | 3OQz5ZQjV5k

Useful: PARTLY

**A. Key points**

1. 2-period RSI system as noted: RSI(2) above 70 = buy, RSI(2) below 30 = sell, target 10-15 points, no stop given.
2. This is the reverse of Larry Connors' known method, which buys weakness (low RSI) and sells strength. Either the video uses a momentum twist or the notes swapped the sides.

**B. Rules**

**Rule 1.1: RSI(2) momentum version, exactly as noted**

- Type: intraday
- Market: Instrument not given
- Timeframe: Timeframe not given
- Entry: Long when RSI(2) crosses above 70; short when RSI(2) crosses below 30
- Stop: number not given
- Exit: 10-15 points
- Conditions: None given
- Data needed: OHLC of chosen timeframe
- Testable: yes
- Claim: None
- Clarity: medium

**Rule 1.2: RSI(2) mean-reversion control: the same numbers the other way round (analyst's test form)**

- Type: swing
- Market: Index
- Timeframe: Daily (analyst's test form)
- Entry: Long when RSI(2) is below 30; short when above 70
- Stop: number not given
- Exit: 10-15 points, or RSI(2) crossing 50 (analyst's test form)
- Conditions: Run beside the version above; keep whichever direction survives out-of-sample
- Data needed: Daily OHLC
- Testable: yes
- Claim: Closer to the original Connors idea
- Clarity: medium

**C. Forecasts to track**

- None.

**D. Comment**

- Direction looks wrong for a Connors strategy, so check the video before using it.
- A 10-15 point target means nothing without the instrument; convert it to a percentage or ATR multiple.

---

### Video 2: GOLD Buys 85 Ounces of SILVER: The Gold-Silver Ratio Explained (Is Silver Cheap Now?) | Money Math Daily | 4jwfXhy2cjA

Useful: NO - History and commentary on the gold-silver ratio (title: 85 ounces; period 1980-2026); no rule or threshold given.

---

### Video 3: How the Turtles would Trade Today | with Richard Dennis, Jerry Parker, and Brian Proctor | Top Traders Unplugged | 5hGyY0zCUpQ

Useful: PARTLY

**A. Key points**

1. Richard Dennis does not target volatility. He lets trades run until a trailing stop is hit or a significant drawdown occurs.
2. Jerry Parker keeps the overall Turtle philosophy but has become longer-term.

**B. Rules**

**Rule 3.1: Let winners run: exit only on a trailing stop, without cutting size when volatility rises**

- Type: positional
- Market: Diversified futures
- Timeframe: Long term; number not given
- Entry: Trend entry; number not given
- Stop: Trailing stop; distance number not given
- Exit: Trailing stop hit, or portfolio drawdown limit (number not given)
- Conditions: Compare constant position size with volatility-targeted size on the same entries
- Data needed: Daily futures OHLC
- Testable: partly
- Claim: None
- Clarity: low

**C. Forecasts to track**

- None.

**D. Comment**

- Useful test question: does volatility targeting cut the biggest winners?
- The notes hold no numbers, so only the comparison can be tested.

---

### Video 4: 025: Dr Brett Steenbarger discusses creativity, day trading and trading success [AUDIO ONLY] | Better System Trader | 6ty0K8LeDa8

Useful: NO - Trading psychology and creativity only; no rule.

---

### Video 5: Brokerage Report Today | Expert Insights | Stock Market News | Market Outlook | CNBC Awaaz | CNBC Awaaz. | 795tGZYqCxU

Useful: NO - The only rule text ("Nifty+gold 50/50, 10-month SMA, avoid rises on low delivery, avoid weak industry", "gold/silver ratio above 90", "copper up 15% in 3 months") matches example text that also appears in Videos 10, 12, 74 and 77. It is almost certainly leaked from the note-maker's prompt, not from this video. Excluded from the CSV.

---

### Video 6: The Strategy That Made Him $1.1 Million In 12 Months | TradingLab | 9JEmsSItdt4

Useful: YES

**A. Key points**

1. 5-minute chart. Donchian Channels length 96; LWTI (Larry Williams Large Trade Index) period 25, smoothing 20; volume with a 30-period moving average.
2. Long: price touches the upper Donchian line, LWTI is green, volume bar is green and above its average.
3. Stop below the middle Donchian line or at the recent swing low. Take profit at 2 times the risk.

**B. Rules**

**Rule 6.1: Donchian 96 + LWTI + volume breakout (long)**

- Type: intraday
- Market: Market not given
- Timeframe: 5 minutes
- Entry: Price touches the upper Donchian(96) line AND LWTI(25, smoothing 20) is green AND volume bar is green and above its 30-period average; enter at that bar's close (analyst's test form)
- Stop: Below the middle Donchian line, or the recent swing low (choose one before testing)
- Exit: 2 x risk
- Conditions: All three conditions on the same bar (analyst's test form)
- Data needed: 5-min OHLCV
- Testable: yes
- Claim: Title claims $1.1 million in 12 months (unverified)
- Clarity: high

**Rule 6.2: Same setup, short side (analyst's test form)**

- Type: intraday
- Market: Market not given
- Timeframe: 5 minutes
- Entry: Price touches the lower Donchian(96) line AND LWTI is red AND volume bar is red and above its 30-period average
- Stop: Above the middle Donchian line or the recent swing high
- Exit: 2 x risk
- Conditions: Mirror image; not stated in the notes
- Data needed: 5-min OHLCV
- Testable: yes
- Claim: None
- Clarity: medium

**C. Forecasts to track**

- None.

**D. Comment**

- Fully mechanical, so it is quick to code. The notes wrote exit 'N/A' although the rule gives a 2:1 target; corrected.
- 96 five-minute bars are 8 hours: about 1.3 NSE sessions but a third of a 24-hour market, so the length does not transfer directly.
- Two stop choices give very different results; test them separately.

---

### Video 7: 3-Bar Overlap Balance Entries & Daily Log Routine | Linda Raschke | TraderLion Clips | F9GSn63GIbU

Useful: PARTLY

**A. Key points**

1. Daily log: open, high, low, close, 2-period rate of change, and the number of closes above or below the 5 SMA. In the example the S&P had five closes above the 5 SMA.
2. Three overlapping bars ('three-bar triangle') mean the trend has come into balance. She found she cannot predict the direction from there.
3. Example: a close at 4215 was followed by about 3 to 7 days of consolidation before buyers returned. (Transcript may be wrong.)

**B. Rules**

**Rule 7.1: Three-bar overlap = balance: take no directional forecast, trade only the break**

- Type: swing
- Market: S&P futures (any liquid index)
- Timeframe: Daily
- Entry: Buy stop above, sell stop below the range of three overlapping bars (analyst's test form)
- Stop: Other side of the 3-bar range (analyst's test form)
- Exit: number not given
- Conditions: Overlap = all three bars share a common price zone (lowest high is above highest low) (analyst's test form)
- Data needed: Daily OHLC
- Testable: yes
- Claim: Outcome after balance is not predictable
- Clarity: medium

**Rule 7.2: Count closes versus the 5 SMA every day**

- Type: swing
- Market: Any index
- Timeframe: Daily
- Entry: No entry; state variable
- Stop: not applicable
- Exit: not applicable
- Conditions: Use with the 7-close persistence rule from Packet_2026-12-13_02 Video 1
- Data needed: Daily OHLC
- Testable: yes
- Claim: Example only: 5 closes above
- Clarity: high

**C. Forecasts to track**

- None.

**D. Comment**

- Unusual and honest: the pattern is used to say 'no forecast', which is itself a filter.
- A breakout from balance still needs a target and cost test; neither is given.

---

### Video 8: How traders can compete in the markets and find profitable edges - Jason Strimpel | Better System Trader | L_DM2TYXsGs

Useful: NO - Only says to use data for persistent patterns and to run several strategies; no rule or number.

---

### Video 9: Session 6: The Time Value of Money | Aswath Damodaran | PMENh4UWr-Y

Useful: NO - Time value of money theory; no trading or stock-selection rule in the notes.

---

### Video 10: The Interview: Christopher Wood’s Big Warning! AI Bubble, Private Credit Crisis & India Opportunity | ET Now | RlXaWjOOn1A

Useful: NO - The only two points ("gold/silver ratio above 90", "copper up 15% in 3 months") are the note-maker's example text, not Christopher Wood's views. The video should be summarised again; the title suggests real forecasts were missed.

---

### Video 11: Session 1: Corporate Finance: What is it? | Aswath Damodaran | Tdu0QPfoYZQ

Useful: NO - Definition and aims of corporate finance; no rule.

---

### Video 12: Why Trend Following Systems Make Money Over Time | with Tushar Chande | Top Traders Unplugged | TmSfwYgjHlY

Useful: NO - Both points are labelled 'udaharan' (example) and are leaked prompt text. Nothing from the video itself; summarise again.

---

### Video 13: The Bright Future of Trend Following | Jean Jacues Duhot | Top Traders Unplugged | Uto422C892o

Useful: PARTLY

**A. Key points**

1. Position size can change according to whether a trade is taking profit or being stopped out.
2. Money management can be rebuilt around the probability that the market move will expand further.

**B. Rules**

**Rule 13.1: Size by probability of further expansion**

- Type: other
- Market: Trend-following portfolio
- Timeframe: number not given
- Entry: Add size when the estimated probability of expansion is high; threshold number not given
- Stop: number not given
- Exit: Reduce size after profit-taking or when the probability falls; number not given
- Conditions: Needs your own measure of expansion probability
- Data needed: Strategy trade log
- Testable: no
- Claim: None
- Clarity: low

**C. Forecasts to track**

- None.

**D. Comment**

- Concept only. Not testable until the probability measure is defined.

---

### Video 14: Consistent and Confident Trading - Laurens Bensdorp | Better System Trader | W4o_LxVpVKI

Useful: NO - Background and trading journey only; no rule.

---

### Video 15: Session 14: Relative Valuation - First Principles | Aswath Damodaran | WDZwqSierZ4

Useful: NO - Principles of relative valuation; the notes contain no ratio, threshold or screen.

---

### Video 16: Radio Show: Meb's Most Popular Tweet of All Time... Signs of the Top... Listener Q&A | The Meb Faber Show | Xib-KbMTmYA

Useful: NO - General talk on global value investing and personal anecdotes; no rule.

---

### Video 17: Guest: Michael Covel - "We Can't Make a Prediction Worth a Damn" | The Meb Faber Show | Y_lmf9z8o3E

Useful: PARTLY

**A. Key points**

1. Trend trades are held until they go against you and an exit signal appears; no profit target.
2. Strong long-run trend track records included many drawdowns of 30-50%.
3. Rules can be taught: about 20 novices trained for two weeks were given trend rules. Later trend programmes with similar rules were correlated above 90%, with volatility the main difference.
4. US advisers he meets rarely hold more than 5% in managed futures.
5. Buy-and-hold has its own drawdowns: 50% is possible; the NASDAQ fell 77% (about 16 years before the recording).

**B. Rules**

**Rule 17.1: Exit only on the exit signal, never on a target**

- Type: positional
- Market: Diversified futures
- Timeframe: Long term; number not given
- Entry: Trend signal; number not given
- Stop: Exit signal; number not given
- Exit: Opposite or exit signal only
- Conditions: Compare with the same entries plus a fixed target
- Data needed: Daily futures OHLC
- Testable: partly
- Claim: Same rules give returns correlated above 90%
- Clarity: low

**Rule 17.2: Drawdown budget for trend following: expect 30-50%**

- Type: other
- Market: Trend-following portfolio
- Timeframe: Multi-year
- Entry: Set risk per trade so that a simulated 50% drawdown is survivable
- Stop: not applicable
- Exit: not applicable
- Conditions: Lower volatility target reduces it in proportion
- Data needed: Equity curve
- Testable: yes
- Claim: Long track records show many 30-50% drawdowns
- Clarity: medium

**Rule 17.3: Trend allocation above the usual 5%**

- Type: investing
- Market: Equity portfolio plus managed futures
- Timeframe: Multi-year
- Entry: Test trend allocations of 0, 5, 10, 20 and 30% (analyst's test form)
- Stop: not applicable
- Exit: Yearly rebalance (analyst's test form)
- Conditions: Judge by portfolio drawdown
- Data needed: Equity and trend-index returns
- Testable: yes
- Claim: Most advisers hold 5% or less
- Clarity: medium

**C. Forecasts to track**

- No dated forecast. He asks listeners to imagine US stocks 30-40% below their highs for a long period; a scenario, not a prediction.

**D. Comment**

- The 90% correlation claim is the useful part: the choice of trend rule matters less than risk level and market list.
- No entry, stop or lookback numbers survive in the text.

---

### Video 18: David Eifrig - Most People Run Losses Into The Ground | The Meb Faber Show | aHwKZd5-O20

Useful: YES

**A. Key points**

1. Position size: at most 4-5% of the portfolio in one stock; he leans to 4%. That gives about 18-20 stocks.
2. Stop rule: 4% position with a 25% stop = 1% of the portfolio lost. Never lose more than 1% on one position.
3. Speculative stocks: only 1-2% or 1-3% of the portfolio.
4. Income method: sell puts and calls to collect time decay (theta).
5. Closed-end funds regularly trade 10, 20 or even 30% away from net asset value, above and below. One way to gain is when the fund buys back its own shares until the price returns to par or a premium.
6. Idle cash: use an account paying a real yield; about 2% was available against less than 1% elsewhere (2019).

**B. Rules**

**Rule 18.1: 4% position, 25% stop, 1% portfolio risk**

- Type: investing
- Market: Stocks
- Timeframe: Positional to multi-year
- Entry: Put 4% of the portfolio in each stock; maximum 5%; about 20 stocks
- Stop: 25% below purchase price
- Exit: Stop, or fundamental change (number not given)
- Conditions: Never more than 1% portfolio loss per position
- Data needed: Own portfolio; daily prices
- Testable: yes
- Claim: 4% x 25% = 1% loss
- Clarity: high

**Rule 18.2: Speculative stock cap**

- Type: investing
- Market: High-risk stocks
- Timeframe: Any
- Entry: Maximum 1-3% of the portfolio
- Stop: Set so that the loss stays below 1% of the portfolio
- Exit: number not given
- Conditions: Use for uncertain themes
- Data needed: Own portfolio
- Testable: yes
- Claim: None
- Clarity: high

**Rule 18.3: Closed-end fund discount trade**

- Type: investing
- Market: US closed-end funds; holding-company or closed-end structures elsewhere
- Timeframe: Months to years; number not given
- Entry: Buy when the discount to NAV is 10-30%, preferably when the fund is buying back its own units
- Stop: number not given
- Exit: Sell when the price reaches NAV or a premium
- Conditions: Compare the discount with the fund's own history (analyst's test form)
- Data needed: Daily price and NAV; buyback notices
- Testable: yes
- Claim: Discounts and premiums of 10-30% occur regularly
- Clarity: medium

**Rule 18.4: Sell puts and calls for time decay**

- Type: options
- Market: Stocks or index options
- Timeframe: Expiry number not given
- Entry: Sell out-of-the-money options; strike number not given
- Stop: number not given
- Exit: number not given
- Conditions: Only on stocks you are willing to own (analyst's test form)
- Data needed: Option chain history
- Testable: partly
- Claim: Used for about 8 years in his newsletter
- Clarity: low

**C. Forecasts to track**

- None.

**D. Comment**

- The size-and-stop arithmetic is simple and correct.
- A 25% stop does not protect against a gap, so the 1% loss is a target and not a limit.
- India has very few closed-end equity funds; holding companies at a discount are the nearest match but can stay cheap for years.

---

### Video 19: Why Clearer Loan Disclosure Beats a Standardized Contract | Alpha Architect (article) | https://alphaarchitect.com/removing-the-fine-print/

Useful: NO - Study on loan disclosure in Chile; not about markets.

---

### Video 20: Kospi jumps 2.5%, Nikkei gains: Asia markets rise as US chip stocks rally | CNBC-TV18 market (article) | https://www.cnbctv18.com/market/asian-markets-share-price-kospi-nikkei-us-job-data-chip-stocks-ai-rally-rbi-monetary-policy-bitcoin-gift-nifty-20047878.htm

Useful: PARTLY

**A. Key points**

1. South Korean stocks rose 20% in seven sessions on the AI chip rally.
2. RBI decision at 10 am; a 25 or 50 bps rise was expected. Banks, NBFCs, autos and property in focus.
3. US payrolls expected at 90,000.
4. A cybersecurity alert about AI and encryption: Bitcoin fell up to 14% to below $50,800, while security stocks such as Palo Alto rose up to 17%.
5. Brent $92.95, WTI near $84.

**B. Rules**

**Rule 20.1: Bigger-than-expected RBI rise: short rate-sensitive stocks**

- Type: intraday
- Market: Realty, auto and NBFC stocks (banks should be removed; see comment)
- Timeframe: Event day, from 10:00 am
- Entry: Short right after the announcement if the rise is larger than consensus (example: 50 instead of 25 bps)
- Stop: Above the high made before the announcement
- Exit: Session close or target (number not given)
- Conditions: Surprise = actual minus consensus, must be above 0
- Data needed: RBI dates, consensus, 5-min sector data
- Testable: yes
- Claim: None
- Clarity: high

**Rule 20.2: Security alert pair: avoid crypto, buy cybersecurity stocks**

- Type: swing
- Market: Crypto-linked and US cybersecurity stocks
- Timeframe: Days; number not given
- Entry: Long cybersecurity when the sector outperforms on the news
- Stop: Below the recent swing low
- Exit: When momentum fades; number not given
- Conditions: Major encryption or AI-security alert
- Data needed: News log and daily OHLC
- Testable: partly
- Claim: One event: Bitcoin -14%, Palo Alto +17%
- Clarity: low

**C. Forecasts to track**

- RBI: 25 or 50 bps rise expected on the decision day (4 Dec 2026). Outcome in this packet: 50 bps to 6% (V32, V60).

**D. Comment**

- Partly wrong in practice: on the 50 bps day banks ROSE 1.4% while auto fell 0.5% and realty 1.5% (V60). Keep banks out of the short list.
- The security rule is built from one event; treat it as an idea.

---

### Video 21: Result of the Overnight Variable Rate Repo (VRR) auction held on November 30, 2026 | RBI press releases (article) | https://www.rbi.org.in/scripts/BS_PressReleaseDisplay.aspx?prid=64064

Useful: PARTLY

**A. Key points**

1. 30 Nov 2026: overnight VRR auction. Amount offered Rs 50,000 crore; bids Rs 127,359 crore; bid-to-offer ratio 2.55.
2. Cut-off rate 5.68%, weighted average 5.69%. Partial allotment at the cut-off: 64.72%.
3. Ten such auctions are in this packet (Videos 21, 25, 36, 42, 44, 47, 52, 57, 58, 69), 20-30 Nov 2026. Cut-offs ran from 5.51% to 5.68%, all above the repo rate of 5.50% implied by V60 (50 bps rise to 6%).

**B. Rules**

**Rule 21.1: Liquidity-stress gauge built from VRR auctions (analyst's test form)**

- Type: macro
- Market: Bank Nifty, NBFC stocks, short-term debt
- Timeframe: Daily
- Entry: Mark 'tight' when the bid-to-offer ratio is 2.5 or more AND the cut-off is at least 0.15 points above the repo rate; test next 1, 5 and 10-day returns
- Stop: not applicable
- Exit: Gauge returns to normal when the ratio is below 1.5
- Conditions: Thresholds are the analyst's, not RBI's; overnight auctions only
- Data needed: RBI press releases; sector index data
- Testable: yes
- Claim: None; built from the data
- Clarity: medium

**C. Forecasts to track**

- None.

**D. Comment**

- An official release, so there is no rule in it; the gauge is an idea built from ten data points.
- Ten auctions in eleven days are far too few to test; collect at least two years.

---

### Video 22: The Wisdom of 100 Strategies: Using Aggregate TAA Allocation as a Trading Signal | Allocate Smartly (article) | https://allocatesmartly.com/the-wisdom-of-100-strategies-using-aggregate-taa-allocation-as-a-trading-signal/

Useful: PARTLY

**A. Key points**

1. Aggregate allocation of about 100 tactical asset allocation strategies can be used as one trading signal.
2. Slower trading (monthly or twice a month) worked better than faster trading because of trading costs.

**B. Rules**

**Rule 22.1: Follow the average allocation of many tactical strategies, rebalanced monthly or twice a month**

- Type: investing
- Market: Global asset-class ETFs
- Timeframe: Monthly or semi-monthly
- Entry: Hold each asset at the average weight given by all strategies
- Stop: not applicable
- Exit: At the next rebalance
- Conditions: Do not rebalance more often; costs remove the gain
- Data needed: Signals of many TAA strategies; ETF prices and costs
- Testable: partly
- Claim: Slower cadence is more effective after costs; performance number not given
- Clarity: medium

**C. Forecasts to track**

- None.

**D. Comment**

- Useful principle for your own tests: combine several signals and trade slowly.
- The notes marked it 'not useful', but the cadence finding is a testable claim.

---

### Video 23: India bonds tumble as Brent tops $95 per barrel, RBI flags food inflation risks | ET Markets (article) | https://economictimes.indiatimes.com/markets/bonds/india-bonds-tumble-as-brent-tops-95-per-barrel-rbi-flags-food-inflation-risks/articleshow/136179562.cms

Useful: PARTLY

**A. Key points**

1. Brent above $95 after attacks on Saudi refineries: the 6.94% 2036 bond yield rose to 7.2125%.
2. Retail inflation above the 6% upper limit; cereal and pulse prices rising after weak rains. A rise of 25 bps or more was expected.
3. OIS: 2-year up 6 bps to 6.45%, 5-year up 6 bps to 6.44%.

**B. Rules**

**Rule 23.1: Oil + inflation = shorten bond duration**

- Type: macro
- Market: Indian government bonds, gilt and long-duration funds
- Timeframe: Days to weeks
- Entry: Move from long to short duration when Brent closes above $95 AND the latest CPI is above 6%
- Stop: Back to normal if the 10-year yield falls below its level on the signal day (analyst's test form)
- Exit: Brent closes back below $95, or the RBI signals a pause
- Conditions: Both conditions together
- Data needed: Brent, CPI, 10-year yield
- Testable: yes
- Claim: Yield rose to 7.2125% on the event
- Clarity: medium

**Rule 23.2: OIS jump: pay fixed when the 2-year rate rises 6 bps or more in a day**

- Type: macro
- Market: Overnight index swaps (institutions only)
- Timeframe: Days
- Entry: 2-year OIS up 6 bps or more on a day when crude rises
- Stop: Reversal of the move; number not given
- Exit: After the policy announcement
- Conditions: Brent above $95
- Data needed: OIS daily history
- Testable: yes
- Claim: One day: +6 bps in both 2-year and 5-year
- Clarity: medium

**C. Forecasts to track**

- RBI rise of 25 bps or more at the December 2026 meeting. Outcome in this packet: 50 bps (V32).

**D. Comment**

- The direction of the logic is sound, but $95 is just that day's price, not a tested threshold. Test a 1-month percentage rise as well.
- 'Receiving-side reversal' in the notes simply means paying fixed. Retail traders cannot trade OIS.

---

### Video 24: Market Trading Guide: Voltas, Gabriel India among 5 stocks to buy on Wednesday for good returns | ET Markets (article) | https://economictimes.indiatimes.com/markets/stocks/news/market-trading-guide-voltas-gabriel-india-among-5-stocks-to-buy-on-wednesday-for-good-returns/slideshow/136566622.cms

Useful: YES

**A. Key points**

1. Five stock calls for a Wednesday (exact date not in the file). Reward-to-risk is calculated from the top of each entry range.

**B. Rules**

**Rule 24.1: Gabriel India: rebound from support with a close near the day's high**

- Type: swing
- Market: Gabriel India
- Timeframe: Daily
- Entry: Rs 1515-1520
- Stop: Rs 1455
- Exit: Rs 1636 (reward:risk 1.8)
- Conditions: Bounce from the Rs 1420-1440 zone; strong bullish candle closing near its high
- Data needed: Daily OHLC
- Testable: yes
- Claim: None
- Clarity: high

**Rule 24.2: Voltas: recovery with higher highs and higher lows**

- Type: swing
- Market: Voltas
- Timeframe: Daily
- Entry: Rs 1250-1255
- Stop: Rs 1200
- Exit: Rs 1350 (reward:risk 1.7)
- Conditions: Recovery from lows near Rs 930-950
- Data needed: Daily OHLC
- Testable: yes
- Claim: None
- Clarity: high

**Rule 24.3: LTM: symmetrical triangle breakout**

- Type: swing
- Market: LTM
- Timeframe: Daily
- Entry: Rs 4470
- Stop: Rs 4250
- Exit: Rs 4920 (reward:risk 2.0)
- Conditions: Breakout with good volume, close above the 200 EMA, RSI above 60 (60.98)
- Data needed: Daily OHLCV
- Testable: yes
- Claim: None
- Clarity: high

**Rule 24.4: Syngene: range breakout above the upper Bollinger Band**

- Type: swing
- Market: Syngene
- Timeframe: Daily
- Entry: Rs 467
- Stop: Rs 444
- Exit: Rs 515 (reward:risk 2.1)
- Conditions: Above Rs 461 resistance with volume, above the upper Bollinger Band and the 100 and 200 EMA
- Data needed: Daily OHLCV
- Testable: yes
- Claim: None
- Clarity: high

**Rule 24.5: Bank of India: range breakout with Supertrend and MACD**

- Type: swing
- Market: Bank of India
- Timeframe: Daily
- Entry: Rs 175
- Stop: Rs 167
- Exit: Rs 192 (reward:risk 2.1)
- Conditions: Rising volume, Supertrend up, MACD above signal with green histogram
- Data needed: Daily OHLCV
- Testable: yes
- Claim: None
- Clarity: high

**Rule 24.6: General version: daily breakout + 200 EMA + RSI above 60 (analyst's test form)**

- Type: swing
- Market: NSE liquid stocks
- Timeframe: Daily
- Entry: Close above the 20-day high, above the 200 EMA, RSI(14) above 60, volume above 1.5 times its 20-day average
- Stop: 5% below entry
- Exit: 10% above entry
- Conditions: All conditions on the same day
- Data needed: Daily OHLCV
- Testable: yes
- Claim: Built from the LTM and Syngene conditions
- Clarity: high

**C. Forecasts to track**

- Targets: Gabriel 1636, Voltas 1350, LTM 4920, Syngene 515, Bank of India 192. Time limit not given.

**D. Comment**

- All five aim for roughly 5% risk and 8-10% gain, so the general version can be back-tested as one rule.
- The notes expand LTM as L&T Technology Services. LTM is more likely LTIMindtree; check the symbol first.
- Voltas is bought about 32% above its low, so the setup is late.

---

### Video 25: Result of the Second Overnight Variable Rate Repo (VRR) auction held on November 30, 2026 | RBI press releases (article) | https://www.rbi.org.in/scripts/BS_PressReleaseDisplay.aspx?prid=64068

Useful: PARTLY

**A. Key points**

1. 30 Nov 2026: second overnight VRR auction. Amount offered Rs 75,000 crore; bids Rs 87,284 crore; bid-to-offer ratio 1.16.
2. Cut-off rate 5.52%, weighted average 5.65%. Partial allotment at the cut-off: 72.96%.

**B. Rules**

No separate rule.

**C. Forecasts to track**

- None.

**D. Comment**

- Moderate demand for cash. Data point for Rule 21.1; not a trade by itself.

---

### Video 26: Bowman, Modernizing the Regulatory and Supervisory Landscape | Fed speeches (article) | https://www.federalreserve.gov/newsevents/speech/bowman20261006a.htm

Useful: NO - Fed speech on bank supervision and regulation; no market rule.

---

### Video 27: Sensex zooms 1200 pts intraday as bank stocks, record FII flows drive gains | Business Standard markets (article) | https://www.business-standard.com/markets/news/sensex-zooms-900pts-intraday-as-bank-stocks-record-fii-inflows-drive-gains-126113000227_1.html

Useful: PARTLY

**A. Key points**

1. Nifty view (Kotak Neo): positive above 25,500. Above 26,000, targets 26,200-26,300. A decisive close above 26,300 opens 27,000.
2. Below 25,500: fall to 25,300-25,100, which is also described as a buying area for positional traders.
3. Banks led: Nifty Bank +2.7%, ICICI Bank +5.75%, Federal Bank +4.9%, SBI +3.6%, HDFC Bank +2%. Record FII inflow of Rs 1.54 trillion in November.

**B. Rules**

**Rule 27.1: Nifty long above 25,500**

- Type: swing
- Market: Nifty 50
- Timeframe: Daily
- Entry: While Nifty holds above 25,500; exact trigger number not given
- Stop: Daily close below 25,500
- Exit: 26,000, then 26,200-26,300
- Conditions: None
- Data needed: Nifty daily OHLC
- Testable: yes
- Claim: None
- Clarity: medium

**Rule 27.2: Nifty breakout above 26,300**

- Type: swing
- Market: Nifty 50
- Timeframe: Daily
- Entry: Daily close above 26,300; 'decisive' number not given (test: 0.3% above)
- Stop: Close back below 26,300 (analyst's test form)
- Exit: 27,000
- Conditions: None
- Data needed: Nifty daily OHLC
- Testable: yes
- Claim: None
- Clarity: medium

**Rule 27.3: Nifty breakdown below 25,500**

- Type: swing
- Market: Nifty 50
- Timeframe: Daily
- Entry: Daily close below 25,500: short
- Stop: Close back above 25,500
- Exit: 25,300-25,100
- Conditions: Book at the target; do not stay short
- Data needed: Nifty daily OHLC
- Testable: yes
- Claim: None
- Clarity: medium

**Rule 27.4: Nifty dip purchase at 25,300-25,100**

- Type: positional
- Market: Nifty 50
- Timeframe: Daily
- Entry: Reversal close inside 25,100-25,300 (analyst's test form)
- Stop: Close below 25,100 (analyst's test form)
- Exit: 25,500 (analyst's test form)
- Conditions: 'If structure remains intact'; definition number not given
- Data needed: Nifty daily OHLC
- Testable: partly
- Claim: None
- Clarity: low

**Rule 27.5: Record FII month: momentum follow-through**

- Type: macro
- Market: Nifty 50 and Bank Nifty
- Timeframe: Monthly
- Entry: After a month of record FII buying, hold Nifty for the next 1 and 3 months (analyst's test form)
- Stop: not applicable
- Exit: Time exit
- Conditions: Record = highest monthly net inflow so far
- Data needed: Monthly FII data
- Testable: yes
- Claim: Rs 1.54 trillion in November 2026
- Clarity: medium

**C. Forecasts to track**

- 30 Nov 2026: Nifty 26,200-26,300 if above 26,000; 27,000 if it closes above 26,300; 25,300-25,100 if below 25,500.

**D. Comment**

- The notes merged a short and a dip purchase into one rule; split here because they are opposite trades.
- Levels are good for a few days only. The FII test is the part with lasting value.
- Later articles show Nifty's 20-day average at 25,650 and resistance at 25,850-26,000 on 11 Dec (V40), so the upside had not held.

---

### Video 28: Leading Today, Building for Tomorrow - Special address by Shri Swaminathan J, Deputy Governor at the Leadership Conference of Indian Bank in Chennai o | RBI speeches (article) | https://www.rbi.org.in/scripts/BS_SpeechesView.aspx?id=1587

Useful: NO - Speech on leadership and bank management; no market rule.

---

### Video 29: Market Pulse: Key triggers to watch before the December 10 trading session | CNBC-TV18 market (article) | https://www.cnbctv18.com/photos/market/market-pulse-key-triggers-to-watch-before-the-december-10-trading-session-20051753.htm

Useful: YES

**A. Key points**

1. SAIL offer for sale (OFS): floor Rs 148; base size Rs 2,140 crore; up to Rs 4,279 crore with the green-shoe option.
2. Mphasis block deal: Blackstone selling about 9% (1.74 crore shares) at a floor of Rs 2,390, up to 5.3% below the last close.
3. Fed raised 25 bps to 4-4.25% and pencilled in 50 bps more for 2027.
4. US CPI and jobless claims on Thursday at 7:00 pm IST.
5. Brent above $91, in a range of about $10 since mid-November.

**B. Rules**

**Rule 29.1: OFS pressure: buy near the floor once the offer ends**

- Type: swing
- Market: PSU stocks with an OFS (example: SAIL)
- Timeframe: 2-10 days (analyst's test form)
- Entry: Buy at or near the floor price during the offer, or on the first close above the floor after it ends
- Stop: Close 3% below the floor (analyst's test form)
- Exit: 5 or 10 trading days after the offer (analyst's test form)
- Conditions: Floor price at a discount to the last close
- Data needed: OFS history, floor prices, daily OHLC
- Testable: yes
- Claim: None
- Clarity: medium

**Rule 29.2: Block deal pressure: buy after the price steadies near the floor**

- Type: swing
- Market: Stocks with large private-equity or promoter block sales (example: Mphasis)
- Timeframe: Days
- Entry: Price holds above the deal floor for a full session (example floor: Rs 2,390)
- Stop: Close below the deal floor (analyst's test form)
- Exit: number not given
- Conditions: Stake about 9%, discount up to 5.3%
- Data needed: Block deal data, daily OHLC
- Testable: yes
- Claim: None
- Clarity: medium

**Rule 29.3: Fed rise plus hawkish path: be defensive**

- Type: macro
- Market: Global equities, high-beta technology
- Timeframe: Event day
- Entry: Reduce or short right after the announcement
- Stop: number not given
- Exit: After the market digests it; number not given
- Conditions: 25 bps rise and 50 bps more signalled
- Data needed: FOMC calendar, index intraday data
- Testable: yes
- Claim: None
- Clarity: low

**Rule 29.4: Brent steady above $91 with supply attacks: favour energy**

- Type: macro
- Market: Energy producers
- Timeframe: Days to weeks
- Entry: Long energy producers while Brent closes above $91
- Stop: number not given
- Exit: Tension eases or Brent returns inside its range
- Conditions: Supply-disruption news
- Data needed: Brent, energy index
- Testable: partly
- Claim: None
- Clarity: low

**C. Forecasts to track**

- Fed: a further 50 bps in 2027.
- US CPI: 10 Dec 2026, 7:00 pm IST.

**D. Comment**

- The event rules (OFS, block deal) are the best part: the dates and prices are public and repeat often.
- Corrections: an OFS has no 'listing', since the shares already trade. High crude hurts Indian oil marketing companies, so 'energy sector' must mean producers.
- The Fed short failed here: US indices fell up to 1.5% and then recovered (V53). V41 gives the opposite block-deal rule; test both.

---

### Video 30: PSU vs Private banks: Who is powering Nifty Bank's record-high rally after 5% surge? SBI, HDFC, AU, Canara target price | LiveMint markets (article) | https://www.livemint.com/market/stock-market-news/psu-vs-private-banks-who-is-powering-nifty-banks-record-high-rally-after-5-surge-sbi-hdfc-au-canara-target-price-11795255387777.html

Useful: PARTLY

**A. Key points**

1. Nifty Bank up about 16% in November, with an intraday high of 64,485 on 20 November.
2. Nifty PSU Bank up about 6.72% in 5 sessions; some PSU banks up to 21.11% in a month.
3. Nifty Private Bank up about 5.4% in 5 sessions.

**B. Rules**

**Rule 30.1: Bank momentum continuation after a 5-day surge**

- Type: swing
- Market: Nifty Bank, PSU and private bank stocks
- Timeframe: Daily
- Entry: After a 5-day gain of 5% or more with a 1-month gain near 16%, buy the first pullback to the 5-day or 10-day average (analyst's test form)
- Stop: Below the recent swing low
- Exit: Trend exhaustion; number not given (test: close below the 20-day average)
- Conditions: Both gain conditions true
- Data needed: Daily OHLC
- Testable: yes
- Claim: None
- Clarity: medium

**C. Forecasts to track**

- None.

**D. Comment**

- Thresholds were taken from what had just happened, so they are fitted to one case. Test 5-day gains of 3%, 5% and 7%.
- On 10 Dec another article expected a pullback of Nifty Bank towards 60,000 (V41), which shows the risk of chasing.

---

### Video 31: Jio Platforms gets another bullish call as CLSA sees 25% upside; check price target | CNBC-TV18 market (article) | https://www.cnbctv18.com/market/jio-platforms-share-price-clsa-sees-25-upside-target-returns-cash-flow-debt-free-returns-20048350.htm

Useful: PARTLY

**A. Key points**

1. CLSA started coverage of Jio Platforms: Outperform, target Rs 1,750, about 25% above the Rs 1,403 close.
2. Expected through FY29: revenue and EBITDA growth of 15-17% a year; free cash flow yield of 6%.
3. 15 analysts: 13 Buy, 2 Hold, 0 Sell; average 12-month target Rs 1,586.60 (about 13% upside).

**B. Rules**

**Rule 31.1: Broker initiation with more than 20% upside and free cash flow yield above 5%**

- Type: positional
- Market: Large-cap stocks (example: Jio Platforms)
- Timeframe: 12 months
- Entry: Buy near the price at initiation (about Rs 1,400)
- Stop: number not given
- Exit: Average target Rs 1,586.60 or the CLSA target Rs 1,750
- Conditions: Outperform rating, upside above 20%, projected FCF yield above 5%
- Data needed: Broker initiation history, FCF data, prices
- Testable: partly
- Claim: 25% upside (one broker); 13% (average)
- Clarity: medium

**C. Forecasts to track**

- Jio Platforms: Rs 1,750 (CLSA) and Rs 1,586.60 (average), 12 months from December 2026.

**D. Comment**

- A clean event to test: returns 1, 3 and 12 months after initiation, compared with the index.
- With 13 of 15 already at Buy, good news may be priced in. Broker targets are opinions, not evidence.

---

### Video 32: RBI's first outsized rate hike in 4 years drags Indian bonds lower | ET Markets (article) | https://economictimes.indiatimes.com/markets/bonds/rbis-first-outsized-rate-hike-in-4-years-drags-indian-bonds-lower/articleshow/136442114.cms

Useful: PARTLY

**A. Key points**

1. First outsized RBI rise in 4 years: 50 bps, repo rate to 6%. Headline inflation above 6%; guidance left open for more.
2. OIS: 1-year up 7 bps to 6.66%, 2-year up 8 bps to 6.57%. Bonds fell.

**B. Rules**

**Rule 32.1: Rate surprise: short-end rates move on the surprise, not the decision**

- Type: macro
- Market: Short-term OIS, bonds, rate-sensitive stocks
- Timeframe: Event day
- Entry: Surprise = actual rise minus consensus; if 25 bps or more, expect bonds to fall that day
- Stop: number not given
- Exit: End of day (analyst's test form)
- Conditions: Measure against consensus
- Data needed: RBI decisions, consensus polls, yields
- Testable: yes
- Claim: 50 bps surprise: 1-year OIS +7 bps, 2-year +8 bps
- Clarity: medium

**C. Forecasts to track**

- More RBI rises are possible after December 2026; size and date number not given.

**D. Comment**

- The notes called it not useful; the surprise reaction is a testable event.
- One event only. The 7-8 bps move is small compared with a 25 bps surprise, so much was already priced in.

---

### Video 33: What’s Next for Capitalmind Momentum? The Flexi Cap Path | Capitalmind (article) | https://premium.capitalmind.in/2025/08/whats-next-for-capitalmind-momentum-the-flexi-cap-path/

Useful: PARTLY

**A. Key points**

1. Momentum framework with exceptions: in specific market conditions it moves to other factors such as Quality, Low Volatility and Value. Back-test 2007 to June 2025; results not in the text.
2. High-turnover momentum gains are mostly short-term (under 12 months). Short-term capital gains tax rose from 15% to 20% in 2024.

**B. Rules**

**Rule 33.1: Momentum with a switch to Quality, Low Volatility or Value**

- Type: investing
- Market: Indian flexi-cap stocks
- Timeframe: Monthly (analyst's test form)
- Entry: Hold a momentum portfolio; switch factor in defined market conditions (number not given; test: Nifty 500 below its 200-day average)
- Stop: not applicable
- Exit: Switch back when the condition ends
- Conditions: Compare with pure momentum
- Data needed: NSE factor index history from 2007
- Testable: yes
- Claim: Back-test covers 2007 to June 2025; result number not given
- Clarity: medium

**Rule 33.2: Test momentum after tax**

- Type: investing
- Market: Indian stocks
- Timeframe: Yearly
- Entry: Deduct 20% from gains held under 12 months when comparing direct momentum with a fund
- Stop: not applicable
- Exit: not applicable
- Conditions: A fund does not pay this tax on its own internal trades; the investor pays on redemption
- Data needed: Trade log, tax rates
- Testable: yes
- Claim: STCG rose from 15% to 20%
- Clarity: high

**C. Forecasts to track**

- None.

**D. Comment**

- The tax point is often missed and can decide whether a high-turnover strategy is worth running yourself.
- The switch condition is not disclosed, so the published result cannot be copied exactly.

---

### Video 34: US Fed meeting: What FOMC rate outcome means for Sensex, Nifty, gold, silver rates in India? Check targets, stop-loss | LiveMint markets (article) | https://www.livemint.com/market/stock-market-news/us-fed-meeting-what-fomc-rate-outcome-means-for-sensex-nifty-gold-silver-rates-in-india-check-targets-stoploss-11796837085359.html

Useful: PARTLY

**A. Key points**

1. Fed rise of 25 bps to 4-4.25%, at least two more projected for 2027.
2. Nifty support 25,900; Sensex support near 84,300.
3. MCX gold: immediate support Rs 1,23,000, major support Rs 1,20,000 per 10 g. Spot gold level quoted as a target: $3,750.
4. MCX silver: pressure towards Rs 1,45,000 per kg. Spot silver support $42, then $39.
5. A hawkish Fed can bring profit-booking in banks, autos and real estate.

**B. Rules**

**Rule 34.1: Nifty dip purchase at 25,900**

- Type: swing
- Market: Nifty 50
- Timeframe: Daily
- Entry: Reversal close within 0.3% of 25,900 (analyst's test form)
- Stop: Daily close below 25,900
- Exit: number not given
- Conditions: Market steadies after the Fed
- Data needed: Nifty daily OHLC
- Testable: yes
- Claim: None
- Clarity: medium

**Rule 34.2: Sensex dip purchase at 84,300**

- Type: swing
- Market: Sensex
- Timeframe: Daily
- Entry: Reversal close near 84,300 (analyst's test form)
- Stop: Decisive close below 84,300
- Exit: number not given
- Conditions: Same as above
- Data needed: Sensex daily OHLC
- Testable: yes
- Claim: None
- Clarity: medium

**Rule 34.3: MCX gold: buy at support, stand aside below major support**

- Type: swing
- Market: MCX gold
- Timeframe: Daily
- Entry: Reversal near Rs 1,23,000
- Stop: Below Rs 1,20,000
- Exit: number not given
- Conditions: Do not buy fresh below Rs 1,20,000
- Data needed: MCX gold daily OHLC
- Testable: yes
- Claim: None
- Clarity: medium

**Rule 34.4: Silver weakness towards support**

- Type: swing
- Market: MCX and spot silver
- Timeframe: Daily
- Entry: Short on a close below $42 (notes say short near Rs 1,45,000; see comment)
- Stop: Back above $42 (analyst's test form)
- Exit: $39
- Conditions: None
- Data needed: Silver daily OHLC
- Testable: yes
- Claim: None
- Clarity: low

**C. Forecasts to track**

- 9 Dec 2026 (date read from the article's web address): Nifty support 25,900, Sensex 84,300, gold $3,750, silver $42 then $39.

**D. Comment**

- Errors in the notes: they link the buys to a Fed 'pause', but the Fed raised rates and projected more; and $3,750 is a target, not a buying price.
- Shorting silver at Rs 1,45,000, which is itself the expected support, is illogical; rewritten as a break of $42.
- Silver moved the other way, above $47 after the Fed (V53). Two days later, Nifty's support was quoted lower, at 25,500-25,650 (V40).

---

### Video 35: Client margin reporting schedule for December 2026 Electronic Gold Receipts Segment | BSE notices (article) | https://www.bseindia.com/downloads/UploadDocs/Notices/20261130-5/20261130-5.pdf

Useful: NO - Exchange notice on margin reporting for Electronic Gold Receipts (trade date 1 Dec 2026, last reporting date 8 Dec 2026); no market use.

---

### Video 36: Result of the 4-day Variable Rate Repo (VRR) auction held on November 23, 2026 | RBI press releases (article) | https://www.rbi.org.in/scripts/BS_PressReleaseDisplay.aspx?prid=64020

Useful: PARTLY

**A. Key points**

1. 23 Nov 2026: 4-day VRR auction. Amount offered Rs 50,000 crore; bids Rs 151,982 crore; bid-to-offer ratio 3.04.
2. Cut-off rate 5.62%, weighted average 5.63%. Partial allotment at the cut-off: 86.98%.

**B. Rules**

No separate rule.

**C. Forecasts to track**

- None.

**D. Comment**

- Strong demand for cash. Data point for Rule 21.1; not a trade by itself.

---

### Video 37: India bonds steady as traders await Fed decision | ET Markets (article) | https://economictimes.indiatimes.com/markets/bonds/india-bonds-steady-as-traders-await-fed-decision/articleshow/136518768.cms

Useful: PARTLY

**A. Key points**

1. Before the Fed: 25 bps expected, 50 bps bets removed after weak data.
2. 6.94% 2036 bond yield 7.3094%. US 10-year 5.02%, down from 5.11% intraday.
3. State bond sale of about Rs 320 billion on Tuesday; new 10-year central bond on Friday.
4. Repo rate 6%. Terminal rate forecasts 6.25-6.50%; Deutsche Bank 6.25% by April 2027, with 6.40% not ruled out.
5. OIS: 2-year 6.55%, 5-year 6.53%, both up 1.5 bps.

**B. Rules**

**Rule 37.1: Heavy bond supply week: yields firm before the sale**

- Type: macro
- Market: Indian government bonds
- Timeframe: Week of the auction
- Entry: Expect weak bonds before the sale when state supply is Rs 320 billion or more in a day; test yield change from 2 days before to the auction
- Stop: number not given
- Exit: Reverse 2 days after the auction (analyst's test form)
- Conditions: New 10-year bond issued in the same week
- Data needed: Auction calendar, 10-year yield
- Testable: yes
- Claim: None
- Clarity: medium

**Rule 37.2: Terminal-rate gap: add duration when the market prices in more than the forecasters**

- Type: macro
- Market: Indian bonds, gilt funds
- Timeframe: Months
- Entry: Add duration when the 1-year or 2-year OIS is clearly above the highest forecast terminal rate (6.50%) (analyst's test form)
- Stop: number not given
- Exit: When the gap closes
- Conditions: OIS 6.55% against forecasts of 6.25-6.50%
- Data needed: OIS, economist polls
- Testable: partly
- Claim: None
- Clarity: low

**C. Forecasts to track**

- RBI terminal rate 6.25-6.50%; Deutsche Bank: 6.25% by April 2027.

**D. Comment**

- The notes turned news into 'monitor' statements without a trade. Two testable versions are given above.
- OIS includes a risk premium, so a small gap is not a signal.

---

### Video 38: View option strategy charts on Sensibull | Zerodha Z-Connect (article) | https://zerodha.com/z-connect/business-updates/view-option-strategy-charts-on-sensibull

Useful: NO - User comments on a charting feature; no rule.

---

### Video 39: Gold eases as firm dollar, Fed-hike bets weigh | ET Markets (article) | https://economictimes.indiatimes.com/markets/commodities/news/gold-eases-as-firm-dollar-fed-hike-bets-weigh/articleshow/136311265.cms

Useful: YES

**A. Key points**

1. Spot gold $3,611.49, down 0.4% on the day; down 6.4% in November.
2. Dollar at a 20-month high. US banks took nearly $65 billion from the Fed's Standing Repo Facility at month-end.
3. Fed pricing: 92% for 25 bps, 8% for 50 bps. A Bank of Japan rise was likely in mid-December.

**B. Rules**

**Rule 39.1: Avoid gold longs: dollar at a 20-month high and Fed rise priced above 90%**

- Type: swing
- Market: Gold (XAUUSD, MCX)
- Timeframe: Daily
- Entry: No new longs, or reduce, while DXY is at a 20-month high AND the priced probability of a Fed rise is above 90%
- Stop: number not given
- Exit: When the dollar or rates steady; number not given
- Conditions: Both conditions true
- Data needed: DXY, FedWatch history, gold
- Testable: yes
- Claim: Gold fell 6.4% in November 2026
- Clarity: high

**Rule 39.2: Opposite test: buy gold when a Fed rise is over 90% priced, hold through the decision (analyst's test form)**

- Type: swing
- Market: Gold (XAUUSD, MCX)
- Timeframe: Daily
- Entry: Buy at the close before the Fed decision when the probability is above 90%
- Stop: 1 x daily ATR below entry
- Exit: Close of the day after the decision
- Conditions: No larger rise and no strongly hawkish surprise
- Data needed: FOMC calendar, FedWatch, gold
- Testable: yes
- Claim: Gold rose up to 2% overnight after the December 2026 rise (V53)
- Clarity: high

**C. Forecasts to track**

- Fed 25 bps in December 2026 (92%): happened (V53).
- Bank of Japan rise in mid-December 2026: check.

**D. Comment**

- The avoid-longs rule describes the past month. After the event gold went to about $3,850 (V53), so the fear was already in the price.
- Testing both rules on every Fed rise will show which effect is real.

---

### Video 40: Stock market outlook today, 11 Dec:Sensex, Nifty prediction-DJIA, S&P, NASDAQ, GIFT Nifty, Kospi, Nikkei, Taiwan cues | LiveMint markets (article) | https://www.livemint.com/market/stock-market-news/stock-market-outlook-today-11-dec-sensex-nifty-prediction-djia-s-p-nasdaq-gift-nifty-kospi-nikkei-taiwan-cue-11796949395038.html

Useful: PARTLY

**A. Key points**

1. Nifty support 25,500-25,600; immediate support 25,650, which is the 20-day average.
2. A close below 25,650 or 25,500 can bring 25,300. Buy dips while above 25,300.
3. Resistance 25,850-26,000; a sustained close above 26,000 is needed for momentum.
4. Sensex must hold 83,000-83,300; above 84,000-84,500 turns bullish.
5. No aggressive contrary bets during broad mid- and small-cap falls.

**B. Rules**

**Rule 40.1: Nifty short on a close below the 20-day average**

- Type: swing
- Market: Nifty 50
- Timeframe: Daily
- Entry: Daily close below 25,650 (20-day average); conservative: below 25,500
- Stop: Back above the 20-day average
- Exit: 25,300
- Conditions: None
- Data needed: Nifty daily OHLC
- Testable: yes
- Claim: None
- Clarity: high

**Rule 40.2: Nifty dip purchase above 25,300**

- Type: swing
- Market: Nifty 50
- Timeframe: Daily
- Entry: Reversal close between 25,300 and 25,500 (analyst's test form)
- Stop: Close below 25,300
- Exit: 26,000
- Conditions: Valid until 26,000 is crossed
- Data needed: Nifty daily OHLC
- Testable: yes
- Claim: None
- Clarity: medium

**Rule 40.3: Sensex breakout above 84,500**

- Type: swing
- Market: Sensex
- Timeframe: Daily
- Entry: Daily close above 84,500 (zone 84,000-84,500)
- Stop: Below 83,000
- Exit: number not given
- Conditions: Must hold above 83,000-83,300 first
- Data needed: Sensex daily OHLC
- Testable: yes
- Claim: None
- Clarity: medium

**C. Forecasts to track**

- 11 Dec 2026 (date in title): 25,300 if below 25,500; momentum only above 26,000.

**D. Comment**

- The short and the dip purchase overlap between 25,300 and 25,650. Use one only, decided beforehand.
- Short from 25,500 to 25,300 with a stop at 25,650 risks 150 to make 200 points: a thin reward.

---

### Video 41: Sensex, Nifty end nearly flat on weekly expiry: 5 factors that drove Dalal Street today | CNBC-TV18 market (article) | https://www.cnbctv18.com/market/sensex-nifty-end-nearly-flat-on-weekly-expiry-5-factors-that-drove-dalal-street-today-20050616.htm

Useful: YES

**A. Key points**

1. Nifty correction is confirmed by a daily close below 25,400; targets 24,400, then 23,600.
2. Pullback areas: Reliance near Rs 1,275; HDFC about Rs 100 lower; Nifty Bank towards 60,000.
3. Links seen that day: gold up helps Titan, Muthoot and Manappuram; copper recovery lifts cable stocks such as KEI; defence stocks rose up to 10% on army order wins.
4. Large block deals hurt: Adani Power and Anthem Biosciences fell 6% to nearly 8%.
5. PI Industries rose after its client Kumiai raised guidance.
6. Next leaders expected: IT and real estate.

**B. Rules**

**Rule 41.1: Nifty correction below 25,400**

- Type: positional
- Market: Nifty 50
- Timeframe: Daily
- Entry: Daily close below 25,400: short or hedge
- Stop: Close back above 25,400 (analyst's test form)
- Exit: 24,400, then 23,600
- Conditions: None
- Data needed: Nifty daily OHLC
- Testable: yes
- Claim: None
- Clarity: high

**Rule 41.2: Reliance pullback purchase**

- Type: positional
- Market: Reliance Industries
- Timeframe: Daily
- Entry: Near Rs 1,275
- Stop: number not given
- Exit: number not given
- Conditions: Pullback only
- Data needed: Daily OHLC
- Testable: partly
- Claim: None
- Clarity: medium

**Rule 41.3: Nifty Bank pullback purchase**

- Type: positional
- Market: Nifty Bank
- Timeframe: Daily
- Entry: Near 60,000
- Stop: number not given
- Exit: number not given
- Conditions: Pullback only
- Data needed: Daily OHLC
- Testable: partly
- Claim: None
- Clarity: medium

**Rule 41.4: Defence order-win momentum**

- Type: swing
- Market: Bharat Forge, Data Patterns, BEL
- Timeframe: Days
- Entry: Buy on the order announcement; test next-day open
- Stop: number not given
- Exit: number not given (test: 5 and 20 days)
- Conditions: Order value at least 5% of yearly revenue (analyst's test form)
- Data needed: Exchange filings, daily OHLC
- Testable: yes
- Claim: Up to 10% on the day
- Clarity: medium

**Rule 41.5: Block-deal day weakness: avoid or short**

- Type: swing
- Market: Stocks with large block deals
- Timeframe: Days
- Entry: Short or avoid on the deal day
- Stop: number not given
- Exit: number not given (test: 1, 5 and 10 days)
- Conditions: Compare with the purchase rule in V29
- Data needed: Block deal data, daily OHLC
- Testable: yes
- Claim: Falls of 6% to nearly 8%
- Clarity: medium

**Rule 41.6: Gold up: buy gold lenders and jewellers**

- Type: swing
- Market: Titan, Muthoot Finance, Manappuram Finance
- Timeframe: Days
- Entry: Buy when gold rises strongly; threshold number not given (test: +2% in a day)
- Stop: number not given
- Exit: number not given (test: 5 days)
- Conditions: None
- Data needed: Gold and stock daily data
- Testable: yes
- Claim: Same-day gains only
- Clarity: low

**Rule 41.7: Copper recovery: buy cable makers**

- Type: swing
- Market: KEI Industries and peers
- Timeframe: Days
- Entry: Buy when copper recovers; threshold number not given
- Stop: number not given
- Exit: number not given
- Conditions: None
- Data needed: Copper and stock daily data
- Testable: partly
- Claim: Same-day gains only
- Clarity: low

**Rule 41.8: Client raises guidance: buy the supplier**

- Type: swing
- Market: Export suppliers (example: PI Industries after Kumiai)
- Timeframe: Days to weeks
- Entry: Buy on the client's guidance increase
- Stop: number not given
- Exit: number not given (test: 20 days)
- Conditions: Client is a large share of sales; number not given
- Data needed: Client results, stock data
- Testable: partly
- Claim: One event
- Clarity: medium

**C. Forecasts to track**

- 10 Dec 2026 (date not in the file; inferred from the weekly expiry article and the Fed timing): below 25,400, targets 24,400 and 23,600. Next leaders: IT and real estate.

**D. Comment**

- Best new idea: supplier follows client guidance. It is a slow, public signal that few people track.
- The gold and cable links are same-day moves; they help only if the stocks move later than the commodity.
- The short target of 24,400 needs a stop; none was given.

---

### Video 42: Result of the Overnight Variable Rate Repo (VRR) auction held on November 25, 2026 | RBI press releases (article) | https://www.rbi.org.in/scripts/BS_PressReleaseDisplay.aspx?prid=64035

Useful: PARTLY

**A. Key points**

1. 25 Nov 2026: overnight VRR auction. Amount offered Rs 50,000 crore; bids Rs 162,017 crore; bid-to-offer ratio 3.24.
2. Cut-off rate 5.66%, weighted average 5.67%. Partial allotment at the cut-off: 50.55%.

**B. Rules**

No separate rule.

**C. Forecasts to track**

- None.

**D. Comment**

- Strong demand for cash. Data point for Rule 21.1; not a trade by itself.

---

### Video 43: The Customer at the Centre: Building a Responsible, Resilient and Sustainable Microfinance Sector - Keynote address [1] delivered by Shri Shirish Chan | RBI speeches (article) | https://www.rbi.org.in/scripts/BS_SpeechesView.aspx?id=1590

Useful: NO - Speech on microfinance regulation; no market rule.

---

### Video 44: Result of the Second Overnight Variable Rate Repo (VRR) auction held on November 26, 2026 | RBI press releases (article) | https://www.rbi.org.in/scripts/BS_PressReleaseDisplay.aspx?prid=64047

Useful: PARTLY

**A. Key points**

1. 26 Nov 2026: second overnight VRR auction. Amount offered Rs 50,000 crore; bids Rs 45,731 crore; bid-to-offer ratio 0.91.
2. Cut-off rate 5.51%, weighted average 5.65%. Partial allotment at the cut-off: NA.

**B. Rules**

No separate rule.

**C. Forecasts to track**

- None.

**D. Comment**

- Bids were below the amount offered: cash demand had eased by this auction. Data point for Rule 21.1; not a trade by itself.

---

### Video 45: Atul Suri targets 30,800 for Nifty, expects banks and pharma to lead gains | CNBC-TV18 market (article) | https://www.cnbctv18.com/market/atul-suri-targets-30800-for-nifty-expects-banks-and-pharma-to-lead-gains-20049838.htm

Useful: YES

**A. Key points**

1. Nifty target 30,800 after a breakout from a 22,000-26,000 range that lasted 2 to 2.5 years.
2. Expected leaders: banks, PSU banks, financials, pharma, real estate, capital markets, media, hospitals, travel, large-cap IT.
3. Pharma broke out before the broader market. Bank Nifty is above its previous highs.
4. Brent expected to cool towards $70. Gold and silver seen in a corrective phase.
5. Choosing the right sector is said to be 70-80% of the work.

**B. Rules**

**Rule 45.1: Multi-year range breakout**

- Type: positional
- Market: Nifty 50
- Timeframe: Weekly/monthly
- Entry: Monthly close above 26,000 (top of the 22,000-26,000 range)
- Stop: number not given (test: monthly close back below 26,000)
- Exit: 30,800
- Conditions: Range has lasted 2 to 2.5 years
- Data needed: Nifty monthly OHLC
- Testable: yes
- Claim: Target 30,800
- Clarity: high

**Rule 45.2: Bank Nifty above previous high = strength**

- Type: positional
- Market: Bank Nifty and leading banks
- Timeframe: Daily/weekly
- Entry: Close above the previous swing high
- Stop: number not given
- Exit: Trailing stop; number not given
- Conditions: Nifty still below its own high (analyst's test form)
- Data needed: Daily OHLC
- Testable: yes
- Claim: None
- Clarity: medium

**Rule 45.3: Early-breakout sectors lead the next rally**

- Type: positional
- Market: NSE sector indices
- Timeframe: Weekly
- Entry: Buy sectors that make a 52-week high while Nifty has not (analyst's test form)
- Stop: number not given
- Exit: Sector closes below its 20-week average (analyst's test form)
- Conditions: Rank weekly
- Data needed: Sector index history
- Testable: yes
- Claim: Sector choice is 70-80% of the work
- Clarity: medium

**C. Forecasts to track**

- Nifty 30,800; time frame number not given (December 2026 article).
- Brent towards $70; time frame number not given.

**D. Comment**

- The early-breakout sector rule is the strongest here: exact, weekly and testable on 15+ years of NSE data.
- Range height is 4,000 points, so the usual projection is 30,000; 30,800 needs about 18% from 26,000.
- On 11 Dec, 26,000 was still resistance (V40), so this breakout was not confirmed.

---

### Video 46: Crude oil crash of April2020: If you think 0 is the bottom, think again | TradingQnA (article) | https://tradingqna.com/t/crude-oil-crash-of-april2020-if-you-think-0-is-the-bottom-think-again/199749

Useful: NO - The notes describe a tax discussion that does not match the title (crude oil below zero, April 2020). No rule; only the title's warning that zero is not a floor for futures prices. Summarise again.

---

### Video 47: Result of the Second Overnight Variable Rate Repo (VRR) auction held on November 25, 2026 | RBI press releases (article) | https://www.rbi.org.in/scripts/BS_PressReleaseDisplay.aspx?prid=64038

Useful: PARTLY

**A. Key points**

1. 25 Nov 2026: second overnight VRR auction. Amount offered Rs 50,000 crore; bids Rs 75,246 crore; bid-to-offer ratio 1.5.
2. Cut-off rate 5.68%, weighted average 5.69%. Partial allotment at the cut-off: 86.37%.

**B. Rules**

No separate rule.

**C. Forecasts to track**

- None.

**D. Comment**

- Moderate demand for cash. Data point for Rule 21.1; not a trade by itself.

---

### Video 48: Looking to buy defence stocks? Phillip Capital picks HAL, BEL, BDL, GRSE as top bets; which stock offers 57% upside? | LiveMint markets (article) | https://www.livemint.com/market/stock-market-news/looking-to-buy-defence-stocks-phillipcapital-picks-hal-bel-bdl-grse-as-top-bets-which-stock-offers-57-upside-11796383617945.html

Useful: YES

**A. Key points**

1. Defence budget FY27 Rs 7.85 trillion; capital outlay Rs 2.19 trillion. Exports FY26 Rs 384.2 billion, up 63%.
2. Cochin Shipyard: target Rs 1,780 (57% upside); order book Rs 224 billion; revenue growth 14% a year FY26-29.
3. Mazagon Dock: Rs 2,070 (9%); P-75(I) submarine order of Rs 800-900 billion could take the book to about Rs 1 trillion.
4. GRSE: Rs 2,400 (8%); order book from Rs 130 billion to over Rs 448 billion with the Rs 323 billion corvette contract.
5. BDL: order book Rs 270 billion; revenue growth 35% a year; target number not given.
6. HAL: Buy, Rs 6,250 (15%); order book Rs 2.54 trillion. Data Patterns: Buy, Rs 5,120 (16.12%); order book Rs 17.4 billion, Q2 FY27 inflow Rs 9.5 billion.
7. Solar Industries: Neutral, Rs 21,000; Q2 revenue up 69%; defence order book Rs 176 billion.

**B. Rules**

**Rule 48.1: Defence sector overweight**

- Type: investing
- Market: Indian defence stocks
- Timeframe: Yearly
- Entry: Overweight when exports grow 60% or more and the defence budget exceeds Rs 7.8 trillion
- Stop: number not given
- Exit: Trim when orders slow or the budget is cut
- Conditions: Use growth in the budget, not an absolute number (analyst's test form)
- Data needed: Budget papers, export data
- Testable: partly
- Claim: Exports +63%
- Clarity: medium

**Rule 48.2: Order-book jump of 3 times or more**

- Type: positional
- Market: Defence and engineering stocks (example: GRSE)
- Timeframe: Months
- Entry: Buy when a contract lifts the order book to 3 times or more (Rs 130 to 448 billion)
- Stop: number not given
- Exit: Rs 2,400 (GRSE)
- Conditions: Contract signed, not only lowest bidder (analyst's test form)
- Data needed: Exchange filings, order books
- Testable: yes
- Claim: Target 8% above price
- Clarity: high

**Rule 48.3: Cochin Shipyard growth purchase**

- Type: investing
- Market: Cochin Shipyard
- Timeframe: To FY29
- Entry: Buy at market while the order book is above Rs 220 billion
- Stop: number not given
- Exit: Rs 1,780 or end of FY29
- Conditions: Revenue growth of 14% a year
- Data needed: Company reports
- Testable: partly
- Claim: 57% upside
- Clarity: medium

**Rule 48.4: Mazagon Dock: submarine contract trigger**

- Type: positional
- Market: Mazagon Dock
- Timeframe: Event
- Entry: Buy on the signing of P-75(I), Rs 800-900 billion
- Stop: number not given
- Exit: Rs 2,070
- Conditions: Order book to about Rs 1 trillion
- Data needed: Exchange filings
- Testable: yes
- Claim: Target 9% above price
- Clarity: medium

**Rule 48.5: BDL: high revenue growth**

- Type: investing
- Market: Bharat Dynamics
- Timeframe: FY26-29
- Entry: Buy while expected revenue growth is above 30% a year and the order book is at least Rs 270 billion
- Stop: number not given
- Exit: Revenue growth below 20%
- Conditions: Expected growth 35% a year
- Data needed: Company reports
- Testable: partly
- Claim: 35% a year growth
- Clarity: medium

**Rule 48.6: HAL and Data Patterns: broker target calls**

- Type: positional
- Market: HAL, Data Patterns
- Timeframe: 12 months (analyst's test form)
- Entry: Buy at market on 4 Dec 2026
- Stop: number not given
- Exit: HAL Rs 6,250; Data Patterns Rs 5,120
- Conditions: Buy ratings kept
- Data needed: Daily prices
- Testable: yes
- Claim: 15% and 16.12% upside
- Clarity: medium

**C. Forecasts to track**

- 4 Dec 2026 (date read from the article's web address): Cochin 1,780; Mazagon 2,070; GRSE 2,400; HAL 6,250; Data Patterns 5,120; Solar 21,000 (Neutral).

**D. Comment**

- The order-book jump rule can be tested across all NSE companies, not only defence.
- The 30% and 20% growth limits for BDL are not in the article summary; the note-maker appears to have added them.
- Low upside for GRSE and Mazagon (8-9%) suggests the contracts were already in the price.

---

### Video 49: Gold price forecast: FXEmpire sees potential rally towards ₹1.45 lakh/10 grams as bullion reclaims key average | LiveMint markets (article) | https://www.livemint.com/market/commodities/gold-price-forecast-fxempire-sees-potential-rally-towards-rs-1-45-lakh-10-grams-as-bullion-reclaims-key-average-11796460865014.html

Useful: YES

**A. Key points**

1. Gold closed back above its 20-day average on Friday after falling more than 2% intraday; recent low $3,426.
2. Measured move (CD leg = AB leg) gives $4,859.
3. Resistance $3,926 and the falling 50-day average near $3,954.
4. US payrolls fell 6,000 against an expected rise of 90,000.

**B. Rules**

**Rule 49.1: Gold back above the 20-day average after a fresh low**

- Type: swing
- Market: Gold (XAUUSD)
- Timeframe: Daily
- Entry: Daily close above the 20-day average within 10 days (analyst's test form) of a multi-month low
- Stop: Below the swing low ($3,426)
- Exit: First: 50-day average ($3,954). Second: $4,859
- Conditions: 50-day average still falling
- Data needed: Gold daily OHLC
- Testable: yes
- Claim: None
- Clarity: high

**Rule 49.2: Measured move target AB = CD**

- Type: swing
- Market: Gold (XAUUSD)
- Timeframe: Daily/weekly
- Entry: Use as a target only: length of the first upward leg added to the next swing low
- Stop: not applicable
- Exit: $4,859
- Conditions: Needs a completed A-B-C
- Data needed: Gold daily OHLC
- Testable: yes
- Claim: $4,859
- Clarity: medium

**Rule 49.3: Payroll miss: gold long**

- Type: intraday
- Market: Gold (XAUUSD)
- Timeframe: Event day
- Entry: Buy after the release when payrolls miss consensus by a wide margin (example: -6,000 against +90,000); margin number not given
- Stop: number not given
- Exit: number not given (test: end of day)
- Conditions: Rate-rise fears present before the release
- Data needed: Payroll history, consensus, 5-min gold
- Testable: yes
- Claim: Gold reversed a 2% fall that day
- Clarity: medium

**C. Forecasts to track**

- Gold $3,954, then $4,859; time frame number not given (article about 5 Dec 2026).

**D. Comment**

- The 20-day reclaim rule is exact and fits well as a daily-bias filter for XAUUSD.
- The Rs 1.45 lakh headline is a straight currency conversion. MCX gold trades about 14-15% above that (duty and other costs; based on V66 levels), so $4,859 would be nearer Rs 1.66 lakh.
- $4,859 is 42% above the low; treat the 50-day average as the realistic target.

---

### Video 50: ECB and Sveriges Riksbank conclude agreement for Sweden to join T2 | ECB press (article) | https://www.ecb.europa.eu//press/pr/date/2026/html/ecb.pr261125_1~6333a90f3a.en.html

Useful: NO - Sweden joining the T2 payment system; no market rule.

---

### Video 51: Carborundum Universal shares soar 15% on ₹1,200-cr Infineon deal, high volume: Should you buy Murugappa Group stock? | LiveMint markets (article) | https://www.livemint.com/market/stock-market-news/carborundum-universal-shares-soar-15-on-rs-1-200-cr-infineon-deal-high-volume-should-you-buy-murugappa-group-stock-11796966949346.html

Useful: YES

**A. Key points**

1. Carborundum Universal rose nearly 15% on 11 December after an Infineon silicon-carbide plan ($141 million, about Rs 1,200 crore).
2. Volume 35.32 lakh shares: about 17 times the one-week average and 5.2 times the two-week average.
3. Resistance Rs 1,180 (flat Ichimoku cloud), support Rs 1,100. Advice: wait for a decisive break.

**B. Rules**

**Rule 51.1: Carborundum: wait for a close above Rs 1,180**

- Type: swing
- Market: Carborundum Universal
- Timeframe: Daily
- Entry: Daily close above Rs 1,180
- Stop: Below Rs 1,100
- Exit: number not given
- Conditions: No trade between 1,100 and 1,180
- Data needed: Daily OHLC
- Testable: yes
- Claim: None
- Clarity: high

**Rule 51.2: News gap with extreme volume: wait for the break of the event-day high (analyst's test form)**

- Type: swing
- Market: NSE stocks
- Timeframe: Daily
- Entry: After a day of +10% or more with volume at least 5 times the two-week average, buy a close above that day's high within 10 days
- Stop: Event-day low
- Exit: 2 x risk, or 20 days
- Conditions: Corporate news on the same day
- Data needed: Daily OHLCV, news
- Testable: yes
- Claim: Event: +15%, volume 17x and 5.2x
- Clarity: high

**C. Forecasts to track**

- Break of Rs 1,180 or loss of Rs 1,100, from 11 Dec 2026.

**D. Comment**

- The general version is a good candidate: post-news drift with a volume filter.
- The stop at Rs 1,100 is about 7% below entry, so size must be small.

---

### Video 52: Result of the 3-day Variable Rate Repo (VRR) auction held on November 27, 2026 | RBI press releases (article) | https://www.rbi.org.in/scripts/BS_PressReleaseDisplay.aspx?prid=64054

Useful: PARTLY

**A. Key points**

1. 27 Nov 2026: 3-day VRR auction. Amount offered Rs 75,000 crore; bids Rs 135,656 crore; bid-to-offer ratio 1.81.
2. Cut-off rate 5.60%, weighted average 5.66%. Partial allotment at the cut-off: 0.42%.

**B. Rules**

No separate rule.

**C. Forecasts to track**

- None.

**D. Comment**

- Moderate demand for cash. Data point for Rule 21.1; not a trade by itself.

---

### Video 53: Fed Rate Hike: Here is how Wall Street, Gold, Silver, Yields reacted to the decision and commentary | CNBC-TV18 market (article) | https://www.cnbctv18.com/market/fed-rate-hike-a-look-at-how-dow-jones-snp-500-nasdaq-gold-silver-us-dollar-bond-yields-reacted-afterwards-20051809.htm

Useful: YES

**A. Key points**

1. Fed rise of 25 bps to 4-4.25%; two more projected for 2027, possibly a third.
2. First reaction: Dow down up to 600 points, S&P 500 -1.4%, Nasdaq -1.5%; then back to flat or higher.
3. Dollar index reached 105.25, then 104.75. US 10-year yield fell 7 bps to below 5%; 30-year down up to 5 bps.
4. Gold up as much as 2% to about $3,850; silver up over 4% to above $47.

**B. Rules**

**Rule 53.1: Fed-day reversal: buy the recovery if the 10-year yield falls**

- Type: intraday
- Market: S&P 500, Nasdaq, Dow futures
- Timeframe: Fed day, after the announcement
- Entry: After an initial drop of 1% or more (analyst's test form), buy when price crosses back above its pre-announcement level or VWAP (analyst's test form) AND the 10-year yield is below its pre-announcement level
- Stop: Low of the first sell-off
- Exit: Session close, or next session if it reverses
- Conditions: Decision in line with expectations (25 bps)
- Data needed: FOMC calendar, 5-min futures, 10-year yield
- Testable: yes
- Claim: S&P -1.4%, then recovered
- Clarity: high

**Rule 53.2: Fed-day gold long if yields fall**

- Type: intraday
- Market: Gold and silver
- Timeframe: Fed day to next day
- Entry: Buy when the 10-year yield falls after a fully expected rise
- Stop: Below the low before the announcement
- Exit: Gold $3,850; silver $47
- Conditions: Tone less hawkish than feared
- Data needed: FOMC calendar, yields, gold 5-min
- Testable: yes
- Claim: Gold +2%, silver +4%
- Clarity: high

**C. Forecasts to track**

- Fed: two more 25 bps rises in 2027, possibly three.

**D. Comment**

- The yield direction is a clear, live filter that separates a real reversal from a fake one. Best event rule in this packet.
- One event only; test on all Fed meetings since 2015. There are about 8 a year, so the sample is small.
- For India the decision comes at about 00:30 IST (winter), so only gold, global futures and GIFT Nifty can be traded live.

---

### Video 54: IndiGo shares are down nearly 4% and rising crude oil prices is not the only reason behind it | CNBC-TV18 market (article) | https://www.cnbctv18.com/market/interglobe-aviation-indigo-share-price-elara-capital-downgrades-to-sell-target-downside-crude-prices-book-profits-triggers-20046250.htm

Useful: YES

**A. Key points**

1. IndiGo rose about 25% in a month; a broker then cut it to Sell.
2. Jet fuel: even after monthly cuts the quarterly average was up 13% on the quarter and 35% on the year, while capacity was to grow 14-15% on the quarter.
3. Each Re 1 rise of the rupee against the dollar changes earnings by about Rs 1,040 crore; net dollar liabilities about Rs 92,100 crore.
4. Valuation used: 9.4 times FY28 estimated EV/EBITDA.

**B. Rules**

**Rule 54.1: Airline rally without earnings support: book profits**

- Type: positional
- Market: IndiGo (airlines)
- Timeframe: Monthly
- Entry: Not an entry
- Stop: not applicable
- Exit: Sell after a 25% gain in a month when the quarterly average fuel price is still higher than the previous quarter
- Conditions: Fuel up 13% on the quarter, 35% on the year
- Data needed: Monthly ATF prices, stock prices
- Testable: yes
- Claim: Stock fell nearly 4% on the downgrade
- Clarity: medium

**Rule 54.2: Use quarterly average fuel cost, not the latest monthly cut**

- Type: investing
- Market: Airlines
- Timeframe: Quarterly
- Entry: Expect margin pressure when the quarterly average ATF price rises more than fares
- Stop: not applicable
- Exit: not applicable
- Conditions: Compare quarter average with the previous quarter and year
- Data needed: ATF price history
- Testable: yes
- Claim: +13% and +35%
- Clarity: high

**Rule 54.3: Rupee sensitivity of IndiGo**

- Type: macro
- Market: IndiGo
- Timeframe: Quarterly
- Entry: Estimate currency gain or loss = change in USD/INR x about Rs 1,040 crore
- Stop: not applicable
- Exit: not applicable
- Conditions: Rupee stronger = gain; weaker = loss
- Data needed: Quarter-end USD/INR
- Testable: yes
- Claim: Rs 1,040 crore per Re 1
- Clarity: high

**C. Forecasts to track**

- IndiGo: downside target number not given in the notes.

**D. Comment**

- The rupee figure is consistent: Rs 92,100 crore at about 93 per dollar is about $9.9 billion, or roughly Rs 990 crore per Re 1.
- The averaging point is useful: headlines report monthly cuts, but profits follow the quarter's average.

---

### Video 55: Indian shares may open marginally lower after Fed rate hike | LiveMint markets (article) | https://www.livemint.com/market/stock-market-news/indian-shares-may-open-marginally-lower-after-fed-rate-hike-11796869460532.html

Useful: PARTLY

**A. Key points**

1. SAIL: government selling up to 7%; floor Rs 148.
2. Coal India: order worth Rs 80 billion from Rajasthan Solar Park Development Company.
3. Coforge: operating margin expected to reach 17% in FY28, from 14.4% in FY26.
4. Tata Sons plans to list within six months of shareholder approval.

**B. Rules**

**Rule 55.1: SAIL OFS trade**

- Type: swing
- Market: SAIL
- Timeframe: Offer period
- Entry: At or below Rs 148 during the offer
- Stop: number not given
- Exit: number not given
- Conditions: Same method as Rule 29.1
- Data needed: Daily OHLC, OFS terms
- Testable: yes
- Claim: None
- Clarity: medium

**Rule 55.2: Coal India order news**

- Type: swing
- Market: Coal India
- Timeframe: Days
- Entry: On the announcement or a break above that day's high
- Stop: number not given
- Exit: number not given
- Conditions: Order Rs 80 billion
- Data needed: Filings, daily OHLC
- Testable: partly
- Claim: None
- Clarity: low

**Rule 55.3: Coforge margin expansion**

- Type: investing
- Market: Coforge
- Timeframe: To FY28
- Entry: Buy on dips while reported margins move from 14.4% towards 17%
- Stop: number not given
- Exit: number not given (test: two quarters without progress)
- Conditions: Check each quarter's margin
- Data needed: Quarterly results
- Testable: partly
- Claim: 17% in FY28
- Clarity: medium

**Rule 55.4: Holding-company listing: group stocks that own the parent**

- Type: positional
- Market: Tata group companies holding Tata Sons shares
- Timeframe: Up to 6 months after approval
- Entry: Buy listed holders after shareholder approval (analyst's test form)
- Stop: number not given
- Exit: Before or at listing (analyst's test form)
- Conditions: Approval first; stake value large compared with market value
- Data needed: Shareholding data, filings
- Testable: partly
- Claim: None
- Clarity: low

**C. Forecasts to track**

- Tata Sons listing within six months of approval (approval date number not given).
- Coforge margin of 17% by FY28.

**D. Comment**

- Check: Rs 4,279 crore / Rs 148 is about 28.9 crore shares, about 7% of SAIL, so the figures agree with V29.
- Rs 80 billion is small next to Coal India's size, so a lasting move on that order is unlikely.

---

### Video 56: Gold recovers from 14-month low; focus turns to US inflation data | ET Markets (article) | https://economictimes.indiatimes.com/markets/commodities/news/gold-recovers-from-14-month-low-focus-turns-to-us-inflation-data/articleshow/136086840.cms

Useful: PARTLY

**A. Key points**

1. Spot gold up 1.2% to $3,576.10 after a 14-month low.
2. Physical demand in India and China rose during the fall.

**B. Rules**

**Rule 56.1: Buy physical gold in parts at multi-month lows**

- Type: investing
- Market: Physical gold, gold ETF
- Timeframe: Monthly
- Entry: Buy one part each time gold makes a 12-month low (analyst's test form) and then closes higher on the week
- Stop: not applicable
- Exit: Hold long term
- Conditions: Article example: 14-month low
- Data needed: Gold weekly data
- Testable: yes
- Claim: None
- Clarity: low

**C. Forecasts to track**

- None.

**D. Comment**

- The notes say it cannot be tested; with a fixed low-period it can.
- 'Demand picks up' is hard to measure in time; the local premium over the import price is a better gauge.

---

### Video 57: Result of the 2-day Variable Rate Repo (VRR) auction held on November 23, 2026 | RBI press releases (article) | https://www.rbi.org.in/scripts/BS_PressReleaseDisplay.aspx?prid=64021

Useful: PARTLY

**A. Key points**

1. 23 Nov 2026: 2-day VRR auction. Amount offered Rs 50,000 crore; bids Rs 137,612 crore; bid-to-offer ratio 2.75.
2. Cut-off rate 5.64%, weighted average 5.65%. Partial allotment at the cut-off: 89.95%.

**B. Rules**

No separate rule.

**C. Forecasts to track**

- None.

**D. Comment**

- Strong demand for cash. Data point for Rule 21.1; not a trade by itself.

---

### Video 58: Result of the Second 3-day Variable Rate Repo (VRR) auction held on November 20, 2026 | RBI press releases (article) | https://www.rbi.org.in/scripts/BS_PressReleaseDisplay.aspx?prid=64010

Useful: PARTLY

**A. Key points**

1. 20 Nov 2026: second 3-day VRR auction. Amount offered Rs 25,000 crore; bids Rs 48,040 crore; bid-to-offer ratio 1.92.
2. Cut-off rate 5.58%, weighted average 5.61%. Partial allotment at the cut-off: 50.24%.

**B. Rules**

No separate rule.

**C. Forecasts to track**

- None.

**D. Comment**

- Moderate demand for cash. Data point for Rule 21.1; not a trade by itself.

---

### Video 59: Implementation of Section 51A of UAPA, 1967: Updates to UNSC’s 1988 (2011) Taliban Sanctions List: Amendment of 05 Entries | RBI notifications (article) | https://www.rbi.org.in/scripts/NotificationUser.aspx?Id=13749&Mode=0

Useful: NO - Sanctions list update for regulated entities; no market use.

---

### Video 60: Sensex, Nifty, Rupee rebound after RBI steps up inflation fight with outsized rate hike | LiveMint markets (article) | https://www.livemint.com/market/indian-shares-set-to-open-higher-ahead-of-the-expected-rbi-rate-hike-11796352549817.html

Useful: YES

**A. Key points**

1. RBI raised the repo rate 50 bps to 6% (4 Dec 2026).
2. Nifty +0.5% and Sensex +0.9% after an initial 0.5% dip.
3. Nifty Bank +1.4%, PSU and private lenders +1.6% each: floating loans reprice faster than deposits.
4. Auto -0.5%, realty -1.5%, consumer durables -1%, staples +0.9%.

**B. Rules**

**Rule 60.1: RBI rise: long banks**

- Type: swing
- Market: Nifty Bank; lenders with many low-cost deposits
- Timeframe: Event day to days
- Entry: Buy Nifty Bank right after the announcement
- Stop: Below support; number not given (test: announcement-day low)
- Exit: number not given
- Conditions: Rise of 50 bps, larger than expected
- Data needed: RBI dates, 5-min Nifty Bank
- Testable: yes
- Claim: +1.4% on the day
- Clarity: medium

**Rule 60.2: RBI rise: short realty and auto**

- Type: swing
- Market: Nifty Realty, Nifty Auto
- Timeframe: Event day to days
- Entry: Sell on weakness after the announcement
- Stop: Above the recent swing high
- Exit: number not given
- Conditions: Rise of 50 bps
- Data needed: RBI dates, sector data
- Testable: yes
- Claim: Realty -1.5%, auto -0.5%
- Clarity: medium

**Rule 60.3: RBI rise pair: long Nifty Bank, short realty (analyst's test form)**

- Type: swing
- Market: Nifty Bank and realty stocks
- Timeframe: Event day to 5 days
- Entry: Equal value on both sides 15 minutes after the announcement
- Stop: 2% loss on the pair
- Exit: 5 trading days
- Conditions: Any rise larger than consensus
- Data needed: RBI dates, sector data
- Testable: yes
- Claim: Difference of 2.9 points on one event
- Clarity: high

**C. Forecasts to track**

- None.

**D. Comment**

- The pair removes the market's own direction and tests the real claim, so it is better than either side alone.
- Rises also increase bad loans later, so the bank gain may be short-lived.

---

### Video 61: Europe's STOXX 600 ends at two-week low as energy and banks weigh; rate outlook in focus | ET Markets (article) | https://economictimes.indiatimes.com/markets/us-stocks/news/europes-stoxx-600-ends-at-two-week-low-as-energy-and-banks-weigh-rate-outlook-in-focus/articleshow/136671864.cms

Useful: PARTLY

**A. Key points**

1. STOXX 600 fell 0.64% on Friday and 2% in the week, to a two-week low; energy and banks led the fall.
2. Airlines (Lufthansa, Ryanair, United) rose as oil and political risk eased.
3. ECB: 25 bps rise expected; no rate cuts likely before 2028.

**B. Rules**

No separate rule.

**C. Forecasts to track**

- ECB: 25 bps rise at its next meeting (December 2026); check.
- ECB: no cuts before 2028.

**D. Comment**

- News report; only the forecasts are worth tracking.

---

### Video 62: US stock market today: Nasdaq, S&P 500 and Dow decline as Tesla, Nvidia lead tech sell-off | CNBC-TV18 market (article) | https://www.cnbctv18.com/market/us-stock-market-today-nasdaq-sp-500-and-dow-decline-as-tesla-nvidia-lead-tech-sell-off-20050036.htm

Useful: PARTLY

**A. Key points**

1. Tesla fell 10% after merger talks with SpaceX were cancelled.
2. Nvidia fell 5% on delayed filings, export probes and weak internal controls. CoreWeave fell 3% after a capital-raising filing.
3. NIIT Learning Systems: buyback of up to 82.5 lakh shares at Rs 220.
4. Sun Pharma completed the purchase of Organon.

**B. Rules**

**Rule 62.1: Regulatory shock in a sector leader: reduce or short the group**

- Type: swing
- Market: US AI and technology stocks
- Timeframe: Days
- Entry: Short on a break below the news-day low
- Stop: Above the recent swing high
- Exit: Steadying near support; number not given
- Conditions: Probe, delayed filing or cancelled deal at a sector leader
- Data needed: News log, daily OHLC
- Testable: partly
- Claim: Tesla -10%, Nvidia -5%
- Clarity: medium

**Rule 62.2: Buyback run-up**

- Type: swing
- Market: Indian stocks announcing buybacks
- Timeframe: Days to weeks
- Entry: Buy on the announcement only if the price is below the buyback price
- Stop: Below the announcement-day low
- Exit: Near the buyback price, or when the run-up ends
- Conditions: Buyback price, size and tender or market route known
- Data needed: Buyback filings, daily OHLC
- Testable: yes
- Claim: Example: up to 82.5 lakh shares at Rs 220
- Clarity: medium

**C. Forecasts to track**

- None.

**D. Comment**

- A delayed filing with weak controls is a stronger warning than a cancelled deal; test them separately.
- The buyback rule appears again in V64 and V67; it is the same event, not separate evidence. Check the current tax treatment of buybacks.

---

### Video 63: Divis Lab, ICICI Bk, Oberoi Realty shares: Top 3 stocks to buy on 1 Dec; check expected returns, stop loss, target price | LiveMint markets (article) | https://www.livemint.com/market/stock-market-news/divis-lab-icici-bk-oberoi-realty-shares-top-3-stocks-to-buy-on-1-dec-check-expected-returns-stop-loss-target-price-11796086488835.html

Useful: YES

**A. Key points**

1. Divi's: buy Rs 12,159, stop 11,800, target 12,700; breakout to an all-time high above 11,800, support at the 9 DEMA.
2. ICICI Bank: 1,685 / 1,630 / 1,780; pole-and-flag breakout with a bullish Marubozu.
3. Oberoi Realty: 1,985 / 1,925 / 2,100; channel breakout near 2,000 with a bullish Marubozu.
4. Nifty: above 26,100, targets 26,300 and 26,500. Immediate range 26,000-26,300; wider range 25,800-26,500.
5. Bank Nifty: above 64,750, targets 65,000 and 65,500; support 64,500 and 64,250.

**B. Rules**

**Rule 63.1: Divi's Lab breakout**

- Type: swing
- Market: Divi's Laboratories
- Timeframe: Daily
- Entry: Rs 12,159
- Stop: Rs 11,800
- Exit: Rs 12,700 (reward:risk 1.5)
- Conditions: All-time-high breakout above 11,800; price above the 9 DEMA
- Data needed: Daily OHLC
- Testable: yes
- Claim: None
- Clarity: high

**Rule 63.2: ICICI Bank flag breakout**

- Type: swing
- Market: ICICI Bank
- Timeframe: Daily
- Entry: Rs 1,685
- Stop: Rs 1,630
- Exit: Rs 1,780 (reward:risk 1.7)
- Conditions: Pole-and-flag breakout with a bullish Marubozu
- Data needed: Daily OHLC
- Testable: yes
- Claim: None
- Clarity: high

**Rule 63.3: Oberoi Realty channel breakout**

- Type: swing
- Market: Oberoi Realty
- Timeframe: Daily
- Entry: Rs 1,985
- Stop: Rs 1,925
- Exit: Rs 2,100 (reward:risk 1.9)
- Conditions: Channel breakout near 2,000 with a bullish Marubozu
- Data needed: Daily OHLC
- Testable: yes
- Claim: None
- Clarity: high

**Rule 63.4: Nifty above 26,100**

- Type: intraday
- Market: Nifty 50
- Timeframe: 1 Dec 2026
- Entry: Holds above 26,100
- Stop: 26,000 or 25,900
- Exit: 26,300, then 26,500
- Conditions: None
- Data needed: Nifty intraday
- Testable: yes
- Claim: None
- Clarity: medium

**Rule 63.5: Bank Nifty above 64,750**

- Type: intraday
- Market: Bank Nifty
- Timeframe: 1 Dec 2026
- Entry: Holds above 64,750
- Stop: 64,500 or 64,250
- Exit: 65,000, then 65,500
- Conditions: None
- Data needed: Bank Nifty intraday
- Testable: yes
- Claim: None
- Clarity: medium

**Rule 63.6: Marubozu breakout, general version (analyst's test form)**

- Type: swing
- Market: NSE liquid stocks
- Timeframe: Daily
- Entry: Candle body at least 90% of its range, closing above the 20-day high; buy at the close
- Stop: Low of the Marubozu
- Exit: 2 x risk, or 10 days
- Conditions: Price above the 50-day average
- Data needed: Daily OHLC
- Testable: yes
- Claim: Built from the ICICI and Oberoi setups
- Clarity: high

**C. Forecasts to track**

- 1 Dec 2026: Divi's 12,700; ICICI 1,780; Oberoi 2,100; Nifty 26,300 and 26,500; Bank Nifty 65,000 and 65,500.

**D. Comment**

- The first Bank Nifty target with a 64,500 stop risks 250 points to make 250.
- By 11 Dec Nifty resistance was quoted at 25,850-26,000 (V40), so the 26,100 long was not holding by then.

---

### Video 64: BEML targets 25% growth on defence, railways; IT stocks look attractive: Mayuresh Joshi | CNBC-TV18 market (article) | https://www.cnbctv18.com/market/stocks/beml-growth-defence-railway-orders-hcl-tech-coforge-fortis-apollo-hospitals-mayuresh-joshi-alpha-article-20050262.htm

Useful: PARTLY

**A. Key points**

1. BEML: 22-25% sales growth and 200-300 bps more margin expected over about two years, from defence, Vande Bharat, metro and mining.
2. ACE: margin near 20% in H1 FY27, from 18%; debt-free; leader in pick-and-carry cranes; order for 74 backhoe loaders from defence.
3. IT viewed positively after two years underweight; HCLTech and Coforge preferred.
4. Hospitals: possible price caps are a risk (Fortis). Apollo held; profit booked on Yatharth.

**B. Rules**

**Rule 64.1: Order-backed growth with margin expansion**

- Type: investing
- Market: Capital goods (example: BEML)
- Timeframe: 2 years
- Entry: Buy when expected sales growth is 22% or more and margin expansion is 200 bps or more
- Stop: number not given
- Exit: Margins stop rising for two quarters (analyst's test form)
- Conditions: Orders spread over several segments
- Data needed: Quarterly results, order book
- Testable: partly
- Claim: 22-25% growth, 200-300 bps
- Clarity: medium

**Rule 64.2: Debt-free niche leader with margin near 20%**

- Type: investing
- Market: Machinery (example: Action Construction Equipment)
- Timeframe: Years
- Entry: Buy when margin rises by 2 points towards 20%, debt is zero and the company leads its niche
- Stop: number not given
- Exit: Margin falls or the cycle peaks
- Conditions: Strong return on equity; number not given
- Data needed: Results, balance sheet
- Testable: partly
- Claim: Margin 18% to nearly 20%
- Clarity: medium

**Rule 64.3: IT after a long underperformance**

- Type: investing
- Market: HCLTech, Coforge
- Timeframe: Years
- Entry: Buy when constant-currency growth and margins both improve after 2 years of lagging
- Stop: number not given
- Exit: Growth slows or valuation is stretched; number not given
- Conditions: AI revenue growing
- Data needed: Quarterly results
- Testable: partly
- Claim: None
- Clarity: low

**Rule 64.4: Price-cap risk: reduce hospitals**

- Type: investing
- Market: Hospital stocks (example: Fortis)
- Timeframe: Months
- Entry: No new purchase while a price-cap paper is open
- Stop: not applicable
- Exit: Book profit after a strong rise
- Conditions: Prefer only the top names (Apollo)
- Data needed: Policy papers, filings
- Testable: no
- Claim: None
- Clarity: low

**Rule 64.5: Buyback run-up (repeat of Rule 62.2)**

- Type: swing
- Market: NIIT Learning Systems
- Timeframe: Days
- Entry: Buy below the Rs 220 buyback price after the announcement
- Stop: number not given
- Exit: Near Rs 220
- Conditions: 82.5 lakh shares
- Data needed: Filings, daily OHLC
- Testable: yes
- Claim: None
- Clarity: medium

**C. Forecasts to track**

- BEML: 22-25% growth and 200-300 bps margin expansion over about two years.

**D. Comment**

- The ACE conditions make a clean stock screen: margin up, zero debt, niche leader.
- The notes say 'debt-expanding/debt-free', which contradicts itself; debt-free is meant. 'Blackwell chips by 2028' also looks wrong (transcript may be wrong).

---

### Video 65: Banking stocks hit the accelerator! Nifty Bank index up 18% in 1 month; HDFC Bank, SBI, ICICI Bank- 9 best stocks to buy | LiveMint markets (article) | https://www.livemint.com/market/stock-market-news/banking-stocks-hit-the-accelerator-nifty-bank-index-up-18-in-1-month-hdfc-bank-sbi-icici-bank-9-best-stocks-to-buy-11795758901361.html

Useful: YES

**A. Key points**

1. Nifty Bank up 17.71% in a month with all 14 members positive; PSU Bank index up 18.55%.
2. Credit growth 18-20%; deposit growth about 16.9%.
3. About 68% of floating-rate loans are linked to the external benchmark (EBLR), so a rate rise lifts margins quickly.
4. Gross slippage: system about 0.8%, PSU banks 0.61%, regional banks 0.54%.
5. PSU banks trade at about 1.2 times book against 2.2 for private banks: a 45% discount.
6. Anand Rathi targets: ICICI 1,798; Axis 1,672; SBI 1,317; Indian Bank 1,086; Bank of Baroda 344; Union Bank 236; Karur Vysya 436 (loan growth 18.2%, RoE 17.5%); DCB 312; City Union 299.

**B. Rules**

**Rule 65.1: Rate rise lifts margins: long banks**

- Type: positional
- Market: Nifty Bank
- Timeframe: 1-4 quarters
- Entry: Buy after a repo rise while the EBLR share of floating loans is about 68%
- Stop: System slippage above 1.2% or credit growth below 12% (limits added by the note-maker)
- Exit: Margin peaks, or loan growth below 15% (added by the note-maker)
- Conditions: Loans reprice faster than deposits
- Data needed: RBI data, bank results
- Testable: yes
- Claim: None
- Clarity: medium

**Rule 65.2: PSU bank discount trade**

- Type: investing
- Market: PSU against private banks
- Timeframe: Quarterly
- Entry: Overweight PSU banks when their price-to-book is 40% or more below private banks AND gross slippage is 0.65% or lower
- Stop: Gross slippage above 1.0% (added by the note-maker)
- Exit: Discount below 25%, or price-to-book above 1.8 (added by the note-maker)
- Conditions: RoE improving
- Data needed: P/B and slippage by bank, quarterly
- Testable: yes
- Claim: Discount 45%, slippage 0.61%
- Clarity: high

**Rule 65.3: Regional bank screen**

- Type: investing
- Market: Mid and small private banks
- Timeframe: Quarterly
- Entry: Loan growth 18% or more, RoE 17% or more, gross slippage 0.55% or lower
- Stop: Quarterly slippage above 0.9% (added by the note-maker)
- Exit: RoE below 14% (added by the note-maker) or target reached
- Conditions: Example: Karur Vysya Bank
- Data needed: Quarterly results
- Testable: yes
- Claim: 18.2% growth, 17.5% RoE
- Clarity: high

**C. Forecasts to track**

- 27 Nov 2026 (date read from the article's web address), 12 months assumed: ICICI 1,798; Axis 1,672; SBI 1,317; Indian Bank 1,086; BoB 344; Union 236; Karur Vysya 436; DCB 312; City Union 299.

**D. Comment**

- The discount-plus-slippage rule is the best fundamental rule in this packet: two public numbers, checked quarterly.
- The PSU discount has lasted for decades, so cheapness alone is not a trigger; the slippage filter matters.
- Several exit limits do not appear in the article summary, so treat them as the note-maker's, not the broker's.

---

### Video 66: Gold, silver prices stage stunning comeback after 15-month low: Can the rally sustain? Key levels, trading strategy | LiveMint markets (article) | https://www.livemint.com/market/stock-market-news/gold-silver-prices-stage-stunning-comeback-after-15-month-low-can-the-rally-sustain-key-levels-trading-strategy-11795851316845.html

Useful: YES

**A. Key points**

1. Spot gold +3% to $3,672.19; silver +6.6% to $44.28. MCX gold Rs 1,22,272; silver Rs 1,45,843.
2. MCX silver rose 12% from a 14-month low near Rs 1,37,728 to Rs 1,54,804; gold's low was below Rs 1,17,906.
3. Views: gold $3,450-3,750 (Sharan); $3,550-3,700 and silver $41-44 (Chainani); MCX gold Rs 1,22,000-1,28,500 with resistance at $3,675-3,700 (Trivedi).
4. Rupee at 92.98, down 60 paise, which supported local prices.

**B. Rules**

**Rule 66.1: Gold range trade**

- Type: swing
- Market: Gold (XAUUSD, MCX)
- Timeframe: Daily
- Entry: Buy near $3,550 (Rs 1,21,500)
- Stop: number not given (test: close below $3,520)
- Exit: $3,700 (Rs 1,27,000)
- Conditions: Only while no new trend starts
- Data needed: Gold daily OHLC
- Testable: yes
- Claim: None
- Clarity: high

**Rule 66.2: Silver range trade**

- Type: swing
- Market: Silver
- Timeframe: Daily
- Entry: Buy near $41 (Rs 1,45,000)
- Stop: number not given (test: close below $40)
- Exit: $44 (Rs 1,55,000)
- Conditions: Only while no new trend starts
- Data needed: Silver daily OHLC
- Testable: yes
- Claim: None
- Clarity: high

**Rule 66.3: MCX gold wide range**

- Type: swing
- Market: MCX gold
- Timeframe: Daily
- Entry: Buy near Rs 1,22,000
- Stop: number not given
- Exit: Rs 1,28,500, or $3,675-3,700
- Conditions: None
- Data needed: MCX gold daily OHLC
- Testable: yes
- Claim: None
- Clarity: medium

**C. Forecasts to track**

- 28 Nov 2026 (date read from the article's web address): gold $3,550-3,700, wider $3,450-3,750; silver $41-44.

**D. Comment**

- Both ranges were broken upward: gold reached about $3,850 and silver $47 after the Fed (V53).
- A range trade before a known Fed date needs a rule to exit before the event.
- The title says a 15-month low; the text says 14-month.

---

### Video 67: Indian stocks could gain over 20% if crude cools and AI spending slows: Nomura's Saion Mukherjee | CNBC-TV18 market (article) | https://www.cnbctv18.com/market/indian-stocks-upside-crude-oil-ai-spending-nifty-nomura-saion-mukherjee-alpha-article-20050313.htm

Useful: PARTLY

**A. Key points**

1. Nomura base case: Nifty 28,000 in one year, about 9-10% return.
2. More than 20% is possible if crude falls from about $90 and global AI spending slows through 2027. Valuation could then be high-teens to 20 times forward earnings.
3. Preferred: auto parts exporters, electronics manufacturing, pharma, power equipment, EV and internet.
4. IT: high single to double-digit growth by FY30.

**B. Rules**

**Rule 67.1: India as a hedge to the AI trade**

- Type: macro
- Market: Nifty against Nasdaq or semiconductors
- Timeframe: Months
- Entry: Add India when crude trends down from $90 AND global AI shares weaken; test: both below their 100-day averages
- Stop: number not given
- Exit: Forward P/E reaches 20
- Conditions: Both conditions
- Data needed: Brent, semiconductor index, Nifty forward P/E
- Testable: partly
- Claim: More than 20% upside
- Clarity: medium

**Rule 67.2: Export theme basket**

- Type: investing
- Market: Auto parts, electronics manufacturing, pharma, power equipment, EV/internet
- Timeframe: Years
- Entry: Buy strong companies; criteria number not given
- Stop: number not given
- Exit: Slowdown or extreme valuation; number not given
- Conditions: Avoid pockets of overvaluation
- Data needed: Sector data
- Testable: no
- Claim: None
- Clarity: low

**Rule 67.3: Buyback run-up (repeat of Rule 62.2)**

- Type: swing
- Market: NIIT Learning Systems
- Timeframe: Days
- Entry: Buy below Rs 220 after the announcement
- Stop: number not given
- Exit: Tender, or sell near Rs 220
- Conditions: 82.5 lakh shares
- Data needed: Filings, daily OHLC
- Testable: yes
- Claim: None
- Clarity: medium

**C. Forecasts to track**

- Nifty 28,000 by about December 2027 (base case); more than 20% return if crude falls and AI spending slows.

**D. Comment**

- Unusual: India gains when the AI trade weakens. It can be checked with rolling correlations.
- In a sharp global fall foreign investors usually sell India too, so the hedge may fail when most needed.

---

### Video 68: Listing of units issued by Motilal Oswal Asset Management Company Limited (Motilal Oswal Nifty PSU Bank ETF, Motilal Oswal Nifty500 Growth 50 ETF, Mot | NSE circulars (article) | https://nsearchives.nseindia.com/content/circulars/CML77611.pdf

Useful: PARTLY

**A. Key points**

1. New Motilal Oswal ETFs listed on NSE from 26 Nov 2026: Nifty PSU Bank, Nifty500 Growth 50 and Nifty 10-year Benchmark G-Sec among them.
2. One ETF's issue price was Rs 98.21 with a market lot of 1; the text is cut, so which ETF is not fully clear.

**B. Rules**

No separate rule.

**C. Forecasts to track**

- None.

**D. Comment**

- No rule. A listed 10-year G-Sec ETF is a simple way for a retail trader to act on the bond rules in V23 and V37; check its traded volume first.

---

### Video 69: Result of the Overnight Variable Rate Repo (VRR) auction held on November 26, 2026 | RBI press releases (article) | https://www.rbi.org.in/scripts/BS_PressReleaseDisplay.aspx?prid=64045

Useful: PARTLY

**A. Key points**

1. 26 Nov 2026: overnight VRR auction. Amount offered Rs 75,000 crore; bids Rs 140,535 crore; bid-to-offer ratio 1.87.
2. Cut-off rate 5.68%, weighted average 5.69%. Partial allotment at the cut-off: 56.95%.

**B. Rules**

No separate rule.

**C. Forecasts to track**

- None.

**D. Comment**

- Moderate demand for cash. Data point for Rule 21.1; not a trade by itself.

---

### Video 70: Gold, silver prices today: Crash or recovery? Fed rate hike fears trigger decline; what's next? Kitco shares targets | LiveMint markets (article) | https://www.livemint.com/market/commodities/gold-silver-prices-today-crash-or-recovery-fed-rate-hike-fears-trigger-decline-whats-next-kitco-shares-targets-11796103441979.html

Useful: YES

**A. Key points**

1. 1 Dec 2026: MCX gold Rs 1,22,940 (-0.85%), silver Rs 1,48,520 (-1.13%). Fed 25 bps priced at 94%.
2. Gold resistance $3,630-3,650, then $3,700 and $3,705.91. Support $3,607.70, $3,578.21, $3,500-3,520.
3. Silver resistance $44.50-45, then $45.086 and $47-47.50. Support $42.580, $41.832, $40.50-41.

**B. Rules**

**Rule 70.1: Gold long above $3,650**

- Type: swing
- Market: Gold (XAUUSD)
- Timeframe: Daily
- Entry: Daily close above $3,650
- Stop: number not given (test: close below $3,607.70)
- Exit: $3,700, then $3,705.91
- Conditions: None
- Data needed: Gold daily OHLC
- Testable: yes
- Claim: None
- Clarity: high

**Rule 70.2: Gold short below $3,607.70**

- Type: swing
- Market: Gold (XAUUSD)
- Timeframe: Daily
- Entry: Daily close below $3,607.70
- Stop: number not given (test: close above $3,650)
- Exit: $3,578.21, then $3,500-3,520
- Conditions: None
- Data needed: Gold daily OHLC
- Testable: yes
- Claim: None
- Clarity: high

**Rule 70.3: Silver long above $45**

- Type: swing
- Market: Silver
- Timeframe: Daily
- Entry: Daily close above $45
- Stop: number not given (test: close below $44.50)
- Exit: $47-47.50
- Conditions: Ignore the $45.086 target; it is only 0.2% away
- Data needed: Silver daily OHLC
- Testable: yes
- Claim: None
- Clarity: high

**Rule 70.4: Silver short below $42.58**

- Type: swing
- Market: Silver
- Timeframe: Daily
- Entry: Daily close below $42.58
- Stop: number not given (test: close above $44.50)
- Exit: $41.832, then $40.50-41
- Conditions: None
- Data needed: Silver daily OHLC
- Testable: yes
- Claim: None
- Clarity: high

**C. Forecasts to track**

- 1 Dec 2026: gold $3,700-3,706 above $3,650, or $3,500-3,520 below $3,607.70; silver $47-47.50 above $45.

**D. Comment**

- The upside targets were met later: gold about $3,850 and silver above $47 by 10 Dec (V53). Which side triggered first is not known from the file.
- With a stop at $3,607.70 the gold long risks about $42 to make $50-56, which is poor. The short to $3,500-3,520 is better on paper.

---

### Video 71: M1 Finance Dividend Stock Buys and Dividend Growth Investing for Dividends and Income | Darth Dividend | ffWnCgH5zyg

Useful: NO - The notes state that no rule is mentioned; nothing to extract.

---

### Video 72: 4 Dividend Stocks To Buy & Hold For Life | Dividend Investing Made Easy | Dividend Gains | hw1T4Ix91KQ

Useful: NO - Old data on Microsoft and Starbucks (yields 0.75% and 1.79%; 5-year dividend growth 9.24% and 17.61%; dividend dates in 2021). No selection rule, and the prices are five years out of date.

---

### Video 73: 2 Stupid Simple VWAP Trading Strategies | The Rumers | kozesVBKkg4

Useful: PARTLY

**A. Key points**

1. S&P 500 futures (ES) trading below VWAP: enter in the first 15-20 minutes after the open and target VWAP.
2. The title promises two strategies; only one is in the notes.

**B. Rules**

**Rule 73.1: Opening return to VWAP**

- Type: intraday
- Market: S&P 500 futures (ES)
- Timeframe: First 15-20 minutes
- Entry: Long when price is below VWAP 15-20 minutes after the open (long side inferred from the target); distance number not given (test: at least 1 standard deviation)
- Stop: number not given (test: session low)
- Exit: Touch of VWAP
- Conditions: Skip strong gap-down trend days (analyst's test form)
- Data needed: 1-min OHLCV
- Testable: yes
- Claim: None
- Clarity: medium

**C. Forecasts to track**

- None.

**D. Comment**

- Reward is limited to the distance to VWAP, so without a stop the risk is open-ended.
- VWAP is unstable in the first minutes. For Nifty use futures volume, as the index has none.

---

### Video 74: 1 The 60/40 Puzzle with Meb Faber, Cambria Investments and Marc Dalpé, Richardson Wealth | Raise Your Average. | mVp3vmdJDrw

Useful: NO - Both points ("gold/silver ratio above 90", "copper up 15% in 3 months") are leaked example text. Nothing from the 60/40 discussion was captured; summarise again.

---

### Video 75: Stoploss Hunting Strategy  || Master SL hunting in 10 mins  || Angel One | Angel One for Traders | pL36XNSFt7Y

Useful: PARTLY

**A. Key points**

1. 50% and 61.8% retracement levels act as support and resistance.
2. When selling pressure is strong, the bounce should not pass 61.8%. A stop beyond 61.8% therefore avoids normal stop hunting.

**B. Rules**

**Rule 75.1: Sell the pullback, stop beyond 61.8%**

- Type: intraday
- Market: Nifty, Bank Nifty or stocks (analyst's test form)
- Timeframe: Timeframe not given
- Entry: Short when a bounce in a downtrend reaches 50-61.8% of the last fall and a bearish candle closes (analyst's test form)
- Stop: Just above the 61.8% level; buffer number not given
- Exit: number not given (test: previous low)
- Conditions: Strong selling pressure; definition number not given (test: price below the 20 EMA and VWAP)
- Data needed: Intraday OHLC
- Testable: yes
- Claim: Bounce does not exceed 61.8% in a strong fall
- Clarity: medium

**C. Forecasts to track**

- None.

**D. Comment**

- Easy claim to check: how often do bounces stop before 61.8%? Compare with 50% and 78.6%.
- The level is widely known, so stops just above it can also be hunted.

---

### Video 76: How Anyone Can Build A Profitable Trading Strategy FAST - 150 Guest Special | Titans Of Tomorrow | pcChBJtnUZQ

Useful: NO - General advice. The only number is a personal risk of 30% per trade with large drawdowns, which is a warning and not a rule.

---

### Video 77: Statistical Edges to Improve Your Trading - Scott Andrews | Better System Trader | qR5h7rlPFP8

Useful: NO - The only rule text ("Nifty 50-50 split, 10-month SMA, low delivery = safe; weekly iron condor at VIX 14-22") is labelled 'udaharan' and is leaked, garbled example text; it even reverses V5 (low delivery = avoid). Nothing from Scott Andrews was captured. Summarise again: the title suggests real statistical edges.

---

## Top 10 most promising rules

1. **Fed-day reversal, only if the 10-year yield falls** (V53) - a live filter, clear stop and fixed dates.
2. **RBI rise pair: long Nifty Bank, short realty** (V60) - removes market direction and tests the actual claim.
3. **PSU bank discount of 40% or more with slippage of 0.65% or lower** (V65) - two public numbers checked once a quarter.
4. **Buy sectors making 52-week highs before Nifty** (V45) - simple weekly rule with a long data history.
5. **Gold close above the 20-day average after a multi-month low** (V49) - exact entry and stop; useful as a daily bias for XAUUSD.
6. **News gap with volume of 5 times or more, then a break of that day's high** (V51) - waits for confirmation and repeats across many stocks.
7. **OFS floor-price trade** (V29) - public dates and prices, forced selling as the reason.
8. **4% position, 25% stop, 1% portfolio risk** (V18) - usable at once for long-term stock holdings.
9. **Donchian 96 + LWTI + volume on 5 minutes** (V6) - every setting is given, so it can be proved or rejected quickly.
10. **Order book rising to 3 times or more** (V48) - clear trigger from filings; can be tested across NSE.

## CSV

```csv
packet,video_id,title,rule,type,market,timeframe,entry,stop,exit,conditions,data_needed,testable,claim,clarity
Packet_2026-12-13_03,3OQz5ZQjV5k,Probando Estrategia de Trading Con RSI 2 Periodos De Larry Connors,"RSI(2) momentum version, exactly as noted",intraday,Instrument not given,Timeframe not given,Long when RSI(2) crosses above 70; short when RSI(2) crosses below 30,number not given,10-15 points,None given,OHLC of chosen timeframe,yes,None,medium
Packet_2026-12-13_03,3OQz5ZQjV5k,Probando Estrategia de Trading Con RSI 2 Periodos De Larry Connors,RSI(2) mean-reversion control: the same numbers the other way round (analyst's test form),swing,Index,Daily (analyst's test form),Long when RSI(2) is below 30; short when above 70,number not given,"10-15 points, or RSI(2) crossing 50 (analyst's test form)",Run beside the version above; keep whichever direction survives out-of-sample,Daily OHLC,yes,Closer to the original Connors idea,medium
Packet_2026-12-13_03,5hGyY0zCUpQ,"How the Turtles would Trade Today | with Richard Dennis, Jerry Parker, and Brian Proctor","Let winners run: exit only on a trailing stop, without cutting size when volatility rises",positional,Diversified futures,Long term; number not given,Trend entry; number not given,Trailing stop; distance number not given,"Trailing stop hit, or portfolio drawdown limit (number not given)",Compare constant position size with volatility-targeted size on the same entries,Daily futures OHLC,partly,None,low
Packet_2026-12-13_03,9JEmsSItdt4,The Strategy That Made Him $1.1 Million In 12 Months,Donchian 96 + LWTI + volume breakout (long),intraday,Market not given,5 minutes,"Price touches the upper Donchian(96) line AND LWTI(25, smoothing 20) is green AND volume bar is green and above its 30-period average; enter at that bar's close (analyst's test form)","Below the middle Donchian line, or the recent swing low (choose one before testing)",2 x risk,All three conditions on the same bar (analyst's test form),5-min OHLCV,yes,Title claims $1.1 million in 12 months (unverified),high
Packet_2026-12-13_03,9JEmsSItdt4,The Strategy That Made Him $1.1 Million In 12 Months,"Same setup, short side (analyst's test form)",intraday,Market not given,5 minutes,Price touches the lower Donchian(96) line AND LWTI is red AND volume bar is red and above its 30-period average,Above the middle Donchian line or the recent swing high,2 x risk,Mirror image; not stated in the notes,5-min OHLCV,yes,None,medium
Packet_2026-12-13_03,F9GSn63GIbU,3-Bar Overlap Balance Entries & Daily Log Routine | Linda Raschke,"Three-bar overlap = balance: take no directional forecast, trade only the break",swing,S&P futures (any liquid index),Daily,"Buy stop above, sell stop below the range of three overlapping bars (analyst's test form)",Other side of the 3-bar range (analyst's test form),number not given,Overlap = all three bars share a common price zone (lowest high is above highest low) (analyst's test form),Daily OHLC,yes,Outcome after balance is not predictable,medium
Packet_2026-12-13_03,F9GSn63GIbU,3-Bar Overlap Balance Entries & Daily Log Routine | Linda Raschke,Count closes versus the 5 SMA every day,swing,Any index,Daily,No entry; state variable,not applicable,not applicable,Use with the 7-close persistence rule from Packet_2026-12-13_02 Video 1,Daily OHLC,yes,Example only: 5 closes above,high
Packet_2026-12-13_03,Uto422C892o,The Bright Future of Trend Following | Jean Jacues Duhot,Size by probability of further expansion,other,Trend-following portfolio,number not given,Add size when the estimated probability of expansion is high; threshold number not given,number not given,Reduce size after profit-taking or when the probability falls; number not given,Needs your own measure of expansion probability,Strategy trade log,no,None,low
Packet_2026-12-13_03,Y_lmf9z8o3E,"Guest: Michael Covel - ""We Can't Make a Prediction Worth a Damn""","Exit only on the exit signal, never on a target",positional,Diversified futures,Long term; number not given,Trend signal; number not given,Exit signal; number not given,Opposite or exit signal only,Compare with the same entries plus a fixed target,Daily futures OHLC,partly,Same rules give returns correlated above 90%,low
Packet_2026-12-13_03,Y_lmf9z8o3E,"Guest: Michael Covel - ""We Can't Make a Prediction Worth a Damn""",Drawdown budget for trend following: expect 30-50%,other,Trend-following portfolio,Multi-year,Set risk per trade so that a simulated 50% drawdown is survivable,not applicable,not applicable,Lower volatility target reduces it in proportion,Equity curve,yes,Long track records show many 30-50% drawdowns,medium
Packet_2026-12-13_03,Y_lmf9z8o3E,"Guest: Michael Covel - ""We Can't Make a Prediction Worth a Damn""",Trend allocation above the usual 5%,investing,Equity portfolio plus managed futures,Multi-year,"Test trend allocations of 0, 5, 10, 20 and 30% (analyst's test form)",not applicable,Yearly rebalance (analyst's test form),Judge by portfolio drawdown,Equity and trend-index returns,yes,Most advisers hold 5% or less,medium
Packet_2026-12-13_03,aHwKZd5-O20,David Eifrig - Most People Run Losses Into The Ground,"4% position, 25% stop, 1% portfolio risk",investing,Stocks,Positional to multi-year,Put 4% of the portfolio in each stock; maximum 5%; about 20 stocks,25% below purchase price,"Stop, or fundamental change (number not given)",Never more than 1% portfolio loss per position,Own portfolio; daily prices,yes,4% x 25% = 1% loss,high
Packet_2026-12-13_03,aHwKZd5-O20,David Eifrig - Most People Run Losses Into The Ground,Speculative stock cap,investing,High-risk stocks,Any,Maximum 1-3% of the portfolio,Set so that the loss stays below 1% of the portfolio,number not given,Use for uncertain themes,Own portfolio,yes,None,high
Packet_2026-12-13_03,aHwKZd5-O20,David Eifrig - Most People Run Losses Into The Ground,Closed-end fund discount trade,investing,US closed-end funds; holding-company or closed-end structures elsewhere,Months to years; number not given,"Buy when the discount to NAV is 10-30%, preferably when the fund is buying back its own units",number not given,Sell when the price reaches NAV or a premium,Compare the discount with the fund's own history (analyst's test form),Daily price and NAV; buyback notices,yes,Discounts and premiums of 10-30% occur regularly,medium
Packet_2026-12-13_03,aHwKZd5-O20,David Eifrig - Most People Run Losses Into The Ground,Sell puts and calls for time decay,options,Stocks or index options,Expiry number not given,Sell out-of-the-money options; strike number not given,number not given,number not given,Only on stocks you are willing to own (analyst's test form),Option chain history,partly,Used for about 8 years in his newsletter,low
Packet_2026-12-13_03,https://www.cnbctv18.com/market/asian-markets-share-price-kospi-nikkei-us-job-data-chip-stocks-ai-rally-rbi-monetary-policy-bitcoin-gift-nifty-20047878.htm,"Kospi jumps 2.5%, Nikkei gains: Asia markets rise as US chip stocks rally",Bigger-than-expected RBI rise: short rate-sensitive stocks,intraday,"Realty, auto and NBFC stocks (banks should be removed; see comment)","Event day, from 10:00 am",Short right after the announcement if the rise is larger than consensus (example: 50 instead of 25 bps),Above the high made before the announcement,Session close or target (number not given),"Surprise = actual minus consensus, must be above 0","RBI dates, consensus, 5-min sector data",yes,None,high
Packet_2026-12-13_03,https://www.cnbctv18.com/market/asian-markets-share-price-kospi-nikkei-us-job-data-chip-stocks-ai-rally-rbi-monetary-policy-bitcoin-gift-nifty-20047878.htm,"Kospi jumps 2.5%, Nikkei gains: Asia markets rise as US chip stocks rally","Security alert pair: avoid crypto, buy cybersecurity stocks",swing,Crypto-linked and US cybersecurity stocks,Days; number not given,Long cybersecurity when the sector outperforms on the news,Below the recent swing low,When momentum fades; number not given,Major encryption or AI-security alert,News log and daily OHLC,partly,"One event: Bitcoin -14%, Palo Alto +17%",low
Packet_2026-12-13_03,https://www.rbi.org.in/scripts/BS_PressReleaseDisplay.aspx?prid=64064,"Result of the Overnight Variable Rate Repo (VRR) auction held on November 30, 2026",Liquidity-stress gauge built from VRR auctions (analyst's test form),macro,"Bank Nifty, NBFC stocks, short-term debt",Daily,"Mark 'tight' when the bid-to-offer ratio is 2.5 or more AND the cut-off is at least 0.15 points above the repo rate; test next 1, 5 and 10-day returns",not applicable,Gauge returns to normal when the ratio is below 1.5,"Thresholds are the analyst's, not RBI's; overnight auctions only",RBI press releases; sector index data,yes,None; built from the data,medium
Packet_2026-12-13_03,https://allocatesmartly.com/the-wisdom-of-100-strategies-using-aggregate-taa-allocation-as-a-trading-signal/,The Wisdom of 100 Strategies: Using Aggregate TAA Allocation as a Trading Signal,"Follow the average allocation of many tactical strategies, rebalanced monthly or twice a month",investing,Global asset-class ETFs,Monthly or semi-monthly,Hold each asset at the average weight given by all strategies,not applicable,At the next rebalance,Do not rebalance more often; costs remove the gain,Signals of many TAA strategies; ETF prices and costs,partly,Slower cadence is more effective after costs; performance number not given,medium
Packet_2026-12-13_03,https://economictimes.indiatimes.com/markets/bonds/india-bonds-tumble-as-brent-tops-95-per-barrel-rbi-flags-food-inflation-risks/articleshow/136179562.cms,"India bonds tumble as Brent tops $95 per barrel, RBI flags food inflation risks",Oil + inflation = shorten bond duration,macro,"Indian government bonds, gilt and long-duration funds",Days to weeks,Move from long to short duration when Brent closes above $95 AND the latest CPI is above 6%,Back to normal if the 10-year yield falls below its level on the signal day (analyst's test form),"Brent closes back below $95, or the RBI signals a pause",Both conditions together,"Brent, CPI, 10-year yield",yes,Yield rose to 7.2125% on the event,medium
Packet_2026-12-13_03,https://economictimes.indiatimes.com/markets/bonds/india-bonds-tumble-as-brent-tops-95-per-barrel-rbi-flags-food-inflation-risks/articleshow/136179562.cms,"India bonds tumble as Brent tops $95 per barrel, RBI flags food inflation risks",OIS jump: pay fixed when the 2-year rate rises 6 bps or more in a day,macro,Overnight index swaps (institutions only),Days,2-year OIS up 6 bps or more on a day when crude rises,Reversal of the move; number not given,After the policy announcement,Brent above $95,OIS daily history,yes,One day: +6 bps in both 2-year and 5-year,medium
Packet_2026-12-13_03,https://economictimes.indiatimes.com/markets/stocks/news/market-trading-guide-voltas-gabriel-india-among-5-stocks-to-buy-on-wednesday-for-good-returns/slideshow/136566622.cms,"Market Trading Guide: Voltas, Gabriel India among 5 stocks to buy on Wednesday for good returns",Gabriel India: rebound from support with a close near the day's high,swing,Gabriel India,Daily,Rs 1515-1520,Rs 1455,Rs 1636 (reward:risk 1.8),Bounce from the Rs 1420-1440 zone; strong bullish candle closing near its high,Daily OHLC,yes,None,high
Packet_2026-12-13_03,https://economictimes.indiatimes.com/markets/stocks/news/market-trading-guide-voltas-gabriel-india-among-5-stocks-to-buy-on-wednesday-for-good-returns/slideshow/136566622.cms,"Market Trading Guide: Voltas, Gabriel India among 5 stocks to buy on Wednesday for good returns",Voltas: recovery with higher highs and higher lows,swing,Voltas,Daily,Rs 1250-1255,Rs 1200,Rs 1350 (reward:risk 1.7),Recovery from lows near Rs 930-950,Daily OHLC,yes,None,high
Packet_2026-12-13_03,https://economictimes.indiatimes.com/markets/stocks/news/market-trading-guide-voltas-gabriel-india-among-5-stocks-to-buy-on-wednesday-for-good-returns/slideshow/136566622.cms,"Market Trading Guide: Voltas, Gabriel India among 5 stocks to buy on Wednesday for good returns",LTM: symmetrical triangle breakout,swing,LTM,Daily,Rs 4470,Rs 4250,Rs 4920 (reward:risk 2.0),"Breakout with good volume, close above the 200 EMA, RSI above 60 (60.98)",Daily OHLCV,yes,None,high
Packet_2026-12-13_03,https://economictimes.indiatimes.com/markets/stocks/news/market-trading-guide-voltas-gabriel-india-among-5-stocks-to-buy-on-wednesday-for-good-returns/slideshow/136566622.cms,"Market Trading Guide: Voltas, Gabriel India among 5 stocks to buy on Wednesday for good returns",Syngene: range breakout above the upper Bollinger Band,swing,Syngene,Daily,Rs 467,Rs 444,Rs 515 (reward:risk 2.1),"Above Rs 461 resistance with volume, above the upper Bollinger Band and the 100 and 200 EMA",Daily OHLCV,yes,None,high
Packet_2026-12-13_03,https://economictimes.indiatimes.com/markets/stocks/news/market-trading-guide-voltas-gabriel-india-among-5-stocks-to-buy-on-wednesday-for-good-returns/slideshow/136566622.cms,"Market Trading Guide: Voltas, Gabriel India among 5 stocks to buy on Wednesday for good returns",Bank of India: range breakout with Supertrend and MACD,swing,Bank of India,Daily,Rs 175,Rs 167,Rs 192 (reward:risk 2.1),"Rising volume, Supertrend up, MACD above signal with green histogram",Daily OHLCV,yes,None,high
Packet_2026-12-13_03,https://economictimes.indiatimes.com/markets/stocks/news/market-trading-guide-voltas-gabriel-india-among-5-stocks-to-buy-on-wednesday-for-good-returns/slideshow/136566622.cms,"Market Trading Guide: Voltas, Gabriel India among 5 stocks to buy on Wednesday for good returns",General version: daily breakout + 200 EMA + RSI above 60 (analyst's test form),swing,NSE liquid stocks,Daily,"Close above the 20-day high, above the 200 EMA, RSI(14) above 60, volume above 1.5 times its 20-day average",5% below entry,10% above entry,All conditions on the same day,Daily OHLCV,yes,Built from the LTM and Syngene conditions,high
Packet_2026-12-13_03,https://www.business-standard.com/markets/news/sensex-zooms-900pts-intraday-as-bank-stocks-record-fii-inflows-drive-gains-126113000227_1.html,"Sensex zooms 1200 pts intraday as bank stocks, record FII flows drive gains","Nifty long above 25,500",swing,Nifty 50,Daily,"While Nifty holds above 25,500; exact trigger number not given","Daily close below 25,500","26,000, then 26,200-26,300",None,Nifty daily OHLC,yes,None,medium
Packet_2026-12-13_03,https://www.business-standard.com/markets/news/sensex-zooms-900pts-intraday-as-bank-stocks-record-fii-inflows-drive-gains-126113000227_1.html,"Sensex zooms 1200 pts intraday as bank stocks, record FII flows drive gains","Nifty breakout above 26,300",swing,Nifty 50,Daily,"Daily close above 26,300; 'decisive' number not given (test: 0.3% above)","Close back below 26,300 (analyst's test form)","27,000",None,Nifty daily OHLC,yes,None,medium
Packet_2026-12-13_03,https://www.business-standard.com/markets/news/sensex-zooms-900pts-intraday-as-bank-stocks-record-fii-inflows-drive-gains-126113000227_1.html,"Sensex zooms 1200 pts intraday as bank stocks, record FII flows drive gains","Nifty breakdown below 25,500",swing,Nifty 50,Daily,"Daily close below 25,500: short","Close back above 25,500","25,300-25,100",Book at the target; do not stay short,Nifty daily OHLC,yes,None,medium
Packet_2026-12-13_03,https://www.business-standard.com/markets/news/sensex-zooms-900pts-intraday-as-bank-stocks-record-fii-inflows-drive-gains-126113000227_1.html,"Sensex zooms 1200 pts intraday as bank stocks, record FII flows drive gains","Nifty dip purchase at 25,300-25,100",positional,Nifty 50,Daily,"Reversal close inside 25,100-25,300 (analyst's test form)","Close below 25,100 (analyst's test form)","25,500 (analyst's test form)",'If structure remains intact'; definition number not given,Nifty daily OHLC,partly,None,low
Packet_2026-12-13_03,https://www.business-standard.com/markets/news/sensex-zooms-900pts-intraday-as-bank-stocks-record-fii-inflows-drive-gains-126113000227_1.html,"Sensex zooms 1200 pts intraday as bank stocks, record FII flows drive gains",Record FII month: momentum follow-through,macro,Nifty 50 and Bank Nifty,Monthly,"After a month of record FII buying, hold Nifty for the next 1 and 3 months (analyst's test form)",not applicable,Time exit,Record = highest monthly net inflow so far,Monthly FII data,yes,Rs 1.54 trillion in November 2026,medium
Packet_2026-12-13_03,https://www.cnbctv18.com/photos/market/market-pulse-key-triggers-to-watch-before-the-december-10-trading-session-20051753.htm,Market Pulse: Key triggers to watch before the December 10 trading session,OFS pressure: buy near the floor once the offer ends,swing,PSU stocks with an OFS (example: SAIL),2-10 days (analyst's test form),"Buy at or near the floor price during the offer, or on the first close above the floor after it ends",Close 3% below the floor (analyst's test form),5 or 10 trading days after the offer (analyst's test form),Floor price at a discount to the last close,"OFS history, floor prices, daily OHLC",yes,None,medium
Packet_2026-12-13_03,https://www.cnbctv18.com/photos/market/market-pulse-key-triggers-to-watch-before-the-december-10-trading-session-20051753.htm,Market Pulse: Key triggers to watch before the December 10 trading session,Block deal pressure: buy after the price steadies near the floor,swing,Stocks with large private-equity or promoter block sales (example: Mphasis),Days,"Price holds above the deal floor for a full session (example floor: Rs 2,390)",Close below the deal floor (analyst's test form),number not given,"Stake about 9%, discount up to 5.3%","Block deal data, daily OHLC",yes,None,medium
Packet_2026-12-13_03,https://www.cnbctv18.com/photos/market/market-pulse-key-triggers-to-watch-before-the-december-10-trading-session-20051753.htm,Market Pulse: Key triggers to watch before the December 10 trading session,Fed rise plus hawkish path: be defensive,macro,"Global equities, high-beta technology",Event day,Reduce or short right after the announcement,number not given,After the market digests it; number not given,25 bps rise and 50 bps more signalled,"FOMC calendar, index intraday data",yes,None,low
Packet_2026-12-13_03,https://www.cnbctv18.com/photos/market/market-pulse-key-triggers-to-watch-before-the-december-10-trading-session-20051753.htm,Market Pulse: Key triggers to watch before the December 10 trading session,Brent steady above $91 with supply attacks: favour energy,macro,Energy producers,Days to weeks,Long energy producers while Brent closes above $91,number not given,Tension eases or Brent returns inside its range,Supply-disruption news,"Brent, energy index",partly,None,low
Packet_2026-12-13_03,https://www.livemint.com/market/stock-market-news/psu-vs-private-banks-who-is-powering-nifty-banks-record-high-rally-after-5-surge-sbi-hdfc-au-canara-target-price-11795255387777.html,"PSU vs Private banks: Who is powering Nifty Bank's record-high rally after 5% surge? SBI, HDFC, AU, Canara target price",Bank momentum continuation after a 5-day surge,swing,"Nifty Bank, PSU and private bank stocks",Daily,"After a 5-day gain of 5% or more with a 1-month gain near 16%, buy the first pullback to the 5-day or 10-day average (analyst's test form)",Below the recent swing low,Trend exhaustion; number not given (test: close below the 20-day average),Both gain conditions true,Daily OHLC,yes,None,medium
Packet_2026-12-13_03,https://www.cnbctv18.com/market/jio-platforms-share-price-clsa-sees-25-upside-target-returns-cash-flow-debt-free-returns-20048350.htm,Jio Platforms gets another bullish call as CLSA sees 25% upside; check price target,Broker initiation with more than 20% upside and free cash flow yield above 5%,positional,Large-cap stocks (example: Jio Platforms),12 months,"Buy near the price at initiation (about Rs 1,400)",number not given,"Average target Rs 1,586.60 or the CLSA target Rs 1,750","Outperform rating, upside above 20%, projected FCF yield above 5%","Broker initiation history, FCF data, prices",partly,25% upside (one broker); 13% (average),medium
Packet_2026-12-13_03,https://economictimes.indiatimes.com/markets/bonds/rbis-first-outsized-rate-hike-in-4-years-drags-indian-bonds-lower/articleshow/136442114.cms,RBI's first outsized rate hike in 4 years drags Indian bonds lower,"Rate surprise: short-end rates move on the surprise, not the decision",macro,"Short-term OIS, bonds, rate-sensitive stocks",Event day,"Surprise = actual rise minus consensus; if 25 bps or more, expect bonds to fall that day",number not given,End of day (analyst's test form),Measure against consensus,"RBI decisions, consensus polls, yields",yes,"50 bps surprise: 1-year OIS +7 bps, 2-year +8 bps",medium
Packet_2026-12-13_03,https://premium.capitalmind.in/2025/08/whats-next-for-capitalmind-momentum-the-flexi-cap-path/,What’s Next for Capitalmind Momentum? The Flexi Cap Path,"Momentum with a switch to Quality, Low Volatility or Value",investing,Indian flexi-cap stocks,Monthly (analyst's test form),Hold a momentum portfolio; switch factor in defined market conditions (number not given; test: Nifty 500 below its 200-day average),not applicable,Switch back when the condition ends,Compare with pure momentum,NSE factor index history from 2007,yes,Back-test covers 2007 to June 2025; result number not given,medium
Packet_2026-12-13_03,https://premium.capitalmind.in/2025/08/whats-next-for-capitalmind-momentum-the-flexi-cap-path/,What’s Next for Capitalmind Momentum? The Flexi Cap Path,Test momentum after tax,investing,Indian stocks,Yearly,Deduct 20% from gains held under 12 months when comparing direct momentum with a fund,not applicable,not applicable,A fund does not pay this tax on its own internal trades; the investor pays on redemption,"Trade log, tax rates",yes,STCG rose from 15% to 20%,high
Packet_2026-12-13_03,https://www.livemint.com/market/stock-market-news/us-fed-meeting-what-fomc-rate-outcome-means-for-sensex-nifty-gold-silver-rates-in-india-check-targets-stoploss-11796837085359.html,"US Fed meeting: What FOMC rate outcome means for Sensex, Nifty, gold, silver rates in India? Check targets, stop-loss","Nifty dip purchase at 25,900",swing,Nifty 50,Daily,"Reversal close within 0.3% of 25,900 (analyst's test form)","Daily close below 25,900",number not given,Market steadies after the Fed,Nifty daily OHLC,yes,None,medium
Packet_2026-12-13_03,https://www.livemint.com/market/stock-market-news/us-fed-meeting-what-fomc-rate-outcome-means-for-sensex-nifty-gold-silver-rates-in-india-check-targets-stoploss-11796837085359.html,"US Fed meeting: What FOMC rate outcome means for Sensex, Nifty, gold, silver rates in India? Check targets, stop-loss","Sensex dip purchase at 84,300",swing,Sensex,Daily,"Reversal close near 84,300 (analyst's test form)","Decisive close below 84,300",number not given,Same as above,Sensex daily OHLC,yes,None,medium
Packet_2026-12-13_03,https://www.livemint.com/market/stock-market-news/us-fed-meeting-what-fomc-rate-outcome-means-for-sensex-nifty-gold-silver-rates-in-india-check-targets-stoploss-11796837085359.html,"US Fed meeting: What FOMC rate outcome means for Sensex, Nifty, gold, silver rates in India? Check targets, stop-loss","MCX gold: buy at support, stand aside below major support",swing,MCX gold,Daily,"Reversal near Rs 1,23,000","Below Rs 1,20,000",number not given,"Do not buy fresh below Rs 1,20,000",MCX gold daily OHLC,yes,None,medium
Packet_2026-12-13_03,https://www.livemint.com/market/stock-market-news/us-fed-meeting-what-fomc-rate-outcome-means-for-sensex-nifty-gold-silver-rates-in-india-check-targets-stoploss-11796837085359.html,"US Fed meeting: What FOMC rate outcome means for Sensex, Nifty, gold, silver rates in India? Check targets, stop-loss",Silver weakness towards support,swing,MCX and spot silver,Daily,"Short on a close below $42 (notes say short near Rs 1,45,000; see comment)",Back above $42 (analyst's test form),$39,None,Silver daily OHLC,yes,None,low
Packet_2026-12-13_03,https://economictimes.indiatimes.com/markets/bonds/india-bonds-steady-as-traders-await-fed-decision/articleshow/136518768.cms,India bonds steady as traders await Fed decision,Heavy bond supply week: yields firm before the sale,macro,Indian government bonds,Week of the auction,Expect weak bonds before the sale when state supply is Rs 320 billion or more in a day; test yield change from 2 days before to the auction,number not given,Reverse 2 days after the auction (analyst's test form),New 10-year bond issued in the same week,"Auction calendar, 10-year yield",yes,None,medium
Packet_2026-12-13_03,https://economictimes.indiatimes.com/markets/bonds/india-bonds-steady-as-traders-await-fed-decision/articleshow/136518768.cms,India bonds steady as traders await Fed decision,Terminal-rate gap: add duration when the market prices in more than the forecasters,macro,"Indian bonds, gilt funds",Months,Add duration when the 1-year or 2-year OIS is clearly above the highest forecast terminal rate (6.50%) (analyst's test form),number not given,When the gap closes,OIS 6.55% against forecasts of 6.25-6.50%,"OIS, economist polls",partly,None,low
Packet_2026-12-13_03,https://economictimes.indiatimes.com/markets/commodities/news/gold-eases-as-firm-dollar-fed-hike-bets-weigh/articleshow/136311265.cms,"Gold eases as firm dollar, Fed-hike bets weigh",Avoid gold longs: dollar at a 20-month high and Fed rise priced above 90%,swing,"Gold (XAUUSD, MCX)",Daily,"No new longs, or reduce, while DXY is at a 20-month high AND the priced probability of a Fed rise is above 90%",number not given,When the dollar or rates steady; number not given,Both conditions true,"DXY, FedWatch history, gold",yes,Gold fell 6.4% in November 2026,high
Packet_2026-12-13_03,https://economictimes.indiatimes.com/markets/commodities/news/gold-eases-as-firm-dollar-fed-hike-bets-weigh/articleshow/136311265.cms,"Gold eases as firm dollar, Fed-hike bets weigh","Opposite test: buy gold when a Fed rise is over 90% priced, hold through the decision (analyst's test form)",swing,"Gold (XAUUSD, MCX)",Daily,Buy at the close before the Fed decision when the probability is above 90%,1 x daily ATR below entry,Close of the day after the decision,No larger rise and no strongly hawkish surprise,"FOMC calendar, FedWatch, gold",yes,Gold rose up to 2% overnight after the December 2026 rise (V53),high
Packet_2026-12-13_03,https://www.livemint.com/market/stock-market-news/stock-market-outlook-today-11-dec-sensex-nifty-prediction-djia-s-p-nasdaq-gift-nifty-kospi-nikkei-taiwan-cue-11796949395038.html,"Stock market outlook today, 11 Dec:Sensex, Nifty prediction-DJIA, S&P, NASDAQ, GIFT Nifty, Kospi, Nikkei, Taiwan cues",Nifty short on a close below the 20-day average,swing,Nifty 50,Daily,"Daily close below 25,650 (20-day average); conservative: below 25,500",Back above the 20-day average,"25,300",None,Nifty daily OHLC,yes,None,high
Packet_2026-12-13_03,https://www.livemint.com/market/stock-market-news/stock-market-outlook-today-11-dec-sensex-nifty-prediction-djia-s-p-nasdaq-gift-nifty-kospi-nikkei-taiwan-cue-11796949395038.html,"Stock market outlook today, 11 Dec:Sensex, Nifty prediction-DJIA, S&P, NASDAQ, GIFT Nifty, Kospi, Nikkei, Taiwan cues","Nifty dip purchase above 25,300",swing,Nifty 50,Daily,"Reversal close between 25,300 and 25,500 (analyst's test form)","Close below 25,300","26,000","Valid until 26,000 is crossed",Nifty daily OHLC,yes,None,medium
Packet_2026-12-13_03,https://www.livemint.com/market/stock-market-news/stock-market-outlook-today-11-dec-sensex-nifty-prediction-djia-s-p-nasdaq-gift-nifty-kospi-nikkei-taiwan-cue-11796949395038.html,"Stock market outlook today, 11 Dec:Sensex, Nifty prediction-DJIA, S&P, NASDAQ, GIFT Nifty, Kospi, Nikkei, Taiwan cues","Sensex breakout above 84,500",swing,Sensex,Daily,"Daily close above 84,500 (zone 84,000-84,500)","Below 83,000",number not given,"Must hold above 83,000-83,300 first",Sensex daily OHLC,yes,None,medium
Packet_2026-12-13_03,https://www.cnbctv18.com/market/sensex-nifty-end-nearly-flat-on-weekly-expiry-5-factors-that-drove-dalal-street-today-20050616.htm,"Sensex, Nifty end nearly flat on weekly expiry: 5 factors that drove Dalal Street today","Nifty correction below 25,400",positional,Nifty 50,Daily,"Daily close below 25,400: short or hedge","Close back above 25,400 (analyst's test form)","24,400, then 23,600",None,Nifty daily OHLC,yes,None,high
Packet_2026-12-13_03,https://www.cnbctv18.com/market/sensex-nifty-end-nearly-flat-on-weekly-expiry-5-factors-that-drove-dalal-street-today-20050616.htm,"Sensex, Nifty end nearly flat on weekly expiry: 5 factors that drove Dalal Street today",Reliance pullback purchase,positional,Reliance Industries,Daily,"Near Rs 1,275",number not given,number not given,Pullback only,Daily OHLC,partly,None,medium
Packet_2026-12-13_03,https://www.cnbctv18.com/market/sensex-nifty-end-nearly-flat-on-weekly-expiry-5-factors-that-drove-dalal-street-today-20050616.htm,"Sensex, Nifty end nearly flat on weekly expiry: 5 factors that drove Dalal Street today",Nifty Bank pullback purchase,positional,Nifty Bank,Daily,"Near 60,000",number not given,number not given,Pullback only,Daily OHLC,partly,None,medium
Packet_2026-12-13_03,https://www.cnbctv18.com/market/sensex-nifty-end-nearly-flat-on-weekly-expiry-5-factors-that-drove-dalal-street-today-20050616.htm,"Sensex, Nifty end nearly flat on weekly expiry: 5 factors that drove Dalal Street today",Defence order-win momentum,swing,"Bharat Forge, Data Patterns, BEL",Days,Buy on the order announcement; test next-day open,number not given,number not given (test: 5 and 20 days),Order value at least 5% of yearly revenue (analyst's test form),"Exchange filings, daily OHLC",yes,Up to 10% on the day,medium
Packet_2026-12-13_03,https://www.cnbctv18.com/market/sensex-nifty-end-nearly-flat-on-weekly-expiry-5-factors-that-drove-dalal-street-today-20050616.htm,"Sensex, Nifty end nearly flat on weekly expiry: 5 factors that drove Dalal Street today",Block-deal day weakness: avoid or short,swing,Stocks with large block deals,Days,Short or avoid on the deal day,number not given,"number not given (test: 1, 5 and 10 days)",Compare with the purchase rule in V29,"Block deal data, daily OHLC",yes,Falls of 6% to nearly 8%,medium
Packet_2026-12-13_03,https://www.cnbctv18.com/market/sensex-nifty-end-nearly-flat-on-weekly-expiry-5-factors-that-drove-dalal-street-today-20050616.htm,"Sensex, Nifty end nearly flat on weekly expiry: 5 factors that drove Dalal Street today",Gold up: buy gold lenders and jewellers,swing,"Titan, Muthoot Finance, Manappuram Finance",Days,Buy when gold rises strongly; threshold number not given (test: +2% in a day),number not given,number not given (test: 5 days),None,Gold and stock daily data,yes,Same-day gains only,low
Packet_2026-12-13_03,https://www.cnbctv18.com/market/sensex-nifty-end-nearly-flat-on-weekly-expiry-5-factors-that-drove-dalal-street-today-20050616.htm,"Sensex, Nifty end nearly flat on weekly expiry: 5 factors that drove Dalal Street today",Copper recovery: buy cable makers,swing,KEI Industries and peers,Days,Buy when copper recovers; threshold number not given,number not given,number not given,None,Copper and stock daily data,partly,Same-day gains only,low
Packet_2026-12-13_03,https://www.cnbctv18.com/market/sensex-nifty-end-nearly-flat-on-weekly-expiry-5-factors-that-drove-dalal-street-today-20050616.htm,"Sensex, Nifty end nearly flat on weekly expiry: 5 factors that drove Dalal Street today",Client raises guidance: buy the supplier,swing,Export suppliers (example: PI Industries after Kumiai),Days to weeks,Buy on the client's guidance increase,number not given,number not given (test: 20 days),Client is a large share of sales; number not given,"Client results, stock data",partly,One event,medium
Packet_2026-12-13_03,https://www.cnbctv18.com/market/atul-suri-targets-30800-for-nifty-expects-banks-and-pharma-to-lead-gains-20049838.htm,"Atul Suri targets 30,800 for Nifty, expects banks and pharma to lead gains",Multi-year range breakout,positional,Nifty 50,Weekly/monthly,"Monthly close above 26,000 (top of the 22,000-26,000 range)","number not given (test: monthly close back below 26,000)","30,800",Range has lasted 2 to 2.5 years,Nifty monthly OHLC,yes,"Target 30,800",high
Packet_2026-12-13_03,https://www.cnbctv18.com/market/atul-suri-targets-30800-for-nifty-expects-banks-and-pharma-to-lead-gains-20049838.htm,"Atul Suri targets 30,800 for Nifty, expects banks and pharma to lead gains",Bank Nifty above previous high = strength,positional,Bank Nifty and leading banks,Daily/weekly,Close above the previous swing high,number not given,Trailing stop; number not given,Nifty still below its own high (analyst's test form),Daily OHLC,yes,None,medium
Packet_2026-12-13_03,https://www.cnbctv18.com/market/atul-suri-targets-30800-for-nifty-expects-banks-and-pharma-to-lead-gains-20049838.htm,"Atul Suri targets 30,800 for Nifty, expects banks and pharma to lead gains",Early-breakout sectors lead the next rally,positional,NSE sector indices,Weekly,Buy sectors that make a 52-week high while Nifty has not (analyst's test form),number not given,Sector closes below its 20-week average (analyst's test form),Rank weekly,Sector index history,yes,Sector choice is 70-80% of the work,medium
Packet_2026-12-13_03,https://www.livemint.com/market/stock-market-news/looking-to-buy-defence-stocks-phillipcapital-picks-hal-bel-bdl-grse-as-top-bets-which-stock-offers-57-upside-11796383617945.html,"Looking to buy defence stocks? Phillip Capital picks HAL, BEL, BDL, GRSE as top bets; which stock offers 57% upside?",Defence sector overweight,investing,Indian defence stocks,Yearly,Overweight when exports grow 60% or more and the defence budget exceeds Rs 7.8 trillion,number not given,Trim when orders slow or the budget is cut,"Use growth in the budget, not an absolute number (analyst's test form)","Budget papers, export data",partly,Exports +63%,medium
Packet_2026-12-13_03,https://www.livemint.com/market/stock-market-news/looking-to-buy-defence-stocks-phillipcapital-picks-hal-bel-bdl-grse-as-top-bets-which-stock-offers-57-upside-11796383617945.html,"Looking to buy defence stocks? Phillip Capital picks HAL, BEL, BDL, GRSE as top bets; which stock offers 57% upside?",Order-book jump of 3 times or more,positional,Defence and engineering stocks (example: GRSE),Months,Buy when a contract lifts the order book to 3 times or more (Rs 130 to 448 billion),number not given,"Rs 2,400 (GRSE)","Contract signed, not only lowest bidder (analyst's test form)","Exchange filings, order books",yes,Target 8% above price,high
Packet_2026-12-13_03,https://www.livemint.com/market/stock-market-news/looking-to-buy-defence-stocks-phillipcapital-picks-hal-bel-bdl-grse-as-top-bets-which-stock-offers-57-upside-11796383617945.html,"Looking to buy defence stocks? Phillip Capital picks HAL, BEL, BDL, GRSE as top bets; which stock offers 57% upside?",Cochin Shipyard growth purchase,investing,Cochin Shipyard,To FY29,Buy at market while the order book is above Rs 220 billion,number not given,"Rs 1,780 or end of FY29",Revenue growth of 14% a year,Company reports,partly,57% upside,medium
Packet_2026-12-13_03,https://www.livemint.com/market/stock-market-news/looking-to-buy-defence-stocks-phillipcapital-picks-hal-bel-bdl-grse-as-top-bets-which-stock-offers-57-upside-11796383617945.html,"Looking to buy defence stocks? Phillip Capital picks HAL, BEL, BDL, GRSE as top bets; which stock offers 57% upside?",Mazagon Dock: submarine contract trigger,positional,Mazagon Dock,Event,"Buy on the signing of P-75(I), Rs 800-900 billion",number not given,"Rs 2,070",Order book to about Rs 1 trillion,Exchange filings,yes,Target 9% above price,medium
Packet_2026-12-13_03,https://www.livemint.com/market/stock-market-news/looking-to-buy-defence-stocks-phillipcapital-picks-hal-bel-bdl-grse-as-top-bets-which-stock-offers-57-upside-11796383617945.html,"Looking to buy defence stocks? Phillip Capital picks HAL, BEL, BDL, GRSE as top bets; which stock offers 57% upside?",BDL: high revenue growth,investing,Bharat Dynamics,FY26-29,Buy while expected revenue growth is above 30% a year and the order book is at least Rs 270 billion,number not given,Revenue growth below 20%,Expected growth 35% a year,Company reports,partly,35% a year growth,medium
Packet_2026-12-13_03,https://www.livemint.com/market/stock-market-news/looking-to-buy-defence-stocks-phillipcapital-picks-hal-bel-bdl-grse-as-top-bets-which-stock-offers-57-upside-11796383617945.html,"Looking to buy defence stocks? Phillip Capital picks HAL, BEL, BDL, GRSE as top bets; which stock offers 57% upside?",HAL and Data Patterns: broker target calls,positional,"HAL, Data Patterns",12 months (analyst's test form),Buy at market on 4 Dec 2026,number not given,"HAL Rs 6,250; Data Patterns Rs 5,120",Buy ratings kept,Daily prices,yes,15% and 16.12% upside,medium
Packet_2026-12-13_03,https://www.livemint.com/market/commodities/gold-price-forecast-fxempire-sees-potential-rally-towards-rs-1-45-lakh-10-grams-as-bullion-reclaims-key-average-11796460865014.html,Gold price forecast: FXEmpire sees potential rally towards ₹1.45 lakh/10 grams as bullion reclaims key average,Gold back above the 20-day average after a fresh low,swing,Gold (XAUUSD),Daily,Daily close above the 20-day average within 10 days (analyst's test form) of a multi-month low,"Below the swing low ($3,426)","First: 50-day average ($3,954). Second: $4,859",50-day average still falling,Gold daily OHLC,yes,None,high
Packet_2026-12-13_03,https://www.livemint.com/market/commodities/gold-price-forecast-fxempire-sees-potential-rally-towards-rs-1-45-lakh-10-grams-as-bullion-reclaims-key-average-11796460865014.html,Gold price forecast: FXEmpire sees potential rally towards ₹1.45 lakh/10 grams as bullion reclaims key average,Measured move target AB = CD,swing,Gold (XAUUSD),Daily/weekly,Use as a target only: length of the first upward leg added to the next swing low,not applicable,"$4,859",Needs a completed A-B-C,Gold daily OHLC,yes,"$4,859",medium
Packet_2026-12-13_03,https://www.livemint.com/market/commodities/gold-price-forecast-fxempire-sees-potential-rally-towards-rs-1-45-lakh-10-grams-as-bullion-reclaims-key-average-11796460865014.html,Gold price forecast: FXEmpire sees potential rally towards ₹1.45 lakh/10 grams as bullion reclaims key average,Payroll miss: gold long,intraday,Gold (XAUUSD),Event day,"Buy after the release when payrolls miss consensus by a wide margin (example: -6,000 against +90,000); margin number not given",number not given,number not given (test: end of day),Rate-rise fears present before the release,"Payroll history, consensus, 5-min gold",yes,Gold reversed a 2% fall that day,medium
Packet_2026-12-13_03,https://www.livemint.com/market/stock-market-news/carborundum-universal-shares-soar-15-on-rs-1-200-cr-infineon-deal-high-volume-should-you-buy-murugappa-group-stock-11796966949346.html,"Carborundum Universal shares soar 15% on ₹1,200-cr Infineon deal, high volume: Should you buy Murugappa Group stock?","Carborundum: wait for a close above Rs 1,180",swing,Carborundum Universal,Daily,"Daily close above Rs 1,180","Below Rs 1,100",number not given,"No trade between 1,100 and 1,180",Daily OHLC,yes,None,high
Packet_2026-12-13_03,https://www.livemint.com/market/stock-market-news/carborundum-universal-shares-soar-15-on-rs-1-200-cr-infineon-deal-high-volume-should-you-buy-murugappa-group-stock-11796966949346.html,"Carborundum Universal shares soar 15% on ₹1,200-cr Infineon deal, high volume: Should you buy Murugappa Group stock?",News gap with extreme volume: wait for the break of the event-day high (analyst's test form),swing,NSE stocks,Daily,"After a day of +10% or more with volume at least 5 times the two-week average, buy a close above that day's high within 10 days",Event-day low,"2 x risk, or 20 days",Corporate news on the same day,"Daily OHLCV, news",yes,"Event: +15%, volume 17x and 5.2x",high
Packet_2026-12-13_03,https://www.cnbctv18.com/market/fed-rate-hike-a-look-at-how-dow-jones-snp-500-nasdaq-gold-silver-us-dollar-bond-yields-reacted-afterwards-20051809.htm,"Fed Rate Hike: Here is how Wall Street, Gold, Silver, Yields reacted to the decision and commentary",Fed-day reversal: buy the recovery if the 10-year yield falls,intraday,"S&P 500, Nasdaq, Dow futures","Fed day, after the announcement","After an initial drop of 1% or more (analyst's test form), buy when price crosses back above its pre-announcement level or VWAP (analyst's test form) AND the 10-year yield is below its pre-announcement level",Low of the first sell-off,"Session close, or next session if it reverses",Decision in line with expectations (25 bps),"FOMC calendar, 5-min futures, 10-year yield",yes,"S&P -1.4%, then recovered",high
Packet_2026-12-13_03,https://www.cnbctv18.com/market/fed-rate-hike-a-look-at-how-dow-jones-snp-500-nasdaq-gold-silver-us-dollar-bond-yields-reacted-afterwards-20051809.htm,"Fed Rate Hike: Here is how Wall Street, Gold, Silver, Yields reacted to the decision and commentary",Fed-day gold long if yields fall,intraday,Gold and silver,Fed day to next day,Buy when the 10-year yield falls after a fully expected rise,Below the low before the announcement,"Gold $3,850; silver $47",Tone less hawkish than feared,"FOMC calendar, yields, gold 5-min",yes,"Gold +2%, silver +4%",high
Packet_2026-12-13_03,https://www.cnbctv18.com/market/interglobe-aviation-indigo-share-price-elara-capital-downgrades-to-sell-target-downside-crude-prices-book-profits-triggers-20046250.htm,IndiGo shares are down nearly 4% and rising crude oil prices is not the only reason behind it,Airline rally without earnings support: book profits,positional,IndiGo (airlines),Monthly,Not an entry,not applicable,Sell after a 25% gain in a month when the quarterly average fuel price is still higher than the previous quarter,"Fuel up 13% on the quarter, 35% on the year","Monthly ATF prices, stock prices",yes,Stock fell nearly 4% on the downgrade,medium
Packet_2026-12-13_03,https://www.cnbctv18.com/market/interglobe-aviation-indigo-share-price-elara-capital-downgrades-to-sell-target-downside-crude-prices-book-profits-triggers-20046250.htm,IndiGo shares are down nearly 4% and rising crude oil prices is not the only reason behind it,"Use quarterly average fuel cost, not the latest monthly cut",investing,Airlines,Quarterly,Expect margin pressure when the quarterly average ATF price rises more than fares,not applicable,not applicable,Compare quarter average with the previous quarter and year,ATF price history,yes,+13% and +35%,high
Packet_2026-12-13_03,https://www.cnbctv18.com/market/interglobe-aviation-indigo-share-price-elara-capital-downgrades-to-sell-target-downside-crude-prices-book-profits-triggers-20046250.htm,IndiGo shares are down nearly 4% and rising crude oil prices is not the only reason behind it,Rupee sensitivity of IndiGo,macro,IndiGo,Quarterly,"Estimate currency gain or loss = change in USD/INR x about Rs 1,040 crore",not applicable,not applicable,Rupee stronger = gain; weaker = loss,Quarter-end USD/INR,yes,"Rs 1,040 crore per Re 1",high
Packet_2026-12-13_03,https://www.livemint.com/market/stock-market-news/indian-shares-may-open-marginally-lower-after-fed-rate-hike-11796869460532.html,Indian shares may open marginally lower after Fed rate hike,SAIL OFS trade,swing,SAIL,Offer period,At or below Rs 148 during the offer,number not given,number not given,Same method as Rule 29.1,"Daily OHLC, OFS terms",yes,None,medium
Packet_2026-12-13_03,https://www.livemint.com/market/stock-market-news/indian-shares-may-open-marginally-lower-after-fed-rate-hike-11796869460532.html,Indian shares may open marginally lower after Fed rate hike,Coal India order news,swing,Coal India,Days,On the announcement or a break above that day's high,number not given,number not given,Order Rs 80 billion,"Filings, daily OHLC",partly,None,low
Packet_2026-12-13_03,https://www.livemint.com/market/stock-market-news/indian-shares-may-open-marginally-lower-after-fed-rate-hike-11796869460532.html,Indian shares may open marginally lower after Fed rate hike,Coforge margin expansion,investing,Coforge,To FY28,Buy on dips while reported margins move from 14.4% towards 17%,number not given,number not given (test: two quarters without progress),Check each quarter's margin,Quarterly results,partly,17% in FY28,medium
Packet_2026-12-13_03,https://www.livemint.com/market/stock-market-news/indian-shares-may-open-marginally-lower-after-fed-rate-hike-11796869460532.html,Indian shares may open marginally lower after Fed rate hike,Holding-company listing: group stocks that own the parent,positional,Tata group companies holding Tata Sons shares,Up to 6 months after approval,Buy listed holders after shareholder approval (analyst's test form),number not given,Before or at listing (analyst's test form),Approval first; stake value large compared with market value,"Shareholding data, filings",partly,None,low
Packet_2026-12-13_03,https://economictimes.indiatimes.com/markets/commodities/news/gold-recovers-from-14-month-low-focus-turns-to-us-inflation-data/articleshow/136086840.cms,Gold recovers from 14-month low; focus turns to US inflation data,Buy physical gold in parts at multi-month lows,investing,"Physical gold, gold ETF",Monthly,Buy one part each time gold makes a 12-month low (analyst's test form) and then closes higher on the week,not applicable,Hold long term,Article example: 14-month low,Gold weekly data,yes,None,low
Packet_2026-12-13_03,https://www.livemint.com/market/indian-shares-set-to-open-higher-ahead-of-the-expected-rbi-rate-hike-11796352549817.html,"Sensex, Nifty, Rupee rebound after RBI steps up inflation fight with outsized rate hike",RBI rise: long banks,swing,Nifty Bank; lenders with many low-cost deposits,Event day to days,Buy Nifty Bank right after the announcement,Below support; number not given (test: announcement-day low),number not given,"Rise of 50 bps, larger than expected","RBI dates, 5-min Nifty Bank",yes,+1.4% on the day,medium
Packet_2026-12-13_03,https://www.livemint.com/market/indian-shares-set-to-open-higher-ahead-of-the-expected-rbi-rate-hike-11796352549817.html,"Sensex, Nifty, Rupee rebound after RBI steps up inflation fight with outsized rate hike",RBI rise: short realty and auto,swing,"Nifty Realty, Nifty Auto",Event day to days,Sell on weakness after the announcement,Above the recent swing high,number not given,Rise of 50 bps,"RBI dates, sector data",yes,"Realty -1.5%, auto -0.5%",medium
Packet_2026-12-13_03,https://www.livemint.com/market/indian-shares-set-to-open-higher-ahead-of-the-expected-rbi-rate-hike-11796352549817.html,"Sensex, Nifty, Rupee rebound after RBI steps up inflation fight with outsized rate hike","RBI rise pair: long Nifty Bank, short realty (analyst's test form)",swing,Nifty Bank and realty stocks,Event day to 5 days,Equal value on both sides 15 minutes after the announcement,2% loss on the pair,5 trading days,Any rise larger than consensus,"RBI dates, sector data",yes,Difference of 2.9 points on one event,high
Packet_2026-12-13_03,https://www.cnbctv18.com/market/us-stock-market-today-nasdaq-sp-500-and-dow-decline-as-tesla-nvidia-lead-tech-sell-off-20050036.htm,"US stock market today: Nasdaq, S&P 500 and Dow decline as Tesla, Nvidia lead tech sell-off",Regulatory shock in a sector leader: reduce or short the group,swing,US AI and technology stocks,Days,Short on a break below the news-day low,Above the recent swing high,Steadying near support; number not given,"Probe, delayed filing or cancelled deal at a sector leader","News log, daily OHLC",partly,"Tesla -10%, Nvidia -5%",medium
Packet_2026-12-13_03,https://www.cnbctv18.com/market/us-stock-market-today-nasdaq-sp-500-and-dow-decline-as-tesla-nvidia-lead-tech-sell-off-20050036.htm,"US stock market today: Nasdaq, S&P 500 and Dow decline as Tesla, Nvidia lead tech sell-off",Buyback run-up,swing,Indian stocks announcing buybacks,Days to weeks,Buy on the announcement only if the price is below the buyback price,Below the announcement-day low,"Near the buyback price, or when the run-up ends","Buyback price, size and tender or market route known","Buyback filings, daily OHLC",yes,Example: up to 82.5 lakh shares at Rs 220,medium
Packet_2026-12-13_03,https://www.livemint.com/market/stock-market-news/divis-lab-icici-bk-oberoi-realty-shares-top-3-stocks-to-buy-on-1-dec-check-expected-returns-stop-loss-target-price-11796086488835.html,"Divis Lab, ICICI Bk, Oberoi Realty shares: Top 3 stocks to buy on 1 Dec; check expected returns, stop loss, target price",Divi's Lab breakout,swing,Divi's Laboratories,Daily,"Rs 12,159","Rs 11,800","Rs 12,700 (reward:risk 1.5)","All-time-high breakout above 11,800; price above the 9 DEMA",Daily OHLC,yes,None,high
Packet_2026-12-13_03,https://www.livemint.com/market/stock-market-news/divis-lab-icici-bk-oberoi-realty-shares-top-3-stocks-to-buy-on-1-dec-check-expected-returns-stop-loss-target-price-11796086488835.html,"Divis Lab, ICICI Bk, Oberoi Realty shares: Top 3 stocks to buy on 1 Dec; check expected returns, stop loss, target price",ICICI Bank flag breakout,swing,ICICI Bank,Daily,"Rs 1,685","Rs 1,630","Rs 1,780 (reward:risk 1.7)",Pole-and-flag breakout with a bullish Marubozu,Daily OHLC,yes,None,high
Packet_2026-12-13_03,https://www.livemint.com/market/stock-market-news/divis-lab-icici-bk-oberoi-realty-shares-top-3-stocks-to-buy-on-1-dec-check-expected-returns-stop-loss-target-price-11796086488835.html,"Divis Lab, ICICI Bk, Oberoi Realty shares: Top 3 stocks to buy on 1 Dec; check expected returns, stop loss, target price",Oberoi Realty channel breakout,swing,Oberoi Realty,Daily,"Rs 1,985","Rs 1,925","Rs 2,100 (reward:risk 1.9)","Channel breakout near 2,000 with a bullish Marubozu",Daily OHLC,yes,None,high
Packet_2026-12-13_03,https://www.livemint.com/market/stock-market-news/divis-lab-icici-bk-oberoi-realty-shares-top-3-stocks-to-buy-on-1-dec-check-expected-returns-stop-loss-target-price-11796086488835.html,"Divis Lab, ICICI Bk, Oberoi Realty shares: Top 3 stocks to buy on 1 Dec; check expected returns, stop loss, target price","Nifty above 26,100",intraday,Nifty 50,1 Dec 2026,"Holds above 26,100","26,000 or 25,900","26,300, then 26,500",None,Nifty intraday,yes,None,medium
Packet_2026-12-13_03,https://www.livemint.com/market/stock-market-news/divis-lab-icici-bk-oberoi-realty-shares-top-3-stocks-to-buy-on-1-dec-check-expected-returns-stop-loss-target-price-11796086488835.html,"Divis Lab, ICICI Bk, Oberoi Realty shares: Top 3 stocks to buy on 1 Dec; check expected returns, stop loss, target price","Bank Nifty above 64,750",intraday,Bank Nifty,1 Dec 2026,"Holds above 64,750","64,500 or 64,250","65,000, then 65,500",None,Bank Nifty intraday,yes,None,medium
Packet_2026-12-13_03,https://www.livemint.com/market/stock-market-news/divis-lab-icici-bk-oberoi-realty-shares-top-3-stocks-to-buy-on-1-dec-check-expected-returns-stop-loss-target-price-11796086488835.html,"Divis Lab, ICICI Bk, Oberoi Realty shares: Top 3 stocks to buy on 1 Dec; check expected returns, stop loss, target price","Marubozu breakout, general version (analyst's test form)",swing,NSE liquid stocks,Daily,"Candle body at least 90% of its range, closing above the 20-day high; buy at the close",Low of the Marubozu,"2 x risk, or 10 days",Price above the 50-day average,Daily OHLC,yes,Built from the ICICI and Oberoi setups,high
Packet_2026-12-13_03,https://www.cnbctv18.com/market/stocks/beml-growth-defence-railway-orders-hcl-tech-coforge-fortis-apollo-hospitals-mayuresh-joshi-alpha-article-20050262.htm,"BEML targets 25% growth on defence, railways; IT stocks look attractive: Mayuresh Joshi",Order-backed growth with margin expansion,investing,Capital goods (example: BEML),2 years,Buy when expected sales growth is 22% or more and margin expansion is 200 bps or more,number not given,Margins stop rising for two quarters (analyst's test form),Orders spread over several segments,"Quarterly results, order book",partly,"22-25% growth, 200-300 bps",medium
Packet_2026-12-13_03,https://www.cnbctv18.com/market/stocks/beml-growth-defence-railway-orders-hcl-tech-coforge-fortis-apollo-hospitals-mayuresh-joshi-alpha-article-20050262.htm,"BEML targets 25% growth on defence, railways; IT stocks look attractive: Mayuresh Joshi",Debt-free niche leader with margin near 20%,investing,Machinery (example: Action Construction Equipment),Years,"Buy when margin rises by 2 points towards 20%, debt is zero and the company leads its niche",number not given,Margin falls or the cycle peaks,Strong return on equity; number not given,"Results, balance sheet",partly,Margin 18% to nearly 20%,medium
Packet_2026-12-13_03,https://www.cnbctv18.com/market/stocks/beml-growth-defence-railway-orders-hcl-tech-coforge-fortis-apollo-hospitals-mayuresh-joshi-alpha-article-20050262.htm,"BEML targets 25% growth on defence, railways; IT stocks look attractive: Mayuresh Joshi",IT after a long underperformance,investing,"HCLTech, Coforge",Years,Buy when constant-currency growth and margins both improve after 2 years of lagging,number not given,Growth slows or valuation is stretched; number not given,AI revenue growing,Quarterly results,partly,None,low
Packet_2026-12-13_03,https://www.cnbctv18.com/market/stocks/beml-growth-defence-railway-orders-hcl-tech-coforge-fortis-apollo-hospitals-mayuresh-joshi-alpha-article-20050262.htm,"BEML targets 25% growth on defence, railways; IT stocks look attractive: Mayuresh Joshi",Price-cap risk: reduce hospitals,investing,Hospital stocks (example: Fortis),Months,No new purchase while a price-cap paper is open,not applicable,Book profit after a strong rise,Prefer only the top names (Apollo),"Policy papers, filings",no,None,low
Packet_2026-12-13_03,https://www.cnbctv18.com/market/stocks/beml-growth-defence-railway-orders-hcl-tech-coforge-fortis-apollo-hospitals-mayuresh-joshi-alpha-article-20050262.htm,"BEML targets 25% growth on defence, railways; IT stocks look attractive: Mayuresh Joshi",Buyback run-up (repeat of Rule 62.2),swing,NIIT Learning Systems,Days,Buy below the Rs 220 buyback price after the announcement,number not given,Near Rs 220,82.5 lakh shares,"Filings, daily OHLC",yes,None,medium
Packet_2026-12-13_03,https://www.livemint.com/market/stock-market-news/banking-stocks-hit-the-accelerator-nifty-bank-index-up-18-in-1-month-hdfc-bank-sbi-icici-bank-9-best-stocks-to-buy-11795758901361.html,"Banking stocks hit the accelerator! Nifty Bank index up 18% in 1 month; HDFC Bank, SBI, ICICI Bank- 9 best stocks to buy",Rate rise lifts margins: long banks,positional,Nifty Bank,1-4 quarters,Buy after a repo rise while the EBLR share of floating loans is about 68%,System slippage above 1.2% or credit growth below 12% (limits added by the note-maker),"Margin peaks, or loan growth below 15% (added by the note-maker)",Loans reprice faster than deposits,"RBI data, bank results",yes,None,medium
Packet_2026-12-13_03,https://www.livemint.com/market/stock-market-news/banking-stocks-hit-the-accelerator-nifty-bank-index-up-18-in-1-month-hdfc-bank-sbi-icici-bank-9-best-stocks-to-buy-11795758901361.html,"Banking stocks hit the accelerator! Nifty Bank index up 18% in 1 month; HDFC Bank, SBI, ICICI Bank- 9 best stocks to buy",PSU bank discount trade,investing,PSU against private banks,Quarterly,Overweight PSU banks when their price-to-book is 40% or more below private banks AND gross slippage is 0.65% or lower,Gross slippage above 1.0% (added by the note-maker),"Discount below 25%, or price-to-book above 1.8 (added by the note-maker)",RoE improving,"P/B and slippage by bank, quarterly",yes,"Discount 45%, slippage 0.61%",high
Packet_2026-12-13_03,https://www.livemint.com/market/stock-market-news/banking-stocks-hit-the-accelerator-nifty-bank-index-up-18-in-1-month-hdfc-bank-sbi-icici-bank-9-best-stocks-to-buy-11795758901361.html,"Banking stocks hit the accelerator! Nifty Bank index up 18% in 1 month; HDFC Bank, SBI, ICICI Bank- 9 best stocks to buy",Regional bank screen,investing,Mid and small private banks,Quarterly,"Loan growth 18% or more, RoE 17% or more, gross slippage 0.55% or lower",Quarterly slippage above 0.9% (added by the note-maker),RoE below 14% (added by the note-maker) or target reached,Example: Karur Vysya Bank,Quarterly results,yes,"18.2% growth, 17.5% RoE",high
Packet_2026-12-13_03,https://www.livemint.com/market/stock-market-news/gold-silver-prices-stage-stunning-comeback-after-15-month-low-can-the-rally-sustain-key-levels-trading-strategy-11795851316845.html,"Gold, silver prices stage stunning comeback after 15-month low: Can the rally sustain? Key levels, trading strategy",Gold range trade,swing,"Gold (XAUUSD, MCX)",Daily,"Buy near $3,550 (Rs 1,21,500)","number not given (test: close below $3,520)","$3,700 (Rs 1,27,000)",Only while no new trend starts,Gold daily OHLC,yes,None,high
Packet_2026-12-13_03,https://www.livemint.com/market/stock-market-news/gold-silver-prices-stage-stunning-comeback-after-15-month-low-can-the-rally-sustain-key-levels-trading-strategy-11795851316845.html,"Gold, silver prices stage stunning comeback after 15-month low: Can the rally sustain? Key levels, trading strategy",Silver range trade,swing,Silver,Daily,"Buy near $41 (Rs 1,45,000)",number not given (test: close below $40),"$44 (Rs 1,55,000)",Only while no new trend starts,Silver daily OHLC,yes,None,high
Packet_2026-12-13_03,https://www.livemint.com/market/stock-market-news/gold-silver-prices-stage-stunning-comeback-after-15-month-low-can-the-rally-sustain-key-levels-trading-strategy-11795851316845.html,"Gold, silver prices stage stunning comeback after 15-month low: Can the rally sustain? Key levels, trading strategy",MCX gold wide range,swing,MCX gold,Daily,"Buy near Rs 1,22,000",number not given,"Rs 1,28,500, or $3,675-3,700",None,MCX gold daily OHLC,yes,None,medium
Packet_2026-12-13_03,https://www.cnbctv18.com/market/indian-stocks-upside-crude-oil-ai-spending-nifty-nomura-saion-mukherjee-alpha-article-20050313.htm,Indian stocks could gain over 20% if crude cools and AI spending slows: Nomura's Saion Mukherjee,India as a hedge to the AI trade,macro,Nifty against Nasdaq or semiconductors,Months,Add India when crude trends down from $90 AND global AI shares weaken; test: both below their 100-day averages,number not given,Forward P/E reaches 20,Both conditions,"Brent, semiconductor index, Nifty forward P/E",partly,More than 20% upside,medium
Packet_2026-12-13_03,https://www.cnbctv18.com/market/indian-stocks-upside-crude-oil-ai-spending-nifty-nomura-saion-mukherjee-alpha-article-20050313.htm,Indian stocks could gain over 20% if crude cools and AI spending slows: Nomura's Saion Mukherjee,Export theme basket,investing,"Auto parts, electronics manufacturing, pharma, power equipment, EV/internet",Years,Buy strong companies; criteria number not given,number not given,Slowdown or extreme valuation; number not given,Avoid pockets of overvaluation,Sector data,no,None,low
Packet_2026-12-13_03,https://www.cnbctv18.com/market/indian-stocks-upside-crude-oil-ai-spending-nifty-nomura-saion-mukherjee-alpha-article-20050313.htm,Indian stocks could gain over 20% if crude cools and AI spending slows: Nomura's Saion Mukherjee,Buyback run-up (repeat of Rule 62.2),swing,NIIT Learning Systems,Days,Buy below Rs 220 after the announcement,number not given,"Tender, or sell near Rs 220",82.5 lakh shares,"Filings, daily OHLC",yes,None,medium
Packet_2026-12-13_03,https://www.livemint.com/market/commodities/gold-silver-prices-today-crash-or-recovery-fed-rate-hike-fears-trigger-decline-whats-next-kitco-shares-targets-11796103441979.html,"Gold, silver prices today: Crash or recovery? Fed rate hike fears trigger decline; what's next? Kitco shares targets","Gold long above $3,650",swing,Gold (XAUUSD),Daily,"Daily close above $3,650","number not given (test: close below $3,607.70)","$3,700, then $3,705.91",None,Gold daily OHLC,yes,None,high
Packet_2026-12-13_03,https://www.livemint.com/market/commodities/gold-silver-prices-today-crash-or-recovery-fed-rate-hike-fears-trigger-decline-whats-next-kitco-shares-targets-11796103441979.html,"Gold, silver prices today: Crash or recovery? Fed rate hike fears trigger decline; what's next? Kitco shares targets","Gold short below $3,607.70",swing,Gold (XAUUSD),Daily,"Daily close below $3,607.70","number not given (test: close above $3,650)","$3,578.21, then $3,500-3,520",None,Gold daily OHLC,yes,None,high
Packet_2026-12-13_03,https://www.livemint.com/market/commodities/gold-silver-prices-today-crash-or-recovery-fed-rate-hike-fears-trigger-decline-whats-next-kitco-shares-targets-11796103441979.html,"Gold, silver prices today: Crash or recovery? Fed rate hike fears trigger decline; what's next? Kitco shares targets",Silver long above $45,swing,Silver,Daily,Daily close above $45,number not given (test: close below $44.50),$47-47.50,Ignore the $45.086 target; it is only 0.2% away,Silver daily OHLC,yes,None,high
Packet_2026-12-13_03,https://www.livemint.com/market/commodities/gold-silver-prices-today-crash-or-recovery-fed-rate-hike-fears-trigger-decline-whats-next-kitco-shares-targets-11796103441979.html,"Gold, silver prices today: Crash or recovery? Fed rate hike fears trigger decline; what's next? Kitco shares targets",Silver short below $42.58,swing,Silver,Daily,Daily close below $42.58,number not given (test: close above $44.50),"$41.832, then $40.50-41",None,Silver daily OHLC,yes,None,high
Packet_2026-12-13_03,kozesVBKkg4,2 Stupid Simple VWAP Trading Strategies,Opening return to VWAP,intraday,S&P 500 futures (ES),First 15-20 minutes,Long when price is below VWAP 15-20 minutes after the open (long side inferred from the target); distance number not given (test: at least 1 standard deviation),number not given (test: session low),Touch of VWAP,Skip strong gap-down trend days (analyst's test form),1-min OHLCV,yes,None,medium
Packet_2026-12-13_03,pL36XNSFt7Y,Stoploss Hunting Strategy  || Master SL hunting in 10 mins  || Angel One,"Sell the pullback, stop beyond 61.8%",intraday,"Nifty, Bank Nifty or stocks (analyst's test form)",Timeframe not given,Short when a bounce in a downtrend reaches 50-61.8% of the last fall and a bearish candle closes (analyst's test form),Just above the 61.8% level; buffer number not given,number not given (test: previous low),Strong selling pressure; definition number not given (test: price below the 20 EMA and VWAP),Intraday OHLC,yes,Bounce does not exceed 61.8% in a strong fall,medium
```

ALL VIDEOS DONE: 77


=====

# Packet_2026-12-13_04 - Answer

**Reading notes**

- Only the filtered lines in the bundle were used; the videos themselves were not watched.
- "Analyst's test form" or "test:" marks a value added to make a rule testable. The speaker did not give it.
- Several long transcripts (Videos 5, 8, 10 and 17 in particular) stop mid-sentence at the bundle's length limit, so later rules may be missing.
- Most of this packet is long-term investing and valuation. Short-term trading rules are in Videos 5 and 10.
- References such as V10 mean a video in this packet unless another packet is named.

### Video 1: Ben Felix: Stock Picking Is Dead | Investi (Ep. 59) | Investi | 2uJq7OQhpGg

Useful: PARTLY

**A. Key points**

1. A plain index fund is claimed to beat about 90% of professional managers; another line says 95% over 30 years.
2. Picking 20 stocks gives a high chance of missing the few top performers that drive most of the market's return.
3. High prices mean low expected returns over about the next 10 years, whether the cause is a lower required return or over-optimistic cash flow forecasts. US valuations are near tech-bubble levels.
4. From 1968 to 1982 US stocks gave about 0% real return. In such periods nominal returns could exceed 7%, but inflation was equally high.
5. The S&P 500 itself has roughly 35% in one group of companies. Micron fell about 35% and SanDisk about 55% in a month (another line says 40%). (transcript may be wrong)
6. Covered-call funds paying a 12% distribution are not giving a guaranteed return; they sell the upside.
7. A young person with $2 million of future earnings and $10,000 invested is far below the ideal equity exposure.
8. Alternative to stock picking: systematically buy companies with low prices and high profitability.
9. Thematic ETFs tend to be launched after the boom (raised as a question; the answer is cut).

**B. Rules**

**Rule 1.1: Index instead of 20 hand-picked stocks**

- Type: investing
- Market: Broad equity index
- Timeframe: 30 years
- Entry: Hold a broad index fund
- Stop: not applicable
- Exit: not applicable
- Conditions: Compare with random 20-stock portfolios from the same index (analyst's test form)
- Data needed: Index and all-stock return history including delisted stocks
- Testable: yes
- Claim: Beats 90% (or 95%) of professionals
- Clarity: high

**Rule 1.2: Low price + high profitability screen**

- Type: investing
- Market: Broad stock universe
- Timeframe: Yearly (analyst's test form)
- Entry: Buy stocks that are both cheap and highly profitable; cut-offs number not given (test: best third on each)
- Stop: not applicable
- Exit: Yearly rebalance (analyst's test form)
- Conditions: Rules only, no judgement
- Data needed: P/B or P/E, operating profitability, returns
- Testable: yes
- Claim: None
- Clarity: medium

**Rule 1.3: High valuation = low 10-year return**

- Type: macro
- Market: US stocks
- Timeframe: 10 years
- Entry: Plan with a lower return when valuation is near its record; do not use it to sell
- Stop: not applicable
- Exit: not applicable
- Conditions: Compare starting valuation with the next 10-year return
- Data needed: Long P/E history, index returns
- Testable: yes
- Claim: Returns should be lower from today's level
- Clarity: medium

**Rule 1.4: Avoid covered-call funds bought for yield**

- Type: investing
- Market: Covered-call index funds
- Timeframe: Multi-year
- Entry: Compare total return, not the 12% payout, with the same index
- Stop: not applicable
- Exit: not applicable
- Conditions: After tax and fees
- Data needed: Fund NAV, distributions, index total return
- Testable: yes
- Claim: 12% distribution is not a return
- Clarity: high

**Rule 1.5: Avoid newly launched thematic funds**

- Type: investing
- Market: Thematic ETFs and funds
- Timeframe: 3-5 years after launch (analyst's test form)
- Entry: Do not buy in the launch period
- Stop: not applicable
- Exit: not applicable
- Conditions: Compare with the broad index after launch
- Data needed: Fund launch dates, NAVs
- Testable: yes
- Claim: Themes launch after the boom
- Clarity: medium

**C. Forecasts to track**

- US stocks: below-average returns over the 10 years from 2026 (year inferred; number not given).

**D. Comment**

- The covered-call check applies directly to option-income products sold in India: always compare total return.
- The 90% and 95% claims use different groups and periods, so they cannot be compared.

---

### Video 2: Session 30: Market Timing - Setting the Table | Aswath Damodaran | 2wYJJ_bw1QM

Useful: PARTLY

**A. Key points**

1. Asset mix should be based on risk aversion and time horizon.
2. He would bet that 50-60% of the difference in 20-year returns between investors comes from asset allocation, not stock choice.
3. A 1986 study found 93.6% of the variation in quarterly performance came from the mix of stocks, bonds and cash. Later work (Ibbotson) puts it at about 40-50%.
4. Avoiding only the 50 worst months in 45 years would nearly double the annual return; heard as '11.2% to 9%'. (transcript may be wrong)
5. Market timing raises trading, and many studies that show success ignore transaction costs.
6. Timing tools: technical indicators used on the index, mean reversion (P/E, interest rates) and macro variables.

**B. Rules**

**Rule 2.1: Count switching costs in every market-timing test**

- Type: other
- Market: Equity against cash or bonds
- Timeframe: Monthly
- Entry: Any timing signal
- Stop: not applicable
- Exit: Signal change
- Conditions: Report results before and after brokerage, taxes and slippage
- Data needed: Signal history, cost and tax rates
- Testable: yes
- Claim: Many successful studies are before costs
- Clarity: high

**Rule 2.2: P/E mean-reversion timing**

- Type: macro
- Market: Equity index
- Timeframe: Monthly, multi-year holding
- Entry: Raise the equity share when P/E is below its long-term average, lower it when above; bands number not given (test: 20% either side)
- Stop: not applicable
- Exit: P/E back at the average
- Conditions: Assumes history repeats
- Data needed: Index P/E history
- Testable: yes
- Claim: None
- Clarity: medium

**Rule 2.3: Worst-month exposure test**

- Type: other
- Market: Equity index
- Timeframe: Monthly
- Entry: Run any timing rule and count how many of the 50 worst AND 50 best months it avoids
- Stop: not applicable
- Exit: not applicable
- Conditions: Both lists must be checked
- Data needed: 45 years of monthly returns, or the longest available
- Testable: yes
- Claim: Missing the 50 worst months nearly doubles returns
- Clarity: high

**C. Forecasts to track**

- None.

**D. Comment**

- The worst-months figure is hindsight. Worst and best months cluster, so a rule that avoids one usually misses the other.
- '93.6%' is about variation over time within a fund, not the difference between investors; it is often misquoted.

---

### Video 3: Is Small Cap Value Worth It? Ben Felix Explains the Truth About AVUV & Factor Investing | BiggerPockets Money | 7v8phD7WiDU

Useful: YES

**A. Key points**

1. Beyond the market premium, investors can tilt to small-cap, value, high profitability and low investment.
2. A low P/E can hide heavy debt; compare the whole enterprise (equity plus debt).
3. High CAPE is evidence of weaker returns over the next 10 years, but there are many cases of high returns from a very high CAPE. Use it to adjust saving and spending, not to switch countries.
4. The US had a decade or more of about 0% return; small-cap value did well in past periods when CAPE was high and market returns were low.
5. Model equity mix: 75% total market, 25% small-cap value.
6. 100% small-cap value gives very large tracking error.
7. AVUV was up about 42% in a year against 28% for the S&P 500.
8. Withdrawal rates: 4% rule; 'low threes' for early retirees; higher may be possible with factor tilts.

**B. Rules**

**Rule 3.1: 75% market + 25% small-cap value**

- Type: investing
- Market: US ETFs; adapt to Indian index and small-cap value funds
- Timeframe: 10+ years
- Entry: Hold 75% total market and 25% small-cap value
- Stop: not applicable
- Exit: Yearly rebalance (analyst's test form)
- Conditions: Must be held through long lagging periods
- Data needed: Market and small-value index returns
- Testable: yes
- Claim: AVUV +42% against S&P +28% in one year
- Clarity: high

**Rule 3.2: Use enterprise value, not P/E, when debt is high**

- Type: investing
- Market: All non-financial stocks
- Timeframe: At purchase
- Entry: Reject a low-P/E stock if EV/EBIT is not also low; cut-off number not given
- Stop: not applicable
- Exit: not applicable
- Conditions: Excludes banks and NBFCs (analyst's test form)
- Data needed: Debt, cash, EBIT, market value
- Testable: yes
- Claim: None
- Clarity: high

**Rule 3.3: CAPE changes saving rate, not asset location**

- Type: investing
- Market: Personal plan
- Timeframe: Yearly
- Entry: Save a little more when CAPE is high, spend a little more when low; amount number not given
- Stop: not applicable
- Exit: not applicable
- Conditions: No switching between countries on relative CAPE
- Data needed: CAPE
- Testable: partly
- Claim: None
- Clarity: medium

**Rule 3.4: Low withdrawal for early retirement**

- Type: investing
- Market: Retirement portfolio
- Timeframe: 50 years
- Entry: Withdraw in the low 3% range of the starting portfolio, raised with inflation
- Stop: not applicable
- Exit: not applicable
- Conditions: 4% is the standard 30-year rule
- Data needed: Long return and inflation history
- Testable: yes
- Claim: Low 3% for early retirees, 4% standard
- Clarity: medium

**C. Forecasts to track**

- None.

**D. Comment**

- The EV check is the most useful rule for Indian stock screens, where low P/E often comes with heavy debt.
- One-year AVUV results prove nothing; V6 shows the same style lagging for ten years.
- Withdrawal rates come from US data; Indian inflation and bond returns need their own test.

---

### Video 4: Session 8:  Introduction to Equity Valuation | Aswath Damodaran | 82V2CafoYs0

Useful: PARTLY

**A. Key points**

1. Dividend model example: last dividend $4, growth 2% for ever, cost of equity 8%. Value = 4 x 1.02 / (0.08 - 0.02) = $68.
2. Free cash flow to equity example: $4.25 could have been paid. Value = 4.25 x 1.02 / 0.06 = $72.25. The transcript says $17.25. (transcript may be wrong)
3. Use next year's cash flow in a perpetual growth formula, not last year's.
4. Rely on cash flow that could be paid, not on dividends actually paid.
5. After-tax cost of debt of 3% with a 40% tax rate. Weights in the cost of capital use market values.
6. Value the equity directly, or value the business and subtract debt; with consistent inputs both agree.

**B. Rules**

**Rule 4.1: Stable-company value = next year's free cash flow to equity / (cost of equity - growth)**

- Type: investing
- Market: Mature, slow-growing companies
- Timeframe: Long term
- Entry: Buy when price is below the value; margin number not given (test: 20%)
- Stop: not applicable
- Exit: Price above value
- Conditions: Growth must be below the risk-free rate (analyst's test form); use cash flow after reinvestment and debt
- Data needed: Net income, capex, working capital, debt flows, beta
- Testable: yes
- Claim: Example value $72.25 against $68 on dividends
- Clarity: high

**Rule 4.2: Dividend gap check**

- Type: investing
- Market: Cash-rich companies
- Timeframe: Yearly
- Entry: Compare free cash flow to equity with dividends plus buybacks; flag companies paying much less
- Stop: not applicable
- Exit: not applicable
- Conditions: Example: could pay $4.25, paid $4
- Data needed: Cash flow statements
- Testable: yes
- Claim: None
- Clarity: high

**C. Forecasts to track**

- None.

**D. Comment**

- The formula is exact but very sensitive: growth of 3% instead of 2% lifts $68 to about $82.
- For Indian companies use a rupee risk-free rate and rupee growth; do not mix currencies.

---

### Video 5: STEAL This SIMPLE Trading Strategy from The WORLD's #2 Futures Trader - Marci Silfrain | Chart Fanatics | AVVM-FyewLg

Useful: YES

**A. Key points**

1. Repeating trendline pattern, shown mainly on downtrends; the inverse works the other way.
2. Measure the distance from the lowest point of the pattern to the trendline above it, then project that distance from the breakout candle. Example: $20 distance is added to the candle's high.
3. Entry: wait for a real candle close beyond the trendline, ideally also beyond the middle Bollinger Band. A second method is to enter when one of the small levels breaks.
4. Stop just beyond the high (short) or low (long) of the signal candle. The distance to the stop must be less than or equal to the expected gain.
5. The first one or two patterns in a trend work best. Break a long move into separate patterns with their own trendlines.
6. Charts used: 1, 5, 10 and 30 minutes, and daily. With a daily pattern, wait for the same direction on a lower timeframe.
7. Leave if price simply whips up and down; keep a fixed maximum loss on all trades.
8. 2008 study quoted from memory: buying the New York open and selling the close lost about 45%; buying the close and selling the next open gained about 8%.
9. A 2-3% one-day index fall is statistically uncommon.
10. Contrary sign: when general news channels lead with a market crash, the move may be ending. The 2022 AI bull run retraced 50% at one low.

**B. Rules**

**Rule 5.1: Trendline break with a measured target (long)**

- Type: swing
- Market: Futures: Nasdaq, silver, gold; any liquid market
- Timeframe: 5, 10, 30 min or daily
- Entry: In a downtrend, buy when a candle CLOSES above the falling trendline and above the middle Bollinger Band; band settings number not given (test: 20, 2)
- Stop: Just below the low of the signal candle
- Exit: Distance from the pattern low up to the trendline, added to the high of the signal candle
- Conditions: Stop distance must be no more than the target distance; take only the first or second pattern
- Data needed: OHLC
- Testable: partly
- Claim: None for the method
- Clarity: high

**Rule 5.2: Trendline break with a measured target (short)**

- Type: swing
- Market: Same
- Timeframe: 1, 5, 10, 30 min or daily
- Entry: In an uptrend, sell when a candle closes below the rising trendline and below the middle Bollinger Band
- Stop: Just above the high of the signal candle
- Exit: Pattern height subtracted from the low of the signal candle
- Conditions: Same as above
- Data needed: OHLC
- Testable: partly
- Claim: None
- Clarity: high

**Rule 5.3: Daily pattern, lower-timeframe entry**

- Type: intraday
- Market: Futures
- Timeframe: Daily for direction; 5 or 1 min for entry
- Entry: Wait for price to come back towards the low of the bullish daily pattern, then take the same pattern on 5 or 1 min
- Stop: Lower-timeframe signal candle
- Exit: Lower-timeframe measured move first
- Conditions: Both timeframes in the same direction
- Data needed: Daily and 1-5 min OHLC
- Testable: partly
- Claim: None
- Clarity: medium

**Rule 5.4: Overnight against intraday return**

- Type: swing
- Market: S&P 500; test on Nifty and Nifty futures
- Timeframe: Daily
- Entry: Buy at the close, sell at the next open
- Stop: number not given
- Exit: Next open
- Conditions: Compare with open-to-close returns, by bear and bull market
- Data needed: Daily open and close
- Testable: yes
- Claim: 2008 crash: overnight +8%, intraday -45%
- Clarity: high

**Rule 5.5: Crash headline as a contrary sign**

- Type: positional
- Market: Any market after a sharp fall
- Timeframe: Days to weeks
- Entry: Look for a long setup only after general news channels make the fall their main story
- Stop: number not given
- Exit: number not given
- Conditions: Needs a price trigger as well
- Data needed: News archive, prices
- Testable: no
- Claim: None
- Clarity: low

**Rule 5.6: Day already down more than 2%**

- Type: intraday
- Market: Nasdaq
- Timeframe: Intraday
- Entry: Do not open new shorts after a 2% fall; look for reversal patterns
- Stop: number not given
- Exit: number not given
- Conditions: A 3% day is uncommon
- Data needed: Daily and intraday OHLC
- Testable: yes
- Claim: 3% falls do not happen often
- Clarity: medium

**C. Forecasts to track**

- None.

**D. Comment**

- Best idea: the target and stop are both measured, and the trade is skipped if the target is smaller than the stop.
- Drawing the trendline is subjective. For a test, define it by two pivot highs (for example 3-bar pivots).
- The overnight claim fits history roughly: +8% and -45% together give about -41%, near the actual 2008 fall. Overnight costs and gaps must be included. Source text stops at its length limit.

---

### Video 6: Dimensional (DFA) vs. Vanguard | Ben Felix | JfknibBat2A

Useful: PARTLY

**A. Key points**

1. Five factors (market, size, value, profitability, investment) explain about 95% of return differences between diversified portfolios.
2. Return premiums have shrunk in the US in recent decades but stayed stronger in other markets.
3. DFA US small-cap value lagged the Vanguard 500 by 4.5 percentage points a year over the 10 years to 14 February 2025, and by 6.3 points a year from 1993 to February 2000.
4. In the 'lost decade' that followed, small-cap value returned more than 9% a year while the US market was flat.

**B. Rules**

**Rule 6.1: Small-cap value after a long lag**

- Type: investing
- Market: Small-cap value against the large-cap index
- Timeframe: 5-10 years
- Entry: Test: tilt to small-cap value when it has lagged the large-cap index by 4 points a year or more over 10 years (analyst's test form)
- Stop: not applicable
- Exit: After 5-10 years
- Conditions: Two past cases only
- Data needed: Small-value and large-cap index returns
- Testable: yes
- Claim: After a 6.3-point yearly lag (1993-2000) it returned over 9% a year
- Clarity: medium

**Rule 6.2: Accept a factor only if you can hold it through 10 years of lagging**

- Type: investing
- Market: Factor funds
- Timeframe: 10+ years
- Entry: Choose a tilt size you can keep
- Stop: not applicable
- Exit: not applicable
- Conditions: Worst lag seen: 4.5 to 6.3 points a year
- Data needed: Own plan
- Testable: partly
- Claim: Lag periods of 7 and 10 years
- Clarity: medium

**Rule 6.3: Prefer factor tilts outside the US**

- Type: investing
- Market: Non-US equity, including India
- Timeframe: 10+ years
- Entry: Test factor premiums separately for each country
- Stop: not applicable
- Exit: not applicable
- Conditions: Country-level data
- Data needed: Factor returns by country
- Testable: yes
- Claim: Premiums remain strong outside the US
- Clarity: medium

**C. Forecasts to track**

- Implied, not stated: small-cap value may recover after its 10-year lag to February 2025.

**D. Comment**

- Good, honest data: it gives the size of the pain as well as the reward.
- The speaker's firm uses these funds, so there is a conflict of interest.

---

### Video 7: Unlocking the Secrets of Valuation in This Masterclass w/ Aswath Damodaran (TIP577) | The Investor’s Podcast | KaD0qFJhceo

Useful: YES

**A. Key points**

1. Implied equity risk premium in August 2023: 4.4%; expected return on the S&P 500: 8.4%. He has estimated it monthly since September 2008.
2. Required stock returns must move with bond rates: 7% was acceptable when bonds paid 2%; with bonds at 4% and bills at 5% it is not.
3. Risk premium is an output of price and cash flow, not an input you choose.
4. Tax and selling: with about 30% tax on the gain, a stock must be overvalued by about 30% before selling breaks even.
5. Buffett and American Express: 15 years of card cash flows alone were worth more than the price.
6. Look at companies after a big event: a new CEO, price down 60%, or a product success with price up 80%.
7. Adjusted EBITDA always looks better than actual EBITDA; use it only for a company's own trend.
8. Negative cash flow in a young growth company is normal, because it reinvests.
9. Trading and investing are different: momentum buyers who held after 2000 lost 60% from the high.
10. Charts of 100 years of history are risky guides after 2008. Low rates did not create many more good projects.

**B. Rules**

**Rule 7.1: Implied equity risk premium gauge**

- Type: macro
- Market: Equity index
- Timeframe: Monthly
- Entry: Expected stock return = bond yield + risk premium; test next 1 and 5-year returns when the premium is in its highest and lowest fifth
- Stop: not applicable
- Exit: not applicable
- Conditions: US example: 4.0% + 4.4% = 8.4%
- Data needed: Index level, dividends and buybacks, expected growth, 10-year yield
- Testable: yes
- Claim: 4.4% in August 2023
- Clarity: high

**Rule 7.2: After-tax selling rule**

- Type: investing
- Market: Long-term holdings
- Timeframe: Any
- Entry: Not an entry
- Stop: not applicable
- Exit: Sell only when price exceeds value by more than tax/(1 - tax), where tax is your tax as a share of the sale price (analyst's test form)
- Conditions: Example: about 30% tax, about 30% overvaluation
- Data needed: Purchase price, tax rate, value estimate
- Testable: yes
- Claim: 30% overvaluation to break even
- Clarity: high

**Rule 7.3: Fifteen-year cash flow test**

- Type: investing
- Market: Established businesses with a crisis in the price
- Timeframe: 15 years
- Entry: Buy when the present value of 15 years of cash flow from the core business alone exceeds the price
- Stop: not applicable
- Exit: number not given
- Conditions: Core business undamaged by the crisis
- Data needed: Segment cash flow, discount rate
- Testable: partly
- Claim: Buffett and American Express, 1960s
- Clarity: high

**Rule 7.4: Event watch list**

- Type: investing
- Market: All stocks
- Timeframe: Event
- Entry: Value the company after a new CEO, a 60% price fall or an 80% rise
- Stop: not applicable
- Exit: not applicable
- Conditions: This starts research; it is not a buy signal
- Data needed: Price and news alerts
- Testable: yes
- Claim: None
- Clarity: medium

**Rule 7.5: Adjusted EBITDA gap**

- Type: investing
- Market: Technology and new-age companies
- Timeframe: Yearly
- Entry: Red flag when adjusted EBITDA exceeds reported EBITDA by a widening gap; size number not given (test: above 20%)
- Stop: not applicable
- Exit: not applicable
- Conditions: Follow the gap over time
- Data needed: Company reports
- Testable: yes
- Claim: Adjustment always makes numbers look better
- Clarity: medium

**C. Forecasts to track**

- None.

**D. Comment**

- The after-tax selling rule is rarely taught and easy to use. With a 12.5% long-term rate and a 5-fold gain the break-even is only about 11%, so it matters less in India; check the current rate.
- The 30% figure assumes most of the sale price is gain. With a small gain the hurdle is much lower.

---

### Video 8: Session 25: Valuation 101 | Aswath Damodaran | MB6W3qirKTs

Useful: YES

**A. Key points**

1. Growth = reinvestment rate x return. Disney: 54% x 12.6% = 6.8%. Tata Motors: 88% x about 43% = 38%. A company reinvesting 90% at a 10% return grows 9%.
2. Use normal years: Deutsche Bank's 2008 numbers gave 67% x 19.45% = 13%, but the five-year average return of 11.8% gave 5.4%, which he used.
3. Return on equity rises with debt: 15% return on capital, 5% after-tax debt cost and debt/equity of 1 gives 25%. A debt-free company with 25% is stronger.
4. Return on equity is meaningless when book equity is negative; replace an extreme 120-150% with the industry average.
5. Cost of equity: Tata Motors in rupees 6.57% + 0.964 x 7.19% = 13.5%. Disney 2.75% + beta x 5.76% = 8.52%. Deutsche Bank 9.23% (2008), 10.3% (2016, when the risk-free rate was 0.1%).
6. Cost of capital should change as the company matures: Disney 7.81% to 7.29%; a young company from 9-11% down to 6.5-7%.
7. Disney 2013: after-tax operating income $6.92 billion, reinvested $3.7 billion, free cash flow $3.2 billion.
8. Do not accept management's growth number (such as 30% a year). Typical grocery margin is about 3%, so a 20% forecast needs proof.

**B. Rules**

**Rule 8.1: Growth check: expected growth cannot exceed reinvestment x return**

- Type: investing
- Market: All non-financial companies (for banks use retention x RoE)
- Timeframe: Yearly
- Entry: Avoid when the growth assumed in the price or by management is clearly above reinvestment rate x return on capital
- Stop: not applicable
- Exit: not applicable
- Conditions: Use 5-year averages
- Data needed: Capex, depreciation, working capital, operating income, capital
- Testable: yes
- Claim: Disney 6.8%; Tata Motors 38% on one year
- Clarity: high

**Rule 8.2: RoE quality: remove the debt effect**

- Type: investing
- Market: All non-financial companies
- Timeframe: Yearly
- Entry: Prefer the company with the lower debt/equity when RoE is equal. RoE = RoC + D/E x (RoC - after-tax debt cost)
- Stop: not applicable
- Exit: not applicable
- Conditions: Example: 15% RoC becomes 25% RoE at D/E of 1
- Data needed: RoE, RoC, debt, interest, tax
- Testable: yes
- Claim: 10 of the 25 points come from debt
- Clarity: high

**Rule 8.3: Normalise earnings over five years**

- Type: investing
- Market: Cyclical companies and banks
- Timeframe: 5 years
- Entry: Value on 5-year average RoE, not the latest year
- Stop: not applicable
- Exit: not applicable
- Conditions: Flag if the latest RoE is above 1.5 times the average (analyst's test form)
- Data needed: 5+ years of RoE
- Testable: yes
- Claim: Deutsche Bank: 19.45% latest, 11.8% average
- Clarity: high

**Rule 8.4: Rupee cost of equity**

- Type: investing
- Market: Indian companies
- Timeframe: At valuation
- Entry: Cost of equity = rupee risk-free rate + beta x equity risk premium
- Stop: not applicable
- Exit: not applicable
- Conditions: Cash flows must also be in rupees
- Data needed: G-Sec yield, sector beta, risk premium
- Testable: yes
- Claim: Tata Motors 13.5%
- Clarity: high

**Rule 8.5: Margin sanity check**

- Type: investing
- Market: All companies
- Timeframe: At valuation
- Entry: Reject forecasts whose margin is far above the best company in the industry
- Stop: not applicable
- Exit: not applicable
- Conditions: Grocery about 3%
- Data needed: Industry margins
- Testable: yes
- Claim: Good grocers earn about 3%
- Clarity: medium

**C. Forecasts to track**

- None.

**D. Comment**

- The best stock-selection material in this packet. The first three rules use only figures found in Indian annual reports.
- Tata Motors' 38% cannot last; it shows why one good year must not be extended.
- The text stops at its length limit, in the part on margins. Risk-free and premium values are from 2013-2016; update them.

---

### Video 9: The Most Important Lessons in Investing | Ben Felix | MOjS2zuQMdo

Useful: PARTLY

**A. Key points**

1. Low fees are one of the best predictors of future fund performance, though not the whole story; more active strategies carry further costs.
2. Bonds and cash, called safe, can be risky over long periods.
3. Offers of high return with low risk deserve doubt.

**B. Rules**

**Rule 9.1: Choose the lower-fee fund in the same category**

- Type: investing
- Market: Mutual funds and ETFs
- Timeframe: Yearly
- Entry: Rank funds in a category by expense ratio and buy from the cheapest fifth (analyst's test form)
- Stop: not applicable
- Exit: Expense ratio rises out of that group (analyst's test form)
- Conditions: Compare 5-year forward returns by fee group, including closed funds
- Data needed: Expense ratio and NAV history
- Testable: yes
- Claim: Low fee is among the best predictors
- Clarity: high

**Rule 9.2: Cash and bonds: measure real return**

- Type: investing
- Market: Long-term portfolio
- Timeframe: 10+ years
- Entry: Judge safe assets by return after inflation and tax
- Stop: not applicable
- Exit: not applicable
- Conditions: Rolling 10 and 20-year periods
- Data needed: FD, bond and CPI history
- Testable: yes
- Claim: Safe assets can be risky over long horizons
- Clarity: medium

**C. Forecasts to track**

- None.

**D. Comment**

- The fee rule is easy to test on Indian fund data, including direct against regular plans.
- Most other lines are general principles and are left out.

---

### Video 10: Linda Raschke Trading Momentum Tricks & Indicators | Linda Raschke | NDg0VZFvFXU

Useful: YES

**A. Key points**

1. 3/10 oscillator = 3-period SMA minus 10-period SMA. Slow line = 16-period SMA of that. She has traded the 'first pullback after the slow line crosses zero' for about 35 years, mostly on daily charts; also used on 30 and 60-minute charts.
2. 2-period rate of change is her main end-of-day tool. A new 30-day high in it, together with a price breakout, means do not fade.
3. After a breakout you almost always get an A-B-C move up or at least two more days in that direction. Skip the first sell day after a new upside breakout (Taylor).
4. 5-period rate of change or 5-period SMA: take short-side trades only when below zero or below the average. It does not work well in choppy crude oil.
5. Volatility squeeze: take the maximum minus minimum of several moving averages, or add the absolute 2-period rate of change for 10 days, and run an RSI on it. A very low reading is the time to buy straddles or use breakout entries.
6. Example of absolute values: 10, 10, 8, 8, 6, 6, 2, 2, 1, 1 as the market tightens.
7. Trends often end in three bars of balance; about 20% end in a sharp V reversal.
8. Only about 30% of extended-run trades become big winners, so trail the stop.
9. Other setups: pullback to the 20-period average; second test of a low ('second down'); false break above a swing high; weekly bear flag at the moving average.
10. Trendlines need two visible points. High-volume price areas often act as resistance.
11. Options: after a down signal, buy a put spread or sell a call spread at that day's close.
12. She uses an alert for new highs to scan 300 stocks a day (heard as '30-300').

**B. Rules**

**Rule 10.1: 3/10 oscillator: first pullback after the slow line crosses zero**

- Type: swing
- Market: Futures, indices, stocks
- Timeframe: Daily (also 30, 60 min)
- Entry: After the 16-SMA of (SMA3 - SMA10) crosses above zero, wait for the fast line to dip and buy the first bar that closes above the previous bar's high (analyst's test form). Reverse for shorts
- Stop: Pullback low (analyst's test form)
- Exit: number not given (test: last swing high, or 2 x risk)
- Conditions: Only the first pullback after each zero cross
- Data needed: OHLC
- Testable: yes
- Claim: Traded for about 35 years
- Clarity: high

**Rule 10.2: Momentum breakout: new 30-day high in the 2-period rate of change**

- Type: swing
- Market: Futures, indices, stocks
- Timeframe: Daily
- Entry: Buy at the close when ROC(2) makes a 30-day high and price closes at a new 20-day high (analyst's test form)
- Stop: Low of the breakout day (analyst's test form)
- Exit: Hold at least 2 more days, then trail the stop
- Conditions: Reverse for shorts
- Data needed: Daily OHLC
- Testable: yes
- Claim: Almost always an A-B-C or two more days
- Clarity: high

**Rule 10.3: No fading for two days after a breakout**

- Type: swing
- Market: Same
- Timeframe: Daily
- Entry: Block counter-trend trades for 2 days after the signal above
- Stop: not applicable
- Exit: After 2 days
- Conditions: Filter on mean-reversion systems
- Data needed: Daily OHLC
- Testable: yes
- Claim: At least two more days in the trend
- Clarity: high

**Rule 10.4: Volatility squeeze from the 2-period rate of change**

- Type: options
- Market: Nifty, Bank Nifty or stock options; futures
- Timeframe: Daily
- Entry: Sum of |ROC(2)| over 10 days, then RSI of the sum (RSI length number not given; test 14). When RSI is below 20 (analyst's test form), buy a straddle or place stop orders on both sides of the last 3-day range
- Stop: number not given (test: half the premium)
- Exit: number not given (test: RSI back above 50, or 5 days)
- Conditions: Compare option cost with the move that follows
- Data needed: Daily OHLC, option prices
- Testable: yes
- Claim: These are ideal points to buy volatility
- Clarity: high

**Rule 10.5: Moving-average squeeze**

- Type: swing
- Market: Any liquid market
- Timeframe: Daily or intraday
- Entry: Highest minus lowest of several SMAs (lengths number not given; test 5, 10, 20, 50) near its lowest of 60 days; then trade the break of the 5-day range (analyst's test form)
- Stop: Other side of the range
- Exit: Trail; number not given
- Conditions: Normalise with an RSI of the spread
- Data needed: OHLC
- Testable: yes
- Claim: None
- Clarity: medium

**Rule 10.6: Short only below the 5-period line**

- Type: swing
- Market: Trending markets
- Timeframe: 30, 60 min or daily
- Entry: Take short setups only when ROC(5) is below 0 or price is below SMA(5); mirror for longs
- Stop: not applicable
- Exit: Price crosses back over SMA(5)
- Conditions: Skip markets that cross SMA(5) often (example: crude oil)
- Data needed: OHLC
- Testable: yes
- Claim: None
- Clarity: high

**Rule 10.7: Pullback to the 20-period average**

- Type: swing
- Market: Trending markets
- Timeframe: Daily
- Entry: In a defined trend, buy the touch of the 20-period average when price turns up; trend definition number not given (test: ADX above 30)
- Stop: Below the pullback low (analyst's test form)
- Exit: Previous swing high (analyst's test form)
- Conditions: First or second touch only (analyst's test form)
- Data needed: OHLC
- Testable: yes
- Claim: None
- Clarity: medium

**Rule 10.8: Second test of a low**

- Type: swing
- Market: Any liquid market
- Timeframe: Hourly, 120 min, daily
- Entry: After a low and a bounce, buy when the second dip slightly breaks or holds the low and price closes back above it; test with higher ROC(2) than at the first low
- Stop: Below the second low
- Exit: number not given
- Conditions: Trendline across two visible points is broken first
- Data needed: OHLC
- Testable: partly
- Claim: Good risk against reward
- Clarity: medium

**Rule 10.9: Trail only extended runs**

- Type: swing
- Market: Breakout trades
- Timeframe: Daily
- Entry: Keep a trailing stop on breakout trades; expect about 30% big winners
- Stop: Trailing; distance number not given (test: 2-day low)
- Exit: Three overlapping bars, or trailing stop
- Conditions: About 20% of trends end in a V reversal, so never trade without the stop
- Data needed: Daily OHLC
- Testable: yes
- Claim: 30% big wins; 20% V endings
- Clarity: medium

**Rule 10.10: Defined-risk option entry after a late signal**

- Type: options
- Market: Stocks, indices
- Timeframe: Days to weeks
- Entry: At the close of a bearish signal day, buy a put spread or sell a call spread; strikes and expiry number not given
- Stop: Limited by the spread
- Exit: number not given
- Conditions: Weekly bear flag under the moving average
- Data needed: Option chain history
- Testable: partly
- Claim: None
- Clarity: low

**C. Forecasts to track**

- None.

**D. Comment**

- The richest source in the bundle: two exact momentum rules and an exact squeeze formula, all needing only daily prices.
- The squeeze says when movement may come, not the direction. Straddles lose if option prices already include it.
- 'Almost always' is a strong claim; count how often two more days really follow. Text stops at its length limit, and three main oscillator rules she mentions are missing.

---

### Video 11: Session 3: Valuation approaches (continued) and first steps on intrinsic value | Aswath Damodaran | OvmxS1g0KoU

Useful: PARTLY

**A. Key points**

1. Be consistent: a takeover valuation used a 10.5% discount rate where the target's risk called for 16.5%, which overstated value.
2. A fixed 20% control premium is wrong. Control is worth the improvement possible: near zero for a well-run firm, up to 100% for a very badly run one.
3. Every multiple hides assumptions about cash flow, growth and risk.
4. A stock can be cheap against peers and still fall 40%; a fund that falls 30% when others fall 40-50% is ranked well but you have still lost.
5. In crises, when stocks fell about 30%, Bitcoin fell about 50%: it behaves like a very risky stock, not like gold.
6. Closed-end funds and most insurers' investment arms are run by average managers.
7. An individual's advantage is time, because professionals' clients have short horizons.
8. Two ways to handle risk: a higher discount rate, or cutting uncertain cash flows to a sure equivalent (example: accept 10% less). Do not do both.

**B. Rules**

**Rule 11.1: Discount the target at the target's own risk**

- Type: investing
- Market: Takeovers and acquisitive companies
- Timeframe: At a deal
- Entry: Red flag when a buyer justifies the price with its own lower cost of capital
- Stop: not applicable
- Exit: not applicable
- Conditions: Example: 10.5% used, 16.5% needed
- Data needed: Deal documents, betas
- Testable: partly
- Claim: 6-point error in the example
- Clarity: high

**Rule 11.2: Control premium = value after better management minus value today**

- Type: investing
- Market: Badly run companies, takeover targets
- Timeframe: Months to years
- Entry: Buy badly run companies where a change of control is likely; threshold number not given
- Stop: not applicable
- Exit: When the change is priced in
- Conditions: 0% for a well-run firm, up to 100% for a very poor one
- Data needed: RoC against industry, shareholding changes
- Testable: partly
- Claim: 20% standard premium is not valid
- Clarity: medium

**Rule 11.3: Bitcoin is a risk asset, not a hedge**

- Type: macro
- Market: Bitcoin and equity
- Timeframe: Crisis periods
- Entry: Do not count Bitcoin as protection; size it like a high-beta stock
- Stop: not applicable
- Exit: not applicable
- Conditions: Test Bitcoin's return in equity falls of 20% or more
- Data needed: Bitcoin and index daily prices
- Testable: yes
- Claim: Stocks -30%, Bitcoin -50%
- Clarity: high

**Rule 11.4: Do not count risk twice**

- Type: investing
- Market: All valuations
- Timeframe: At valuation
- Entry: Use either a risk-adjusted discount rate or reduced cash flows, never both
- Stop: not applicable
- Exit: not applicable
- Conditions: None
- Data needed: Valuation model
- Testable: yes
- Claim: None
- Clarity: high

**C. Forecasts to track**

- None.

**D. Comment**

- The discount-rate and control-premium points help when judging Indian merger announcements.
- Bitcoin's history covers few equity crises, so the 30/50 relation is only a rough guide.

---

### Video 12: 9 Avantis ETFs for Factor Investing (Review) | Optimized Portfolio | U40AtvCvpMI

Useful: PARTLY

**A. Key points**

1. Avantis funds combine wide holdings with factor tilts at low cost.
2. AVUV (US small-cap value): fee 0.25%. AVDV (developed markets outside the US, small-cap value): 0.36%, over $500 million in assets.
3. AVES (emerging markets value): launched late 2021, stronger tilt than AVEM and ahead of it so far.
4. AVIG (investment-grade bonds): duration about 7 years, fee 0.15%.
5. AVUS ahead of the S&P 500 since January 2020 (as claimed; short period).

**B. Rules**

**Rule 12.1: Pay for factor exposure, not for the label**

- Type: investing
- Market: Factor ETFs and smart-beta funds
- Timeframe: Yearly
- Entry: Choose the fund with the highest value/profitability/size exposure per unit of fee
- Stop: not applicable
- Exit: Fee rises or exposure fades (analyst's test form)
- Conditions: Use a five-factor regression (method in V18)
- Data needed: Fund returns, factor returns, fees
- Testable: yes
- Claim: 0.25% fee is worth it for AVUV
- Clarity: medium

**C. Forecasts to track**

- None.

**D. Comment**

- Product review. Useful only as a fee reference: 0.15-0.36% for factor funds.
- Outperformance since 2020 or 2021 is too short to mean anything.

---

### Video 13: Should You Be Factor Investing? | Ben Felix | ViTnIebSzj4

Useful: PARTLY

**A. Key points**

1. Five factors explain over 95% of return differences between diversified portfolios.
2. Researchers have identified more than 300 factors in academic papers.

**B. Rules**

**Rule 13.1: Stay with the five main factors and distrust new ones**

- Type: investing
- Market: Factor funds and back-tests
- Timeframe: Any
- Entry: Accept a new factor only if it adds return after the five known factors, works in other countries and after publication
- Stop: not applicable
- Exit: not applicable
- Conditions: With 300+ tested, many will look good by luck; require a t-statistic above 3 (analyst's test form)
- Data needed: Factor returns by country
- Testable: yes
- Claim: Five factors explain 95%+
- Clarity: high

**C. Forecasts to track**

- None.

**D. Comment**

- The same warning applies to trading rules: the more you test, the more false winners appear. It matters for this whole rule collection.

---

### Video 14: Valuation in Four Lessons | Aswath Damodaran | Talks at Google | Talks at Google | Z5chrxMuBoo

Useful: YES

**A. Key points**

1. Every valuation needs both a story and numbers; each number must come from part of the story.
2. Discount rates get too much attention: most analysts spend 80% of their time on them and 20% on cash flows. For Twitter he spent 97% on cash flows.
3. A cost of capital of 11% is already in the 95th percentile of US companies.
4. Market-size check for Twitter: total advertising grows about 3% a year; online share rises from 20% to 40%; Google has about 33% of online. Twitter got about 6%, roughly $12 billion.
5. Margin check: Google 22%, Facebook 30%; 25% for Twitter was already optimistic.
6. Use ranges, not points: growth of 6% can be a range of 3% to 9%. Simulation gave a chance of being wrong, for example 21%.
7. March 2013 example: price near $450 was the 10th percentile of the value range, so about a 90% chance of being undervalued.
8. In nine of ten bank valuations the final value is a multiple (such as 10 times) placed on year 5, which mixes pricing with valuation.
9. The automatic 20% control premium is not valid.
10. Hedge funds charge 2% plus 20% and together trail an S&P 500 index fund by about 1 point a year.

**B. Rules**

**Rule 14.1: Buy when price is at or below the 10th percentile of simulated value**

- Type: investing
- Market: Individual companies
- Timeframe: Yearly
- Entry: Run 10,000 simulations (analyst's test form) with ranges for growth, margin, reinvestment and discount rate; buy at or below the 10th percentile
- Stop: not applicable
- Exit: Price above the median or 90th percentile (analyst's test form)
- Conditions: Ranges must come from company and industry history
- Data needed: Financials, industry ranges, simulation sheet
- Testable: partly
- Claim: About 90% chance of undervaluation in the example
- Clarity: high

**Rule 14.2: Market-share sanity check**

- Type: investing
- Market: New-age and platform companies
- Timeframe: At valuation
- Entry: Implied revenue = market size x share. Avoid when the price needs a share larger than the market leader's today
- Stop: not applicable
- Exit: not applicable
- Conditions: Example: Google 33% of online ads, Twitter 6%
- Data needed: Industry size, growth, company revenue
- Testable: yes
- Claim: Total ads +3% a year; online share 20% to 40%
- Clarity: high

**Rule 14.3: All players together cannot exceed 100% of the market**

- Type: investing
- Market: Hot sectors
- Timeframe: At valuation
- Entry: Add the share implied by each listed player's price; overpriced if the total exceeds the market (analyst's test form)
- Stop: not applicable
- Exit: not applicable
- Conditions: Extension of the check above
- Data needed: Market values, revenue multiples, market size
- Testable: yes
- Claim: None
- Clarity: medium

**Rule 14.4: Reject a DCF whose end value is a market multiple**

- Type: investing
- Market: Broker reports
- Timeframe: When reading
- Entry: Recalculate with a growth model; ignore the target if it depends on a year-5 multiple
- Stop: not applicable
- Exit: not applicable
- Conditions: Also question any cost of capital above 11% for a large company (US scale)
- Data needed: Broker report
- Testable: yes
- Claim: 9 of 10 bank valuations do this
- Clarity: medium

**C. Forecasts to track**

- None.

**D. Comment**

- The market-share check is quick and suits Indian new-age stocks.
- The 90% figure holds only if the input ranges are right; a simulation cannot repair a wrong story.
- Digital advertising numbers are about ten years old.

---

### Video 15: Interview with 'Market Wizard' and hedge fund veteran, Linda Bradford Raschke | Chat With Traders | l6fWeiwwjOI

Useful: PARTLY

**A. Key points**

1. Markets alternate between trending, consolidation and range; patterns do not move in a straight line.
2. Wait for the large move that comes with big money flows and do not force trades.
3. An average built from 3 and 10 periods is mentioned, probably the 3/10 oscillator of V10. (transcript may be wrong)
4. About 80% of profit seems to come from a small part of trades; the rest of the line is unreadable. (transcript may be wrong)
5. Option liquidity dried up after the late-1980s crash, which pushed her to index futures.

**B. Rules**

**Rule 15.1: Classify the market first: trend, consolidation or range**

- Type: swing
- Market: Index futures
- Timeframe: Daily
- Entry: Choose a method by class. Test: range when ADX(14) is below 20, trend when above 25 (analyst's test form)
- Stop: not applicable
- Exit: When the class changes
- Conditions: Trend method only in trend; fading only in range
- Data needed: Daily OHLC
- Testable: partly
- Claim: None
- Clarity: low

**Rule 15.2: Profit concentration check**

- Type: other
- Market: Own trades
- Timeframe: Yearly
- Entry: Calculate the share of profit from the best 20% of trades; if near 80%, never use small fixed targets
- Stop: not applicable
- Exit: not applicable
- Conditions: Cause of the 80% in the source is unclear
- Data needed: Own trade log
- Testable: yes
- Claim: About 80% (transcript may be wrong)
- Clarity: low

**C. Forecasts to track**

- None.

**D. Comment**

- The automatic captions are badly damaged, so confidence is low. V10 and Packet 02 cover her methods far better.

---

### Video 16: Session 7:  Valuing Bonds | Aswath Damodaran | rBWBUKZd4WY

Useful: PARTLY

**A. Key points**

1. The longer a bond's maturity, the more its price moves when interest rates change, because the face value is far away.
2. Floating-rate bonds move much less than fixed-rate ones. Example: coupon = inflation + 1% each year.
3. Fixed-rate example: 50 million a year for 10 years. Default risk is judged by ratings.

**B. Rules**

**Rule 16.1: Match bond maturity to your rate view**

- Type: macro
- Market: G-Secs, gilt funds, floating-rate funds
- Timeframe: Months
- Entry: Rates expected to rise: hold short maturity or floating rate. Rates expected to fall: hold long maturity
- Stop: not applicable
- Exit: When the rate cycle turns; number not given
- Conditions: Approximate price change = -duration x change in yield (analyst's test form)
- Data needed: Yield curve, fund duration
- Testable: yes
- Claim: Longer maturity = more sensitive
- Clarity: high

**C. Forecasts to track**

- None.

**D. Comment**

- Basic, but it explains the bond falls in Packet 03 (V23, V32).
- The relation is arithmetic; the edge depends entirely on forecasting rates, which the rule does not give.

---

### Video 17: The Power of Simplicity in Investing with Ben Felix | Bogleheads | rywxlgFq-Ac

Useful: PARTLY

**A. Key points**

1. SPIVA data show similar results across countries (most active funds lag; detail cut from the text).
2. Products that are heavily advertised are probably high-margin for the seller, so poor for the buyer. Example: option trading.
3. Private equity: one paper finds no advantage over listed shares, another finds +4% a year.
4. Lifecycle study (Cederburg, 39 countries, earliest data 1890): 100% equity is best over a lifetime, including retirement. When inflation-linked bonds are added, the equity share falls below 100%.
5. At retirement, 30% in short-term bills falling to zero over the next 5-7 years was best under the 4% rule. With flexible spending (4% of the current value each year), 100% stocks throughout.
6. A 19-country study (1900-2009, 30-year retirement): all-equity results vary more. Another finds fixed mixes beat glide paths.
7. The average client holds about 70% in stocks. The difference between 64% and 68% cannot be determined.
8. Investors earn less than their funds because of bad timing (Morningstar 'Mind the Gap').
9. After 2005, US factor premiums largely disappear after trading costs, according to one paper (line cut).

**B. Rules**

**Rule 17.1: Retirement cash buffer: 30% falling to zero**

- Type: investing
- Market: Retirement portfolio
- Timeframe: First 5-7 years of retirement
- Entry: At retirement hold 30% in short-term bills, the rest in equity
- Stop: not applicable
- Exit: Reduce the bills evenly to zero over 5-7 years
- Conditions: For a fixed 4% inflation-adjusted withdrawal
- Data needed: Equity, bill and inflation history
- Testable: yes
- Claim: Best glide path in the study
- Clarity: high

**Rule 17.2: Flexible withdrawal: 4% of current value**

- Type: investing
- Market: Retirement portfolio
- Timeframe: Yearly
- Entry: Withdraw 4% of the portfolio's value each year; a 20% fall in value cuts spending by 20%
- Stop: not applicable
- Exit: not applicable
- Conditions: Makes a higher equity share workable
- Data needed: Portfolio value
- Testable: yes
- Claim: 100% stocks optimal with this method
- Clarity: high

**Rule 17.3: Advertising filter**

- Type: investing
- Market: Financial products
- Timeframe: Before buying
- Entry: Treat heavy advertising as a warning; check who earns what
- Stop: not applicable
- Exit: not applicable
- Conditions: Look for commission, spread or order-flow income
- Data needed: Product disclosures
- Testable: partly
- Claim: None
- Clarity: medium

**Rule 17.4: Behaviour gap check**

- Type: investing
- Market: Own fund investments
- Timeframe: Yearly
- Entry: Compare your money-weighted return (XIRR) with the fund's own return; if lower, stop timing entries
- Stop: not applicable
- Exit: not applicable
- Conditions: Same period for both
- Data needed: Own transactions, fund NAV
- Testable: yes
- Claim: Average investor earns less than the fund
- Clarity: high

**C. Forecasts to track**

- None.

**D. Comment**

- The 30% buffer falling over 5-7 years is unusual, because the usual advice is to add bonds with age.
- The studies are for long-lived, diversified global equity, not for one country's stocks.
- A single long sentence at the end is cut off at the text limit, so the factor claim after 2005 is incomplete.

---

### Video 18: Expected Returns and Factor Investing | Rational Reminder 213 | The Rational Reminder Podcast | ukgE8oX-4lE

Useful: YES

**A. Key points**

1. Factor returns fall about 32% after publication and out of sample; another paper finds about 30%. They cut historical premiums by 30%.
2. Premiums, July 1992 to May 2022: market 5.5%, size 0.36% (not significant), value 3.07%, profitability 3.91%, investment 2.65%.
3. Size has had no significant premium since 1981. It becomes significant after removing small-cap growth stocks with low profitability and small caps with high asset growth.
4. After the cut, costs and partial exposure, the expected gain from a factor portfolio is about 0.45% a year over the market.
5. Over 10 years: about a 16% chance that stocks trail risk-free assets, and about a 5% chance that small-cap value trails the market.
6. Even with premiums cut by 50%, factors narrow the range of final wealth.
7. Bond yields set expected bond returns: 2.48% in December 2021, 3.91% in June 2022. The cost of funding future spending fell about 25%, so rising rates help long-term investors.
8. Value-tilted funds beat the market by almost 5 percentage points after April 2020.

**B. Rules**

**Rule 18.1: Cut every back-test by 30% before trusting it**

- Type: other
- Market: All strategies
- Timeframe: Any
- Entry: Take a strategy live only if 70% of its back-tested excess return still beats costs and tax
- Stop: not applicable
- Exit: not applicable
- Conditions: Stricter test: 50%
- Data needed: Back-test results, costs
- Testable: yes
- Claim: Returns drop 32% after publication
- Clarity: high

**Rule 18.2: Small-cap screen: remove unprofitable and fast-expanding companies**

- Type: investing
- Market: Small-cap stocks
- Timeframe: Yearly
- Entry: Buy small caps except those that are (a) expensive with low profitability or (b) in the highest third (analyst's test form) of asset growth
- Stop: not applicable
- Exit: Yearly rebalance (analyst's test form)
- Conditions: Value, profitability and asset growth from yearly accounts
- Data needed: P/B, operating profit, total assets, returns including delisted
- Testable: yes
- Claim: Size premium becomes significant after this
- Clarity: high

**Rule 18.3: Multi-factor tilt with realistic expectation**

- Type: investing
- Market: Global equity funds
- Timeframe: 10+ years
- Entry: Tilt to value, profitability and low investment
- Stop: not applicable
- Exit: not applicable
- Conditions: Expect about 0.45% a year, not the full 3-4% premiums
- Data needed: Factor and fund returns, five-factor regression
- Testable: yes
- Claim: 45 basis points a year after the cut
- Clarity: high

**Rule 18.4: Bond yield = expected bond return**

- Type: macro
- Market: Bonds, debt funds
- Timeframe: Bond's duration
- Entry: Use today's yield as the return estimate, not past returns
- Stop: not applicable
- Exit: not applicable
- Conditions: Add after a large yield rise
- Data needed: Yield and later return history
- Testable: yes
- Claim: 2.48% to 3.91% in six months
- Clarity: high

**Rule 18.5: Expect a 10-year failure chance**

- Type: investing
- Market: Equity
- Timeframe: 10 years
- Entry: Plan for a 16% chance that equity trails safe assets over 10 years
- Stop: not applicable
- Exit: not applicable
- Conditions: Adjust for India with local data
- Data needed: Rolling 10-year returns
- Testable: yes
- Claim: 16% market, 5% small-cap value against the market
- Clarity: medium

**C. Forecasts to track**

- Expected returns as of June 2022: bonds 3.91% nominal; factor tilt about 0.45% a year above the market.

**D. Comment**

- The 30% cut should be applied to every rule in these packets. It is the most valuable testing rule here.
- The small-cap screen fits India well, where weak small companies raise equity and expand assets in bull markets.
- The 5% chance for small-cap value sits badly with the 10-year lag in V6; it comes from long US history and may be too optimistic.

---

### Video 19: Session 34 (of 42): Market Timing - Does it work? | Aswath Damodaran | xxoGclTR6FI

Useful: PARTLY

**A. Key points**

1. Market-timing advisers held about 58% in equity before market rises, and not much less before falls: no real skill.
2. The best strategists were compared with a simple 'robot' mix of 60/40 or 100% equity.
3. Claimed gain from good timing is 1-2% a year over buy-and-hold or 60/40.
4. Tactical shift example: from a normal 50/50 to 80/20 when stocks look cheap; the extreme is 100/0.
5. Low P/E stocks beat high P/E stocks in the long run, but with long periods of the reverse.

**B. Rules**

**Rule 19.1: Timing skill test: equity share before rises minus share before falls**

- Type: other
- Market: Advisers, dynamic asset allocation funds
- Timeframe: Monthly
- Entry: Trust a timer only if the average equity share is clearly higher before up months than before down months; gap number not given (test: 10 points)
- Stop: not applicable
- Exit: not applicable
- Conditions: Source: 58% before rises, similar before falls
- Data needed: Monthly equity allocation, index returns
- Testable: yes
- Claim: 58% before upturns; little difference before downturns
- Clarity: high

**Rule 19.2: Robot benchmark**

- Type: other
- Market: Any adviser, fund or own strategy
- Timeframe: Yearly
- Entry: Compare with 60/40 and 100% index after costs; stop if it trails over 3-5 years (analyst's test form)
- Stop: not applicable
- Exit: not applicable
- Conditions: Same risk level
- Data needed: Strategy returns, index, bond returns
- Testable: yes
- Claim: Claimed timing gain 1-2% a year
- Clarity: high

**Rule 19.3: Valuation tilt 50/50 to 80/20**

- Type: investing
- Market: Stocks and bonds
- Timeframe: Yearly
- Entry: Move to 80% stocks when stocks are cheap and bonds expensive; measure number not given (test: earnings yield minus 10-year yield in its top fifth)
- Stop: not applicable
- Exit: Back to 50/50 at normal valuation
- Conditions: Reverse tilt when expensive
- Data needed: Index P/E, bond yield
- Testable: yes
- Claim: None
- Clarity: medium

**C. Forecasts to track**

- None.

**D. Comment**

- The skill test works well on Indian balanced advantage funds, which publish equity allocation monthly.
- The sentence on '1-2% more' may be the seller's claim being criticised; the filtered text does not make that clear.

---

## Top 10 most promising rules

1. **New 30-day high in the 2-period rate of change with a price breakout** (V10) - exact, daily data only, and claims at least two more days of follow-through.
2. **3/10 oscillator: first pullback after the slow line crosses zero** (V10) - full formula given and used by a professional for decades.
3. **Cut every back-test by 30%** (V18) - protects against false results in all other rules.
4. **Volatility squeeze from the 10-day sum of |ROC(2)|** (V10) - exact formula for timing option buying or breakouts.
5. **Small caps without unprofitable and fast-expanding companies** (V18) - research-based screen using yearly accounts.
6. **Growth cannot exceed reinvestment x return** (V8) - quick test of any growth story.
7. **Remove the debt effect from RoE** (V8) - finds real quality with three public numbers.
8. **Timing skill test on equity allocation** (V19) - can be run at once on Indian balanced advantage funds.
9. **Overnight against intraday return** (V5) - simple to test on Nifty with only open and close.
10. **Trendline break with measured target, skipped if the target is smaller than the stop** (V5) - clear entry, stop and target once the trendline is defined.

## CSV

```csv
packet,video_id,title,rule,type,market,timeframe,entry,stop,exit,conditions,data_needed,testable,claim,clarity
Packet_2026-12-13_04,2uJq7OQhpGg,Ben Felix: Stock Picking Is Dead | Investi (Ep. 59),Index instead of 20 hand-picked stocks,investing,Broad equity index,30 years,Hold a broad index fund,not applicable,not applicable,Compare with random 20-stock portfolios from the same index (analyst's test form),Index and all-stock return history including delisted stocks,yes,Beats 90% (or 95%) of professionals,high
Packet_2026-12-13_04,2uJq7OQhpGg,Ben Felix: Stock Picking Is Dead | Investi (Ep. 59),Low price + high profitability screen,investing,Broad stock universe,Yearly (analyst's test form),Buy stocks that are both cheap and highly profitable; cut-offs number not given (test: best third on each),not applicable,Yearly rebalance (analyst's test form),"Rules only, no judgement","P/B or P/E, operating profitability, returns",yes,None,medium
Packet_2026-12-13_04,2uJq7OQhpGg,Ben Felix: Stock Picking Is Dead | Investi (Ep. 59),High valuation = low 10-year return,macro,US stocks,10 years,Plan with a lower return when valuation is near its record; do not use it to sell,not applicable,not applicable,Compare starting valuation with the next 10-year return,"Long P/E history, index returns",yes,Returns should be lower from today's level,medium
Packet_2026-12-13_04,2uJq7OQhpGg,Ben Felix: Stock Picking Is Dead | Investi (Ep. 59),Avoid covered-call funds bought for yield,investing,Covered-call index funds,Multi-year,"Compare total return, not the 12% payout, with the same index",not applicable,not applicable,After tax and fees,"Fund NAV, distributions, index total return",yes,12% distribution is not a return,high
Packet_2026-12-13_04,2uJq7OQhpGg,Ben Felix: Stock Picking Is Dead | Investi (Ep. 59),Avoid newly launched thematic funds,investing,Thematic ETFs and funds,3-5 years after launch (analyst's test form),Do not buy in the launch period,not applicable,not applicable,Compare with the broad index after launch,"Fund launch dates, NAVs",yes,Themes launch after the boom,medium
Packet_2026-12-13_04,2wYJJ_bw1QM,Session 30: Market Timing - Setting the Table,Count switching costs in every market-timing test,other,Equity against cash or bonds,Monthly,Any timing signal,not applicable,Signal change,"Report results before and after brokerage, taxes and slippage","Signal history, cost and tax rates",yes,Many successful studies are before costs,high
Packet_2026-12-13_04,2wYJJ_bw1QM,Session 30: Market Timing - Setting the Table,P/E mean-reversion timing,macro,Equity index,"Monthly, multi-year holding","Raise the equity share when P/E is below its long-term average, lower it when above; bands number not given (test: 20% either side)",not applicable,P/E back at the average,Assumes history repeats,Index P/E history,yes,None,medium
Packet_2026-12-13_04,2wYJJ_bw1QM,Session 30: Market Timing - Setting the Table,Worst-month exposure test,other,Equity index,Monthly,Run any timing rule and count how many of the 50 worst AND 50 best months it avoids,not applicable,not applicable,Both lists must be checked,"45 years of monthly returns, or the longest available",yes,Missing the 50 worst months nearly doubles returns,high
Packet_2026-12-13_04,7v8phD7WiDU,Is Small Cap Value Worth It? Ben Felix Explains the Truth About AVUV & Factor Investing,75% market + 25% small-cap value,investing,US ETFs; adapt to Indian index and small-cap value funds,10+ years,Hold 75% total market and 25% small-cap value,not applicable,Yearly rebalance (analyst's test form),Must be held through long lagging periods,Market and small-value index returns,yes,AVUV +42% against S&P +28% in one year,high
Packet_2026-12-13_04,7v8phD7WiDU,Is Small Cap Value Worth It? Ben Felix Explains the Truth About AVUV & Factor Investing,"Use enterprise value, not P/E, when debt is high",investing,All non-financial stocks,At purchase,Reject a low-P/E stock if EV/EBIT is not also low; cut-off number not given,not applicable,not applicable,Excludes banks and NBFCs (analyst's test form),"Debt, cash, EBIT, market value",yes,None,high
Packet_2026-12-13_04,7v8phD7WiDU,Is Small Cap Value Worth It? Ben Felix Explains the Truth About AVUV & Factor Investing,"CAPE changes saving rate, not asset location",investing,Personal plan,Yearly,"Save a little more when CAPE is high, spend a little more when low; amount number not given",not applicable,not applicable,No switching between countries on relative CAPE,CAPE,partly,None,medium
Packet_2026-12-13_04,7v8phD7WiDU,Is Small Cap Value Worth It? Ben Felix Explains the Truth About AVUV & Factor Investing,Low withdrawal for early retirement,investing,Retirement portfolio,50 years,"Withdraw in the low 3% range of the starting portfolio, raised with inflation",not applicable,not applicable,4% is the standard 30-year rule,Long return and inflation history,yes,"Low 3% for early retirees, 4% standard",medium
Packet_2026-12-13_04,82V2CafoYs0,Session 8:  Introduction to Equity Valuation,Stable-company value = next year's free cash flow to equity / (cost of equity - growth),investing,"Mature, slow-growing companies",Long term,Buy when price is below the value; margin number not given (test: 20%),not applicable,Price above value,Growth must be below the risk-free rate (analyst's test form); use cash flow after reinvestment and debt,"Net income, capex, working capital, debt flows, beta",yes,Example value $72.25 against $68 on dividends,high
Packet_2026-12-13_04,82V2CafoYs0,Session 8:  Introduction to Equity Valuation,Dividend gap check,investing,Cash-rich companies,Yearly,Compare free cash flow to equity with dividends plus buybacks; flag companies paying much less,not applicable,not applicable,"Example: could pay $4.25, paid $4",Cash flow statements,yes,None,high
Packet_2026-12-13_04,AVVM-FyewLg,STEAL This SIMPLE Trading Strategy from The WORLD's #2 Futures Trader - Marci Silfrain,Trendline break with a measured target (long),swing,"Futures: Nasdaq, silver, gold; any liquid market","5, 10, 30 min or daily","In a downtrend, buy when a candle CLOSES above the falling trendline and above the middle Bollinger Band; band settings number not given (test: 20, 2)",Just below the low of the signal candle,"Distance from the pattern low up to the trendline, added to the high of the signal candle",Stop distance must be no more than the target distance; take only the first or second pattern,OHLC,partly,None for the method,high
Packet_2026-12-13_04,AVVM-FyewLg,STEAL This SIMPLE Trading Strategy from The WORLD's #2 Futures Trader - Marci Silfrain,Trendline break with a measured target (short),swing,Same,"1, 5, 10, 30 min or daily","In an uptrend, sell when a candle closes below the rising trendline and below the middle Bollinger Band",Just above the high of the signal candle,Pattern height subtracted from the low of the signal candle,Same as above,OHLC,partly,None,high
Packet_2026-12-13_04,AVVM-FyewLg,STEAL This SIMPLE Trading Strategy from The WORLD's #2 Futures Trader - Marci Silfrain,"Daily pattern, lower-timeframe entry",intraday,Futures,Daily for direction; 5 or 1 min for entry,"Wait for price to come back towards the low of the bullish daily pattern, then take the same pattern on 5 or 1 min",Lower-timeframe signal candle,Lower-timeframe measured move first,Both timeframes in the same direction,Daily and 1-5 min OHLC,partly,None,medium
Packet_2026-12-13_04,AVVM-FyewLg,STEAL This SIMPLE Trading Strategy from The WORLD's #2 Futures Trader - Marci Silfrain,Overnight against intraday return,swing,S&P 500; test on Nifty and Nifty futures,Daily,"Buy at the close, sell at the next open",number not given,Next open,"Compare with open-to-close returns, by bear and bull market",Daily open and close,yes,"2008 crash: overnight +8%, intraday -45%",high
Packet_2026-12-13_04,AVVM-FyewLg,STEAL This SIMPLE Trading Strategy from The WORLD's #2 Futures Trader - Marci Silfrain,Crash headline as a contrary sign,positional,Any market after a sharp fall,Days to weeks,Look for a long setup only after general news channels make the fall their main story,number not given,number not given,Needs a price trigger as well,"News archive, prices",no,None,low
Packet_2026-12-13_04,AVVM-FyewLg,STEAL This SIMPLE Trading Strategy from The WORLD's #2 Futures Trader - Marci Silfrain,Day already down more than 2%,intraday,Nasdaq,Intraday,Do not open new shorts after a 2% fall; look for reversal patterns,number not given,number not given,A 3% day is uncommon,Daily and intraday OHLC,yes,3% falls do not happen often,medium
Packet_2026-12-13_04,JfknibBat2A,Dimensional (DFA) vs. Vanguard,Small-cap value after a long lag,investing,Small-cap value against the large-cap index,5-10 years,Test: tilt to small-cap value when it has lagged the large-cap index by 4 points a year or more over 10 years (analyst's test form),not applicable,After 5-10 years,Two past cases only,Small-value and large-cap index returns,yes,After a 6.3-point yearly lag (1993-2000) it returned over 9% a year,medium
Packet_2026-12-13_04,JfknibBat2A,Dimensional (DFA) vs. Vanguard,Accept a factor only if you can hold it through 10 years of lagging,investing,Factor funds,10+ years,Choose a tilt size you can keep,not applicable,not applicable,Worst lag seen: 4.5 to 6.3 points a year,Own plan,partly,Lag periods of 7 and 10 years,medium
Packet_2026-12-13_04,JfknibBat2A,Dimensional (DFA) vs. Vanguard,Prefer factor tilts outside the US,investing,"Non-US equity, including India",10+ years,Test factor premiums separately for each country,not applicable,not applicable,Country-level data,Factor returns by country,yes,Premiums remain strong outside the US,medium
Packet_2026-12-13_04,KaD0qFJhceo,Unlocking the Secrets of Valuation in This Masterclass w/ Aswath Damodaran (TIP577),Implied equity risk premium gauge,macro,Equity index,Monthly,Expected stock return = bond yield + risk premium; test next 1 and 5-year returns when the premium is in its highest and lowest fifth,not applicable,not applicable,US example: 4.0% + 4.4% = 8.4%,"Index level, dividends and buybacks, expected growth, 10-year yield",yes,4.4% in August 2023,high
Packet_2026-12-13_04,KaD0qFJhceo,Unlocking the Secrets of Valuation in This Masterclass w/ Aswath Damodaran (TIP577),After-tax selling rule,investing,Long-term holdings,Any,Not an entry,not applicable,"Sell only when price exceeds value by more than tax/(1 - tax), where tax is your tax as a share of the sale price (analyst's test form)","Example: about 30% tax, about 30% overvaluation","Purchase price, tax rate, value estimate",yes,30% overvaluation to break even,high
Packet_2026-12-13_04,KaD0qFJhceo,Unlocking the Secrets of Valuation in This Masterclass w/ Aswath Damodaran (TIP577),Fifteen-year cash flow test,investing,Established businesses with a crisis in the price,15 years,Buy when the present value of 15 years of cash flow from the core business alone exceeds the price,not applicable,number not given,Core business undamaged by the crisis,"Segment cash flow, discount rate",partly,"Buffett and American Express, 1960s",high
Packet_2026-12-13_04,KaD0qFJhceo,Unlocking the Secrets of Valuation in This Masterclass w/ Aswath Damodaran (TIP577),Event watch list,investing,All stocks,Event,"Value the company after a new CEO, a 60% price fall or an 80% rise",not applicable,not applicable,This starts research; it is not a buy signal,Price and news alerts,yes,None,medium
Packet_2026-12-13_04,KaD0qFJhceo,Unlocking the Secrets of Valuation in This Masterclass w/ Aswath Damodaran (TIP577),Adjusted EBITDA gap,investing,Technology and new-age companies,Yearly,Red flag when adjusted EBITDA exceeds reported EBITDA by a widening gap; size number not given (test: above 20%),not applicable,not applicable,Follow the gap over time,Company reports,yes,Adjustment always makes numbers look better,medium
Packet_2026-12-13_04,MB6W3qirKTs,Session 25: Valuation 101,Growth check: expected growth cannot exceed reinvestment x return,investing,All non-financial companies (for banks use retention x RoE),Yearly,Avoid when the growth assumed in the price or by management is clearly above reinvestment rate x return on capital,not applicable,not applicable,Use 5-year averages,"Capex, depreciation, working capital, operating income, capital",yes,Disney 6.8%; Tata Motors 38% on one year,high
Packet_2026-12-13_04,MB6W3qirKTs,Session 25: Valuation 101,RoE quality: remove the debt effect,investing,All non-financial companies,Yearly,Prefer the company with the lower debt/equity when RoE is equal. RoE = RoC + D/E x (RoC - after-tax debt cost),not applicable,not applicable,Example: 15% RoC becomes 25% RoE at D/E of 1,"RoE, RoC, debt, interest, tax",yes,10 of the 25 points come from debt,high
Packet_2026-12-13_04,MB6W3qirKTs,Session 25: Valuation 101,Normalise earnings over five years,investing,Cyclical companies and banks,5 years,"Value on 5-year average RoE, not the latest year",not applicable,not applicable,Flag if the latest RoE is above 1.5 times the average (analyst's test form),5+ years of RoE,yes,"Deutsche Bank: 19.45% latest, 11.8% average",high
Packet_2026-12-13_04,MB6W3qirKTs,Session 25: Valuation 101,Rupee cost of equity,investing,Indian companies,At valuation,Cost of equity = rupee risk-free rate + beta x equity risk premium,not applicable,not applicable,Cash flows must also be in rupees,"G-Sec yield, sector beta, risk premium",yes,Tata Motors 13.5%,high
Packet_2026-12-13_04,MB6W3qirKTs,Session 25: Valuation 101,Margin sanity check,investing,All companies,At valuation,Reject forecasts whose margin is far above the best company in the industry,not applicable,not applicable,Grocery about 3%,Industry margins,yes,Good grocers earn about 3%,medium
Packet_2026-12-13_04,MOjS2zuQMdo,The Most Important Lessons in Investing,Choose the lower-fee fund in the same category,investing,Mutual funds and ETFs,Yearly,Rank funds in a category by expense ratio and buy from the cheapest fifth (analyst's test form),not applicable,Expense ratio rises out of that group (analyst's test form),"Compare 5-year forward returns by fee group, including closed funds",Expense ratio and NAV history,yes,Low fee is among the best predictors,high
Packet_2026-12-13_04,MOjS2zuQMdo,The Most Important Lessons in Investing,Cash and bonds: measure real return,investing,Long-term portfolio,10+ years,Judge safe assets by return after inflation and tax,not applicable,not applicable,Rolling 10 and 20-year periods,"FD, bond and CPI history",yes,Safe assets can be risky over long horizons,medium
Packet_2026-12-13_04,NDg0VZFvFXU,Linda Raschke Trading Momentum Tricks & Indicators,3/10 oscillator: first pullback after the slow line crosses zero,swing,"Futures, indices, stocks","Daily (also 30, 60 min)","After the 16-SMA of (SMA3 - SMA10) crosses above zero, wait for the fast line to dip and buy the first bar that closes above the previous bar's high (analyst's test form). Reverse for shorts",Pullback low (analyst's test form),"number not given (test: last swing high, or 2 x risk)",Only the first pullback after each zero cross,OHLC,yes,Traded for about 35 years,high
Packet_2026-12-13_04,NDg0VZFvFXU,Linda Raschke Trading Momentum Tricks & Indicators,Momentum breakout: new 30-day high in the 2-period rate of change,swing,"Futures, indices, stocks",Daily,Buy at the close when ROC(2) makes a 30-day high and price closes at a new 20-day high (analyst's test form),Low of the breakout day (analyst's test form),"Hold at least 2 more days, then trail the stop",Reverse for shorts,Daily OHLC,yes,Almost always an A-B-C or two more days,high
Packet_2026-12-13_04,NDg0VZFvFXU,Linda Raschke Trading Momentum Tricks & Indicators,No fading for two days after a breakout,swing,Same,Daily,Block counter-trend trades for 2 days after the signal above,not applicable,After 2 days,Filter on mean-reversion systems,Daily OHLC,yes,At least two more days in the trend,high
Packet_2026-12-13_04,NDg0VZFvFXU,Linda Raschke Trading Momentum Tricks & Indicators,Volatility squeeze from the 2-period rate of change,options,"Nifty, Bank Nifty or stock options; futures",Daily,"Sum of |ROC(2)| over 10 days, then RSI of the sum (RSI length number not given; test 14). When RSI is below 20 (analyst's test form), buy a straddle or place stop orders on both sides of the last 3-day range",number not given (test: half the premium),"number not given (test: RSI back above 50, or 5 days)",Compare option cost with the move that follows,"Daily OHLC, option prices",yes,These are ideal points to buy volatility,high
Packet_2026-12-13_04,NDg0VZFvFXU,Linda Raschke Trading Momentum Tricks & Indicators,Moving-average squeeze,swing,Any liquid market,Daily or intraday,"Highest minus lowest of several SMAs (lengths number not given; test 5, 10, 20, 50) near its lowest of 60 days; then trade the break of the 5-day range (analyst's test form)",Other side of the range,Trail; number not given,Normalise with an RSI of the spread,OHLC,yes,None,medium
Packet_2026-12-13_04,NDg0VZFvFXU,Linda Raschke Trading Momentum Tricks & Indicators,Short only below the 5-period line,swing,Trending markets,"30, 60 min or daily",Take short setups only when ROC(5) is below 0 or price is below SMA(5); mirror for longs,not applicable,Price crosses back over SMA(5),Skip markets that cross SMA(5) often (example: crude oil),OHLC,yes,None,high
Packet_2026-12-13_04,NDg0VZFvFXU,Linda Raschke Trading Momentum Tricks & Indicators,Pullback to the 20-period average,swing,Trending markets,Daily,"In a defined trend, buy the touch of the 20-period average when price turns up; trend definition number not given (test: ADX above 30)",Below the pullback low (analyst's test form),Previous swing high (analyst's test form),First or second touch only (analyst's test form),OHLC,yes,None,medium
Packet_2026-12-13_04,NDg0VZFvFXU,Linda Raschke Trading Momentum Tricks & Indicators,Second test of a low,swing,Any liquid market,"Hourly, 120 min, daily","After a low and a bounce, buy when the second dip slightly breaks or holds the low and price closes back above it; test with higher ROC(2) than at the first low",Below the second low,number not given,Trendline across two visible points is broken first,OHLC,partly,Good risk against reward,medium
Packet_2026-12-13_04,NDg0VZFvFXU,Linda Raschke Trading Momentum Tricks & Indicators,Trail only extended runs,swing,Breakout trades,Daily,Keep a trailing stop on breakout trades; expect about 30% big winners,Trailing; distance number not given (test: 2-day low),"Three overlapping bars, or trailing stop","About 20% of trends end in a V reversal, so never trade without the stop",Daily OHLC,yes,30% big wins; 20% V endings,medium
Packet_2026-12-13_04,NDg0VZFvFXU,Linda Raschke Trading Momentum Tricks & Indicators,Defined-risk option entry after a late signal,options,"Stocks, indices",Days to weeks,"At the close of a bearish signal day, buy a put spread or sell a call spread; strikes and expiry number not given",Limited by the spread,number not given,Weekly bear flag under the moving average,Option chain history,partly,None,low
Packet_2026-12-13_04,OvmxS1g0KoU,Session 3: Valuation approaches (continued) and first steps on intrinsic value,Discount the target at the target's own risk,investing,Takeovers and acquisitive companies,At a deal,Red flag when a buyer justifies the price with its own lower cost of capital,not applicable,not applicable,"Example: 10.5% used, 16.5% needed","Deal documents, betas",partly,6-point error in the example,high
Packet_2026-12-13_04,OvmxS1g0KoU,Session 3: Valuation approaches (continued) and first steps on intrinsic value,Control premium = value after better management minus value today,investing,"Badly run companies, takeover targets",Months to years,Buy badly run companies where a change of control is likely; threshold number not given,not applicable,When the change is priced in,"0% for a well-run firm, up to 100% for a very poor one","RoC against industry, shareholding changes",partly,20% standard premium is not valid,medium
Packet_2026-12-13_04,OvmxS1g0KoU,Session 3: Valuation approaches (continued) and first steps on intrinsic value,"Bitcoin is a risk asset, not a hedge",macro,Bitcoin and equity,Crisis periods,Do not count Bitcoin as protection; size it like a high-beta stock,not applicable,not applicable,Test Bitcoin's return in equity falls of 20% or more,Bitcoin and index daily prices,yes,"Stocks -30%, Bitcoin -50%",high
Packet_2026-12-13_04,OvmxS1g0KoU,Session 3: Valuation approaches (continued) and first steps on intrinsic value,Do not count risk twice,investing,All valuations,At valuation,"Use either a risk-adjusted discount rate or reduced cash flows, never both",not applicable,not applicable,None,Valuation model,yes,None,high
Packet_2026-12-13_04,U40AtvCvpMI,9 Avantis ETFs for Factor Investing (Review),"Pay for factor exposure, not for the label",investing,Factor ETFs and smart-beta funds,Yearly,Choose the fund with the highest value/profitability/size exposure per unit of fee,not applicable,Fee rises or exposure fades (analyst's test form),Use a five-factor regression (method in V18),"Fund returns, factor returns, fees",yes,0.25% fee is worth it for AVUV,medium
Packet_2026-12-13_04,ViTnIebSzj4,Should You Be Factor Investing?,Stay with the five main factors and distrust new ones,investing,Factor funds and back-tests,Any,"Accept a new factor only if it adds return after the five known factors, works in other countries and after publication",not applicable,not applicable,"With 300+ tested, many will look good by luck; require a t-statistic above 3 (analyst's test form)",Factor returns by country,yes,Five factors explain 95%+,high
Packet_2026-12-13_04,Z5chrxMuBoo,Valuation in Four Lessons | Aswath Damodaran | Talks at Google,Buy when price is at or below the 10th percentile of simulated value,investing,Individual companies,Yearly,"Run 10,000 simulations (analyst's test form) with ranges for growth, margin, reinvestment and discount rate; buy at or below the 10th percentile",not applicable,Price above the median or 90th percentile (analyst's test form),Ranges must come from company and industry history,"Financials, industry ranges, simulation sheet",partly,About 90% chance of undervaluation in the example,high
Packet_2026-12-13_04,Z5chrxMuBoo,Valuation in Four Lessons | Aswath Damodaran | Talks at Google,Market-share sanity check,investing,New-age and platform companies,At valuation,Implied revenue = market size x share. Avoid when the price needs a share larger than the market leader's today,not applicable,not applicable,"Example: Google 33% of online ads, Twitter 6%","Industry size, growth, company revenue",yes,Total ads +3% a year; online share 20% to 40%,high
Packet_2026-12-13_04,Z5chrxMuBoo,Valuation in Four Lessons | Aswath Damodaran | Talks at Google,All players together cannot exceed 100% of the market,investing,Hot sectors,At valuation,Add the share implied by each listed player's price; overpriced if the total exceeds the market (analyst's test form),not applicable,not applicable,Extension of the check above,"Market values, revenue multiples, market size",yes,None,medium
Packet_2026-12-13_04,Z5chrxMuBoo,Valuation in Four Lessons | Aswath Damodaran | Talks at Google,Reject a DCF whose end value is a market multiple,investing,Broker reports,When reading,Recalculate with a growth model; ignore the target if it depends on a year-5 multiple,not applicable,not applicable,Also question any cost of capital above 11% for a large company (US scale),Broker report,yes,9 of 10 bank valuations do this,medium
Packet_2026-12-13_04,l6fWeiwwjOI,"Interview with 'Market Wizard' and hedge fund veteran, Linda Bradford Raschke","Classify the market first: trend, consolidation or range",swing,Index futures,Daily,"Choose a method by class. Test: range when ADX(14) is below 20, trend when above 25 (analyst's test form)",not applicable,When the class changes,Trend method only in trend; fading only in range,Daily OHLC,partly,None,low
Packet_2026-12-13_04,l6fWeiwwjOI,"Interview with 'Market Wizard' and hedge fund veteran, Linda Bradford Raschke",Profit concentration check,other,Own trades,Yearly,"Calculate the share of profit from the best 20% of trades; if near 80%, never use small fixed targets",not applicable,not applicable,Cause of the 80% in the source is unclear,Own trade log,yes,About 80% (transcript may be wrong),low
Packet_2026-12-13_04,rBWBUKZd4WY,Session 7:  Valuing Bonds,Match bond maturity to your rate view,macro,"G-Secs, gilt funds, floating-rate funds",Months,Rates expected to rise: hold short maturity or floating rate. Rates expected to fall: hold long maturity,not applicable,When the rate cycle turns; number not given,Approximate price change = -duration x change in yield (analyst's test form),"Yield curve, fund duration",yes,Longer maturity = more sensitive,high
Packet_2026-12-13_04,rywxlgFq-Ac,The Power of Simplicity in Investing with Ben Felix,Retirement cash buffer: 30% falling to zero,investing,Retirement portfolio,First 5-7 years of retirement,"At retirement hold 30% in short-term bills, the rest in equity",not applicable,Reduce the bills evenly to zero over 5-7 years,For a fixed 4% inflation-adjusted withdrawal,"Equity, bill and inflation history",yes,Best glide path in the study,high
Packet_2026-12-13_04,rywxlgFq-Ac,The Power of Simplicity in Investing with Ben Felix,Flexible withdrawal: 4% of current value,investing,Retirement portfolio,Yearly,Withdraw 4% of the portfolio's value each year; a 20% fall in value cuts spending by 20%,not applicable,not applicable,Makes a higher equity share workable,Portfolio value,yes,100% stocks optimal with this method,high
Packet_2026-12-13_04,rywxlgFq-Ac,The Power of Simplicity in Investing with Ben Felix,Advertising filter,investing,Financial products,Before buying,Treat heavy advertising as a warning; check who earns what,not applicable,not applicable,"Look for commission, spread or order-flow income",Product disclosures,partly,None,medium
Packet_2026-12-13_04,rywxlgFq-Ac,The Power of Simplicity in Investing with Ben Felix,Behaviour gap check,investing,Own fund investments,Yearly,"Compare your money-weighted return (XIRR) with the fund's own return; if lower, stop timing entries",not applicable,not applicable,Same period for both,"Own transactions, fund NAV",yes,Average investor earns less than the fund,high
Packet_2026-12-13_04,ukgE8oX-4lE,Expected Returns and Factor Investing | Rational Reminder 213,Cut every back-test by 30% before trusting it,other,All strategies,Any,Take a strategy live only if 70% of its back-tested excess return still beats costs and tax,not applicable,not applicable,Stricter test: 50%,"Back-test results, costs",yes,Returns drop 32% after publication,high
Packet_2026-12-13_04,ukgE8oX-4lE,Expected Returns and Factor Investing | Rational Reminder 213,Small-cap screen: remove unprofitable and fast-expanding companies,investing,Small-cap stocks,Yearly,Buy small caps except those that are (a) expensive with low profitability or (b) in the highest third (analyst's test form) of asset growth,not applicable,Yearly rebalance (analyst's test form),"Value, profitability and asset growth from yearly accounts","P/B, operating profit, total assets, returns including delisted",yes,Size premium becomes significant after this,high
Packet_2026-12-13_04,ukgE8oX-4lE,Expected Returns and Factor Investing | Rational Reminder 213,Multi-factor tilt with realistic expectation,investing,Global equity funds,10+ years,"Tilt to value, profitability and low investment",not applicable,not applicable,"Expect about 0.45% a year, not the full 3-4% premiums","Factor and fund returns, five-factor regression",yes,45 basis points a year after the cut,high
Packet_2026-12-13_04,ukgE8oX-4lE,Expected Returns and Factor Investing | Rational Reminder 213,Bond yield = expected bond return,macro,"Bonds, debt funds",Bond's duration,"Use today's yield as the return estimate, not past returns",not applicable,not applicable,Add after a large yield rise,Yield and later return history,yes,2.48% to 3.91% in six months,high
Packet_2026-12-13_04,ukgE8oX-4lE,Expected Returns and Factor Investing | Rational Reminder 213,Expect a 10-year failure chance,investing,Equity,10 years,Plan for a 16% chance that equity trails safe assets over 10 years,not applicable,not applicable,Adjust for India with local data,Rolling 10-year returns,yes,"16% market, 5% small-cap value against the market",medium
Packet_2026-12-13_04,xxoGclTR6FI,Session 34 (of 42): Market Timing - Does it work?,Timing skill test: equity share before rises minus share before falls,other,"Advisers, dynamic asset allocation funds",Monthly,Trust a timer only if the average equity share is clearly higher before up months than before down months; gap number not given (test: 10 points),not applicable,not applicable,"Source: 58% before rises, similar before falls","Monthly equity allocation, index returns",yes,58% before upturns; little difference before downturns,high
Packet_2026-12-13_04,xxoGclTR6FI,Session 34 (of 42): Market Timing - Does it work?,Robot benchmark,other,"Any adviser, fund or own strategy",Yearly,Compare with 60/40 and 100% index after costs; stop if it trails over 3-5 years (analyst's test form),not applicable,not applicable,Same risk level,"Strategy returns, index, bond returns",yes,Claimed timing gain 1-2% a year,high
Packet_2026-12-13_04,xxoGclTR6FI,Session 34 (of 42): Market Timing - Does it work?,Valuation tilt 50/50 to 80/20,investing,Stocks and bonds,Yearly,Move to 80% stocks when stocks are cheap and bonds expensive; measure number not given (test: earnings yield minus 10-year yield in its top fifth),not applicable,Back to 50/50 at normal valuation,Reverse tilt when expensive,"Index P/E, bond yield",yes,None,medium
```

ALL VIDEOS DONE: 19
