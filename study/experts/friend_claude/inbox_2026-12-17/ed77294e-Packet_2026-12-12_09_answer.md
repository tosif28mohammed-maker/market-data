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