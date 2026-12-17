# Packet_2026-12-10_06 — Answer (25 videos)

**How to read this file**
- "number not given" = the source gave no number.
- "[TEST VALUE]" = a number I added so the rule can be backtested. It is NOT from the speaker.
- Claims are what the speaker or source said. Nothing here has been backtested or checked against outside data by me.
- Many of these videos come from one channel (Quantified Strategies) and repeat the same rules. Repeats are marked "Same as Video X" so you do not test them twice.
- Most rules were tested on US markets (SPY, QQQ, Russell 2000). For India, test again on Nifty, Bank Nifty or ETFs, with STT, brokerage and slippage.

### Video 1: 3 Momentum Strategies (Backtests & Trading Rules) | Quantified Strategies | 6NWcKpupjJo
Useful: YES

**A. Key points**
1. 100-day strategy: buy at the close when the close crosses above the highest close of 100 days; sell when the close is below the lowest close of 100 days.
2. 25-day strategy for volatile assets such as Bitcoin: buy on a new 25-day closing high; sell when the close is lower than the previous close.
3. Monthly rotation: rank SPY, TLT, EFA and EEM by last 3-month return; hold the best one for the next month.
4. Claim: momentum works best with look-back and holding of 3 to 12 months.

**B. Rules**

**Rule 1.1** — 100-day closing high/low trend rule
- Type: positional
- Market: Indices, commodities, crypto
- Timeframe: Daily
- Entry: Buy at close when close is above the highest close of the previous 100 days
- Stop: number not given (exit rule closes the trade)
- Exit: Sell at close when close is below the lowest close of the previous 100 days
- Conditions: Exclude today from the 100-day window
- Data needed: Daily closes
- Testable: yes
- Claim: None in notes
- Clarity: high

**Rule 1.2** — 25-day closing high burst
- Type: swing
- Market: Bitcoin and other volatile assets
- Timeframe: Daily
- Entry: Buy at close on a new 25-day closing high
- Stop: number not given (exit rule closes the trade)
- Exit: Sell at the first close below the previous close
- Conditions: Volatile assets only
- Data needed: Daily closes
- Testable: yes
- Claim: None in notes
- Clarity: high

**Rule 1.3** — 4-ETF monthly rotation, 3-month look-back
- Type: positional
- Market: SPY, TLT, EFA, EEM
- Timeframe: Monthly
- Entry: At month end buy the ETF with the highest 3-month return
- Stop: number not given
- Exit: Switch at next month end if another ETF ranks first
- Conditions: Always invested in one ETF
- Data needed: Monthly total returns
- Testable: yes
- Claim: Momentum works best over 3–12 months (CLAIM)
- Clarity: high

**C. Forecasts to track**
- None.

**D. Comment**
- The 25-day entry with a first-down-close exit is unusual: it only catches short bursts. Trading costs will decide the result.
- The rotation has no cash option, so it can hold a falling asset. Video 25 uses the same ETFs with 1 month; test 1, 3, 6 and 12 months together.

### Video 2: Backtesting the Williams Percent R trading strategy on the S&P 500 | Quantified Strategies | 7hrpH-b_2es
Useful: YES

**A. Key points**
1. Williams %R runs from 0 (highest high) to −100 (lowest low). Usual limits are −20 and −80, but a 2-day look-back was found best for short-term mean reversion.
2. Buy S&P 500 when 2-day Williams %R is below −90.
3. Exit when 2-day Williams %R is above −30 OR the close is above yesterday's high.
4. Claim since 1993: 580 trades, 11.5% a year, invested 22% of the time, maximum drawdown 17%, before slippage and commission.
5. Claim in bad years: 2008 +98.9%, 2020 crash +43.3%, 2022 +15.7%.

**B. Rules**

**Rule 2.1** — 2-day Williams %R mean reversion
- Type: swing
- Market: S&P 500 / SPY (test on Nifty)
- Timeframe: Daily
- Entry: Buy at close when Williams %R(2) is below −90
- Stop: number not given (exit rule closes the trade)
- Exit: Sell at close when Williams %R(2) is above −30 OR close is above yesterday's high
- Conditions: Long only; no trend filter
- Data needed: Daily OHLC
- Testable: yes
- Claim: 11.5% a year, 580 trades, 22% time invested, 17% max drawdown, no costs (CLAIM)
- Clarity: high

**C. Forecasts to track**
- None.

**D. Comment**
- Complete rule with a good sample size; my top pick of the short-term mean-reversion group.
- +98.9% in the 2008 crisis looks extreme against an 11.5% average and a 17% drawdown. Check which dates were used.
- The profit works out to roughly 0.6% per trade, so costs matter. The 2-day setting was optimised; also test 3, 4 and 5 days.

### Video 3: 5 Seasonal Trading Strategies (Backtest & Rules) | Quantified Strategies | AX8g8iy1CJE
Useful: YES

**A. Key points**
1. Santa Claus rally: buy S&P 500 on the first Friday after 14 December; sell on the 3rd trading day of January. Average gain 1.34%, tested since 1960 (claim).
2. Russell rebalancing: buy Russell 2000 on the first trading day after 23 June; sell on the first trading day of July. Average gain 1.3%, since 1987 (claim).
3. Easter: buy at close on Wednesday before Good Friday; sell at Thursday close. Average gain 0.35% (claim).
4. Thanksgiving: buy Tuesday before Thanksgiving; sell 24 hours later on Wednesday. "22-year winning streak" (claim).
5. Turn of month: buy 5 trading days before month end; sell on the 3rd trading day of the new month. Beats buy and hold with 33% time invested (claim).

**B. Rules**

**Rule 3.1** — Santa Claus rally
- Type: swing
- Market: S&P 500
- Timeframe: Daily, yearly event
- Entry: First Friday after 14 December (at close; [TEST VALUE], time not given)
- Stop: number not given (exit rule closes the trade)
- Exit: Close of the 3rd trading day of January
- Conditions: None
- Data needed: S&P 500 daily closes, US holiday calendar
- Testable: yes
- Claim: Average +1.34% since 1960 (CLAIM)
- Clarity: high

**Rule 3.2** — Russell 2000 rebalancing
- Type: swing
- Market: Russell 2000
- Timeframe: Daily, yearly event
- Entry: First trading day after 23 June
- Stop: number not given (exit rule closes the trade)
- Exit: First trading day of July
- Conditions: None
- Data needed: Russell 2000 daily closes
- Testable: yes
- Claim: Average +1.3% since 1987 (CLAIM)
- Clarity: high

**Rule 3.3** — Easter Wednesday–Thursday
- Type: swing
- Market: S&P 500
- Timeframe: Daily, yearly event
- Entry: Close on Wednesday before Good Friday
- Stop: number not given (exit rule closes the trade)
- Exit: Close on Thursday
- Conditions: About 24 hours
- Data needed: S&P 500 daily closes, Easter dates
- Testable: yes
- Claim: Average +0.35% (CLAIM)
- Clarity: high

**Rule 3.4** — Thanksgiving Tuesday–Wednesday
- Type: swing
- Market: S&P 500
- Timeframe: Daily, yearly event
- Entry: Tuesday before Thanksgiving (at close)
- Stop: number not given (exit rule closes the trade)
- Exit: Wednesday close
- Conditions: About 24 hours
- Data needed: S&P 500 daily closes, holiday dates
- Testable: yes
- Claim: 22-year winning streak (CLAIM; meaning of "streak" unclear)
- Clarity: high

**Rule 3.5** — Turn of the month (TOTM)
- Type: swing
- Market: S&P 500 (test on Nifty)
- Timeframe: Daily, monthly event
- Entry: Close of the 5th-last trading day of the month
- Stop: number not given (exit rule closes the trade)
- Exit: Close of the 3rd trading day of the new month
- Conditions: Cash on other days
- Data needed: Daily closes, trading calendar
- Testable: yes
- Claim: Better than buy and hold with 33% time invested (CLAIM)
- Clarity: high

**C. Forecasts to track**
- Santa rally, current year: entry Friday 18 December 2026, exit about 6 January 2027 (3rd US trading day; check calendar). Paper-track it.
- Turn of month: next window starts about 24 December 2026 and ends about 6 January 2027, so it overlaps with the Santa trade.
- Easter 2027: 24 to 25 March. Russell 2027: 24 June to 1 July. Thanksgiving 2027: 23 to 24 November.

**D. Comment**
- Exact calendar rules, very cheap to test. Turn of month is the most useful because it gives 12 trades a year; the others give only one.
- 33% exposure means about 7 of 21 days, which matches buying at the close of the 5th-last day. Videos 7 and 16 describe slightly different entry days, so test both.
- Compare each result with the average return of any same-length period. Russell changes its rebalancing schedule (a November event is being added, to my knowledge; verify), which can alter the June edge.

### Video 4: Bullish Reversal Trading Strategy – (Backtest and Rules) | Quantified Strategies | IF7-Ne2BV5k
Useful: YES

**A. Key points**
1. Bullish reversal day: low below yesterday's low, close above yesterday's close, and 5-day RSI below 35.
2. Exit after a fixed number of days; best result up to 24 trading days (example: gold ETF GLD, exit after 24 days).
3. Bearish reversal day: high above yesterday's high, close below yesterday's close, and 5-day RSI above 65.

**B. Rules**

**Rule 4.1** — Bullish reversal day + RSI(5) below 35
- Type: swing
- Market: GLD (gold), S&P 500; test on MCX gold and Nifty
- Timeframe: Daily
- Entry: Buy at close: low < yesterday's low, close > yesterday's close, RSI(5) < 35
- Stop: number not given
- Exit: After a fixed period; best up to 24 trading days
- Conditions: None
- Data needed: Daily OHLC
- Testable: yes
- Claim: Best result at about 24 days (CLAIM)
- Clarity: high

**Rule 4.2** — Bearish reversal day + RSI(5) above 65
- Type: swing
- Market: Same markets
- Timeframe: Daily
- Entry: Short at close: high > yesterday's high, close < yesterday's close, RSI(5) > 65
- Stop: number not given
- Exit: After a fixed number of days (number not given)
- Conditions: Test separately; shorting indices is harder
- Data needed: Daily OHLC
- Testable: yes
- Claim: None in notes
- Clarity: medium

**C. Forecasts to track**
- None.

**D. Comment**
- Useful for gold because the example is GLD. Simple, and can be checked by eye on a chart.
- 24 days is an optimised number. Test 5, 10, 15, 20 and 24 and look for a smooth pattern. Gold also rose strongly in much of the sample, which helps any long rule.

### Video 5: Is RSI-2 Actually Profitable? I Backtested 500 Stocks to Find Out | Backtest Everything | JI1LkCam8Ho
Useful: YES

**A. Key points**
1. RSI(2) tested on 500 S&P 500 stocks, 2019 to 2024.
2. Buy when RSI(2) is below 10; sell when RSI(2) is above 90.
3. Claim: 84% of stocks (420 of 500) were profitable; average return 31% over 5 years.

**B. Rules**

**Rule 5.1** — RSI(2) below 10 buy, above 90 sell on stocks
- Type: swing
- Market: S&P 500 stocks (test on Nifty 200)
- Timeframe: Daily
- Entry: Buy when RSI(2) closes below 10
- Stop: number not given
- Exit: Sell when RSI(2) closes above 90
- Conditions: No trend filter; [TEST VALUE] compare with "above 200 DMA"
- Data needed: Daily closes with past index members
- Testable: yes
- Claim: 84% of stocks profitable, +31% average over 5 years (CLAIM)
- Clarity: high

