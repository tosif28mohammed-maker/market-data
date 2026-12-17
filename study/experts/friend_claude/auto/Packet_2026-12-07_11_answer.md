# Packet_2026-12-07_11 — Answer

**How to read this file**
- All 10 videos are filtered transcripts with lines removed, and several stop in the middle of a sentence. Missing details are marked "number not given" or "cut from transcript".
- "CLAIM" means the speaker said it. Nothing here has been backtested or checked against market data.
- "Test definition (mine)" means I added a threshold to make a vague rule testable. The speaker did not say it.
- Nifty expiry: several option examples use the old Thursday expiry. Test them separately for Tuesday expiry.
- This is research material for testing, not investment advice.

### Video 1: My Simple Yet Powerful ETF Weekly Swing Trading Strategy | Investor Uday Academy | dQVkpQW7O78
Useful: YES

**A. Key points**
1. Indicator: "Pivot Points Standard" on TradingView, type changed to Fibonacci, pivot timeframe Monthly, on a weekly chart. Show only P and S1.
2. P = (previous month high + low + close) / 3. S1 = P - 0.382 x (previous month high - low).
3. Entry: weekly close (Friday) above the monthly P. Buy on the next Monday.
4. Exit: weekly close below S1. There is no intraweek hard stop, which avoids being stopped by a wick.
5. Only Mondays need attention. Examples: Nifty signal in the week of 12 October, entry 19 October; PSU Bank signal in the week of 26 October, entry 2 November (the weekdays fit 2026).
6. If many ETFs signal together, take only the top 3 by a priority ranking. The ranking method is not disclosed in the transcript.
7. Capital is split equally across 3 ETFs.
8. Market sentiment sizing: weak market = 25% in equity and 75% in gold; recovery or bull phase = 100% equity. The sentiment formula is not given.
9. Backtest from 2019 to now in Python: 91 trades, 57% win rate, reward-to-risk about 1:3, return about 24% with drawdown about 21%. Indices: about 10%, 11% and 16% return with drawdowns near 38-40%.
10. About one large loss a year, around 18% on one ETF, equal to about 6% of total capital.
11. Short-term tax of 20% against 12.5% long-term is admitted as a cost. He says it can also be combined with his older RSI strategy.

**B. Rules**

**Rule 1.1 — Monthly Fibonacci pivot ETF swing**
- Type: swing
- Market: NSE index and sector ETFs
- Timeframe: Weekly chart, monthly pivot
- Entry: Weekly close above P, where P = (H+L+C)/3 of the previous month. Buy at Monday's open
- Stop: Weekly close below S1 = P - 0.382 x (H-L) of the previous month. No intraweek stop
- Exit: Same as the stop: weekly close below S1; sell on Monday
- Conditions: Maximum 3 ETFs, one third of capital each. Requiring a fresh cross above P is my test definition
- Data needed: Adjusted ETF weekly OHLC and monthly HLC from 2019, ETF volume
- Testable: yes
- Claim: 91 trades since 2019, 57% win rate, about 1:3, about 24% return, about 21% drawdown
- Clarity: high

**Rule 1.2 — Regime sizing: equity 25% / gold 75% in weak markets**
- Type: positional
- Market: NSE ETFs and gold ETF
- Timeframe: Weekly
- Entry: In a bull or recovery phase use 100% equity; in a weak phase keep 25% in equity and move 75% to a gold ETF
- Stop: Not applicable
- Exit: Return to 100% equity when the regime improves
- Conditions: Speaker's sentiment tool is private. Test definition (mine): weak = Nifty weekly close below its 40-week average
- Data needed: Nifty and gold ETF weekly data
- Testable: partly
- Claim: Gold usually does better when equity is weak (CLAIM)
- Clarity: medium

**Rule 1.3 — Top-3 selection when signals cluster**
- Type: swing
- Market: NSE ETFs
- Timeframe: Weekly
- Entry: If more than 3 ETFs signal, buy only the 3 highest ranked
- Stop: As in the main rule
- Exit: As in the main rule
- Conditions: Ranking not disclosed. Test definition (mine): 6-month return rank
- Data needed: ETF weekly data
- Testable: partly
- Claim: None separately
- Clarity: low

**C. Forecasts to track**
- None

**D. Comment**
Clear rules, low effort and a real drawdown figure, which is better than most videos. Weak points: the ranking and regime filter are hidden, so the claimed result cannot be copied exactly. 2019-2026 was mostly a strong period, and thinly traded ETFs may have wide spreads.

### Video 2: Learn "Weekly Iron Fly Strategy for Beginners” | Simple Adjustments Explained" | Bull Prateek Sahni | kPMxf_3c_XA
Useful: PARTLY

**A. Key points**
1. Iron fly: sell the ATM call and put, buy one further call and one further put as hedges. Loss is limited and margin is lower.
2. Entry: Friday at 9:20 am (9:30 is also said).
3. Only condition: Friday's combined ATM premium must be below the combined premium of the same strike at Thursday 3:30 pm.
4. Example (1 August, 7 August expiry; weekdays fit 2025): strike 24,700, Thursday 3:30 about ₹324, Friday about ₹304, so the trade is taken.
5. Stop: a 5-minute candle of the combined premium closes above the high of Thursday's 3:30 candle. Otherwise hold.
6. Capital about ₹50,000 (the upper figure is garbled; transcript may be wrong).
7. Claims: probability above 70%; results of 2.1%, 1.7% and about 4% up to expiry.
8. The distance of the hedge strikes and the adjustments are cut from the transcript.

**B. Rules**

**Rule 2.1 — Weekly iron fly with premium-gap filter**
- Type: options
- Market: Nifty weekly options
- Timeframe: Friday 9:20 entry, 5-minute premium chart
- Entry: At Friday 9:20 sell the ATM CE and PE and buy hedges on both sides, only if the combined ATM premium is below the same strike's combined premium at Thursday 15:30
- Stop: A 5-minute close of the combined premium above the high of Thursday's 15:30 candle
- Exit: Hold to expiry if the stop is not hit; profit target number not given
- Conditions: Hedge distance not in transcript. Test definition (mine): wings at a distance equal to the premium received
- Data needed: 5-minute Nifty option prices, strike-wise
- Testable: yes
- Claim: Above 70% probability; 2.1%, 1.7%, about 4% per trade
- Clarity: medium

**Rule 2.2 — Same rule moved to the Tuesday expiry cycle**
- Type: options
- Market: Nifty weekly options
- Timeframe: 5-minute premium chart
- Entry: The example entered on the first session after a Thursday expiry. With Tuesday expiry, the matching entry is Wednesday 9:20 compared with Tuesday 15:30 for the new week's strike
- Stop: As above
- Exit: As above
- Conditions: My adaptation, not said by the speaker. Compare it with the original Friday entry
- Data needed: 5-minute Nifty option prices from September 2025
- Testable: yes
- Claim: None
- Clarity: medium

**C. Forecasts to track**
- None

**D. Comment**
The premium stop is objective and easy to code. But overnight decay alone often makes the premium lower the next morning, so the filter may pass most weeks; measure how often it rejects a trade. The example comes from the Thursday-expiry period, so old results do not transfer directly.

### Video 3: 🔴Top 20 Stocks Picks LIVE | Stock Market | Top 20 Stocks | Business News | Anuj Singhal | CNBC Awaaz | CNBC Awaaz. | m0_BRhn0nso
Useful: PARTLY

