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


# Packet_2026-12-12_08 - Answer (16 videos)

**How to read:** "number not given" = the source gave no number. Text in **[test setting: ...]** is my own suggestion so the rule can be backtested; it is NOT from the video. "Probably added by the summariser" = the number is in the AI notes' rule but not in its key points. Claims are unverified. Prices and dates are as stated in the notes. This is research material, not trading advice.


### Video 1: $284,520 Backtested NQ RSI Mean Reversion Trading Strategy | SoloQuantTrader | dRrNRc_aUS4
**Useful: YES**

**A. Key points**

1. Version of Larry Connors' RSI-2 on Nasdaq (NQ) futures, daily bars, 1 contract, $100,000 account, over 16 years, 416 trades, test ended 31 Aug 2026.
2. Buy when RSI(2) crosses below 30 at the close; sell at the next open after RSI(2) crosses back above 70. No profit target. The transcript drops rules 2 and 3 (entry fill and stop formula).
3. Stop is volatility-based (true range is explained). Example: 935.25 points below the fill = $18,705 at $20 a point. The multiple is not given.
4. RSI(2) crossed below 30 a total of 538 times; RSI(14) went below 30 only 27 times. Example 22 Oct 2025: NQ -255.5 points, RSI(2) 86.3 to 28.5, RSI(14) only 54.1.
5. Claims: profit $284,520 (285%), 71.88% wins, average win $3,234, average loss $5,832. 324 trades ended by RSI exit: 299 winners, 25 losers.
6. Bad periods: 2022 lost $14,700 in 33 trades while NQ fell 5,679.75 points; four stops in 6 weeks to 21 Apr 2025 left it $77,700 below its high, and it was still $57,458 below at the end of the test.
7. No target hurts sometimes: one trade was $12,330 in profit, then closed at a $2,720 loss. Example of the opposite: 3 Apr 2025 NQ -1,082.5 points, RSI 9.7, sold 24 Apr for +$8,690.
8. Suggested improvement: buy only above the 200-day average.

**B. Rules**

**Rule 1.1: RSI(2) 30/70 dip buy with volatility stop**
- Type: swing
- Market: Nasdaq futures NQ (try Nifty futures)
- Timeframe: Daily
- Entry: RSI(2) crosses below 30 at close; buy next open (entry fill line missing in transcript)
- Stop: Volatility-based; multiple not given (example 935.25 points) [test setting: 2, 2.5, 3 x ATR(14)]
- Exit: Next open after RSI(2) crosses above 70
- Conditions: Long only, one position, 1 contract
- Data needed: Daily futures OHLC
- Testable: yes
- Claim: 416 trades, 71.88% wins, +$284,520, avg win $3,234, avg loss $5,832
- Clarity: medium

**Rule 1.2: Same system only above the 200-day average**
- Type: swing
- Market: NQ (try Nifty futures)
- Timeframe: Daily
- Entry: RSI(2) crosses below 30 AND close > 200-day SMA; buy next open
- Stop: Same volatility stop
- Exit: Next open after RSI(2) > 70
- Conditions: Compare drawdown with the version without filter, especially 2022 and Apr 2025
- Data needed: Daily futures OHLC
- Testable: yes
- Claim: Suggested as an option; result not given
- Clarity: high

**Rule 1.3: Add a profit lock to the RSI exit**
- Type: swing
- Market: NQ (try Nifty futures)
- Timeframe: Daily
- Entry: Same entry
- Stop: Same stop
- Exit: RSI exit OR [test setting: close > previous high, or trail after +1 ATR]
- Conditions: My extension of the weakness the speaker shows
- Data needed: Daily futures OHLC
- Testable: yes
- Claim: 25 of 324 RSI exits were losses; one gave back $12,330
- Clarity: medium


**C. Forecasts to track**

- None

**D. Comment**

Honest video: it shows its own drawdown. My arithmetic agrees (299 x 3,234 - 117 x 5,832 = about $284,600; profit factor about 1.42; break-even win rate 64.3%). Danger: one stop is 18.7% of a $100,000 account, and the $77,700 drawdown is over a quarter of all profit ever made, so use micro contracts.

### Video 2: Next China+1 Opportunity: 10 Mid & Smallcap stocks to study now | Capital Gains latest video | Capital & Gains | fA_g1okBa1g
**Useful: PARTLY**

**A. Key points**

1. China has 18-21% of the global CDMO market, India 2-3%; Macquarie sees India at 5% by 2028.
2. US BioSecure Act (notes mix the dates 18 Dec 2025 and 2024) pushes pharma firms away from Chinese biotech suppliers.
3. About 200 branded drugs lose exclusivity in 2025-2030 ($200-400 billion revenue at risk).
4. GLP-1 patent expiry in India 20 March 2026; over 40 Indian makers launching generics. Laurus, Divi's and Neuland are building peptide capacity.
5. Indian CDMO market $17.51 billion (2024) to $37.71 billion (2030), 13.60% CAGR.
6. Government: BioPharma Shakti Rs 10,000 crore; proposed bulk drug scheme Rs 7,000 crore; 75% of API imports come from China.
7. Value chain (Piramal Pharma example): discovery 4%, development 26%, on-patent manufacturing 20%, other commercial manufacturing 50%.
8. Two key metrics: number of Phase 3 molecules and number of commercial molecules. Neuland Phase 3: 8 to 13.
9. Companies: Syngene (50,000 L US bioreactor capacity); Sai Life (34 commercial, 14 Phase 3, largest customer 12%); Anthem (87.5% CDMO revenue, PE about 90); Blue Jet (Q2 revenue +127%, QIP Rs 800 crore); Akums (83.1% CDMO, 10-11% domestic share); Windlas (CDMO +34%, top-10 clients 32%).
10. Low use of new plants: Concord injectables 5%, Innova Jammu 24%.

**B. Rules**

**Rule 2.1: Rising Phase 3 pipeline screen**
- Type: investing
- Market: NSE CDMO/CRDMO stocks
- Timeframe: Quarterly, multi-year
- Entry: Phase 3 molecule count rises [test setting: 2 quarters in a row] (example 8 to 13) and PE is reasonable [test setting: below own 3-year median]
- Stop: number not given
- Exit: Sharp pipeline drop or molecules fail to reach commercial stage
- Conditions: Also track commercial molecules
- Data needed: Investor presentations, PE
- Testable: partly
- Claim: Phase 3 count leads future commercial revenue
- Clarity: medium

**Rule 2.2: CDMO share + low client concentration**
- Type: investing
- Market: NSE small/mid-cap pharma
- Timeframe: Yearly/quarterly
- Entry: CDMO revenue > 70% of total, growth > 30% YoY, top-10 clients < 35%
- Stop: number not given
- Exit: One client > 20% or top-10 > 50%
- Conditions: Examples: Windlas 32%, Sai Life largest client 12%
- Data needed: Annual reports
- Testable: yes
- Claim: number not given
- Clarity: high

**Rule 2.3: Wait for plant utilisation**
- Type: investing
- Market: CDMO / injectables
- Timeframe: Quarterly
- Entry: Add only when new-plant utilisation goes above 40-50%
- Stop: number not given
- Exit: Avoid/exit if below 25% for several quarters
- Conditions: No fresh buying below 30%
- Data needed: Management commentary
- Testable: partly
- Claim: Low use drags margins (5%, 24% examples)
- Clarity: high

**Rule 2.4: BioSecure + patent-cliff theme**
- Type: investing
- Market: USFDA-approved Indian CDMO exporters
- Timeframe: To 2028-2030
- Entry: Buy on dips [test setting: 15-20% below high, above rising 200-day MA]
- Stop: number not given
- Exit: India's share reaches 5% or US policy reverses
- Conditions: Only firms with US/EU innovator customers
- Data needed: US policy news, export share
- Testable: partly
- Claim: Share from 2-3% to 5% by 2028
- Clarity: medium


**C. Forecasts to track**

- India CDMO share 5% by 2028 (Macquarie); market $37.71 billion by 2030.

**D. Comment**

The four metrics make a good, reusable pharma checklist. Weak point: Akums and Windlas mainly serve the DOMESTIC market, so the China+1 and BioSecure story helps them little. Several limits (70%, 35%, 40-50%) look like the summariser's, and Anthem's PE near 90 already prices in much good news.

### Video 3: CENTRAL BANKS ARE BUYING GOLD WHILE INVESTORS SELL — WHO IS RIGHT? | STANLEY DRUCKENMILLER | The Macro Strategist | ifB2sK4eMLo
**Useful: PARTLY**

**A. Key points**

1. Central banks bought 321 tons of gold in Q3 (+42% YoY, strongest since late 2024); 675 tons in nine months (+6%); full year expected near last year's 848 tons.
2. Only about 120 of 321 tons were officially reported; about 200 tons were estimated or late.
3. Q3 buyers: China 63 tons, Poland 40, Kazakhstan 14, Uzbekistan 14. India only 0.3 tons in nine months.
4. Two kinds of holders: central banks (decades) and leveraged funds (quarterly returns, margin calls).
5. In the Middle East conflict from late February gold fell about 13% while money went to the dollar and Treasuries.
6. Rising real yields plus a strong dollar is a double headwind for gold.

**B. Rules**

**Rule 3.1: Buy gold dips in stages when central-bank buying is extreme**
- Type: positional
- Market: Gold (XAUUSD, MCX, ETF)
- Timeframe: Quarterly
- Entry: WGC quarterly net buying > 250-300 tons AND price in a pullback [test setting: 10-20% below 1-year high]; buy in [test setting: 3-4] parts
- Stop: number not given
- Exit: Multi-year hold; number not given
- Conditions: Private leveraged investors are selling
- Data needed: WGC quarterly data, ETF flows, gold
- Testable: yes
- Claim: 321 tons in Q3 (+42% YoY)
- Clarity: medium

**Rule 3.2: Real-yield + dollar headwind filter**
- Type: macro
- Market: Gold
- Timeframe: Weekly
- Entry: Avoid new longs when US 10-year real yield AND DXY are both rising [test setting: above their 50-day MA]
- Stop: number not given
- Exit: Allow longs when at least one turns down
- Conditions: Both must rise together
- Data needed: 10-year TIPS yield, DXY, gold
- Testable: yes
- Claim: Both rising makes gold costly to hold
- Clarity: medium

**Rule 3.3: No automatic crisis-buying of gold**
- Type: macro
- Market: Gold
- Timeframe: Event
- Entry: In the first phase of a war/liquidity shock do not chase gold; wait for a base [test setting: 10 trading days without a new low]
- Stop: number not given
- Exit: number not given
- Conditions: Dollar rising in the crisis
- Data needed: Event dates, gold, DXY
- Testable: partly
- Claim: Gold fell 13% in the Middle East conflict
- Clarity: medium


**C. Forecasts to track**

- 2026 central-bank buying near 848 tons, which implies only about 173 tons in Q4.

**D. Comment**

The filter (real yield + dollar) is more useful for timing than the buying data, which arrives weeks after the quarter ends. If the 848-ton forecast is right, Q4 drops to about 173 tons and rule 1 switches OFF. The title uses Stanley Druckenmiller's name, but nothing shows these are his words.

### Video 4: Why Silver Prices Are Rising in 2026 📈 | Silver Price Forecast, Market Trends & Investment Outlook. | FuturistiX | kfO-_vntLKI
**Useful: NO** - No usable rule. WARNING: the two points in the notes (gold/silver ratio above 90; copper +15% in 3 months) are word-for-word the same as in Video 13, which is about dividends, so they look like leftover sample text from the first AI and not video content. Re-run this video.


### Video 5: Trend Following: How much should I Invest? | Systematic Investor 216 | feat. Alan Dunne | Top Traders Unplugged | mZrcE0GX_hA
**Useful: PARTLY**

**A. Key points**

1. Past optimisation puts the best allocation to trend following/managed futures at 20% to 48% of a portfolio.
2. GIC/MSCI paper: plan allocation by demand shocks vs supply shocks, not only a fixed 60/40.
3. McKinsey: the 1989-2019 era is giving way to supply limits, geopolitics and unstable inflation.

**B. Rules**

**Rule 5.1: Add 20-48% trend following to a stock-bond portfolio**
- Type: investing
- Market: Multi-asset portfolio
- Timeframe: Yearly rebalance
- Entry: Test weights 0%, 10%, 20%, 30%, 48% in a trend-following sleeve
- Stop: none
- Exit: Rebalance yearly
- Conditions: Rest in 60/40; include costs
- Data needed: Stock, bond, trend index returns
- Testable: yes
- Claim: Historical optimum 20-48%
- Clarity: medium

**Rule 5.2: Judge stock-bond hedge by shock type**
- Type: macro
- Market: Equity, bonds, commodities
- Timeframe: Quarterly
- Entry: In supply shocks (growth down, inflation up) shift part of bonds to trend/commodities
- Stop: number not given
- Exit: Inflation falls back [test setting: below target band]
- Conditions: Demand shock: bonds hedge well
- Data needed: GDP, CPI, asset returns
- Testable: partly
- Claim: number not given
- Clarity: low


**C. Forecasts to track**

- None

**D. Comment**

The notes marked it useless, but the 20-48% range is a clear, testable number. Optimised weights look backward and are usually too high; very few investors could hold 48%. India has almost no retail trend-following fund, so you would have to build the sleeve yourself.

### Video 6: Profit from FED Monetary Cycles - Quantpedia Explains (Trading Strategies) | Quantpedia | mbucjS_F5_g
**Useful: YES**

**A. Key points**

1. 2-year bond futures follow Fed policy closely and trend for years in hiking and cutting cycles; 10- and 30-year futures react to more factors.
2. Backtests need a properly rolled continuous futures series.
3. Buy and hold: about 0.42% a year, about 0.8% volatility, -5% max drawdown; low volatility allows leverage 5:1 to 10:1.
4. A 9-12 month momentum filter (ROC or SMA) raises Sharpe and cuts drawdown. Long/short version has low or negative correlation with equities.

**B. Rules**

**Rule 6.1: 9-12 month momentum on 2-year bond futures**
- Type: positional
- Market: US 2-year Treasury futures
- Timeframe: Monthly
- Entry: Long when 9-12 month ROC > 0 (or price > 9-12 month SMA); short when negative
- Stop: None; controlled by position size
- Exit: Reverse when the signal changes sign
- Conditions: Test 9, 10, 11, 12 months; use back-adjusted series
- Data needed: Continuous 2-year futures
- Testable: yes
- Claim: Better Sharpe, smaller DD, low/negative equity correlation
- Clarity: high

**Rule 6.2: Use leverage only on the filtered version**
- Type: futures
- Market: 2-year futures
- Timeframe: Monthly
- Entry: Scale position to target volatility [test setting: 5% a year] with leverage 5:1 to 10:1
- Stop: [test setting: Cut to half at -10% portfolio DD]
- Exit: When momentum reverses
- Conditions: Include financing and roll cost
- Data needed: Futures, margin
- Testable: yes
- Claim: Low volatility allows 5-10x
- Clarity: medium


**C. Forecasts to track**

- None

**D. Comment**

Strong logic: central-bank cycles last for years. But leverage is shown too kindly: a -5% drawdown becomes about -25% at 5:1 and about -50% at 10:1. An Indian trader can use the signal (2-year yield trend) as a filter for gold, IT stocks or duration funds instead of trading the future itself.

### Video 7: Larry Connors RSI-2 Trading System: Adapted to higher performance | Ali Casey | StatOasis | nYmqvh6ZLOk
**Useful: YES**

**A. Key points**

1. Base: RSI(2) below 25 buy, above 75 exit; ES (S&P 500 e-mini) daily since 2001: 75% winners, 41% exposure, average trade 376 (dollars, as heard), 390 trades in 22 years.
2. Step 1: use the same logic on an intraday chart (bar size missing in transcript): 72% winners, profit factor heard as "144" = probably 1.44 (transcript may be wrong), less exposure, smaller average trade.
3. Step 2: trade double size (2 contracts instead of 1) in a favourable volatility condition; exact condition missing. Win rate 76-77%.
4. Step 3: 200-day moving average filter calculated on the daily chart.
5. Final: 520 trades in almost 12 years, higher profit factor, similar win rate.
6. Combine ES and Nasdaq: entries and exits often differ by a day (example 6, 7 and 11 May).

**B. Rules**

**Rule 7.1: Base RSI(2) 25/75**
- Type: swing
- Market: ES futures (try Nifty)
- Timeframe: Daily
- Entry: RSI(2) < 25
- Stop: number not given
- Exit: RSI(2) > 75
- Conditions: Long only
- Data needed: Daily OHLC
- Testable: yes
- Claim: 75% wins, 41% exposure, avg trade 376, 390 trades in 22 years
- Clarity: high

**Rule 7.2: Intraday version with daily 200-day filter**
- Type: swing
- Market: ES, NQ (try Nifty, Bank Nifty)
- Timeframe: Intraday bars, size not given [test setting: 60, 120, 240 min]
- Entry: RSI(2) < 25 on intraday bars AND price > daily 200-day SMA
- Stop: number not given
- Exit: RSI(2) > 75 on intraday bars
- Conditions: Use only the completed daily bar for the SMA
- Data needed: Intraday + daily OHLC
- Testable: yes
- Claim: 520 trades in almost 12 years, win rate about 76-77%
- Clarity: medium

**Rule 7.3: Double size in favourable volatility**
- Type: other
- Market: Any RSI(2) system
- Timeframe: Per trade
- Entry: 2 units when the volatility condition is true, otherwise 1; condition not given [test setting: ATR(10) > ATR(50)]
- Stop: number not given
- Exit: Same exit
- Conditions: Compare with always using 2 units or the average size
- Data needed: OHLC
- Testable: yes
- Claim: Raises performance while win rate stays
- Clarity: low

**Rule 7.4: Two-index RSI(2) portfolio**
- Type: swing
- Market: ES + NQ (try Nifty + Bank Nifty/Midcap)
- Timeframe: Daily
- Entry: Run the same rules on both indices
- Stop: number not given
- Exit: Own exit for each
- Conditions: Cap total exposure
- Data needed: OHLC of both
- Testable: yes
- Claim: Trades do not fully overlap
- Clarity: medium


**C. Forecasts to track**

- None

**D. Comment**

Good staged method: one change at a time. The two most important details (bar size, volatility condition) were cut from the transcript, so watch that part. ES and Nasdaq are highly correlated, so this portfolio gives little protection when it matters; doubling size also doubles losses.

