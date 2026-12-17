# Packet_2026-12-12_07 - Answer (53 videos)

**How to read:** "number not given" = the source gave no number. Text in **[test setting: ...]** is my own suggestion so the rule can be backtested; it is NOT from the video. "Probably added by the summariser" = the number is in the AI notes' rule but not in its key points. Claims are unverified. Prices and dates are as stated in the notes. This is research material, not trading advice.


### Video 1: 125: Are your trading strategies sick or healthy? [AUDIO ONLY] | Better System Trader | 2X2rFwCEhww
**Useful: YES**

**A. Key points**

1. Fixed-rule systems drift in and out of sync with the market. Compare short rolling metrics with the long-term backtest expectation.
2. Rolling window: last 10, 15, 20 or 30 trades. Track win rate, open drawdown, closed drawdown and drift in average holding period.
3. High-win-rate systems (about 75% expected, e.g. mean reversion): if fewer than 4-5 of the last 10 trades win, pause live entries, keep paper-trading, and resume when the rolling win rate recovers.
4. Early cut-off: stop new entries at about 70% of the maximum historical drawdown instead of waiting for 100%.
5. Do not use these pauses on low-frequency trend following: its best returns often come right after deep drawdowns.

**B. Rules**

**Rule 1.1: Pause a high-win-rate system when the rolling 10-trade win rate collapses**
- Type: other
- Market: Any mean-reversion system
- Timeframe: Per trade, rolling 10 trades
- Entry: Resume live entries when the paper-traded rolling win rate is back above threshold (notes say 50-60%)
- Stop: Pause new entries when wins in last 10 are below 5 (stricter version: below 4)
- Exit: Open positions exit by normal system rules
- Conditions: System expected win rate about 75%; also test windows of 15, 20, 30
- Data needed: Full trade list incl. paper trades
- Testable: yes
- Claim: Pausing avoids out-of-sync losses
- Clarity: high

**Rule 1.2: Stop new entries at 70% of max historical drawdown**
- Type: other
- Market: Any high-frequency or mean-reversion system
- Timeframe: Daily equity curve
- Entry: Resume when drawdown recovers to less than 70% of historical max DD (track on paper equity)
- Stop: Equity drawdown reaches 70% of backtested max DD
- Exit: Open trades exit by normal rules
- Conditions: Not for low-frequency trend systems
- Data needed: Equity curve, backtest max DD
- Testable: yes
- Claim: Contains capital bleed before full max DD
- Clarity: high

**Rule 1.3: Do not apply performance pauses to low-frequency trend following**
- Type: other
- Market: Trend-following systems
- Timeframe: Any
- Entry: Take every system signal without pause
- Stop: number not given
- Exit: System rules
- Conditions: Low trade count trend system
- Data needed: Trend system trade list, with and without pause
- Testable: yes
- Claim: Largest gains come at the turn out of deep drawdowns
- Clarity: medium


**C. Forecasts to track**

- None

**D. Comment**

Useful because it gives exact switch-off numbers. Weakness: at a true 75% win rate, 5 or fewer wins in 10 still happens about 7.8% of the time by pure chance (4 or fewer: about 2.0%), so false pauses are common. The notes marked rule 3 untestable, but it can be tested with/without the pause.

### Video 2: Academia Insights – Real Estate, Hedging & Risk Anomaly - Quantpedia Explains (Trading Strategies) | Quantpedia | 3viQKqa6Xrk
**Useful: PARTLY**

**A. Key points**

1. Over a 500-year study, real-estate total return comes mainly from rental yield; capital appreciation at best matches inflation.
2. Dynamic currency hedging (carry + momentum/trend + value) beats a static hedge.
3. Low-risk anomaly: mutual funds cannot use leverage, so they buy high-beta stocks with inflows, which pushes prices up and leads to underperformance over 3-5 years.

**B. Rules**

**Rule 2.1: Select real estate on rental yield, not on expected price appreciation**
- Type: investing
- Market: Real estate / REITs
- Timeframe: Multi-year
- Entry: Buy highest rental-yield assets [test setting: top 20-30% by net rental yield]
- Stop: number not given
- Exit: Yield compresses significantly or fundamentals worsen; number not given
- Conditions: Compare net yield after costs
- Data needed: Rental yield and price history, CPI
- Testable: partly
- Claim: Over 500 years returns come mostly from rent; price growth at best equals inflation
- Clarity: low

**Rule 2.2: Dynamic currency hedge using carry + trend + value**
- Type: macro
- Market: International portfolios / FX
- Timeframe: [test setting: Monthly rebalance]
- Entry: Hedge foreign exposure when carry favours it (high-rate home currency, e.g. NZD, AUD) and trend agrees; stay unhedged with a low-rate home currency (e.g. JPY)
- Stop: number not given
- Exit: Change the hedge when carry or trend signal reverses
- Conditions: [test setting: Equal one-third weight for carry, 12-month momentum, PPP value]
- Data needed: Short rates, FX spot/forward, PPP
- Testable: yes
- Claim: Better than static hedging
- Clarity: medium

**Rule 2.3: Avoid crowded high-beta mega-caps with heavy fund inflows**
- Type: investing
- Market: Equities
- Timeframe: 3-5 years
- Entry: Do not buy / underweight [test setting: top-quintile beta and top-quintile fund-ownership increase]
- Stop: number not given
- Exit: Review at 3-5 year horizon
- Conditions: High beta plus large mutual-fund inflow
- Data needed: Beta, quarterly mutual-fund holdings
- Testable: yes
- Claim: Such stocks underperform over 3-5 years
- Clarity: medium


**C. Forecasts to track**

- None

**D. Comment**

The India angle is good: monthly AMFI/fund holdings plus beta could test rule 3 on NSE 500. Weakness: no thresholds were given, and the 500-year property data says nothing about Indian residential yields or costs.

### Video 3: Linda Raschke - Mean Reversion, Trend Trading, and Breakouts | Linda Raschke | 6w_omeCRtL0
**Useful: YES**

**A. Key points**

1. Three-bar triangle: third bar is inside the high-low of the previous two bars; range expansion out of it tends to continue.
2. Do not fade or mean-revert right after a large standard-deviation move; wait for balance or a test.
3. "Cave fill" (transcript may be wrong): price moves fast through a low-volume area after a support/resistance break and often comes back later to retest it.
4. In a strong trend above the 20 EMA, buy pullbacks lasting up to about 3 bars (Taylor buy day / Pinball).
5. A new momentum extreme on a 2-period rate of change is an early warning of a trend shift.
6. Size by fixed dollar range or ATR; maximum 2% risk per trade; add units as the account grows.

**B. Rules**

**Rule 3.1: 3-bar balance breakout**
- Type: swing
- Market: Futures, indices, liquid stocks
- Timeframe: Daily (any bar timeframe)
- Entry: Buy stop above / sell stop below the 3-bar range when bar 3 high <= highest high and low >= lowest low of bars 1-2
- Stop: Other side of the 3-bar range or breakout-bar extreme
- Exit: Momentum divergence or touch of a moving average [test setting: 20 EMA]
- Conditions: Range expansion on the breakout bar [test setting: range > average of last 3 bars]
- Data needed: OHLC
- Testable: yes
- Claim: High probability of continuation
- Clarity: medium

**Rule 3.2: Pinball pullback buy in an uptrend**
- Type: swing
- Market: Futures, indices, stocks
- Timeframe: Daily
- Entry: After 1-3 down bars, bar closes near its low [test setting: lowest 25% of range] but above 20 EMA; go long next session [test setting: above prior day high]
- Stop: Below recent swing low or signal-bar low
- Exit: Previous swing high or weakening momentum
- Conditions: Price above a rising 20-period EMA
- Data needed: OHLC
- Testable: yes
- Claim: Trend resumes after short pullback
- Clarity: medium

**Rule 3.3: No mean-reversion trade straight after a large standard-deviation move**
- Type: swing
- Market: All
- Timeframe: Daily
- Entry: No entry until price consolidates [test setting: wait for 3 bars after a move > 2 SD]
- Stop: not applicable
- Exit: not applicable
- Conditions: Apply as a filter on any fade system
- Data needed: OHLC, 20-day SD
- Testable: yes
- Claim: Fading strong impulse moves fails
- Clarity: medium

**Rule 3.4: 2-period ROC new extreme as trend-shift warning**
- Type: swing
- Market: All
- Timeframe: Daily
- Entry: When ROC(2) makes a new extreme [test setting: highest/lowest of 60 days], look for the first pullback in the new direction
- Stop: number not given
- Exit: number not given
- Conditions: After an opposite trend
- Data needed: OHLC
- Testable: yes
- Claim: Signals a radical supply-demand shift
- Clarity: low

**Rule 3.5: ATR / dollar-range position sizing with 2% cap**
- Type: other
- Market: All
- Timeframe: Per trade
- Entry: Units = (account x risk up to 2%) / (stop distance x point value)
- Stop: Risk at most 2% of account
- Exit: By strategy
- Conditions: Constant unit per account tier; step up as account grows
- Data needed: ATR, contract value
- Testable: yes
- Claim: number not given
- Clarity: high


**C. Forecasts to track**

- None

**D. Comment**

The range-contraction breakout and "don't fade a big move" filter work together: one trades expansion, the other blocks early reversal. Weakness: "near the low" and "momentum weakens" had no numbers, so every test value in braces is mine. 2% per trade is high for a retail futures trader.

### Video 4: A QQQ Trading Strategy With a 3.94 Profit Factor | Quantified Strategies | 8QmuOlOprO8
**Useful: YES**

**A. Key points**

1. QQQ swing system using RSI(3), 100-day EMA slope and a 10-day rolling VWAP.
2. Buy next open when RSI(3) < 22, EMA(100) is above its value 5 trading days ago, and close is at least 1% below the 10-day rolling VWAP.
3. Exit when RSI rises above 55. No stop given.
4. Claimed results 1999 to Sept 2026: 215 trades, profit factor 3.94, win rate 78.6%, max drawdown about $10,943 (about 10.9%).

**B. Rules**

**Rule 4.1: RSI(3) + rising EMA100 + 1% below 10-day VWAP dip buy**
- Type: swing
- Market: QQQ (try Nifty 50 / Nifty Next 50 ETF)
- Timeframe: Daily
- Entry: Next open when RSI(3) < 22 AND EMA100 today > EMA100 five days ago AND close <= 0.99 x 10-day rolling VWAP
- Stop: number not given (no stop in source)
- Exit: RSI(3) > 55 [test setting: sell at next open]
- Conditions: Long only; all 3 conditions on the same close
- Data needed: Daily OHLCV
- Testable: yes
- Claim: 215 trades, PF 3.94, win rate 78.6%, max DD about 10.9% (1999-Sept 2026)
- Clarity: high


**C. Forecasts to track**

- None

**D. Comment**

Fully coded rule, easy to test on Nifty. Weakness: three tuned thresholds (22, 1%, 55) on only about 8 trades a year suggests curve-fitting; test nearby values such as 15-30, 0.5-1.5% and 50-70. Index volume is unreliable for Nifty spot, so use NIFTYBEES or futures volume for VWAP.

### Video 5: This Simple Triple RSI Strategy Won 88.9% of Its Trades | Quantified Strategies | 8gVGhaeDtwA
**Useful: YES**

**A. Key points**

1. SPY dip-buy: RSI(5) < 30, RSI falling 3 sessions in a row, earlier RSI reading below 60, price above 200-day MA.
2. Buy at that close; exit when RSI crosses above 50.
3. Claimed Feb 1993 to Sept 2026: 90 trades, 88.9% win rate, 1.25% average trade, profit factor 5.53, holding just under 5 trading days.

**B. Rules**

**Rule 5.1: Triple RSI dip buy**
- Type: swing
- Market: SPY (try Nifty 50)
- Timeframe: Daily
- Entry: Buy at close when RSI(5) < 30, RSI(5) has fallen 3 days in a row, previous RSI reading < 60, close > 200-day SMA
- Stop: number not given (no stop in source)
- Exit: RSI(5) crosses above 50
- Conditions: "Previous RSI" is unclear: test both yesterday and 3 days ago
- Data needed: Daily OHLC
- Testable: yes
- Claim: 90 trades, 88.9% wins, avg +1.25%, PF 5.53, avg hold just under 5 days (Feb 1993-Sept 2026)
- Clarity: medium


**C. Forecasts to track**

- None

**D. Comment**

High win rate but very few trades: 90 in about 33.5 years is under 3 a year, and 90 x 1.25% compounds to only about 3.4% a year. Use as one signal in a basket, not alone. The "previous RSI < 60" filter probably means RSI three days ago, since yesterday's value would almost always be below 60 anyway.

### Video 6: Trend Following 101 | Systematic Investor 195 | feat. Richard Brennan | Top Traders Unplugged | 9_8VMOB-gzI
**Useful: PARTLY**

**A. Key points**

1. Set initial and trailing stops from data tested on many histories, not by discretion.
2. ATR initial stop + ATR trailing stop tested on about 30 alternate possible market histories, with "loose pants" (wide) stops so trades have room.
3. Avoid picking the best CAGR/lowest DD run; test on 30-40 years of data the model has not seen.
4. TTU Trend Following Index entry needs: geographic diversification, fully systematic, at least 15 years unbroken record; equally weighted and rebalanced. SG Trend and B Top 50 take only large-AUM funds.

**B. Rules**

**Rule 6.1: Choose loose ATR stops by testing on about 30 synthetic histories**
- Type: positional
- Market: Futures / trend following
- Timeframe: Daily
- Entry: System trend signal [test setting: 100-day breakout]
- Stop: Initial stop = k x ATR, wide; k not given [test setting: test k = 3 to 8]
- Exit: ATR trailing stop, loose; multiple not given
- Conditions: Pick the k that is stable over about 30 alternate histories, not the best single result
- Data needed: 30-40 years OHLC, bootstrap/synthetic generator
- Testable: yes
- Claim: Loose stops avoid early stop-outs
- Clarity: medium

**Rule 6.2: Validate a trend model on 30-40 years of unseen data**
- Type: other
- Market: Trend models
- Timeframe: Daily
- Entry: Accept a model only if it holds on 30-40 years out-of-sample
- Stop: not applicable
- Exit: not applicable
- Conditions: Data must not have been used in design
- Data needed: Long price histories
- Testable: yes
- Claim: Shows true robustness and volatility
- Clarity: high


**C. Forecasts to track**

- None

**D. Comment**

New idea: choose the stop by stability across 30 alternate histories. Weakness: no ATR multiple is given, and Indian futures do not have 30-40 years of data, so you would need synthetic or global data.

### Video 7: Buying Low, Selling High | Mark Whitmore | Top Traders Unplugged | LzbJJx2y98Y
**Useful: PARTLY**

**A. Key points**

1. Choose currencies by how far they are from fair value; trade extreme outliers as a contrarian.
2. Use charts only as a contrary indicator at extremes, not for short-term timing.
3. Hold many currencies (22 in his case); build positions in stages.
4. Reassess fair value against market every 2 weeks and rebalance: trim winners, add to temporarily weak but cheap ones.

**B. Rules**

**Rule 7.1: Staggered contrarian buying of deeply undervalued currencies**
- Type: macro
- Market: FX basket (about 22 currencies)
- Timeframe: Review every 2 weeks; multi-year hold
- Entry: Scale in when a currency is at an extreme discount to fair value [test setting: below PPP/REER fair value by > 20%]
- Stop: No fixed stop; controlled by leverage limits and re-checking the macro case
- Exit: Trim as price returns towards fair value
- Conditions: Diversify across currencies; staged entries
- Data needed: REER/PPP, FX spot, rates
- Testable: partly
- Claim: number not given
- Clarity: low

**Rule 7.2: Two-weekly value rebalance**
- Type: macro
- Market: FX or any asset basket
- Timeframe: Every 2 weeks
- Entry: Move profit from assets that rose into cheap assets that fell
- Stop: number not given
- Exit: Rebalance date
- Conditions: Only within assets still below fair value
- Data needed: Prices, fair-value model
- Testable: yes
- Claim: Buy-low/sell-high rebalancing adds return
- Clarity: medium


**C. Forecasts to track**

- None

**D. Comment**

The fair-value model is proprietary, so the rule can only be copied with a PPP/REER proxy. Main risk: no stop in a value trade means a cheap currency can get much cheaper. Indian retail traders can legally trade only a few pairs on exchange.

### Video 8: In-Sample vs Out-Of-Sample Analysis of Trading Strategies - Quantpedia Explains (Trading Strategies) | Quantpedia | NW6Pgw4wOv4
**Useful: YES**

**A. Key points**

1. Out-of-sample Sharpe ratios fall by about 33% to 58% on average (about 43-44% across the database strategies analysed).
2. A portfolio of many strategies with near-zero correlation lowers volatility and softens single-strategy decay.
3. A factor-momentum or trend overlay moves risk budget to strategies doing well and away from weak ones.

**B. Rules**

**Rule 8.1: Cut every backtest Sharpe by about 44% before trusting it**
- Type: other
- Market: All strategies
- Timeframe: Any
- Entry: Accept a strategy only if Sharpe x 0.56 still meets your target
- Stop: not applicable
- Exit: not applicable
- Conditions: Worst case use x 0.42 (58% decay)
- Data needed: In-sample and out-of-sample Sharpe
- Testable: yes
- Claim: Average decay 33-58%, about 43-44% in their database
- Clarity: high

**Rule 8.2: Equal-weight many uncorrelated strategies + momentum overlay**
- Type: positional
- Market: Multi-strategy portfolio
- Timeframe: Monthly
- Entry: Start equal weight; overweight strategies with positive recent return [test setting: 12-month return > 0 and top half]
- Stop: number not given
- Exit: Cut budget when strategy out-of-sample return or Sharpe deteriorates [test setting: 12-month return < 0]
- Conditions: Pairwise correlation near zero
- Data needed: Daily returns of each strategy
- Testable: yes
- Claim: Lower volatility and less damage from decay
- Clarity: medium


**C. Forecasts to track**

- None

**D. Comment**

The 44% haircut is the most practical number in this packet: apply it to videos 4, 5, 11 and 16. Conflict to test: Video 1 says strategy switching hurts trend systems, so use the overlay with care there.

### Video 9: The fall of 5 famous stocks | What really happened? | Groww | PFTQhv6ymVM
**Useful: NO** - Company history and market-value talk only; no rule or testable idea.


### Video 10: Best ATR Strategy for Day trading Forex (ATR indicator Tutorial) | Data Trader | Qy_5SVuHmYI
**Useful: PARTLY**

**A. Key points**

1. ATR measures volatility, not direction. Default period 14.
2. ATR near its previous lows often comes before a large breakout (example: 23 pips on a 30-minute chart).
3. Use Heikin Ashi colour (several green or red candles) for direction.
4. Stop = multiple of ATR (0.5x, 1x or 2x). Trail with the Chandelier Stop.
5. Size inversely to ATR: if ATR is 3 times higher, use one-third the size.

**B. Rules**

**Rule 10.1: Low-ATR breakout with Heikin Ashi direction**
- Type: intraday
- Market: Forex (try Nifty/BankNifty futures)
- Timeframe: 30 minute
- Entry: When ATR(14) is at a relative low [test setting: lowest 10% of last 100 bars], go long on [test setting: 2] consecutive green HA candles, short on red
- Stop: 1x ATR (alternative 0.5x)
- Exit: Chandelier Stop trail or target; parameters not given [test setting: 22 bars, 3x ATR]
- Conditions: Example low ATR = 23 pips
- Data needed: Intraday OHLC
- Testable: yes
- Claim: Low volatility is followed by big breakout
- Clarity: medium

**Rule 10.2: ATR-based stop distance**
- Type: intraday
- Market: All
- Timeframe: Any
- Entry: Any signal
- Stop: 0.5x, 1x or 2x ATR(14) by risk tolerance
- Exit: Stop hit or strategy exit
- Conditions: Compare the three multiples
- Data needed: OHLC
- Testable: yes
- Claim: Better than fixed-point stops
- Clarity: high

**Rule 10.3: Inverse-volatility position size**
- Type: other
- Market: All
- Timeframe: Per trade
- Entry: Size = base size x (normal ATR / current ATR); ATR 3x higher means size one-third
- Stop: not applicable
- Exit: not applicable
- Conditions: Keeps rupee risk equal
- Data needed: ATR
- Testable: yes
- Claim: Equal risk per trade
- Clarity: high


**C. Forecasts to track**

- None

**D. Comment**

Standard material, but the low-ATR percentile filter is worth testing on Nifty 30-minute bars. Weakness: Heikin Ashi prices are averages, so backtest fills must use real prices. A 0.5x ATR stop on 30-minute bars will be hit by noise.

### Video 11: Choppiness Index Strategy (Backtest) | Quantified Strategies | ReKJj9HM7uc
**Useful: YES**

**A. Key points**

1. SPY system: choppiness index below 50 (trending market) and RSI(2) below 20.
2. Exit when close is above the previous close or after 5 trading days.
3. Claim: 0.64% average trade, 8% a year, 52% risk-adjusted return, 23% max drawdown.

**B. Rules**

**Rule 11.1: Choppiness < 50 + RSI(2) < 20 dip buy**
- Type: swing
- Market: SPY (try Nifty 50)
- Timeframe: Daily
- Entry: Buy when Choppiness Index < 50 and RSI(2) < 20 [test setting: enter at close; CI length 14]
- Stop: number not given
- Exit: Close > previous day close, or after 5 trading days
- Conditions: CI period not given
- Data needed: Daily OHLC
- Testable: yes
- Claim: Avg 0.64% per trade, 8% a year, risk-adjusted 52%, max DD 23%
- Clarity: medium


**C. Forecasts to track**

- None

**D. Comment**

New part is the choppiness filter. CI below 50 only shows trending, not direction, so it also allows buying in strong downtrends, which may explain the 23% drawdown; test adding a 200-day SMA filter. "52% risk-adjusted" likely means annual return divided by time invested, so do not read it as a real return.

### Video 12: Why Is Gold Dropping When Central Banks Are Buying? (2027 Forecast Breakdown) | ParkBrief | TRHFVA-abnM
**Useful: PARTLY**

**A. Key points**

1. Real rates set direction and speed; central-bank buying sets the floor.
2. Banks quote annual-average targets ($4,438 or $4,600), which hide quarterly drawdowns.
3. Scenario A (base): $4,100-$4,600 sideways; capped by high yields (2-year at 5-6%) and a strong dollar; floor from central banks (Q3 321 tons, buying at sub-$4,000 levels).
4. Scenario B (above $5,000): Middle East cools, crude falls, energy inflation falls, Fed stops tightening, plus a 5-10% bounce from the floor that triggers momentum models and short covering.
5. Scenario C (below $3,500): sudden 150-200 bps Fed hike, or an equity/tech crash with margin-call selling of gold.
6. Central banks: China 25 months in a row, Poland 40 tons in Q3; 63% of buying is OTC; about 60 tons a month projected.
7. AI demand: Q3 tech gold 85 tons. In an AI bust, margin calls cause gold selling.
8. Leveraged accounts can be wiped out by 30-40% interim drawdowns even if central banks keep buying.

**B. Rules**

**Rule 12.1: Buy gold only after a 5-10% bounce from the macro floor**
- Type: swing
- Market: Gold (XAUUSD, MCX Gold)
- Timeframe: Daily
- Entry: Close 5% to 10% above the recent major low [test setting: lowest close of 60 days]
- Stop: Slightly below the floor; number not given
- Exit: Next major resistance or momentum exhaustion; $5,000 only in Scenario B
- Conditions: Do not buy directly at the floor
- Data needed: Daily gold OHLC
- Testable: yes
- Claim: 5-10% bounce triggers momentum models and short covering
- Clarity: medium