**A. Key points**
1. Date not stated. It is a Tuesday, the day after a US-Iran ceasefire deadline expired. FIIs hold aggressive net short positions.
2. BSE: second straight day of broker downgrades. Nuvama target cut to ₹3,240, below market price (the old target is heard as ₹490; transcript may be wrong). EPS cut 6% for FY27 and 15% for FY28. The stock had fallen about 4.5%.
3. Akums Drugs: Citi Buy, target ₹610 to ₹860, EPS estimates raised 5-10%, CDMO visibility.
4. Leap India: Government of Singapore bought 22.15 lakh shares at ₹155.28, near the closing price.
5. Hindustan Copper rose about 8-9% after the previous day's mention. SAIL rose 2-2.5% and is near resistance; a breakout could bring a large move.
6. Max Financial: +1.4%, closed at an all-time high and at the day's high. Lodha closed near the day high, with buying in the last 1.5 hours.
7. L&T: close above an 8-session range, near the day high.
8. A large liquid stock heard as "CSC" (name unclear) opened with small gap-ups for 3 straight sessions, with a chart breakout. He says even a 0.5% gap matters in such a stock.
9. Netweb: marked negative. It is raising ₹1,200 crore through a QIP after running from about ₹4,200 to ₹5,200 in a month.
10. HAL: Jefferies target ₹6,300 to ₹6,800, Buy. KEI Industries: at an all-time high with strong relative strength.
11. Style Baazar: promoters sold about 45 lakh shares, taken by a named investor; marked green but with mixed signals.
12. PCBL: positive on an approval for conductive-grade carbon used in EV batteries. Hatsun Agro: on radar as listed peer of Milky Mist. Another company is investing about $20 million in a US firm through 7% convertible debentures.

**B. Rules**

**Rule 3.1 — Close at day high on an all-time high**
- Type: swing
- Market: NSE large and mid caps
- Timeframe: Daily
- Entry: Buy at the next open if the stock makes a new all-time high and closes at or very near the day's high (test definition, mine: in the top 5% of the day's range)
- Stop: number not given
- Exit: number not given (test next-day and 5-day holds)
- Conditions: Example Max Financial, +1.4%
- Data needed: Daily OHLC
- Testable: yes
- Claim: None
- Clarity: high

**Rule 3.2 — Eight-session range breakout**
- Type: swing
- Market: NSE large caps (example L&T)
- Timeframe: Daily
- Entry: Buy after a close above the high of the last 8 sessions' range, with the close near the day high
- Stop: number not given (logical: back inside the range, my suggestion)
- Exit: number not given (medium term)
- Conditions: Test definition (mine): range height at most 5%
- Data needed: Daily OHLCV
- Testable: yes
- Claim: None
- Clarity: high

**Rule 3.3 — Three straight gap-up opens in a large liquid stock**
- Type: swing
- Market: Nifty 50 stocks
- Timeframe: Daily open
- Entry: Buy after 3 consecutive small gap-up opens (0.5% is called meaningful) together with a chart breakout
- Stop: number not given
- Exit: number not given
- Conditions: Compare with the sector to remove general market gaps
- Data needed: Daily OHLC
- Testable: yes
- Claim: Shows steady buying at the open (CLAIM)
- Clarity: high

**Rule 3.4 — Avoid or short on EPS estimate cuts**
- Type: swing
- Market: NSE stocks (example BSE)
- Timeframe: Daily
- Entry: Avoid longs when a second broker in 2 days downgrades, cuts EPS and sets a target below market price
- Stop: number not given
- Exit: number not given
- Conditions: BSE: FY27 EPS -6%, FY28 EPS -15%
- Data needed: Dated broker reports, prices
- Testable: partly
- Claim: Stock fell about 4.5% on the first day
- Clarity: medium

**Rule 3.5 — QIP after a sharp rally**
- Type: swing
- Market: NSE stocks (example Netweb)
- Timeframe: Event-based
- Entry: Avoid new longs when a QIP is announced after a run of about 20% or more in a month (Netweb: ₹4,200 to ₹5,200, about +24%)
- Stop: number not given
- Exit: Review after QIP pricing
- Conditions: ₹1,200 crore QIP
- Data needed: Exchange filings, daily prices
- Testable: yes
- Claim: None
- Clarity: medium

**Rule 3.6 — Last 90-minute buying**
- Type: swing
- Market: NSE stocks (example Lodha, realty)
- Timeframe: Intraday to next day
- Entry: Buy at the close if the stock rises from 14:00 to 15:30 with rising volume and closes near the day high
- Stop: number not given
- Exit: number not given (test next-day open and close)
- Conditions: Volume threshold number not given
- Data needed: 15-minute OHLCV
- Testable: yes
- Claim: None
- Clarity: medium

**Rule 3.7 — Large foreign investor block near market price**
- Type: swing
- Market: Newly listed stocks (example Leap India)
- Timeframe: Daily
- Entry: Buy when a sovereign or large foreign fund buys in a bulk deal at about the market price
- Stop: number not given (logical: a close below the deal price, my suggestion)
- Exit: number not given
- Conditions: ₹155.28 deal price
- Data needed: NSE/BSE bulk deal data
- Testable: yes
- Claim: Several foreign investors entered
- Clarity: medium

**C. Forecasts to track**
- Akums Drugs ₹860 (Citi), HAL ₹6,800 (Jefferies), BSE ₹3,240 (Nuvama): no dates given; note the video publishing date first.
- SAIL: large move if it breaks resistance (level not given).

**D. Comment**
The price-behaviour rules (range breakout, close at high, three gap-ups) are cheap to test over all F&O stocks. The stocks here are chosen after they rose, so examples prove nothing. A name that could not be identified is left as heard.

### Video 4: low Margin Option Strategy for Unlimited Profits | Margin Required Only 5000-10000 | Sttrategy Adda | nZmjkjQAwtI
Useful: PARTLY

**A. Key points**
1. Buy a Nifty monthly option at the start of the month with a premium near ₹66-67. With a 75 lot this costs about ₹5,000, which is the full risk.
2. When profit reaches about ₹5,000, close the option and buy a new one again at about ₹66 premium. The first profit then pays for the next risk.
3. Repeat until expiry. Larger version: risk ₹10,000, premium about ₹132, book at ₹10,000 profit.
4. Example for 27 March expiry: about ₹32,000 profit by 25 March. A second example uses the 30 April expiry and about ₹75 premium.
5. Direction comes from chart reading: triangle pattern, Fibonacci support or resistance.
6. He says put premiums rise faster when the market falls.
7. The locked-in minimum profit is heard as both ₹9,500 and ₹900 (transcript may be wrong).
8. Entry time: up to 9:30 am (start of the window cut).

**B. Rules**

**Rule 4.1 — Book +100% and re-buy the same premium**
- Type: options
- Market: Nifty monthly options
- Timeframe: Start of month to monthly expiry
- Entry: Buy one option with premium near ₹66 (₹5,000 / lot size of 75). Choose CE or PE by chart direction. After each booking, buy a new option near ₹66
- Stop: No stop; maximum loss is the premium of about ₹5,000 for the first option
- Exit: Book when profit is about ₹5,000 (about +100%), re-buy, and finish by expiry
- Conditions: For other lot sizes use premium = ₹5,000 / lot size. Larger version ₹132 premium and ₹10,000 booking
- Data needed: Nifty option prices, lot size history
- Testable: yes
- Claim: About ₹32,000 profit in March expiry
- Clarity: medium