### Video 8: BEST POWER COMPANY OF INDIA !💥 क्या गिरावट एक मौका है?🛑NTPC 🛑JSW ENERGY 🛑 TATA POWER | Growth capital | o8mvXpKwDqs
**Useful: PARTLY**

**A. Key points**

1. Theme: power demand from AI data centres and rising consumption.
2. JSW Energy: GQG bought about Rs 713 crore in a bulk deal on a Friday after selling Adani Power; GQG stake given as 1.68%.
3. NTPC: claimed to bounce whenever P/E falls below 10.
4. Tata Power: record September-quarter profit Rs 1,652 crore on revenue Rs 19,000 crore, 19% margin; price fall blamed on profit booking.

**B. Rules**

**Rule 8.1: Buy NTPC when P/E < 10**
- Type: investing
- Market: NTPC (NSE)
- Timeframe: Daily P/E, months
- Entry: Trailing P/E < 10 after a correction [test setting: first day below]
- Stop: number not given
- Exit: number not given [test setting: P/E 14, or 12 months]
- Conditions: Use consolidated trailing EPS known on that date
- Data needed: Price, quarterly EPS history
- Testable: yes
- Claim: Bounces whenever P/E < 10
- Clarity: high

**Rule 8.2: Follow a large foreign-fund bulk buy**
- Type: swing
- Market: NSE stocks (example JSW Energy)
- Timeframe: Days-months
- Entry: Buy next day after a bulk deal > [test setting: Rs 500 crore] by a known long-term fund
- Stop: number not given
- Exit: number not given [test setting: 20, 60, 120 days]
- Conditions: Check the seller too
- Data needed: NSE/BSE bulk-deal data
- Testable: yes
- Claim: GQG Rs 713 crore
- Clarity: medium


**C. Forecasts to track**

- None

**D. Comment**

The P/E rule is simple to check, but NTPC can stay below 10 for a long time (value trap), so count how many separate events exist; probably very few. Tata Power's 19% must be an operating margin, because 1,652/19,000 is only 8.7% net. The GQG rule shows a buyer's view, not timing.

### Video 9: “Trading statistical edges in crypto” – Brian Blandin | Better System Trader | rmGUi91d4kc
**Useful: PARTLY**

**A. Key points**

1. Use data from the most liquid spot and futures exchanges. The notes name Binance and FTX; FTX collapsed in November 2022, so this interview is old.
2. Use data from 2017 onwards, when futures/perpetuals began to shape price.
3. Skip coins where a $20,000-50,000 order moves price by a few percent; measure price impact, not only volume.
4. Trend following works: moving averages, Donchian breakouts.
5. Midnight UTC (5:30 AM IST) is the highest-volume hour.
6. Liquidation cascades cause wicks: assume large slippage. Keep only part of capital on any exchange.
7. Sharpe is his main metric. He compares the last 30 days' price shape with history (machine learning) to find tops and bottoms.

**B. Rules**

**Rule 9.1: 3-day inside-day breakout**
- Type: swing
- Market: Liquid crypto (try Nifty, gold)
- Timeframe: Daily
- Entry: If today's high < highest high and low > lowest low of the previous 3 days, place buy stop at the 3-day high and sell stop at the 3-day low
- Stop: number not given [test setting: opposite side]
- Exit: number not given [test setting: 3-5 days]
- Conditions: Cancel the other order after a fill; today is not part of the 3 days
- Data needed: Daily OHLC
- Testable: yes
- Claim: number not given
- Clarity: medium

**Rule 9.2: Midnight-UTC hour effect**
- Type: intraday
- Market: BTC, ETH
- Timeframe: 1 hour from 00:00 UTC
- Entry: Trade inefficiency in the first hour; direction not given [test setting: fade a move > 1.5 x normal hourly ATR]
- Stop: number not given
- Exit: Notes say "end of session" [test setting: 01:00-02:00 UTC]
- Conditions: High automatic rebalancing flow
- Data needed: Hourly/minute data
- Testable: partly
- Claim: Highest-volume hour
- Clarity: low

**Rule 9.3: Liquidity filter by price impact**
- Type: other
- Market: Crypto, small-cap stocks
- Timeframe: Daily
- Entry: Trade only if a $20,000-50,000 order moves price < [test setting: 0.5%]
- Stop: not applicable
- Exit: not applicable
- Conditions: Use order-book depth or range/volume
- Data needed: Order book, volume
- Testable: yes
- Claim: Avoids hidden slippage
- Clarity: high

**Rule 9.4: Narrative sector rotation**
- Type: swing
- Market: Crypto themes (NFT, DeFi, gaming)
- Timeframe: Weeks
- Entry: Buy tokens of a theme with rising attention and price [test setting: top 4-week return]
- Stop: number not given
- Exit: Trend fades
- Conditions: Theme found from social media
- Data needed: Sector token returns, search trends
- Testable: partly
- Claim: number not given
- Clarity: low


**C. Forecasts to track**

- None

**D. Comment**

The 3-day inside-day breakout is nearly the same as Linda Raschke's 3-bar balance (previous packet, Video 3), so two professionals support one idea. The midnight rule has no direction, so it is only an observation. For Indian residents, crypto tax and TDS on each sale can kill any short-term edge; check current rules first.

### Video 10: 3 RSI Trading Strategies (Backtested with 30 Years of Data) | Quantified Strategies | s4xx_9L_uEY
**Useful: YES**

**A. Key points**

1. Test 1: buy when RSI(2) crosses below 10, sell when it crosses above 80 (SPY, daily).
2. Test 2: same entry, sell when close > yesterday's high ("QS exit"), called the improved version.
3. Test 3: RSI momentum: bull regime from a 100-day lookback with RSI(14); exact level missing.
4. RSI works best with 2-3 day periods on stocks and stock ETFs, daily bars; poor for day trading and other assets.

**B. Rules**

**Rule 10.1: RSI(2) 10/80**
- Type: swing
- Market: SPY (try Nifty 50)
- Timeframe: Daily
- Entry: Buy at close when RSI(2) crosses below 10
- Stop: number not given
- Exit: Sell at close when RSI(2) crosses above 80
- Conditions: Long only
- Data needed: Daily OHLC
- Testable: yes
- Claim: number not given (30 years of data in title)
- Clarity: high

**Rule 10.2: RSI(2) < 10 with "close above yesterday's high" exit**
- Type: swing
- Market: SPY (try Nifty 50)
- Timeframe: Daily
- Entry: Buy at close when RSI(2) crosses below 10
- Stop: number not given
- Exit: Sell at close when close > previous day high
- Conditions: Long only; [test setting: add 200-day SMA filter]
- Data needed: Daily OHLC
- Testable: yes
- Claim: Improved over the 10/80 version
- Clarity: high

**Rule 10.3: RSI(14) 100-day momentum regime**
- Type: positional
- Market: SPY (try Nifty, stocks)
- Timeframe: Daily
- Entry: Long in a bull regime; level not given [test setting: RSI(14) was > 70 in the last 100 days and never < 30]
- Stop: number not given
- Exit: Bull regime ends [test setting: RSI(14) < 30]
- Conditions: 100-day lookback
- Data needed: Daily OHLC
- Testable: yes
- Claim: number not given
- Clarity: low


**C. Forecasts to track**

- None

**D. Comment**

Test 2 is best: the same exit appears in the previous packet's Video 16 and in this family of systems, so the exit itself may be the edge. The notes lost all result figures (win rate, drawdown). The statement that RSI is weak on other assets is a useful warning against copying it to gold or forex.

### Video 11: Quantpedia Awards 2026 - Winners Announcement | Quantpedia | t2P6iAmI-Vc
**Useful: PARTLY**

**A. Key points**

1. Quantpedia Awards 2026 winners; no trading parameters given. Useful only as a reading list.
2. 1st: "All days are not created equal" - momentum that gives different weights to past days' returns.
3. 2nd: "The intra-month momentum cycle" - predictable momentum inside the month from institutional flows.
4. 3rd: "Can AI do financial research?" - LLMs producing asset-pricing ideas.
5. 4th: "Reviving Anomalies" - old anomalies with updated methods.
6. 5th: "The Volatility Edge" (Zarattini et al.) - two-part method for trading VIX ETNs.

**B. Rules**

No testable rule in this video.

**C. Forecasts to track**

- None

**D. Comment**

No rule here. The intra-month momentum paper is the best lead for India, because SIP dates, salary flows and monthly expiry create regular flows; start by testing Nifty return by trading day of the month.

### Video 12: An Introduction to Machine Learning Trading Strategies - Quantpedia Explains (Trading Strategies) | Quantpedia | uVtc9bNhsVs
**Useful: PARTLY**

**A. Key points**

1. Machine learning helps most on unstructured data: tweets, satellite images, web pages, earnings-call text, faces, voice.
2. On price and fundamental data, simple sorting and factor models do as well as complex ML.
3. Examples: CEO voice confidence, BERT/LLM news sentiment, CEO facial expression, visuals in annual reports.

**B. Rules**

**Rule 12.1: LLM/BERT news-sentiment long-short**
- Type: swing
- Market: Liquid stocks (try Nifty 100 F&O)
- Timeframe: Daily-weekly
- Entry: Long the best-sentiment stocks, short the worst [test setting: top and bottom 10%]; trade next open
- Stop: number not given
- Exit: number not given [test setting: hold 5 days]
- Conditions: Use only news time-stamped before the trade; use a model trained on older data
- Data needed: News archive, model, OHLC
- Testable: partly
- Claim: number not given
- Clarity: medium

**Rule 12.2: CEO voice confidence after results**
- Type: swing
- Market: Large caps
- Timeframe: Quarterly
- Entry: Long when the model hears a confident CEO [test setting: top 20% score]
- Stop: number not given
- Exit: number not given [test setting: 20-60 days]
- Conditions: Same speaker compared with own past calls
- Data needed: Call audio, model
- Testable: partly
- Claim: Predicts performance
- Clarity: low

**Rule 12.3: Use simple models for price/fundamental data**
- Type: other
- Market: All
- Timeframe: Any
- Entry: Start with double sorts or factor ranks; use ML only if it beats them out of sample
- Stop: not applicable
- Exit: not applicable
- Conditions: Same data and costs
- Data needed: Price, fundamentals
- Testable: yes
- Claim: Simple = same performance on structured data
- Clarity: high


**C. Forecasts to track**

- None

**D. Comment**

Rule 3 saves the most time. Big trap with LLM sentiment: the model already "knows" what happened after old news, so backtests look too good. Test it only on news later than the model's training date.

### Video 13: Early Retirement on Dividends | Where Most People Go Wrong | FIRE Psy Chat | uua43_PvYVk
**Useful: NO** - Notes say only dividend principles and tax. WARNING: the two points listed (gold/silver ratio 90, copper +15%) have nothing to do with dividends and are identical to Video 4, so the summary is faulty. Re-run this video.


### Video 14: Crazy Silver Price Warning! Most People Have No Idea What's Coming for Silver, MASSIVE Move Ahead!! | Hot Commodities | xSPGjYBYvJs
**Useful: PARTLY**

**A. Key points**

1. From their highs gold is down about 35-37% and silver about 65-67%. Silver support $36-40; gold support about $3,400-3,625.
2. COMEX margins and carry cost up about 1%; speaker says longs already left, so shorts may be squeezed.
3. Physical queues and shortages in Singapore, Bangkok, Shenzhen and UK.
4. Silver is at one of its largest gaps below the 200-day SMA in history. Monthly cup-and-handle claimed; triple-digit target ($100-500).
5. Bitcoin fell about 15%; head-and-shoulders neckline break; target $25,000-30,000.
6. Fed overnight repo above $101 billion, largest 4-day injection of the year.

**B. Rules**

**Rule 14.1: Silver extreme gap below 200-day SMA**
- Type: positional
- Market: Silver (XAGUSD, MCX)
- Timeframe: Daily
- Entry: Price at an extreme low vs 200-day SMA [test setting: lowest 2% of history] AND in $36-40 support, then close above [test setting: 10-day high]
- Stop: number not given [test setting: below 36]
- Exit: $100-500 claimed [test setting: first exit: 200-day SMA]
- Conditions: Wait for a turn, do not buy a falling price
- Data needed: Daily silver OHLC
- Testable: yes
- Claim: Strong "slingshot" recovery after extreme gaps
- Clarity: medium

**Rule 14.2: Margin hike after longs have left = short squeeze**
- Type: futures
- Market: Silver, gold futures
- Timeframe: Daily
- Entry: After a margin hike, buy a breakout above the base resistance [test setting: 20-day high]
- Stop: number not given [test setting: base low]
- Exit: number not given
- Conditions: Managed money net short [test setting: bottom 10% of 3 years]
- Data needed: CME margin dates, COT report, OHLC
- Testable: yes
- Claim: Shorts forced to cover
- Clarity: medium

**Rule 14.3: Bitcoin head-and-shoulders breakdown**
- Type: swing
- Market: Bitcoin
- Timeframe: Daily
- Entry: Short on a daily close below the neckline; level not given
- Stop: number not given [test setting: right-shoulder high]
- Exit: $25,000-30,000
- Conditions: Pattern must be defined before testing
- Data needed: Daily OHLC
- Testable: partly
- Claim: number not given
- Clarity: low


**C. Forecasts to track**

- Silver: hold $36-40, long-term $100-500 (no date). Gold support $3,400-3,625. Bitcoin $25,000-30,000. (Dec 2026)

**D. Comment**

The distance-from-200-day-SMA idea can be tested well on 50 years of silver. Targets of $100-500 have no date and no calculation, so ignore them. Physical queues are stories, and Fed repos are short-term loans that are repaid, not lasting money creation.

### Video 15: Short Term Trading Strategies That Work | Book Summary & RealTest Backtest | SetupAlpha | xVsZ25ZST-8
**Useful: YES**

**A. Key points**

1. Summary of "Short Term Trading Strategies That Work" (Connors and Alvarez) with a backtest.
2. Take longs only above the 200-day SMA.
3. Pattern: in an uptrend, market gaps down at the open and also closes lower; next session has a good chance of a bounce.
4. Fixed-percentage stops reduce returns in short-term mean reversion; use time or price-strength exits instead. Number of days not given.

**B. Rules**

**Rule 15.1: Gap down + close down above 200 SMA**
- Type: swing
- Market: Indices, liquid stocks (try Nifty 50, NSE 100)
- Timeframe: Daily
- Entry: Close > 200-day SMA, open < previous close [test setting: also test open < previous low], close < open; buy next open [test setting: also test same close]
- Stop: No fixed-% stop (by design)
- Exit: Time or strength exit; number not given [test setting: 1-5 days, or close > 5-day SMA]
- Conditions: "Lower close" is unclear: test close < open and close < previous close
- Data needed: Daily OHLC
- Testable: yes
- Claim: Strong chance of upward reversal
- Clarity: medium

**Rule 15.2: No fixed-% stop in short-term mean reversion**
- Type: other
- Market: Mean-reversion systems
- Timeframe: Days
- Entry: Run the same system with no stop, 2%, 5%, 10% stop
- Stop: Compare versions
- Exit: Time exit or bounce exit
- Conditions: Use small size because the loss is open-ended
- Data needed: Trade list, OHLC
- Testable: yes
- Claim: Stops lower CAGR and performance
- Clarity: high

**Rule 15.3: 200-day SMA regime filter**
- Type: other
- Market: All long systems
- Timeframe: Daily
- Entry: Take longs only when close > 200-day SMA
- Stop: not applicable
- Exit: not applicable
- Conditions: Compare with no filter
- Data needed: Daily OHLC
- Testable: yes
- Claim: Lower drawdown, fewer bad trades
- Clarity: high


**C. Forecasts to track**

- None

**D. Comment**

Fits with Video 1, where four stopped trades in six weeks caused the big drawdown: an RSI exit without a stop may score higher but hides crash risk. For Nifty futures, replace the missing stop with a far OTM protective put and include its cost. Nifty's opening price is affected by the pre-open session, so test with futures too.

### Video 16: The Problem with Equal Weight Index Funds | Ben Felix | xu7kMpLbJJs
**Useful: PARTLY**

**A. Key points**

1. Equal weighting beat market-cap weighting in the past, but with higher volatility and turnover.
2. The extra return comes from a tilt to smaller and lower-priced stocks, with large unintended over- and underweights.
3. Alternative: start from market-cap weights and add modest small-cap and value tilts (example: Dimensional US Core Equity 1), with lower turnover and cost than an equal-weight S&P 500 ETF.

**B. Rules**

**Rule 16.1: Cap-weight core + small/value tilt instead of equal weight**
- Type: investing
- Market: Index funds (try Nifty 50, Nifty 50 Equal Weight, Nifty 500 Value 50, Smallcap 250)
- Timeframe: Yearly
- Entry: Hold a cap-weight fund and add a small/value tilt; weights not given [test setting: 80/10/10]
- Stop: none
- Exit: Rebalance yearly
- Conditions: Compare with equal weight after cost and tax
- Data needed: Index total returns, expense ratio
- Testable: yes
- Claim: Same factor exposure with lower turnover and cost
- Clarity: medium


**C. Forecasts to track**

- None

**D. Comment**

Directly useful to anyone choosing a Nifty 50 Equal Weight fund. Test for India: does equal weight still win after adjusting for size and value? Past outperformance depends strongly on start and end dates.

---

## Top 10 most promising rules

1. **Video 10 - RSI(2) < 10, exit when close > yesterday's high** - Two exact conditions, no tuning, easy to run on Nifty and compare with the US.
2. **Video 1 - RSI(2) 30/70 on index futures with volatility stop and 200-day filter** - Largest clear trade record (416 trades) with honest drawdown figures that agree with each other.
3. **Video 15 - Gap down + close down above the 200-day SMA** - Simple price pattern that is different from RSI, so it can confirm or diversify it.
4. **Video 6 - 9-12 month momentum on 2-year bond futures** - Clear economic reason (rate cycles last years) and low correlation with equities.
5. **Video 7 - Intraday RSI(2) with daily 200-day filter on two indices** - More trades in less time (520 in 12 years), so results are statistically stronger.
6. **Video 9 - 3-day inside-day breakout** - Pure price rule; the same idea as Linda Raschke's 3-bar balance in the previous packet.
7. **Video 3 - Avoid gold longs when real yield and dollar both rise** - Easy weekly filter for gold trades with free data.
8. **Video 14 - Silver extreme gap below 200-day SMA, then 10-day high** - Rare but measurable extreme, with long price history to test.
9. **Video 2 - CDMO share > 70%, top-10 clients < 35%, utilisation > 40-50%** - Concrete fundamental checklist for pharma small and mid caps.
10. **Video 5 - Add 20-48% trend following to a 60/40 portfolio** - Clear number range that can be checked for drawdown reduction.