**C. Forecasts to track**
- None.

**D. Comment**
- "84% of stocks profitable" sounds strong, but 31% in 5 years is only about 5.5% a year, far less than a simple index holding in that period. So this version is weak.
- Testing today's 500 members over past years adds survivorship bias. The exit at 90 is slow; compare it with "close above yesterday's high".

### Video 6: Averaging Down Trading Strategy (Backtest+Performance) | Quantified Strategies | NBOGY39woyA
Useful: YES

**A. Key points**
1. Base rule: buy when 5-day RSI is below 35; exit when price is above yesterday's high.
2. Averaging-down version: 50% of capital when 5-day RSI is below 50.
3. Add the other 50% when RSI falls at least 5 more points and is still below 50.
4. Same exit for both.

**B. Rules**

**Rule 6.1** — RSI(5) below 35 mean reversion
- Type: swing
- Market: S&P 500 / SPY (market not stated in notes)
- Timeframe: Daily
- Entry: Buy at close when RSI(5) < 35
- Stop: number not given (exit rule closes the trade)
- Exit: Close above yesterday's high
- Conditions: None
- Data needed: Daily OHLC
- Testable: yes
- Claim: None in notes
- Clarity: high

**Rule 6.2** — Two-step averaging down on RSI(5)
- Type: swing
- Market: S&P 500 / SPY (market not stated in notes)
- Timeframe: Daily
- Entry: 50% at close when RSI(5) < 50; remaining 50% when RSI(5) is at least 5 points lower and still < 50
- Stop: number not given (exit rule closes the trade)
- Exit: Sell all when close is above yesterday's high
- Conditions: Maximum 2 entries
- Data needed: Daily OHLC
- Testable: yes
- Claim: None in notes
- Clarity: high

**C. Forecasts to track**
- None.

**D. Comment**
- The averaging is capped at two steps, so it is not a martingale. First entry at RSI 50 gives many more trades than 35.
- No stop, and size doubles in a fall. Compare the results per unit of capital, not only per trade. Never use this rule on single stocks or leveraged futures without a stop.

### Video 7: 7 Algo Trading Strategies (Backtests & Rules Included) | Quantified Strategies | NojfYk31_xI
Useful: YES

**A. Key points**
1. Scale-in on SPY: 50% on the first signal, 50% more if 5-day RSI falls by more than 5 points from the previous day (example 33 to 26).
2. "QS exit": sell at the close when the close is above yesterday's high. Claim: lower drawdown and more stable than an RSI exit.
3. First day of month: buy SPY at the last close of the month, sell at the first close of the new month.
4. Turn of month: claim that all stock-market returns come in the last 5 and first 3 trading days.
5. Trend filter: buy pullbacks only when price is above the 200 DMA.
6. Fabian model: hold S&P 500 while S&P 500, Dow and Utilities are all above their 39-week averages; exit when at least 2 are below.
7. Meb Faber model: hold SPY, TLT and GLD only when the 3-month average is above the 10-month average; otherwise cash.
8. Fewer rules usually mean a more robust strategy.

**B. Rules**

**Rule 7.1** — SPY scale-in on RSI(5) drop
- Type: swing
- Market: SPY (test on Nifty ETF)
- Timeframe: Daily
- Entry: 50% on first weakness signal ([TEST VALUE] RSI(5) < 35, from Video 6); add 50% if RSI(5) falls more than 5 points versus previous day
- Stop: number not given (exit rule closes the trade)
- Exit: Close above yesterday's high
- Conditions: None
- Data needed: Daily OHLC
- Testable: yes
- Claim: Drawdown improves; see Video 16 (CLAIM)
- Clarity: medium

**Rule 7.2** — QS exit: close above yesterday's high
- Type: swing
- Market: S&P 500 mean-reversion trades
- Timeframe: Daily
- Entry: Any RSI-weakness entry
- Stop: Not applicable
- Exit: Sell at the first close above yesterday's high
- Conditions: Use in place of an RSI exit; compare both
- Data needed: Daily OHLC
- Testable: yes
- Claim: Lower drawdown, smoother equity (CLAIM)
- Clarity: high

**Rule 7.3** — First trading day of month
- Type: swing
- Market: SPY (test on Nifty)
- Timeframe: Daily, monthly event
- Entry: Close of last trading day of month
- Stop: number not given (exit rule closes the trade)
- Exit: Close of first trading day of new month
- Conditions: None
- Data needed: Daily closes
- Testable: yes
- Claim: Average +0.25% per trade (from Video 16, CLAIM)
- Clarity: high

**Rule 7.4** — Turn of the month, 8-day version
- Type: swing
- Market: S&P 500 (test on Nifty)
- Timeframe: Daily, monthly event
- Entry: Close of 6th-last trading day, so the last 5 days are held
- Stop: number not given (exit rule closes the trade)
- Exit: Close of 3rd trading day of new month
- Conditions: Cash on other days
- Data needed: Daily closes
- Testable: yes
- Claim: All market returns come from these days (CLAIM)
- Clarity: high

**Rule 7.5** — 200 DMA filter for pullback buying
- Type: swing
- Market: S&P 500 (test on Nifty)
- Timeframe: Daily
- Entry: Buy short-term weakness only if close > 200 DMA ([TEST VALUE] RSI(5) < 35)
- Stop: number not given
- Exit: number not given; [TEST VALUE] close above yesterday's high
- Conditions: Trend filter
- Data needed: Daily OHLC, 200 DMA
- Testable: yes
- Claim: Lower risk; see Video 16 (CLAIM)
- Clarity: medium

**Rule 7.6** — Fabian 39-week timing model
- Type: positional
- Market: S&P 500 with Dow and Utilities as filters
- Timeframe: Weekly
- Entry: Buy at weekly close when S&P 500, Dow and Utilities are all above their 39-week averages
- Stop: number not given
- Exit: Weekly close when at least 2 of 3 are below their 39-week averages
- Conditions: Indian version: [TEST VALUE] Nifty 50, Nifty Bank, Nifty FMCG
- Data needed: Weekly closes
- Testable: yes
- Claim: None in notes
- Clarity: high

**Rule 7.7** — Faber 3-month / 10-month average model
- Type: positional
- Market: SPY, TLT, GLD (India: Nifty ETF, G-sec ETF, Gold ETF)
- Timeframe: Monthly
- Entry: Hold each asset at month end if 3-month average > 10-month average; equal weight
- Stop: number not given
- Exit: Cash when 3-month average ≤ 10-month average
- Conditions: Check once a month
- Data needed: Monthly closes
- Testable: yes
- Claim: See Video 16: 18% max drawdown, about 13.1% a year (CLAIM)
- Clarity: high

**C. Forecasts to track**
- None.

**D. Comment**
- Strong collection: Faber and Fabian are simple trend rules with few trades, suitable for a working person.
- "All returns come in 8 days" depends on the period and index; test it on Nifty since 1995.
- If exactly 1 of 3 Fabian indices is below its average, the rule means: no new buy, but keep holding. Code it that way.

### Video 8: I Backtested 1,000 Trading Strategies—Here’s What Actually Matters | Multi Strat Mark | Q_1ZIqu-cB0
Useful: PARTLY

**A. Key points**
1. Tuning a backtest for high win rate and low drawdown often produces a curve-fitted strategy.
2. Enough trades are needed before trusting a result. Minimum: number not given.
3. Include slippage, fill quality and commission.
4. The logic must be simple enough to explain, and execution simple enough to follow.
5. A hedge that neither raises return nor protects capital is only a cost.

**B. Rules**

**Rule 8.1** — Backtest acceptance: sample and cost check
- Type: other
- Market: All strategies
- Timeframe: Any
- Entry: Accept a strategy only with enough trades ([TEST VALUE] 100 or more) and after costs
- Stop: Not applicable
- Exit: Reject if the edge disappears with double slippage ([TEST VALUE])
- Conditions: Include slippage, commission and fill quality
- Data needed: Trade list, cost model
- Testable: yes
- Claim: None
- Clarity: medium

**Rule 8.2** — Hedge value test
- Type: options
- Market: Any hedged strategy
- Timeframe: Any
- Entry: Run the backtest with and without the hedge
- Stop: Not applicable
- Exit: Drop the hedge if neither return nor maximum drawdown improves
- Conditions: Include crash periods, otherwise the hedge always looks useless
- Data needed: Option or hedge price data
- Testable: yes
- Claim: None
- Clarity: medium

**C. Forecasts to track**
- None.

**D. Comment**
- Process rules, not a setup. The title's "1,000 strategies" has no statistics in the notes.
- Use the sample-size check on Video 11 and Video 24 in this packet.

### Video 9: Pre Market Report & Analysis 28 Aug: Expiry Day Outlook! Nifty Prediction, FII/DII,  & US Tariff | Market Talks with Vikram | TZtSgswAssQ
Useful: PARTLY

**A. Key points**
1. Levels for 28 August expiry. Year not given (probably 2025, because of the 50% US tariff). All expired.
2. Nifty closed at 24,712 (−1%), range 24,690–24,915. Bank Nifty 54,450 (−1.25%). Sensex 80,786 (−1%).
3. FII −₹656 crore; DII +₹760 crore. US tariff on Indian exports doubled to 50%: textiles, gems and jewellery, furniture hit.
4. Nifty support 24,635 / 24,535 / 24,470; resistance 24,900 / 24,970 / 25,033; no-trade zone 24,690–24,838.
5. Bank Nifty support 54,270 / 53,900 / 53,880; resistance 54,900 / 55,100 / 55,260; no-trade zone 54,395–54,720.
6. IndiGo: Gangwal family to sell about 3.1% by block deal, floor ₹5,858. "₹727 crore" looks too low for that stake (about ₹7,000 crore is more likely; verify).
7. Sona BLW: 1.04 crore shares (1.68%) bought at ₹454.51. SMS Pharma: USFDA "No Action Indicated". HFCL unit HTL: ₹11.82 crore army order. RVNL–Texmaco JV 51:49.
8. Other news: Dr. Reddy's tax stay, BSE subsidiary merger, Oil India–BPCL gas JV, Power Grid Karnataka order.

**B. Rules**

**Rule 9.1** — No-trade-zone breakout, Nifty up
- Type: intraday
- Market: Nifty 50
- Timeframe: Intraday (candle size not given; [TEST VALUE] 15-min)
- Entry: Price sustains above 24,838
- Stop: Close back inside the zone
- Exit: 24,900 / 24,970 / 25,033
- Conditions: 28 August only
- Data needed: Nifty intraday OHLC
- Testable: yes
- Claim: None
- Clarity: high

**Rule 9.2** — Fake breakout short, Nifty
- Type: intraday
- Market: Nifty 50
- Timeframe: Intraday
- Entry: Price breaks above 24,838, then closes back inside the zone
- Stop: Above the high of the fake breakout
- Exit: 24,770 then 24,700
- Conditions: 28 August only
- Data needed: Nifty intraday OHLC
- Testable: yes
- Claim: None
- Clarity: high

**Rule 9.3** — No-trade-zone breakdown, Nifty
- Type: intraday
- Market: Nifty 50
- Timeframe: Intraday
- Entry: Close below 24,690
- Stop: Above 24,690
- Exit: 24,630 / 24,535 / 24,470
- Conditions: 28 August only. First target heard as 24,630 but support listed as 24,635
- Data needed: Nifty intraday OHLC
- Testable: yes
- Claim: None
- Clarity: high

