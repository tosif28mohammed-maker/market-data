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