## CSV

```csv
packet,video_id,title,rule,type,market,timeframe,entry,stop,exit,conditions,data_needed,testable,claim,clarity
Packet_2026-12-12_08,dRrNRc_aUS4,"$284,520 Backtested NQ RSI Mean Reversion Trading Strategy",RSI(2) 30/70 dip buy with volatility stop,swing,Nasdaq futures NQ (try Nifty futures),Daily,RSI(2) crosses below 30 at close; buy next open (entry fill line missing in transcript),"Volatility-based; multiple not given (example 935.25 points) [test setting: 2, 2.5, 3 x ATR(14)]",Next open after RSI(2) crosses above 70,"Long only, one position, 1 contract",Daily futures OHLC,yes,"416 trades, 71.88% wins, +$284,520, avg win $3,234, avg loss $5,832",medium
Packet_2026-12-12_08,dRrNRc_aUS4,"$284,520 Backtested NQ RSI Mean Reversion Trading Strategy",Same system only above the 200-day average,swing,NQ (try Nifty futures),Daily,RSI(2) crosses below 30 AND close > 200-day SMA; buy next open,Same volatility stop,Next open after RSI(2) > 70,"Compare drawdown with the version without filter, especially 2022 and Apr 2025",Daily futures OHLC,yes,Suggested as an option; result not given,high
Packet_2026-12-12_08,dRrNRc_aUS4,"$284,520 Backtested NQ RSI Mean Reversion Trading Strategy",Add a profit lock to the RSI exit,swing,NQ (try Nifty futures),Daily,Same entry,Same stop,"RSI exit OR [test setting: close > previous high, or trail after +1 ATR]",My extension of the weakness the speaker shows,Daily futures OHLC,yes,"25 of 324 RSI exits were losses; one gave back $12,330",medium
Packet_2026-12-12_08,fA_g1okBa1g,Next China+1 Opportunity: 10 Mid & Smallcap stocks to study now | Capital Gains latest video,Rising Phase 3 pipeline screen,investing,NSE CDMO/CRDMO stocks,"Quarterly, multi-year",Phase 3 molecule count rises [test setting: 2 quarters in a row] (example 8 to 13) and PE is reasonable [test setting: below own 3-year median],number not given,Sharp pipeline drop or molecules fail to reach commercial stage,Also track commercial molecules,"Investor presentations, PE",partly,Phase 3 count leads future commercial revenue,medium
Packet_2026-12-12_08,fA_g1okBa1g,Next China+1 Opportunity: 10 Mid & Smallcap stocks to study now | Capital Gains latest video,CDMO share + low client concentration,investing,NSE small/mid-cap pharma,Yearly/quarterly,"CDMO revenue > 70% of total, growth > 30% YoY, top-10 clients < 35%",number not given,One client > 20% or top-10 > 50%,"Examples: Windlas 32%, Sai Life largest client 12%",Annual reports,yes,number not given,high
Packet_2026-12-12_08,fA_g1okBa1g,Next China+1 Opportunity: 10 Mid & Smallcap stocks to study now | Capital Gains latest video,Wait for plant utilisation,investing,CDMO / injectables,Quarterly,Add only when new-plant utilisation goes above 40-50%,number not given,Avoid/exit if below 25% for several quarters,No fresh buying below 30%,Management commentary,partly,"Low use drags margins (5%, 24% examples)",high
Packet_2026-12-12_08,fA_g1okBa1g,Next China+1 Opportunity: 10 Mid & Smallcap stocks to study now | Capital Gains latest video,BioSecure + patent-cliff theme,investing,USFDA-approved Indian CDMO exporters,To 2028-2030,"Buy on dips [test setting: 15-20% below high, above rising 200-day MA]",number not given,India's share reaches 5% or US policy reverses,Only firms with US/EU innovator customers,"US policy news, export share",partly,Share from 2-3% to 5% by 2028,medium
Packet_2026-12-12_08,ifB2sK4eMLo,CENTRAL BANKS ARE BUYING GOLD WHILE INVESTORS SELL — WHO IS RIGHT? | STANLEY DRUCKENMILLER,Buy gold dips in stages when central-bank buying is extreme,positional,"Gold (XAUUSD, MCX, ETF)",Quarterly,WGC quarterly net buying > 250-300 tons AND price in a pullback [test setting: 10-20% below 1-year high]; buy in [test setting: 3-4] parts,number not given,Multi-year hold; number not given,Private leveraged investors are selling,"WGC quarterly data, ETF flows, gold",yes,321 tons in Q3 (+42% YoY),medium
Packet_2026-12-12_08,ifB2sK4eMLo,CENTRAL BANKS ARE BUYING GOLD WHILE INVESTORS SELL — WHO IS RIGHT? | STANLEY DRUCKENMILLER,Real-yield + dollar headwind filter,macro,Gold,Weekly,Avoid new longs when US 10-year real yield AND DXY are both rising [test setting: above their 50-day MA],number not given,Allow longs when at least one turns down,Both must rise together,"10-year TIPS yield, DXY, gold",yes,Both rising makes gold costly to hold,medium
Packet_2026-12-12_08,ifB2sK4eMLo,CENTRAL BANKS ARE BUYING GOLD WHILE INVESTORS SELL — WHO IS RIGHT? | STANLEY DRUCKENMILLER,No automatic crisis-buying of gold,macro,Gold,Event,In the first phase of a war/liquidity shock do not chase gold; wait for a base [test setting: 10 trading days without a new low],number not given,number not given,Dollar rising in the crisis,"Event dates, gold, DXY",partly,Gold fell 13% in the Middle East conflict,medium
Packet_2026-12-12_08,mZrcE0GX_hA,Trend Following: How much should I Invest? | Systematic Investor 216 | feat. Alan Dunne,Add 20-48% trend following to a stock-bond portfolio,investing,Multi-asset portfolio,Yearly rebalance,"Test weights 0%, 10%, 20%, 30%, 48% in a trend-following sleeve",none,Rebalance yearly,Rest in 60/40; include costs,"Stock, bond, trend index returns",yes,Historical optimum 20-48%,medium
Packet_2026-12-12_08,mZrcE0GX_hA,Trend Following: How much should I Invest? | Systematic Investor 216 | feat. Alan Dunne,Judge stock-bond hedge by shock type,macro,"Equity, bonds, commodities",Quarterly,"In supply shocks (growth down, inflation up) shift part of bonds to trend/commodities",number not given,Inflation falls back [test setting: below target band],Demand shock: bonds hedge well,"GDP, CPI, asset returns",partly,number not given,low
Packet_2026-12-12_08,mbucjS_F5_g,Profit from FED Monetary Cycles - Quantpedia Explains (Trading Strategies),9-12 month momentum on 2-year bond futures,positional,US 2-year Treasury futures,Monthly,Long when 9-12 month ROC > 0 (or price > 9-12 month SMA); short when negative,None; controlled by position size,Reverse when the signal changes sign,"Test 9, 10, 11, 12 months; use back-adjusted series",Continuous 2-year futures,yes,"Better Sharpe, smaller DD, low/negative equity correlation",high
Packet_2026-12-12_08,mbucjS_F5_g,Profit from FED Monetary Cycles - Quantpedia Explains (Trading Strategies),Use leverage only on the filtered version,futures,2-year futures,Monthly,Scale position to target volatility [test setting: 5% a year] with leverage 5:1 to 10:1,[test setting: Cut to half at -10% portfolio DD],When momentum reverses,Include financing and roll cost,"Futures, margin",yes,Low volatility allows 5-10x,medium
Packet_2026-12-12_08,nYmqvh6ZLOk,Larry Connors RSI-2 Trading System: Adapted to higher performance,Base RSI(2) 25/75,swing,ES futures (try Nifty),Daily,RSI(2) < 25,number not given,RSI(2) > 75,Long only,Daily OHLC,yes,"75% wins, 41% exposure, avg trade 376, 390 trades in 22 years",high
Packet_2026-12-12_08,nYmqvh6ZLOk,Larry Connors RSI-2 Trading System: Adapted to higher performance,Intraday version with daily 200-day filter,swing,"ES, NQ (try Nifty, Bank Nifty)","Intraday bars, size not given [test setting: 60, 120, 240 min]",RSI(2) < 25 on intraday bars AND price > daily 200-day SMA,number not given,RSI(2) > 75 on intraday bars,Use only the completed daily bar for the SMA,Intraday + daily OHLC,yes,"520 trades in almost 12 years, win rate about 76-77%",medium
Packet_2026-12-12_08,nYmqvh6ZLOk,Larry Connors RSI-2 Trading System: Adapted to higher performance,Double size in favourable volatility,other,Any RSI(2) system,Per trade,"2 units when the volatility condition is true, otherwise 1; condition not given [test setting: ATR(10) > ATR(50)]",number not given,Same exit,Compare with always using 2 units or the average size,OHLC,yes,Raises performance while win rate stays,low
Packet_2026-12-12_08,nYmqvh6ZLOk,Larry Connors RSI-2 Trading System: Adapted to higher performance,Two-index RSI(2) portfolio,swing,ES + NQ (try Nifty + Bank Nifty/Midcap),Daily,Run the same rules on both indices,number not given,Own exit for each,Cap total exposure,OHLC of both,yes,Trades do not fully overlap,medium
Packet_2026-12-12_08,o8mvXpKwDqs,BEST POWER COMPANY OF INDIA !💥 क्या गिरावट एक मौका है?🛑NTPC 🛑JSW ENERGY 🛑 TATA POWER,Buy NTPC when P/E < 10,investing,NTPC (NSE),"Daily P/E, months",Trailing P/E < 10 after a correction [test setting: first day below],number not given,"number not given [test setting: P/E 14, or 12 months]",Use consolidated trailing EPS known on that date,"Price, quarterly EPS history",yes,Bounces whenever P/E < 10,high
Packet_2026-12-12_08,o8mvXpKwDqs,BEST POWER COMPANY OF INDIA !💥 क्या गिरावट एक मौका है?🛑NTPC 🛑JSW ENERGY 🛑 TATA POWER,Follow a large foreign-fund bulk buy,swing,NSE stocks (example JSW Energy),Days-months,Buy next day after a bulk deal > [test setting: Rs 500 crore] by a known long-term fund,number not given,"number not given [test setting: 20, 60, 120 days]",Check the seller too,NSE/BSE bulk-deal data,yes,GQG Rs 713 crore,medium
Packet_2026-12-12_08,rmGUi91d4kc,“Trading statistical edges in crypto” – Brian Blandin,3-day inside-day breakout,swing,"Liquid crypto (try Nifty, gold)",Daily,"If today's high < highest high and low > lowest low of the previous 3 days, place buy stop at the 3-day high and sell stop at the 3-day low",number not given [test setting: opposite side],number not given [test setting: 3-5 days],Cancel the other order after a fill; today is not part of the 3 days,Daily OHLC,yes,number not given,medium
Packet_2026-12-12_08,rmGUi91d4kc,“Trading statistical edges in crypto” – Brian Blandin,Midnight-UTC hour effect,intraday,"BTC, ETH",1 hour from 00:00 UTC,Trade inefficiency in the first hour; direction not given [test setting: fade a move > 1.5 x normal hourly ATR],number not given,"Notes say ""end of session"" [test setting: 01:00-02:00 UTC]",High automatic rebalancing flow,Hourly/minute data,partly,Highest-volume hour,low
Packet_2026-12-12_08,rmGUi91d4kc,“Trading statistical edges in crypto” – Brian Blandin,Liquidity filter by price impact,other,"Crypto, small-cap stocks",Daily,"Trade only if a $20,000-50,000 order moves price < [test setting: 0.5%]",not applicable,not applicable,Use order-book depth or range/volume,"Order book, volume",yes,Avoids hidden slippage,high
Packet_2026-12-12_08,rmGUi91d4kc,“Trading statistical edges in crypto” – Brian Blandin,Narrative sector rotation,swing,"Crypto themes (NFT, DeFi, gaming)",Weeks,Buy tokens of a theme with rising attention and price [test setting: top 4-week return],number not given,Trend fades,Theme found from social media,"Sector token returns, search trends",partly,number not given,low
Packet_2026-12-12_08,s4xx_9L_uEY,3 RSI Trading Strategies (Backtested with 30 Years of Data),RSI(2) 10/80,swing,SPY (try Nifty 50),Daily,Buy at close when RSI(2) crosses below 10,number not given,Sell at close when RSI(2) crosses above 80,Long only,Daily OHLC,yes,number not given (30 years of data in title),high
Packet_2026-12-12_08,s4xx_9L_uEY,3 RSI Trading Strategies (Backtested with 30 Years of Data),"RSI(2) < 10 with ""close above yesterday's high"" exit",swing,SPY (try Nifty 50),Daily,Buy at close when RSI(2) crosses below 10,number not given,Sell at close when close > previous day high,Long only; [test setting: add 200-day SMA filter],Daily OHLC,yes,Improved over the 10/80 version,high
Packet_2026-12-12_08,s4xx_9L_uEY,3 RSI Trading Strategies (Backtested with 30 Years of Data),RSI(14) 100-day momentum regime,positional,"SPY (try Nifty, stocks)",Daily,Long in a bull regime; level not given [test setting: RSI(14) was > 70 in the last 100 days and never < 30],number not given,Bull regime ends [test setting: RSI(14) < 30],100-day lookback,Daily OHLC,yes,number not given,low
Packet_2026-12-12_08,uVtc9bNhsVs,An Introduction to Machine Learning Trading Strategies - Quantpedia Explains (Trading Strategies),LLM/BERT news-sentiment long-short,swing,Liquid stocks (try Nifty 100 F&O),Daily-weekly,"Long the best-sentiment stocks, short the worst [test setting: top and bottom 10%]; trade next open",number not given,number not given [test setting: hold 5 days],Use only news time-stamped before the trade; use a model trained on older data,"News archive, model, OHLC",partly,number not given,medium
Packet_2026-12-12_08,uVtc9bNhsVs,An Introduction to Machine Learning Trading Strategies - Quantpedia Explains (Trading Strategies),CEO voice confidence after results,swing,Large caps,Quarterly,Long when the model hears a confident CEO [test setting: top 20% score],number not given,number not given [test setting: 20-60 days],Same speaker compared with own past calls,"Call audio, model",partly,Predicts performance,low
Packet_2026-12-12_08,uVtc9bNhsVs,An Introduction to Machine Learning Trading Strategies - Quantpedia Explains (Trading Strategies),Use simple models for price/fundamental data,other,All,Any,Start with double sorts or factor ranks; use ML only if it beats them out of sample,not applicable,not applicable,Same data and costs,"Price, fundamentals",yes,Simple = same performance on structured data,high
Packet_2026-12-12_08,xSPGjYBYvJs,"Crazy Silver Price Warning! Most People Have No Idea What's Coming for Silver, MASSIVE Move Ahead!!",Silver extreme gap below 200-day SMA,positional,"Silver (XAGUSD, MCX)",Daily,"Price at an extreme low vs 200-day SMA [test setting: lowest 2% of history] AND in $36-40 support, then close above [test setting: 10-day high]",number not given [test setting: below 36],$100-500 claimed [test setting: first exit: 200-day SMA],"Wait for a turn, do not buy a falling price",Daily silver OHLC,yes,"Strong ""slingshot"" recovery after extreme gaps",medium
Packet_2026-12-12_08,xSPGjYBYvJs,"Crazy Silver Price Warning! Most People Have No Idea What's Coming for Silver, MASSIVE Move Ahead!!",Margin hike after longs have left = short squeeze,futures,"Silver, gold futures",Daily,"After a margin hike, buy a breakout above the base resistance [test setting: 20-day high]",number not given [test setting: base low],number not given,Managed money net short [test setting: bottom 10% of 3 years],"CME margin dates, COT report, OHLC",yes,Shorts forced to cover,medium
Packet_2026-12-12_08,xSPGjYBYvJs,"Crazy Silver Price Warning! Most People Have No Idea What's Coming for Silver, MASSIVE Move Ahead!!",Bitcoin head-and-shoulders breakdown,swing,Bitcoin,Daily,Short on a daily close below the neckline; level not given,number not given [test setting: right-shoulder high],"$25,000-30,000",Pattern must be defined before testing,Daily OHLC,partly,number not given,low
Packet_2026-12-12_08,xVsZ25ZST-8,Short Term Trading Strategies That Work | Book Summary & RealTest Backtest,Gap down + close down above 200 SMA,swing,"Indices, liquid stocks (try Nifty 50, NSE 100)",Daily,"Close > 200-day SMA, open < previous close [test setting: also test open < previous low], close < open; buy next open [test setting: also test same close]",No fixed-% stop (by design),"Time or strength exit; number not given [test setting: 1-5 days, or close > 5-day SMA]","""Lower close"" is unclear: test close < open and close < previous close",Daily OHLC,yes,Strong chance of upward reversal,medium
Packet_2026-12-12_08,xVsZ25ZST-8,Short Term Trading Strategies That Work | Book Summary & RealTest Backtest,No fixed-% stop in short-term mean reversion,other,Mean-reversion systems,Days,"Run the same system with no stop, 2%, 5%, 10% stop",Compare versions,Time exit or bounce exit,Use small size because the loss is open-ended,"Trade list, OHLC",yes,Stops lower CAGR and performance,high
Packet_2026-12-12_08,xVsZ25ZST-8,Short Term Trading Strategies That Work | Book Summary & RealTest Backtest,200-day SMA regime filter,other,All long systems,Daily,Take longs only when close > 200-day SMA,not applicable,not applicable,Compare with no filter,Daily OHLC,yes,"Lower drawdown, fewer bad trades",high
Packet_2026-12-12_08,xu7kMpLbJJs,The Problem with Equal Weight Index Funds,Cap-weight core + small/value tilt instead of equal weight,investing,"Index funds (try Nifty 50, Nifty 50 Equal Weight, Nifty 500 Value 50, Smallcap 250)",Yearly,Hold a cap-weight fund and add a small/value tilt; weights not given [test setting: 80/10/10],none,Rebalance yearly,Compare with equal weight after cost and tax,"Index total returns, expense ratio",yes,Same factor exposure with lower turnover and cost,medium
```