**Rule 4.2 — Direction-free test of the same system**
- Type: options
- Market: Nifty monthly options
- Timeframe: Start of month to monthly expiry
- Entry: Buy both a ₹66 call and a ₹66 put, or always one side, to see if the method works without chart skill
- Stop: Premium paid
- Exit: Book each at +100% and re-buy
- Conditions: My test version, because the direction rule is subjective
- Data needed: Nifty option prices
- Testable: yes
- Claim: None
- Clarity: high

**Rule 4.3 — Put premiums expand faster in falls**
- Type: options
- Market: Nifty options
- Timeframe: Intraday to weekly
- Entry: For equal index moves, compare the gain of a ₹66 put in falls with the gain of a ₹66 call in rises
- Stop: Not applicable
- Exit: Not applicable
- Conditions: India VIX usually rises in falls
- Data needed: Option prices, India VIX
- Testable: yes
- Claim: Put premiums rise quickly (CLAIM)
- Clarity: medium

**C. Forecasts to track**
- None

**D. Comment**
"Unlimited profit" is marketing: the first option can lose 100%, and only good examples are shown. The useful part is fixed risk and re-buying with booked profit. The key number to find is how often a ₹66 option doubles before losing its value; without costs, it must be above about 50% just to break even on single trades.

### Video 5: Nifty weekly strategy | Rolling straddle strategy | Ironfly strategy with advance adjustment | Charting Skills | oohl2mfR2lA
Useful: YES

**A. Key points**
1. Sell the ATM Nifty weekly straddle only while the combined premium is falling. All decisions use 5-minute candle closes.
2. Entry needs two consecutive 5-minute closes of the straddle chart below its average line. The line is called VWAP in one place and EMA in another (transcript may be wrong; length not given).
3. Exit when the straddle closes above that line for two consecutive candles. Re-enter only when the entry condition returns.
4. Roll to the new ATM when the index closes 100 points away from the sold strike on a 5-minute candle. Most people roll every 50 points, which he says causes losses.
5. He says the opening becomes clearer after 10:00 am.
6. Target and stop are both 2% of capital.
7. At day end, convert to an iron fly by buying hedges one strike inside the break-even points (examples: 150, 200 or 250 points away). Remove the hedges next morning and continue.
8. If the index gaps more than 1%, exit. Break-even is heard as 5% or 5.5%, probably 0.5% (transcript may be wrong).
9. Examples: week one about +1.2%, week two about +2.2%. Dates of 30 September and 8 October with index levels near 25,800 and 25,000 fit 2024 (my inference).

**B. Rules**

**Rule 5.1 — Premium-filtered rolling straddle**
- Type: options
- Market: Nifty weekly options
- Timeframe: 5-minute closes
- Entry: Sell the ATM CE and PE after 2 consecutive 5-minute closes of the combined premium below its VWAP
- Stop: Exit after 2 consecutive 5-minute closes of the combined premium above its VWAP; overall stop -2% of capital
- Exit: Overall target +2% of capital
- Conditions: Average line is VWAP or an EMA (unclear); test VWAP first. Re-enter on a new signal. Prefer entries after 10:00
- Data needed: 1-minute or 5-minute option prices with volume, strike-wise
- Testable: yes
- Claim: +1.2% and +2.2% in two example weeks
- Clarity: high

**Rule 5.2 — 100-point roll instead of 50**
- Type: options
- Market: Nifty weekly options
- Timeframe: 5-minute closes
- Entry: When Nifty closes 100 points from the sold strike, close the straddle and sell the new ATM straddle
- Stop: As in the main rule
- Exit: As in the main rule
- Conditions: Only if the premium filter still allows a position; compare with 50-point rolling
- Data needed: 5-minute index and option prices
- Testable: yes
- Claim: 50-point rolling loses (CLAIM)
- Clarity: high

**Rule 5.3 — Overnight conversion to iron fly**
- Type: options
- Market: Nifty weekly options
- Timeframe: About 15:25 to next open
- Entry: Near 15:25 buy a CE and a PE one strike inside the break-even points
- Stop: Maximum loss set by the hedge width
- Exit: Sell the hedges next morning and go back to the straddle rules
- Conditions: Examples 150-250 points from the sold strike
- Data needed: Option prices at 15:25 and 9:20
- Testable: yes
- Claim: None separately
- Clarity: medium

**Rule 5.4 — Exit after a gap above 1%**
- Type: options
- Market: Nifty weekly options
- Timeframe: Opening
- Entry: No new entry
- Stop: Close the overnight position if Nifty opens more than 1% away from the previous close
- Exit: Not applicable
- Conditions: Same rule whether in profit or loss is my reading
- Data needed: Nifty daily open and close
- Testable: yes
- Claim: Gaps above 1% are rare (CLAIM)
- Clarity: medium

**C. Forecasts to track**
- None

**D. Comment**
The logic is sound: do not sell premium while premium is rising. Weak points are two hand-picked weeks, many trades with high costs, and an intraday naked straddle that can lose fast before two candles close. Test a disaster stop as well. Old tests used Thursday expiry.

### Video 6: Berkshire Hathaway Annual Letter 2018 from Warren Buffett | Buffett Online (Warren Buffett) | rrRo7c-jHOk
Useful: PARTLY

**A. Key points**
1. This is an old interview (February 2019 by context), so all prices are historical.
2. If 3% long-term bond rates lasted 30 years, stocks would be "incredibly cheap". He would choose the S&P 500 over a 10-year bond for 10 years.
3. $1 million in the S&P 500 77 years earlier, with dividends reinvested, became about $5.3 billion. That is about 11.8% a year (my calculation).
4. Kraft Heinz: 30% cheaper was not a reason to buy. It earned about $6 billion on about $7 billion of tangible assets, but the price must still be right for earnings that may fall.
5. Buybacks help remaining holders more when the price is lower. Apple could go from near 4.7 to 4 billion shares, lifting a 5% stake to above 6% without buying (4.7 is my rough background figure; 4 billion and 6% are from the interview).
6. Apple spent about $8 billion on buybacks in the quarter when the price fell about 30%, and reportedly none in December 2018.
7. Banks: JPMorgan earning 15-17% on tangible equity is called excellent.
8. He prefers not to own above 10% of a listed company because it adds complications.
9. Private equity may borrow 6-7 times EBITDA, so it can outbid unleveraged buyers.
10. Letting political views decide on investing would have missed much of the 77-year gain.

**B. Rules**

**Rule 6.1 — Stocks versus long bonds**
- Type: macro
- Market: S&P 500; can be adapted to Nifty
- Timeframe: Yearly
- Entry: Prefer stocks when earnings yield is clearly above the long-term government bond yield (3% in the interview)
- Stop: Not applicable
- Exit: Reduce the preference when bond yields rise above earnings yield
- Conditions: Gap required: number not given. Test the gap in steps of 1%
- Data needed: Index PE, 10-year and 30-year yields
- Testable: yes
- Claim: Stocks are very cheap if 3% rates last (CLAIM)
- Clarity: medium