**Rule 12.2: Do not hold leveraged gold longs as a hedge in a tech crash**
- Type: macro
- Market: Gold vs Nasdaq
- Timeframe: Daily
- Entry: Cut gold longs / delay dip buying when Nasdaq is down about 15% [test setting: from 3-month high]
- Stop: number not given
- Exit: Re-enter after margin-call selling ends [test setting: gold closes above its 20-day MA]
- Conditions: Broad crash, correlation rising towards 1
- Data needed: Gold, Nasdaq daily
- Testable: yes
- Claim: Gold is sold to meet margin calls
- Clarity: medium

**Rule 12.3: 150-200 bps surprise Fed tightening = gold downside**
- Type: macro
- Market: Gold
- Timeframe: Event
- Entry: Exit longs or short if unexpected hikes total 150-200 bps or more
- Stop: Hawkish reversal or pause signal
- Exit: Gold below $3,500
- Conditions: Stagflation backdrop
- Data needed: Fed decisions, rate futures
- Testable: partly
- Claim: Gold can flush below $3,500
- Clarity: medium

**Rule 12.4: Do not use central-bank buying as a stop-loss for leveraged gold**
- Type: futures
- Market: Gold futures/CFD
- Timeframe: Any
- Entry: Prefer unleveraged exposure; leverage must survive a 30-40% fall
- Stop: Own account risk limit
- Exit: number not given
- Conditions: Central banks have a 10-year horizon
- Data needed: Gold drawdown history
- Testable: partly
- Claim: 30-40% drawdowns wipe out leveraged accounts
- Clarity: medium


**C. Forecasts to track**

- 2027: base case gold $4,100-$4,600; bull above $5,000; bear below $3,500 (video date not given in notes).
- Central-bank buying about 60 tons a month (period not given).

**D. Comment**

Good scenario map with conditions. Important: videos 35 and 45 show spot gold at about $3,726-$3,763 after the 9 Dec Fed meeting, already below this "base case" range, and nearer the bear trigger. Rule 1's stop is 5-10% or more away, so position size must be small.

### Video 13: 043: How to create profitable breakout strategies - Tomas Nesnidal [AUDIO ONLY] | Better System Trader | X424q0Dv_0g
**Useful: YES**

**A. Key points**

1. A breakout system has 4 parts: point of initiation, distance, time filter, regular filter.
2. Initiation: yesterday's close, today's open, high/low of past 6-7 days, moving or adaptive average, pivot, or a higher-timeframe level.
3. Distance: ATR multiple, True Range (no period to tune), or difference of two MAs x a number.
4. Time filter: trade only hours with volume spikes, mainly for day trading.
5. Filter example: long breakout only after a down day (previous close < open).
6. Main timeframe 15, 30 or 60 minutes; filter timeframe 60, 120, 180 minutes or daily.
7. Exit: day trades a few minutes before the close or by stop; swing trades by fixed money, % or ATR target, or trailing stop.
8. Re-optimise every 6 to 12 months; spread across stock indexes, crude, natural gas, soybeans.

**B. Rules**

**Rule 13.1: Volatility breakout after a down day**
- Type: intraday
- Market: Index futures, crude, natural gas, soybeans (try Nifty, BankNifty, MCX crude)
- Timeframe: 15, 30 or 60 min; daily filter
- Entry: Buy stop at today's open + k x ATR (or x yesterday's True Range); k not given [test setting: 0.4-0.8]
- Stop: Basic stop; number not given [test setting: 1x distance]
- Exit: A few minutes before session close
- Conditions: Previous day close < open; trade only high-volume hours
- Data needed: Intraday OHLCV
- Testable: yes
- Claim: Filter raises average trade and lowers DD
- Clarity: medium

**Rule 13.2: 6-7 day high/low breakout swing version**
- Type: swing
- Market: Same
- Timeframe: 60 min with daily filter
- Entry: Buy stop above highest high of past 6-7 days plus distance
- Stop: number not given
- Exit: Fixed, % or ATR target, or trailing stop
- Conditions: Optional down-day filter
- Data needed: OHLC
- Testable: yes
- Claim: number not given
- Clarity: medium

**Rule 13.3: Re-optimise breakout systems every 6-12 months**
- Type: other
- Market: Automated systems
- Timeframe: 6-12 months
- Entry: not applicable
- Stop: not applicable
- Exit: not applicable
- Conditions: Walk-forward test of 6 vs 12 months
- Data needed: Parameter sets, price history
- Testable: yes
- Claim: Keeps system adapted
- Clarity: high


**C. Forecasts to track**

- None

**D. Comment**

Best design template in the packet; using True Range removes one parameter. The original notes left out the ATR multiple, so entry distance must be found by testing. Include slippage, because breakout entries fill at the worst moment.

### Video 14: TRUMP SIGNS THE ORDER! THIS WILL CHANGE SILVER FOREVER – EVERY SILVER HOLDER MUST WATCH!! | AG & AU Explained | XY9S96Uum1w
**Useful: NO** - General silver commentary with a sensational title; no level, entry, exit or testable claim.


### Video 15: FREE MONEY Dividend Arbitrage Strategy - The Stock Market Is HITTING NEW HIGHS | Trading Fraternity | Y17q4zYR-kA
**Useful: PARTLY**

**A. Key points**

1. Dividend capture: own the stock before the ex-date (example MPW, with averaging down) and use puts to protect against the ex-date drop.
2. Tesla example: buy the earnings dip at 183, hold to the 210-215 breakout zone, sell a 226-strike call expiring in 2 weeks. (Notes show the rupee sign, but these are US dollar prices.)

**B. Rules**

**Rule 15.1: Dividend capture with protective put**
- Type: options
- Market: US stocks (example MPW)
- Timeframe: Weeks
- Entry: Buy shares weeks before the ex-date; buy puts near cost basis
- Stop: Put strike limits the loss
- Exit: CORRECTED: hold through the close of the day before ex-date; sell on or after ex-date, never on the day before
- Conditions: Net result = dividend - price drop - put cost
- Data needed: Dividend dates, option prices
- Testable: yes
- Claim: "Free money" arbitrage
- Clarity: medium

**Rule 15.2: Covered call at breakout resistance after an earnings dip**
- Type: options
- Market: Tesla / liquid F&O stocks
- Timeframe: About 2-week option expiry
- Entry: Buy shares on earnings dip (example 183); sell OTM call (example 226) when price reaches 210-215
- Stop: number not given
- Exit: Option expiry or assignment
- Conditions: Strike about 5-8% above price when sold
- Data needed: Option chain history
- Testable: yes
- Claim: Earns price gain plus premium
- Clarity: medium


**C. Forecasts to track**

- None

**D. Comment**

ERROR in the notes: if you sell the day before the ex-date you do NOT receive the dividend. The title's "free money" is also wrong: price usually falls by about the dividend, and put prices already include it. The covered call is a normal income trade, not a breakout edge, since it caps the upside exactly at the breakout.

### Video 16: 3 Bollinger Band Trading Strategies (+Backtest) | Quantified Strategies | ZErni3FA24w
**Useful: YES**

**A. Key points**

1. Test 1: buy 2 SD below the 10-day average, exit above the average. Poor equity curve on S&P 500; not tradable.
2. Test 2: band squeeze gave mediocre results (e.g. PepsiCo) versus buy and hold; exact rule not given.
3. Test 3: buy break of upper band, exit below lower band. S&P 500 since 1960: 81 trades, 4% a year, 26% max DD, invested 56% of the time.
4. Test 4: 5-day MA with 1.5 SD; buy a close below lower band; sell when close > yesterday's high. Since 1993: 9% a year, 500 trades, 76% wins, 0.5% average over 5 days, invested 25% of the time.

**B. Rules**

**Rule 16.1: Optimised Bollinger mean reversion (5, 1.5)**
- Type: swing
- Market: S&P 500 (try Nifty 50)
- Timeframe: Daily
- Entry: Buy at close when close < SMA(5) - 1.5 x SD(5)
- Stop: number not given
- Exit: Close > yesterday's high
- Conditions: Long only
- Data needed: Daily OHLC
- Testable: yes
- Claim: 9% a year, 500 trades, 76% wins, avg 0.5%, about 5-day hold, 25% time invested (since 1993)
- Clarity: high

**Rule 16.2: Bollinger breakout trend following**
- Type: positional
- Market: S&P 500
- Timeframe: Daily
- Entry: Buy when close > upper band [test setting: SMA(10), 2 SD]
- Stop: number not given
- Exit: Close < lower band
- Conditions: Long only
- Data needed: Daily OHLC
- Testable: yes
- Claim: 81 trades, 4% a year, 26% max DD, 56% time invested (since 1960)
- Clarity: high

**Rule 16.3: Basic Bollinger mean reversion (10, 2) - negative result**
- Type: swing
- Market: S&P 500
- Timeframe: Daily
- Entry: Close < SMA(10) - 2 x SD(10)
- Stop: number not given
- Exit: Close crosses above SMA(10)
- Conditions: Use as a control test, not for trading
- Data needed: Daily OHLC
- Testable: yes
- Claim: Poor, untradable equity curve
- Clarity: high


**C. Forecasts to track**

- None

**D. Comment**

Valuable because it reports failures too. The claim is roughly consistent: 500 trades at 0.5% compounds to about 8% a year, near the stated 9%. The exit (sell on strength) seems to matter more than the entry; the parameters were "optimised", so apply the Video 8 haircut.

### Video 17: Technical Analysis & Double Bottom Trading Strategy - Quantpedia Explains (Trading Strategies) | Quantpedia | a7g43SntgIo
**Useful: YES**

**A. Key points**

1. Local highs/lows found with a 40-day rolling window on both past and future data.
2. Distance between the two lows/highs: minimum 40, maximum 1,000 days; price difference below 2%.
3. Test on country ETFs (e.g. iShares): max 4 positions, max leverage 2:1 (200%), max 50% weight per ETF.
4. Daily decisions, limit order at the double-bottom level, 3% stop, 6% target.

**B. Rules**

**Rule 17.1: Quantified double bottom on country ETFs**
- Type: swing
- Market: Country ETFs (try Nifty sector indices/ETFs)
- Timeframe: Daily
- Entry: Limit buy at the double-bottom level when two local lows are 40-1,000 days apart and within 2% of each other
- Stop: 3% below entry
- Exit: 6% above entry
- Conditions: Max 4 positions, 50% each, 200% total; a low counts only after 40 later days have passed
- Data needed: Daily OHLC
- Testable: yes
- Claim: number not given (win rate and return not in notes)
- Clarity: high

**Rule 17.2: Mirror rule for double top**
- Type: swing
- Market: Country ETFs
- Timeframe: Daily
- Entry: Limit sell at double-top level when two local highs are 40-1,000 days apart and within 2%
- Stop: 3% above entry [test setting: mirrored]
- Exit: 6% below entry [test setting: mirrored]
- Conditions: Source quantifies the top pattern; stop/target stated only for bottoms
- Data needed: Daily OHLC
- Testable: yes
- Claim: number not given
- Clarity: medium


**C. Forecasts to track**

- None

**D. Comment**

Rare exact definition of a chart pattern. BIG TRAP: finding a low needs 40 future days, so a backtest that buys at the second low on the same day is cheating (look-ahead). With 3% stop and 6% target, win rate must exceed 33.3% before costs; 200% leverage with one theme is risky.

### Video 18: Fed Hike + FII U-Turn, Phir Bhi Nifty Box Mein Kyun? | Eternal Breakout, Canara Bank | Chart & Logic | Chart & Logic | aNgfxjRRwYI
**Useful: YES**

**A. Key points**

1. Nifty stuck in 25,840-26,150: highs 26,150.55 (30 Nov) and 26,142.05 (8 Dec); support 25,840-25,874.
2. India VIX 14.45: low VIX does not confirm a breakout.
3. Four checks: (1) daily close outside range, not an intraday spike; (2) volume 2-3x the 50-day average; (3) retest of old resistance as support; (4) close back inside = false breakout.
4. Eternal: 1-month range 356-383, closed 402.35 (+6.05%), volume 75.9 million vs 25.4 million 50-day average (about 3x).
5. Fed raised 25 bps to 4.00-4.25%. Speaker says PSU Bank index gains because margins expand when rates rise.

**B. Rules**

**Rule 18.1: 4-check range breakout**
- Type: swing
- Market: Nifty stocks, indices
- Timeframe: Daily
- Entry: Buy at close when close > range high and volume >= 2x 50-day average (strong: 3x); variant B: buy the retest that holds
- Stop: Daily close back inside range, or breakout-candle low
- Exit: Next resistance or target; number not given
- Conditions: Range at least about 1 month old (Eternal example)
- Data needed: Daily OHLCV
- Testable: yes
- Claim: Filters false breakouts
- Clarity: high

**Rule 18.2: Nifty box trade**
- Type: swing
- Market: Nifty 50
- Timeframe: Daily
- Entry: Long on reversal candle near 25,840; or long on daily close above 26,150
- Stop: Support trade: close below 25,840. Breakout trade: close below 26,140
- Exit: Range trade: 26,150. Breakout target not given
- Conditions: No direction bet inside the box; VIX < 15 is not confirmation
- Data needed: Nifty daily, VIX
- Testable: yes
- Claim: number not given
- Clarity: high

**Rule 18.3: Long PSU Banks in a rising-rate phase**
- Type: positional
- Market: Nifty PSU Bank index
- Timeframe: Monthly
- Entry: Buy after a rate hike when credit growth is strong; numbers not given
- Stop: number not given
- Exit: number not given
- Conditions: Good asset quality
- Data needed: PSU Bank index, repo rate, credit growth
- Testable: partly
- Claim: Margins expand with rising rates
- Clarity: low


**C. Forecasts to track**

- Nifty direction decided by a daily close above 26,150 or below 25,840 (as of about 10 Dec 2026).

**D. Comment**

Clear, codeable breakout checklist and the Eternal numbers check out (75.9/25.4 = 2.99x). The breakout stop at 26,140 is only 10 points below 26,150, which is just noise for Nifty. Waiting for a retest (check 3) will miss the strongest moves, so test both variants; spot index volume is not usable, use futures.

### Video 19: US Fed rate hike impact: US stocks remain under pressure after widely expected 25-bps rate hike | LiveMint markets (article) | https://www.livemint.com/market/stock-market-news/us-fed-rate-hike-impact-us-stocks-remain-under-pressure-after-widely-expected-25-bps-rate-hike-11796837060781.html
**Useful: PARTLY**

**A. Key points**

1. Fed raised 25 bps unanimously; inflation above its 2% target. Notes say range 4%-4.5%, which looks wrong: videos 18, 35 and 42 say 4.00%-4.25%.
2. Reaction: S&P 500 -0.47%, Dow -0.38%, Nasdaq -0.20%. Futures had priced the hike at over 90%.
3. 8 of 18 policymakers projected another 75 bps of hikes next year.
4. High energy prices from the US-Iran war keep inflation up.

**B. Rules**

**Rule 19.1: US indices drift down after a fully priced hike**
- Type: intraday
- Market: S&P 500, Dow, Nasdaq futures
- Timeframe: Announcement to session end
- Entry: Short after the 25 bps announcement when > 90% was priced
- Stop: Above pre-announcement session high
- Exit: End of session, or after a 0.20%-0.50% fall
- Conditions: Hawkish projections
- Data needed: Fed dates, intraday futures, rate-futures probabilities
- Testable: yes
- Claim: S&P -0.47%, Dow -0.38%, Nasdaq -0.20% (one event)
- Clarity: medium

**Rule 19.2: Avoid rate-sensitive longs while war keeps energy inflation high**
- Type: macro
- Market: Rate-sensitive sectors
- Timeframe: Weeks-months
- Entry: Underweight while crude stays elevated [test setting: Brent > 200-day average]
- Stop: number not given
- Exit: Energy falls and the central bank confirms a cut
- Conditions: Geopolitical supply risk
- Data needed: Brent, CPI, sector indices
- Testable: partly
- Claim: Blocks rate cuts
- Clarity: low


**C. Forecasts to track**

- 2027: 8 of 18 Fed officials project +75 bps (as of 9 Dec 2026).

**D. Comment**

One event with a fall below 0.5% is not an edge. The rule is written after the fact; test all hikes that were more than 90% priced. The fall probably came from the 2027 projections, not from the hike itself.

### Video 20: Aurobindo Pharma, HCL Tech, Acutaas shares: Top 3 stocks to buy on 8 Dec;check expected returns, stop loss, target price | LiveMint markets (article) | https://www.livemint.com/market/stock-market-news/aurobindo-pharma-hcl-tech-acutaas-shares-top-3-stocks-to-buy-on-8-dec-check-expected-returns-stop-loss-target-price-11796659886806.html
**Useful: YES**

**A. Key points**

1. Calls by Chandan Taparia (Motilal Oswal), 8 Dec.
2. Aurobindo Pharma: buy 1,437, SL 1,390, target 1,510 (5%). Bounce from 20 DEMA, break of swing high/all-time high 1,421, strong volume, RSI bullish crossover.
3. HCL Tech: buy 1,512, SL 1,470, target 1,600 (5.8%). Range breakout above 1,470, bullish Marubozu, volume, near 52-week high.
4. Acutaas Chemicals: buy 4,337, SL 4,200, target 4,600 (6.1%). Uptrend respecting 20 DEMA, rising RSI.
5. Nifty above 25,900: 26,100 and 26,200; support 25,800 and 25,700. Bank Nifty hammer: above 64,000 for 64,500 and 65,000; support 64,000 and 63,750.

**B. Rules**

**Rule 20.1: 20 DEMA bounce + all-time-high breakout (Aurobindo)**
- Type: swing
- Market: NSE stocks
- Timeframe: Daily
- Entry: Close above prior swing/all-time high after touching 20 DEMA, high volume [test setting: >= 1.5x 20-day avg], RSI crosses its average; example 1,437
- Stop: Below 20 DEMA; example 1,390
- Exit: about +5%; example 1,510
- Conditions: RSI length not given [test setting: 14]
- Data needed: Daily OHLCV
- Testable: yes
- Claim: 5% expected return
- Clarity: high

**Rule 20.2: Marubozu range breakout near 52-week high (HCL Tech)**
- Type: swing
- Market: NSE stocks
- Timeframe: Daily
- Entry: Close above range high with bullish Marubozu [test setting: body >= 90% of range], volume up, within [test setting: 5%] of 52-week high; example 1,512
- Stop: Breakout level; example 1,470
- Exit: about +5.8%; example 1,600
- Conditions: Sector outperforming
- Data needed: Daily OHLCV, sector index
- Testable: yes
- Claim: 5.8% upside
- Clarity: high

**Rule 20.3: 20 DEMA dip buy in uptrend (Acutaas)**
- Type: swing
- Market: NSE stocks
- Timeframe: Daily
- Entry: Buy near 20 DEMA when it has held repeatedly [test setting: >= 2 times in 60 days] and RSI is rising; example 4,337
- Stop: Example 4,200 (about -3.2%)
- Exit: about +6.1%; example 4,600
- Conditions: Structural uptrend
- Data needed: Daily OHLC
- Testable: yes
- Claim: 6.1% return
- Clarity: high

**Rule 20.4: Bank Nifty hammer above 64,000**
- Type: swing
- Market: Bank Nifty
- Timeframe: Daily
- Entry: Long while holding above 64,000 after a daily hammer
- Stop: 63,750
- Exit: 64,500, then 65,000
- Conditions: After consolidation
- Data needed: Daily OHLC
- Testable: yes
- Claim: number not given
- Clarity: high


**C. Forecasts to track**

- 8 Dec 2026: Aurobindo 1,510; HCL Tech 1,600; Acutaas 4,600 (time frame not given).
- 8 Dec 2026: Nifty 26,100 / 26,200. Video 18 reports an 8 Dec high of 26,142, so 26,100 appears reached. Bank Nifty 64,500 / 65,000.

**D. Comment**

Three clear, scannable setups. Reward-to-risk from quoted prices: Aurobindo about 1.6, HCL about 2.1, Acutaas about 1.9, so the win rate must be about 39%, 32% and 34% just to break even before costs. No holding period was given; use a time stop in tests {10-15 days}.

### Video 21: Black Box stock jumps 15% on massive volume spike, 90% jump in 2026. Is another multibagger run coming? | LiveMint markets (article) | https://www.livemint.com/market/stock-market-news/black-box-stock-jumps-15-on-massive-volume-spike-90-jump-in-2026-is-another-multibagger-run-coming-11796638173013.html
**Useful: PARTLY**

**A. Key points**

1. Black Box +15% in a day on about 9.1x weekly average volume; up 90% in 2026.
2. Q2: net profit +30.6% YoY to Rs 72.68 crore; revenue +22.2% to Rs 1,936.30 crore.
3. Order backlog $1,044 million (+88% YoY); H1 FY27 data-centre wins over $250 million.
4. FY27 guidance: revenue +23-27%, PAT +38-50%, exit backlog $1.3-1.4 billion.

**B. Rules**

**Rule 21.1: Volume shock + earnings + backlog momentum**
- Type: swing
- Market: NSE mid/small caps
- Timeframe: Daily
- Entry: Buy [test setting: next open] after a day of +15% or more with volume > 9x weekly average
- Stop: number not given [test setting: low of the signal day]
- Exit: number not given [test setting: 20 and 60 trading days]
- Conditions: Quarterly PAT growth > 30% YoY and order backlog growth > 80% YoY
- Data needed: OHLCV, quarterly results, order book
- Testable: yes
- Claim: number not given
- Clarity: medium


**C. Forecasts to track**

- FY27 (to Mar 2027): revenue +23-27%, PAT +38-50%, backlog $1.3-1.4 billion.

**D. Comment**

Testable as post-news drift. Loosen it (e.g. +8% on 5x volume), because 15% with 9x volume and 80% backlog growth together will give very few samples. Buying after +15% means a wide stop and upper-circuit risk.

### Video 22: Stock market prediction: Can Nifty 50 hit a record high in December? 5 triggers | What investors’ strategy should be | LiveMint markets (article) | https://www.livemint.com/market/stock-market-news/stock-market-prediction-can-nifty-50-hit-a-record-high-in-december-5-triggers-what-investors-strategy-should-be-11795936033865.html
**Useful: PARTLY**

**A. Key points**

1. Nifty close 25,607.20; resistance 25,900-26,100.
2. Angel One: support 25,400-25,330, then 25,150-25,050; hurdle 25,650-25,700.
3. Religare: sentiment improves above 26,000; key support 25,000-25,300; prefer Capital Market and Defence; caution on Metals, IT, FMCG.
4. HST Wealth: Nifty below 25,450-25,350 with Bank Nifty below 62,200 raises risk of deeper fall.

**B. Rules**

**Rule 22.1: Joint breakdown filter: Nifty and Bank Nifty together**
- Type: positional
- Market: Nifty 50, Bank Nifty
- Timeframe: Daily
- Entry: Reduce longs when Nifty closes below 25,350 and Bank Nifty is below 62,200
- Stop: Cancel if Nifty closes back above 25,800 (level not in the key points, may be added by the summariser)
- Exit: Same as stop
- Conditions: Both indices must break
- Data needed: Daily index closes
- Testable: yes
- Claim: Deeper correction risk
- Clarity: high

**Rule 22.2: Nifty breakout above 25,900-26,100**
- Type: swing
- Market: Nifty 50
- Timeframe: Daily
- Entry: Daily close above 26,100 with broad volume
- Stop: 25,400-25,330
- Exit: Trail; target not given
- Conditions: Broad participation
- Data needed: Daily OHLC, breadth
- Testable: yes
- Claim: number not given
- Clarity: medium

**Rule 22.3: Rotate to Capital Market and Defence, underweight Metals, IT, FMCG**
- Type: positional
- Market: NSE sectors
- Timeframe: Weeks
- Entry: Buy during Nifty consolidation below 25,900-26,100
- Stop: Individual trailing stop; number not given
- Exit: Sector momentum slows
- Conditions: December 2026 view
- Data needed: Sector indices
- Testable: partly
- Claim: number not given
- Clarity: low