ALL VIDEOS DONE: 16


# Packet_2026-12-12_09 - Answer (28 videos)

**How to read:** "number not given" = the source gave no number. Text in **[test setting: ...]** is my own suggestion so the rule can be backtested; it is NOT from the video. "Probably added by the summariser" = the number is in the AI notes' rule but not in its key points. Claims are unverified. Prices and dates are as stated in the notes. This is research material, not trading advice.


### Video 1: Pre-Election Drift in the Stock Market | Quantpedia | 1HsDdxgy2Ho
**Useful: YES**

**A. Key points**

1. US elections: every even year, the Tuesday after the first Monday of November (2-8 November).
2. Data: S&P 500, 1950-2018, 35 elections.
3. The 5 days after elections show no significant effect; only the days before, including election day, matter.
4. Average gain 0.39% per day before the election, 0.41% per day when election day is included.
5. Claimed return 2.46% per election event (1.23% a year).

**B. Rules**

**Rule 1.1: US pre-election drift**
- Type: swing
- Market: S&P 500 (try Nifty on the same US dates)
- Timeframe: Daily
- Entry: Buy at close 5 trading days before election day as stated; also test 6 days before (see comment)
- Stop: number not given
- Exit: Close on election day
- Conditions: Even years only
- Data needed: Daily closes, election dates
- Testable: yes
- Claim: +2.46% per event, 0.39-0.41% per day, 35 events
- Clarity: high

**Rule 1.2: No trade in the 5 days after the election**
- Type: swing
- Market: S&P 500
- Timeframe: Daily
- Entry: Stay out; no statistically significant move
- Stop: not applicable
- Exit: not applicable
- Conditions: 5 trading days after election day
- Data needed: Same
- Testable: yes
- Claim: Not significant
- Clarity: high


**C. Forecasts to track**

- Next US election test date: 7 November 2028. First check: what happened before 3 November 2026.

**D. Comment**

Timing detail: 2.46% equals 6 x 0.41%, so the result needs 6 daily returns, which means buying at the close 6 trading days before, not 5 (5 days gives about 2.05%). Only 35 events. Worth trying the same method around Indian general elections, but there are very few of them.

### Video 2: VCP Pattern Tutorial: How Blue Chips Deliver 10x Gains | Mark Minervini | Finer Market Points | 7fqtRfrOfAw
**Useful: YES**

**A. Key points**

1. VCP (Mark Minervini): 2 to 8 price contractions, each smaller than the one before, with tight closes at the end.
2. Fundamentals: profit margin > 1%, EPS growth >= 15%, revenue growth >= 10%, accelerating earnings (example 4%, 10%, 52%).
3. Trend: 150-day MA above 200-day MA, both rising; 200-day MA rising for at least 1 to 5 months.
4. Price above 50-day MA, at least 50% above the 52-week low, and within 25% of the 52-week high.
5. Catalysts: institutional volume spikes, new product, supply contract, new CEO, regulatory approval.

**B. Rules**

**Rule 2.1: VCP breakout with trend template**
- Type: swing
- Market: NSE stocks
- Timeframe: Daily
- Entry: Template true; 2-8 pullbacks, each smaller [test setting: <= 75% of the last]; volume dries up in the last one [test setting: < 70% of 50-day avg]; buy a close above the pivot on high volume [test setting: >= 1.5x 50-day avg]
- Stop: number not given [test setting: low of last contraction, max 8%]
- Exit: Target or trend weakens; number not given [test setting: close below 50-day MA]
- Conditions: 150-day MA > 200-day MA, both rising; > 50% above 52-week low; within 25% of high
- Data needed: Daily OHLCV
- Testable: yes
- Claim: "10x gains" in title; no statistics given
- Clarity: medium

**Rule 2.2: Growth filter for VCP stocks**
- Type: investing
- Market: NSE stocks
- Timeframe: Quarterly
- Entry: Net margin > 1%, EPS growth >= 15%, revenue growth >= 10%, EPS growth rising for 3 quarters (4%, 10%, 52% example)
- Stop: not applicable
- Exit: Fails the filter
- Conditions: Combine with VCP
- Data needed: Quarterly results
- Testable: yes
- Claim: number not given
- Clarity: high


**C. Forecasts to track**

- None

**D. Comment**

CORRECTION: the notes say volume dries up AT the breakout. It should dry up BEFORE it and rise on the breakout day, as the notes' own entry rule says. Minervini's usual limit above the 52-week low is lower (about 25-30%) than the 50% here; test both. Automatic detection of contractions depends heavily on the swing settings.

### Video 3: Taking a look at the Larry Connors RSI 2 Strategy | Curtis Daniel Jr | 7hzRuzmA_pg
**Useful: YES**

**A. Key points**

1. Indicators: 200 EMA (trend), 5 EMA (exit), RSI(2) with levels 5 and 95.
2. Long: price above 200 EMA and RSI(2) crosses below 5; enter next open; exit on a close above 5 EMA.
3. Short: price below 200 EMA and RSI(2) crosses above 95; enter next open; exit on a close below 5 EMA.

**B. Rules**

**Rule 3.1: RSI(2) long pullback 5/200/5**
- Type: swing
- Market: Indices, stocks (try Nifty 50)
- Timeframe: Daily (timeframe not stated)
- Entry: Next open after RSI(2) crosses below 5 with close > 200 EMA
- Stop: number not given
- Exit: Close above 5 EMA
- Conditions: Long only above 200 EMA
- Data needed: Daily OHLC
- Testable: yes
- Claim: number not given
- Clarity: high

**Rule 3.2: RSI(2) short pullback 95/200/5**
- Type: swing
- Market: Indices, futures
- Timeframe: Daily (timeframe not stated)
- Entry: Next open after RSI(2) crosses above 95 with close < 200 EMA
- Stop: number not given
- Exit: Close below 5 EMA
- Conditions: Short only below 200 EMA
- Data needed: Daily OHLC
- Testable: yes
- Claim: number not given
- Clarity: high


**C. Forecasts to track**

- None

**D. Comment**

The cleanest version of the Connors rule in this bundle; Video 18 describes the same system wrongly. Test long and short separately: shorting indices usually has a much weaker edge because markets drift up. No stop is given, so a crash day is fully exposed.

### Video 4: 3 ETF Trading Strategies (Backtest & Rules) | Quantified Strategies | 8EmDCJUgnrw
**Useful: YES**

**A. Key points**

1. Turnaround Tuesday: buy SPY at Monday's close if it is below Friday's close; sell when close > yesterday's high or after 5 trading days.
2. Three lower highs and lower lows in a row: buy; sell when close > yesterday's high (notes also say "2 days later").
3. Monthly momentum (Meb Faber, about 2015): SPY, GLD, TLT; one-third in each if 3-month SMA > 10-month SMA; otherwise that third stays in cash (2 signals = 66% invested, 33% cash).

**B. Rules**

**Rule 4.1: Turnaround Tuesday**
- Type: swing
- Market: SPY (try Nifty 50)
- Timeframe: Daily
- Entry: Monday close < last trading day's close: buy at Monday close
- Stop: number not given
- Exit: Close > yesterday's high, or after 5 trading days
- Conditions: If Friday was a holiday use the last trading day
- Data needed: Daily OHLC
- Testable: yes
- Claim: number not given
- Clarity: high

**Rule 4.2: Three lower highs and lower lows**
- Type: swing
- Market: Stock ETFs such as QQQ (try Nifty, Bank Nifty)
- Timeframe: Daily
- Entry: Buy at close of the 3rd day in a row with both lower high and lower low
- Stop: number not given
- Exit: First close > yesterday's high
- Conditions: "2 days later" is unclear: also test a fixed 2-day exit
- Data needed: Daily OHLC
- Testable: yes
- Claim: number not given
- Clarity: medium

**Rule 4.3: 3/10-month momentum on stocks, gold, bonds**
- Type: positional
- Market: SPY, GLD, TLT (try NIFTYBEES, GOLDBEES, long G-Sec fund)
- Timeframe: Monthly
- Entry: At month-end hold 33.3% in each asset whose 3-month SMA > 10-month SMA
- Stop: none
- Exit: At month-end when 3-month SMA < 10-month SMA: move to cash
- Conditions: Unused part in cash/liquid fund
- Data needed: Monthly closes
- Testable: yes
- Claim: number not given
- Clarity: high


**C. Forecasts to track**

- None

**D. Comment**

Three complete rules that use only price. The monthly one is the easiest for a person with a job: one check a month. For Nifty, test whether Monday still has an effect now that weekly expiry days have changed.

### Video 5: 2027 Economic & Market Outlook – Wharton's Jeremy Siegel | Knowledge at Wharton | BkKA-85fZYM
**Useful: PARTLY**

**A. Key points**

1. Fed dot-plot projections missed actual rates by about 80 bps on average over 10 years: trust data, not dots.
2. Shelter/rent in CPI lags market rents; notes give about 30% of core inflation.
3. Lower oil and flat housing costs outside super-luxury support equities.
4. AI capex peaks for about two years, then normalises; that would hurt chip and tech growth rates.
5. Slower AI capex lowers credit pressure and rates, which helps value and consumer stocks.

**B. Rules**

**Rule 5.1: Rotate from AI/tech to value when AI capex growth slows**
- Type: positional
- Market: Russell 1000 Value vs Nasdaq
- Timeframe: Quarterly
- Entry: Combined capex growth of large cloud firms falls for [test setting: 2 quarters in a row]: move to value
- Stop: number not given
- Exit: Rotation complete or tech momentum returns [test setting: tech/value ratio above 10-month SMA]
- Conditions: Confirm with value/growth price ratio
- Data needed: Capex filings, index prices
- Testable: partly
- Claim: number not given
- Clarity: medium

**Rule 5.2: Do not trade on the Fed dot plot**
- Type: macro
- Market: Rates, gold, equities
- Timeframe: Yearly
- Entry: Ignore long-term dots; use 2-year yield trend instead [test setting: 3-month change]
- Stop: not applicable
- Exit: not applicable
- Conditions: Average dot error 80 bps
- Data needed: Fed projections, actual rates
- Testable: yes
- Claim: Average miss 80 bps over 10 years
- Clarity: high


**C. Forecasts to track**

- 2027: AI capex growth normalises about two years after its peak phase; value and consumer stocks benefit.

**D. Comment**

The 80-bps error is a useful number: the Fed's own 50-75 bps projection for 2027 (Packet 07, Video 35) is smaller than its usual mistake. Check the 30% figure: shelter is about one-third of total CPI and a larger share of core.

### Video 6: Today Gold Rate | Gold & Silver Rates in India | Gold Price Prediction in Next 3 months Narasimharao | iDream Money Purse | DVIGVLQhPM8
**Useful: PARTLY**

**A. Key points**

1. Indian gold price = $ per troy ounce (31.1 g) x USD/INR + 15% import duty + landing charges + 3% GST (+ making charges for jewellery).
2. Making charges 6% to 30%: for investment choose coins/bars, not jewellery.
3. Purity: 24K 99.99%, 22K 91.6% (916), 18K 75%; watch for mixing of metals such as rhenium.
4. Holding period at least 2 to 5 years. Gold pays no interest.
5. Small amounts (Rs 100-200) through digital gold; SGBs mentioned. Gold-loan interest can grow and a price fall can bring a margin demand.

**B. Rules**

**Rule 6.1: Fair-value check for Indian gold price**
- Type: other
- Market: MCX gold, jeweller price
- Timeframe: Any day
- Entry: Fair MCX price per 10 g = ($ / 31.1035) x 10 x USD/INR x 1.15; add 3% GST for retail. Compare with the quoted price
- Stop: not applicable
- Exit: not applicable
- Conditions: Update the duty if the government changes it
- Data needed: Spot gold, USD/INR, duty
- Testable: yes
- Claim: 15% duty, 3% GST
- Clarity: high

**Rule 6.2: Trade MCX premium/discount to fair value**
- Type: swing
- Market: MCX gold
- Timeframe: Daily
- Entry: Buy at unusual discount, avoid at unusual premium [test setting: beyond 2 SD of the 1-year average gap]
- Stop: number not given
- Exit: Gap back to average
- Conditions: My extension of the formula; include futures carry
- Data needed: MCX, spot, USD/INR
- Testable: yes
- Claim: number not given
- Clarity: medium

**Rule 6.3: Buy coins/bars, not jewellery, for investment**
- Type: investing
- Market: Physical gold
- Timeframe: 2-5 years
- Entry: Buy 916 or 24K certified in stages on dips
- Stop: number not given
- Exit: After 2-5 years
- Conditions: Saves 6-30% making charges
- Data needed: Jeweller quotes
- Testable: yes
- Claim: Making charge 6-30%
- Clarity: high


**C. Forecasts to track**

- None

**D. Comment**

The formula works: with gold at $3,763.08 and a rupee of 93 it gives about Rs 1,29,400, very near the MCX price of Rs 1,29,701 in Packet 07, Video 45. Cautions: as far as I know, the government stopped issuing new SGBs after 2024 (only exchange buying), and SEBI has warned that digital gold is not a regulated product.

### Video 7: Hedge Fund Manager Teaches Me How To Invest | Coffeezilla | Eli9PirW_BU
**Useful: PARTLY**

**A. Key points**

1. Patrick Boyle: people buy funds after good returns and leave on small falls, so the average investor earns less than the fund.
2. Stocks are ownership of profit-making firms; house prices depend mainly on population, inflation and falling interest rates (falling since 1982).

**B. Rules**

**Rule 7.1: Measure your own "behaviour gap"**
- Type: investing
- Market: Mutual funds
- Timeframe: Yearly
- Entry: Compare your XIRR with the fund's CAGR for the same period
- Stop: not applicable
- Exit: If the gap is more than [test setting: 2% a year], change to automatic SIP only
- Conditions: Use the same dates
- Data needed: Own transactions, fund NAV
- Testable: yes
- Claim: Average investor earns less than the fund
- Clarity: medium


**C. Forecasts to track**

- None

**D. Comment**

The behaviour-gap check is the only useful part and the test form is mine. His view of housing is notable now: if rates are rising (RBI 6.00%), the tailwind he describes has reversed.

### Video 8: How to Backtest a Trading Strategy on Tradingview | TradingLab | OwvElpGjLKI
**Useful: PARTLY**

**A. Key points**

1. How to code and backtest a strategy in TradingView Pine Script: strategy.entry, strategy.close, timestamp date filter, overlay = true.
2. Example: 20 EMA and 50 EMA crossover on closing price.

**B. Rules**

**Rule 8.1: 20/50 EMA crossover, long and short**
- Type: positional
- Market: Any (try Nifty, gold)
- Timeframe: Daily
- Entry: 20 EMA crosses above 50 EMA: long
- Stop: number not given
- Exit: 20 EMA crosses below 50 EMA: close long / go short
- Conditions: Use as a benchmark system
- Data needed: Daily closes
- Testable: yes
- Claim: number not given
- Clarity: high


**C. Forecasts to track**

- None

**D. Comment**

A teaching example, not an edge. Use it as the minimum benchmark: a new trend rule must beat both this and buy-and-hold. In TradingView set commission and slippage by hand, otherwise results look too good.

### Video 9: ✨ Gold & Silver Revaluation: Why You Need To Own Silver & Gold | Andy Schectman Silver & Gold | Smart Silver Trends | PxHyU_GXwv8
**Useful: PARTLY**

**A. Key points**

1. COMEX silver inventory fell from 532 to 326 million ounces: -206 million, about 39%.
2. First two delivery days: gold $5.863 billion and silver $1.283 billion.
3. Margins changed from fixed dollars to a percentage of contract value (9% to as much as 18%); this forces leveraged longs to sell.
4. But if funds are net short at low prices, a margin hike can cause a short squeeze.
5. Premiums on American Eagles and junk silver are rising again.

**B. Rules**

**Rule 9.1: Margin hike when funds are net short = long**
- Type: futures
- Market: Silver, gold
- Timeframe: Days-weeks
- Entry: After a margin hike while managed money is net short [test setting: or lowest 10% of 3 years] and price is near lows [test setting: within 10% of 6-month low]: buy a close above the 5-day high
- Stop: number not given [test setting: recent low]
- Exit: Short-squeeze spike; number not given [test setting: 20-day high or 10 days]
- Conditions: Inventory falling strongly
- Data needed: CME margin notices, COT, COMEX stocks
- Testable: yes
- Claim: Squeeze instead of crash
- Clarity: medium

**Rule 9.2: Margin hike when funds are net long = exit**
- Type: futures
- Market: Silver, gold
- Timeframe: Days
- Entry: Close leveraged longs when a hike is announced and funds are heavily net long
- Stop: not applicable
- Exit: [test setting: Wait 10 days]
- Conditions: Positioning decides the direction
- Data needed: Same
- Testable: yes
- Claim: Leveraged longs forced to sell
- Clarity: high


**C. Forecasts to track**

- None

**D. Comment**

ERROR: 5.863 + 1.283 = about $7.15 billion, not "nearly $9 billion". The notes marked rule 1 as not testable, but CME margin dates and COT data are public, so it is. Comparing the two rules (same event, opposite positioning) is a strong test. COT data is up to a week late.

### Video 10: My Double Bonus Nifty Hedging Strategy | PaisaToBanega | TBAJCWg97I0
**Useful: YES**

**A. Key points**

1. Trend from the Nifty 2-hour chart with 11 EMA.
2. "Double bonus" structure: buy ATM+200, sell ATM+400, buy ATM+600, sell ATM+700 (calls for up, puts for down). Expiry not given.
3. Take only if risk-reward is 1:3 or better (up to 1:4, 1:7, 1:8); otherwise move the last legs to 750 or 800.
4. Risk 3-4% of capital per trade, 6% maximum in total; after a 4% loss, use the remaining 2% for the opposite direction.
5. Also usable on Sensex. Adjust a leg that has moved ITM to lock in profit.

**B. Rules**