**Rule 6.2 — Net buyback at a low price**
- Type: investing
- Market: Cash-rich companies
- Timeframe: Yearly
- Entry: Prefer companies that reduce share count by at least 3% a year (my threshold) while the price is below its 5-year average PE
- Stop: Not applicable
- Exit: number not given
- Conditions: Buybacks funded from free cash flow, not debt
- Data needed: Share count history, free cash flow, PE
- Testable: yes
- Claim: Stake rises from 5% to above 6% without buying
- Clarity: medium

**Rule 6.3 — Bank quality filter: return on tangible equity**
- Type: investing
- Market: Banks
- Timeframe: Yearly
- Entry: Keep banks with return on tangible equity of at least 15% through several years
- Stop: Not applicable
- Exit: Review when the return falls below 15%
- Conditions: Also check price to tangible book
- Data needed: Bank annual reports
- Testable: yes
- Claim: 15-17% is excellent (CLAIM)
- Clarity: high

**Rule 6.4 — A 30% fall is not a buy signal by itself**
- Type: investing
- Market: Stocks
- Timeframe: Event-based
- Entry: After a fall of 30% or more, buy only if expected earnings are stable or rising and the price is reasonable for them
- Stop: Not applicable
- Exit: Not applicable
- Conditions: Kraft Heinz example: earnings expected to fall
- Data needed: Earnings estimates, price
- Testable: yes
- Claim: None
- Clarity: medium

**C. Forecasts to track**
- None current. The long-term view (S&P 500 beats the 10-year bond over 10 years from early 2019) can be checked from about February 2029.

**D. Comment**
Useful principles, but no new trading rule. The strongest testable idea is the bank return filter. Bond yields near 5% in 2026 make the "3% bonds" argument much weaker today.

### Video 7: RSI Trading Strategy for NIFTY | Exact Entry & Exit Points Explained (Hindi) | Trading Guru | tP-SDaomu6w
Useful: PARTLY

**A. Key points**
1. Nifty, 5-minute chart, RSI period 14.
2. Long setup: RSI first falls below 30, then later closes above 50. Enter long when it crosses 50.
3. The fall below 30 can come from a slow decline or a gap-down open.
4. Example: RSI was 52.77 at the previous close.
5. The title promises exit points, but no stop, target or short rule is in the transcript.

**B. Rules**

**Rule 7.1 — RSI 30 to 50 recovery long**
- Type: intraday
- Market: Nifty
- Timeframe: 5-minute
- Entry: RSI(14) goes below 30, then a candle closes with RSI above 50: buy on that close
- Stop: number not given (test definition, mine: lowest low since RSI went below 30)
- Exit: number not given (test 2R, RSI above 70, and 15:20 exit)
- Conditions: RSI may carry over from the previous day; test same-day signals separately
- Data needed: Nifty 5-minute OHLC
- Testable: yes
- Claim: None
- Clarity: high

**Rule 7.2 — RSI 70 to 50 short (mirror)**
- Type: intraday
- Market: Nifty
- Timeframe: 5-minute
- Entry: RSI(14) goes above 70, then a candle closes with RSI below 50: sell on that close
- Stop: Mirror of the long
- Exit: Mirror of the long
- Conditions: My mirror version; not stated in the transcript
- Data needed: Nifty 5-minute OHLC
- Testable: yes
- Claim: None
- Clarity: medium

**C. Forecasts to track**
- None

**D. Comment**
Waiting for 50 avoids buying a falling market, which is better than buying at 30. But by then much of the bounce is over and the stop is far away. The missing exit decides the result, so compare several exits.

### Video 8: High Return Options Strategy | 6 Months Backtest with Zero Adjustment | Profit Breakout | uj-m0qakn60
Useful: YES

**A. Key points**
1. Structure: sell 2 lots each of the monthly 50-delta call and put. Buy 1 lot each of the weekly 50-delta call and put, and 1 lot each of the weekly 10-delta call and put.
2. (One sentence says "buy" two monthly lots; the rest clearly says sell. "5 delta" is also heard for 50 delta.)
3. The monthly shorts earn time decay, and the weekly longs protect against sharp moves.
4. Close the weekly options on Wednesday, one day before expiry in the example, and buy the next week's. Do not move the monthly shorts weekly. Shift them to the next month in the last week.
5. Only exit rule: if India VIX reaches 23 or more and does not cool off, close everything and wait for VIX to become normal.
6. VIX is said to be mostly 10-19, and above 21 only in clear risk events. On a sudden spike wait about 2 minutes to see if it cools.
7. Margin about ₹2.5-3 lakh (a higher figure is garbled).
8. Results: about ₹75,000 running profit in the May-August example.
9. Bad case (April): VIX jumped 51% to 20.77 over one weekend. The loss was about ₹16,000 in the first 30 minutes and about ₹35,000 later. The weekly hedge did not help enough.
10. Main weakness admitted: continuous one-way trend after the weekly options are reset.

**B. Rules**

**Rule 8.1 — Monthly 50-delta short straddle with weekly long hedges**
- Type: options
- Market: Nifty options
- Timeframe: Positional, weekly roll
- Entry: Sell 2 lots each of monthly 50-delta CE and PE. Buy 1 lot each of weekly 50-delta CE and PE, and 1 lot each of weekly 10-delta CE and PE
- Stop: Close all if India VIX is at least 23 and not cooling
- Exit: Roll weekly legs one day before weekly expiry; roll monthly legs in the last week of the month. Profit target number not given
- Conditions: With Tuesday expiry, the weekly roll day would be Monday (my adaptation)
- Data needed: Daily and 30-minute option prices with greeks, India VIX
- Testable: yes
- Claim: About ₹75,000 profit on about ₹2.5-3 lakh margin over several months; April loss about ₹35,000
- Clarity: high

**Rule 8.2 — Add a VIX jump exit**
- Type: options
- Market: Nifty options
- Timeframe: Daily open
- Entry: No new entry
- Stop: Also close all if VIX rises at least 25% from the previous close (my threshold), even when it is below 23
- Exit: Not applicable
- Conditions: The April loss happened at VIX 20.77, so the 23 rule did not trigger
- Data needed: India VIX daily and intraday
- Testable: yes
- Claim: April case: VIX +51% and about ₹35,000 loss
- Clarity: high

**Rule 8.3 — No short volatility before big events**
- Type: options
- Market: Nifty options
- Timeframe: Event-based
- Entry: Do not open or hold the position into events such as the Budget when VIX is already high
- Stop: Not applicable
- Exit: Re-enter after VIX normalises (he calls 10-19 normal)
- Conditions: Budget example: the market can trend for several weeks
- Data needed: Event calendar, India VIX
- Testable: yes
- Claim: None
- Clarity: medium

**C. Forecasts to track**
- None

**D. Comment**
The title says six months and high return, but the speaker's own April example breaks the "no gap issue" claim. Reason: the monthly shorts lose more from a volatility rise than the weekly longs gain. The VIX-23 exit was too late there. The starting VIX is heard as 1.92; from +51% to 20.77 it must be about 13.8.

### Video 9: Central Banks Are Buying Gold While Funds Sell — Who Is Right? | Vault Horizon | xJLrNPbzmbU
Useful: PARTLY