**Rule 9.4** — No-trade-zone breakout, Bank Nifty up
- Type: intraday
- Market: Bank Nifty
- Timeframe: Intraday
- Entry: Price sustains above 54,720
- Stop: Back inside below 54,720
- Exit: 54,900 / 55,100 / 55,260
- Conditions: 28 August only
- Data needed: Bank Nifty intraday OHLC
- Testable: yes
- Claim: None
- Clarity: high

**Rule 9.5** — No-trade-zone breakdown, Bank Nifty
- Type: intraday
- Market: Bank Nifty
- Timeframe: Intraday
- Entry: Close below 54,395
- Stop: Above 54,395
- Exit: 54,270 / 53,900 / 53,880
- Conditions: 28 August only. Last two targets are only 20 points apart; one may be wrong
- Data needed: Bank Nifty intraday OHLC
- Testable: yes
- Claim: None
- Clarity: high

**C. Forecasts to track**
- All levels were for 28 August only (expired).

**D. Comment**
- The reusable part is the structure: no-trade zone, breakout, breakdown, and fake-breakout reversal. To test it, define the zone by rule ([TEST VALUE] previous day's last-hour range).
- Weakness: first target from 24,838 is only 62 points away, and "sustains" is not defined.

### Video 10: 3 Index Trading Strategies (Backtest and Rules) | Quantified Strategies | UURZzdzdxTQ
Useful: PARTLY

**A. Key points**
1. Commodity/equity rotation: ratio of S&P GSCI to S&P 500 with a short moving average (21 days mentioned). Hold commodities when the ratio is above, equities when below.
2. Growth/value rotation: switch between IUSG (growth) and IUSV (value) by moving-average crossover. Lengths: number not given.
3. SPY mean reversion invested only 35% of the time. The rules are not given.

**B. Rules**

**Rule 10.1** — Commodity/equity ratio rotation
- Type: positional
- Market: S&P GSCI and S&P 500 (India: gold/silver ETF vs Nifty ETF)
- Timeframe: Daily
- Entry: Hold commodities when GSCI ÷ S&P 500 is above its 21-day average; hold equities when below
- Stop: number not given
- Exit: Switch on the opposite cross
- Conditions: Short average gives many switches; also test 50, 100 and 200 days
- Data needed: Daily closes of both indices
- Testable: yes
- Claim: None in notes
- Clarity: high

**Rule 10.2** — Growth/value ratio rotation
- Type: positional
- Market: IUSG and IUSV (India: Nifty 500 Value 50 vs a growth or quality index)
- Timeframe: Daily/weekly
- Entry: Hold the ETF whose ratio is above its moving average (lengths not given; [TEST VALUE] 50/200 days)
- Stop: number not given
- Exit: Switch on the opposite cross
- Conditions: None
- Data needed: Daily closes
- Testable: partly
- Claim: None in notes
- Clarity: medium

**C. Forecasts to track**
- None.

**D. Comment**
- The commodity/equity ratio is an uncommon rule and can be adapted to a gold/Nifty ratio in India.
- Weakness: a 21-day average on a ratio will switch often. Futures-based commodity ETFs lose roll cost, so use real ETF prices, not the index.

### Video 11: This Swing Trading Strategy has 93% Win Rate | Mayank Trades | VTpvZML1fec
Useful: PARTLY

**A. Key points**
1. RSI used as momentum, not as overbought: buy when RSI crosses 70, exit at 80.
2. Better on the 4-hour chart.
3. Claim: 92.86% win rate and 5,200 points profit. Market, dates, stop and number of trades: not given.

**B. Rules**

**Rule 11.1** — RSI 70 to 80 momentum ride
- Type: swing
- Market: Not stated; [TEST VALUE] Nifty, Bank Nifty, gold
- Timeframe: 4-hour
- Entry: Buy when an RSI (length not given; [TEST VALUE] 14) candle closes above 70
- Stop: number not given; [TEST VALUE] RSI closes below 60
- Exit: RSI closes above 80
- Conditions: None
- Data needed: 4-hour OHLC
- Testable: partly
- Claim: 92.86% win rate, 5,200 points (CLAIM)
- Clarity: medium

**C. Forecasts to track**
- None.

**D. Comment**
- 92.86% is exactly 13 wins out of 14 trades. The sample may be only 14 trades, so the win rate proves very little.
- Biggest problem: no exit if RSI never reaches 80. Open losing trades may be hidden from the win rate.

### Video 12: This ETF Momentum Strategy Feels Like Cheating (+39% CAGR Backtest) | Quantinuous | WjaPSFGesQg
Useful: YES

**A. Key points**
1. Monthly momentum on 10 liquid Indian sector and asset ETFs. The ETF list is not in the notes.
2. Score = 50% × 3-month return + 30% × 6-month return + 20% × 12-month return.
3. Hold top 2 (50% each) or top 3 (33.3% each); rebalance on the first trading day of the month.
4. Filter: if Nifty 50 is below its 200 DMA on that day, sell everything and stay in cash or Liquid BeES.
5. Claim, November 2022 to October 2026: ₹5 lakh became ₹18.39 lakh (39% a year) with top 2; Nifty BeES 7.5% a year.
6. Claim: maximum drawdown 29%, win rate 52%, average win +32%, average loss −3%; in cash 14 of 48 months.

**B. Rules**

**Rule 12.1** — Sector ETF momentum with Nifty 200 DMA filter
- Type: positional
- Market: 10 liquid NSE ETFs (list not given)
- Timeframe: Monthly
- Entry: First trading day of month: buy top 2 by score (0.5×3M + 0.3×6M + 0.2×12M), 50% each; or top 3 at 33.3% each
- Stop: Nifty below 200 DMA on the check day: 100% cash or Liquid BeES
- Exit: Sell when an ETF leaves the top 2 (or 3) at the next monthly check
- Conditions: Nifty 50 above its 200 DMA
- Data needed: Adjusted ETF prices, iNAV, Nifty closes
- Testable: yes
- Claim: 39% CAGR vs 7.5% Nifty BeES; max drawdown 29%; win rate 52% (CLAIM)
- Clarity: high

**C. Forecasts to track**
- None.

**D. Comment**
- Best rule for India in this packet: exact, low effort, few trades. ₹5 lakh to ₹18.39 lakh in 4 years is 38.5% a year, so the arithmetic is right.
- Only 48 months, and the 10 ETFs were probably chosen after knowing which did well. Test with sector INDEX data from 2005 to get a fair result.
- Gold ETF inside the list can fall under the Nifty filter too; test keeping gold when Nifty is below 200 DMA. Include ETF spread, premium over iNAV and short-term tax.

### Video 13: FII vs DII vs Retail Holding: Who Owns Indian Stock Market in 2025? Complete analysis... | Investment knowledge | YGPvvX56agk
Useful: PARTLY

**A. Key points**
1. FIIs drive short-term moves; strong buying can bring 20–30% rallies (claim).
2. FII flow depends on US rates, dollar index, USD/INR, geopolitics, crude and crypto.
3. DIIs stabilise the market with money from SIPs, LIC and pension funds. Retail is most active in mid caps, small caps and in earnings season.
4. FII flow: 2020 about +₹64,000 crore; 2021 −92,000; 2022 −2,78,000; 2023 −16,000; 2024 −3,00,000; 2025 so far −72,000.
5. DII flow: 2021 about +₹94,000 crore; 2022 +76,000; 2023 +1,84,000; 2024 +5,50,000; 2025 so far +7,00,000.
6. Holding: FII from about 20–20.5% (2020–21) to about 15.8% (2025); DII from about 13% (2020) to about 17.6%. They were equal near 16.5% in 2024.
7. Monthly SIP: about ₹8,000 crore (2020) to ₹25,000–29,500 crore (2024–25).

**B. Rules**

**Rule 13.1** — DII absorption of FII selling
- Type: positional
- Market: Nifty 50, Nifty Midcap/Smallcap
- Timeframe: Monthly
- Entry: Stay long or buy when FIIs are net sellers but DII buying is larger in the same month and SIP inflow is above ₹25,000 crore
- Stop: number not given
- Exit: When DII buying no longer covers FII selling, or SIP inflow falls ([TEST VALUE] 2 months in a row)
- Conditions: Compare DII ÷ FII ratio, not rupee amounts
- Data needed: Monthly FII/DII cash data, AMFI SIP data, index closes
- Testable: yes
- Claim: DIIs fully absorb FII selling (CLAIM)
- Clarity: medium

**C. Forecasts to track**
- None.

**D. Comment**
- New point: ownership has crossed over, so old FII-flow rules may be weaker after 2021. Test before and after 2021 separately.
- The notes say DII buying rose every year since 2021, but 2022 (76,000) is below 2021 (94,000). The 2022 figure may be wrong (possibly 2,76,000). Use NSE/NSDL data, not these numbers.

### Video 14: I Re-Created A Quant Trading Strategy With Claude Code (Insanely Cool) | Lewis Jackson | ZVMTeDBmSrI
Useful: YES

**A. Key points**
1. Market state by last 20-day return: +5% or more = bull; −5% or less = bear; between = sideways.
2. Markov idea: tomorrow's state depends only on today's state.
3. Count past changes to build a 3×3 table of probabilities. The diagonal shows how "sticky" a state is.
4. Forecast N days ahead by raising the table to the power N.
5. Signal = probability of bull − probability of bear. Positive = long, negative = short; a bigger number means a bigger position.
6. A Hidden Markov Model can find the states without fixed limits.
7. Walk-forward: rebuild the table every day using only past data.

**B. Rules**

**Rule 14.1** — 3-state regime filter (20-day ±5%)
- Type: other
- Market: Any index or asset
- Timeframe: Daily
- Entry: Label the day bull if 20-day return ≥ +5%, bear if ≤ −5%, otherwise sideways
- Stop: Not applicable
- Exit: State changes
- Conditions: Use as a filter for other strategies; ±5% suits some assets and not others
- Data needed: Daily closes
- Testable: yes
- Claim: None
- Clarity: high

**Rule 14.2** — Markov probability long/short signal
- Type: positional
- Market: Any index or asset
- Timeframe: Daily
- Entry: Long if P(bull tomorrow) − P(bear tomorrow) > 0; short if < 0; size by the difference
- Stop: number not given
- Exit: When the sign changes (or the difference shrinks)
- Conditions: Rebuild the table daily with past data only
- Data needed: Daily closes
- Testable: yes
- Claim: None in notes
- Clarity: medium

**C. Forecasts to track**
- None.

**D. Comment**
- Interesting and codable. The regime filter alone is probably more useful than the signal.
- Main weakness: 20-day returns overlap, so today and tomorrow share 19 of 20 days. The states look sticky automatically; this is not proof of an edge. "Bull state tomorrow" also does not mean a positive return tomorrow.
- Always compare with a simple rule: long when 20-day return is above zero.

### Video 15: 4 Overnight Trading Strategies: Rules & Backtest | Quantified Strategies | _XVib3RF9sU
Useful: YES

**A. Key points**
1. Buy at the close after 3 lower closes in a row; sell at the next open.
2. Holding until the next close nearly doubles the gain (claim).
3. Buy at the close when 2-day RSI is below 10; sell at the next open.
4. Holding until the next close more than doubles the gain (claim).
5. Market, win rate and trade count: not given in the notes. The title says 4 strategies; the notes give 2 entries with 2 exits each.

**B. Rules**

**Rule 15.1** — 3 lower closes, overnight
- Type: swing
- Market: Not stated, probably SPY (test on Nifty)
- Timeframe: Daily, overnight
- Entry: Buy at close on the third lower close in a row
- Stop: number not given
- Exit: Next day open
- Conditions: None
- Data needed: Daily open and close
- Testable: yes
- Claim: None in notes
- Clarity: high

**Rule 15.2** — 3 lower closes, until next close
- Type: swing
- Market: Same
- Timeframe: Daily, 1 day
- Entry: Same entry
- Stop: number not given
- Exit: Next day close
- Conditions: None
- Data needed: Daily open and close
- Testable: yes
- Claim: Nearly double the overnight gain (CLAIM)
- Clarity: high

**Rule 15.3** — RSI(2) below 10, overnight
- Type: swing
- Market: Same
- Timeframe: Daily, overnight
- Entry: Buy at close when RSI(2) < 10
- Stop: number not given
- Exit: Next day open
- Conditions: None
- Data needed: Daily open and close
- Testable: yes
- Claim: None in notes
- Clarity: high

**Rule 15.4** — RSI(2) below 10, until next close
- Type: swing
- Market: Same
- Timeframe: Daily, 1 day
- Entry: Same entry
- Stop: number not given
- Exit: Next day close
- Conditions: None
- Data needed: Daily open and close
- Testable: yes
- Claim: More than double the overnight gain (CLAIM)
- Clarity: high

**C. Forecasts to track**
- None.

**D. Comment**
- Very simple and good for Nifty, where a large part of the long-term gain is often said to come from overnight gaps. Test that first.
- RSI needs the closing price, so in practice you must calculate at about 3:20–3:25 PM; compare with exact-close results. Gains per trade are small, so futures costs can remove them.

### Video 16: 7 Systematic Algo Trading Strategies (Backtests And Rules) | Quantified Strategies | a-D-qbFkOeQ
Useful: YES

**A. Key points**
1. Repeats the Video 7 strategies with more statistics, plus one QQQ strategy.
2. Scale-in with the RSI(5) drop of more than 5 points: maximum drawdown falls from 23% to 17% (claim).
3. QS exit (close above yesterday's high) gives a smoother equity curve than an RSI exit.
4. First trading day of month: average gain 0.25% per trade (claim). Turn of month: last 5 and first 3 days, 8 days in total.
5. Pullbacks above the 200 DMA: invested less than 30% of the time.
6. Fabian: all three indices above 39-week average = hold; 2 or more below = exit.
7. Faber: 3-month average above 10-month average; equal weight; maximum drawdown 18%, about 13.1% a year (claim).
8. QQQ mean reversion: 2 entry conditions and 1 exit condition (not disclosed); invested 13% of the time, about 12.5% a year (claim).

**B. Rules**

**Rule 16.1** — SPY scale-in on RSI(5) drop (same as Video 7)
- Type: swing
- Market: SPY
- Timeframe: Daily
- Entry: 50% on weakness; 50% more if RSI(5) drops more than 5 points versus previous day (33 to 26)
- Stop: number not given (exit rule closes the trade)
- Exit: Close above yesterday's high
- Conditions: First "weakness" signal not defined; [TEST VALUE] RSI(5) < 35
- Data needed: Daily OHLC
- Testable: yes
- Claim: Drawdown 23% to 17% (CLAIM)
- Clarity: medium

**Rule 16.2** — QS exit (same as Video 7)
- Type: swing
- Market: S&P 500 mean-reversion trades
- Timeframe: Daily
- Entry: Any RSI-weakness entry
- Stop: Not applicable
- Exit: Close above yesterday's high
- Conditions: None
- Data needed: Daily OHLC
- Testable: yes
- Claim: Smaller drawdowns (CLAIM)
- Clarity: high

**Rule 16.3** — First trading day of month (same as Video 7)
- Type: swing
- Market: SPY / index
- Timeframe: Daily, monthly event
- Entry: Close of last trading day of month
- Stop: number not given (exit rule closes the trade)
- Exit: Close of first trading day of new month
- Conditions: None
- Data needed: Daily closes
- Testable: yes
- Claim: Average +0.25% per trade (CLAIM)
- Clarity: high

**Rule 16.4** — Turn of the month (same as Videos 3 and 7)
- Type: swing
- Market: SPY / index
- Timeframe: Daily, monthly event
- Entry: Close of 5th-last trading day (to hold 8 full days, entry must be the close of the 6th-last day)
- Stop: number not given (exit rule closes the trade)
- Exit: Close of 3rd trading day of new month
- Conditions: Cash on other days
- Data needed: Daily closes
- Testable: yes
- Claim: None
- Clarity: high

**Rule 16.5** — 200 DMA pullback filter (same as Video 7)
- Type: swing
- Market: SPY
- Timeframe: Daily
- Entry: Short-term weakness with close > 200 DMA
- Stop: number not given
- Exit: Close on short-term strength; [TEST VALUE] close above yesterday's high
- Conditions: Trend filter
- Data needed: Daily OHLC
- Testable: yes
- Claim: Invested less than 30% of the time (CLAIM)
- Clarity: medium

**Rule 16.6** — Fabian 39-week model (same as Video 7)
- Type: positional
- Market: S&P 500
- Timeframe: Weekly
- Entry: All three (S&P 500, Dow, Utilities) above 39-week average
- Stop: number not given
- Exit: 2 or more below 39-week average
- Conditions: None
- Data needed: Weekly closes
- Testable: yes
- Claim: None
- Clarity: high

**Rule 16.7** — Faber 3/10-month model (same as Video 7)
- Type: positional
- Market: SPY, TLT, GLD
- Timeframe: Monthly
- Entry: 3-month average > 10-month average; equal weight in qualifying assets
- Stop: number not given
- Exit: 3-month average below 10-month average
- Conditions: None
- Data needed: Monthly closes
- Testable: yes
- Claim: 18% max drawdown, about 13.1% a year (CLAIM)
- Clarity: high

**Rule 16.8** — QQQ mean reversion (rules hidden)
- Type: swing
- Market: QQQ
- Timeframe: Daily
- Entry: 2 conditions, not disclosed
- Stop: number not given
- Exit: 1 condition, not disclosed
- Conditions: None
- Data needed: Cannot be tested without the rules
- Testable: no
- Claim: 13% time invested, about 12.5% a year (CLAIM)
- Clarity: low

**C. Forecasts to track**
- None.

**D. Comment**
- Use Video 7 and 16 as one source: rules from 7, statistics from 16.
- Entry day for turn of month differs by one day between the videos (8 days held against 7). A real edge should survive both versions.
- A 13.1% a year Faber result is helped by the long fall in US interest rates, which lifted TLT. That help may not repeat.

### Video 17: Feature Request: Introduction of an Advanced Trading Chart Platform in Zerodha Kite | TradingQnA (article) | 199736
Useful: NO — a feature request about Zerodha Kite charts; no trading or investing rule.

### Video 18: I Backtested 6 Larry Connors Strategies (Results Revealed) | Quantified Strategies | gX8FjjKR7ec
Useful: YES

**A. Key points**
1. All rules are daily, long only and need the close above the 200 DMA.
2. Modified Double 5: buy on a 5-day low close; sell on a 5-day high close.
3. Multiple days down: close below 5-day average and price down at least 4 of the last 5 days; sell when close is above yesterday's high.
4. Percent B: Bollinger (5 days, 2 standard deviations) %B below 0.2 for 3 days in a row; sell when close is above yesterday's high.
5. R3: 2-day RSI falls 3 days in a row and is below 20; sell when RSI(2) is above 70.
6. RSI 30/50: buy when 5-day RSI is below 30; sell when it is above 50.
7. 3-day high-low: both high and low lower than the previous day for 3 days in a row. Exit: not given in the notes.
8. Combining many similar mean-reversion rules may not help because they trade at the same time.

**B. Rules**

**Rule 18.1** — Connors Double 5
- Type: swing
- Market: S&P 500 / SPY (test on Nifty)
- Timeframe: Daily
- Entry: Close > 200 DMA and close is the lowest of 5 days
- Stop: number not given (exit rule closes the trade)
- Exit: Close is the highest of 5 days
- Conditions: Long only
- Data needed: Daily OHLC
- Testable: yes
- Claim: None in notes
- Clarity: high

**Rule 18.2** — Connors multiple days down
- Type: swing
- Market: Same
- Timeframe: Daily
- Entry: Close > 200 DMA, close < 5 DMA, down at least 4 of last 5 days
- Stop: number not given (exit rule closes the trade)
- Exit: Close above yesterday's high
- Conditions: Long only
- Data needed: Daily OHLC
- Testable: yes
- Claim: None in notes
- Clarity: high

**Rule 18.3** — Connors Percent B
- Type: swing
- Market: Same
- Timeframe: Daily
- Entry: Close > 200 DMA and %B (5, 2) < 0.2 for the 3rd day in a row
- Stop: number not given (exit rule closes the trade)
- Exit: Close above yesterday's high
- Conditions: Long only
- Data needed: Daily OHLC
- Testable: yes
- Claim: None in notes
- Clarity: high

**Rule 18.4** — Connors R3
- Type: swing
- Market: Same
- Timeframe: Daily
- Entry: Close > 200 DMA, RSI(2) down 3 days in a row, RSI(2) < 20 today
- Stop: number not given (exit rule closes the trade)
- Exit: RSI(2) above 70
- Conditions: Long only
- Data needed: Daily closes
- Testable: yes
- Claim: None in notes
- Clarity: high

**Rule 18.5** — Connors RSI 30/50
- Type: swing
- Market: Same
- Timeframe: Daily
- Entry: Close > 200 DMA and RSI(5) < 30
- Stop: number not given (exit rule closes the trade)
- Exit: RSI(5) above 50
- Conditions: Long only
- Data needed: Daily closes
- Testable: yes
- Claim: None in notes
- Clarity: high

**Rule 18.6** — Connors 3-day high-low
- Type: swing
- Market: Same
- Timeframe: Daily
- Entry: Close > 200 DMA; high and low both below the previous day's for the 3rd day in a row
- Stop: number not given (exit rule closes the trade)
- Exit: number not given; [TEST VALUE] close above yesterday's high or above 5 DMA
- Conditions: Long only
- Data needed: Daily OHLC
- Testable: yes
- Claim: None in notes
- Clarity: medium

**C. Forecasts to track**
- None.

**D. Comment**
- Six exact rules with a common trend filter. Code them together and compare on Nifty with the same costs.
- Most valuable point: they overlap. Choose the best one or two; running all six is really one large trade.
- The title says "results revealed" but the notes contain no results. There is no stop-loss, so check the worst single trade.

### Video 19: 3 Profitable Trading Strategies (Backtest & Rules) | Quantified Strategies | j1qjX0Zxpd0
Useful: PARTLY

**A. Key points**
1. Rubber Band: buy weakness, sell strength; works on stocks since about 1985 (claim). The exact formula is not given.
2. Golden Cross: 50-day average against 200-day average; avoids long, deep drawdowns. Better with EMA than SMA (claim).
3. Combined: hold the index by trend rule, and trade mean reversion only when the 200 DMA is above the 50 DMA (bear phase).

**B. Rules**

**Rule 19.1** — Golden Cross 50/200
- Type: positional
- Market: S&P 500 (test on Nifty)
- Timeframe: Daily
- Entry: Buy when 50-day average crosses above 200-day average
- Stop: number not given
- Exit: Sell when 50-day average crosses below 200-day average
- Conditions: Test SMA and EMA
- Data needed: Daily closes
- Testable: yes
- Claim: EMA performs better than SMA; smaller drawdowns (CLAIM)
- Clarity: high

**Rule 19.2** — Dual mode: trend in bull, mean reversion in bear
- Type: swing
- Market: SPY, QQQ (test on Nifty)
- Timeframe: Daily
- Entry: If 50 DMA > 200 DMA hold the index. If 200 DMA > 50 DMA, trade short-term dips only ([TEST VALUE] Williams %R(2) < −90, from Video 2)
- Stop: number not given
- Exit: Dip trades: close above yesterday's high ([TEST VALUE]); trend holding: golden-cross exit
- Conditions: Rubber Band formula missing
- Data needed: Daily OHLC
- Testable: partly
- Claim: None in notes
- Clarity: medium

**C. Forecasts to track**
- None.

**D. Comment**
- Unusual: it buys dips in bear markets, the opposite of Video 18, which allows dips only above the 200 DMA. The two together cover both phases.
- Buying dips in a bear market without a stop has the largest risk of one very bad trade. Use small size in testing.

### Video 20: Master VWAP & MACD Strategy – 191% Profit Backtest! | Quant Tactics | kh36Nv59H4Y
Useful: YES

**A. Key points**
1. 1-hour chart with rolling VWAP (200 bars) and MACD. MACD settings: not given.
2. Long: close above rolling VWAP and MACD line crosses above signal. Enter on the next candle.
3. Short: close below rolling VWAP and MACD line crosses below signal. Enter on the next candle.
4. Stop: 2.5 × ATR below the signal candle low (above the high for shorts). ATR length: not given. Target: 3 times the risk.
5. Tested by walk-forward: optimise on past data, then trade 1 unseen month, repeated for 12 months.
6. Title claims 191% profit. Market, number of trades and costs: not given.

**B. Rules**

**Rule 20.1** — Rolling VWAP(200) + MACD long
- Type: swing
- Market: Not stated, probably crypto ([TEST VALUE] also Nifty futures, gold)
- Timeframe: 1-hour
- Entry: Next candle open after close > 200-bar rolling VWAP and MACD crosses above signal ([TEST VALUE] 12, 26, 9)
- Stop: 2.5 × ATR ([TEST VALUE] 14) below signal candle low
- Exit: 3 × risk
- Conditions: None
- Data needed: 1-hour OHLCV with real volume
- Testable: yes
- Claim: 191% profit; 12 months walk-forward (CLAIM)
- Clarity: high

**Rule 20.2** — Rolling VWAP(200) + MACD short
- Type: swing
- Market: Same
- Timeframe: 1-hour
- Entry: Next candle open after close < 200-bar rolling VWAP and MACD crosses below signal
- Stop: 2.5 × ATR above signal candle high
- Exit: 3 × risk
- Conditions: None
- Data needed: 1-hour OHLCV with real volume
- Testable: yes
- Claim: Included in the same claim
- Clarity: high

**C. Forecasts to track**
- None.

**D. Comment**
- Good: full rules with walk-forward testing, which is better than a single backtest. It needs a win rate of only about 25% before costs.
- If values were re-optimised every month, the fixed values above are not what produced 191%. Test with fixed values.

### Video 21: I Backtested an ATR Strategy on Bitcoin — Here’s What Happened | Trading Uncovered Official | r-0gpBTHAKo
Useful: YES

**A. Key points**
1. BTCUSD, 1-hour chart, ATR length 14.
2. Trigger: candle range is at least 1.5 × ATR.
3. Green candle = buy; red candle = sell.
4. Stop 1 × ATR, target 2 × ATR from entry.
5. Test: 1 January to 1 September 2026, $10,000 capital, 0.01 lot. The result is not in the notes.

**B. Rules**

**Rule 21.1** — Large-candle ATR breakout
- Type: intraday
- Market: BTCUSD (test on gold and Nifty futures)
- Timeframe: 1-hour
- Entry: Close of a candle whose high−low ≥ 1.5 × ATR(14): buy if close > open, sell if close < open
- Stop: 1 × ATR(14)
- Exit: 2 × ATR(14)
- Conditions: Use ATR of the previous candle so the big candle does not raise its own limit (my suggestion)
- Data needed: 1-hour OHLC
- Testable: yes
- Claim: Result not given
- Clarity: high

**C. Forecasts to track**
- None.

**D. Comment**
- Fully mechanical and quick to test. It needs more than 33.3% wins before costs.
- Direction is taken from the body only: a candle with a long wick can be a reversal. [TEST VALUE] add "close in the outer 25% of the range".
- Eight months of one asset is too short.

### Video 22: 8 Quant Trading Strategies (Backtests & Rules Included) | Quantified Strategies | rlSkRMmycWo
Useful: YES

**A. Key points**
1. The title says 8 strategies; the notes have 4, three of them repeats.
2. Russell 2000: buy the first trading day after 23 June; sell the first trading day of July.
3. Faber rotation: SPY, GLD, TLT when 3-month average is above 10-month average; otherwise stay out for a month.
4. Consumer staples (XLP): buy when weekly RSI is below 15; sell when above 20. RSI length: not given.
5. Turn of month is written as "buy on the fifth trading day of the month". This is wrong; Videos 3, 7 and 16 say the fifth-LAST trading day.

**B. Rules**

**Rule 22.1** — Russell rebalancing (same as Video 3)
- Type: swing
- Market: Russell 2000
- Timeframe: Daily, yearly event
- Entry: First trading day after 23 June
- Stop: number not given (exit rule closes the trade)
- Exit: First trading day of July
- Conditions: None
- Data needed: Russell 2000 daily closes
- Testable: yes
- Claim: +1.3% average (from Video 3, CLAIM)
- Clarity: high

**Rule 22.2** — Faber 3/10-month model (same as Video 7)
- Type: positional
- Market: SPY, GLD, TLT
- Timeframe: Monthly
- Entry: 3-month average > 10-month average at month end; divide capital equally
- Stop: number not given
- Exit: 3-month average < 10-month average at month end
- Conditions: None
- Data needed: Monthly closes
- Testable: yes
- Claim: See Video 16
- Clarity: high

**Rule 22.3** — Weekly RSI extreme on consumer staples
- Type: swing
- Market: XLP (test on Nifty FMCG)
- Timeframe: Weekly
- Entry: Buy at weekly close when RSI < 15 (length not given; [TEST VALUE] 2)
- Stop: number not given
- Exit: Sell at weekly close when RSI > 20
- Conditions: Defensive sector only
- Data needed: Weekly closes
- Testable: yes
- Claim: None in notes
- Clarity: medium

**Rule 22.4** — Turn of the month (corrected; same as Video 3)
- Type: swing
- Market: Stock index
- Timeframe: Daily, monthly event
- Entry: Close of the 5th-LAST trading day (note said 5th trading day, which is wrong)
- Stop: number not given (exit rule closes the trade)
- Exit: Close of 3rd trading day of new month
- Conditions: Cash on other days
- Data needed: Daily closes
- Testable: yes
- Claim: None in notes
- Clarity: medium

**C. Forecasts to track**
- None.

**D. Comment**
- New item: weekly RSI on a defensive sector. Nifty FMCG is a natural Indian test.
- With normal RSI(14), a weekly value below 15 almost never happens on a staples index, so the length must be very short. Exit at 20 is very quick; also test 50.

### Video 23: 🚨 FII की बड़ी बिकवाली! अब क्या होगा? | Nifty BankNifty Sensex Analysis 09 Dec | US Fed | Profit2day | tS98oOgyRLQ
Useful: PARTLY

**A. Key points**
1. Outlook for 9 December 2026. On 8 December FIIs sold ₹10,230 crore (largest since 8 October); DIIs bought ₹14,879 crore.
2. FOMC: 25 basis points hike expected; a 50 basis points hike would bring heavy selling.
3. US FCC may act on satellite communication/Starlink on 17 December; possible effect on Airtel and Jio.
4. Nifty support 25,700 and 25,518; resistance 26,164.
5. Bank Nifty support 63,205–63,350 and 62,532; resistance 66,149.
6. Sensex support 83,728 and 83,331; resistance 85,277–85,466.
7. WTI crude: below $80 can go to $75.
8. FIIs and proprietary traders have more call writing, which is bearish.

**B. Rules**

**Rule 23.1** — Nifty demand-zone long
- Type: swing
- Market: Nifty 50
- Timeframe: Daily/intraday
- Entry: Price stabilises at 25,700 or 25,518 ([TEST VALUE] 15-min close back above the level)
- Stop: Clear break below the zone
- Exit: 26,164 resistance
- Conditions: 9 December 2026 week
- Data needed: Nifty OHLC
- Testable: yes
- Claim: None
- Clarity: medium

**Rule 23.2** — Bank Nifty demand-zone long
- Type: swing
- Market: Bank Nifty
- Timeframe: Daily/intraday
- Entry: Near 63,205–63,350 or 62,532
- Stop: Close below the level used
- Exit: 66,149 resistance
- Conditions: Same
- Data needed: Bank Nifty OHLC
- Testable: yes
- Claim: None
- Clarity: medium

**Rule 23.3** — Sensex support long
- Type: swing
- Market: Sensex
- Timeframe: Daily/intraday
- Entry: Near 83,728 or 83,331
- Stop: Below the support used
- Exit: 85,277–85,466
- Conditions: Same
- Data needed: Sensex OHLC
- Testable: yes
- Claim: None
- Clarity: medium

**Rule 23.4** — WTI below $80 short
- Type: swing
- Market: WTI crude / MCX crude
- Timeframe: Daily
- Entry: Daily close below $80 ("sustains" not defined)
- Stop: Back above $80
- Exit: $75
- Conditions: None
- Data needed: WTI daily OHLC
- Testable: yes
- Claim: None
- Clarity: high

**Rule 23.5** — Heavy FII selling fully absorbed by DIIs
- Type: positional
- Market: Nifty 50
- Timeframe: Daily
- Entry: After a day of FII selling above ₹10,000 crore with larger DII buying, measure the next 1, 5 and 10 days (test framework is mine)
- Stop: number not given
- Exit: number not given
- Conditions: FII −10,230 and DII +14,879 crore on 8 December
- Data needed: Daily FII/DII cash data, Nifty closes
- Testable: yes
- Claim: None
- Clarity: medium

**C. Forecasts to track**
- Nifty 26,164 from support at 25,700/25,518 (from 9 December 2026; verify).
- WTI to $75 after a break below $80 (time frame not given).
- FCC satellite decision on 17 December 2026: effect on Bharti Airtel and Jio.
- Heavy selling if the Fed hikes 50 basis points.

**D. Comment**
- Best reusable idea: what happens after a FII sell day above ₹10,000 crore? Easy to test with free data.
- Conflict: the rules buy support while option data is called bearish. The order of the two supports also allows buying twice in a falling market, so use one position only.

### Video 24: 90.36% Win Rate RSI Strategy: Proven & Backtested | Quantified Strategies | xEVEubP4iY4
Useful: YES

**A. Key points**
1. Triple RSI: buys short pullbacks inside a long-term uptrend on SPY.
2. Conditions: close above 200 DMA; RSI(5) below 30; RSI(5) down 3 days in a row; RSI(5) three days ago below 60.
3. Exit when RSI(5) crosses above 50.
4. Claim on SPY since 1993: 83 trades, 90.36% wins, average about 1.4% per trade, about 5 days holding.
5. Stop-loss: number not given.

**B. Rules**

**Rule 24.1** — Triple RSI pullback
- Type: swing
- Market: SPY (test on Nifty, Bank Nifty)
- Timeframe: Daily
- Entry: At close: close > 200 DMA, RSI(5) < 30, RSI(5) lower for 3 days in a row, RSI(5) three days ago < 60
- Stop: number not given (exit rule closes the trade)
- Exit: RSI(5) closes above 50 (about 5 days)
- Conditions: Long only; also test next-day open entry
- Data needed: Daily closes
- Testable: yes
- Claim: 90.36% wins, 83 trades since 1993, about +1.4% per trade (CLAIM)
- Clarity: high

**C. Forecasts to track**
- None.

**D. Comment**
- Exact rule, and the numbers agree: 75 wins of 83 is 90.36%. But 83 trades in about 33 years is only 2–3 a year, so it cannot be a main strategy.
- It is the Connors RSI 30/50 rule (Video 18) with two extra filters. Compare the two: if results are similar, use the simpler one.
- High win rate with no stop usually means a few large losses. Look at the worst trade and drawdown, which the notes do not give.

### Video 25: SECTOR ROTATION Trading Strategy (Backtest And Rules) | Quantified Strategies | yOvQBxyqX2E
Useful: YES

**A. Key points**
1. Universe: SPY, TLT, EFA and EEM.
2. Each month end, rank by last 1-month return and put 100% into the best ETF.
3. Hold 1 month and repeat.

**B. Rules**

**Rule 25.1** — 4-ETF monthly rotation, 1-month look-back
- Type: positional
- Market: SPY, TLT, EFA, EEM (India: Nifty, Nifty Next 50, Gold, G-sec and Nasdaq ETFs)
- Timeframe: Monthly
- Entry: At month end buy the ETF with the highest 1-month return, 100%
- Stop: number not given
- Exit: Switch at next month end if another ETF ranks first
- Conditions: Always invested; no cash filter
- Data needed: Monthly total returns
- Testable: yes
- Claim: None in notes
- Clarity: high

**C. Forecasts to track**
- None.

**D. Comment**
- Called "sector rotation" but it rotates asset classes, not sectors. Same as Video 1 except 1-month instead of 3-month look-back.
- Video 1 itself says momentum works best over 3–12 months, so 1 month is the weaker choice and will trade more. Video 12 (3/6/12-month score plus 200 DMA filter) is the better design.

---
## Top 10 most promising rules

1. **Indian sector ETF momentum with Nifty 200 DMA filter (Video 12)** — made for NSE ETFs, exact formula, one check a month; must be retested on longer index history.
2. **2-day Williams %R mean reversion (Video 2)** — complete rule, 580 trades and low time in market; best sample size in the short-term group.
3. **Faber 3/10-month average on equity, bonds and gold (Videos 7, 16, 22)** — simple trend rule with low drawdown claim (18%); easy to copy with Indian ETFs.
4. **Turn of the month (Videos 3, 7, 16, 22)** — 12 trades a year, only about 33% exposure; quick to test on Nifty.
5. **Connors R3 and Double 5 above 200 DMA (Video 18)** — exact rules with trend filter; compare side by side and keep only the best.
6. **Triple RSI pullback (Video 24)** — very high claimed win rate with fully defined conditions; use as a rare add-on and check the worst loss.
7. **QS exit: close above yesterday's high (Videos 2, 6, 7, 16, 18)** — one simple exit that can improve any mean-reversion entry.
8. **Bullish reversal day with RSI(5) below 35 (Video 4)** — the example is gold, with a fixed holding period of up to 24 days.
9. **Fabian 39-week model (Videos 7, 16)** — three-index confirmation reduces false signals; weekly check suits a person with a job.
10. **Rolling VWAP(200) + MACD with 2.5 ATR stop and 3:1 target (Video 20)** — full entry, stop and target for both sides, and tested walk-forward.

## CSV

```csv
packet,video_id,title,rule,type,market,timeframe,entry,stop,exit,conditions,data_needed,testable,claim,clarity
Packet_2026-12-10_06,6NWcKpupjJo,3 Momentum Strategies (Backtests & Trading Rules),100-day closing high/low trend rule,positional,"Indices, commodities, crypto",Daily,Buy at close when close is above the highest close of the previous 100 days,number not given (exit rule closes the trade),Sell at close when close is below the lowest close of the previous 100 days,Exclude today from the 100-day window,Daily closes,yes,None in notes,high
Packet_2026-12-10_06,6NWcKpupjJo,3 Momentum Strategies (Backtests & Trading Rules),25-day closing high burst,swing,Bitcoin and other volatile assets,Daily,Buy at close on a new 25-day closing high,number not given (exit rule closes the trade),Sell at the first close below the previous close,Volatile assets only,Daily closes,yes,None in notes,high
Packet_2026-12-10_06,6NWcKpupjJo,3 Momentum Strategies (Backtests & Trading Rules),"4-ETF monthly rotation, 3-month look-back",positional,"SPY, TLT, EFA, EEM",Monthly,At month end buy the ETF with the highest 3-month return,number not given,Switch at next month end if another ETF ranks first,Always invested in one ETF,Monthly total returns,yes,Momentum works best over 3–12 months (CLAIM),high
Packet_2026-12-10_06,7hrpH-b_2es,Backtesting the Williams Percent R trading strategy on the S&P 500,2-day Williams %R mean reversion,swing,S&P 500 / SPY (test on Nifty),Daily,Buy at close when Williams %R(2) is below −90,number not given (exit rule closes the trade),Sell at close when Williams %R(2) is above −30 OR close is above yesterday's high,Long only; no trend filter,Daily OHLC,yes,"11.5% a year, 580 trades, 22% time invested, 17% max drawdown, no costs (CLAIM)",high
Packet_2026-12-10_06,AX8g8iy1CJE,5 Seasonal Trading Strategies (Backtest & Rules),Santa Claus rally,swing,S&P 500,"Daily, yearly event","First Friday after 14 December (at close; [TEST VALUE], time not given)",number not given (exit rule closes the trade),Close of the 3rd trading day of January,None,"S&P 500 daily closes, US holiday calendar",yes,Average +1.34% since 1960 (CLAIM),high
Packet_2026-12-10_06,AX8g8iy1CJE,5 Seasonal Trading Strategies (Backtest & Rules),Russell 2000 rebalancing,swing,Russell 2000,"Daily, yearly event",First trading day after 23 June,number not given (exit rule closes the trade),First trading day of July,None,Russell 2000 daily closes,yes,Average +1.3% since 1987 (CLAIM),high
Packet_2026-12-10_06,AX8g8iy1CJE,5 Seasonal Trading Strategies (Backtest & Rules),Easter Wednesday–Thursday,swing,S&P 500,"Daily, yearly event",Close on Wednesday before Good Friday,number not given (exit rule closes the trade),Close on Thursday,About 24 hours,"S&P 500 daily closes, Easter dates",yes,Average +0.35% (CLAIM),high
Packet_2026-12-10_06,AX8g8iy1CJE,5 Seasonal Trading Strategies (Backtest & Rules),Thanksgiving Tuesday–Wednesday,swing,S&P 500,"Daily, yearly event",Tuesday before Thanksgiving (at close),number not given (exit rule closes the trade),Wednesday close,About 24 hours,"S&P 500 daily closes, holiday dates",yes,"22-year winning streak (CLAIM; meaning of ""streak"" unclear)",high
Packet_2026-12-10_06,AX8g8iy1CJE,5 Seasonal Trading Strategies (Backtest & Rules),Turn of the month (TOTM),swing,S&P 500 (test on Nifty),"Daily, monthly event",Close of the 5th-last trading day of the month,number not given (exit rule closes the trade),Close of the 3rd trading day of the new month,Cash on other days,"Daily closes, trading calendar",yes,Better than buy and hold with 33% time invested (CLAIM),high
Packet_2026-12-10_06,IF7-Ne2BV5k,Bullish Reversal Trading Strategy – (Backtest and Rules),Bullish reversal day + RSI(5) below 35,swing,"GLD (gold), S&P 500; test on MCX gold and Nifty",Daily,"Buy at close: low < yesterday's low, close > yesterday's close, RSI(5) < 35",number not given,After a fixed period; best up to 24 trading days,None,Daily OHLC,yes,Best result at about 24 days (CLAIM),high
Packet_2026-12-10_06,IF7-Ne2BV5k,Bullish Reversal Trading Strategy – (Backtest and Rules),Bearish reversal day + RSI(5) above 65,swing,Same markets,Daily,"Short at close: high > yesterday's high, close < yesterday's close, RSI(5) > 65",number not given,After a fixed number of days (number not given),Test separately; shorting indices is harder,Daily OHLC,yes,None in notes,medium
Packet_2026-12-10_06,JI1LkCam8Ho,Is RSI-2 Actually Profitable? I Backtested 500 Stocks to Find Out,"RSI(2) below 10 buy, above 90 sell on stocks",swing,S&P 500 stocks (test on Nifty 200),Daily,Buy when RSI(2) closes below 10,number not given,Sell when RSI(2) closes above 90,"No trend filter; [TEST VALUE] compare with ""above 200 DMA""",Daily closes with past index members,yes,"84% of stocks profitable, +31% average over 5 years (CLAIM)",high
Packet_2026-12-10_06,NBOGY39woyA,Averaging Down Trading Strategy (Backtest+Performance),RSI(5) below 35 mean reversion,swing,S&P 500 / SPY (market not stated in notes),Daily,Buy at close when RSI(5) < 35,number not given (exit rule closes the trade),Close above yesterday's high,None,Daily OHLC,yes,None in notes,high
Packet_2026-12-10_06,NBOGY39woyA,Averaging Down Trading Strategy (Backtest+Performance),Two-step averaging down on RSI(5),swing,S&P 500 / SPY (market not stated in notes),Daily,50% at close when RSI(5) < 50; remaining 50% when RSI(5) is at least 5 points lower and still < 50,number not given (exit rule closes the trade),Sell all when close is above yesterday's high,Maximum 2 entries,Daily OHLC,yes,None in notes,high
Packet_2026-12-10_06,NojfYk31_xI,7 Algo Trading Strategies (Backtests & Rules Included),SPY scale-in on RSI(5) drop,swing,SPY (test on Nifty ETF),Daily,"50% on first weakness signal ([TEST VALUE] RSI(5) < 35, from Video 6); add 50% if RSI(5) falls more than 5 points versus previous day",number not given (exit rule closes the trade),Close above yesterday's high,None,Daily OHLC,yes,Drawdown improves; see Video 16 (CLAIM),medium
Packet_2026-12-10_06,NojfYk31_xI,7 Algo Trading Strategies (Backtests & Rules Included),QS exit: close above yesterday's high,swing,S&P 500 mean-reversion trades,Daily,Any RSI-weakness entry,Not applicable,Sell at the first close above yesterday's high,Use in place of an RSI exit; compare both,Daily OHLC,yes,"Lower drawdown, smoother equity (CLAIM)",high
Packet_2026-12-10_06,NojfYk31_xI,7 Algo Trading Strategies (Backtests & Rules Included),First trading day of month,swing,SPY (test on Nifty),"Daily, monthly event",Close of last trading day of month,number not given (exit rule closes the trade),Close of first trading day of new month,None,Daily closes,yes,"Average +0.25% per trade (from Video 16, CLAIM)",high
Packet_2026-12-10_06,NojfYk31_xI,7 Algo Trading Strategies (Backtests & Rules Included),"Turn of the month, 8-day version",swing,S&P 500 (test on Nifty),"Daily, monthly event","Close of 6th-last trading day, so the last 5 days are held",number not given (exit rule closes the trade),Close of 3rd trading day of new month,Cash on other days,Daily closes,yes,All market returns come from these days (CLAIM),high
Packet_2026-12-10_06,NojfYk31_xI,7 Algo Trading Strategies (Backtests & Rules Included),200 DMA filter for pullback buying,swing,S&P 500 (test on Nifty),Daily,Buy short-term weakness only if close > 200 DMA ([TEST VALUE] RSI(5) < 35),number not given,number not given; [TEST VALUE] close above yesterday's high,Trend filter,"Daily OHLC, 200 DMA",yes,Lower risk; see Video 16 (CLAIM),medium
Packet_2026-12-10_06,NojfYk31_xI,7 Algo Trading Strategies (Backtests & Rules Included),Fabian 39-week timing model,positional,S&P 500 with Dow and Utilities as filters,Weekly,"Buy at weekly close when S&P 500, Dow and Utilities are all above their 39-week averages",number not given,Weekly close when at least 2 of 3 are below their 39-week averages,"Indian version: [TEST VALUE] Nifty 50, Nifty Bank, Nifty FMCG",Weekly closes,yes,None in notes,high
Packet_2026-12-10_06,NojfYk31_xI,7 Algo Trading Strategies (Backtests & Rules Included),Faber 3-month / 10-month average model,positional,"SPY, TLT, GLD (India: Nifty ETF, G-sec ETF, Gold ETF)",Monthly,Hold each asset at month end if 3-month average > 10-month average; equal weight,number not given,Cash when 3-month average ≤ 10-month average,Check once a month,Monthly closes,yes,"See Video 16: 18% max drawdown, about 13.1% a year (CLAIM)",high
Packet_2026-12-10_06,Q_1ZIqu-cB0,"I Backtested 1,000 Trading Strategies—Here’s What Actually Matters",Backtest acceptance: sample and cost check,other,All strategies,Any,Accept a strategy only with enough trades ([TEST VALUE] 100 or more) and after costs,Not applicable,Reject if the edge disappears with double slippage ([TEST VALUE]),"Include slippage, commission and fill quality","Trade list, cost model",yes,None,medium
Packet_2026-12-10_06,Q_1ZIqu-cB0,"I Backtested 1,000 Trading Strategies—Here’s What Actually Matters",Hedge value test,options,Any hedged strategy,Any,Run the backtest with and without the hedge,Not applicable,Drop the hedge if neither return nor maximum drawdown improves,"Include crash periods, otherwise the hedge always looks useless",Option or hedge price data,yes,None,medium
Packet_2026-12-10_06,TZtSgswAssQ,"Pre Market Report & Analysis 28 Aug: Expiry Day Outlook! Nifty Prediction, FII/DII,  & US Tariff","No-trade-zone breakout, Nifty up",intraday,Nifty 50,Intraday (candle size not given; [TEST VALUE] 15-min),"Price sustains above 24,838",Close back inside the zone,"24,900 / 24,970 / 25,033",28 August only,Nifty intraday OHLC,yes,None,high
Packet_2026-12-10_06,TZtSgswAssQ,"Pre Market Report & Analysis 28 Aug: Expiry Day Outlook! Nifty Prediction, FII/DII,  & US Tariff","Fake breakout short, Nifty",intraday,Nifty 50,Intraday,"Price breaks above 24,838, then closes back inside the zone",Above the high of the fake breakout,"24,770 then 24,700",28 August only,Nifty intraday OHLC,yes,None,high
Packet_2026-12-10_06,TZtSgswAssQ,"Pre Market Report & Analysis 28 Aug: Expiry Day Outlook! Nifty Prediction, FII/DII,  & US Tariff","No-trade-zone breakdown, Nifty",intraday,Nifty 50,Intraday,"Close below 24,690","Above 24,690","24,630 / 24,535 / 24,470","28 August only. First target heard as 24,630 but support listed as 24,635",Nifty intraday OHLC,yes,None,high
Packet_2026-12-10_06,TZtSgswAssQ,"Pre Market Report & Analysis 28 Aug: Expiry Day Outlook! Nifty Prediction, FII/DII,  & US Tariff","No-trade-zone breakout, Bank Nifty up",intraday,Bank Nifty,Intraday,"Price sustains above 54,720","Back inside below 54,720","54,900 / 55,100 / 55,260",28 August only,Bank Nifty intraday OHLC,yes,None,high
Packet_2026-12-10_06,TZtSgswAssQ,"Pre Market Report & Analysis 28 Aug: Expiry Day Outlook! Nifty Prediction, FII/DII,  & US Tariff","No-trade-zone breakdown, Bank Nifty",intraday,Bank Nifty,Intraday,"Close below 54,395","Above 54,395","54,270 / 53,900 / 53,880",28 August only. Last two targets are only 20 points apart; one may be wrong,Bank Nifty intraday OHLC,yes,None,high
Packet_2026-12-10_06,UURZzdzdxTQ,3 Index Trading Strategies (Backtest and Rules),Commodity/equity ratio rotation,positional,S&P GSCI and S&P 500 (India: gold/silver ETF vs Nifty ETF),Daily,Hold commodities when GSCI ÷ S&P 500 is above its 21-day average; hold equities when below,number not given,Switch on the opposite cross,"Short average gives many switches; also test 50, 100 and 200 days",Daily closes of both indices,yes,None in notes,high
Packet_2026-12-10_06,UURZzdzdxTQ,3 Index Trading Strategies (Backtest and Rules),Growth/value ratio rotation,positional,IUSG and IUSV (India: Nifty 500 Value 50 vs a growth or quality index),Daily/weekly,Hold the ETF whose ratio is above its moving average (lengths not given; [TEST VALUE] 50/200 days),number not given,Switch on the opposite cross,None,Daily closes,partly,None in notes,medium
Packet_2026-12-10_06,VTpvZML1fec,This Swing Trading Strategy has 93% Win Rate,RSI 70 to 80 momentum ride,swing,"Not stated; [TEST VALUE] Nifty, Bank Nifty, gold",4-hour,Buy when an RSI (length not given; [TEST VALUE] 14) candle closes above 70,number not given; [TEST VALUE] RSI closes below 60,RSI closes above 80,None,4-hour OHLC,partly,"92.86% win rate, 5,200 points (CLAIM)",medium
Packet_2026-12-10_06,WjaPSFGesQg,This ETF Momentum Strategy Feels Like Cheating (+39% CAGR Backtest),Sector ETF momentum with Nifty 200 DMA filter,positional,10 liquid NSE ETFs (list not given),Monthly,"First trading day of month: buy top 2 by score (0.5×3M + 0.3×6M + 0.2×12M), 50% each; or top 3 at 33.3% each",Nifty below 200 DMA on the check day: 100% cash or Liquid BeES,Sell when an ETF leaves the top 2 (or 3) at the next monthly check,Nifty 50 above its 200 DMA,"Adjusted ETF prices, iNAV, Nifty closes",yes,39% CAGR vs 7.5% Nifty BeES; max drawdown 29%; win rate 52% (CLAIM),high
Packet_2026-12-10_06,YGPvvX56agk,FII vs DII vs Retail Holding: Who Owns Indian Stock Market in 2025? Complete analysis...,DII absorption of FII selling,positional,"Nifty 50, Nifty Midcap/Smallcap",Monthly,"Stay long or buy when FIIs are net sellers but DII buying is larger in the same month and SIP inflow is above ₹25,000 crore",number not given,"When DII buying no longer covers FII selling, or SIP inflow falls ([TEST VALUE] 2 months in a row)","Compare DII ÷ FII ratio, not rupee amounts","Monthly FII/DII cash data, AMFI SIP data, index closes",yes,DIIs fully absorb FII selling (CLAIM),medium
Packet_2026-12-10_06,ZVMTeDBmSrI,I Re-Created A Quant Trading Strategy With Claude Code (Insanely Cool),3-state regime filter (20-day ±5%),other,Any index or asset,Daily,"Label the day bull if 20-day return ≥ +5%, bear if ≤ −5%, otherwise sideways",Not applicable,State changes,Use as a filter for other strategies; ±5% suits some assets and not others,Daily closes,yes,None,high
Packet_2026-12-10_06,ZVMTeDBmSrI,I Re-Created A Quant Trading Strategy With Claude Code (Insanely Cool),Markov probability long/short signal,positional,Any index or asset,Daily,Long if P(bull tomorrow) − P(bear tomorrow) > 0; short if < 0; size by the difference,number not given,When the sign changes (or the difference shrinks),Rebuild the table daily with past data only,Daily closes,yes,None in notes,medium
Packet_2026-12-10_06,_XVib3RF9sU,4 Overnight Trading Strategies: Rules & Backtest,"3 lower closes, overnight",swing,"Not stated, probably SPY (test on Nifty)","Daily, overnight",Buy at close on the third lower close in a row,number not given,Next day open,None,Daily open and close,yes,None in notes,high
Packet_2026-12-10_06,_XVib3RF9sU,4 Overnight Trading Strategies: Rules & Backtest,"3 lower closes, until next close",swing,Same,"Daily, 1 day",Same entry,number not given,Next day close,None,Daily open and close,yes,Nearly double the overnight gain (CLAIM),high
Packet_2026-12-10_06,_XVib3RF9sU,4 Overnight Trading Strategies: Rules & Backtest,"RSI(2) below 10, overnight",swing,Same,"Daily, overnight",Buy at close when RSI(2) < 10,number not given,Next day open,None,Daily open and close,yes,None in notes,high
Packet_2026-12-10_06,_XVib3RF9sU,4 Overnight Trading Strategies: Rules & Backtest,"RSI(2) below 10, until next close",swing,Same,"Daily, 1 day",Same entry,number not given,Next day close,None,Daily open and close,yes,More than double the overnight gain (CLAIM),high
Packet_2026-12-10_06,a-D-qbFkOeQ,7 Systematic Algo Trading Strategies (Backtests And Rules),SPY scale-in on RSI(5) drop (same as Video 7),swing,SPY,Daily,50% on weakness; 50% more if RSI(5) drops more than 5 points versus previous day (33 to 26),number not given (exit rule closes the trade),Close above yesterday's high,"First ""weakness"" signal not defined; [TEST VALUE] RSI(5) < 35",Daily OHLC,yes,Drawdown 23% to 17% (CLAIM),medium
Packet_2026-12-10_06,a-D-qbFkOeQ,7 Systematic Algo Trading Strategies (Backtests And Rules),QS exit (same as Video 7),swing,S&P 500 mean-reversion trades,Daily,Any RSI-weakness entry,Not applicable,Close above yesterday's high,None,Daily OHLC,yes,Smaller drawdowns (CLAIM),high
Packet_2026-12-10_06,a-D-qbFkOeQ,7 Systematic Algo Trading Strategies (Backtests And Rules),First trading day of month (same as Video 7),swing,SPY / index,"Daily, monthly event",Close of last trading day of month,number not given (exit rule closes the trade),Close of first trading day of new month,None,Daily closes,yes,Average +0.25% per trade (CLAIM),high
Packet_2026-12-10_06,a-D-qbFkOeQ,7 Systematic Algo Trading Strategies (Backtests And Rules),Turn of the month (same as Videos 3 and 7),swing,SPY / index,"Daily, monthly event","Close of 5th-last trading day (to hold 8 full days, entry must be the close of the 6th-last day)",number not given (exit rule closes the trade),Close of 3rd trading day of new month,Cash on other days,Daily closes,yes,None,high
Packet_2026-12-10_06,a-D-qbFkOeQ,7 Systematic Algo Trading Strategies (Backtests And Rules),200 DMA pullback filter (same as Video 7),swing,SPY,Daily,Short-term weakness with close > 200 DMA,number not given,Close on short-term strength; [TEST VALUE] close above yesterday's high,Trend filter,Daily OHLC,yes,Invested less than 30% of the time (CLAIM),medium
Packet_2026-12-10_06,a-D-qbFkOeQ,7 Systematic Algo Trading Strategies (Backtests And Rules),Fabian 39-week model (same as Video 7),positional,S&P 500,Weekly,"All three (S&P 500, Dow, Utilities) above 39-week average",number not given,2 or more below 39-week average,None,Weekly closes,yes,None,high
Packet_2026-12-10_06,a-D-qbFkOeQ,7 Systematic Algo Trading Strategies (Backtests And Rules),Faber 3/10-month model (same as Video 7),positional,"SPY, TLT, GLD",Monthly,3-month average > 10-month average; equal weight in qualifying assets,number not given,3-month average below 10-month average,None,Monthly closes,yes,"18% max drawdown, about 13.1% a year (CLAIM)",high
Packet_2026-12-10_06,a-D-qbFkOeQ,7 Systematic Algo Trading Strategies (Backtests And Rules),QQQ mean reversion (rules hidden),swing,QQQ,Daily,"2 conditions, not disclosed",number not given,"1 condition, not disclosed",None,Cannot be tested without the rules,no,"13% time invested, about 12.5% a year (CLAIM)",low
Packet_2026-12-10_06,gX8FjjKR7ec,I Backtested 6 Larry Connors Strategies (Results Revealed),Connors Double 5,swing,S&P 500 / SPY (test on Nifty),Daily,Close > 200 DMA and close is the lowest of 5 days,number not given (exit rule closes the trade),Close is the highest of 5 days,Long only,Daily OHLC,yes,None in notes,high
Packet_2026-12-10_06,gX8FjjKR7ec,I Backtested 6 Larry Connors Strategies (Results Revealed),Connors multiple days down,swing,Same,Daily,"Close > 200 DMA, close < 5 DMA, down at least 4 of last 5 days",number not given (exit rule closes the trade),Close above yesterday's high,Long only,Daily OHLC,yes,None in notes,high
Packet_2026-12-10_06,gX8FjjKR7ec,I Backtested 6 Larry Connors Strategies (Results Revealed),Connors Percent B,swing,Same,Daily,"Close > 200 DMA and %B (5, 2) < 0.2 for the 3rd day in a row",number not given (exit rule closes the trade),Close above yesterday's high,Long only,Daily OHLC,yes,None in notes,high
Packet_2026-12-10_06,gX8FjjKR7ec,I Backtested 6 Larry Connors Strategies (Results Revealed),Connors R3,swing,Same,Daily,"Close > 200 DMA, RSI(2) down 3 days in a row, RSI(2) < 20 today",number not given (exit rule closes the trade),RSI(2) above 70,Long only,Daily closes,yes,None in notes,high
Packet_2026-12-10_06,gX8FjjKR7ec,I Backtested 6 Larry Connors Strategies (Results Revealed),Connors RSI 30/50,swing,Same,Daily,Close > 200 DMA and RSI(5) < 30,number not given (exit rule closes the trade),RSI(5) above 50,Long only,Daily closes,yes,None in notes,high
Packet_2026-12-10_06,gX8FjjKR7ec,I Backtested 6 Larry Connors Strategies (Results Revealed),Connors 3-day high-low,swing,Same,Daily,Close > 200 DMA; high and low both below the previous day's for the 3rd day in a row,number not given (exit rule closes the trade),number not given; [TEST VALUE] close above yesterday's high or above 5 DMA,Long only,Daily OHLC,yes,None in notes,medium
Packet_2026-12-10_06,j1qjX0Zxpd0,3 Profitable Trading Strategies (Backtest & Rules),Golden Cross 50/200,positional,S&P 500 (test on Nifty),Daily,Buy when 50-day average crosses above 200-day average,number not given,Sell when 50-day average crosses below 200-day average,Test SMA and EMA,Daily closes,yes,EMA performs better than SMA; smaller drawdowns (CLAIM),high
Packet_2026-12-10_06,j1qjX0Zxpd0,3 Profitable Trading Strategies (Backtest & Rules),"Dual mode: trend in bull, mean reversion in bear",swing,"SPY, QQQ (test on Nifty)",Daily,"If 50 DMA > 200 DMA hold the index. If 200 DMA > 50 DMA, trade short-term dips only ([TEST VALUE] Williams %R(2) < −90, from Video 2)",number not given,Dip trades: close above yesterday's high ([TEST VALUE]); trend holding: golden-cross exit,Rubber Band formula missing,Daily OHLC,partly,None in notes,medium
Packet_2026-12-10_06,kh36Nv59H4Y,Master VWAP & MACD Strategy – 191% Profit Backtest!,Rolling VWAP(200) + MACD long,swing,"Not stated, probably crypto ([TEST VALUE] also Nifty futures, gold)",1-hour,"Next candle open after close > 200-bar rolling VWAP and MACD crosses above signal ([TEST VALUE] 12, 26, 9)",2.5 × ATR ([TEST VALUE] 14) below signal candle low,3 × risk,None,1-hour OHLCV with real volume,yes,191% profit; 12 months walk-forward (CLAIM),high
Packet_2026-12-10_06,kh36Nv59H4Y,Master VWAP & MACD Strategy – 191% Profit Backtest!,Rolling VWAP(200) + MACD short,swing,Same,1-hour,Next candle open after close < 200-bar rolling VWAP and MACD crosses below signal,2.5 × ATR above signal candle high,3 × risk,None,1-hour OHLCV with real volume,yes,Included in the same claim,high
Packet_2026-12-10_06,r-0gpBTHAKo,I Backtested an ATR Strategy on Bitcoin — Here’s What Happened,Large-candle ATR breakout,intraday,BTCUSD (test on gold and Nifty futures),1-hour,"Close of a candle whose high−low ≥ 1.5 × ATR(14): buy if close > open, sell if close < open",1 × ATR(14),2 × ATR(14),Use ATR of the previous candle so the big candle does not raise its own limit (my suggestion),1-hour OHLC,yes,Result not given,high
Packet_2026-12-10_06,rlSkRMmycWo,8 Quant Trading Strategies (Backtests & Rules Included),Russell rebalancing (same as Video 3),swing,Russell 2000,"Daily, yearly event",First trading day after 23 June,number not given (exit rule closes the trade),First trading day of July,None,Russell 2000 daily closes,yes,"+1.3% average (from Video 3, CLAIM)",high
Packet_2026-12-10_06,rlSkRMmycWo,8 Quant Trading Strategies (Backtests & Rules Included),Faber 3/10-month model (same as Video 7),positional,"SPY, GLD, TLT",Monthly,3-month average > 10-month average at month end; divide capital equally,number not given,3-month average < 10-month average at month end,None,Monthly closes,yes,See Video 16,high
Packet_2026-12-10_06,rlSkRMmycWo,8 Quant Trading Strategies (Backtests & Rules Included),Weekly RSI extreme on consumer staples,swing,XLP (test on Nifty FMCG),Weekly,Buy at weekly close when RSI < 15 (length not given; [TEST VALUE] 2),number not given,Sell at weekly close when RSI > 20,Defensive sector only,Weekly closes,yes,None in notes,medium
Packet_2026-12-10_06,rlSkRMmycWo,8 Quant Trading Strategies (Backtests & Rules Included),Turn of the month (corrected; same as Video 3),swing,Stock index,"Daily, monthly event","Close of the 5th-LAST trading day (note said 5th trading day, which is wrong)",number not given (exit rule closes the trade),Close of 3rd trading day of new month,Cash on other days,Daily closes,yes,None in notes,medium
Packet_2026-12-10_06,tS98oOgyRLQ,🚨 FII की बड़ी बिकवाली! अब क्या होगा? | Nifty BankNifty Sensex Analysis 09 Dec | US Fed,Nifty demand-zone long,swing,Nifty 50,Daily/intraday,"Price stabilises at 25,700 or 25,518 ([TEST VALUE] 15-min close back above the level)",Clear break below the zone,"26,164 resistance",9 December 2026 week,Nifty OHLC,yes,None,medium
Packet_2026-12-10_06,tS98oOgyRLQ,🚨 FII की बड़ी बिकवाली! अब क्या होगा? | Nifty BankNifty Sensex Analysis 09 Dec | US Fed,Bank Nifty demand-zone long,swing,Bank Nifty,Daily/intraday,"Near 63,205–63,350 or 62,532",Close below the level used,"66,149 resistance",Same,Bank Nifty OHLC,yes,None,medium
Packet_2026-12-10_06,tS98oOgyRLQ,🚨 FII की बड़ी बिकवाली! अब क्या होगा? | Nifty BankNifty Sensex Analysis 09 Dec | US Fed,Sensex support long,swing,Sensex,Daily/intraday,"Near 83,728 or 83,331",Below the support used,"85,277–85,466",Same,Sensex OHLC,yes,None,medium
Packet_2026-12-10_06,tS98oOgyRLQ,🚨 FII की बड़ी बिकवाली! अब क्या होगा? | Nifty BankNifty Sensex Analysis 09 Dec | US Fed,WTI below $80 short,swing,WTI crude / MCX crude,Daily,"Daily close below $80 (""sustains"" not defined)",Back above $80,$75,None,WTI daily OHLC,yes,None,high
Packet_2026-12-10_06,tS98oOgyRLQ,🚨 FII की बड़ी बिकवाली! अब क्या होगा? | Nifty BankNifty Sensex Analysis 09 Dec | US Fed,Heavy FII selling fully absorbed by DIIs,positional,Nifty 50,Daily,"After a day of FII selling above ₹10,000 crore with larger DII buying, measure the next 1, 5 and 10 days (test framework is mine)",number not given,number not given,"FII −10,230 and DII +14,879 crore on 8 December","Daily FII/DII cash data, Nifty closes",yes,None,medium
Packet_2026-12-10_06,xEVEubP4iY4,90.36% Win Rate RSI Strategy: Proven & Backtested,Triple RSI pullback,swing,"SPY (test on Nifty, Bank Nifty)",Daily,"At close: close > 200 DMA, RSI(5) < 30, RSI(5) lower for 3 days in a row, RSI(5) three days ago < 60",number not given (exit rule closes the trade),RSI(5) closes above 50 (about 5 days),Long only; also test next-day open entry,Daily closes,yes,"90.36% wins, 83 trades since 1993, about +1.4% per trade (CLAIM)",high
Packet_2026-12-10_06,yOvQBxyqX2E,SECTOR ROTATION Trading Strategy (Backtest And Rules),"4-ETF monthly rotation, 1-month look-back",positional,"SPY, TLT, EFA, EEM (India: Nifty, Nifty Next 50, Gold, G-sec and Nasdaq ETFs)",Monthly,"At month end buy the ETF with the highest 1-month return, 100%",number not given,Switch at next month end if another ETF ranks first,Always invested; no cash filter,Monthly total returns,yes,None in notes,high
```

ALL VIDEOS DONE: 25