**Rule 10.1: Double bull-call (or bear-put) spread on 2-hour 11 EMA cross**
- Type: options
- Market: Nifty, Sensex options
- Timeframe: 2-hour; expiry not given [test setting: next weekly or monthly, at least 7 days]
- Entry: 2-hour close crosses 11 EMA; buy +200, sell +400, buy +600, sell +700, equal lots, only if max reward/max loss >= 3 (rule text says 4)
- Stop: Loss of 4% of capital; max 6% with the reverse trade
- Exit: Manual, about 13% profit (base unclear) or target
- Conditions: For calls, net debit must be <= 75 points for 1:3, <= 60 points for 1:4
- Data needed: Option chain history, 2-hour Nifty
- Testable: yes
- Claim: Risk-reward 1:3 to 1:8
- Clarity: medium

**Rule 10.2: Reverse once with the leftover risk**
- Type: options
- Market: Nifty
- Timeframe: Same
- Entry: After a 4% loss and an opposite 11 EMA cross, open the opposite structure with 2% risk
- Stop: 2%
- Exit: Same
- Conditions: Only one reversal
- Data needed: Same
- Testable: yes
- Claim: number not given
- Clarity: high


**C. Forecasts to track**

- None

**D. Comment**

It is really two debit spreads, not a butterfly. Payoff at expiry per unit: 0 below +200, 200 points from +400 to +600, 300 points above +700, minus the debit; so loss is limited to the debit even in an 800-1,000 point gap. Weakness: Nifty must move over 200 points plus the debit by expiry just to break even, so most trades will lose. Taking profit at 13% while aiming for 1:4 destroys the mathematics.

### Video 11: Option Buying Best Strategy in Tamil 📈 Nifty Options Trading Strategy (100% Practical) | Karthick The Trader | TqzVV_NIcy4
**Useful: YES**

**A. Key points**

1. Option buying: choose delta 0.6-0.8; avoid OTM; ATM suffers in an IV crash (example IV 25 to 21).
2. Nifty moves about 1.2% a day on average (up to about 300 points); some days over 500.
3. Expected range from the day's open and 10-day ATR ("PP Dynamic Zone").
4. Trend start = 9/20 EMA crossover on 5 minutes; enter on the pullback to the 9/20 EMA; 15-minute and 1-hour charts must agree.
5. Avoid very large breakout candles (example 100 points) and sideways days.
6. Risk 20 points, target 40 (1:2 or 1:3). Real slippage: loss 25 instead of 20, profit 35 instead of 40.
7. Capital Rs 25,000-30,000 per lot (premium about 250; bare cost about Rs 17,000).

**B. Rules**

**Rule 11.1: 9/20 EMA pullback with three-timeframe agreement**
- Type: intraday
- Market: Nifty, Sensex options (delta 0.6-0.8)
- Timeframe: 5 min; filters 15 min and 1 hour
- Entry: After a 9/20 EMA cross on 5 min, buy the first pullback that touches the EMAs and closes back in trend [test setting: next bar]; 15 min and 1 hour 9 EMA > 20 EMA (reverse for puts)
- Stop: 20 points (see comment: premium points), below the pullback low
- Exit: 1:2 or 1:3 (40-60 points), or trail in strong trends
- Conditions: Skip if the breakout candle is about 100 points or more; skip sideways days [test setting: 5-min ADX < 20]
- Data needed: 1/5-min Nifty and option data
- Testable: yes
- Claim: Multi-timeframe filter cuts false trades sharply
- Clarity: medium

**Rule 11.2: Slippage-adjusted reward-to-risk**
- Type: other
- Market: Index options
- Timeframe: Per trade
- Entry: Backtest with loss 25 instead of 20 and profit 35 instead of 40
- Stop: not applicable
- Exit: not applicable
- Conditions: Real ratio becomes 1.4:1, not 2:1
- Data needed: Trade log
- Testable: yes
- Claim: -5 points on each side
- Clarity: high

**Rule 11.3: ATR day-range exhaustion filter**
- Type: intraday
- Market: Nifty
- Timeframe: Daily/5 min
- Entry: No new trend entry when price has already moved [test setting: >= 80%] of 10-day ATR from the open
- Stop: not applicable
- Exit: not applicable
- Conditions: Based on the "Dynamic Zone" idea
- Data needed: Daily ATR, intraday
- Testable: yes
- Claim: Average day about 1.2%
- Clarity: medium


**C. Forecasts to track**

- None

**D. Comment**

Points are mixed up in the notes: 20 index points cannot cost 45-50 premium points with delta 0.6-0.8 (it is about 12-16). It is probably the reverse: 20 premium points is about 45-50 index points at lower delta. After his own slippage the real ratio is 35:25 = 1.4:1, so the needed win rate rises from 33% to about 42%.

### Video 12: THE LITTLE BOOK OF VALUATION (BY ASWATH DAMODARAN) | The Swedish Investor | WMdnaRQ4EOE
**Useful: YES**

**A. Key points**

1. Damodaran: use relative valuation (P/E adjusted for growth) to screen, then intrinsic value (DCF) to decide.
2. Margin of safety: buy only if at least 40% undervalued at your required return (example 15%); 10% is not enough.
3. Declining firms: value survival and default separately with probabilities; liquidation value matters more than future profit.
4. Cyclical/commodity firms: use 10-year average commodity price, or average margin over a full cycle.

**B. Rules**

**Rule 12.1: 40% margin of safety**
- Type: investing
- Market: Stocks
- Timeframe: Years
- Entry: Price <= 60% of DCF value at a 15% discount rate
- Stop: number not given
- Exit: number not given [test setting: price >= fair value]
- Conditions: First screen by growth-adjusted P/E
- Data needed: Cash flows, price
- Testable: partly
- Claim: number not given
- Clarity: high

**Rule 12.2: Normalised earnings for cyclicals**
- Type: investing
- Market: Metals, oil, cement, sugar
- Timeframe: Yearly
- Entry: Buy when price / normalised EPS is low [test setting: < 10]; normalised EPS uses the 10-year average commodity price or margin
- Stop: number not given
- Exit: [test setting: Sell when current margin is > 1.3x the 10-year average]
- Conditions: Do not use a low current P/E at the top of a cycle
- Data needed: 10-year margins, commodity prices
- Testable: yes
- Claim: Avoids buying the cycle top
- Clarity: high

**Rule 12.3: Probability value for declining firms**
- Type: investing
- Market: Weak/indebted companies
- Timeframe: Yearly
- Entry: Value = P(survive) x going-concern value + P(default) x liquidation value; buy only well below [test setting: 60%]
- Stop: number not given
- Exit: number not given
- Conditions: Look at asset value first
- Data needed: Balance sheet, credit rating
- Testable: partly
- Claim: number not given
- Clarity: medium


**C. Forecasts to track**

- None

**D. Comment**

The notes marked the cyclical rule untestable, but 10-year average margins make it fully testable for Tata Steel, Hindalco and similar. It agrees with Video 17's "low P/E is the exit signal". A 15% discount rate already has a safety margin, so asking for 40% more will find very few Indian quality stocks.

### Video 13: Do Stocks Return 10% on Average? | Ben Felix | Yl3NxTS_DgY
**Useful: YES**

**A. Key points**

1. US stocks 1950-2023: 11.32% nominal, 7.63% real; last 20 years 9.81% nominal, 7.16% real. 1900-1950 real return only 5.57%.
2. Fama and French (2002): 1951-2000 excess return came from rising valuations; high valuation means lower future return.
3. Removing about 2% of "good luck" gives a US real return of about 5.28%.
4. 1900-2023: ex-US 4.35% real, global 5.16% real. Simulation over 38 developed markets: international median 5.28%, domestic 4.78% real.
5. PWL Capital planning figure: 4.62% real for global stocks, about 7.08% nominal after fees with 2.5% inflation. US valuation at the 97th percentile.

**B. Rules**

**Rule 13.1: Plan with about 4.6% real return, not 10-11% nominal**
- Type: investing
- Market: Global equities, retirement planning
- Timeframe: Decades
- Entry: Expected nominal return = 4.62% real + local inflation - fees (about 7.08% at 2.5% inflation)
- Stop: not applicable
- Exit: Review yearly
- Conditions: Lower it when valuation is at an extreme (97th percentile)
- Data needed: Inflation, valuation data
- Testable: partly
- Claim: Global 5.16% real (1900-2023)
- Clarity: high

**Rule 13.2: Lower expected return when valuations are extreme**
- Type: investing
- Market: Equity index
- Timeframe: 10 years
- Entry: [test setting: When P/E or CAPE is above its 90th percentile, reduce equity weight by 10-20 points]
- Stop: number not given
- Exit: [test setting: Back below 70th percentile]
- Conditions: Not a timing tool for the short term
- Data needed: Index P/E, 10-year returns
- Testable: yes
- Claim: High valuation = lower expected return
- Clarity: medium


**C. Forecasts to track**

- Long-term global equity return: 4.62% real (PWL Capital).

**D. Comment**

Very useful for retirement maths: many Indian plans assume 12% or more. For a rupee plan add Indian inflation (about 5-6% now), which gives about 10% nominal; that conversion is mine, not from the video. Valuation is poor at timing: markets can stay expensive for years.

### Video 14: Silver Is in Shortage. Its Price Collapsed Anyway. | Money Unpacked | a2S0zr6uylI
**Useful: YES**

**A. Key points**

1. Silver fell from $115.08 (futures) / $121.65 (spot) to $43.17, a 62.5% crash, despite six years of deficits (746 million oz since 2021; 35 million oz expected in 2026).
2. 35 million oz is only about 3% of demand (1.081 billion oz). ETPs hold 1.25 billion oz, about 35 times the deficit; net outflow of 45 million oz covered it all.
3. High prices cut demand in 2026: total -5%, jewellery -22%, silverware -17%; solar uses less silver per cell.
4. US 10-year yield above 5.1% makes non-yielding metals costly to hold.
5. COMEX contract 5,000 oz. After a 31.4% one-day crash on 30 Jan, CME raised margin from 11% to 15% (+36% collateral).
6. 24 Nov: AI rally plus hot CPI moved money out of metals; spot touched $38.20.

**B. Rules**

**Rule 14.1: ETP flow vs deficit filter**
- Type: positional
- Market: Silver
- Timeframe: Monthly
- Entry: Hold/buy silver only when ETP flows are net positive
- Stop: Exit when yearly ETP outflow > yearly deficit (45 vs 35 million oz)
- Exit: Re-enter when inflows resume [test setting: 2 months in a row]
- Conditions: Ignore "shortage" headlines alone
- Data needed: ETP holdings, Silver Institute deficit
- Testable: yes
- Claim: Outflows explain the crash despite a deficit
- Clarity: high

**Rule 14.2: US 10-year yield filter for metals**
- Type: macro
- Market: Gold, silver
- Timeframe: Daily
- Entry: Exit or avoid new longs when the 10-year yield > 5.0% and Fed rate is restrictive (3.75-4.0% or more)
- Stop: number not given
- Exit: Re-enter when yield < 4.5% and the Fed signals cuts
- Conditions: Both conditions
- Data needed: 10-year yield, Fed rate
- Testable: yes
- Claim: Opportunity cost drives money to bonds
- Clarity: high

**Rule 14.3: Gold/silver ratio extreme low**
- Type: swing
- Market: Gold vs silver
- Timeframe: Weeks-months
- Entry: Ratio <= 43 (zone 40-43): exit silver or go long gold / short silver with equal money value
- Stop: number not given [test setting: ratio 35]
- Exit: Ratio 75-80
- Conditions: Silver over-extended
- Data needed: Gold and silver daily
- Testable: yes
- Claim: Returns to 75-80
- Clarity: high

**Rule 14.4: Exit on a margin hike in a parabolic move**
- Type: futures
- Market: Silver, gold
- Timeframe: Days
- Entry: Close longs when margin is raised (example 11% to 15%) during a parabolic rally or after a crash day
- Stop: Immediate
- Exit: Immediate
- Conditions: Parabolic [test setting: > 40% above 200-day SMA]
- Data needed: CME notices, OHLC
- Testable: yes
- Claim: Triggers forced selling
- Clarity: high

**Rule 14.5: Hot CPI + tech rally = reduce metals**
- Type: macro
- Market: Silver, gold
- Timeframe: Days
- Entry: CPI above forecast and Nasdaq up strongly [test setting: > 1.5%] on the same day
- Stop: number not given
- Exit: Price stabilises at support; number not given
- Conditions: Capital rotation
- Data needed: CPI surprise, Nasdaq, silver
- Testable: yes
- Claim: 24 Nov: spot slipped to $38.20
- Clarity: medium


**C. Forecasts to track**

- 2026 silver deficit 35 million oz; gold/silver ratio returning to 75-80 (already about 84 in Video 20).

**D. Comment**

The best silver analysis in the bundle: it explains why "shortage" did not stop a crash, and it directly answers videos 9, 16, 25 and 28. The yield filter would currently say NO new gold or silver longs (10-year at 5.02% in Packet 07). The 62.5% is from the futures high; from the spot high it is about 64.5%.

### Video 15: Dividend Basics and WARNING: Important Dates for Dividends and Dividend Research Tips | The Fire Grind | dknkvA0LjNU
**Useful: PARTLY**

**A. Key points**

1. Four dates: declaration, ex-dividend, record, payout. You must own the stock before the ex-date.
2. Payout ratio below 70%, better below 50%; above 100% is a red flag.
3. Yield above 8% is suspicious: check cash flow and sustainability.
4. Use cash flow, not only earnings; check 5-year revenue and earnings growth and the 10-20 year industry outlook.
5. Price drops by about the dividend on the ex-date, so quick dividend "flipping" does not work.

**B. Rules**

**Rule 15.1: Dividend safety screen**
- Type: investing
- Market: Dividend stocks (NSE)
- Timeframe: Yearly
- Entry: Payout < 70% (prefer < 50%), positive net cash flow [test setting: FCF covers dividend], 5-year revenue and EPS growth > 0, yield < 8%
- Stop: not applicable
- Exit: Payout > 100% or negative cash flow
- Conditions: Yield > 8% needs extra checks
- Data needed: Annual reports
- Testable: yes
- Claim: number not given
- Clarity: high

**Rule 15.2: Dividend flipping does not pay (control test)**
- Type: swing
- Market: Dividend stocks
- Timeframe: Days
- Entry: Buy close before ex-date, sell at ex-date open/close
- Stop: not applicable
- Exit: Ex-date
- Conditions: Include tax and costs
- Data needed: Ex-dates, OHLC
- Testable: yes
- Claim: Price falls by the dividend amount
- Clarity: high


**C. Forecasts to track**

- None

**D. Comment**

This correctly contradicts the "free money dividend arbitrage" in Packet 07, Video 15. For Indian PSU stocks (e.g. Coal India type), a yield near or above 8% can come from one-time special dividends, so use regular dividends only. In India dividends are taxed at your slab rate, which makes flipping even worse.

### Video 16: Gold & Silver Price Prediction 2027: Gold vs Silver - Will Silver Beat Gold? | Inner Habit With Shruti Doctor | fCqghaS8n3Y
**Useful: PARTLY**

**A. Key points**

1. Silver is now mainly an industrial metal (EVs, batteries, chips, electronics); notes claim about 90% industrial use.
2. Gold likely stays within plus/minus 10% of its recent high, helped by central banks.
3. Silver target above Rs 4,00,000 per kg in 12 to 24 months.
4. Crude imports, dollar demand, the rupee and inflation are linked in India.

**B. Rules**

**Rule 16.1: Accumulate silver for Rs 4,00,000 per kg**
- Type: investing
- Market: Silver (MCX, ETF)
- Timeframe: 12-24 months
- Entry: Buy dips when industrial demand news is positive; level not given
- Stop: number not given
- Exit: Rs 4,00,000 per kg or above
- Conditions: Wait for ETP inflows (Video 14)
- Data needed: MCX silver
- Testable: partly
- Claim: Rs 4,00,000 target
- Clarity: low

**Rule 16.2: Gold range trade**
- Type: swing
- Market: Gold
- Timeframe: Months
- Entry: Buy near -10% and sell near +10% of the recent high/base
- Stop: number not given [test setting: -12%]
- Exit: +10% side
- Conditions: Range must hold
- Data needed: Gold daily
- Testable: yes
- Claim: Plus/minus 10% range
- Clarity: low


**C. Forecasts to track**

- Silver above Rs 4,00,000 per kg by about Dec 2027-Dec 2028 (video date not given).
- Gold within plus/minus 10% of its recent high.

**D. Comment**

The 90% figure looks wrong; as far as I know industrial use is roughly 55-60% of silver demand. With silver near $44, rupee 93 and 15% duty, fair price is about Rs 1,51,000 per kg, so the target needs about 2.6 times, i.e. about $116, close to the January peak. That is possible only in another extreme rally.

### Video 17: Solar Manufacturing ನ ಅವಕಾಶಗಳು! ಮುಂದಿನ ದೊಡ್ಡ Growth Story ಆಗುತ್ತಾ ಈ Sector? | Stock Market Kannada | fW04KXc6s_8
**Useful: YES**

**A. Key points**

1. Chain: polysilicon (all imported), ingot/wafer 8.12 GW, cell 42 GW, module 233 GW. Notes say module is 7x cell capacity; the numbers give about 5.5x.
2. Module use only 35-40%; profit is at the cell stage.
3. Price April 2026 (JMK Research): non-DCR TOPCon Rs 14.20 per watt, DCR Rs 22.30; gap about Rs 8 because of ALMM rules.
4. EBITDA margin: integrated about 31%, partly integrated 17.6%, module-only 7.7%.
5. Track: EBITDA per watt, DCR share of sales, cell/module capacity ratio, speed of turning orders into revenue.
6. A very low P/E at peak profit is an exit signal, not a buy signal.
7. Watch: monthly ALMM list; cell capacity reaching 60-80 GW = margin pressure; module use rising to 50-65% = good.

**B. Rules**

**Rule 17.1: Prefer cell makers over module assemblers**
- Type: investing
- Market: NSE solar manufacturers
- Timeframe: Quarterly
- Entry: Own cell capacity is large [test setting: cell/module ratio >= 0.5], high DCR share, EBITDA margin near 31%
- Stop: number not given
- Exit: Cell capacity exceeds demand and margins fall
- Conditions: DCR/non-DCR gap still about Rs 8 [test setting: > Rs 4]
- Data needed: Company filings, JMK prices
- Testable: yes
- Claim: EBITDA 31% vs 17.6% vs 7.7%
- Clarity: high