**A. Key points**
1. Central bank gold buying in Q3 was 42% higher than a year ago and well above the 5-year quarterly average of 227 tonnes (the Q3 tonnage is cut).
2. About 63% of official demand, close to two-thirds, was unreported. This pattern has existed since 2022.
3. Gold fell about 9% in one month to its lowest in more than a year, and was about 10% down for the year.
4. Total Q3 demand was only 1% lower than a year ago. Bars and coins -19% to 268 t, the lowest in 4 years. Jewellery -17% to 313 t.
5. Physically backed ETFs added 211 t in Q3 and held a record 4,256 t. More recently GLD lost about $4 billion and IAU about $280 million over 30 days.
6. Selling came from leveraged futures traders in New York and Shanghai, who must cut when margins or risk limits are hit.
7. Key support named by the World Gold Council: about $3,858/oz, the 38.2% retracement of the 2015-2026 rally. This implies a peak near $5,590 (my calculation from a $1,050 low).
8. History: gold fell about 28% in 2013 and bottomed near $1,050 in late 2015.
9. Follow the weekly CFTC Commitment of Traders report every Friday, and the next Gold Demand Trends report early next year.
10. Judge gold held as insurance over years, and a short-term gold trade over weeks.

**B. Rules**

**Rule 9.1 — Gold 38.2% retracement support at $3,858**
- Type: swing
- Market: Gold (XAUUSD)
- Timeframe: Weekly / daily
- Entry: Look for longs only if price holds and closes back above about $3,858 after testing it
- Stop: Weekly close below $3,858 (my definition)
- Exit: number not given (next level of 50% is about $3,320, my calculation, if support fails)
- Conditions: Valid for the 2015 to 2026 rally; combine with a confirmed reversal
- Data needed: Daily XAUUSD
- Testable: yes
- Claim: World Gold Council calls it key support
- Clarity: high

**Rule 9.2 — Leveraged long washout in COT**
- Type: swing
- Market: Gold futures
- Timeframe: Weekly, Friday release
- Entry: Prepare longs when managed-money net longs fall to a low level (test definition, mine: lowest 10% of 3 years) and price stops making new lows
- Stop: number not given
- Exit: number not given
- Conditions: Data is as of Tuesday and released on Friday, so enter only after release
- Data needed: CFTC COT report, gold prices
- Testable: yes
- Claim: Futures positioning drives short-term volatility (CLAIM)
- Clarity: medium

**Rule 9.3 — Central bank buying is not a timing signal**
- Type: macro
- Market: Gold
- Timeframe: Quarterly
- Entry: Do not buy for the short term only because central banks are buying
- Stop: Not applicable
- Exit: Not applicable
- Conditions: Q3 buying +42% YoY, yet price fell about 9% in a month
- Data needed: World Gold Council quarterly data, gold price
- Testable: yes
- Claim: None
- Clarity: high

**Rule 9.4 — ETF flow confirmation**
- Type: swing
- Market: Gold, GLD, IAU
- Timeframe: 30-day rolling
- Entry: Avoid new longs while GLD shows heavy 30-day outflows (example about $4 billion); turn neutral when flows stop falling
- Stop: number not given
- Exit: number not given
- Conditions: Compare with fund size, not only dollars
- Data needed: GLD and IAU holdings
- Testable: yes
- Claim: None
- Clarity: medium

**C. Forecasts to track**
- $3,858 support: hold or break (video about November 2026 by context).
- World Gold Council Q4 report in early 2027: check if central bank buying stays above the 227 t average.

**D. Comment**
A fair and useful explanation of who sells and who buys. Central bank buyers act slowly, so both sides can be right. It matches video 2 of packet 09, where silver fell with gold near $3,850.

### Video 10: Top Cash Calls of the Day by Market Experts | Stocks to Watch Today | Intraday Stocks | Anuj Singhal | CNBC Awaaz. | zJc2XRGxUgo
Useful: PARTLY

**A. Key points**
1. Date: early July, since June monthly updates had just been released. Year probably 2026 (my inference).
2. Angel One: around ₹346, stop ₹340, targets ₹355-360. Reason: uptrend, correction over, 3-day base, then a 3-day rise. June business numbers were called slightly weak.
3. Dixon Technologies: support at a moving average (length cut), then regained the 200-day average on better volume, with higher tops and bottoms. Stop 12,124 (also heard as 1,214), target 12,930, the recent high.
4. Dixon option: 12,500 call near ₹520, stop ₹390, target ₹750.
5. BDL futures: long for a breakout after 3-4 sideways days. Stop 1,370, targets 1,410 and 1,430.
6. An FMCG stock, probably Colgate: buy dips, stop 2,040, swing target 2,140-2,160.
7. Titan: retesting its May high, stop 4,400, targets 4,580 and 4,650.
8. Bajaj Finance, long term: AUM ₹5.47 lakh crore, +7.2% QoQ, about +24% YoY. Expected FY27 AUM growth 23.8-23.9%, credit cost about 146 bps. Trailing P/B 5.8 against a 3-5 year average of 7.4.

**B. Rules**

**Rule 10.1 — Base after a correction in an uptrend**
- Type: swing
- Market: NSE stocks (example Angel One)
- Timeframe: Daily
- Entry: Uptrend, correction, 3-day base, then buy as price rises out of the base (about ₹346)
- Stop: Below the base (₹340, about 1.7%)
- Exit: ₹355 to ₹360
- Conditions: Let the stock open first
- Data needed: Daily OHLC
- Testable: yes
- Claim: Risk ₹6, reward ₹9-14
- Clarity: medium

**Rule 10.2 — 200 DMA regain with volume**
- Type: swing
- Market: NSE stocks (example Dixon)
- Timeframe: Daily
- Entry: Close back above the 200-day average on above-average volume while making higher highs and higher lows
- Stop: 12,124 in the example
- Exit: Recent high: 12,930
- Conditions: Volume test definition (mine): at least 1.5 x the 20-day average
- Data needed: Daily OHLCV
- Testable: yes
- Claim: None
- Clarity: high

**Rule 10.3 — Call option version with fixed premium levels**
- Type: options
- Market: Dixon 12,500 call
- Timeframe: Days
- Entry: Buy near ₹520
- Stop: ₹390 (-25%)
- Exit: ₹750 (+44%)
- Conditions: Reward to risk about 1.8
- Data needed: Stock option prices
- Testable: yes
- Claim: None
- Clarity: high

**Rule 10.4 — Three to four day sideways breakout**
- Type: futures
- Market: NSE stock futures (example BDL)
- Timeframe: Daily
- Entry: Buy on a break above the 3-4 day range; breakout level number not given
- Stop: 1,370
- Exit: 1,410 then 1,430
- Conditions: Enter only on the break, not before
- Data needed: Daily and intraday OHLC
- Testable: yes
- Claim: None
- Clarity: medium

**Rule 10.5 — Retest of a prior swing high**
- Type: swing
- Market: NSE stocks (example Titan)
- Timeframe: Daily
- Entry: Buy on follow-through the day after a strong move towards an old high; entry price number not given
- Stop: 4,400
- Exit: 4,580 then 4,650
- Conditions: Old high from May
- Data needed: Daily OHLC
- Testable: partly
- Claim: None
- Clarity: medium

**Rule 10.6 — Quality lender below its average P/B**
- Type: investing
- Market: Bajaj Finance and similar lenders
- Timeframe: Yearly
- Entry: Buy when trailing P/B is at least 20% below its 3-5 year average (5.8 vs 7.4 is -22%), AUM growth is above 20% and credit cost is falling
- Stop: number not given
- Exit: Return to average P/B
- Conditions: Credit cost about 146 bps
- Data needed: P/B history, AUM, credit cost
- Testable: yes
- Claim: Re-rating possible (CLAIM)
- Clarity: high