**C. Forecasts to track**

- December 2026: record high possible only above 25,900-26,100; downside 25,000-25,300.

**D. Comment**

The two-index confirmation is the idea worth generalising: test "both below 20-day low" versus Nifty alone. The long trade risks 700+ points with no target. The IT caution aged badly: Video 31 shows IT stocks leading with 3-6% gains.

### Video 23: Outsized RBI rate hike helps Indian rupee hold ground in face of firmer dollar | ET Markets (article) | https://economictimes.indiatimes.com/markets/forex/forex-news/outsized-rbi-rate-hike-helps-indian-rupee-hold-ground-in-face-of-firmer-dollar/articleshow/136449679.cms
**Useful: YES**

**A. Key points**

1. RBI raised repo 50 bps to 6.00%, stance "calibrated tightening", no guidance on size or length of the cycle.
2. Rupee steady at 92.97 though the dollar index was at a 21-month high.
3. Dollar-rupee forward premiums and bond yields rose at once.
4. Indian stocks recovered: foreign funds used India as a hedge against the global AI sell-off.
5. US payrolls expected at 90,000 (October 165,000).

**B. Rules**

**Rule 23.1: Long USD/INR forward premium after a bigger-than-expected RBI hike**
- Type: macro
- Market: USD/INR forwards/futures
- Timeframe: 1-4 weeks
- Entry: Right after a surprise 50 bps hike
- Stop: RBI turns dovish or signals a pause
- Exit: Repricing complete, 1-4 weeks
- Conditions: Hike larger than consensus
- Data needed: Forward premium, RBI dates, consensus
- Testable: partly
- Claim: Premiums rose immediately
- Clarity: medium

**Rule 23.2: Short bonds on an open-ended outsized hike**
- Type: macro
- Market: India G-Sec
- Timeframe: Days-weeks
- Entry: After a 50 bps hike with open-ended guidance
- Stop: Yield falls below pre-policy level
- Exit: Yield target hit or stance turns neutral; number not given
- Conditions: Surprise hike
- Data needed: 10-year yield, policy dates
- Testable: yes
- Claim: Yields rose immediately
- Clarity: medium

**Rule 23.3: India as a hedge against a global AI sell-off**
- Type: positional
- Market: Nifty vs Nasdaq
- Timeframe: Days-weeks
- Entry: Buy Nifty on the first dip when global AI/tech is selling off [test setting: Nasdaq 5-day return < -4%]
- Stop: Below key daily support; number not given [test setting: 20-day low]
- Exit: Global tech rebounds
- Conditions: Low AI exposure in India
- Data needed: Nifty, Nasdaq, FII flows
- Testable: yes
- Claim: FIIs rotated to India
- Clarity: medium

**Rule 23.4: Long dollar index on strong US payrolls**
- Type: intraday
- Market: DXY
- Timeframe: Minutes-days
- Entry: Actual payrolls clearly above consensus (example above 90,000) [test setting: by > 50,000]
- Stop: Low of the 5-minute release candle
- Exit: Break above the 21-month high or resistance
- Conditions: Market is pricing Fed hikes
- Data needed: NFP actual/consensus, intraday DXY
- Testable: yes
- Claim: Strong data lifts hike bets and the dollar
- Clarity: medium


**C. Forecasts to track**

- As of 4 Dec 2026: RBI tightening path open-ended; US payrolls consensus 90,000.

**D. Comment**

The AI-hedge idea is the most unusual and testable one. Rules 1 and 2 mostly happen within minutes, so a retail trader enters after the move. Retail traders in India cannot easily trade the forward premium; a far-minus-near month futures spread is the nearest tool.

### Video 24: Nifty 500: IEX rises 4% as November power volumes jump 19%; Kaynes falls 4.8% after Thursday's rally | CNBC-TV18 market (article) | https://www.cnbctv18.com/market/stocks/nifty-500-stocks-share-price-iex-ola-electric-ireda-kaynes-technology-engineers-india-welspun-corp-20047938.htm
**Useful: PARTLY**

**A. Key points**

1. IEX November volume +19.3% YoY (13.6 billion units); real-time market +39.3%; day-ahead -14.8%. Stock +4.24%, volume 2.17x 10-day average.
2. Kaynes rose 7% in a day, then fell 4.8% the next morning. Notes give "52-week high Rs 2,672.40".
3. MTAR: Rs 1,000 crore MoU, 60 acres in Telangana. AU SFB raised Rs 6,000 crore by QIP. Lupin unit: $30 million US antitrust settlement.

**B. Rules**

**Rule 24.1: IEX monthly-volume momentum**
- Type: intraday
- Market: IEX
- Timeframe: Day of business update (early each month)
- Entry: Buy at open if monthly traded volume growth > 15% YoY and stock volume > 2x 10-day average
- Stop: number not given
- Exit: +3-4% or session end
- Conditions: Volume check needs a same-time-of-day comparison
- Data needed: IEX monthly volume, OHLCV
- Testable: yes
- Claim: +4.24% on +19.3% volume growth
- Clarity: medium

**Rule 24.2: Fade a 7% day near the 52-week extreme**
- Type: intraday
- Market: NSE stocks
- Timeframe: 1 day
- Entry: Short/exit at next open if previous day was +7% or more and price is within 5% of the 52-week high
- Stop: number not given [test setting: 1.5% above entry]
- Exit: 4-5% fall or end of day
- Conditions: First confirm the 52-week level (see comment)
- Data needed: Daily/intraday OHLC
- Testable: yes
- Claim: Kaynes -4.8% next morning
- Clarity: low


**C. Forecasts to track**

- None

**D. Comment**

CHECK: as far as I know Kaynes traded far above Rs 2,672 in 2025, so this figure may be its 52-week LOW. If so, rule 2 is really "fade a bounce in a weak stock". It also conflicts with Video 21, which buys after a 15% day. IEX's day-ahead volume fell 14.8%, so headline growth hides a weak part.

### Video 25: Nifty at 25,000 or below may offer selective buying opportunities: Chola Securities | CNBC-TV18 market (article) | https://www.cnbctv18.com/market/market-correction-rate-hikes-growth-earnings-outlook-chola-securities-dharmesh-kant-alpha-article-20049343.htm
**Useful: YES**

**A. Key points**

1. Chola Securities (Dharmesh Kant): volatility from higher rates, inflation near 6%, margin pressure.
2. Nifty 25,000 or below = selective buying, not blanket buying.
3. History claimed: 50 bps hike in 2018 came with a 14% correction; 250 bps (May 2022-Feb 2023) saw a first fall of 6.5%, then recovery.
4. Inflation near 6% for two quarters plus El Nino in H1 of next year rule out early rate cuts.
5. Banks: Q3 FY27 strong, NIM +10-20 bps from credit growth and FCNR deposits; Q4 FY27 brings asset-quality stress and provisions, so book profits.
6. Broad market more than 1 SD above median valuation; EPS cuts of 40-45 possible for FY27-28.
7. Buy Defence (up 4%) and Infrastructure on down days; Healthcare (up 3%) defensive; Fertiliser only 1-2 day trades on subsidy news; avoid Real Estate.

**B. Rules**

**Rule 25.1: Selective buying at Nifty 25,000 or lower**
- Type: positional
- Market: Nifty / large caps
- Timeframe: Weeks-months
- Entry: Nifty <= 25,000 during the hiking cycle
- Stop: number not given
- Exit: number not given
- Conditions: Select stocks; no blanket buying
- Data needed: Nifty daily
- Testable: yes
- Claim: 50 bps (2018): -14%; 250 bps (2022-23): first -6.5%
- Clarity: medium

**Rule 25.2: Book bank profits around Q3 results, before Q4**
- Type: positional
- Market: Bank Nifty / banks
- Timeframe: Jan-Feb 2027
- Entry: Exit longs when Q3 FY27 results show NIM +10-20 bps
- Stop: not applicable
- Exit: Exit itself
- Conditions: Q4 expected: higher provisions, slower growth
- Data needed: Bank results, NIM
- Testable: yes
- Claim: NIM +10-20 bps in Q3, stress in Q4
- Clarity: high

**Rule 25.3: Buy Defence and Infra on down days in a sideways market**
- Type: swing
- Market: Nifty Defence, Infra
- Timeframe: Daily
- Entry: Buy at close on a red day [test setting: index -1% or more] while Nifty is in consolidation
- Stop: number not given
- Exit: number not given [test setting: 5-10 days]
- Conditions: Nifty in range
- Data needed: Sector index OHLC
- Testable: yes
- Claim: number not given
- Clarity: medium

**Rule 25.4: Fertiliser subsidy-news trade**
- Type: swing
- Market: Fertiliser stocks
- Timeframe: 1-2 days
- Entry: Buy on news of higher government subsidy
- Stop: number not given
- Exit: Within 1-2 days
- Conditions: Low rain may limit real demand
- Data needed: News dates, OHLC
- Testable: yes
- Claim: number not given
- Clarity: medium

**Rule 25.5: Avoid Realty while CPI stays near 6%**
- Type: positional
- Market: Nifty Realty
- Timeframe: About 2 quarters
- Entry: Underweight while CPI is about 6%
- Stop: number not given
- Exit: [test setting: CPI < 5%]
- Conditions: Rate-hike phase
- Data needed: CPI, Realty index
- Testable: yes
- Claim: number not given
- Clarity: medium


**C. Forecasts to track**

- Nifty 25,000 or below = buying zone (Dec 2026).
- Jan-Feb 2027: strong bank Q3 with NIM +10-20 bps. Apr-May 2027: weaker bank Q4.
- Nifty EPS for FY27-28 cut by 40-45 (period as heard). CPI near 6% for the next two quarters.

**D. Comment**

The bank timing call is precise and easy to check in 2027. The 14% in 2018 also had the IL&FS crisis behind it, so blaming the hike alone is weak. It disagrees with Video 18, which is positive on PSU banks due to rising margins.

### Video 26: RBI likely to raise rates by 50 bps in December policy: SBI Research | ET Markets (article) | https://economictimes.indiatimes.com/markets/stocks/news/rbi-likely-to-raise-rates-by-50-bps-in-december-policy-sbi-research/articleshow/136263746.cms
**Useful: PARTLY**

**A. Key points**

1. SBI Research expected a 50 bps December hike if CPI touches 6%, whatever Q2 GDP shows.
2. RBI keeps the call rate near repo instead of a hidden hike through the MSF corridor.
3. A jumbo hike early in a cycle without a crisis looks like "RBI behind the curve": yields spike first and more hikes get priced.
4. Faster EBLR pass-through hurts retail/MSME borrowers; debt flows beat equity flows.
5. 70% chance of neutral stance in FY28 if inflation peaks in November.

**B. Rules**

**Rule 26.1: Cut bond duration on an early-cycle 50 bps hike**
- Type: macro
- Market: India G-Sec / debt funds
- Timeframe: Weeks
- Entry: Shift to short duration after a 50 bps hike early in the cycle with no crisis
- Stop: Yields start falling despite the hike
- Exit: Yields stabilise after pricing the terminal rate
- Conditions: Non-crisis, start of cycle
- Data needed: 10-year yield, RBI history
- Testable: partly
- Claim: Sharp initial yield spike
- Clarity: medium

**Rule 26.2: Rotate from equity to short/medium debt after a jumbo hike**
- Type: investing
- Market: Equity vs debt
- Timeframe: Months
- Entry: Trim equity on a 50 bps hike announcement
- Stop: Equity makes new all-time highs and FII equity inflow beats debt inflow
- Exit: Stance becomes neutral or inflation peaks
- Conditions: Fast EBLR transmission
- Data needed: Flows, Nifty, debt index
- Testable: yes
- Claim: Debt flows outpace equity flows
- Clarity: medium


**C. Forecasts to track**

- 50 bps in December 2026: CAME TRUE (repo 6.00%, videos 37 and 38).
- FY28: 70% probability of neutral stance.

**D. Comment**

Good call, proved right. But the equity part was not supported on day one: Nifty rose 50.40 points on policy day (Video 37). Very few Indian cycles began with 50 bps without a crisis, so the sample is tiny.

### Video 27: Rupee inches higher as Fed rate hike bets cool, traders cite muted flows | ET Markets (article) | https://economictimes.indiatimes.com/markets/forex/forex-news/rupee-inches-higher-as-fed-rate-hike-bets-cool-traders-cite-muted-flows/articleshow/136516451.cms
**Useful: PARTLY**

**A. Key points**

1. Rupee consolidating at 91.50-93.50 after a November rally on foreign buying.
2. State oil refiners again buy part of their dollars in the open market.
3. Forex reserves below $700 billion (4-month low); BoP surplus expected for FY27. Dollar index near 105.

**B. Rules**

**Rule 27.1: Trade the 91.50-93.50 USD/INR range**
- Type: swing
- Market: USD/INR futures
- Timeframe: Daily
- Entry: Buy USD near 91.50; sell USD near 93.50
- Stop: Outside the range with a buffer; number not given [test setting: 0.25 rupee]
- Exit: Opposite side of range
- Conditions: Refiner dollar demand back; equity inflow slow
- Data needed: USD/INR daily
- Testable: yes
- Claim: number not given
- Clarity: medium


**C. Forecasts to track**

- USD/INR 91.50-93.50 (as of early-mid Dec 2026).

**D. Comment**

Spot near 93.00 (Video 37) is close to the top of the range, where the rule says sell dollars, yet refiner demand and a strong dollar point the other way. A range rule with a demand reason behind only one side is unbalanced: prefer the buy-dollar side.

### Video 28: Weekly Tidbits #13 | Zerodha Daily Brief (article) | https://thedailybrief.zerodha.com/p/weekly-tidbits-13
**Useful: PARTLY**

**A. Key points**

1. Sudden exit of Nvidia's CEO shows key-person risk: a one-leader valuation without a succession plan can de-rate sharply.
2. From 10 Nov India banned export of lithium-ion "black mass"; Rs 1,500 crore recycling incentive. Helps local recyclers, hurts exporters.
3. Anti-dumping duty recommended on medical gloves from Malaysia and Thailand: helps local makers, raises hospital costs.
4. October CPI 6.09% (above the 6% limit); base was 0.25% in October 2025.
5. Reliance, ONGC and BP plan a $1 billion shared facility in Mahanadi basin, making small deepwater fields viable. Notes equate it to Rs 9,500 crore, i.e. Rs 95 per dollar; other videos show about 92-93.
6. MakeMyTrip bought a majority of Quick Ride's carpool business to add a daily-use habit.

**B. Rules**

**Rule 28.1: Short/hedge a founder-led mega-cap after a sudden CEO exit**
- Type: swing
- Market: Mega-caps
- Timeframe: Days-months
- Entry: Next session after sudden CEO resignation or scandal
- Stop: Above the pre-event high
- Exit: Permanent CEO named and earnings stable
- Conditions: No succession plan
- Data needed: Event dates, price, PE
- Testable: partly
- Claim: PE multiple compresses
- Clarity: medium

**Rule 28.2: Buy domestic recyclers after a scrap export ban + subsidy**
- Type: positional
- Market: Battery/metal recyclers (India)
- Timeframe: Months
- Entry: After export-ban notification and capex support (Rs 1,500 crore)
- Stop: Policy reversed
- Exit: Recycling overcapacity or raw-material price converges to global price
- Conditions: Avoid pure exporters
- Data needed: Policy dates, stock list
- Testable: partly
- Claim: Cheaper raw material, better margins
- Clarity: medium

**Rule 28.3: Buy local makers on an anti-dumping recommendation**
- Type: swing
- Market: Indian rubber/glove makers
- Timeframe: Weeks
- Entry: Right after the trade-remedy recommendation
- Stop: Finance Ministry rejects the duty
- Exit: Gazette notification or +15-20% (number probably added by the summariser)
- Conditions: Product is a large share of sales [test setting: > 25%]
- Data needed: DGTR dates, OHLC
- Testable: yes
- Claim: Better pricing power
- Clarity: high

**Rule 28.4: Shared deepwater infrastructure re-rates partners**
- Type: investing
- Market: Reliance, ONGC
- Timeframe: Years
- Entry: On signing of a formal agreement
- Stop: Talks collapse
- Exit: Gas production starts or peak guidance
- Conditions: Marginal fields near the hub
- Data needed: Deal news, gas prices
- Testable: no
- Claim: Makes small fields viable
- Clarity: low


**C. Forecasts to track**

- None

**D. Comment**

The anti-dumping event study is the best idea: DGTR publishes dates, so a 10-year test is possible. Note that a recommendation is not final; the ministry can refuse. For Reliance, a $1 billion shared project is too small to move the share.

### Video 29: NIIT Learning Systems shares hit 20% upper circuit on first-ever buyback announcement, up 30% in 2-week| What's ahead? | LiveMint markets (article) | https://www.livemint.com/market/stock-market-news/niit-learning-systems-shares-hit-20-upper-circuit-on-first-ever-buyback-announcement-up-30-in-2-week-whats-ahead-11796802910799.html
**Useful: YES**

**A. Key points**

1. NIIT Learning Systems hit 20% upper circuit on news of a board meeting for its first buyback; +30% in 2 weeks.
2. Q2 FY27: revenue +11.1% to Rs 528.6 crore; EBITDA -9.6% to Rs 87.4 crore (16.5% margin, -378 bps); PAT -20.5% to Rs 37.3 crore.
3. AI learning = 17% of revenue, +22% QoQ. Bluewater bought for up to $17.6 million with 5-year earn-outs. 116 annuity clients; revenue visibility $510 million (+25%).
4. Above 20 and 50 EMA, DI+ above DI-, RSI recovering, but below 100 and 200 EMA. Needs a decisive close above 220-225.

**B. Rules**

**Rule 29.1: Treat as pullback until resistance breaks**
- Type: swing
- Market: NSE stocks
- Timeframe: Daily
- Entry: Price above EMA20 and EMA50, DI+ > DI-, but below EMA100 and EMA200: buy only on a decisive close above resistance (example 220-225) [test setting: > 1% above]
- Stop: number not given [test setting: close below EMA20]
- Exit: number not given
- Conditions: Example NIIT Learning Systems
- Data needed: Daily OHLC, ADX/DI
- Testable: yes
- Claim: number not given
- Clarity: medium

**Rule 29.2: First-ever buyback announcement momentum**
- Type: swing
- Market: NSE stocks
- Timeframe: Days
- Entry: Buy on the announcement day or follow-through; if locked in upper circuit, [test setting: next tradable open]
- Stop: number not given
- Exit: number not given [test setting: board-meeting day or 10 days]
- Conditions: First buyback ever
- Data needed: Exchange filings, OHLC
- Testable: yes
- Claim: +20% on day, +30% in 2 weeks
- Clarity: medium


**C. Forecasts to track**

- Above 220-225 the uptrend resumes (Dec 2026).

**D. Comment**

The buyback event study is worth running on NSE filings. A 20% upper circuit means no sellers, so a backtest using that day's close is not realistic. Profit fell 20.5%, so the buyback may be hiding weak results.

### Video 30: Stock market outlook today, 7 Dec:Sensex, Nifty prediction-DJIA, S&P, NASDAQ, GIFT Nifty, Kospi, Nikkei, Taiwan cues | LiveMint markets (article) | https://www.livemint.com/market/stock-market-news/stock-market-outlook-today-7-dec-sensex-nifty-prediction-djia-s-p-nasdaq-gift-nifty-kospi-nikkei-taiwan-cues-11796603620913.html
**Useful: YES**

**A. Key points**

1. Angel One (7 Dec): below 25,500 fresh shorts to 20-day EMA (about 25,300), then 25,200-25,150. Resistance: gap 25,810-25,860; above it 26,000.
2. Choice Equity: Sensex hourly pin bar near 83,000; PCR 0.87; highest Put OI 83,500, highest Call OI 84,000; bullish above 84,500.
3. Choice Broking: support 25,000-25,300; resistance 26,000-26,150; strong above 26,300.

**B. Rules**

**Rule 30.1: Short Nifty below 25,500**
- Type: swing
- Market: Nifty 50
- Timeframe: Daily
- Entry: Sustained break below 25,500 [test setting: daily close]
- Stop: Above 25,860
- Exit: 25,300 (20 EMA), then 25,200-25,150
- Conditions: number not given
- Data needed: Nifty daily
- Testable: yes
- Claim: number not given
- Clarity: high

**Rule 30.2: Long Nifty above the bearish gap**
- Type: swing
- Market: Nifty 50
- Timeframe: Daily
- Entry: Sustained break above 25,860 [test setting: daily close]
- Stop: Below 25,500
- Exit: 26,000
- Conditions: Gap 25,810-25,860 filled
- Data needed: Nifty daily
- Testable: yes
- Claim: number not given
- Clarity: high

**Rule 30.3: Long Sensex above 84,500**
- Type: swing
- Market: Sensex
- Timeframe: Daily/hourly
- Entry: Sustained move above 84,500
- Stop: Below 83,500 (highest Put OI)
- Exit: number not given
- Conditions: PCR 0.87; highest Call OI 84,000
- Data needed: Sensex, OI
- Testable: yes
- Claim: number not given
- Clarity: medium

**Rule 30.4: Long Nifty above 26,300**
- Type: positional
- Market: Nifty 50
- Timeframe: Daily
- Entry: Daily close above 26,300
- Stop: Below 25,000-25,300
- Exit: number not given
- Conditions: Broad strength
- Data needed: Nifty daily
- Testable: yes
- Claim: number not given
- Clarity: medium


**C. Forecasts to track**

- 7 Dec 2026: below 25,500 to 25,300 / 25,150; above 25,860 to 26,000. Video 18 shows 26,142 on 8 Dec, so the 26,000 target appears reached.

**D. Comment**

Poor reward-to-risk as written: the long risks 360 points to make 140 (0.39:1); the short risks 360 to make 200-350 (0.56-0.97:1). Reusable idea: open gaps act as resistance, and a full gap fill gives momentum. Use a tighter stop such as Video 40's 25,810.

### Video 31: Sensex Today | Stock Market LIVE Updates: Nifty looks for support at 25,750; Dr Reddy's at record high | CNBC-TV18 market (article) | https://www.cnbctv18.com/market/stock-market-live-updates-sensex-nifty-50-today-new-cas-rules-midcaps-banks-glenmark-drl-ioc-spicejet-adani-gold-share-price-liveblog-20049245.htm
**Useful: PARTLY**

**A. Key points**

1. IT led the gain (all 10 stocks up 3-6%); Bank Nifty recovered over 560 points intraday.
2. Julius Baer India: Nifty IT is strongly negatively correlated with Korea's Kospi; treat IT as tactical.
3. Bajaj Finance up over 2% from low after raising FY27 guidance: AUM 26-28% (from 22-24%), PAT 30%+, ROE 20-21%, credit cost 1.45-1.50%.
4. Dipan Mehta: chemicals reviving after 6-7 years of capex digestion.
5. Dr Reddy's +4% to record high on US FDA approval of biosimilars Sybdensi and Fidoncy.
6. Muthoot Finance +2% along with gold. Lasting fall in crude called the biggest positive for Indian indices.

**B. Rules**

**Rule 31.1: Nifty IT vs Kospi inverse signal**
- Type: swing
- Market: Nifty IT
- Timeframe: Daily
- Entry: Reduce or short IT when Kospi rallies strongly and IT is expensive [test setting: Kospi 5-day > +4%]; buy IT when Kospi falls sharply
- Stop: 3% above entry for shorts (probably added by the summariser)
- Exit: IT valuation normalises versus Kospi
- Conditions: Correlation must still be negative [test setting: 60-day < -0.2]
- Data needed: Nifty IT, Kospi daily
- Testable: yes
- Claim: Strong negative correlation
- Clarity: medium