**Rule 17.2: Sector exit on cell overcapacity**
- Type: investing
- Market: Solar sector
- Timeframe: Monthly
- Entry: Stay invested while cell capacity < demand (about 60 GW)
- Stop: number not given
- Exit: Exit when ALMM cell capacity passes 60-80 GW or the DCR price gap closes
- Conditions: Check the list monthly
- Data needed: MNRE ALMM list, prices
- Testable: yes
- Claim: Margins compress after that
- Clarity: high

**Rule 17.3: Low P/E on peak profit = sell, for cyclicals**
- Type: investing
- Market: Cyclical manufacturers
- Timeframe: Quarterly
- Entry: No buying when P/E is at its 5-year low AND margin at its 5-year high
- Stop: number not given
- Exit: Reduce when both are true
- Conditions: Price trend can confirm [test setting: below 200-day MA]
- Data needed: P/E, EBITDA margin
- Testable: yes
- Claim: Profits fall afterwards
- Clarity: high

**Rule 17.4: Module makers only when plant use improves**
- Type: investing
- Market: Module assemblers
- Timeframe: Quarterly
- Entry: Capacity use rises from 35-40% to 50-65%
- Stop: number not given
- Exit: Use stays at 35-40%
- Conditions: Low entry barriers
- Data needed: Filings
- Testable: yes
- Claim: number not given
- Clarity: high


**C. Forecasts to track**

- Margin pressure when Indian cell capacity reaches 60-80 GW (from 42 GW).

**D. Comment**

The best Indian sector framework in this packet: every step has a number and a monthly public data source. Capacity announcements come earlier than the ALMM list, so shares will probably peak before 60 GW is listed; watch order books and new capex plans.

### Video 18: Larry Connors RSI-2 D1 Strategy - Part 3 | Trading Highlights | Project Trade | gBxZ-h70Zwo
**Useful: PARTLY**

**A. Key points**

1. RSI-2 system on forex daily charts with levels 5 and 95.
2. If AUD/USD and NZD/USD both signal, compare them through AUD/NZD and trade the weaker (short) or stronger (long) one.
3. Risk 1% of capital per 1x ATR(14) to set lot size.
4. Exit on a close across the 5-period average.

**B. Rules**

**Rule 18.1: RSI-2 forex, CORRECTED version**
- Type: swing
- Market: Major forex pairs
- Timeframe: Daily
- Entry: Long: RSI(2) < 5 and close > 200-period MA. Short: RSI(2) > 95 and close < 200-period MA
- Stop: 1x ATR(14) used for size; fixed stop not clear
- Exit: Long: close above 5-period MA. Short: close below 5-period MA
- Conditions: Corrected from the notes, see comment
- Data needed: Daily OHLC
- Testable: yes
- Claim: number not given
- Clarity: medium

**Rule 18.2: As written in the notes (probably wrong)**
- Type: swing
- Market: Forex
- Timeframe: Daily
- Entry: Short: RSI(2) > 95 and price < 5-period MA. Long: RSI(2) < 5 and price > 5-period MA
- Stop: 1x ATR
- Exit: Short: close above 5 MA. Long: close below 5 MA
- Conditions: Run only to confirm it gives almost no trades
- Data needed: Daily OHLC
- Testable: yes
- Claim: number not given
- Clarity: low

**Rule 18.3: Pick one of two correlated signals**
- Type: swing
- Market: AUD/USD vs NZD/USD
- Timeframe: Daily
- Entry: When both signal short, short the one that is weaker on today's AUD/NZD candle; opposite for longs
- Stop: not applicable
- Exit: not applicable
- Conditions: Avoids double exposure to the dollar
- Data needed: Daily OHLC
- Testable: yes
- Claim: number not given
- Clarity: high

**Rule 18.4: 1% risk per 1 ATR**
- Type: other
- Market: Any
- Timeframe: Per trade
- Entry: Lots = (capital x 1%) / (ATR(14) x point value)
- Stop: 1x ATR
- Exit: not applicable
- Conditions: Same for all pairs
- Data needed: ATR
- Testable: yes
- Claim: number not given
- Clarity: high


**C. Forecasts to track**

- None

**D. Comment**

The entry in the notes is close to impossible: after a fall strong enough for RSI(2) < 5, price will almost always be BELOW its 5-day average. The trend filter must be the 200-period average, as in Video 3, and the exits are reversed too. The pair-selection idea can be used for Nifty vs Bank Nifty when both signal.

### Video 19: (title not given) | (channel not given) | hM6hiV7M6MM
**Useful: PARTLY**

**A. Key points**

1. Title and channel are missing in the source. Topic: dividend vs growth investing.
2. Growth beat dividend/value over 25 years (Vanguard index comparison), especially with near-zero rates.
3. Buybacks at high prices destroy value (examples: Meta in 2021, Dollar General).
4. Mix: growth index for retirement, dividend stocks for visible cash flow.

**B. Rules**

**Rule 19.1: Judge buybacks by valuation**
- Type: investing
- Market: Stocks with buybacks
- Timeframe: Yearly
- Entry: Positive only if the buyback is done at low valuation [test setting: P/E below own 5-year median]
- Stop: number not given
- Exit: Negative sign if done at a 5-year high valuation
- Conditions: Check net share count really falls
- Data needed: Buyback dates, P/E, share count
- Testable: yes
- Claim: Peak-price buybacks destroy value
- Clarity: medium


**C. Forecasts to track**

- None

**D. Comment**

The buyback-valuation test connects well with the NIIT Learning Systems buyback (Packet 07, Video 29). The growth win depended on falling rates; with rates rising now it may not repeat.

### Video 20: Did You See What Just Rescued Silver Today? Will It Hold? | METALSTORM | iT8w9fLIJew
**Useful: YES**

**A. Key points**

1. 11 Dec: silver $43.86 (+1.38%), range $42.32-44.59, after -8.2% on 10 Dec.
2. The bounce came as the dollar index fell from a 21-month high of 105.76 towards 105.00.
3. Fed at 4.00-4.25%; futures price 50-75 bps more in 2027; core CPI 0.2% MoM.
4. Resistance: 20 EMA $45.50, then $47.28 (10 Dec high). Support: $40.00, then $38.20.
5. RSI(14) 42.8: needs > 50 and a close above 20 EMA to show buyers in control.
6. Gold/silver ratio about 84: silver cheap against gold, but this is not a timing signal. Buy in stages near $40.

**B. Rules**

**Rule 20.1: 20 EMA + RSI 50 regime for silver**
- Type: swing
- Market: Silver (XAGUSD, MCX)
- Timeframe: Daily
- Entry: Daily close above 20 EMA ($45.50) and RSI(14) > 50; stricter: also above $47.28
- Stop: $40.00 or $38.20
- Exit: $47.28, or trail the 20 EMA
- Conditions: Below both = bounce inside a downtrend
- Data needed: Daily OHLC
- Testable: yes
- Claim: number not given
- Clarity: high

**Rule 20.2: Dollar-index reversal scalp**
- Type: intraday
- Market: Silver
- Timeframe: Intraday
- Entry: DXY turns down from a new high (> 105.70) while silver holds support $42.30-42.50
- Stop: Below $42.00
- Exit: 20 EMA $45.50, or DXY back above 105.76
- Conditions: Fresh 21-month DXY high
- Data needed: Intraday DXY, silver
- Testable: yes
- Claim: Silver +1.38% on 11 Dec
- Clarity: medium

**Rule 20.3: Gold/silver ratio > 84: add silver after reversal**
- Type: positional
- Market: Silver vs gold
- Timeframe: Weeks-months
- Entry: Ratio > 84 and silver bases near $40, then RSI > 50
- Stop: $38.20
- Exit: Ratio 65-70
- Conditions: Ratio alone is not a trigger
- Data needed: Gold, silver daily
- Testable: yes
- Claim: Silver undervalued
- Clarity: high

**Rule 20.4: Other central banks hiking caps the dollar**
- Type: macro
- Market: Gold, silver
- Timeframe: Weeks
- Entry: Watch metals for a bounce when ECB, BOE or BOJ hike or sound hawkish while the dollar is at an extreme
- Stop: DXY makes a new high
- Exit: Fed turns more hawkish
- Conditions: Policy dates
- Data needed: Rates, DXY
- Testable: partly
- Claim: number not given
- Clarity: low


**C. Forecasts to track**

- Dec 2026: silver above $45.50 to $47.28; below $40.00 to $38.20. Ratio to 65-70.

**D. Comment**

Rule 1 as priced is poor: buying at 45.50 with stop 40.00 for a target of 47.28 risks 5.50 to make 1.78, so use the trailing exit and a tighter stop. Rule 2's entry of $42.30 was not even touched (low $42.32), so it was written after the move. Best use: ratio for direction, 20 EMA + RSI 50 for timing.

### Video 21: Top 20 | Stock Market | Top 20 Stocks | Business News |Anuj Singhal | CNBC Awaaz | CNBC Awaaz. | kG4Eh2LQ_Yw
**Useful: PARTLY**

**A. Key points**

