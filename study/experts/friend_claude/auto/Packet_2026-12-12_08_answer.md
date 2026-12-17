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