**Rule 31.2: Buy NBFC on a multi-parameter guidance raise**
- Type: swing
- Market: Large NBFCs (Bajaj Finance)
- Timeframe: Weeks-quarters
- Entry: Close of guidance day
- Stop: 5% below entry or prior low (probably added)
- Exit: Next results miss guidance
- Conditions: AUM, PAT, ROE raised and credit cost cut together
- Data needed: Filings, OHLC
- Testable: yes
- Claim: +2% from day's low
- Clarity: medium

**Rule 31.3: Gold-loan NBFC follows gold**
- Type: swing
- Market: Muthoot, Manappuram
- Timeframe: Daily
- Entry: Buy when MCX Gold gains > 1% in a day
- Stop: 2% below entry
- Exit: +3-5% or gold reverses
- Conditions: Thresholds probably added by the summariser
- Data needed: MCX gold, stock OHLC
- Testable: yes
- Claim: +2% with gold
- Clarity: medium

**Rule 31.4: US FDA approval gap-up**
- Type: swing
- Market: Indian pharma
- Timeframe: Daily/15 min
- Entry: Break of first 15-minute high after gap-up
- Stop: Low of gap-up candle
- Exit: +5-8% or close below 5 EMA
- Conditions: 52-week high and volume > 2x 10-day average
- Data needed: FDA dates, intraday OHLCV
- Testable: yes
- Claim: +4% on approval
- Clarity: high

**Rule 31.5: Overweight chemicals after a long capex cycle**
- Type: investing
- Market: Specialty chemicals
- Timeframe: Years
- Entry: Buy leaders with a positive earnings turn after 6-7 years of capex digestion
- Stop: 15% trailing (probably added)
- Exit: Growth below 10% (probably added)
- Conditions: Clear business model
- Data needed: Results, capex
- Testable: partly
- Claim: Sector revival
- Clarity: low

**Rule 31.6: Long Nifty on falling Brent**
- Type: positional
- Market: Nifty 50
- Timeframe: 2 weeks+
- Entry: Buy when Brent falls > 5% in 2 weeks
- Stop: 3% trailing
- Exit: Brent rises > 8% from swing low
- Conditions: Thresholds probably added by the summariser
- Data needed: Brent, Nifty daily
- Testable: yes
- Claim: Biggest positive trigger for India
- Clarity: medium


**C. Forecasts to track**

- Bajaj Finance FY27: AUM growth 26-28%, PAT 30%+, ROE 20-21%, credit cost 1.45-1.50%.

**D. Comment**

The Kospi-IT inverse link is new and quick to test. Beware: most stop/target percentages do not appear in the article points and look invented by the first summariser, so treat them as test settings only. A falling crude price in a global recession is NOT bullish, so add a "no global equity crash" filter.

### Video 32: Indian equities may rebound in 2027, Nifty 50 seen at 28,500 as earnings growth accelerates: Goldman Sachs | ET Markets (article) | https://economictimes.indiatimes.com/markets/stocks/news/indian-equities-may-rebound-in-2027-nifty-50-seen-at-28500-as-earnings-growth-accelerates-goldman-sachs/articleshow/136470176.cms
**Useful: PARTLY**

**A. Key points**

1. Goldman Sachs: Nifty 28,500 in 2027, helped by a rebound in Indian equities.
2. Earnings growth forecast 15% in both 2027 and 2028.

**B. Rules**

No testable rule in this video.

**C. Forecasts to track**

- Nifty 50 at 28,500 by 2027 (exact month not given); EPS growth 15% in 2027 and 2028.

**D. Comment**

No rule, only a forecast worth tracking. It is slightly higher than Nomura's 28,000 (Video 33) and conflicts with Chola's expected EPS cuts (Video 25).

### Video 33: Nomura sets Nifty target of 28,000, sees 10% upside over next year | CNBC-TV18 market (article) | https://www.cnbctv18.com/videos/market/nomura-nifty-target-28000-upside-saion-mukherjee-20050442.htm
**Useful: PARTLY**

**A. Key points**

1. Nomura: Nifty 28,000 in one year (9-10% upside), led by exporters in auto ancillaries.
2. Airlines: tight aircraft supply supports yields.
3. Damodaran: AI disruption of Indian IT is slower than feared.
4. Quant MF: India is buy-on-dips, but mid-caps are riskier.
5. ICICI Securities: be selective in IT; prefer CDMO pharma and hotels.
6. Global tech may suffer from AI funding risk, helping India outperform.

**B. Rules**

**Rule 33.1: Auto-ancillary exporters for Nomura's 28,000 view**
- Type: investing
- Market: NSE auto ancillaries
- Timeframe: 1 year
- Entry: Buy at current level
- Stop: number not given
- Exit: Nifty 28,000
- Conditions: Export share high [test setting: > 30% of sales]
- Data needed: Export revenue, prices
- Testable: partly
- Claim: 9-10% index upside
- Clarity: low

**Rule 33.2: Hold airlines while aircraft supply is tight**
- Type: investing
- Market: Airline stocks
- Timeframe: Quarters
- Entry: Delivery delays and limited fleet growth confirmed [test setting: industry seat growth < passenger growth]
- Stop: number not given
- Exit: Fleet supply normalises
- Conditions: Also check ATF price
- Data needed: DGCA traffic, fleet, ATF
- Testable: partly
- Claim: Supply shortage lifts yields
- Clarity: medium

**Rule 33.3: Buy large-cap dips, limit mid-caps**
- Type: positional
- Market: Nifty vs Midcap
- Timeframe: Weeks
- Entry: Buy Nifty on a correction; number not given [test setting: -5% from high]
- Stop: number not given
- Exit: number not given
- Conditions: Lower mid-cap weight
- Data needed: Index data
- Testable: yes
- Claim: number not given
- Clarity: low

**Rule 33.4: Prefer CDMO and hotels over broad IT**
- Type: investing
- Market: Pharma CDMO, hotels, IT
- Timeframe: Quarters
- Entry: Buy when CDMO orders and hotel RevPAR are strong
- Stop: number not given
- Exit: number not given
- Conditions: Selective IT only
- Data needed: Order book, RevPAR
- Testable: partly
- Claim: number not given
- Clarity: low

**Rule 33.5: Overweight India when global AI stocks weaken**
- Type: positional
- Market: Nifty vs Nasdaq
- Timeframe: Weeks-months
- Entry: Global AI giants pull back and AI capex signals slow [test setting: Nasdaq < 50-day MA]
- Stop: number not given
- Exit: [test setting: Nasdaq back above 50-day MA]
- Conditions: See also Video 23
- Data needed: Nifty, Nasdaq
- Testable: yes
- Claim: India outperforms global peers
- Clarity: medium


**C. Forecasts to track**

- Nifty 28,000 by about December 2027.

**D. Comment**

Mostly sector opinions. The AI-weakness-helps-India idea appears in videos 23, 33 and 46, so it is a market theme worth testing. But in a real crash FIIs usually sell India as well, so test small and large Nasdaq falls separately.

### Video 34: India bonds track Treasuries higher, RBI cash infusion bets rise | ET Markets (article) | https://economictimes.indiatimes.com/markets/bonds/india-bonds-track-treasuries-higher-rbi-cash-infusion-bets-rise/articleshow/136529800.cms
**Useful: PARTLY**

**A. Key points**

1. US 10-year fell 5 bps to 5.02%; India's 6.94% 2036 bond fell from 7.3105% to 7.2856%.
2. RBI governor wants the weighted average call rate near repo (6.00%), raising hopes of liquidity through swaps and OMO purchases in Jan-March.
3. 1-year OIS 6.6850%, 2-year OIS 6.57%.

**B. Rules**

**Rule 34.1: Long G-Secs on expected Q4 liquidity infusion**
- Type: macro
- Market: 10-year G-Sec / gilt funds
- Timeframe: Jan-Mar 2027
- Entry: Call rate trades above repo and RBI signals liquidity support
- Stop: Yield rises 15 bps
- Exit: OMO done or yield falls 15-20 bps
- Conditions: 15-20 bps levels probably added by the summariser
- Data needed: WACR, repo, OMO calendar, yield
- Testable: yes
- Claim: Infusion lowers yields
- Clarity: medium

**Rule 34.2: Pay fixed 1-year/2-year OIS after a hawkish 50 bps hike**
- Type: macro
- Market: India OIS
- Timeframe: Weeks
- Entry: After a 50 bps hike if another 50 bps is possible
- Stop: RBI turns dovish
- Exit: Cycle pauses
- Conditions: Institutional product
- Data needed: OIS rates, RBI
- Testable: yes
- Claim: Paying interest seen after policy
- Clarity: medium


**C. Forecasts to track**

- Jan-March 2027: RBI buy-sell swaps and OMO purchases expected.

**D. Comment**

Together the two rules are a curve-flattening trade (long end falls, short end rises), not a contradiction. A retail trader can use only the first one, through gilt funds. The 1-year OIS is already 68.5 bps above repo, so much of the hiking is priced.

### Video 35: US Fed meeting 25 bps rate hike decision impact on gold, silver rates - check latest price movement | LiveMint markets (article) | https://www.livemint.com/market/stock-market-news/us-fed-meeting-25-bps-rate-hike-decision-impact-on-gold-silver-rates-check-latest-price-movement-11796844456709.html
**Useful: PARTLY**

**A. Key points**

1. Fed raised 25 bps to 4.00-4.25% at the last 2026 meeting; projects 50-75 bps more in 2027.
2. Gold -0.8% to $3,726.48; silver -0.25% to $44.
3. Neutral rate 3.2% to 3.4%; 2027 core PCE 2.5% to 2.7%; GDP 2.4% to 2.5%; unemployment 4.1% to 4.2%.

**B. Rules**

**Rule 35.1: No fresh gold/silver longs right after a hawkish Fed**
- Type: intraday
- Market: Gold, silver
- Timeframe: FOMC day
- Entry: Stay out or exit longs when a hike comes with higher dot plot and inflation forecast
- Stop: number not given
- Exit: number not given [test setting: next day close]
- Conditions: +25 bps, +50-75 bps projected, core PCE up
- Data needed: Fed projections, intraday gold
- Testable: yes
- Claim: Gold -0.8%, silver -0.25%
- Clarity: medium


**C. Forecasts to track**

- Fed 2027: +50 to +75 bps; core PCE 2.7%; GDP 2.5%; unemployment 4.2% (as of 9 Dec 2026).

**D. Comment**

Useful as a do-not-trade filter, not a short signal, because Video 45 reports gold made a bullish outside day and regained its 20-day average right after. Test both the first hour and the next 3 days.

### Video 36: RBI to stay on tightening path, Fed likely to hike 25 bps and pause: Standard Chartered Bank | CNBC-TV18 market (article) | https://www.cnbctv18.com/videos/market/economy-standard-chartered-steven-englander-rbi-rate-hike-fed-policy-gold-outlook-inflation-20044072.htm
**Useful: PARTLY**

**A. Key points**