1. Results show, probably late July 2026 (Escorts' results due 3 August), so price levels are old.
2. Strong: Supreme Petrochem (revenue +22%, EBITDA 116 to 332 crore, margin 19.5%, PAT 82 to 237, capex Rs 325 crore); Balaji Amines (revenue +28%, margin 25.5%, PAT 38 to 75 crore, sell-on-news risk); Senores Pharma (revenue +36%, EBITDA +87%, margin 22% to 30%, PAT +56%); Usha Martin (revenue +16%, EBITDA +44%, margin about 16% to 20%, PAT +41%); CCL (revenue +14%, EBITDA +22%, profit +61%); Wheels India (revenue +18%, EBITDA +20%, profit +28%).
3. BEL: revenue +25% to Rs 5,500 crore vs 5,100 expected; order book Rs 72,000-73,000 crore; margin pressure.
4. Financials: Northern Arc (AUM +26%, NII +44%, PAT +18%, gross NPA 1.2% to 1%, credit cost 3% to 2.6%); Capri Global (AUM +62%, income +57%, PAT 175 to 353 crore).
5. Happiest Minds: revenue +4% QoQ, EBIT margin 17.5%, EBITDA margin +220 bps, profit +10.5% QoQ. Tata Power revenue +5-6%. Godfrey Phillips: volume only -2% despite tax and price increases.
6. Weak: Tata Chemicals (soda-ash price pressure, losses).
7. HDFC Bank: internal review of 2017-2021 deposit matters finished, no major problem found. Medanta: weekly breakout. Shipping Corp: about +10% in recent sessions after a correction. Motherson Wiring: +4% with volume.

**B. Rules**

**Rule 21.1: Escorts base near support**
- Type: swing
- Market: Escorts (NSE)
- Timeframe: Daily
- Entry: Reversal from Rs 2,850-2,900 [test setting: close above prior day high]
- Stop: number not given [test setting: close below 2,850]
- Exit: number not given
- Conditions: Level from about July 2026, recheck
- Data needed: Daily OHLC
- Testable: yes
- Claim: number not given
- Clarity: low

**Rule 21.2: GRSE falling-trendline breakout**
- Type: swing
- Market: Garden Reach Shipbuilders
- Timeframe: Daily
- Entry: Close above the falling trendline after a 25% correction and sideways base [test setting: with volume 1.5x]
- Stop: number not given [test setting: base low]
- Exit: number not given
- Conditions: Do not buy before the break
- Data needed: Daily OHLCV
- Testable: partly
- Claim: number not given
- Clarity: low

**Rule 21.3: IT continuation after a Kospi fall**
- Type: swing
- Market: Infosys, LTIMindtree, Nifty IT
- Timeframe: 2-3 days
- Entry: Kospi falls sharply [test setting: >= 2%] and Nifty IT has risen 2 days in a row: buy day 2 or 3
- Stop: number not given
- Exit: [test setting: Day 3 close]
- Conditions: Money moves from Korean tech to Indian IT
- Data needed: Kospi, Nifty IT daily
- Testable: yes
- Claim: 3-day continuation
- Clarity: medium


**C. Forecasts to track**

- None

**D. Comment**

The IT-vs-Kospi link also appears in Packet 07, Video 31, from a different source: two independent mentions make it worth testing. The notes say Capri's AUM crossed Rs 400 crore, but PAT of 353 crore makes that impossible (transcript may be wrong). A better general test: buy stocks with margin up more than 300 bps and PAT up more than 40%.

### Video 22: Ben Felix Model Portfolio (Rational Reminder, PWL Capital) Review & ETFs | Optimized Portfolio | lPlC_Miyz70
**Useful: PARTLY**

**A. Key points**

1. 100% equity version: 42% US total market (VTI), 24% developed ex-US (VEA), 12% emerging (VWO), 14% US small value (AVUV), 8% international small value (AVDV).
2. 80/20 version: 34% VTI, 19% VEA, 10% VWO, 11% AVUV, 6% AVDV, 20% bonds.
3. Based on the Fama-French five factors; market beta explains about two-thirds of returns, and adding size and value explains over 90%.

**B. Rules**

**Rule 22.1: Global core + 22% small-value tilt**
- Type: investing
- Market: Global ETFs
- Timeframe: Yearly rebalance
- Entry: VTI 42%, VEA 24%, VWO 12%, AVUV 14%, AVDV 8%
- Stop: none
- Exit: Rebalance to targets; frequency not given [test setting: yearly]
- Conditions: 80/20 version adds 20% bonds
- Data needed: ETF total returns
- Testable: yes
- Claim: Small and value beat over long periods
- Clarity: high


**C. Forecasts to track**

- None

**D. Comment**

Clear allocation; both versions add up to 100%. The notes say size and value "add 90%", but it means the total rises to about 90%. US-listed ETFs can bring US estate-tax issues for non-US investors above a limit, so check Ireland-listed options; AVUV/AVDV history is also short.

### Video 23: A Simple Sector ETF Rotation Strategy That Beats The Market | Follow the Money | mjMign0XPXY
**Useful: YES**

**A. Key points**

1. Nine S&P sector ETFs: XLB, XLE, XLF, XLI, XLK, XLP, XLU, XLV, XLY.
2. Rank by trailing total return (with dividends); hold the top 1 (100%), top 2 (50% each) or top 3 (33% each).
3. Rebalance monthly, quarterly (his choice), half-yearly or yearly. Look-back length not given in the notes.

**B. Rules**

**Rule 23.1: Top-3 sector momentum**
- Type: positional
- Market: US sector ETFs (try NSE sector indices/ETFs)
- Timeframe: Quarterly
- Entry: On the rebalance date buy the top 1, 2 or 3 sectors by trailing total return; look-back not given [test setting: 3, 6, 12 months]
- Stop: number not given [test setting: cash if index < 200-day SMA]
- Exit: Sell sectors that leave the top list on the rebalance date
- Conditions: Equal weights
- Data needed: Sector total-return index
- Testable: yes
- Claim: "Beats the market" in title; number not given
- Clarity: medium


**C. Forecasts to track**

- None

**D. Comment**

Very suitable for NSE sector indices, where long data exists. The missing look-back is the key parameter, so test all and look for a stable area instead of the best one. Holding one sector is too risky; top 3 is the sensible choice. Taxes on quarterly switching can remove much of the edge in India.

### Video 24: 🌟 URGENT! Gerald Celente & Lynette Zang Reveal The Truth About Silver & Gold Price Suppression | Smart Silver Trends | nPpdQdNhvNc
**Useful: PARTLY**

**A. Key points**

1. Gold falls in market crashes because investors sell it to cover losses.
2. Late 1970s: gold rose strongly although US rates were 10-20%.
3. Taiwan and Japan import about 98% of their energy: energy shocks hit them hardest.
4. 2022: the Fed hiked 75 bps after guiding 50 bps; trust in guidance fell.
5. China restricting physical silver exports widens the gap between paper and physical prices.

**B. Rules**

**Rule 24.1: Buy the gold dip caused by an equity sell-off**
- Type: positional
- Market: Gold
- Timeframe: Weeks-months
- Entry: S&P/Nifty falls 10% or more and gold falls with it [test setting: -5%]: buy in parts
- Stop: number not given
- Exit: Equities stabilise and gold recovers; number not given [test setting: prior gold high]
- Conditions: No leverage
- Data needed: Gold, equity daily
- Testable: yes
- Claim: Forced selling is temporary
- Clarity: medium

**Rule 24.2: Avoid energy importers in an oil shock**
- Type: macro
- Market: Japan, Taiwan ETFs (India as a test case)
- Timeframe: Months
- Entry: Brent rises > 20% [test setting: in 60 days]: underweight/short countries importing > 95% of energy
- Stop: number not given
- Exit: Oil normalises or central-bank stimulus
- Conditions: Compare with exporters
- Data needed: Brent, country ETFs
- Testable: yes
- Claim: 98% import dependence
- Clarity: high

**Rule 24.3: Hike bigger than guided: cut equity longs**
- Type: macro
- Market: Equity index
- Timeframe: Event
- Entry: Actual hike exceeds guidance/consensus by 25 bps or more (75 vs 50)
- Stop: number not given
- Exit: Policy normalises or index bases at support
- Conditions: Use the same test for RBI
- Data needed: Policy dates, consensus, index
- Testable: yes
- Claim: Credibility falls
- Clarity: high

**Rule 24.4: Silver export ban + falling paper price = buy**
- Type: positional
- Market: Silver
- Timeframe: Months
- Entry: A major producer announces an export ban and price dips
- Stop: number not given
- Exit: Deficit normalises; number not given
- Conditions: Check ETP flows too
- Data needed: News dates, silver
- Testable: partly
- Claim: Physical shortage vs paper price
- Clarity: low


**C. Forecasts to track**

- None

**D. Comment**

Counter-example inside this bundle: the RBI surprised by 25 bps in December (50 vs 25 expected) and Nifty still rose 50.40 points that day. In the 1970s inflation was higher than rates for much of the period, so real rates mattered, not nominal rates; today's yields above 5% are a real obstacle. Rule 1 fits Packet 07, Video 12: wait until margin selling is finished.

### Video 25: It'll Happen Overnight! Prepare for the BIGGEST Gold & Silver Rally in 50 Years - Michael Oliver | Money Sense | oC7IEPXUYmU
**Useful: PARTLY**

**A. Key points**

1. Michael Oliver: gold and silver gave new intermediate up-signals on a Friday close; exact level not given.
2. Past gold bull markets made about 8 times the low (1976-1980; to 2011). From the 2015 low this gives $8,500; up to $20,000 with money growth.
3. Silver: six-year deficit, still far below money-growth value; target $500 or higher.
4. In crashes (Dec 1974, Oct 1987, Oct 2008) gold rises or recovers within months while stocks keep falling.
5. Large bank stocks show very weak long-term momentum.

**B. Rules**

**Rule 25.1: Friday-close breakout from congestion**
- Type: swing
- Market: Gold, silver
- Timeframe: Weekly
- Entry: Friday close above the congestion zone; level not given [test setting: highest weekly close of 8 weeks]
- Stop: number not given [test setting: zone low]
- Exit: number not given [test setting: 10-week SMA]
- Conditions: Weekly closes only
- Data needed: Weekly OHLC
- Testable: yes
- Claim: Start of a recovery phase
- Clarity: low

**Rule 25.2: Buy gold after a liquidity-crisis low**
- Type: positional
- Market: Gold
- Timeframe: Months
- Entry: After a crash month (S&P -15% [test setting: in 2 months]), buy when gold closes above its [test setting: 50-day SMA]
- Stop: number not given
- Exit: [test setting: 12 months]
- Conditions: Examples 1974, 1987, 2008
- Data needed: Gold, S&P daily
- Testable: yes
- Claim: Recovers its old high within months
- Clarity: medium


**C. Forecasts to track**

- Gold $8,500-20,000; silver $500 or more (no date; title says "overnight").

**D. Comment**

Weekly-close confirmation is a sensible noise filter. The 8x comparison uses only two earlier cycles and has no date, so it cannot be wrong, which makes it useless as a forecast. Video 14 shows why the deficit argument failed this year.

### Video 26: "How to build Mean Reversion trading strategies" - Stefan Friedrichowski | Better System Trader | qQ84Ycu45YY
**Useful: YES**

**A. Key points**

1. Uses brick or percentage charts to remove noise; counts how often bricks reverse (long-short) or continue (long-long) over 28 forex pairs.
2. AUD/CAD, AUD/NZD and NZD/CAD revert most: up to 58% reversals over 10+ years.
3. Fair price = EMA on H1, period 50, 100 or 200; below 10 fails.
4. Enter when close is a set % (example 0.25%) or ATR distance from the EMA, towards the EMA.
5. Target = EMA value fixed at entry. Stop = 2x to 3x the target distance.
6. Walk-forward re-optimisation every 2 weeks to 1 month. Keep only 3 parameters; avoid extra trend filters.

**B. Rules**

**Rule 26.1: EMA-distance mean reversion on commodity crosses**
- Type: intraday
- Market: AUD/CAD, AUD/NZD, NZD/CAD
- Timeframe: H1
- Entry: Short when close is >= 0.25% above EMA(100 or 200); long when >= 0.25% below
- Stop: 2x to 3x the entry-to-target distance
- Exit: EMA value fixed at the time of entry
- Conditions: Only pairs with high reversal rate; include spread and swap
- Data needed: H1 OHLC, spread
- Testable: yes
- Claim: Up to 58% reversal bricks over 10+ years
- Clarity: high

**Rule 26.2: Choose instruments by brick reversal rate**
- Type: other
- Market: 28 forex pairs (try NSE pairs, Nifty/Bank Nifty ratio)
- Timeframe: Any
- Entry: Build % bricks [test setting: 0.25-1%]; trade mean reversion only if reversals > [test setting: 55%]; trend following if continuations > [test setting: 55%]
- Stop: not applicable
- Exit: not applicable
- Conditions: Use an in-sample and out-of-sample split
- Data needed: Long price history
- Testable: yes
- Claim: 58% on commodity crosses
- Clarity: high

**Rule 26.3: Short walk-forward optimisation**
- Type: other
- Market: Mean-reversion systems
- Timeframe: 2 weeks to 1 month
- Entry: Re-optimise EMA period, threshold and stop multiple each 2-4 weeks
- Stop: not applicable
- Exit: not applicable
- Conditions: Compare with fixed parameters
- Data needed: H1 history
- Testable: yes
- Claim: Adapts to volatility
- Clarity: high


**C. Forecasts to track**

- None

**D. Comment**

The best new method in this packet: first measure whether a market reverts, then choose the strategy. With a stop 2-3 times the target, the win rate must be over 67-75% just to break even before costs, and 0.25% leaves little room for spread on cross pairs. Exchange rules limit Indian residents to a few pairs, so apply brick counting to Nifty stocks or ratios.

### Video 27: STOP SELLING YOUR SILVER | JAMIE DIMON EXPLAINS THE REAL DANGER !! | AG & AU Explained | s0XlVZSPwiw
**Useful: NO** - General "keep metals as insurance, rebalance, avoid leverage" advice with no number or condition; the title uses Jamie Dimon's name, but no source for his words is given.


### Video 28: THE UNTHINKABLE IS ABOUT TO HAPPEN TO SILVER! MASSIVE SILVER PRICE PREDICTION | KEVIN WARSH | Bullion Daily | upBpy2yVnN4
**Useful: NO** - Repeats the silver shortage and bank-manipulation story with no level, date or rule; Video 14 gives figures that contradict its main argument.


---

## Top 10 most promising rules

1. **Video 26 - Measure brick reversal rate first, then EMA-distance mean reversion** - A general method to pick the right strategy for each market, with complete entry, target and stop.
2. **Video 4 - 3/10-month SMA momentum on stocks, gold and bonds** - One check a month, only price needed, and easy to copy with Indian ETFs.
3. **Video 14 - No silver/gold longs when the US 10-year is above 5.0%, or ETP outflows exceed the deficit** - Explains the 2026 crash and gives clear on/off levels from public data.
4. **Video 3 - RSI(2) < 5 above 200 EMA, exit above 5 EMA** - Cleanest complete Connors rule; a direct Nifty test.
5. **Video 17 - Solar: own cell makers, exit at 60-80 GW cell capacity** - Every step has a number and a monthly public data source.
6. **Video 23 - Top-3 sector momentum, rebalanced quarterly** - Long NSE sector data exists; simple to run.
7. **Video 4 - Turnaround Tuesday** - Exact weekday rule with a 5-day limit; quick to test on Nifty.
8. **Video 12 - Normalised earnings for cyclicals (10-year average)** - Stops the classic low-P/E trap in metals and commodity stocks.
9. **Video 1 - US pre-election drift** - 35 events with a clear claimed size; rare, but exact dates are known in advance.
10. **Video 10 - Nifty +200/+400/+600/+700 spread on the 2-hour 11 EMA** - Loss limited to the debit even in big gaps; needs real option prices to prove it.

## CSV

```csv
packet,video_id,title,rule,type,market,timeframe,entry,stop,exit,conditions,data_needed,testable,claim,clarity
Packet_2026-12-12_09,1HsDdxgy2Ho,Pre-Election Drift in the Stock Market,US pre-election drift,swing,S&P 500 (try Nifty on the same US dates),Daily,Buy at close 5 trading days before election day as stated; also test 6 days before (see comment),number not given,Close on election day,Even years only,"Daily closes, election dates",yes,"+2.46% per event, 0.39-0.41% per day, 35 events",high
Packet_2026-12-12_09,1HsDdxgy2Ho,Pre-Election Drift in the Stock Market,No trade in the 5 days after the election,swing,S&P 500,Daily,Stay out; no statistically significant move,not applicable,not applicable,5 trading days after election day,Same,yes,Not significant,high
Packet_2026-12-12_09,7fqtRfrOfAw,VCP Pattern Tutorial: How Blue Chips Deliver 10x Gains | Mark Minervini,VCP breakout with trend template,swing,NSE stocks,Daily,"Template true; 2-8 pullbacks, each smaller [test setting: <= 75% of the last]; volume dries up in the last one [test setting: < 70% of 50-day avg]; buy a close above the pivot on high volume [test setting: >= 1.5x 50-day avg]","number not given [test setting: low of last contraction, max 8%]",Target or trend weakens; number not given [test setting: close below 50-day MA],"150-day MA > 200-day MA, both rising; > 50% above 52-week low; within 25% of high",Daily OHLCV,yes,"""10x gains"" in title; no statistics given",medium
Packet_2026-12-12_09,7fqtRfrOfAw,VCP Pattern Tutorial: How Blue Chips Deliver 10x Gains | Mark Minervini,Growth filter for VCP stocks,investing,NSE stocks,Quarterly,"Net margin > 1%, EPS growth >= 15%, revenue growth >= 10%, EPS growth rising for 3 quarters (4%, 10%, 52% example)",not applicable,Fails the filter,Combine with VCP,Quarterly results,yes,number not given,high
Packet_2026-12-12_09,7hzRuzmA_pg,Taking a look at the Larry Connors RSI 2 Strategy,RSI(2) long pullback 5/200/5,swing,"Indices, stocks (try Nifty 50)",Daily (timeframe not stated),Next open after RSI(2) crosses below 5 with close > 200 EMA,number not given,Close above 5 EMA,Long only above 200 EMA,Daily OHLC,yes,number not given,high
Packet_2026-12-12_09,7hzRuzmA_pg,Taking a look at the Larry Connors RSI 2 Strategy,RSI(2) short pullback 95/200/5,swing,"Indices, futures",Daily (timeframe not stated),Next open after RSI(2) crosses above 95 with close < 200 EMA,number not given,Close below 5 EMA,Short only below 200 EMA,Daily OHLC,yes,number not given,high
Packet_2026-12-12_09,8EmDCJUgnrw,3 ETF Trading Strategies (Backtest & Rules),Turnaround Tuesday,swing,SPY (try Nifty 50),Daily,Monday close < last trading day's close: buy at Monday close,number not given,"Close > yesterday's high, or after 5 trading days",If Friday was a holiday use the last trading day,Daily OHLC,yes,number not given,high
Packet_2026-12-12_09,8EmDCJUgnrw,3 ETF Trading Strategies (Backtest & Rules),Three lower highs and lower lows,swing,"Stock ETFs such as QQQ (try Nifty, Bank Nifty)",Daily,Buy at close of the 3rd day in a row with both lower high and lower low,number not given,First close > yesterday's high,"""2 days later"" is unclear: also test a fixed 2-day exit",Daily OHLC,yes,number not given,medium
Packet_2026-12-12_09,8EmDCJUgnrw,3 ETF Trading Strategies (Backtest & Rules),"3/10-month momentum on stocks, gold, bonds",positional,"SPY, GLD, TLT (try NIFTYBEES, GOLDBEES, long G-Sec fund)",Monthly,At month-end hold 33.3% in each asset whose 3-month SMA > 10-month SMA,none,At month-end when 3-month SMA < 10-month SMA: move to cash,Unused part in cash/liquid fund,Monthly closes,yes,number not given,high
Packet_2026-12-12_09,BkKA-85fZYM,2027 Economic & Market Outlook – Wharton's Jeremy Siegel,Rotate from AI/tech to value when AI capex growth slows,positional,Russell 1000 Value vs Nasdaq,Quarterly,Combined capex growth of large cloud firms falls for [test setting: 2 quarters in a row]: move to value,number not given,Rotation complete or tech momentum returns [test setting: tech/value ratio above 10-month SMA],Confirm with value/growth price ratio,"Capex filings, index prices",partly,number not given,medium
Packet_2026-12-12_09,BkKA-85fZYM,2027 Economic & Market Outlook – Wharton's Jeremy Siegel,Do not trade on the Fed dot plot,macro,"Rates, gold, equities",Yearly,Ignore long-term dots; use 2-year yield trend instead [test setting: 3-month change],not applicable,not applicable,Average dot error 80 bps,"Fed projections, actual rates",yes,Average miss 80 bps over 10 years,high
Packet_2026-12-12_09,DVIGVLQhPM8,Today Gold Rate | Gold & Silver Rates in India | Gold Price Prediction in Next 3 months Narasimharao,Fair-value check for Indian gold price,other,"MCX gold, jeweller price",Any day,Fair MCX price per 10 g = ($ / 31.1035) x 10 x USD/INR x 1.15; add 3% GST for retail. Compare with the quoted price,not applicable,not applicable,Update the duty if the government changes it,"Spot gold, USD/INR, duty",yes,"15% duty, 3% GST",high
Packet_2026-12-12_09,DVIGVLQhPM8,Today Gold Rate | Gold & Silver Rates in India | Gold Price Prediction in Next 3 months Narasimharao,Trade MCX premium/discount to fair value,swing,MCX gold,Daily,"Buy at unusual discount, avoid at unusual premium [test setting: beyond 2 SD of the 1-year average gap]",number not given,Gap back to average,My extension of the formula; include futures carry,"MCX, spot, USD/INR",yes,number not given,medium
Packet_2026-12-12_09,DVIGVLQhPM8,Today Gold Rate | Gold & Silver Rates in India | Gold Price Prediction in Next 3 months Narasimharao,"Buy coins/bars, not jewellery, for investment",investing,Physical gold,2-5 years,Buy 916 or 24K certified in stages on dips,number not given,After 2-5 years,Saves 6-30% making charges,Jeweller quotes,yes,Making charge 6-30%,high
Packet_2026-12-12_09,Eli9PirW_BU,Hedge Fund Manager Teaches Me How To Invest,"Measure your own ""behaviour gap""",investing,Mutual funds,Yearly,Compare your XIRR with the fund's CAGR for the same period,not applicable,"If the gap is more than [test setting: 2% a year], change to automatic SIP only",Use the same dates,"Own transactions, fund NAV",yes,Average investor earns less than the fund,medium
Packet_2026-12-12_09,OwvElpGjLKI,How to Backtest a Trading Strategy on Tradingview,"20/50 EMA crossover, long and short",positional,"Any (try Nifty, gold)",Daily,20 EMA crosses above 50 EMA: long,number not given,20 EMA crosses below 50 EMA: close long / go short,Use as a benchmark system,Daily closes,yes,number not given,high
Packet_2026-12-12_09,PxHyU_GXwv8,✨ Gold & Silver Revaluation: Why You Need To Own Silver & Gold | Andy Schectman Silver & Gold,Margin hike when funds are net short = long,futures,"Silver, gold",Days-weeks,After a margin hike while managed money is net short [test setting: or lowest 10% of 3 years] and price is near lows [test setting: within 10% of 6-month low]: buy a close above the 5-day high,number not given [test setting: recent low],Short-squeeze spike; number not given [test setting: 20-day high or 10 days],Inventory falling strongly,"CME margin notices, COT, COMEX stocks",yes,Squeeze instead of crash,medium
Packet_2026-12-12_09,PxHyU_GXwv8,✨ Gold & Silver Revaluation: Why You Need To Own Silver & Gold | Andy Schectman Silver & Gold,Margin hike when funds are net long = exit,futures,"Silver, gold",Days,Close leveraged longs when a hike is announced and funds are heavily net long,not applicable,[test setting: Wait 10 days],Positioning decides the direction,Same,yes,Leveraged longs forced to sell,high
Packet_2026-12-12_09,TBAJCWg97I0,My Double Bonus Nifty Hedging Strategy,Double bull-call (or bear-put) spread on 2-hour 11 EMA cross,options,"Nifty, Sensex options","2-hour; expiry not given [test setting: next weekly or monthly, at least 7 days]","2-hour close crosses 11 EMA; buy +200, sell +400, buy +600, sell +700, equal lots, only if max reward/max loss >= 3 (rule text says 4)",Loss of 4% of capital; max 6% with the reverse trade,"Manual, about 13% profit (base unclear) or target","For calls, net debit must be <= 75 points for 1:3, <= 60 points for 1:4","Option chain history, 2-hour Nifty",yes,Risk-reward 1:3 to 1:8,medium
Packet_2026-12-12_09,TBAJCWg97I0,My Double Bonus Nifty Hedging Strategy,Reverse once with the leftover risk,options,Nifty,Same,"After a 4% loss and an opposite 11 EMA cross, open the opposite structure with 2% risk",2%,Same,Only one reversal,Same,yes,number not given,high
Packet_2026-12-12_09,TqzVV_NIcy4,Option Buying Best Strategy in Tamil 📈 Nifty Options Trading Strategy (100% Practical),9/20 EMA pullback with three-timeframe agreement,intraday,"Nifty, Sensex options (delta 0.6-0.8)",5 min; filters 15 min and 1 hour,"After a 9/20 EMA cross on 5 min, buy the first pullback that touches the EMAs and closes back in trend [test setting: next bar]; 15 min and 1 hour 9 EMA > 20 EMA (reverse for puts)","20 points (see comment: premium points), below the pullback low","1:2 or 1:3 (40-60 points), or trail in strong trends",Skip if the breakout candle is about 100 points or more; skip sideways days [test setting: 5-min ADX < 20],1/5-min Nifty and option data,yes,Multi-timeframe filter cuts false trades sharply,medium
Packet_2026-12-12_09,TqzVV_NIcy4,Option Buying Best Strategy in Tamil 📈 Nifty Options Trading Strategy (100% Practical),Slippage-adjusted reward-to-risk,other,Index options,Per trade,Backtest with loss 25 instead of 20 and profit 35 instead of 40,not applicable,not applicable,"Real ratio becomes 1.4:1, not 2:1",Trade log,yes,-5 points on each side,high
Packet_2026-12-12_09,TqzVV_NIcy4,Option Buying Best Strategy in Tamil 📈 Nifty Options Trading Strategy (100% Practical),ATR day-range exhaustion filter,intraday,Nifty,Daily/5 min,No new trend entry when price has already moved [test setting: >= 80%] of 10-day ATR from the open,not applicable,not applicable,"Based on the ""Dynamic Zone"" idea","Daily ATR, intraday",yes,Average day about 1.2%,medium
Packet_2026-12-12_09,WMdnaRQ4EOE,THE LITTLE BOOK OF VALUATION (BY ASWATH DAMODARAN),40% margin of safety,investing,Stocks,Years,Price <= 60% of DCF value at a 15% discount rate,number not given,number not given [test setting: price >= fair value],First screen by growth-adjusted P/E,"Cash flows, price",partly,number not given,high
Packet_2026-12-12_09,WMdnaRQ4EOE,THE LITTLE BOOK OF VALUATION (BY ASWATH DAMODARAN),Normalised earnings for cyclicals,investing,"Metals, oil, cement, sugar",Yearly,Buy when price / normalised EPS is low [test setting: < 10]; normalised EPS uses the 10-year average commodity price or margin,number not given,[test setting: Sell when current margin is > 1.3x the 10-year average],Do not use a low current P/E at the top of a cycle,"10-year margins, commodity prices",yes,Avoids buying the cycle top,high
Packet_2026-12-12_09,WMdnaRQ4EOE,THE LITTLE BOOK OF VALUATION (BY ASWATH DAMODARAN),Probability value for declining firms,investing,Weak/indebted companies,Yearly,Value = P(survive) x going-concern value + P(default) x liquidation value; buy only well below [test setting: 60%],number not given,number not given,Look at asset value first,"Balance sheet, credit rating",partly,number not given,medium
Packet_2026-12-12_09,Yl3NxTS_DgY,Do Stocks Return 10% on Average?,"Plan with about 4.6% real return, not 10-11% nominal",investing,"Global equities, retirement planning",Decades,Expected nominal return = 4.62% real + local inflation - fees (about 7.08% at 2.5% inflation),not applicable,Review yearly,Lower it when valuation is at an extreme (97th percentile),"Inflation, valuation data",partly,Global 5.16% real (1900-2023),high
Packet_2026-12-12_09,Yl3NxTS_DgY,Do Stocks Return 10% on Average?,Lower expected return when valuations are extreme,investing,Equity index,10 years,"[test setting: When P/E or CAPE is above its 90th percentile, reduce equity weight by 10-20 points]",number not given,[test setting: Back below 70th percentile],Not a timing tool for the short term,"Index P/E, 10-year returns",yes,High valuation = lower expected return,medium
Packet_2026-12-12_09,a2S0zr6uylI,Silver Is in Shortage. Its Price Collapsed Anyway.,ETP flow vs deficit filter,positional,Silver,Monthly,Hold/buy silver only when ETP flows are net positive,Exit when yearly ETP outflow > yearly deficit (45 vs 35 million oz),Re-enter when inflows resume [test setting: 2 months in a row],"Ignore ""shortage"" headlines alone","ETP holdings, Silver Institute deficit",yes,Outflows explain the crash despite a deficit,high
Packet_2026-12-12_09,a2S0zr6uylI,Silver Is in Shortage. Its Price Collapsed Anyway.,US 10-year yield filter for metals,macro,"Gold, silver",Daily,Exit or avoid new longs when the 10-year yield > 5.0% and Fed rate is restrictive (3.75-4.0% or more),number not given,Re-enter when yield < 4.5% and the Fed signals cuts,Both conditions,"10-year yield, Fed rate",yes,Opportunity cost drives money to bonds,high
Packet_2026-12-12_09,a2S0zr6uylI,Silver Is in Shortage. Its Price Collapsed Anyway.,Gold/silver ratio extreme low,swing,Gold vs silver,Weeks-months,Ratio <= 43 (zone 40-43): exit silver or go long gold / short silver with equal money value,number not given [test setting: ratio 35],Ratio 75-80,Silver over-extended,Gold and silver daily,yes,Returns to 75-80,high
Packet_2026-12-12_09,a2S0zr6uylI,Silver Is in Shortage. Its Price Collapsed Anyway.,Exit on a margin hike in a parabolic move,futures,"Silver, gold",Days,Close longs when margin is raised (example 11% to 15%) during a parabolic rally or after a crash day,Immediate,Immediate,Parabolic [test setting: > 40% above 200-day SMA],"CME notices, OHLC",yes,Triggers forced selling,high
Packet_2026-12-12_09,a2S0zr6uylI,Silver Is in Shortage. Its Price Collapsed Anyway.,Hot CPI + tech rally = reduce metals,macro,"Silver, gold",Days,CPI above forecast and Nasdaq up strongly [test setting: > 1.5%] on the same day,number not given,Price stabilises at support; number not given,Capital rotation,"CPI surprise, Nasdaq, silver",yes,24 Nov: spot slipped to $38.20,medium
Packet_2026-12-12_09,dknkvA0LjNU,Dividend Basics and WARNING: Important Dates for Dividends and Dividend Research Tips,Dividend safety screen,investing,Dividend stocks (NSE),Yearly,"Payout < 70% (prefer < 50%), positive net cash flow [test setting: FCF covers dividend], 5-year revenue and EPS growth > 0, yield < 8%",not applicable,Payout > 100% or negative cash flow,Yield > 8% needs extra checks,Annual reports,yes,number not given,high
Packet_2026-12-12_09,dknkvA0LjNU,Dividend Basics and WARNING: Important Dates for Dividends and Dividend Research Tips,Dividend flipping does not pay (control test),swing,Dividend stocks,Days,"Buy close before ex-date, sell at ex-date open/close",not applicable,Ex-date,Include tax and costs,"Ex-dates, OHLC",yes,Price falls by the dividend amount,high
Packet_2026-12-12_09,fCqghaS8n3Y,Gold & Silver Price Prediction 2027: Gold vs Silver - Will Silver Beat Gold?,"Accumulate silver for Rs 4,00,000 per kg",investing,"Silver (MCX, ETF)",12-24 months,Buy dips when industrial demand news is positive; level not given,number not given,"Rs 4,00,000 per kg or above",Wait for ETP inflows (Video 14),MCX silver,partly,"Rs 4,00,000 target",low
Packet_2026-12-12_09,fCqghaS8n3Y,Gold & Silver Price Prediction 2027: Gold vs Silver - Will Silver Beat Gold?,Gold range trade,swing,Gold,Months,Buy near -10% and sell near +10% of the recent high/base,number not given [test setting: -12%],+10% side,Range must hold,Gold daily,yes,Plus/minus 10% range,low
Packet_2026-12-12_09,fW04KXc6s_8,Solar Manufacturing ನ ಅವಕಾಶಗಳು! ಮುಂದಿನ ದೊಡ್ಡ Growth Story ಆಗುತ್ತಾ ಈ Sector?,Prefer cell makers over module assemblers,investing,NSE solar manufacturers,Quarterly,"Own cell capacity is large [test setting: cell/module ratio >= 0.5], high DCR share, EBITDA margin near 31%",number not given,Cell capacity exceeds demand and margins fall,DCR/non-DCR gap still about Rs 8 [test setting: > Rs 4],"Company filings, JMK prices",yes,EBITDA 31% vs 17.6% vs 7.7%,high
Packet_2026-12-12_09,fW04KXc6s_8,Solar Manufacturing ನ ಅವಕಾಶಗಳು! ಮುಂದಿನ ದೊಡ್ಡ Growth Story ಆಗುತ್ತಾ ಈ Sector?,Sector exit on cell overcapacity,investing,Solar sector,Monthly,Stay invested while cell capacity < demand (about 60 GW),number not given,Exit when ALMM cell capacity passes 60-80 GW or the DCR price gap closes,Check the list monthly,"MNRE ALMM list, prices",yes,Margins compress after that,high
Packet_2026-12-12_09,fW04KXc6s_8,Solar Manufacturing ನ ಅವಕಾಶಗಳು! ಮುಂದಿನ ದೊಡ್ಡ Growth Story ಆಗುತ್ತಾ ಈ Sector?,"Low P/E on peak profit = sell, for cyclicals",investing,Cyclical manufacturers,Quarterly,No buying when P/E is at its 5-year low AND margin at its 5-year high,number not given,Reduce when both are true,Price trend can confirm [test setting: below 200-day MA],"P/E, EBITDA margin",yes,Profits fall afterwards,high
Packet_2026-12-12_09,fW04KXc6s_8,Solar Manufacturing ನ ಅವಕಾಶಗಳು! ಮುಂದಿನ ದೊಡ್ಡ Growth Story ಆಗುತ್ತಾ ಈ Sector?,Module makers only when plant use improves,investing,Module assemblers,Quarterly,Capacity use rises from 35-40% to 50-65%,number not given,Use stays at 35-40%,Low entry barriers,Filings,yes,number not given,high
Packet_2026-12-12_09,gBxZ-h70Zwo,Larry Connors RSI-2 D1 Strategy - Part 3 | Trading Highlights,"RSI-2 forex, CORRECTED version",swing,Major forex pairs,Daily,Long: RSI(2) < 5 and close > 200-period MA. Short: RSI(2) > 95 and close < 200-period MA,1x ATR(14) used for size; fixed stop not clear,Long: close above 5-period MA. Short: close below 5-period MA,"Corrected from the notes, see comment",Daily OHLC,yes,number not given,medium
Packet_2026-12-12_09,gBxZ-h70Zwo,Larry Connors RSI-2 D1 Strategy - Part 3 | Trading Highlights,As written in the notes (probably wrong),swing,Forex,Daily,Short: RSI(2) > 95 and price < 5-period MA. Long: RSI(2) < 5 and price > 5-period MA,1x ATR,Short: close above 5 MA. Long: close below 5 MA,Run only to confirm it gives almost no trades,Daily OHLC,yes,number not given,low
Packet_2026-12-12_09,gBxZ-h70Zwo,Larry Connors RSI-2 D1 Strategy - Part 3 | Trading Highlights,Pick one of two correlated signals,swing,AUD/USD vs NZD/USD,Daily,"When both signal short, short the one that is weaker on today's AUD/NZD candle; opposite for longs",not applicable,not applicable,Avoids double exposure to the dollar,Daily OHLC,yes,number not given,high
Packet_2026-12-12_09,gBxZ-h70Zwo,Larry Connors RSI-2 D1 Strategy - Part 3 | Trading Highlights,1% risk per 1 ATR,other,Any,Per trade,Lots = (capital x 1%) / (ATR(14) x point value),1x ATR,not applicable,Same for all pairs,ATR,yes,number not given,high
Packet_2026-12-12_09,hM6hiV7M6MM,(title not given),Judge buybacks by valuation,investing,Stocks with buybacks,Yearly,Positive only if the buyback is done at low valuation [test setting: P/E below own 5-year median],number not given,Negative sign if done at a 5-year high valuation,Check net share count really falls,"Buyback dates, P/E, share count",yes,Peak-price buybacks destroy value,medium
Packet_2026-12-12_09,iT8w9fLIJew,Did You See What Just Rescued Silver Today? Will It Hold?,20 EMA + RSI 50 regime for silver,swing,"Silver (XAGUSD, MCX)",Daily,Daily close above 20 EMA ($45.50) and RSI(14) > 50; stricter: also above $47.28,$40.00 or $38.20,"$47.28, or trail the 20 EMA",Below both = bounce inside a downtrend,Daily OHLC,yes,number not given,high
Packet_2026-12-12_09,iT8w9fLIJew,Did You See What Just Rescued Silver Today? Will It Hold?,Dollar-index reversal scalp,intraday,Silver,Intraday,DXY turns down from a new high (> 105.70) while silver holds support $42.30-42.50,Below $42.00,"20 EMA $45.50, or DXY back above 105.76",Fresh 21-month DXY high,"Intraday DXY, silver",yes,Silver +1.38% on 11 Dec,medium
Packet_2026-12-12_09,iT8w9fLIJew,Did You See What Just Rescued Silver Today? Will It Hold?,Gold/silver ratio > 84: add silver after reversal,positional,Silver vs gold,Weeks-months,"Ratio > 84 and silver bases near $40, then RSI > 50",$38.20,Ratio 65-70,Ratio alone is not a trigger,"Gold, silver daily",yes,Silver undervalued,high
Packet_2026-12-12_09,iT8w9fLIJew,Did You See What Just Rescued Silver Today? Will It Hold?,Other central banks hiking caps the dollar,macro,"Gold, silver",Weeks,"Watch metals for a bounce when ECB, BOE or BOJ hike or sound hawkish while the dollar is at an extreme",DXY makes a new high,Fed turns more hawkish,Policy dates,"Rates, DXY",partly,number not given,low
Packet_2026-12-12_09,kG4Eh2LQ_Yw,Top 20 | Stock Market | Top 20 Stocks | Business News |Anuj Singhal | CNBC Awaaz,Escorts base near support,swing,Escorts (NSE),Daily,"Reversal from Rs 2,850-2,900 [test setting: close above prior day high]","number not given [test setting: close below 2,850]",number not given,"Level from about July 2026, recheck",Daily OHLC,yes,number not given,low
Packet_2026-12-12_09,kG4Eh2LQ_Yw,Top 20 | Stock Market | Top 20 Stocks | Business News |Anuj Singhal | CNBC Awaaz,GRSE falling-trendline breakout,swing,Garden Reach Shipbuilders,Daily,Close above the falling trendline after a 25% correction and sideways base [test setting: with volume 1.5x],number not given [test setting: base low],number not given,Do not buy before the break,Daily OHLCV,partly,number not given,low
Packet_2026-12-12_09,kG4Eh2LQ_Yw,Top 20 | Stock Market | Top 20 Stocks | Business News |Anuj Singhal | CNBC Awaaz,IT continuation after a Kospi fall,swing,"Infosys, LTIMindtree, Nifty IT",2-3 days,Kospi falls sharply [test setting: >= 2%] and Nifty IT has risen 2 days in a row: buy day 2 or 3,number not given,[test setting: Day 3 close],Money moves from Korean tech to Indian IT,"Kospi, Nifty IT daily",yes,3-day continuation,medium
Packet_2026-12-12_09,lPlC_Miyz70,"Ben Felix Model Portfolio (Rational Reminder, PWL Capital) Review & ETFs",Global core + 22% small-value tilt,investing,Global ETFs,Yearly rebalance,"VTI 42%, VEA 24%, VWO 12%, AVUV 14%, AVDV 8%",none,Rebalance to targets; frequency not given [test setting: yearly],80/20 version adds 20% bonds,ETF total returns,yes,Small and value beat over long periods,high
Packet_2026-12-12_09,mjMign0XPXY,A Simple Sector ETF Rotation Strategy That Beats The Market,Top-3 sector momentum,positional,US sector ETFs (try NSE sector indices/ETFs),Quarterly,"On the rebalance date buy the top 1, 2 or 3 sectors by trailing total return; look-back not given [test setting: 3, 6, 12 months]",number not given [test setting: cash if index < 200-day SMA],Sell sectors that leave the top list on the rebalance date,Equal weights,Sector total-return index,yes,"""Beats the market"" in title; number not given",medium
Packet_2026-12-12_09,nPpdQdNhvNc,🌟 URGENT! Gerald Celente & Lynette Zang Reveal The Truth About Silver & Gold Price Suppression,Buy the gold dip caused by an equity sell-off,positional,Gold,Weeks-months,S&P/Nifty falls 10% or more and gold falls with it [test setting: -5%]: buy in parts,number not given,Equities stabilise and gold recovers; number not given [test setting: prior gold high],No leverage,"Gold, equity daily",yes,Forced selling is temporary,medium
Packet_2026-12-12_09,nPpdQdNhvNc,🌟 URGENT! Gerald Celente & Lynette Zang Reveal The Truth About Silver & Gold Price Suppression,Avoid energy importers in an oil shock,macro,"Japan, Taiwan ETFs (India as a test case)",Months,Brent rises > 20% [test setting: in 60 days]: underweight/short countries importing > 95% of energy,number not given,Oil normalises or central-bank stimulus,Compare with exporters,"Brent, country ETFs",yes,98% import dependence,high
Packet_2026-12-12_09,nPpdQdNhvNc,🌟 URGENT! Gerald Celente & Lynette Zang Reveal The Truth About Silver & Gold Price Suppression,Hike bigger than guided: cut equity longs,macro,Equity index,Event,Actual hike exceeds guidance/consensus by 25 bps or more (75 vs 50),number not given,Policy normalises or index bases at support,Use the same test for RBI,"Policy dates, consensus, index",yes,Credibility falls,high
Packet_2026-12-12_09,nPpdQdNhvNc,🌟 URGENT! Gerald Celente & Lynette Zang Reveal The Truth About Silver & Gold Price Suppression,Silver export ban + falling paper price = buy,positional,Silver,Months,A major producer announces an export ban and price dips,number not given,Deficit normalises; number not given,Check ETP flows too,"News dates, silver",partly,Physical shortage vs paper price,low
Packet_2026-12-12_09,oC7IEPXUYmU,It'll Happen Overnight! Prepare for the BIGGEST Gold & Silver Rally in 50 Years - Michael Oliver,Friday-close breakout from congestion,swing,"Gold, silver",Weekly,Friday close above the congestion zone; level not given [test setting: highest weekly close of 8 weeks],number not given [test setting: zone low],number not given [test setting: 10-week SMA],Weekly closes only,Weekly OHLC,yes,Start of a recovery phase,low
Packet_2026-12-12_09,oC7IEPXUYmU,It'll Happen Overnight! Prepare for the BIGGEST Gold & Silver Rally in 50 Years - Michael Oliver,Buy gold after a liquidity-crisis low,positional,Gold,Months,"After a crash month (S&P -15% [test setting: in 2 months]), buy when gold closes above its [test setting: 50-day SMA]",number not given,[test setting: 12 months],"Examples 1974, 1987, 2008","Gold, S&P daily",yes,Recovers its old high within months,medium
Packet_2026-12-12_09,qQ84Ycu45YY,"""How to build Mean Reversion trading strategies"" - Stefan Friedrichowski",EMA-distance mean reversion on commodity crosses,intraday,"AUD/CAD, AUD/NZD, NZD/CAD",H1,Short when close is >= 0.25% above EMA(100 or 200); long when >= 0.25% below,2x to 3x the entry-to-target distance,EMA value fixed at the time of entry,Only pairs with high reversal rate; include spread and swap,"H1 OHLC, spread",yes,Up to 58% reversal bricks over 10+ years,high
Packet_2026-12-12_09,qQ84Ycu45YY,"""How to build Mean Reversion trading strategies"" - Stefan Friedrichowski",Choose instruments by brick reversal rate,other,"28 forex pairs (try NSE pairs, Nifty/Bank Nifty ratio)",Any,Build % bricks [test setting: 0.25-1%]; trade mean reversion only if reversals > [test setting: 55%]; trend following if continuations > [test setting: 55%],not applicable,not applicable,Use an in-sample and out-of-sample split,Long price history,yes,58% on commodity crosses,high
Packet_2026-12-12_09,qQ84Ycu45YY,"""How to build Mean Reversion trading strategies"" - Stefan Friedrichowski",Short walk-forward optimisation,other,Mean-reversion systems,2 weeks to 1 month,"Re-optimise EMA period, threshold and stop multiple each 2-4 weeks",not applicable,not applicable,Compare with fixed parameters,H1 history,yes,Adapts to volatility,high
```

ALL VIDEOS DONE: 28