**C. Forecasts to track**
- Angel One ₹355-360; Dixon 12,930; BDL 1,410 and 1,430; Titan 4,580 and 4,650; probable Colgate 2,140-2,160. Short-term calls from early July 2026 (check date), so they can be scored now.
- Bajaj Finance: FY27 AUM growth 23.8-23.9%, credit cost about 146 bps. Check in April-May 2027.

**D. Comment**
These calls have exact stops and targets, so they are ideal for an expert scorecard. Weakness: entry prices are missing for BDL and Titan. A lower average P/B can also mean that the market now expects slower growth.

---
## Top 10 most promising rules
1. **1.1 Monthly Fibonacci pivot ETF swing:** exact formula, weekly effort, long data history and a stated drawdown. Best fit for a busy person.
2. **5.1 Premium-filtered rolling straddle:** sells only while premium is falling, with clear 5-minute entry and exit rules.
3. **8.1 / 8.2 Monthly short straddle with weekly hedges, plus a VIX jump exit:** fully defined. The second rule tests a fix for the known April failure.
4. **2.1 Weekly iron fly with premium-gap filter:** limited loss and an objective premium stop. Needs a retest for Tuesday expiry.
5. **10.2 200 DMA regain with volume:** simple daily rule that can be tested on hundreds of stocks.
6. **3.2 Eight-session range breakout in large caps:** easy to code, clear structure and liquid stocks.
7. **9.2 COT washout in gold:** public weekly data and a sensible reason, useful as a filter for gold longs.
8. **3.3 Three straight gap-up opens:** uncommon and objective, quick to test on Nifty 50 stocks.
9. **4.2 Book +100% and re-buy, direction-free test:** fixed risk, and one test shows whether the idea has any edge.
10. **7.1 RSI 30 to 50 recovery:** one-line entry rule; the exit test will decide its value.