1. Title view (Standard Chartered): RBI stays on a tightening path; Fed likely hikes 25 bps and then pauses.
2. The notes are a list of other headlines: copper $15,400 in 2027 (Goldman) vs fall to $11,000 (JP Morgan); silver must cross $71 to target $180 by 2027 (IBJA's Surendra Mehta); Ed Yardeni sees rotation from AI to the broader market; Dipan Mehta prefers market leaders over cheaper rivals.

**B. Rules**

No testable rule in this video.

**C. Forecasts to track**

- 2027 copper: $15,400 (Goldman) vs $11,000 (JP Morgan).
- Silver $180 by 2027, only if it first crosses $71.
- Fed: 25 bps then pause (first half came true on 9 Dec; but the Fed itself projects 50-75 bps in 2027).

**D. Comment**

No trade rule. Silver near $44 (Video 35) needs about +61% just to reach $71, so $180 is a very distant target. Two big banks disagree on copper by 40%: a good reminder not to trade on targets.

### Video 37: Rupee falls 3 paise to close at 93 against US dollar after RBI policy decision | CNBC-TV18 market (article) | https://www.cnbctv18.com/market/rupee-falls-3-paise-to-close-at-93-against-us-dollar-after-rbi-policy-decision-20048625.htm
**Useful: PARTLY**

**A. Key points**

1. Surprise 50 bps hike to 6.00%, yet rupee closed 3 paise weaker at 93.00.
2. Dollar index 105.23 (+0.19%); Brent $91.22 (-1.85%).
3. Sensex +429.57 to 83,796.94; Nifty +50.40 to 25,698.90. FIIs sold Rs 1,096.08 crore on Thursday.
4. FY27 GDP forecast raised from 7.1% to 7.5%.

**B. Rules**

**Rule 37.1: RBI hike does not lift the rupee when the dollar is strong**
- Type: macro
- Market: USD/INR
- Timeframe: Policy day
- Entry: Hold/buy USD/INR on policy day when DXY > 105 and importer demand is high
- Stop: Intraday low (example 92.76)
- Exit: DXY < 104 or intraday support breaks
- Conditions: Even with +50 bps
- Data needed: USD/INR, DXY, RBI dates
- Testable: yes
- Claim: USD/INR closed 93.00 (+3 paise)
- Clarity: medium

**Rule 37.2: Stay long Nifty when RBI hikes but raises GDP forecast**
- Type: swing
- Market: Nifty, Sensex
- Timeframe: Policy day
- Entry: Long when GDP forecast is raised (7.1% to 7.5%)
- Stop: Policy-day low
- Exit: Close below policy-day low or next-day reversal
- Conditions: Even with FII selling
- Data needed: RBI projections, Nifty
- Testable: yes
- Claim: Nifty +50.40 that day
- Clarity: low


**C. Forecasts to track**

- None

**D. Comment**

Both rules are one-day stories turned into rules. Nifty's gain was only about 0.2%, and a 3-paise move in the rupee is basically flat. Useful test instead: average policy-day Nifty return split by hike size and GDP-forecast change.

### Video 38: RBI MPC meeting rate hike decision today: Bad news for loan borrowers; 50 bps announced by Guv Sanjay Malhotra in speech | LiveMint markets (article) | https://www.livemint.com/market/stock-market-news/rbi-mpc-meeting-rbi-raises-repo-rate-by-50-bps-to-6-second-straight-hike-announced-by-governor-sanjay-malhotra-11796355957851.html
**Useful: PARTLY**

**A. Key points**

1. RBI (2-4 Dec): repo +50 bps to 6.00%, after +25 bps to 5.50% in October. Stance "calibrated tightening".
2. SDF 5.75%, MSF and Bank Rate 6.25%.
3. GDP FY27 7.5% (Q3 7.5%, Q4 7.1%); Q1 FY28 7.2%, Q2 FY28 7.3%.
4. CPI FY27 average 5.3% (Q3 6.3%, Q4 6.1%).
5. Risks named: AI valuations, persistent inflation, high yields, trade policy.

**B. Rules**

**Rule 38.1: Underweight retail lenders when CPI forecast is above 6% and repo rises**
- Type: positional
- Market: Retail NBFCs, floating-rate lenders
- Timeframe: 2-3 quarters
- Entry: CPI projection > 6% and repo raised to 6.00%
- Stop: number not given
- Exit: CPI < 5%
- Conditions: Watch credit-growth slowdown
- Data needed: RBI forecasts, credit data, NBFC index
- Testable: yes
- Claim: Credit growth slows
- Clarity: medium


**C. Forecasts to track**

- FY27 GDP 7.5%; CPI Q3 6.3%, Q4 6.1%; GDP Q1 FY28 7.2%, Q2 FY28 7.3%.

**D. Comment**

The original "SDF/MSF corridor" rule is only RBI mechanics (repo -25 / +25 bps), not a trade, so I removed it. The NBFC rule conflicts with Bajaj Finance RAISING growth guidance in the same week (Video 31). Banks with floating loans may gain at first, while fixed-rate NBFCs suffer.

### Video 39: Market Pulse: Key triggers to watch before the December 8 trading session | CNBC-TV18 market (article) | https://www.cnbctv18.com/photos/market/market-pulse-key-triggers-to-watch-before-the-december-8-trading-session-20049961.htm
**Useful: PARTLY**

**A. Key points**

1. US: Nasdaq -1.2%, S&P -0.5%, Dow +0.1%; Tesla -12% after SpaceX merger talks ended.
2. FOMC 8-9 Dec; previous rate 3.75-4%.
3. Brent near $92 on tanker attacks near Fujairah and Saudi-Houthi clashes.
4. AU SFB QIP Rs 4,000 crore, up to Rs 6,000 crore with greenshoe.
5. Fortis buys 99.20% of GHIPL for Rs 2,182 crore (2.57 crore shares at Rs 850) plus Rs 2,000 crore preferential issue; IHH holding 31.2% to 35.4%.
6. Chemplast Sanmar sells its commodity business (71% of FY26 turnover, Rs 2,993 crore) to a promoter entity for Rs 800 crore.

**B. Rules**

**Rule 39.1: Commodity-business sale to become pure specialty**
- Type: investing
- Market: Specialty chemicals
- Timeframe: Months
- Entry: Buy a base or breakout after the announcement
- Stop: 5% below announcement-day low
- Exit: Valuation target or specialty margins fall
- Conditions: Commodity unit > 70% of revenue; buyer is promoter - check fairness
- Data needed: Filings, segment results
- Testable: partly
- Claim: Value unlocking, less debt
- Clarity: low

**Rule 39.2: Buy hospital chain near the preferential-issue price**
- Type: investing
- Market: Hospitals (Fortis)
- Timeframe: Years
- Entry: Pullback to or breakout from the issue price (example 850)
- Stop: 15% below issue price (probably added by the summariser)
- Exit: EBITDA margin expansion fails
- Conditions: Acquires > 90% stake; promoter puts in cash
- Data needed: Filings, OHLC
- Testable: partly
- Claim: Network growth and synergy
- Clarity: medium

**Rule 39.3: Upstream long when Brent holds above $92**
- Type: swing
- Market: ONGC, Oil India; avoid OMCs, paints, chemicals
- Timeframe: Daily
- Entry: Brent sustains above $92 [test setting: 2 closes]
- Stop: Brent closes below $88
- Exit: Brent < $85 or conflict eases
- Conditions: Supply attack in Gulf shipping hubs
- Data needed: Brent, stock OHLC
- Testable: yes
- Claim: number not given
- Clarity: high


**C. Forecasts to track**

- Brent near $92 with upside risk from Gulf attacks (8 Dec 2026).

**D. Comment**

"Promoter money at a fixed price as a floor" (Fortis) is a testable idea across all preferential issues. Red flag on Chemplast: a promoter buys about 71% of sales for only about 0.27x sales, so minority holders may be the losers. ONGC gains from high crude can be cut by a windfall tax.

### Video 40: Stock market outlook today, 4 Dec:Sensex, Nifty prediction-DJIA, S&P, NASDAQ, GIFT Nifty, Kospi, Nikkei, Taiwan cues | LiveMint markets (article) | https://www.livemint.com/market/stock-market-news/stock-market-outlook-today-4-dec-sensex-nifty-prediction-djia-s-p-nasdaq-gift-nifty-kospi-nikkei-taiwan-cues-11796346634573.html
**Useful: YES**

**A. Key points**

1. Nifty 25,500 key support; below it 20-DEMA at 25,250-25,200.
2. Bearish gap 25,810-25,860 is resistance.
3. Sensex held 83,000, with 3 bearish candles in a row with lower shadows. RSI 61.53 is below its own average 72.91; index above 20, 50, 100 and 200 DMA.

**B. Rules**

**Rule 40.1: Short Nifty below 25,500 (tight stop version)**
- Type: swing
- Market: Nifty 50
- Timeframe: Daily
- Entry: Decisive break below 25,500 [test setting: daily close]
- Stop: Sustained move back above 25,500; buffer not given [test setting: 60 points]
- Exit: 20-DEMA, 25,250-25,200
- Conditions: number not given
- Data needed: Nifty daily
- Testable: yes
- Claim: number not given
- Clarity: high

**Rule 40.2: Long Nifty above 25,860**
- Type: swing
- Market: Nifty 50
- Timeframe: Daily
- Entry: Sustained close above 25,860
- Stop: Close below 25,810
- Exit: 26,000
- Conditions: Bearish gap fully filled
- Data needed: Nifty daily
- Testable: yes
- Claim: number not given
- Clarity: high

**Rule 40.3: RSI below its own average = weakening momentum**
- Type: swing
- Market: Indices
- Timeframe: Daily
- Entry: Avoid new longs when RSI(14) < its moving average (61.53 vs 72.91) even above all DMAs
- Stop: number not given
- Exit: RSI crosses back above its average
- Conditions: MA length not given [test setting: 14]
- Data needed: Daily OHLC
- Testable: yes
- Claim: Signals loss of momentum
- Clarity: medium


**C. Forecasts to track**

- 4 Dec 2026: below 25,500 to 25,250-25,200; above 25,860 to 26,000 (the latter appears reached by 8 Dec, Video 18).

**D. Comment**

Same levels as Video 30 but with better risk: the long risks about 50 points for 140 (2.8:1) instead of 360 for 140. RSI under its average warned of weakness, yet Nifty rose to 26,142 within days, so that filter needs proof.

### Video 41: Book profits in banks; defence and infrastructure offer opportunities, says Dharmesh Kant | CNBC-TV18 market (article) | https://www.cnbctv18.com/videos/market/market-outlook-inflation-rate-hikes-bank-stocks-dharmesh-kant-20049377.htm
**Useful: PARTLY**

**A. Key points**

1. Repeats Video 25: book bank profits, move to Defence and Infrastructure.
2. ICICI Securities: selective IT, CDMO and hotels. Quant MF: buy dips, careful in mid-caps (both repeat Video 33).
3. Amazon targets $80 billion of exports from India by 2030, with a big bet on textiles.

**B. Rules**

**Rule 41.1: Rotate from banks to Defence and Infra**
- Type: positional
- Market: NSE sectors
- Timeframe: Months
- Entry: Buy Defence/Infra when rates are high, inflation sticky and margins under pressure
- Stop: number not given
- Exit: Book profit in banks
- Conditions: Same view as Video 25
- Data needed: Sector indices, CPI, repo
- Testable: partly
- Claim: number not given
- Clarity: medium

**Rule 41.2: Textile exporters tied to global e-commerce**
- Type: investing
- Market: Textile exporters
- Timeframe: To 2030
- Entry: Buy exporters with e-commerce partnerships [test setting: export share > 50%]
- Stop: number not given
- Exit: 2030 or export target met
- Conditions: Check US tariff risk
- Data needed: Export data, filings
- Testable: partly
- Claim: Amazon $80 billion target by 2030
- Clarity: low


**C. Forecasts to track**

- Amazon India exports $80 billion by 2030.

**D. Comment**

Mostly duplicates, so count Video 25/41 and Video 33/41 as one opinion each, not two. Amazon's target covers all categories, not only textiles, and a company goal is not demand. US tariff proposals on India (25%, Video 48) are a direct risk.

### Video 42: US Fed meeting December 2026: Here's date, time, expectations, where to watch upcoming Kevin Warsh's policy announcement | LiveMint markets (article) | https://www.livemint.com/market/stock-market-news/us-fed-meeting-december-2026-heres-date-time-expectations-where-to-watch-upcoming-kevin-warshs-policy-announcement-11796741960475.html
**Useful: YES**

**A. Key points**

1. Expected: 25 bps hike to 4.00-4.25% (midpoint 4.125%). Came true.
2. Time: decision 2:00 PM ET = 12:30 AM IST (next day); press conference 2:30 PM ET = 1:00 AM IST.
3. Refining margin fell from $68 (September) to about $33 a barrel (November); petrol from $4.48 to $3.50 a gallon: points to lower inflation in Q1.
4. Base effects and fuel may turn talk from hikes to cuts by the end of the year.
5. If 2-year and 10-year yields rise over 100 bps while the Fed holds, markets see it as behind the curve.
6. A median dot that stays near the current rate (about 4.1%) signals the end of tightening.

**B. Rules**

**Rule 42.1: Refining-margin crash as a lead for lower inflation**
- Type: macro
- Market: US rates, bonds, gold
- Timeframe: 1-2 quarters
- Entry: Refining margin down >= 50% (68 to 33) and petrol down >= 20% (4.48 to 3.50) within 2-3 months
- Stop: Crude supply shock or margins spike again
- Exit: Central bank officially pauses or cuts; inflation near target
- Conditions: Favourable base effects
- Data needed: Crack spreads, petrol price, CPI
- Testable: yes
- Claim: Lower Q1 inflation and Fed pause
- Clarity: high

**Rule 42.2: Behind-the-curve hedge**
- Type: macro
- Market: Risk assets
- Timeframe: Over 2-3 Fed meetings
- Entry: Hedge equities when 2Y and 10Y both rise > 100 bps while the Fed holds
- Stop: Yields fall back below breakout level
- Exit: Central bank catches up or yields normalise
- Conditions: Policy rate unchanged
- Data needed: 2Y, 10Y, Fed funds
- Testable: yes
- Claim: Leads to aggressive hikes and volatility
- Clarity: high

**Rule 42.3: Flat dot plot = end of tightening**
- Type: macro
- Market: Rates, equities, gold
- Timeframe: FOMC quarterly
- Entry: Median next-year dot within [test setting: 10 bps] of the current rate
- Stop: number not given
- Exit: number not given
- Conditions: Example about 4.1%
- Data needed: Fed dot plot
- Testable: yes
- Claim: Confirms last stage of hikes
- Clarity: medium


**C. Forecasts to track**

- Q1 2027: US inflation slows. By end-2027: discussion may move to rate cuts.

**D. Comment**

The crack-spread signal is new, has free data and gives a 1-2 quarter lead. The actual December dots showed 50-75 bps MORE hikes (Video 35), so the "end of tightening" signal did not fire. Test refining margin vs CPI 3 months later.

### Video 43: Multibagger stock Cupid touches 52-week high, soars 331% in 2026, gives 21,000% returns in 5 years | Key levels to watch | LiveMint markets (article) | https://www.livemint.com/market/stock-market-news/multibagger-stock-cupid-touches-52-week-high-soars-331-in-2026-gives-21-000-returns-in-5-years-key-levels-to-watch-11796626845918.html
**Useful: YES**

**A. Key points**

1. Cupid Q2 FY27: profit +133% to Rs 56.22 crore; income +132% to Rs 208.97 crore; margin given as 30% (56.22/208.97 is 26.9%, so the base must differ).
2. Guidance raised 47%: FY27 revenue at least Rs 880 crore, PAT 275+; FY28 1,305 / 390; FY29 1,950 / 605 crore.
3. Domestic share 41% (FY26) to 67% (H1 FY27); V2 Retail Rs 400 crore pipeline; Style Baazar 290+ stores.
4. RSI 81.43: do not chase at 440-450. Bonanza: buy 393.30-405, SL below 380, target 500. Choice: above 450 to 464-475; support 430 and 418.

**B. Rules**

**Rule 43.1: Cupid buy-on-dip**
- Type: swing
- Market: Cupid (NSE)
- Timeframe: Daily
- Entry: Buy 393.30-405 (breakout retest + 20 EMA)
- Stop: Daily close below 380
- Exit: 500
- Conditions: RSI 81.43 now, so wait
- Data needed: Daily OHLC
- Testable: yes
- Claim: number not given
- Clarity: high

**Rule 43.2: Cupid breakout alternative**
- Type: swing
- Market: Cupid (NSE)
- Timeframe: Daily
- Entry: Sustained close above 450
- Stop: 430, then 418 support
- Exit: 464-475
- Conditions: number not given
- Data needed: Daily OHLC
- Testable: yes
- Claim: number not given
- Clarity: high

**Rule 43.3: Buy the 20 EMA touch when RSI was above 80**
- Type: swing
- Market: NSE stocks at 52-week highs
- Timeframe: Daily
- Entry: After RSI(14) > 80 at a 52-week high, wait for the first touch of rising 20 EMA, then buy
- Stop: Below recent swing low
- Exit: Next resistance / round number [test setting: prior high]
- Conditions: Higher highs and higher lows
- Data needed: Daily OHLC
- Testable: yes
- Claim: Better than chasing breakouts
- Clarity: high

**Rule 43.4: Guidance-raise growth filter**
- Type: investing
- Market: NSE small/mid caps
- Timeframe: 1-3 years
- Entry: Net margin > 25%, annual guidance raised > 40%, retail distribution deals signed, capacity doubling; buy in stages on dips
- Stop: Below major support / 200 DMA
- Exit: Guidance missed or net margin < 20%
- Conditions: Thresholds partly set by the summariser
- Data needed: Filings, results
- Testable: partly
- Claim: Guidance +47%
- Clarity: medium


**C. Forecasts to track**

- Cupid FY27: revenue Rs 880 crore, PAT Rs 275 crore; FY28: 1,305 / 390; FY29: 1,950 / 605. Price target 500 (Dec 2026, time not given).

**D. Comment**

Very good reward-to-risk on the dip (3.8:1 from 405; about 8:1 from 393.30), but the buy zone may never be reached. The notes' alternative stop of 410 is wrong because it is above the buy zone. After a 331% rise, a guidance miss could cause a severe fall.

### Video 44: Top stocks to watch today: Bharti Airtel, HDFC Bank, LG Electronics, Lupin, Alembic Pharma, KSB and 7 others in focus | LiveMint markets (article) | https://www.livemint.com/market/stock-market-news/top-stocks-to-watch-today-bharti-airtel-hdfc-bank-lg-electronics-lupin-alembic-pharma-ksb-and-7-others-in-focus-11795659069403.html
**Useful: NO** - Daily corporate-news list (orders, approvals, block deals) with no setup, entry, stop or selection rule.


### Video 45: Gold price forecast: Can bullion rally to ₹1.36 lakh/10g after US Fed rate hike? FXEmpire identifies 3 upside targets | LiveMint markets (article) | https://www.livemint.com/market/commodities/gold-price-forecast-can-bullion-rally-to-rs-1-36-lakh-10g-after-us-fed-rate-hike-fxempire-identifies-3-upside-targets-11796899274060.html
**Useful: YES**

**A. Key points**

1. After the Fed hike gold was $3,763.08; MCX Feb 2027 at Rs 1,29,701 per 10 g.
2. FXEmpire (Bruce Powers): bullish outside day and price back above the 20-day MA.
3. Targets $3,849, $3,870, $3,925 (Rs 1,33,674 / 1,34,404 / 1,36,314). Support $3,737 (Rs 1,29,785), Wednesday's low.
4. Confirmation: 10-day MA ($3,696) crossing above the 20-day MA. Big resistance $3,925-$3,933 (falling 50-day MA $3,933 + trendline).

**B. Rules**

**Rule 45.1: Bullish outside day + 20-day MA reclaim**
- Type: swing
- Market: Gold (XAUUSD, MCX)
- Timeframe: Daily
- Entry: Outside day (higher high, lower low, up close) and close above 20-day MA
- Stop: Outside-day low; example $3,737
- Exit: $3,849, $3,870, $3,925; final exit at the falling 50-day MA ($3,925-$3,933)
- Conditions: Support $3,737 must hold
- Data needed: Daily OHLC
- Testable: yes
- Claim: number not given
- Clarity: high

**Rule 45.2: 10/20-day MA cross**
- Type: swing
- Market: Gold
- Timeframe: Daily
- Entry: 10-day MA crosses above 20-day MA
- Stop: $3,737 (recent swing low)
- Exit: Target or close below 10-day MA
- Conditions: Use as confirmation
- Data needed: Daily OHLC
- Testable: yes
- Claim: Confirms short-term momentum
- Clarity: high


**C. Forecasts to track**

- December 2026: gold $3,849 / $3,870 / $3,925 while above $3,737; loss of $3,737 cancels.

**D. Comment**

Clear trade: from $3,763 reward-to-risk is about 3.3, 4.1 and 6.2 to the three targets, but the 26-dollar stop is smaller than one normal day's range. WARNING: the rupee levels do not match. Rs 1,29,785 for $3,737 is already ABOVE the quoted MCX price of Rs 1,29,701, so use the dollar levels, not the rupee ones.

### Video 46: Rupee gives up 8-month high as RBI asks oil PSUs to split dollar purchases between market and banks | LiveMint markets (article) | https://www.livemint.com/market/rupee-gives-up-8-month-high-as-rbi-asks-oil-psus-to-split-dollar-purchases-between-market-and-banks-11796126353631.html
**Useful: PARTLY**

**A. Key points**

1. RBI told state oil firms to buy half their dollars in the market and half from two state-owned lenders; the direct reserve window ended.
2. Foreigners bought over $16.5 billion of Indian shares in November as AI trades unwound and oil fell; Nifty's best month in six years.
3. Q2 GDP 7.9%. Barclays expected a hawkish 25 bps hike, with risk of 50 bps.

**B. Rules**

**Rule 46.1: Buy USD/INR when RBI sends oil firms back to the market**
- Type: macro
- Market: USD/INR
- Timeframe: Weeks
- Entry: On the RBI instruction
- Stop: Recent swing low; number not given
- Exit: Macro trend reverses
- Conditions: Refiners must buy 50% in the open market
- Data needed: USD/INR, news dates
- Testable: partly
- Claim: Limits rupee gains
- Clarity: medium

**Rule 46.2: Raise Nifty allocation after a huge FII month**
- Type: positional
- Market: Nifty 50
- Timeframe: Months
- Entry: Monthly net FII buying above $16.5 billion [test setting: test top 10% of all months]
- Stop: Nifty key support breaks; number not given
- Exit: FII flows turn negative or oil spikes
- Conditions: AI unwinding plus falling oil
- Data needed: NSDL FPI data, Nifty
- Testable: yes
- Claim: Best month in 6 years
- Clarity: medium


**C. Forecasts to track**

- Barclays: 25 bps in December. WRONG: actual was 50 bps (the risk case it named).

**D. Comment**

Good structural rupee signal: a change in who supplies the dollars. The notes wrongly wrote "Rs 16.5 billion"; it is US dollars. A record-flow trigger may mark a top as easily as a start, so test forward 1, 3 and 6-month returns.

### Video 47: HPL Electric & Power share price hits 20% upper circuit: Stock gains 326% in 5 years; what's driving the rally? | LiveMint markets (article) | https://www.livemint.com/market/stock-market-news/hpl-electric-power-share-price-hits-20-upper-circuit-stock-gains-326-in-5-years-whats-driving-the-rally-key-11796883184201.html
**Useful: YES**

**A. Key points**

1. HPL Electric: 20% upper circuit at 288.40 on 10 Dec. Above short/medium MAs, heading to the 200-day SMA near 310; support 265.
2. SAHI: cup and handle, breakout about 275, resistance 320.
3. Q2 FY27 revenue +40.02% to Rs 608.31 crore; H1 +37.44% to Rs 1,123.55 crore; PAT +4.68% to Rs 23.40 crore (+25.20% QoQ). Margins hit by input costs.

**B. Rules**

**Rule 47.1: Cup-and-handle dip buy (HPL)**
- Type: swing
- Market: HPL Electric (NSE)
- Timeframe: Daily
- Entry: Buy near 275 (breakout retest) or 265
- Stop: Below 265; number not given [test setting: 258]
- Exit: 310 (200-day SMA), then 320
- Conditions: Price is 288.40, so wait for a dip
- Data needed: Daily OHLC
- Testable: yes
- Claim: number not given
- Clarity: medium

**Rule 47.2: High sales growth with weak margin: wait for margin recovery**
- Type: investing
- Market: Electrical/manufacturing
- Timeframe: Quarters
- Entry: Revenue +40% YoY but profit lagging: buy only after margin improves [test setting: 2 quarters in a row]
- Stop: number not given
- Exit: number not given
- Conditions: Price and product-mix fixes in H2 FY27
- Data needed: Quarterly results
- Testable: yes
- Claim: number not given
- Clarity: medium


**C. Forecasts to track**

- HPL 310 / 320 (Dec 2026); margin improvement in H2 FY27.

**D. Comment**

Buying at the 288.40 circuit price is poor: about 22 points to the 200-day SMA against 23 down to 265. From 275 with a stop just under 265 it is about 3:1 or better. Sales +40% but profit only +4.68% is a warning.

### Video 48: Rupee falls 20 paise to 92.40 against US dollar in early trade | ET Markets (article) | https://economictimes.indiatimes.com/markets/forex/rupee-falls-20-paise-to-92-40-against-us-dollar-in-early-trade/articleshow/136179591.cms
**Useful: NO** - Morning rupee update (92.40, Brent $95.34, FII buying Rs 4,479.08 crore, proposed 25% US tariff with a 17% cap if a deal is signed); no rule.


### Video 49: Stocks drift higher; Nifty above 26,000 as Fed decision awaited | BusinessLine markets (article) | https://www.thehindubusinessline.com/markets/stocks-drift-higher-nifty-above-26000-as-fed-decision-awaited/article71790452.ece
**Useful: NO** - Midday market snapshot (Nifty 26,034, Sensex 84,862, rupee 92.49); no rule. Its crude price of $81 conflicts with about $92 in other videos, so it is either WTI or an error.


### Video 50: SEBI’s new commodity margin rules from December 1: Key details for gold, silver traders | CNBC-TV18 market (article) | https://www.cnbctv18.com/personal-finance/sebi-new-commodity-margin-rules-december-1-impact-gold-silver-traders-20044156.htm
**Useful: PARTLY**

**A. Key points**

1. SEBI's new commodity margin framework starts 1 December.
2. Minimum initial margin 6% to 10%, by volatility category; covers agri and non-agri contracts, incl. gold and silver.
3. Minimum margin and MPOR are the same for both commodity types within each category. Valid one year from the 17 November circular.

**B. Rules**

**Rule 50.1: Recalculate commodity lot size with 6-10% minimum margin**
- Type: futures
- Market: MCX gold, silver, others
- Timeframe: From 1 Dec 2026
- Entry: Lots <= (capital set aside) / (contract value x actual margin %)
- Stop: not applicable
- Exit: not applicable
- Conditions: Actual margin can exceed the 6-10% minimum
- Data needed: Contract value, exchange margin file
- Testable: yes
- Claim: Minimum initial margin 6-10%
- Clarity: high


**C. Forecasts to track**

- Framework runs to about 17 November 2027 (one year from the circular).

**D. Comment**

Not a trade signal but needed for correct position size. Use the live margin from the broker/exchange: 6-10% is only the floor. Higher margins on silver can force leveraged traders out, so watch price after margin changes.

### Video 51: “Surfing the Equity Curve”: Using Trend-Following to Switch Strategies On and Off | Allocate Smartly (article) | https://allocatesmartly.com/surfing-the-equity-curve-using-trend-following-to-switch-strategies-on-and-off/
**Useful: PARTLY**

**A. Key points**

1. Test of switching 100+ tactical allocation strategies on/off by their own equity curve.
2. At month-end hold the strategy if its shorter X-month MA is above its longer Y-month MA; else cash.
3. Alternative: hold if last X-month return is above zero, or above T-Bills. X and Y are not given in the notes, nor is the result.

**B. Rules**

**Rule 51.1: Equity-curve MA switch**
- Type: other
- Market: Portfolio of strategies
- Timeframe: Monthly
- Entry: Short X-month MA > long Y-month MA of strategy equity; X, Y not given [test setting: X = 1-6, Y = 6-12]
- Stop: none
- Exit: Short MA <= long MA: go to cash
- Conditions: Decide at month-end
- Data needed: Monthly strategy returns
- Testable: yes
- Claim: number not given
- Clarity: medium

**Rule 51.2: Absolute-momentum switch**
- Type: other
- Market: Portfolio of strategies
- Timeframe: Monthly
- Entry: X-month return > 0; X not given [test setting: 3, 6, 12]
- Stop: none
- Exit: X-month return <= 0
- Conditions: Decide at month-end
- Data needed: Monthly strategy returns
- Testable: yes
- Claim: number not given
- Clarity: medium

**Rule 51.3: Momentum vs T-Bill switch**
- Type: other
- Market: Portfolio of strategies
- Timeframe: Monthly
- Entry: X-month return > X-month T-Bill return
- Stop: none
- Exit: X-month return <= T-Bill return
- Conditions: For India use 91-day T-bill or liquid fund
- Data needed: Returns, T-bill rate
- Testable: yes
- Claim: number not given
- Clarity: medium


**C. Forecasts to track**

- None

**D. Comment**

Good companion to videos 1 and 8 on the same question. The notes leave out the most important thing, whether it worked, so read the article's conclusion before spending time. Tactical strategies already cut risk by themselves, so a second switch may only add delay.

### Video 52: Dr Reddy's, Infosys, UNO Minda shares: Top 3 stocks to buy; check ratings, target price, stop loss by Jay Thakkar | LiveMint markets (article) | https://www.livemint.com/market/stock-market-news/dr-reddys-infosys-uno-minda-shares-top-3-stocks-to-buy-check-ratings-target-price-stop-loss-by-jay-thakkar-11796778761244.html
**Useful: YES**

**A. Key points**

1. Jay Thakkar, about 9 Dec, futures calls.
2. Dr Reddy's: buy 1,440-1,450, SL 1,380, target 1,560-1,600; breakout with long build-up; above 1,400 (highest call base and max pain).
3. Infosys: buy 1,230-1,245, SL 1,195, target 1,340-1,380; short covering (OI falling); above 1,200 max pain.
4. UNO Minda: buy 1,430-1,440, SL 1,380, target 1,500-1,540; breakout and retest; call unwinding at 1,400-1,440; PCR 0.55; max pain 1,400.
5. Nifty 25,500-26,000 range: highest calls 26,000, highest puts 25,700, support 25,500; close above 26,000 opens 26,400-26,500.
6. Bank Nifty 63,000-65,000, wider 62,000-66,000 (highest call base 66,000).

**B. Rules**

**Rule 52.1: Breakout + rising futures OI + close above max pain and top call strike (Dr Reddy's)**
- Type: futures
- Market: F&O stocks
- Timeframe: Daily
- Entry: Price breaks consolidation, futures OI up, close above max pain and highest-call-OI strike; example 1,440-1,450
- Stop: Example 1,380 (about -4.5%)
- Exit: Example 1,560-1,600
- Conditions: Long build-up
- Data needed: Futures OI, option chain, OHLC
- Testable: yes
- Claim: number not given
- Clarity: high

**Rule 52.2: Short-covering breakout above supply zone (Infosys)**
- Type: futures
- Market: F&O stocks
- Timeframe: Daily
- Entry: Price up through supply zone, OI falling, close above max pain (1,200); example 1,230-1,245
- Stop: Example 1,195
- Exit: Example 1,340-1,380
- Conditions: Sector inflow (Nifty IT)
- Data needed: Same
- Testable: yes
- Claim: number not given
- Clarity: high

**Rule 52.3: Breakout retest with call unwinding (UNO Minda)**
- Type: futures
- Market: F&O stocks
- Timeframe: Daily
- Entry: After breakout and retest, price holds above max pain (1,400) while calls at 1,400-1,440 unwind; example 1,430-1,440
- Stop: Example 1,380
- Exit: Example 1,500-1,540
- Conditions: Long additions; PCR 0.55
- Data needed: Same
- Testable: yes
- Claim: number not given
- Clarity: high

**Rule 52.4: Nifty buy dips above 25,500 / breakout above 26,000**
- Type: swing
- Market: Nifty 50
- Timeframe: Daily
- Entry: Buy near 25,500-25,700, or on daily close above 26,000
- Stop: Daily close below 25,500
- Exit: 26,400-26,500
- Conditions: 26,000 highest call OI; 25,700 highest put OI
- Data needed: Nifty, OI
- Testable: yes
- Claim: number not given
- Clarity: high


**C. Forecasts to track**

- About 9 Dec 2026: Dr Reddy's 1,560-1,600; Infosys 1,340-1,380; UNO Minda 1,500-1,540; Nifty 26,400-26,500 above a 26,000 close; Bank Nifty 63,000-65,000.

**D. Comment**

Best option-chain logic in the packet: price above both max pain and the top call strike forces call writers to cover. Reward-to-risk at the worst entry: Dr Reddy's 1.6-2.1, Infosys 1.9-2.7, UNO Minda only 1.0-1.7. The Nifty breakout with a 25,500 stop gives under 1:1, so take the dip version. Short covering (Infosys) is usually weaker than fresh buying; test them separately.

### Video 53: A Mistake To Avoid! | Patrick Boyle | cBxysC62tK8
**Useful: PARTLY**

**A. Key points**

1. From Jack Schwager's "Market Sense and Nonsense": investors buy last year's top funds near peaks and sell in drawdowns.
2. 140 years of US data: best returns tend to follow periods of low returns or panic.
3. Big inflows into small-cap concentrated ETFs push prices up; later redemptions cause liquidity crises and sharp falls.
4. Rothschild idea: buy at maximum fear after a major bad event.

**B. Rules**

**Rule 53.1: Do not buy last year's best sector or fund**
- Type: investing
- Market: Sectors, mutual funds
- Timeframe: Annual
- Entry: Avoid the top sector/fund of the previous calendar year [test setting: compare with buying the 2nd-worst and the average]
- Stop: number not given
- Exit: [test setting: 12-month hold]
- Conditions: January rebalance
- Data needed: Annual sector/fund returns
- Testable: yes
- Claim: Performance chasing near peaks loses money
- Clarity: medium

**Rule 53.2: Buy the index after poor long-run returns**
- Type: investing
- Market: Equity index
- Timeframe: Multi-year
- Entry: Buy when trailing return is in the lowest group [test setting: 5-year return in bottom 20%]
- Stop: number not given
- Exit: [test setting: 5-10 years]
- Conditions: Panic or major bad event
- Data needed: Long index history
- Testable: yes
- Claim: 140 years of US data support it
- Clarity: medium

**Rule 53.3: Avoid small-cap funds with very large inflows**
- Type: investing
- Market: Small-cap funds/ETFs
- Timeframe: Months-years
- Entry: Avoid when inflow is extreme [test setting: top 10% vs AUM]
- Stop: number not given
- Exit: After outflows finish
- Conditions: Concentrated, illiquid holdings
- Data needed: AMFI flow data
- Testable: yes
- Claim: Redemptions cause sharp falls
- Clarity: medium


**C. Forecasts to track**

- None

**D. Comment**

Rule 3 fits India well: AMFI publishes monthly small-cap flows. Watch the time frame: rule 1 can conflict with 6-12 month sector momentum, which often works, so test 1-year and 3-5-year look-backs separately.

---

## Top 10 most promising rules

1. **Video 16 - Bollinger (5, 1.5) mean reversion** - Exact entry and exit, 500 claimed trades (largest sample here), and easy to copy on Nifty daily data.
2. **Video 4 - RSI(3) < 22 + rising 100 EMA + 1% below 10-day VWAP** - Fully coded with 215 claimed trades; needs a check that nearby settings also work.
3. **Video 52 - Breakout + OI build-up above max pain and the highest call strike** - Uses Indian option-chain data with a clear reason why price should move (call writers covering).
4. **Video 18 - 4-check range breakout (daily close, 2-3x volume, retest, exit if back inside)** - Simple scanner for all NSE stocks with a built-in false-breakout exit.
5. **Video 8 - Cut backtest Sharpe by about 44%** - Not a signal, but protects you from trusting every other claim in this packet.
6. **Video 43 - Wait for the first 20 EMA touch after RSI > 80 at a 52-week high** - Solves the "don't chase" problem with a measurable trigger and good reward-to-risk.
7. **Video 13 - Volatility breakout after a down day, 15-60 minutes** - Strong template with few parameters; suits Nifty, Bank Nifty and MCX crude.
8. **Video 45 - Gold outside day + 20-day MA reclaim** - Clear entry, stop and three targets on gold; test on many past outside days.
9. **Video 42 - Refining margin falls 50% and petrol 20%** - Unusual macro lead for inflation and Fed policy, with free data and 1-2 quarters of notice.
10. **Video 3 - 3-bar balance breakout with "don't fade a big move" filter** - Pure price rule, works on any liquid market, natural tight stop.

## CSV

```csv
packet,video_id,title,rule,type,market,timeframe,entry,stop,exit,conditions,data_needed,testable,claim,clarity
Packet_2026-12-12_07,2X2rFwCEhww,125: Are your trading strategies sick or healthy? [AUDIO ONLY],Pause a high-win-rate system when the rolling 10-trade win rate collapses,other,Any mean-reversion system,"Per trade, rolling 10 trades",Resume live entries when the paper-traded rolling win rate is back above threshold (notes say 50-60%),Pause new entries when wins in last 10 are below 5 (stricter version: below 4),Open positions exit by normal system rules,"System expected win rate about 75%; also test windows of 15, 20, 30",Full trade list incl. paper trades,yes,Pausing avoids out-of-sync losses,high
Packet_2026-12-12_07,2X2rFwCEhww,125: Are your trading strategies sick or healthy? [AUDIO ONLY],Stop new entries at 70% of max historical drawdown,other,Any high-frequency or mean-reversion system,Daily equity curve,Resume when drawdown recovers to less than 70% of historical max DD (track on paper equity),Equity drawdown reaches 70% of backtested max DD,Open trades exit by normal rules,Not for low-frequency trend systems,"Equity curve, backtest max DD",yes,Contains capital bleed before full max DD,high
Packet_2026-12-12_07,2X2rFwCEhww,125: Are your trading strategies sick or healthy? [AUDIO ONLY],Do not apply performance pauses to low-frequency trend following,other,Trend-following systems,Any,Take every system signal without pause,number not given,System rules,Low trade count trend system,"Trend system trade list, with and without pause",yes,Largest gains come at the turn out of deep drawdowns,medium
Packet_2026-12-12_07,3viQKqa6Xrk,"Academia Insights – Real Estate, Hedging & Risk Anomaly - Quantpedia Explains (Trading Strategies)","Select real estate on rental yield, not on expected price appreciation",investing,Real estate / REITs,Multi-year,Buy highest rental-yield assets [test setting: top 20-30% by net rental yield],number not given,Yield compresses significantly or fundamentals worsen; number not given,Compare net yield after costs,"Rental yield and price history, CPI",partly,Over 500 years returns come mostly from rent; price growth at best equals inflation,low
Packet_2026-12-12_07,3viQKqa6Xrk,"Academia Insights – Real Estate, Hedging & Risk Anomaly - Quantpedia Explains (Trading Strategies)",Dynamic currency hedge using carry + trend + value,macro,International portfolios / FX,[test setting: Monthly rebalance],"Hedge foreign exposure when carry favours it (high-rate home currency, e.g. NZD, AUD) and trend agrees; stay unhedged with a low-rate home currency (e.g. JPY)",number not given,Change the hedge when carry or trend signal reverses,"[test setting: Equal one-third weight for carry, 12-month momentum, PPP value]","Short rates, FX spot/forward, PPP",yes,Better than static hedging,medium
Packet_2026-12-12_07,3viQKqa6Xrk,"Academia Insights – Real Estate, Hedging & Risk Anomaly - Quantpedia Explains (Trading Strategies)",Avoid crowded high-beta mega-caps with heavy fund inflows,investing,Equities,3-5 years,Do not buy / underweight [test setting: top-quintile beta and top-quintile fund-ownership increase],number not given,Review at 3-5 year horizon,High beta plus large mutual-fund inflow,"Beta, quarterly mutual-fund holdings",yes,Such stocks underperform over 3-5 years,medium
Packet_2026-12-12_07,6w_omeCRtL0,"Linda Raschke - Mean Reversion, Trend Trading, and Breakouts",3-bar balance breakout,swing,"Futures, indices, liquid stocks",Daily (any bar timeframe),Buy stop above / sell stop below the 3-bar range when bar 3 high <= highest high and low >= lowest low of bars 1-2,Other side of the 3-bar range or breakout-bar extreme,Momentum divergence or touch of a moving average [test setting: 20 EMA],Range expansion on the breakout bar [test setting: range > average of last 3 bars],OHLC,yes,High probability of continuation,medium
Packet_2026-12-12_07,6w_omeCRtL0,"Linda Raschke - Mean Reversion, Trend Trading, and Breakouts",Pinball pullback buy in an uptrend,swing,"Futures, indices, stocks",Daily,"After 1-3 down bars, bar closes near its low [test setting: lowest 25% of range] but above 20 EMA; go long next session [test setting: above prior day high]",Below recent swing low or signal-bar low,Previous swing high or weakening momentum,Price above a rising 20-period EMA,OHLC,yes,Trend resumes after short pullback,medium
Packet_2026-12-12_07,6w_omeCRtL0,"Linda Raschke - Mean Reversion, Trend Trading, and Breakouts",No mean-reversion trade straight after a large standard-deviation move,swing,All,Daily,No entry until price consolidates [test setting: wait for 3 bars after a move > 2 SD],not applicable,not applicable,Apply as a filter on any fade system,"OHLC, 20-day SD",yes,Fading strong impulse moves fails,medium
Packet_2026-12-12_07,6w_omeCRtL0,"Linda Raschke - Mean Reversion, Trend Trading, and Breakouts",2-period ROC new extreme as trend-shift warning,swing,All,Daily,"When ROC(2) makes a new extreme [test setting: highest/lowest of 60 days], look for the first pullback in the new direction",number not given,number not given,After an opposite trend,OHLC,yes,Signals a radical supply-demand shift,low
Packet_2026-12-12_07,6w_omeCRtL0,"Linda Raschke - Mean Reversion, Trend Trading, and Breakouts",ATR / dollar-range position sizing with 2% cap,other,All,Per trade,Units = (account x risk up to 2%) / (stop distance x point value),Risk at most 2% of account,By strategy,Constant unit per account tier; step up as account grows,"ATR, contract value",yes,number not given,high
Packet_2026-12-12_07,8QmuOlOprO8,A QQQ Trading Strategy With a 3.94 Profit Factor,RSI(3) + rising EMA100 + 1% below 10-day VWAP dip buy,swing,QQQ (try Nifty 50 / Nifty Next 50 ETF),Daily,Next open when RSI(3) < 22 AND EMA100 today > EMA100 five days ago AND close <= 0.99 x 10-day rolling VWAP,number not given (no stop in source),RSI(3) > 55 [test setting: sell at next open],Long only; all 3 conditions on the same close,Daily OHLCV,yes,"215 trades, PF 3.94, win rate 78.6%, max DD about 10.9% (1999-Sept 2026)",high
Packet_2026-12-12_07,8gVGhaeDtwA,This Simple Triple RSI Strategy Won 88.9% of Its Trades,Triple RSI dip buy,swing,SPY (try Nifty 50),Daily,"Buy at close when RSI(5) < 30, RSI(5) has fallen 3 days in a row, previous RSI reading < 60, close > 200-day SMA",number not given (no stop in source),RSI(5) crosses above 50,"""Previous RSI"" is unclear: test both yesterday and 3 days ago",Daily OHLC,yes,"90 trades, 88.9% wins, avg +1.25%, PF 5.53, avg hold just under 5 days (Feb 1993-Sept 2026)",medium
Packet_2026-12-12_07,9_8VMOB-gzI,Trend Following 101 | Systematic Investor 195 | feat. Richard Brennan,Choose loose ATR stops by testing on about 30 synthetic histories,positional,Futures / trend following,Daily,System trend signal [test setting: 100-day breakout],"Initial stop = k x ATR, wide; k not given [test setting: test k = 3 to 8]","ATR trailing stop, loose; multiple not given","Pick the k that is stable over about 30 alternate histories, not the best single result","30-40 years OHLC, bootstrap/synthetic generator",yes,Loose stops avoid early stop-outs,medium
Packet_2026-12-12_07,9_8VMOB-gzI,Trend Following 101 | Systematic Investor 195 | feat. Richard Brennan,Validate a trend model on 30-40 years of unseen data,other,Trend models,Daily,Accept a model only if it holds on 30-40 years out-of-sample,not applicable,not applicable,Data must not have been used in design,Long price histories,yes,Shows true robustness and volatility,high
Packet_2026-12-12_07,LzbJJx2y98Y,"Buying Low, Selling High | Mark Whitmore",Staggered contrarian buying of deeply undervalued currencies,macro,FX basket (about 22 currencies),Review every 2 weeks; multi-year hold,Scale in when a currency is at an extreme discount to fair value [test setting: below PPP/REER fair value by > 20%],No fixed stop; controlled by leverage limits and re-checking the macro case,Trim as price returns towards fair value,Diversify across currencies; staged entries,"REER/PPP, FX spot, rates",partly,number not given,low
Packet_2026-12-12_07,LzbJJx2y98Y,"Buying Low, Selling High | Mark Whitmore",Two-weekly value rebalance,macro,FX or any asset basket,Every 2 weeks,Move profit from assets that rose into cheap assets that fell,number not given,Rebalance date,Only within assets still below fair value,"Prices, fair-value model",yes,Buy-low/sell-high rebalancing adds return,medium
Packet_2026-12-12_07,NW6Pgw4wOv4,In-Sample vs Out-Of-Sample Analysis of Trading Strategies - Quantpedia Explains (Trading Strategies),Cut every backtest Sharpe by about 44% before trusting it,other,All strategies,Any,Accept a strategy only if Sharpe x 0.56 still meets your target,not applicable,not applicable,Worst case use x 0.42 (58% decay),In-sample and out-of-sample Sharpe,yes,"Average decay 33-58%, about 43-44% in their database",high
Packet_2026-12-12_07,NW6Pgw4wOv4,In-Sample vs Out-Of-Sample Analysis of Trading Strategies - Quantpedia Explains (Trading Strategies),Equal-weight many uncorrelated strategies + momentum overlay,positional,Multi-strategy portfolio,Monthly,Start equal weight; overweight strategies with positive recent return [test setting: 12-month return > 0 and top half],number not given,Cut budget when strategy out-of-sample return or Sharpe deteriorates [test setting: 12-month return < 0],Pairwise correlation near zero,Daily returns of each strategy,yes,Lower volatility and less damage from decay,medium
Packet_2026-12-12_07,Qy_5SVuHmYI,Best ATR Strategy for Day trading Forex (ATR indicator Tutorial),Low-ATR breakout with Heikin Ashi direction,intraday,Forex (try Nifty/BankNifty futures),30 minute,"When ATR(14) is at a relative low [test setting: lowest 10% of last 100 bars], go long on [test setting: 2] consecutive green HA candles, short on red",1x ATR (alternative 0.5x),"Chandelier Stop trail or target; parameters not given [test setting: 22 bars, 3x ATR]",Example low ATR = 23 pips,Intraday OHLC,yes,Low volatility is followed by big breakout,medium
Packet_2026-12-12_07,Qy_5SVuHmYI,Best ATR Strategy for Day trading Forex (ATR indicator Tutorial),ATR-based stop distance,intraday,All,Any,Any signal,"0.5x, 1x or 2x ATR(14) by risk tolerance",Stop hit or strategy exit,Compare the three multiples,OHLC,yes,Better than fixed-point stops,high
Packet_2026-12-12_07,Qy_5SVuHmYI,Best ATR Strategy for Day trading Forex (ATR indicator Tutorial),Inverse-volatility position size,other,All,Per trade,Size = base size x (normal ATR / current ATR); ATR 3x higher means size one-third,not applicable,not applicable,Keeps rupee risk equal,ATR,yes,Equal risk per trade,high
Packet_2026-12-12_07,ReKJj9HM7uc,Choppiness Index Strategy (Backtest),Choppiness < 50 + RSI(2) < 20 dip buy,swing,SPY (try Nifty 50),Daily,Buy when Choppiness Index < 50 and RSI(2) < 20 [test setting: enter at close; CI length 14],number not given,"Close > previous day close, or after 5 trading days",CI period not given,Daily OHLC,yes,"Avg 0.64% per trade, 8% a year, risk-adjusted 52%, max DD 23%",medium
Packet_2026-12-12_07,TRHFVA-abnM,Why Is Gold Dropping When Central Banks Are Buying? (2027 Forecast Breakdown),Buy gold only after a 5-10% bounce from the macro floor,swing,"Gold (XAUUSD, MCX Gold)",Daily,Close 5% to 10% above the recent major low [test setting: lowest close of 60 days],Slightly below the floor; number not given,"Next major resistance or momentum exhaustion; $5,000 only in Scenario B",Do not buy directly at the floor,Daily gold OHLC,yes,5-10% bounce triggers momentum models and short covering,medium
Packet_2026-12-12_07,TRHFVA-abnM,Why Is Gold Dropping When Central Banks Are Buying? (2027 Forecast Breakdown),Do not hold leveraged gold longs as a hedge in a tech crash,macro,Gold vs Nasdaq,Daily,Cut gold longs / delay dip buying when Nasdaq is down about 15% [test setting: from 3-month high],number not given,Re-enter after margin-call selling ends [test setting: gold closes above its 20-day MA],"Broad crash, correlation rising towards 1","Gold, Nasdaq daily",yes,Gold is sold to meet margin calls,medium
Packet_2026-12-12_07,TRHFVA-abnM,Why Is Gold Dropping When Central Banks Are Buying? (2027 Forecast Breakdown),150-200 bps surprise Fed tightening = gold downside,macro,Gold,Event,Exit longs or short if unexpected hikes total 150-200 bps or more,Hawkish reversal or pause signal,"Gold below $3,500",Stagflation backdrop,"Fed decisions, rate futures",partly,"Gold can flush below $3,500",medium
Packet_2026-12-12_07,TRHFVA-abnM,Why Is Gold Dropping When Central Banks Are Buying? (2027 Forecast Breakdown),Do not use central-bank buying as a stop-loss for leveraged gold,futures,Gold futures/CFD,Any,Prefer unleveraged exposure; leverage must survive a 30-40% fall,Own account risk limit,number not given,Central banks have a 10-year horizon,Gold drawdown history,partly,30-40% drawdowns wipe out leveraged accounts,medium
Packet_2026-12-12_07,X424q0Dv_0g,043: How to create profitable breakout strategies - Tomas Nesnidal [AUDIO ONLY],Volatility breakout after a down day,intraday,"Index futures, crude, natural gas, soybeans (try Nifty, BankNifty, MCX crude)","15, 30 or 60 min; daily filter",Buy stop at today's open + k x ATR (or x yesterday's True Range); k not given [test setting: 0.4-0.8],Basic stop; number not given [test setting: 1x distance],A few minutes before session close,Previous day close < open; trade only high-volume hours,Intraday OHLCV,yes,Filter raises average trade and lowers DD,medium
Packet_2026-12-12_07,X424q0Dv_0g,043: How to create profitable breakout strategies - Tomas Nesnidal [AUDIO ONLY],6-7 day high/low breakout swing version,swing,Same,60 min with daily filter,Buy stop above highest high of past 6-7 days plus distance,number not given,"Fixed, % or ATR target, or trailing stop",Optional down-day filter,OHLC,yes,number not given,medium
Packet_2026-12-12_07,X424q0Dv_0g,043: How to create profitable breakout strategies - Tomas Nesnidal [AUDIO ONLY],Re-optimise breakout systems every 6-12 months,other,Automated systems,6-12 months,not applicable,not applicable,not applicable,Walk-forward test of 6 vs 12 months,"Parameter sets, price history",yes,Keeps system adapted,high
Packet_2026-12-12_07,Y17q4zYR-kA,FREE MONEY Dividend Arbitrage Strategy - The Stock Market Is HITTING NEW HIGHS,Dividend capture with protective put,options,US stocks (example MPW),Weeks,Buy shares weeks before the ex-date; buy puts near cost basis,Put strike limits the loss,"CORRECTED: hold through the close of the day before ex-date; sell on or after ex-date, never on the day before",Net result = dividend - price drop - put cost,"Dividend dates, option prices",yes,"""Free money"" arbitrage",medium
Packet_2026-12-12_07,Y17q4zYR-kA,FREE MONEY Dividend Arbitrage Strategy - The Stock Market Is HITTING NEW HIGHS,Covered call at breakout resistance after an earnings dip,options,Tesla / liquid F&O stocks,About 2-week option expiry,Buy shares on earnings dip (example 183); sell OTM call (example 226) when price reaches 210-215,number not given,Option expiry or assignment,Strike about 5-8% above price when sold,Option chain history,yes,Earns price gain plus premium,medium
Packet_2026-12-12_07,ZErni3FA24w,3 Bollinger Band Trading Strategies (+Backtest),"Optimised Bollinger mean reversion (5, 1.5)",swing,S&P 500 (try Nifty 50),Daily,Buy at close when close < SMA(5) - 1.5 x SD(5),number not given,Close > yesterday's high,Long only,Daily OHLC,yes,"9% a year, 500 trades, 76% wins, avg 0.5%, about 5-day hold, 25% time invested (since 1993)",high
Packet_2026-12-12_07,ZErni3FA24w,3 Bollinger Band Trading Strategies (+Backtest),Bollinger breakout trend following,positional,S&P 500,Daily,"Buy when close > upper band [test setting: SMA(10), 2 SD]",number not given,Close < lower band,Long only,Daily OHLC,yes,"81 trades, 4% a year, 26% max DD, 56% time invested (since 1960)",high
Packet_2026-12-12_07,ZErni3FA24w,3 Bollinger Band Trading Strategies (+Backtest),"Basic Bollinger mean reversion (10, 2) - negative result",swing,S&P 500,Daily,Close < SMA(10) - 2 x SD(10),number not given,Close crosses above SMA(10),"Use as a control test, not for trading",Daily OHLC,yes,"Poor, untradable equity curve",high
Packet_2026-12-12_07,a7g43SntgIo,Technical Analysis & Double Bottom Trading Strategy - Quantpedia Explains (Trading Strategies),Quantified double bottom on country ETFs,swing,Country ETFs (try Nifty sector indices/ETFs),Daily,"Limit buy at the double-bottom level when two local lows are 40-1,000 days apart and within 2% of each other",3% below entry,6% above entry,"Max 4 positions, 50% each, 200% total; a low counts only after 40 later days have passed",Daily OHLC,yes,number not given (win rate and return not in notes),high
Packet_2026-12-12_07,a7g43SntgIo,Technical Analysis & Double Bottom Trading Strategy - Quantpedia Explains (Trading Strategies),Mirror rule for double top,swing,Country ETFs,Daily,"Limit sell at double-top level when two local highs are 40-1,000 days apart and within 2%",3% above entry [test setting: mirrored],6% below entry [test setting: mirrored],Source quantifies the top pattern; stop/target stated only for bottoms,Daily OHLC,yes,number not given,medium
Packet_2026-12-12_07,aNgfxjRRwYI,"Fed Hike + FII U-Turn, Phir Bhi Nifty Box Mein Kyun? | Eternal Breakout, Canara Bank | Chart & Logic",4-check range breakout,swing,"Nifty stocks, indices",Daily,Buy at close when close > range high and volume >= 2x 50-day average (strong: 3x); variant B: buy the retest that holds,"Daily close back inside range, or breakout-candle low",Next resistance or target; number not given,Range at least about 1 month old (Eternal example),Daily OHLCV,yes,Filters false breakouts,high
Packet_2026-12-12_07,aNgfxjRRwYI,"Fed Hike + FII U-Turn, Phir Bhi Nifty Box Mein Kyun? | Eternal Breakout, Canara Bank | Chart & Logic",Nifty box trade,swing,Nifty 50,Daily,"Long on reversal candle near 25,840; or long on daily close above 26,150","Support trade: close below 25,840. Breakout trade: close below 26,140","Range trade: 26,150. Breakout target not given",No direction bet inside the box; VIX < 15 is not confirmation,"Nifty daily, VIX",yes,number not given,high
Packet_2026-12-12_07,aNgfxjRRwYI,"Fed Hike + FII U-Turn, Phir Bhi Nifty Box Mein Kyun? | Eternal Breakout, Canara Bank | Chart & Logic",Long PSU Banks in a rising-rate phase,positional,Nifty PSU Bank index,Monthly,Buy after a rate hike when credit growth is strong; numbers not given,number not given,number not given,Good asset quality,"PSU Bank index, repo rate, credit growth",partly,Margins expand with rising rates,low
Packet_2026-12-12_07,https://www.livemint.com/market/stock-market-news/us-fed-rate-hike-impact-us-stocks-remain-under-pressure-after-widely-expected-25-bps-rate-hike-11796837060781.html,US Fed rate hike impact: US stocks remain under pressure after widely expected 25-bps rate hike,US indices drift down after a fully priced hike,intraday,"S&P 500, Dow, Nasdaq futures",Announcement to session end,Short after the 25 bps announcement when > 90% was priced,Above pre-announcement session high,"End of session, or after a 0.20%-0.50% fall",Hawkish projections,"Fed dates, intraday futures, rate-futures probabilities",yes,"S&P -0.47%, Dow -0.38%, Nasdaq -0.20% (one event)",medium
Packet_2026-12-12_07,https://www.livemint.com/market/stock-market-news/us-fed-rate-hike-impact-us-stocks-remain-under-pressure-after-widely-expected-25-bps-rate-hike-11796837060781.html,US Fed rate hike impact: US stocks remain under pressure after widely expected 25-bps rate hike,Avoid rate-sensitive longs while war keeps energy inflation high,macro,Rate-sensitive sectors,Weeks-months,Underweight while crude stays elevated [test setting: Brent > 200-day average],number not given,Energy falls and the central bank confirms a cut,Geopolitical supply risk,"Brent, CPI, sector indices",partly,Blocks rate cuts,low
Packet_2026-12-12_07,https://www.livemint.com/market/stock-market-news/aurobindo-pharma-hcl-tech-acutaas-shares-top-3-stocks-to-buy-on-8-dec-check-expected-returns-stop-loss-target-price-11796659886806.html,"Aurobindo Pharma, HCL Tech, Acutaas shares: Top 3 stocks to buy on 8 Dec;check expected returns, stop loss, target price",20 DEMA bounce + all-time-high breakout (Aurobindo),swing,NSE stocks,Daily,"Close above prior swing/all-time high after touching 20 DEMA, high volume [test setting: >= 1.5x 20-day avg], RSI crosses its average; example 1,437","Below 20 DEMA; example 1,390","about +5%; example 1,510",RSI length not given [test setting: 14],Daily OHLCV,yes,5% expected return,high
Packet_2026-12-12_07,https://www.livemint.com/market/stock-market-news/aurobindo-pharma-hcl-tech-acutaas-shares-top-3-stocks-to-buy-on-8-dec-check-expected-returns-stop-loss-target-price-11796659886806.html,"Aurobindo Pharma, HCL Tech, Acutaas shares: Top 3 stocks to buy on 8 Dec;check expected returns, stop loss, target price",Marubozu range breakout near 52-week high (HCL Tech),swing,NSE stocks,Daily,"Close above range high with bullish Marubozu [test setting: body >= 90% of range], volume up, within [test setting: 5%] of 52-week high; example 1,512","Breakout level; example 1,470","about +5.8%; example 1,600",Sector outperforming,"Daily OHLCV, sector index",yes,5.8% upside,high
Packet_2026-12-12_07,https://www.livemint.com/market/stock-market-news/aurobindo-pharma-hcl-tech-acutaas-shares-top-3-stocks-to-buy-on-8-dec-check-expected-returns-stop-loss-target-price-11796659886806.html,"Aurobindo Pharma, HCL Tech, Acutaas shares: Top 3 stocks to buy on 8 Dec;check expected returns, stop loss, target price",20 DEMA dip buy in uptrend (Acutaas),swing,NSE stocks,Daily,"Buy near 20 DEMA when it has held repeatedly [test setting: >= 2 times in 60 days] and RSI is rising; example 4,337","Example 4,200 (about -3.2%)","about +6.1%; example 4,600",Structural uptrend,Daily OHLC,yes,6.1% return,high
Packet_2026-12-12_07,https://www.livemint.com/market/stock-market-news/aurobindo-pharma-hcl-tech-acutaas-shares-top-3-stocks-to-buy-on-8-dec-check-expected-returns-stop-loss-target-price-11796659886806.html,"Aurobindo Pharma, HCL Tech, Acutaas shares: Top 3 stocks to buy on 8 Dec;check expected returns, stop loss, target price","Bank Nifty hammer above 64,000",swing,Bank Nifty,Daily,"Long while holding above 64,000 after a daily hammer","63,750","64,500, then 65,000",After consolidation,Daily OHLC,yes,number not given,high
Packet_2026-12-12_07,https://www.livemint.com/market/stock-market-news/black-box-stock-jumps-15-on-massive-volume-spike-90-jump-in-2026-is-another-multibagger-run-coming-11796638173013.html,"Black Box stock jumps 15% on massive volume spike, 90% jump in 2026. Is another multibagger run coming?",Volume shock + earnings + backlog momentum,swing,NSE mid/small caps,Daily,Buy [test setting: next open] after a day of +15% or more with volume > 9x weekly average,number not given [test setting: low of the signal day],number not given [test setting: 20 and 60 trading days],Quarterly PAT growth > 30% YoY and order backlog growth > 80% YoY,"OHLCV, quarterly results, order book",yes,number not given,medium
Packet_2026-12-12_07,https://www.livemint.com/market/stock-market-news/stock-market-prediction-can-nifty-50-hit-a-record-high-in-december-5-triggers-what-investors-strategy-should-be-11795936033865.html,Stock market prediction: Can Nifty 50 hit a record high in December? 5 triggers | What investors’ strategy should be,Joint breakdown filter: Nifty and Bank Nifty together,positional,"Nifty 50, Bank Nifty",Daily,"Reduce longs when Nifty closes below 25,350 and Bank Nifty is below 62,200","Cancel if Nifty closes back above 25,800 (level not in the key points, may be added by the summariser)",Same as stop,Both indices must break,Daily index closes,yes,Deeper correction risk,high
Packet_2026-12-12_07,https://www.livemint.com/market/stock-market-news/stock-market-prediction-can-nifty-50-hit-a-record-high-in-december-5-triggers-what-investors-strategy-should-be-11795936033865.html,Stock market prediction: Can Nifty 50 hit a record high in December? 5 triggers | What investors’ strategy should be,"Nifty breakout above 25,900-26,100",swing,Nifty 50,Daily,"Daily close above 26,100 with broad volume","25,400-25,330",Trail; target not given,Broad participation,"Daily OHLC, breadth",yes,number not given,medium
Packet_2026-12-12_07,https://www.livemint.com/market/stock-market-news/stock-market-prediction-can-nifty-50-hit-a-record-high-in-december-5-triggers-what-investors-strategy-should-be-11795936033865.html,Stock market prediction: Can Nifty 50 hit a record high in December? 5 triggers | What investors’ strategy should be,"Rotate to Capital Market and Defence, underweight Metals, IT, FMCG",positional,NSE sectors,Weeks,"Buy during Nifty consolidation below 25,900-26,100",Individual trailing stop; number not given,Sector momentum slows,December 2026 view,Sector indices,partly,number not given,low
Packet_2026-12-12_07,https://economictimes.indiatimes.com/markets/forex/forex-news/outsized-rbi-rate-hike-helps-indian-rupee-hold-ground-in-face-of-firmer-dollar/articleshow/136449679.cms,Outsized RBI rate hike helps Indian rupee hold ground in face of firmer dollar,Long USD/INR forward premium after a bigger-than-expected RBI hike,macro,USD/INR forwards/futures,1-4 weeks,Right after a surprise 50 bps hike,RBI turns dovish or signals a pause,"Repricing complete, 1-4 weeks",Hike larger than consensus,"Forward premium, RBI dates, consensus",partly,Premiums rose immediately,medium
Packet_2026-12-12_07,https://economictimes.indiatimes.com/markets/forex/forex-news/outsized-rbi-rate-hike-helps-indian-rupee-hold-ground-in-face-of-firmer-dollar/articleshow/136449679.cms,Outsized RBI rate hike helps Indian rupee hold ground in face of firmer dollar,Short bonds on an open-ended outsized hike,macro,India G-Sec,Days-weeks,After a 50 bps hike with open-ended guidance,Yield falls below pre-policy level,Yield target hit or stance turns neutral; number not given,Surprise hike,"10-year yield, policy dates",yes,Yields rose immediately,medium
Packet_2026-12-12_07,https://economictimes.indiatimes.com/markets/forex/forex-news/outsized-rbi-rate-hike-helps-indian-rupee-hold-ground-in-face-of-firmer-dollar/articleshow/136449679.cms,Outsized RBI rate hike helps Indian rupee hold ground in face of firmer dollar,India as a hedge against a global AI sell-off,positional,Nifty vs Nasdaq,Days-weeks,Buy Nifty on the first dip when global AI/tech is selling off [test setting: Nasdaq 5-day return < -4%],Below key daily support; number not given [test setting: 20-day low],Global tech rebounds,Low AI exposure in India,"Nifty, Nasdaq, FII flows",yes,FIIs rotated to India,medium
Packet_2026-12-12_07,https://economictimes.indiatimes.com/markets/forex/forex-news/outsized-rbi-rate-hike-helps-indian-rupee-hold-ground-in-face-of-firmer-dollar/articleshow/136449679.cms,Outsized RBI rate hike helps Indian rupee hold ground in face of firmer dollar,Long dollar index on strong US payrolls,intraday,DXY,Minutes-days,"Actual payrolls clearly above consensus (example above 90,000) [test setting: by > 50,000]",Low of the 5-minute release candle,Break above the 21-month high or resistance,Market is pricing Fed hikes,"NFP actual/consensus, intraday DXY",yes,Strong data lifts hike bets and the dollar,medium
Packet_2026-12-12_07,https://www.cnbctv18.com/market/stocks/nifty-500-stocks-share-price-iex-ola-electric-ireda-kaynes-technology-engineers-india-welspun-corp-20047938.htm,Nifty 500: IEX rises 4% as November power volumes jump 19%; Kaynes falls 4.8% after Thursday's rally,IEX monthly-volume momentum,intraday,IEX,Day of business update (early each month),Buy at open if monthly traded volume growth > 15% YoY and stock volume > 2x 10-day average,number not given,+3-4% or session end,Volume check needs a same-time-of-day comparison,"IEX monthly volume, OHLCV",yes,+4.24% on +19.3% volume growth,medium
Packet_2026-12-12_07,https://www.cnbctv18.com/market/stocks/nifty-500-stocks-share-price-iex-ola-electric-ireda-kaynes-technology-engineers-india-welspun-corp-20047938.htm,Nifty 500: IEX rises 4% as November power volumes jump 19%; Kaynes falls 4.8% after Thursday's rally,Fade a 7% day near the 52-week extreme,intraday,NSE stocks,1 day,Short/exit at next open if previous day was +7% or more and price is within 5% of the 52-week high,number not given [test setting: 1.5% above entry],4-5% fall or end of day,First confirm the 52-week level (see comment),Daily/intraday OHLC,yes,Kaynes -4.8% next morning,low
Packet_2026-12-12_07,https://www.cnbctv18.com/market/market-correction-rate-hikes-growth-earnings-outlook-chola-securities-dharmesh-kant-alpha-article-20049343.htm,"Nifty at 25,000 or below may offer selective buying opportunities: Chola Securities","Selective buying at Nifty 25,000 or lower",positional,Nifty / large caps,Weeks-months,"Nifty <= 25,000 during the hiking cycle",number not given,number not given,Select stocks; no blanket buying,Nifty daily,yes,50 bps (2018): -14%; 250 bps (2022-23): first -6.5%,medium
Packet_2026-12-12_07,https://www.cnbctv18.com/market/market-correction-rate-hikes-growth-earnings-outlook-chola-securities-dharmesh-kant-alpha-article-20049343.htm,"Nifty at 25,000 or below may offer selective buying opportunities: Chola Securities","Book bank profits around Q3 results, before Q4",positional,Bank Nifty / banks,Jan-Feb 2027,Exit longs when Q3 FY27 results show NIM +10-20 bps,not applicable,Exit itself,"Q4 expected: higher provisions, slower growth","Bank results, NIM",yes,"NIM +10-20 bps in Q3, stress in Q4",high
Packet_2026-12-12_07,https://www.cnbctv18.com/market/market-correction-rate-hikes-growth-earnings-outlook-chola-securities-dharmesh-kant-alpha-article-20049343.htm,"Nifty at 25,000 or below may offer selective buying opportunities: Chola Securities",Buy Defence and Infra on down days in a sideways market,swing,"Nifty Defence, Infra",Daily,Buy at close on a red day [test setting: index -1% or more] while Nifty is in consolidation,number not given,number not given [test setting: 5-10 days],Nifty in range,Sector index OHLC,yes,number not given,medium
Packet_2026-12-12_07,https://www.cnbctv18.com/market/market-correction-rate-hikes-growth-earnings-outlook-chola-securities-dharmesh-kant-alpha-article-20049343.htm,"Nifty at 25,000 or below may offer selective buying opportunities: Chola Securities",Fertiliser subsidy-news trade,swing,Fertiliser stocks,1-2 days,Buy on news of higher government subsidy,number not given,Within 1-2 days,Low rain may limit real demand,"News dates, OHLC",yes,number not given,medium
Packet_2026-12-12_07,https://www.cnbctv18.com/market/market-correction-rate-hikes-growth-earnings-outlook-chola-securities-dharmesh-kant-alpha-article-20049343.htm,"Nifty at 25,000 or below may offer selective buying opportunities: Chola Securities",Avoid Realty while CPI stays near 6%,positional,Nifty Realty,About 2 quarters,Underweight while CPI is about 6%,number not given,[test setting: CPI < 5%],Rate-hike phase,"CPI, Realty index",yes,number not given,medium
Packet_2026-12-12_07,https://economictimes.indiatimes.com/markets/stocks/news/rbi-likely-to-raise-rates-by-50-bps-in-december-policy-sbi-research/articleshow/136263746.cms,RBI likely to raise rates by 50 bps in December policy: SBI Research,Cut bond duration on an early-cycle 50 bps hike,macro,India G-Sec / debt funds,Weeks,Shift to short duration after a 50 bps hike early in the cycle with no crisis,Yields start falling despite the hike,Yields stabilise after pricing the terminal rate,"Non-crisis, start of cycle","10-year yield, RBI history",partly,Sharp initial yield spike,medium
Packet_2026-12-12_07,https://economictimes.indiatimes.com/markets/stocks/news/rbi-likely-to-raise-rates-by-50-bps-in-december-policy-sbi-research/articleshow/136263746.cms,RBI likely to raise rates by 50 bps in December policy: SBI Research,Rotate from equity to short/medium debt after a jumbo hike,investing,Equity vs debt,Months,Trim equity on a 50 bps hike announcement,Equity makes new all-time highs and FII equity inflow beats debt inflow,Stance becomes neutral or inflation peaks,Fast EBLR transmission,"Flows, Nifty, debt index",yes,Debt flows outpace equity flows,medium
Packet_2026-12-12_07,https://economictimes.indiatimes.com/markets/forex/forex-news/rupee-inches-higher-as-fed-rate-hike-bets-cool-traders-cite-muted-flows/articleshow/136516451.cms,"Rupee inches higher as Fed rate hike bets cool, traders cite muted flows",Trade the 91.50-93.50 USD/INR range,swing,USD/INR futures,Daily,Buy USD near 91.50; sell USD near 93.50,Outside the range with a buffer; number not given [test setting: 0.25 rupee],Opposite side of range,Refiner dollar demand back; equity inflow slow,USD/INR daily,yes,number not given,medium
Packet_2026-12-12_07,https://thedailybrief.zerodha.com/p/weekly-tidbits-13,Weekly Tidbits #13,Short/hedge a founder-led mega-cap after a sudden CEO exit,swing,Mega-caps,Days-months,Next session after sudden CEO resignation or scandal,Above the pre-event high,Permanent CEO named and earnings stable,No succession plan,"Event dates, price, PE",partly,PE multiple compresses,medium
Packet_2026-12-12_07,https://thedailybrief.zerodha.com/p/weekly-tidbits-13,Weekly Tidbits #13,Buy domestic recyclers after a scrap export ban + subsidy,positional,Battery/metal recyclers (India),Months,"After export-ban notification and capex support (Rs 1,500 crore)",Policy reversed,Recycling overcapacity or raw-material price converges to global price,Avoid pure exporters,"Policy dates, stock list",partly,"Cheaper raw material, better margins",medium
Packet_2026-12-12_07,https://thedailybrief.zerodha.com/p/weekly-tidbits-13,Weekly Tidbits #13,Buy local makers on an anti-dumping recommendation,swing,Indian rubber/glove makers,Weeks,Right after the trade-remedy recommendation,Finance Ministry rejects the duty,Gazette notification or +15-20% (number probably added by the summariser),Product is a large share of sales [test setting: > 25%],"DGTR dates, OHLC",yes,Better pricing power,high
Packet_2026-12-12_07,https://thedailybrief.zerodha.com/p/weekly-tidbits-13,Weekly Tidbits #13,Shared deepwater infrastructure re-rates partners,investing,"Reliance, ONGC",Years,On signing of a formal agreement,Talks collapse,Gas production starts or peak guidance,Marginal fields near the hub,"Deal news, gas prices",no,Makes small fields viable,low
Packet_2026-12-12_07,https://www.livemint.com/market/stock-market-news/niit-learning-systems-shares-hit-20-upper-circuit-on-first-ever-buyback-announcement-up-30-in-2-week-whats-ahead-11796802910799.html,"NIIT Learning Systems shares hit 20% upper circuit on first-ever buyback announcement, up 30% in 2-week| What's ahead?",Treat as pullback until resistance breaks,swing,NSE stocks,Daily,"Price above EMA20 and EMA50, DI+ > DI-, but below EMA100 and EMA200: buy only on a decisive close above resistance (example 220-225) [test setting: > 1% above]",number not given [test setting: close below EMA20],number not given,Example NIIT Learning Systems,"Daily OHLC, ADX/DI",yes,number not given,medium
Packet_2026-12-12_07,https://www.livemint.com/market/stock-market-news/niit-learning-systems-shares-hit-20-upper-circuit-on-first-ever-buyback-announcement-up-30-in-2-week-whats-ahead-11796802910799.html,"NIIT Learning Systems shares hit 20% upper circuit on first-ever buyback announcement, up 30% in 2-week| What's ahead?",First-ever buyback announcement momentum,swing,NSE stocks,Days,"Buy on the announcement day or follow-through; if locked in upper circuit, [test setting: next tradable open]",number not given,number not given [test setting: board-meeting day or 10 days],First buyback ever,"Exchange filings, OHLC",yes,"+20% on day, +30% in 2 weeks",medium
Packet_2026-12-12_07,https://www.livemint.com/market/stock-market-news/stock-market-outlook-today-7-dec-sensex-nifty-prediction-djia-s-p-nasdaq-gift-nifty-kospi-nikkei-taiwan-cues-11796603620913.html,"Stock market outlook today, 7 Dec:Sensex, Nifty prediction-DJIA, S&P, NASDAQ, GIFT Nifty, Kospi, Nikkei, Taiwan cues","Short Nifty below 25,500",swing,Nifty 50,Daily,"Sustained break below 25,500 [test setting: daily close]","Above 25,860","25,300 (20 EMA), then 25,200-25,150",number not given,Nifty daily,yes,number not given,high
Packet_2026-12-12_07,https://www.livemint.com/market/stock-market-news/stock-market-outlook-today-7-dec-sensex-nifty-prediction-djia-s-p-nasdaq-gift-nifty-kospi-nikkei-taiwan-cues-11796603620913.html,"Stock market outlook today, 7 Dec:Sensex, Nifty prediction-DJIA, S&P, NASDAQ, GIFT Nifty, Kospi, Nikkei, Taiwan cues",Long Nifty above the bearish gap,swing,Nifty 50,Daily,"Sustained break above 25,860 [test setting: daily close]","Below 25,500","26,000","Gap 25,810-25,860 filled",Nifty daily,yes,number not given,high
Packet_2026-12-12_07,https://www.livemint.com/market/stock-market-news/stock-market-outlook-today-7-dec-sensex-nifty-prediction-djia-s-p-nasdaq-gift-nifty-kospi-nikkei-taiwan-cues-11796603620913.html,"Stock market outlook today, 7 Dec:Sensex, Nifty prediction-DJIA, S&P, NASDAQ, GIFT Nifty, Kospi, Nikkei, Taiwan cues","Long Sensex above 84,500",swing,Sensex,Daily/hourly,"Sustained move above 84,500","Below 83,500 (highest Put OI)",number not given,"PCR 0.87; highest Call OI 84,000","Sensex, OI",yes,number not given,medium
Packet_2026-12-12_07,https://www.livemint.com/market/stock-market-news/stock-market-outlook-today-7-dec-sensex-nifty-prediction-djia-s-p-nasdaq-gift-nifty-kospi-nikkei-taiwan-cues-11796603620913.html,"Stock market outlook today, 7 Dec:Sensex, Nifty prediction-DJIA, S&P, NASDAQ, GIFT Nifty, Kospi, Nikkei, Taiwan cues","Long Nifty above 26,300",positional,Nifty 50,Daily,"Daily close above 26,300","Below 25,000-25,300",number not given,Broad strength,Nifty daily,yes,number not given,medium
Packet_2026-12-12_07,https://www.cnbctv18.com/market/stock-market-live-updates-sensex-nifty-50-today-new-cas-rules-midcaps-banks-glenmark-drl-ioc-spicejet-adani-gold-share-price-liveblog-20049245.htm,"Sensex Today | Stock Market LIVE Updates: Nifty looks for support at 25,750; Dr Reddy's at record high",Nifty IT vs Kospi inverse signal,swing,Nifty IT,Daily,Reduce or short IT when Kospi rallies strongly and IT is expensive [test setting: Kospi 5-day > +4%]; buy IT when Kospi falls sharply,3% above entry for shorts (probably added by the summariser),IT valuation normalises versus Kospi,Correlation must still be negative [test setting: 60-day < -0.2],"Nifty IT, Kospi daily",yes,Strong negative correlation,medium
Packet_2026-12-12_07,https://www.cnbctv18.com/market/stock-market-live-updates-sensex-nifty-50-today-new-cas-rules-midcaps-banks-glenmark-drl-ioc-spicejet-adani-gold-share-price-liveblog-20049245.htm,"Sensex Today | Stock Market LIVE Updates: Nifty looks for support at 25,750; Dr Reddy's at record high",Buy NBFC on a multi-parameter guidance raise,swing,Large NBFCs (Bajaj Finance),Weeks-quarters,Close of guidance day,5% below entry or prior low (probably added),Next results miss guidance,"AUM, PAT, ROE raised and credit cost cut together","Filings, OHLC",yes,+2% from day's low,medium
Packet_2026-12-12_07,https://www.cnbctv18.com/market/stock-market-live-updates-sensex-nifty-50-today-new-cas-rules-midcaps-banks-glenmark-drl-ioc-spicejet-adani-gold-share-price-liveblog-20049245.htm,"Sensex Today | Stock Market LIVE Updates: Nifty looks for support at 25,750; Dr Reddy's at record high",Gold-loan NBFC follows gold,swing,"Muthoot, Manappuram",Daily,Buy when MCX Gold gains > 1% in a day,2% below entry,+3-5% or gold reverses,Thresholds probably added by the summariser,"MCX gold, stock OHLC",yes,+2% with gold,medium
Packet_2026-12-12_07,https://www.cnbctv18.com/market/stock-market-live-updates-sensex-nifty-50-today-new-cas-rules-midcaps-banks-glenmark-drl-ioc-spicejet-adani-gold-share-price-liveblog-20049245.htm,"Sensex Today | Stock Market LIVE Updates: Nifty looks for support at 25,750; Dr Reddy's at record high",US FDA approval gap-up,swing,Indian pharma,Daily/15 min,Break of first 15-minute high after gap-up,Low of gap-up candle,+5-8% or close below 5 EMA,52-week high and volume > 2x 10-day average,"FDA dates, intraday OHLCV",yes,+4% on approval,high
Packet_2026-12-12_07,https://www.cnbctv18.com/market/stock-market-live-updates-sensex-nifty-50-today-new-cas-rules-midcaps-banks-glenmark-drl-ioc-spicejet-adani-gold-share-price-liveblog-20049245.htm,"Sensex Today | Stock Market LIVE Updates: Nifty looks for support at 25,750; Dr Reddy's at record high",Overweight chemicals after a long capex cycle,investing,Specialty chemicals,Years,Buy leaders with a positive earnings turn after 6-7 years of capex digestion,15% trailing (probably added),Growth below 10% (probably added),Clear business model,"Results, capex",partly,Sector revival,low
Packet_2026-12-12_07,https://www.cnbctv18.com/market/stock-market-live-updates-sensex-nifty-50-today-new-cas-rules-midcaps-banks-glenmark-drl-ioc-spicejet-adani-gold-share-price-liveblog-20049245.htm,"Sensex Today | Stock Market LIVE Updates: Nifty looks for support at 25,750; Dr Reddy's at record high",Long Nifty on falling Brent,positional,Nifty 50,2 weeks+,Buy when Brent falls > 5% in 2 weeks,3% trailing,Brent rises > 8% from swing low,Thresholds probably added by the summariser,"Brent, Nifty daily",yes,Biggest positive trigger for India,medium
Packet_2026-12-12_07,https://www.cnbctv18.com/videos/market/nomura-nifty-target-28000-upside-saion-mukherjee-20050442.htm,"Nomura sets Nifty target of 28,000, sees 10% upside over next year","Auto-ancillary exporters for Nomura's 28,000 view",investing,NSE auto ancillaries,1 year,Buy at current level,number not given,"Nifty 28,000",Export share high [test setting: > 30% of sales],"Export revenue, prices",partly,9-10% index upside,low
Packet_2026-12-12_07,https://www.cnbctv18.com/videos/market/nomura-nifty-target-28000-upside-saion-mukherjee-20050442.htm,"Nomura sets Nifty target of 28,000, sees 10% upside over next year",Hold airlines while aircraft supply is tight,investing,Airline stocks,Quarters,Delivery delays and limited fleet growth confirmed [test setting: industry seat growth < passenger growth],number not given,Fleet supply normalises,Also check ATF price,"DGCA traffic, fleet, ATF",partly,Supply shortage lifts yields,medium
Packet_2026-12-12_07,https://www.cnbctv18.com/videos/market/nomura-nifty-target-28000-upside-saion-mukherjee-20050442.htm,"Nomura sets Nifty target of 28,000, sees 10% upside over next year","Buy large-cap dips, limit mid-caps",positional,Nifty vs Midcap,Weeks,Buy Nifty on a correction; number not given [test setting: -5% from high],number not given,number not given,Lower mid-cap weight,Index data,yes,number not given,low
Packet_2026-12-12_07,https://www.cnbctv18.com/videos/market/nomura-nifty-target-28000-upside-saion-mukherjee-20050442.htm,"Nomura sets Nifty target of 28,000, sees 10% upside over next year",Prefer CDMO and hotels over broad IT,investing,"Pharma CDMO, hotels, IT",Quarters,Buy when CDMO orders and hotel RevPAR are strong,number not given,number not given,Selective IT only,"Order book, RevPAR",partly,number not given,low
Packet_2026-12-12_07,https://www.cnbctv18.com/videos/market/nomura-nifty-target-28000-upside-saion-mukherjee-20050442.htm,"Nomura sets Nifty target of 28,000, sees 10% upside over next year",Overweight India when global AI stocks weaken,positional,Nifty vs Nasdaq,Weeks-months,Global AI giants pull back and AI capex signals slow [test setting: Nasdaq < 50-day MA],number not given,[test setting: Nasdaq back above 50-day MA],See also Video 23,"Nifty, Nasdaq",yes,India outperforms global peers,medium
Packet_2026-12-12_07,https://economictimes.indiatimes.com/markets/bonds/india-bonds-track-treasuries-higher-rbi-cash-infusion-bets-rise/articleshow/136529800.cms,"India bonds track Treasuries higher, RBI cash infusion bets rise",Long G-Secs on expected Q4 liquidity infusion,macro,10-year G-Sec / gilt funds,Jan-Mar 2027,Call rate trades above repo and RBI signals liquidity support,Yield rises 15 bps,OMO done or yield falls 15-20 bps,15-20 bps levels probably added by the summariser,"WACR, repo, OMO calendar, yield",yes,Infusion lowers yields,medium
Packet_2026-12-12_07,https://economictimes.indiatimes.com/markets/bonds/india-bonds-track-treasuries-higher-rbi-cash-infusion-bets-rise/articleshow/136529800.cms,"India bonds track Treasuries higher, RBI cash infusion bets rise",Pay fixed 1-year/2-year OIS after a hawkish 50 bps hike,macro,India OIS,Weeks,After a 50 bps hike if another 50 bps is possible,RBI turns dovish,Cycle pauses,Institutional product,"OIS rates, RBI",yes,Paying interest seen after policy,medium
Packet_2026-12-12_07,https://www.livemint.com/market/stock-market-news/us-fed-meeting-25-bps-rate-hike-decision-impact-on-gold-silver-rates-check-latest-price-movement-11796844456709.html,"US Fed meeting 25 bps rate hike decision impact on gold, silver rates - check latest price movement",No fresh gold/silver longs right after a hawkish Fed,intraday,"Gold, silver",FOMC day,Stay out or exit longs when a hike comes with higher dot plot and inflation forecast,number not given,number not given [test setting: next day close],"+25 bps, +50-75 bps projected, core PCE up","Fed projections, intraday gold",yes,"Gold -0.8%, silver -0.25%",medium
Packet_2026-12-12_07,https://www.cnbctv18.com/market/rupee-falls-3-paise-to-close-at-93-against-us-dollar-after-rbi-policy-decision-20048625.htm,Rupee falls 3 paise to close at 93 against US dollar after RBI policy decision,RBI hike does not lift the rupee when the dollar is strong,macro,USD/INR,Policy day,Hold/buy USD/INR on policy day when DXY > 105 and importer demand is high,Intraday low (example 92.76),DXY < 104 or intraday support breaks,Even with +50 bps,"USD/INR, DXY, RBI dates",yes,USD/INR closed 93.00 (+3 paise),medium
Packet_2026-12-12_07,https://www.cnbctv18.com/market/rupee-falls-3-paise-to-close-at-93-against-us-dollar-after-rbi-policy-decision-20048625.htm,Rupee falls 3 paise to close at 93 against US dollar after RBI policy decision,Stay long Nifty when RBI hikes but raises GDP forecast,swing,"Nifty, Sensex",Policy day,Long when GDP forecast is raised (7.1% to 7.5%),Policy-day low,Close below policy-day low or next-day reversal,Even with FII selling,"RBI projections, Nifty",yes,Nifty +50.40 that day,low
Packet_2026-12-12_07,https://www.livemint.com/market/stock-market-news/rbi-mpc-meeting-rbi-raises-repo-rate-by-50-bps-to-6-second-straight-hike-announced-by-governor-sanjay-malhotra-11796355957851.html,RBI MPC meeting rate hike decision today: Bad news for loan borrowers; 50 bps announced by Guv Sanjay Malhotra in speech,Underweight retail lenders when CPI forecast is above 6% and repo rises,positional,"Retail NBFCs, floating-rate lenders",2-3 quarters,CPI projection > 6% and repo raised to 6.00%,number not given,CPI < 5%,Watch credit-growth slowdown,"RBI forecasts, credit data, NBFC index",yes,Credit growth slows,medium
Packet_2026-12-12_07,https://www.cnbctv18.com/photos/market/market-pulse-key-triggers-to-watch-before-the-december-8-trading-session-20049961.htm,Market Pulse: Key triggers to watch before the December 8 trading session,Commodity-business sale to become pure specialty,investing,Specialty chemicals,Months,Buy a base or breakout after the announcement,5% below announcement-day low,Valuation target or specialty margins fall,Commodity unit > 70% of revenue; buyer is promoter - check fairness,"Filings, segment results",partly,"Value unlocking, less debt",low
Packet_2026-12-12_07,https://www.cnbctv18.com/photos/market/market-pulse-key-triggers-to-watch-before-the-december-8-trading-session-20049961.htm,Market Pulse: Key triggers to watch before the December 8 trading session,Buy hospital chain near the preferential-issue price,investing,Hospitals (Fortis),Years,Pullback to or breakout from the issue price (example 850),15% below issue price (probably added by the summariser),EBITDA margin expansion fails,Acquires > 90% stake; promoter puts in cash,"Filings, OHLC",partly,Network growth and synergy,medium
Packet_2026-12-12_07,https://www.cnbctv18.com/photos/market/market-pulse-key-triggers-to-watch-before-the-december-8-trading-session-20049961.htm,Market Pulse: Key triggers to watch before the December 8 trading session,Upstream long when Brent holds above $92,swing,"ONGC, Oil India; avoid OMCs, paints, chemicals",Daily,Brent sustains above $92 [test setting: 2 closes],Brent closes below $88,Brent < $85 or conflict eases,Supply attack in Gulf shipping hubs,"Brent, stock OHLC",yes,number not given,high
Packet_2026-12-12_07,https://www.livemint.com/market/stock-market-news/stock-market-outlook-today-4-dec-sensex-nifty-prediction-djia-s-p-nasdaq-gift-nifty-kospi-nikkei-taiwan-cues-11796346634573.html,"Stock market outlook today, 4 Dec:Sensex, Nifty prediction-DJIA, S&P, NASDAQ, GIFT Nifty, Kospi, Nikkei, Taiwan cues","Short Nifty below 25,500 (tight stop version)",swing,Nifty 50,Daily,"Decisive break below 25,500 [test setting: daily close]","Sustained move back above 25,500; buffer not given [test setting: 60 points]","20-DEMA, 25,250-25,200",number not given,Nifty daily,yes,number not given,high
Packet_2026-12-12_07,https://www.livemint.com/market/stock-market-news/stock-market-outlook-today-4-dec-sensex-nifty-prediction-djia-s-p-nasdaq-gift-nifty-kospi-nikkei-taiwan-cues-11796346634573.html,"Stock market outlook today, 4 Dec:Sensex, Nifty prediction-DJIA, S&P, NASDAQ, GIFT Nifty, Kospi, Nikkei, Taiwan cues","Long Nifty above 25,860",swing,Nifty 50,Daily,"Sustained close above 25,860","Close below 25,810","26,000",Bearish gap fully filled,Nifty daily,yes,number not given,high
Packet_2026-12-12_07,https://www.livemint.com/market/stock-market-news/stock-market-outlook-today-4-dec-sensex-nifty-prediction-djia-s-p-nasdaq-gift-nifty-kospi-nikkei-taiwan-cues-11796346634573.html,"Stock market outlook today, 4 Dec:Sensex, Nifty prediction-DJIA, S&P, NASDAQ, GIFT Nifty, Kospi, Nikkei, Taiwan cues",RSI below its own average = weakening momentum,swing,Indices,Daily,Avoid new longs when RSI(14) < its moving average (61.53 vs 72.91) even above all DMAs,number not given,RSI crosses back above its average,MA length not given [test setting: 14],Daily OHLC,yes,Signals loss of momentum,medium
Packet_2026-12-12_07,https://www.cnbctv18.com/videos/market/market-outlook-inflation-rate-hikes-bank-stocks-dharmesh-kant-20049377.htm,"Book profits in banks; defence and infrastructure offer opportunities, says Dharmesh Kant",Rotate from banks to Defence and Infra,positional,NSE sectors,Months,"Buy Defence/Infra when rates are high, inflation sticky and margins under pressure",number not given,Book profit in banks,Same view as Video 25,"Sector indices, CPI, repo",partly,number not given,medium
Packet_2026-12-12_07,https://www.cnbctv18.com/videos/market/market-outlook-inflation-rate-hikes-bank-stocks-dharmesh-kant-20049377.htm,"Book profits in banks; defence and infrastructure offer opportunities, says Dharmesh Kant",Textile exporters tied to global e-commerce,investing,Textile exporters,To 2030,Buy exporters with e-commerce partnerships [test setting: export share > 50%],number not given,2030 or export target met,Check US tariff risk,"Export data, filings",partly,Amazon $80 billion target by 2030,low
Packet_2026-12-12_07,https://www.livemint.com/market/stock-market-news/us-fed-meeting-december-2026-heres-date-time-expectations-where-to-watch-upcoming-kevin-warshs-policy-announcement-11796741960475.html,"US Fed meeting December 2026: Here's date, time, expectations, where to watch upcoming Kevin Warsh's policy announcement",Refining-margin crash as a lead for lower inflation,macro,"US rates, bonds, gold",1-2 quarters,Refining margin down >= 50% (68 to 33) and petrol down >= 20% (4.48 to 3.50) within 2-3 months,Crude supply shock or margins spike again,Central bank officially pauses or cuts; inflation near target,Favourable base effects,"Crack spreads, petrol price, CPI",yes,Lower Q1 inflation and Fed pause,high
Packet_2026-12-12_07,https://www.livemint.com/market/stock-market-news/us-fed-meeting-december-2026-heres-date-time-expectations-where-to-watch-upcoming-kevin-warshs-policy-announcement-11796741960475.html,"US Fed meeting December 2026: Here's date, time, expectations, where to watch upcoming Kevin Warsh's policy announcement",Behind-the-curve hedge,macro,Risk assets,Over 2-3 Fed meetings,Hedge equities when 2Y and 10Y both rise > 100 bps while the Fed holds,Yields fall back below breakout level,Central bank catches up or yields normalise,Policy rate unchanged,"2Y, 10Y, Fed funds",yes,Leads to aggressive hikes and volatility,high
Packet_2026-12-12_07,https://www.livemint.com/market/stock-market-news/us-fed-meeting-december-2026-heres-date-time-expectations-where-to-watch-upcoming-kevin-warshs-policy-announcement-11796741960475.html,"US Fed meeting December 2026: Here's date, time, expectations, where to watch upcoming Kevin Warsh's policy announcement",Flat dot plot = end of tightening,macro,"Rates, equities, gold",FOMC quarterly,Median next-year dot within [test setting: 10 bps] of the current rate,number not given,number not given,Example about 4.1%,Fed dot plot,yes,Confirms last stage of hikes,medium
Packet_2026-12-12_07,https://www.livemint.com/market/stock-market-news/multibagger-stock-cupid-touches-52-week-high-soars-331-in-2026-gives-21-000-returns-in-5-years-key-levels-to-watch-11796626845918.html,"Multibagger stock Cupid touches 52-week high, soars 331% in 2026, gives 21,000% returns in 5 years | Key levels to watch",Cupid buy-on-dip,swing,Cupid (NSE),Daily,Buy 393.30-405 (breakout retest + 20 EMA),Daily close below 380,500,"RSI 81.43 now, so wait",Daily OHLC,yes,number not given,high
Packet_2026-12-12_07,https://www.livemint.com/market/stock-market-news/multibagger-stock-cupid-touches-52-week-high-soars-331-in-2026-gives-21-000-returns-in-5-years-key-levels-to-watch-11796626845918.html,"Multibagger stock Cupid touches 52-week high, soars 331% in 2026, gives 21,000% returns in 5 years | Key levels to watch",Cupid breakout alternative,swing,Cupid (NSE),Daily,Sustained close above 450,"430, then 418 support",464-475,number not given,Daily OHLC,yes,number not given,high
Packet_2026-12-12_07,https://www.livemint.com/market/stock-market-news/multibagger-stock-cupid-touches-52-week-high-soars-331-in-2026-gives-21-000-returns-in-5-years-key-levels-to-watch-11796626845918.html,"Multibagger stock Cupid touches 52-week high, soars 331% in 2026, gives 21,000% returns in 5 years | Key levels to watch",Buy the 20 EMA touch when RSI was above 80,swing,NSE stocks at 52-week highs,Daily,"After RSI(14) > 80 at a 52-week high, wait for the first touch of rising 20 EMA, then buy",Below recent swing low,Next resistance / round number [test setting: prior high],Higher highs and higher lows,Daily OHLC,yes,Better than chasing breakouts,high
Packet_2026-12-12_07,https://www.livemint.com/market/stock-market-news/multibagger-stock-cupid-touches-52-week-high-soars-331-in-2026-gives-21-000-returns-in-5-years-key-levels-to-watch-11796626845918.html,"Multibagger stock Cupid touches 52-week high, soars 331% in 2026, gives 21,000% returns in 5 years | Key levels to watch",Guidance-raise growth filter,investing,NSE small/mid caps,1-3 years,"Net margin > 25%, annual guidance raised > 40%, retail distribution deals signed, capacity doubling; buy in stages on dips",Below major support / 200 DMA,Guidance missed or net margin < 20%,Thresholds partly set by the summariser,"Filings, results",partly,Guidance +47%,medium
Packet_2026-12-12_07,https://www.livemint.com/market/commodities/gold-price-forecast-can-bullion-rally-to-rs-1-36-lakh-10g-after-us-fed-rate-hike-fxempire-identifies-3-upside-targets-11796899274060.html,Gold price forecast: Can bullion rally to ₹1.36 lakh/10g after US Fed rate hike? FXEmpire identifies 3 upside targets,Bullish outside day + 20-day MA reclaim,swing,"Gold (XAUUSD, MCX)",Daily,"Outside day (higher high, lower low, up close) and close above 20-day MA","Outside-day low; example $3,737","$3,849, $3,870, $3,925; final exit at the falling 50-day MA ($3,925-$3,933)","Support $3,737 must hold",Daily OHLC,yes,number not given,high
Packet_2026-12-12_07,https://www.livemint.com/market/commodities/gold-price-forecast-can-bullion-rally-to-rs-1-36-lakh-10g-after-us-fed-rate-hike-fxempire-identifies-3-upside-targets-11796899274060.html,Gold price forecast: Can bullion rally to ₹1.36 lakh/10g after US Fed rate hike? FXEmpire identifies 3 upside targets,10/20-day MA cross,swing,Gold,Daily,10-day MA crosses above 20-day MA,"$3,737 (recent swing low)",Target or close below 10-day MA,Use as confirmation,Daily OHLC,yes,Confirms short-term momentum,high
Packet_2026-12-12_07,https://www.livemint.com/market/rupee-gives-up-8-month-high-as-rbi-asks-oil-psus-to-split-dollar-purchases-between-market-and-banks-11796126353631.html,Rupee gives up 8-month high as RBI asks oil PSUs to split dollar purchases between market and banks,Buy USD/INR when RBI sends oil firms back to the market,macro,USD/INR,Weeks,On the RBI instruction,Recent swing low; number not given,Macro trend reverses,Refiners must buy 50% in the open market,"USD/INR, news dates",partly,Limits rupee gains,medium
Packet_2026-12-12_07,https://www.livemint.com/market/rupee-gives-up-8-month-high-as-rbi-asks-oil-psus-to-split-dollar-purchases-between-market-and-banks-11796126353631.html,Rupee gives up 8-month high as RBI asks oil PSUs to split dollar purchases between market and banks,Raise Nifty allocation after a huge FII month,positional,Nifty 50,Months,Monthly net FII buying above $16.5 billion [test setting: test top 10% of all months],Nifty key support breaks; number not given,FII flows turn negative or oil spikes,AI unwinding plus falling oil,"NSDL FPI data, Nifty",yes,Best month in 6 years,medium
Packet_2026-12-12_07,https://www.livemint.com/market/stock-market-news/hpl-electric-power-share-price-hits-20-upper-circuit-stock-gains-326-in-5-years-whats-driving-the-rally-key-11796883184201.html,HPL Electric & Power share price hits 20% upper circuit: Stock gains 326% in 5 years; what's driving the rally?,Cup-and-handle dip buy (HPL),swing,HPL Electric (NSE),Daily,Buy near 275 (breakout retest) or 265,Below 265; number not given [test setting: 258],"310 (200-day SMA), then 320","Price is 288.40, so wait for a dip",Daily OHLC,yes,number not given,medium
Packet_2026-12-12_07,https://www.livemint.com/market/stock-market-news/hpl-electric-power-share-price-hits-20-upper-circuit-stock-gains-326-in-5-years-whats-driving-the-rally-key-11796883184201.html,HPL Electric & Power share price hits 20% upper circuit: Stock gains 326% in 5 years; what's driving the rally?,High sales growth with weak margin: wait for margin recovery,investing,Electrical/manufacturing,Quarters,Revenue +40% YoY but profit lagging: buy only after margin improves [test setting: 2 quarters in a row],number not given,number not given,Price and product-mix fixes in H2 FY27,Quarterly results,yes,number not given,medium
Packet_2026-12-12_07,https://www.cnbctv18.com/personal-finance/sebi-new-commodity-margin-rules-december-1-impact-gold-silver-traders-20044156.htm,"SEBI’s new commodity margin rules from December 1: Key details for gold, silver traders",Recalculate commodity lot size with 6-10% minimum margin,futures,"MCX gold, silver, others",From 1 Dec 2026,Lots <= (capital set aside) / (contract value x actual margin %),not applicable,not applicable,Actual margin can exceed the 6-10% minimum,"Contract value, exchange margin file",yes,Minimum initial margin 6-10%,high
Packet_2026-12-12_07,https://allocatesmartly.com/surfing-the-equity-curve-using-trend-following-to-switch-strategies-on-and-off/,“Surfing the Equity Curve”: Using Trend-Following to Switch Strategies On and Off,Equity-curve MA switch,other,Portfolio of strategies,Monthly,"Short X-month MA > long Y-month MA of strategy equity; X, Y not given [test setting: X = 1-6, Y = 6-12]",none,Short MA <= long MA: go to cash,Decide at month-end,Monthly strategy returns,yes,number not given,medium
Packet_2026-12-12_07,https://allocatesmartly.com/surfing-the-equity-curve-using-trend-following-to-switch-strategies-on-and-off/,“Surfing the Equity Curve”: Using Trend-Following to Switch Strategies On and Off,Absolute-momentum switch,other,Portfolio of strategies,Monthly,"X-month return > 0; X not given [test setting: 3, 6, 12]",none,X-month return <= 0,Decide at month-end,Monthly strategy returns,yes,number not given,medium
Packet_2026-12-12_07,https://allocatesmartly.com/surfing-the-equity-curve-using-trend-following-to-switch-strategies-on-and-off/,“Surfing the Equity Curve”: Using Trend-Following to Switch Strategies On and Off,Momentum vs T-Bill switch,other,Portfolio of strategies,Monthly,X-month return > X-month T-Bill return,none,X-month return <= T-Bill return,For India use 91-day T-bill or liquid fund,"Returns, T-bill rate",yes,number not given,medium
Packet_2026-12-12_07,https://www.livemint.com/market/stock-market-news/dr-reddys-infosys-uno-minda-shares-top-3-stocks-to-buy-check-ratings-target-price-stop-loss-by-jay-thakkar-11796778761244.html,"Dr Reddy's, Infosys, UNO Minda shares: Top 3 stocks to buy; check ratings, target price, stop loss by Jay Thakkar",Breakout + rising futures OI + close above max pain and top call strike (Dr Reddy's),futures,F&O stocks,Daily,"Price breaks consolidation, futures OI up, close above max pain and highest-call-OI strike; example 1,440-1,450","Example 1,380 (about -4.5%)","Example 1,560-1,600",Long build-up,"Futures OI, option chain, OHLC",yes,number not given,high
Packet_2026-12-12_07,https://www.livemint.com/market/stock-market-news/dr-reddys-infosys-uno-minda-shares-top-3-stocks-to-buy-check-ratings-target-price-stop-loss-by-jay-thakkar-11796778761244.html,"Dr Reddy's, Infosys, UNO Minda shares: Top 3 stocks to buy; check ratings, target price, stop loss by Jay Thakkar",Short-covering breakout above supply zone (Infosys),futures,F&O stocks,Daily,"Price up through supply zone, OI falling, close above max pain (1,200); example 1,230-1,245","Example 1,195","Example 1,340-1,380",Sector inflow (Nifty IT),Same,yes,number not given,high
Packet_2026-12-12_07,https://www.livemint.com/market/stock-market-news/dr-reddys-infosys-uno-minda-shares-top-3-stocks-to-buy-check-ratings-target-price-stop-loss-by-jay-thakkar-11796778761244.html,"Dr Reddy's, Infosys, UNO Minda shares: Top 3 stocks to buy; check ratings, target price, stop loss by Jay Thakkar",Breakout retest with call unwinding (UNO Minda),futures,F&O stocks,Daily,"After breakout and retest, price holds above max pain (1,400) while calls at 1,400-1,440 unwind; example 1,430-1,440","Example 1,380","Example 1,500-1,540",Long additions; PCR 0.55,Same,yes,number not given,high
Packet_2026-12-12_07,https://www.livemint.com/market/stock-market-news/dr-reddys-infosys-uno-minda-shares-top-3-stocks-to-buy-check-ratings-target-price-stop-loss-by-jay-thakkar-11796778761244.html,"Dr Reddy's, Infosys, UNO Minda shares: Top 3 stocks to buy; check ratings, target price, stop loss by Jay Thakkar","Nifty buy dips above 25,500 / breakout above 26,000",swing,Nifty 50,Daily,"Buy near 25,500-25,700, or on daily close above 26,000","Daily close below 25,500","26,400-26,500","26,000 highest call OI; 25,700 highest put OI","Nifty, OI",yes,number not given,high
Packet_2026-12-12_07,cBxysC62tK8,A Mistake To Avoid!,Do not buy last year's best sector or fund,investing,"Sectors, mutual funds",Annual,Avoid the top sector/fund of the previous calendar year [test setting: compare with buying the 2nd-worst and the average],number not given,[test setting: 12-month hold],January rebalance,Annual sector/fund returns,yes,Performance chasing near peaks loses money,medium
Packet_2026-12-12_07,cBxysC62tK8,A Mistake To Avoid!,Buy the index after poor long-run returns,investing,Equity index,Multi-year,Buy when trailing return is in the lowest group [test setting: 5-year return in bottom 20%],number not given,[test setting: 5-10 years],Panic or major bad event,Long index history,yes,140 years of US data support it,medium
Packet_2026-12-12_07,cBxysC62tK8,A Mistake To Avoid!,Avoid small-cap funds with very large inflows,investing,Small-cap funds/ETFs,Months-years,Avoid when inflow is extreme [test setting: top 10% vs AUM],number not given,After outflows finish,"Concentrated, illiquid holdings",AMFI flow data,yes,Redemptions cause sharp falls,medium
```

ALL VIDEOS DONE: 53