## CSV
```csv
packet,video_id,title,rule,type,market,timeframe,entry,stop,exit,conditions,data_needed,testable,claim,clarity
Packet_2026-12-07_11,dQVkpQW7O78,My Simple Yet Powerful ETF Weekly Swing Trading Strategy,Monthly Fibonacci pivot ETF swing,swing,NSE index and sector ETFs,"Weekly chart, monthly pivot","Weekly close above P, where P = (H+L+C)/3 of the previous month. Buy at Monday's open",Weekly close below S1 = P - 0.382 x (H-L) of the previous month. No intraweek stop,Same as the stop: weekly close below S1; sell on Monday,"Maximum 3 ETFs, one third of capital each. Requiring a fresh cross above P is my test definition","Adjusted ETF weekly OHLC and monthly HLC from 2019, ETF volume",yes,"91 trades since 2019, 57% win rate, about 1:3, about 24% return, about 21% drawdown",high
Packet_2026-12-07_11,dQVkpQW7O78,My Simple Yet Powerful ETF Weekly Swing Trading Strategy,Regime sizing: equity 25% / gold 75% in weak markets,positional,NSE ETFs and gold ETF,Weekly,In a bull or recovery phase use 100% equity; in a weak phase keep 25% in equity and move 75% to a gold ETF,Not applicable,Return to 100% equity when the regime improves,Speaker's sentiment tool is private. Test definition (mine): weak = Nifty weekly close below its 40-week average,Nifty and gold ETF weekly data,partly,Gold usually does better when equity is weak (CLAIM),medium
Packet_2026-12-07_11,dQVkpQW7O78,My Simple Yet Powerful ETF Weekly Swing Trading Strategy,Top-3 selection when signals cluster,swing,NSE ETFs,Weekly,"If more than 3 ETFs signal, buy only the 3 highest ranked",As in the main rule,As in the main rule,Ranking not disclosed. Test definition (mine): 6-month return rank,ETF weekly data,partly,None separately,low
Packet_2026-12-07_11,kPMxf_3c_XA,"Learn ""Weekly Iron Fly Strategy for Beginners” | Simple Adjustments Explained""",Weekly iron fly with premium-gap filter,options,Nifty weekly options,"Friday 9:20 entry, 5-minute premium chart","At Friday 9:20 sell the ATM CE and PE and buy hedges on both sides, only if the combined ATM premium is below the same strike's combined premium at Thursday 15:30",A 5-minute close of the combined premium above the high of Thursday's 15:30 candle,Hold to expiry if the stop is not hit; profit target number not given,Hedge distance not in transcript. Test definition (mine): wings at a distance equal to the premium received,"5-minute Nifty option prices, strike-wise",yes,"Above 70% probability; 2.1%, 1.7%, about 4% per trade",medium
Packet_2026-12-07_11,kPMxf_3c_XA,"Learn ""Weekly Iron Fly Strategy for Beginners” | Simple Adjustments Explained""",Same rule moved to the Tuesday expiry cycle,options,Nifty weekly options,5-minute premium chart,"The example entered on the first session after a Thursday expiry. With Tuesday expiry, the matching entry is Wednesday 9:20 compared with Tuesday 15:30 for the new week's strike",As above,As above,"My adaptation, not said by the speaker. Compare it with the original Friday entry",5-minute Nifty option prices from September 2025,yes,None,medium
Packet_2026-12-07_11,m0_BRhn0nso,🔴Top 20 Stocks Picks LIVE | Stock Market | Top 20 Stocks | Business News | Anuj Singhal | CNBC Awaaz,Close at day high on an all-time high,swing,NSE large and mid caps,Daily,"Buy at the next open if the stock makes a new all-time high and closes at or very near the day's high (test definition, mine: in the top 5% of the day's range)",number not given,number not given (test next-day and 5-day holds),"Example Max Financial, +1.4%",Daily OHLC,yes,None,high
Packet_2026-12-07_11,m0_BRhn0nso,🔴Top 20 Stocks Picks LIVE | Stock Market | Top 20 Stocks | Business News | Anuj Singhal | CNBC Awaaz,Eight-session range breakout,swing,NSE large caps (example L&T),Daily,"Buy after a close above the high of the last 8 sessions' range, with the close near the day high","number not given (logical: back inside the range, my suggestion)",number not given (medium term),Test definition (mine): range height at most 5%,Daily OHLCV,yes,None,high
Packet_2026-12-07_11,m0_BRhn0nso,🔴Top 20 Stocks Picks LIVE | Stock Market | Top 20 Stocks | Business News | Anuj Singhal | CNBC Awaaz,Three straight gap-up opens in a large liquid stock,swing,Nifty 50 stocks,Daily open,Buy after 3 consecutive small gap-up opens (0.5% is called meaningful) together with a chart breakout,number not given,number not given,Compare with the sector to remove general market gaps,Daily OHLC,yes,Shows steady buying at the open (CLAIM),high
Packet_2026-12-07_11,m0_BRhn0nso,🔴Top 20 Stocks Picks LIVE | Stock Market | Top 20 Stocks | Business News | Anuj Singhal | CNBC Awaaz,Avoid or short on EPS estimate cuts,swing,NSE stocks (example BSE),Daily,"Avoid longs when a second broker in 2 days downgrades, cuts EPS and sets a target below market price",number not given,number not given,"BSE: FY27 EPS -6%, FY28 EPS -15%","Dated broker reports, prices",partly,Stock fell about 4.5% on the first day,medium
Packet_2026-12-07_11,m0_BRhn0nso,🔴Top 20 Stocks Picks LIVE | Stock Market | Top 20 Stocks | Business News | Anuj Singhal | CNBC Awaaz,QIP after a sharp rally,swing,NSE stocks (example Netweb),Event-based,"Avoid new longs when a QIP is announced after a run of about 20% or more in a month (Netweb: ₹4,200 to ₹5,200, about +24%)",number not given,Review after QIP pricing,"₹1,200 crore QIP","Exchange filings, daily prices",yes,None,medium
Packet_2026-12-07_11,m0_BRhn0nso,🔴Top 20 Stocks Picks LIVE | Stock Market | Top 20 Stocks | Business News | Anuj Singhal | CNBC Awaaz,Last 90-minute buying,swing,"NSE stocks (example Lodha, realty)",Intraday to next day,Buy at the close if the stock rises from 14:00 to 15:30 with rising volume and closes near the day high,number not given,number not given (test next-day open and close),Volume threshold number not given,15-minute OHLCV,yes,None,medium
Packet_2026-12-07_11,m0_BRhn0nso,🔴Top 20 Stocks Picks LIVE | Stock Market | Top 20 Stocks | Business News | Anuj Singhal | CNBC Awaaz,Large foreign investor block near market price,swing,Newly listed stocks (example Leap India),Daily,Buy when a sovereign or large foreign fund buys in a bulk deal at about the market price,"number not given (logical: a close below the deal price, my suggestion)",number not given,₹155.28 deal price,NSE/BSE bulk deal data,yes,Several foreign investors entered,medium
Packet_2026-12-07_11,nZmjkjQAwtI,low Margin Option Strategy for Unlimited Profits | Margin Required Only 5000-10000,Book +100% and re-buy the same premium,options,Nifty monthly options,Start of month to monthly expiry,"Buy one option with premium near ₹66 (₹5,000 / lot size of 75). Choose CE or PE by chart direction. After each booking, buy a new option near ₹66","No stop; maximum loss is the premium of about ₹5,000 for the first option","Book when profit is about ₹5,000 (about +100%), re-buy, and finish by expiry","For other lot sizes use premium = ₹5,000 / lot size. Larger version ₹132 premium and ₹10,000 booking","Nifty option prices, lot size history",yes,"About ₹32,000 profit in March expiry",medium
Packet_2026-12-07_11,nZmjkjQAwtI,low Margin Option Strategy for Unlimited Profits | Margin Required Only 5000-10000,Direction-free test of the same system,options,Nifty monthly options,Start of month to monthly expiry,"Buy both a ₹66 call and a ₹66 put, or always one side, to see if the method works without chart skill",Premium paid,Book each at +100% and re-buy,"My test version, because the direction rule is subjective",Nifty option prices,yes,None,high
Packet_2026-12-07_11,nZmjkjQAwtI,low Margin Option Strategy for Unlimited Profits | Margin Required Only 5000-10000,Put premiums expand faster in falls,options,Nifty options,Intraday to weekly,"For equal index moves, compare the gain of a ₹66 put in falls with the gain of a ₹66 call in rises",Not applicable,Not applicable,India VIX usually rises in falls,"Option prices, India VIX",yes,Put premiums rise quickly (CLAIM),medium
Packet_2026-12-07_11,oohl2mfR2lA,Nifty weekly strategy | Rolling straddle strategy | Ironfly strategy with advance adjustment,Premium-filtered rolling straddle,options,Nifty weekly options,5-minute closes,Sell the ATM CE and PE after 2 consecutive 5-minute closes of the combined premium below its VWAP,Exit after 2 consecutive 5-minute closes of the combined premium above its VWAP; overall stop -2% of capital,Overall target +2% of capital,Average line is VWAP or an EMA (unclear); test VWAP first. Re-enter on a new signal. Prefer entries after 10:00,"1-minute or 5-minute option prices with volume, strike-wise",yes,+1.2% and +2.2% in two example weeks,high
Packet_2026-12-07_11,oohl2mfR2lA,Nifty weekly strategy | Rolling straddle strategy | Ironfly strategy with advance adjustment,100-point roll instead of 50,options,Nifty weekly options,5-minute closes,"When Nifty closes 100 points from the sold strike, close the straddle and sell the new ATM straddle",As in the main rule,As in the main rule,Only if the premium filter still allows a position; compare with 50-point rolling,5-minute index and option prices,yes,50-point rolling loses (CLAIM),high
Packet_2026-12-07_11,oohl2mfR2lA,Nifty weekly strategy | Rolling straddle strategy | Ironfly strategy with advance adjustment,Overnight conversion to iron fly,options,Nifty weekly options,About 15:25 to next open,Near 15:25 buy a CE and a PE one strike inside the break-even points,Maximum loss set by the hedge width,Sell the hedges next morning and go back to the straddle rules,Examples 150-250 points from the sold strike,Option prices at 15:25 and 9:20,yes,None separately,medium
Packet_2026-12-07_11,oohl2mfR2lA,Nifty weekly strategy | Rolling straddle strategy | Ironfly strategy with advance adjustment,Exit after a gap above 1%,options,Nifty weekly options,Opening,No new entry,Close the overnight position if Nifty opens more than 1% away from the previous close,Not applicable,Same rule whether in profit or loss is my reading,Nifty daily open and close,yes,Gaps above 1% are rare (CLAIM),medium
Packet_2026-12-07_11,rrRo7c-jHOk,Berkshire Hathaway Annual Letter 2018 from Warren Buffett,Stocks versus long bonds,macro,S&P 500; can be adapted to Nifty,Yearly,Prefer stocks when earnings yield is clearly above the long-term government bond yield (3% in the interview),Not applicable,Reduce the preference when bond yields rise above earnings yield,Gap required: number not given. Test the gap in steps of 1%,"Index PE, 10-year and 30-year yields",yes,Stocks are very cheap if 3% rates last (CLAIM),medium
Packet_2026-12-07_11,rrRo7c-jHOk,Berkshire Hathaway Annual Letter 2018 from Warren Buffett,Net buyback at a low price,investing,Cash-rich companies,Yearly,Prefer companies that reduce share count by at least 3% a year (my threshold) while the price is below its 5-year average PE,Not applicable,number not given,"Buybacks funded from free cash flow, not debt","Share count history, free cash flow, PE",yes,Stake rises from 5% to above 6% without buying,medium
Packet_2026-12-07_11,rrRo7c-jHOk,Berkshire Hathaway Annual Letter 2018 from Warren Buffett,Bank quality filter: return on tangible equity,investing,Banks,Yearly,Keep banks with return on tangible equity of at least 15% through several years,Not applicable,Review when the return falls below 15%,Also check price to tangible book,Bank annual reports,yes,15-17% is excellent (CLAIM),high
Packet_2026-12-07_11,rrRo7c-jHOk,Berkshire Hathaway Annual Letter 2018 from Warren Buffett,A 30% fall is not a buy signal by itself,investing,Stocks,Event-based,"After a fall of 30% or more, buy only if expected earnings are stable or rising and the price is reasonable for them",Not applicable,Not applicable,Kraft Heinz example: earnings expected to fall,"Earnings estimates, price",yes,None,medium
Packet_2026-12-07_11,tP-SDaomu6w,RSI Trading Strategy for NIFTY | Exact Entry & Exit Points Explained (Hindi),RSI 30 to 50 recovery long,intraday,Nifty,5-minute,"RSI(14) goes below 30, then a candle closes with RSI above 50: buy on that close","number not given (test definition, mine: lowest low since RSI went below 30)","number not given (test 2R, RSI above 70, and 15:20 exit)",RSI may carry over from the previous day; test same-day signals separately,Nifty 5-minute OHLC,yes,None,high
Packet_2026-12-07_11,tP-SDaomu6w,RSI Trading Strategy for NIFTY | Exact Entry & Exit Points Explained (Hindi),RSI 70 to 50 short (mirror),intraday,Nifty,5-minute,"RSI(14) goes above 70, then a candle closes with RSI below 50: sell on that close",Mirror of the long,Mirror of the long,My mirror version; not stated in the transcript,Nifty 5-minute OHLC,yes,None,medium
Packet_2026-12-07_11,uj-m0qakn60,High Return Options Strategy | 6 Months Backtest with Zero Adjustment,Monthly 50-delta short straddle with weekly long hedges,options,Nifty options,"Positional, weekly roll","Sell 2 lots each of monthly 50-delta CE and PE. Buy 1 lot each of weekly 50-delta CE and PE, and 1 lot each of weekly 10-delta CE and PE",Close all if India VIX is at least 23 and not cooling,Roll weekly legs one day before weekly expiry; roll monthly legs in the last week of the month. Profit target number not given,"With Tuesday expiry, the weekly roll day would be Monday (my adaptation)","Daily and 30-minute option prices with greeks, India VIX",yes,"About ₹75,000 profit on about ₹2.5-3 lakh margin over several months; April loss about ₹35,000",high
Packet_2026-12-07_11,uj-m0qakn60,High Return Options Strategy | 6 Months Backtest with Zero Adjustment,Add a VIX jump exit,options,Nifty options,Daily open,No new entry,"Also close all if VIX rises at least 25% from the previous close (my threshold), even when it is below 23",Not applicable,"The April loss happened at VIX 20.77, so the 23 rule did not trigger",India VIX daily and intraday,yes,"April case: VIX +51% and about ₹35,000 loss",high
Packet_2026-12-07_11,uj-m0qakn60,High Return Options Strategy | 6 Months Backtest with Zero Adjustment,No short volatility before big events,options,Nifty options,Event-based,Do not open or hold the position into events such as the Budget when VIX is already high,Not applicable,Re-enter after VIX normalises (he calls 10-19 normal),Budget example: the market can trend for several weeks,"Event calendar, India VIX",yes,None,medium
Packet_2026-12-07_11,xJLrNPbzmbU,Central Banks Are Buying Gold While Funds Sell — Who Is Right?,"Gold 38.2% retracement support at $3,858",swing,Gold (XAUUSD),Weekly / daily,"Look for longs only if price holds and closes back above about $3,858 after testing it","Weekly close below $3,858 (my definition)","number not given (next level of 50% is about $3,320, my calculation, if support fails)",Valid for the 2015 to 2026 rally; combine with a confirmed reversal,Daily XAUUSD,yes,World Gold Council calls it key support,high
Packet_2026-12-07_11,xJLrNPbzmbU,Central Banks Are Buying Gold While Funds Sell — Who Is Right?,Leveraged long washout in COT,swing,Gold futures,"Weekly, Friday release","Prepare longs when managed-money net longs fall to a low level (test definition, mine: lowest 10% of 3 years) and price stops making new lows",number not given,number not given,"Data is as of Tuesday and released on Friday, so enter only after release","CFTC COT report, gold prices",yes,Futures positioning drives short-term volatility (CLAIM),medium
Packet_2026-12-07_11,xJLrNPbzmbU,Central Banks Are Buying Gold While Funds Sell — Who Is Right?,Central bank buying is not a timing signal,macro,Gold,Quarterly,Do not buy for the short term only because central banks are buying,Not applicable,Not applicable,"Q3 buying +42% YoY, yet price fell about 9% in a month","World Gold Council quarterly data, gold price",yes,None,high
Packet_2026-12-07_11,xJLrNPbzmbU,Central Banks Are Buying Gold While Funds Sell — Who Is Right?,ETF flow confirmation,swing,"Gold, GLD, IAU",30-day rolling,Avoid new longs while GLD shows heavy 30-day outflows (example about $4 billion); turn neutral when flows stop falling,number not given,number not given,"Compare with fund size, not only dollars",GLD and IAU holdings,yes,None,medium
Packet_2026-12-07_11,zJc2XRGxUgo,Top Cash Calls of the Day by Market Experts | Stocks to Watch Today | Intraday Stocks | Anuj Singhal,Base after a correction in an uptrend,swing,NSE stocks (example Angel One),Daily,"Uptrend, correction, 3-day base, then buy as price rises out of the base (about ₹346)","Below the base (₹340, about 1.7%)",₹355 to ₹360,Let the stock open first,Daily OHLC,yes,"Risk ₹6, reward ₹9-14",medium
Packet_2026-12-07_11,zJc2XRGxUgo,Top Cash Calls of the Day by Market Experts | Stocks to Watch Today | Intraday Stocks | Anuj Singhal,200 DMA regain with volume,swing,NSE stocks (example Dixon),Daily,Close back above the 200-day average on above-average volume while making higher highs and higher lows,"12,124 in the example","Recent high: 12,930",Volume test definition (mine): at least 1.5 x the 20-day average,Daily OHLCV,yes,None,high
Packet_2026-12-07_11,zJc2XRGxUgo,Top Cash Calls of the Day by Market Experts | Stocks to Watch Today | Intraday Stocks | Anuj Singhal,Call option version with fixed premium levels,options,"Dixon 12,500 call",Days,Buy near ₹520,₹390 (-25%),₹750 (+44%),Reward to risk about 1.8,Stock option prices,yes,None,high
Packet_2026-12-07_11,zJc2XRGxUgo,Top Cash Calls of the Day by Market Experts | Stocks to Watch Today | Intraday Stocks | Anuj Singhal,Three to four day sideways breakout,futures,NSE stock futures (example BDL),Daily,Buy on a break above the 3-4 day range; breakout level number not given,"1,370","1,410 then 1,430","Enter only on the break, not before",Daily and intraday OHLC,yes,None,medium
Packet_2026-12-07_11,zJc2XRGxUgo,Top Cash Calls of the Day by Market Experts | Stocks to Watch Today | Intraday Stocks | Anuj Singhal,Retest of a prior swing high,swing,NSE stocks (example Titan),Daily,Buy on follow-through the day after a strong move towards an old high; entry price number not given,"4,400","4,580 then 4,650",Old high from May,Daily OHLC,partly,None,medium
Packet_2026-12-07_11,zJc2XRGxUgo,Top Cash Calls of the Day by Market Experts | Stocks to Watch Today | Intraday Stocks | Anuj Singhal,Quality lender below its average P/B,investing,Bajaj Finance and similar lenders,Yearly,"Buy when trailing P/B is at least 20% below its 3-5 year average (5.8 vs 7.4 is -22%), AUM growth is above 20% and credit cost is falling",number not given,Return to average P/B,Credit cost about 146 bps,"P/B history, AUM, credit cost",yes,Re-rating possible (CLAIM),high
```

ALL VIDEOS DONE: 10
