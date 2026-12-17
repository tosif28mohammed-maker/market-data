# Packet_2026-12-12_05 - Answer

Notes
- Based only on the supplied notes and filtered transcripts. Missing numbers are marked "number not given".
- Claims are the speakers' or publishers' own and are unverified. This is research material, not investment advice.
- Most items here are news articles and RBI releases, not videos. Their numbering follows the packet.
- Many rules in the AI notes were built by that AI from a news report, not stated by the source. Comments point out the weak ones.
- Reward:risk figures and items marked "(test suggestion)" are mine.

### Video 1: Overnight Effect in Gold Mining Stocks - Quantpedia Explains (Trading Strategies) | Quantpedia | --evyUuG50A

Useful: NO - No rule or number in the notes. One idea only: open/high/low/close data can mislead when testing the overnight effect (buy at close, sell at next open) in gold mining stocks.

### Video 2: Tier 2 | HassleForIt | 1iefofmWC_E

Useful: PARTLY

**A. Key points**

1. Funded (prop firm) accounts cap the trader's loss at the evaluation fee while leaving the upside open. The claimed edge is this structure, not the chart.
2. Account cost $139; payouts limited to 50% or 100% of profits; profit split 90/10 (90% to the trader is the usual meaning, but the notes do not say).
3. Passing or payout conditions quoted: 5 winning days of $150-200, or 3 trading days under a 40% consistency rule.
4. Tested on NQ futures data from 2016 to 2026; results consistent but variable.

**B. Rules**

Rule 2.1: **Prop-firm evaluation as a capped-risk bet**

- Type: futures
- Market: NQ (Nasdaq 100) futures, funded accounts
- Timeframe: Intraday
- Entry: Any NQ day-trade method; the actual entry signal: number not given
- Stop: number not given; always stay inside the firm's daily loss limit
- Exit: Same-day exit
- Conditions: Cost $139; 5 winning days of $150-200, or 3 trading days with a 40% consistency rule; payout limit 50% or 100%; split 90/10
- Data needed: NQ intraday data 2016-2026; firm rules; pass rate; payout rate
- Testable: partly
- Claim: Consistent over several years and market conditions
- Clarity: low

**C. Forecasts to track**

None.

**D. Comment**

Unusual: expected value = pass rate x average payout minus $139 per attempt. That can be simulated.  
Weakness: the notes list the data period as the 'entry'; no signal is given. Firms can change rules or refuse payouts, and legality for Indian residents needs checking.

### Video 3: Gold vs Silver: Which Is Safer? Why the World Needs Both in 2026 & Beyond | Growth Mindset AI | BNnVbMjPl20

Useful: PARTLY

**A. Key points**

1. Gold and silver held physically pay no interest or dividend.
2. Drivers of both: real interest rates, US dollar, inflation expectations, sentiment, geopolitics.
3. Silver also depends on industry: electronics, solar, EV parts, brazing alloys.
4. About 3/4 of mined silver is a by-product of lead, zinc, copper and gold mines, so supply does not react quickly to the silver price.
5. Gold-silver ratio = gold price / silver price in the same currency and weight. It is a relative price, not a fixed rule.
6. Physical metal costs: storage, theft, purity checks, dealer spread; silver needs more space.

**B. Rules**

No trading rule in the source.

**C. Forecasts to track**

None.

**D. Comment**

Sound background, no trading rule. The warning that the gold-silver ratio has no fixed 'correct' level is useful against simple ratio trades.  
No ratio level or timing is given.

### Video 4: Nothing Good Happens Below the 200-Day Moving Average | Systematic Investor 341 | Top Traders Unplugged | KEnypJh7uG8

Useful: PARTLY

**A. Key points**

1. Below the 200-day moving average, market behaviour changes: more selling and higher volatility.
2. Trend-following has been difficult because of uncertainty and policy shocks.

**B. Rules**

Rule 4.1: **200-day moving average regime filter**

- Type: positional
- Market: Equity indices (market not specified)
- Timeframe: Daily
- Entry: Hold or allow longs only when the close is above the 200-day moving average (test suggestion)
- Stop: number not given
- Exit: Move to cash or reduce when the close is below the 200-day moving average (test suggestion)
- Conditions: None stated
- Data needed: Daily close; 200 DMA; realised volatility
- Testable: yes
- Claim: More selling and higher volatility below the 200-day average
- Clarity: medium

**C. Forecasts to track**

None.

**D. Comment**

Well known. The claim has two separate tests: lower return and higher volatility below the average. The second is usually the stronger one.  
The source gives no entry or exit; repeated false crosses in sideways markets are the main cost.

### Video 5: Magical RSI Trading Strategy (Backtest & Rules) | Quantified Strategies | LsLv-m1AAK4

Useful: YES

**A. Key points**

1. Buy when RSI is below 20.
2. Sell when RSI is above 60, or when today's close is above yesterday's high.
3. RSI period, market, stop and test results are not in the notes.

**B. Rules**

Rule 5.1: **RSI below 20 mean reversion**

- Type: swing
- Market: Not specified
- Timeframe: Daily (implied by 'today's close')
- Entry: Buy when RSI < 20
- Stop: none; number not given
- Exit: Sell when RSI > 60 or today's close > yesterday's high, whichever comes first
- Conditions: RSI period: number not given
- Data needed: Daily OHLC
- Testable: yes
- Claim: none in the notes
- Clarity: medium

**C. Forecasts to track**

None.

**D. Comment**

Simple and fully codable once the RSI period is fixed. Test short periods such as 2-5 as well as 14, because 14-period RSI rarely falls below 20 on an index.  
Weakness: no stop, so a crash can cause a large loss; add a 200-day average filter and compare.

### Video 6: CAS impact: Sensex, Nifty jump over 0.8% on 1st day of revised closing auction rules: Can markets turn positive in 2026? | LiveMint markets (article) | 11796640127319

Useful: YES

**A. Key points**

1. Revised Closing Auction Session (CAS) rules took effect on Monday 7 December 2026. Sensex and Nifty rose over 0.8% that day.
2. Cash market continuous trading runs to 3:30 pm. CAS price band: plus or minus 3% from the reference price.
3. Reference price: VWAP of trades from 3:15 to 3:30 pm, calculated between 3:30 and 3:31 pm.
4. Orders: market and limit orders 3:31-3:36 pm; after that limit orders only; the window closes at a random moment in the final two minutes.
5. Post-closing session: 3:50-4:00 pm.
6. Expiry days (Tuesday and Thursday): closing and final settlement price = VWAP of 3:00-3:30 pm.
7. Stock derivatives trade until 3:45 pm daily. Expiring index contracts stop at 3:30 pm; other index contracts trade until 3:45 pm.

**B. Rules**

Rule 6.1: **Expiry settlement uses the 3:00-3:30 pm VWAP**

- Type: options
- Market: Index and stock derivatives, NSE and BSE
- Timeframe: Expiry day 3:00-3:30 pm
- Entry: No entry. Use a running VWAP of the underlying from 3:00 pm to estimate the settlement price
- Stop: not applicable
- Exit: Settlement at the 3:00-3:30 pm VWAP
- Conditions: Expiry days Tuesday and Thursday
- Data needed: 1-minute underlying data with volume; settlement prices
- Testable: yes
- Claim: Official rule effective 7 December 2026
- Clarity: high

Rule 6.2: **New closing auction timetable**

- Type: other
- Market: NSE and BSE cash market
- Timeframe: 3:15-4:00 pm
- Entry: Closing orders: market or limit 3:31-3:36 pm; limit only afterwards
- Stop: not applicable
- Exit: not applicable
- Conditions: Auction price limited to +/-3% of the 3:15-3:30 pm VWAP; random close in the last two minutes
- Data needed: Closing auction data from 7 December 2026
- Testable: yes
- Claim: Official rule
- Clarity: high

**C. Forecasts to track**

None.

**D. Comment**

Most useful factual item in this packet. Backtests that use the old closing price or old timings must be split at 7 December 2026.  
As 3:30 pm approaches the settlement VWAP becomes harder to move, so a last-minute spike matters less than it looks.

### Video 7: Smaller banks under pressure ahead of RBI Policy; CUB, DCB, slide up to 6% | Business Standard markets (article) | 126120300475_1

Useful: PARTLY

**A. Key points**

1. City Union Bank, DCB Bank and other small private banks, and PSU banks, fell up to 6% before the RBI policy because a rate hike was feared.
2. Forecast FY26-28 earnings growth: private banks 22% a year, PSU banks 11% a year.
3. System credit growth of 16.5-19.5% year on year supports the sector.

**B. Rules**

Rule 7.1: **Short small banks before an RBI hike**

- Type: swing
- Market: Small and mid-sized private banks, PSU banks
- Timeframe: 1-3 days before the RBI decision (test suggestion)
- Entry: Short or underweight when these shares weaken before the policy
- Stop: Above the recent swing high
- Exit: On the policy announcement or at support
- Conditions: Rate-hike expectation; inflation pressure
- Data needed: Daily OHLC of bank shares; RBI policy dates
- Testable: yes
- Claim: Shares slid up to 6% before the policy
- Clarity: medium

Rule 7.2: **Prefer private banks over PSU banks**

- Type: investing
- Market: Indian banks
- Timeframe: FY26-28
- Entry: Overweight private banks against PSU banks
- Stop: number not given
- Exit: number not given
- Conditions: Earnings growth 22% against 11% a year; credit growth 16.5-19.5%
- Data needed: Bank earnings; index returns
- Testable: yes
- Claim: Private banks will outperform PSU banks
- Clarity: medium

**C. Forecasts to track**

- Private bank earnings +22% a year, PSU banks +11% a year: FY26 to FY28.

**D. Comment**

Read with Videos 20, 27 and 41: banks rose sharply once the 50 bps hike came. So the short must be closed before or at the announcement.  
The better test is the full event: weakness before, rebound after.

### Video 8: MCX gold recovers ₹3,300 from day's low, silver pares losses; what changed after US jobs data ahead of US Fed meet? | LiveMint markets (article) | 11796397375310

Useful: YES

**A. Key points**

1. MCX Gold December contract recovered Rs 3,331 per 10 g from the day's low after weak US jobs data.
2. US nonfarm payrolls fell by 6,000 in November, with earlier months revised down.
3. Dollar index dropped to 104.8.

**B. Rules**

Rule 8.1: **Buy MCX Gold after a weak US payroll number**

- Type: intraday
- Market: MCX Gold futures
- Timeframe: US jobs release to session close
- Entry: After payrolls miss the forecast and the dollar index falls, buy when gold breaks the high of the first candle after the release (test suggestion)
- Stop: Below the day's low
- Exit: Day's high or session close
- Conditions: Both conditions: payroll miss and falling dollar index (104.8 in the example). Size of miss: number not given
- Data needed: Payroll actual and forecast; DXY and MCX Gold intraday
- Testable: yes
- Claim: Gold rebounded Rs 3,331 from the low
- Clarity: medium

**C. Forecasts to track**

None.

**D. Comment**

Corrected: the notes say enter 'at the intraday low', which is known only later, so I replaced it with a candle-break trigger.  
One example only. On release nights spreads widen and the first move can reverse.

### Video 9: MCX Gold rates crash from ₹1.8 lakh in Jan to ₹1.25 lakh/10 gms. Can it fall below ₹1 lakh? What 50 yrs of history say? | LiveMint markets (article) | 11796179908032

Useful: YES

**A. Key points**

1. MCX Gold fell from Rs 1.8 lakh in January to Rs 1.25 lakh per 10 g.
2. International gold: key support $3,420-3,500. A decisive break below $3,420 opens $3,000. A sustained move above $3,800 weakens the bearish trend.
3. MCX Gold: key support Rs 1,17,500-1,20,000. A break below opens Rs 1,10,000, then Rs 1,00,000.
4. MCX Gold resistance: Rs 1,27,000 and Rs 1,30,000.

**B. Rules**

Rule 9.1: **International gold breakdown short**

- Type: positional
- Market: International gold (USD per ounce)
- Timeframe: Daily
- Entry: Daily close below $3,420
- Stop: Above $3,500
- Exit: $3,000
- Conditions: Decisive break of the $3,420-3,500 support zone. Cancel the bearish view above $3,800
- Data needed: Daily gold OHLC
- Testable: yes
- Claim: A fall to $3,000 is possible
- Clarity: high

Rule 9.2: **MCX Gold breakdown short**

- Type: positional
- Market: MCX Gold
- Timeframe: Daily
- Entry: Daily close below Rs 1,17,500 per 10 g
- Stop: Above Rs 1,20,000
- Exit: Rs 1,10,000, then Rs 1,00,000
- Conditions: Decisive break of the Rs 1,17,500-1,20,000 zone
- Data needed: MCX Gold daily OHLC
- Testable: yes
- Claim: A fall to Rs 1 lakh is possible
- Clarity: high

Rule 9.3: **MCX Gold breakout long**

- Type: positional
- Market: MCX Gold
- Timeframe: Daily
- Entry: Sustained daily close above Rs 1,30,000
- Stop: Below Rs 1,27,000
- Exit: Next resistance or trailing stop; number not given
- Conditions: Both resistance levels (Rs 1,27,000 and Rs 1,30,000) crossed
- Data needed: MCX Gold daily OHLC
- Testable: yes
- Claim: Near-term sentiment improves
- Clarity: medium

**C. Forecasts to track**

- International gold to $3,000 if $3,420 breaks. Time frame: not given.
- MCX Gold to Rs 1,10,000 and Rs 1,00,000 if Rs 1,17,500 breaks. Time frame: not given.

**D. Comment**

Clear levels on both sides. Reward:risk from the trigger prices is about 5:1 (international) and 7:1 (MCX, final target).  
Weakness: stops are placed inside the old zone, so a normal retest of the broken level can hit them. 'Decisive' is read here as a daily close.

### Video 10: Tokyo's core CPI hits 2.9%, strengthening case for BOJ rate hike in December | CNBC-TV18 market (article) | 20042574

Useful: PARTLY

**A. Key points**

1. Tokyo core CPI rose 2.9% in November, the highest since July 2025.
2. Core-core inflation (without fresh food and energy) was 2.5%.
3. Electricity rose 9.5% and city gas nearly 14% as summer subsidies ended. Rice fell nearly 34%, the steepest fall since records began in 1971.
4. Bank of Japan (BOJ) decision: 18 December.

**B. Rules**

Rule 10.1: **Position for a BOJ hike after high Tokyo CPI**

- Type: macro
- Market: Japanese government bonds, yen
- Timeframe: CPI release to BOJ decision
- Entry: When Tokyo core CPI is about 2.9% and core-core is rising: short JGB futures and/or long yen
- Stop: number not given
- Exit: On the BOJ decision date (18 December)
- Conditions: Core-core at 2.5%; BOJ decision in the following weeks
- Data needed: Tokyo CPI; JGB futures; USDJPY; BOJ dates
- Testable: partly
- Claim: Strengthens the case for a December hike
- Clarity: medium

**C. Forecasts to track**

- BOJ rate hike: 18 December 2026.

**D. Comment**

Corrected: the notes say 'long/short currency', which is not testable. A hike normally means short bonds or long yen.  
Weakness: part of the inflation came from subsidies ending, and a widely expected hike may already be priced in.

### Video 11: Gold slips from 2-week high as dollar strengthens ahead of US Fed meet: Should investors book profits or stay invested? | LiveMint markets (article) | 11796647974290

Useful: PARTLY

**A. Key points**

1. Gold and silver fell from intraday highs after a two-week high, but kept weekly gains.
2. US payrolls fell 6,000 against a forecast rise of 90,000 (Video 22 gives the forecast as 86,000).
3. Market pricing for 2027 moved from three quarter-point Fed hikes to two. A 25 bps December hike had about 95% probability.
4. When technology shares such as Nvidia fall, investors may sell profitable gold and silver to raise cash.

**B. Rules**

Rule 11.1: **Negative payrolls reduce expected hikes**

- Type: macro
- Market: Fed rate futures, gold, dollar
- Timeframe: Days after the release
- Entry: No entry stated. When payrolls are negative against a positive forecast, expect one fewer 25 bps hike to be priced for the next year
- Stop: not applicable
- Exit: not applicable
- Conditions: Example: -6,000 against +90,000; pricing moved from 3 to 2 hikes
- Data needed: Payrolls against forecast; Fed funds futures
- Testable: yes
- Claim: 2027 pricing fell from three hikes to two
- Clarity: medium

Rule 11.2: **Technology sell-off as a warning for gold and silver**

- Type: macro
- Market: Gold, silver
- Timeframe: 1-5 days (test suggestion)
- Entry: No new longs; consider booking profit in gold and silver during a sharp technology sell-off. Size of sell-off: number not given
- Stop: number not given
- Exit: number not given
- Conditions: Risk sentiment worsening; metals already in profit
- Data needed: Nasdaq or Nvidia daily; gold and silver daily
- Testable: yes
- Claim: Investors sell profitable positions to raise cash
- Clarity: medium

**C. Forecasts to track**

- Two 25 bps Fed hikes in 2027 (market pricing before the December meeting).

**D. Comment**

The technology-to-gold link is the testable part: check gold's return after days when Nasdaq falls 2% or more.  
It goes against the usual safe-haven idea, and normally appears only in severe stress.

### Video 12: India bonds bolted in place as Fed decision looms | ET Markets (article) | 136581489

Useful: YES

**A. Key points**

1. The benchmark 6.94% 2036 government bond yield was steady near 7.288% before the Fed decision and India's November CPI.
2. RBI raised the repo rate by 50 bps to 6%; 75 bps in total in this cycle. Bank of America, Axis Bank and Capital Economics expect 6.50% at the end of the cycle.
3. Brent near or above $90 because of the US-Iran war raises inflation, the fiscal deficit and pressure on the rupee.
4. The new 10-year bond auction on Friday tests demand.

**B. Rules**

Rule 12.1: **Avoid long bonds when oil and inflation are high**

- Type: investing
- Market: Indian government bonds and long-duration debt funds
- Timeframe: Months
- Entry: Hold short-duration bonds instead of long-duration when all conditions are true
- Stop: number not given
- Exit: Return to long duration when the hiking cycle peaks and cuts are expected
- Conditions: Brent at or above $90; CPI above 6%; RBI or Fed raising rates
- Data needed: Brent; CPI; repo rate; 10-year yield; short and long bond indices
- Testable: yes
- Claim: Oil, inflation and tightening press on bonds and the rupee
- Clarity: high

**C. Forecasts to track**

- RBI repo rate to 6.50% by the end of the cycle (from 6%): no date given.

**D. Comment**

Good: three numeric conditions that define a regime.  
Weakness: the exit is vague. A measurable substitute is the first RBI meeting without a hike. At 7.288% much bad news may already be in the price.

### Video 13: Fed raises interest rates by 25 bps, signals two more hikes in 2027 | CNBC-TV18 market (article) | 20051807

Useful: YES

**A. Key points**

1. The Fed raised rates by 25 bps to 4-4.25% at its December 2026 meeting and signalled at least two more hikes in 2027; median projection 4.6%.
2. Fed forecasts: 2027 core inflation 2.7%, headline 2.4%; GDP growth 2.9% in 2026 and 2.5% in 2027; unemployment 4.2%.
3. S&P 500, Nasdaq and Dow fell about 0.4-0.5% after the decision.

**B. Rules**

Rule 13.1: **Short US indices on a hawkish Fed hike**

- Type: macro
- Market: S&P 500, Nasdaq
- Timeframe: Same day to a few days
- Entry: Short after a rate hike whose dot plot shows further hikes
- Stop: Above the swing high before the announcement
- Exit: Cover after the index has fallen 0.5-1% from its pre-announcement level
- Conditions: Hike and hawkish projections together
- Data needed: Index intraday data on Fed days; dot plots
- Testable: yes
- Claim: Indices fell 0.4-0.5%
- Clarity: medium

**C. Forecasts to track**

- Two more Fed hikes in 2027; federal funds rate median 4.6%.
- 2027: US core inflation 2.7%, headline 2.4%, GDP growth 2.5%, unemployment 4.2%.

**D. Comment**

Weak logic: the index had already fallen 0.4-0.5% and the target is only 0.5-1%, so little profit remains after costs.  
Video 6 of Packet_2026-12-12_04 says US markets fell about 1.4% and then closed flat after a Fed hike. If it is the same event, the reports conflict; check the closing data.

### Video 14: Nifty eyes 26,200 as rally strengthens; 6 sectors signal outperformance | ET Markets (article) | 136050218

Useful: YES

**A. Key points**

1. Nifty rose 2.61% (656.30 points) in the week to 25,935.35. India VIX rose 3.94% to 16.11.
2. Resistance 25,950-26,200; supports 25,500 and 25,350.
3. Weekly RSI 65.74, a fresh 14-period high; weekly MACD above its signal line.
4. Relative Rotation Graph (RRG) against CNX 500. Leading: Bank, PSU Bank, Services, Media, IT, Financial Services. Weakening: Pharma, Realty. Lagging: Metal, Midcap, Energy, Auto (Auto improving). Improving: FMCG, PSE, Infrastructure.

**B. Rules**

Rule 14.1: **RRG leading-quadrant sector rotation**

- Type: positional
- Market: Nifty sector indices against Nifty 500
- Timeframe: Weekly
- Entry: Buy sectors in the leading quadrant (relative strength and its momentum both above 100 (test suggestion))
- Stop: number not given
- Exit: Exit when the sector moves to the weakening or lagging quadrant
- Conditions: Weekly rebalancing (test suggestion)
- Data needed: Weekly sector index and Nifty 500 prices
- Testable: yes
- Claim: Leading sectors are expected to outperform
- Clarity: medium

Rule 14.2: **No chasing near 25,950-26,200**

- Type: swing
- Market: Nifty
- Timeframe: Weekly
- Entry: No fresh long near resistance; buy nearer 25,500 or 25,350 (test suggestion)
- Stop: number not given
- Exit: Book profit in 25,950-26,200
- Conditions: Weekly RSI 65.74; VIX 16.11 and rising with price
- Data needed: Nifty and India VIX data
- Testable: yes
- Claim: The zone is resistance
- Clarity: medium

**C. Forecasts to track**

- Nifty to face resistance at 25,950-26,200 with support at 25,500 and 25,350: the following week.

**D. Comment**

Useful: RRG can be coded as a weekly sector strategy. VIX rising together with Nifty is an unusual warning worth a separate test.  
Weakness: sectors often enter 'leading' after much of the move is over. Compare entry in 'improving' as well.

### Video 15: Motilal Oswal sees 20% upside in this automaker on market share gains, margin recovery | CNBC-TV18 market (article) | 20051996

Useful: YES

**A. Key points**

1. Motilal Oswal: Maruti target Rs 16,200, 20% above Rs 13,500.
2. FY27-29 growth a year: revenue 12%, EBITDA 26%, PAT 29%. Domestic volumes +10% a year FY26-29, helped by GST changes.
3. EBITDA margin 8.9% (FY27), 10.5% (FY28), 11.2% (FY29).
4. Compact cars +21% in FY27 to October. Market share 40.6%, up 2.3 percentage points, with low dealer inventory.
5. Six new models by FY31, including a 3-row electric vehicle in Q4 FY27. Exports: 448,000 in FY26 (+35%), target 750,000-800,000 by FY31.
6. The Eighth Pay Commission could lift demand.
7. Consensus: 44 of 50 analysts (88%) say Buy; average target Rs 14,553 against a price of Rs 13,650.
8. Opposite view: Kotak cut to Reduce, fair value Rs 13,750, because the recovery is already priced in.

**B. Rules**

Rule 15.1: **Maruti margin and market-share recovery**

- Type: investing
- Market: Maruti Suzuki
- Timeframe: 12 months or more
- Entry: Buy near Rs 13,500-13,650
- Stop: number not given
- Exit: Rs 16,200
- Conditions: Market share holds near 40.6%; EBITDA margin rises from 8.9% to 10.5% in FY28. Exit if quarterly margin does not improve (test suggestion)
- Data needed: Quarterly margin, volumes, market share; price
- Testable: partly
- Claim: 20% upside
- Clarity: medium

**C. Forecasts to track**

- Maruti Rs 16,200 (Motilal Oswal); Rs 13,750 (Kotak); consensus Rs 14,553: about 12 months.
- EBITDA margin 10.5% in FY28 and 11.2% in FY29.
- Exports 750,000-800,000 units by FY31.

**D. Comment**

Balanced because an opposing broker view is included. The average target is only about 7% above the price, so the 20% case is an optimistic one.  
When 88% already say Buy, few new buyers may remain.

### Video 16: Money Market Operations as on November 20, 2026 | RBI press releases (article) | prid=64018

Useful: PARTLY

**A. Key points**

1. 20 Nov 2026, overnight segment: only Rs 14,897.60 crore, 5.64%, range 4.80-5.95%.
2. Call money: Rs 1,283.60 crore, 5.27%, range 5.00-5.70%.
3. Triparty repo: Rs 5,479.30 crore, 5.56%, range 5.00-5.74%.
4. RBI 3-day variable rate repo, maturing 23 Nov: Rs 50,003 crore at 5.56%. A second operation that day is cut off here (see Video 42).

**B. Rules**

No trading rule in the source.

**C. Forecasts to track**

None.

**D. Comment**

Macro data only. Volume is about 2% of a normal day, so do not compare these averages with other days.

### Video 17: JP Morgan sees Indian stocks rise further in 2027 after 'great comeback' of 2026 | CNBC-TV18 market (article) | 20042274

Useful: YES

**A. Key points**

1. JP Morgan Nifty targets for end-2027: base 29,000 (about 12% upside), bull 31,000, bear 22,000.
2. MSCI India earnings growth: 12% in 2026, 14% in 2027.
3. Up to $100 billion of FII inflow is possible if long-only funds return to benchmark weight.
4. Domestic cyclicals preferred over exporters because of lower oil and a firmer rupee.
5. Overweight: financials, industrials, healthcare, consumer discretionary. Underweight: materials (metals and mining cut by two notches) and IT.
6. Assumes three 25 bps RBI hikes. Risks: US hikes, weak monsoon, El Nino food inflation, rural stress, fiscal consolidation.

**B. Rules**

Rule 17.1: **Nifty 2027 scenario range**

- Type: investing
- Market: Nifty 50
- Timeframe: To end-2027
- Entry: Hold or buy Nifty for the base case of 29,000
- Stop: 22,000 (bear case)
- Exit: 29,000 base; reduce near 31,000
- Conditions: Earnings growth about 14% in 2027
- Data needed: Nifty; MSCI India earnings
- Testable: partly
- Claim: About 12% upside in the base case
- Clarity: medium

Rule 17.2: **Domestic cyclicals over IT and metals**

- Type: investing
- Market: Nifty sector indices
- Timeframe: 2027
- Entry: Overweight financials, industrials, healthcare, consumer discretionary; underweight IT, metals and mining
- Stop: number not given
- Exit: Review at year end; number not given
- Conditions: Oil falling and rupee firm
- Data needed: Sector indices; Brent; USDINR
- Testable: yes
- Claim: Domestic cyclicals will beat exporters
- Clarity: medium

**C. Forecasts to track**

- Nifty 29,000 (bull 31,000, bear 22,000): end-2027.
- MSCI India earnings +14% in 2027.
- Three 25 bps RBI hikes; RBI has since raised 50 bps in one step (Video 20).

**D. Comment**

The notes turned scenarios into a trade. From about 25,900, base gain is about 3,100 points and bear loss about 3,900, so reward:risk is below 1:1.  
Use the sector view as a relative trade instead; that part is testable.

### Video 18: Gold rebounds as dollar, Treasury yields retreat; on track for weekly loss | ET Markets (article) | 136671799

Useful: PARTLY

**A. Key points**

1. Gold rebounded from a one-week low as the dollar weakened and the US 10-year yield fell to a more than two-week low. It was still heading for a weekly loss.
2. Dip buyers appear once most of a hawkish Fed outlook is already in the price.

**B. Rules**

Rule 18.1: **Gold dip when dollar and yields both fall**

- Type: swing
- Market: Gold
- Timeframe: Daily
- Entry: Buy after gold makes a one-week low and then closes up, while the dollar index falls and the US 10-year yield makes a two-week low
- Stop: number not given; below the one-week low (test suggestion)
- Exit: number not given; 5 trading days (test suggestion)
- Conditions: Best after the Fed meeting has passed
- Data needed: Gold, DXY and US 10-year yield, daily
- Testable: yes
- Claim: Bargain hunters enter after the Fed outlook is priced in
- Clarity: medium

**C. Forecasts to track**

None.

**D. Comment**

The 'two-week low in yields + one-week low in gold' pair is a useful divergence and easy to code.  
Weakness: gold, dollar and yields move together on the same day, so much of the move is gone by the close.

### Video 19: Sensex Today | Stock Market LIVE Updates: Nifty may slump to 25,700 at open; auto stocks in focus | CNBC-TV18 market (article) | 20045924

Useful: YES

**A. Key points**

1. Headline: Nifty seen opening near 25,700.
2. Tata Steel: buy on dips, support Rs 150-155.
3. Aditya Birla Capital: Nomura starts with Buy, target Rs 520.
4. IndiGo: Elara cuts to Sell, target Rs 5,000; book profit on rallies.
5. Chemicals: structural drivers are CDMO, import substitution, battery materials and premium consumer ingredients. Names in the notes: Jubilant Ingrevia, Godrej Agrovet, SH Kelkar.

**B. Rules**

Rule 19.1: **Tata Steel support buy**

- Type: swing
- Market: Tata Steel
- Timeframe: Daily
- Entry: Buy in Rs 150-155
- Stop: number not given; daily close below Rs 150 (test suggestion)
- Exit: number not given
- Conditions: Price dips into the zone
- Data needed: Daily OHLC
- Testable: partly
- Claim: Buy on dips
- Clarity: medium

Rule 19.2: **Aditya Birla Capital broker initiation**

- Type: investing
- Market: Aditya Birla Capital
- Timeframe: 12 months (test suggestion)
- Entry: Buy at market price after the Nomura initiation. Price: number not given
- Stop: number not given
- Exit: Rs 520
- Conditions: New Buy coverage
- Data needed: Daily OHLC; initiation date
- Testable: partly
- Claim: Target Rs 520
- Clarity: medium

Rule 19.3: **IndiGo: sell rallies after downgrade**

- Type: investing
- Market: IndiGo
- Timeframe: Months
- Entry: Existing holders sell on rallies. Level: number not given
- Stop: not applicable
- Exit: Broker target Rs 5,000 (expected fall, not a profit target for holders)
- Conditions: Sell rating from Elara
- Data needed: Daily OHLC
- Testable: partly
- Claim: Target Rs 5,000
- Clarity: medium

Rule 19.4: **Chemicals: CDMO and import substitution over commodity**

- Type: investing
- Market: Indian specialty chemicals
- Timeframe: Multi-year
- Entry: Prefer companies with CDMO, import-substitution or battery-material business (Jubilant Ingrevia, Godrej Agrovet, SH Kelkar)
- Stop: number not given
- Exit: number not given
- Conditions: Share of sales from these lines: number not given
- Data needed: Segment revenue; margins
- Testable: no
- Claim: Structural growth
- Clarity: low

**C. Forecasts to track**

- Aditya Birla Capital Rs 520; IndiGo Rs 5,000. Time frame: not given.

**D. Comment**

Broker calls without stops. The general test is better: average return 1, 5 and 60 days after new Buy or Sell ratings on F&O shares.  
Corrected: the notes treat Rs 5,000 as an exit for IndiGo holders; it is the level the broker expects price to fall to.

### Video 20: Pulse of the Street: Stocks shrug off RBI’s sharp 50-bps hike, post weekly gains | LiveMint markets (article) | 11796387873960

Useful: YES

**A. Key points**

1. RBI raised the repo rate by 50 bps from 5.5% to 6% after inflation crossed 6% in October.
2. RBI forecasts for FY27: growth 7.5% (earlier 7.1%), inflation 5.3%.
3. Week: BSE Bankex +1.5%, healthcare +2.6%, capital goods +2.4%; metals -1.2%, oil and gas -1.06%, auto -0.83%.
4. FPIs bought Rs 12,285 crore net; DIIs sold Rs 138 crore.
5. Nifty trades above 20 times FY27 earnings after a rise of about 13% in November.

**B. Rules**

Rule 20.1: **Buy banks after a larger-than-expected RBI hike**

- Type: swing
- Market: Bank Nifty, bank shares
- Timeframe: Policy day, then days to weeks
- Entry: Buy bank shares after a surprise or 50 bps hike
- Stop: Below the policy-day low (from Video 41)
- Exit: number not given; test 1, 5, 20 and 60 days (test suggestion)
- Conditions: Loans linked to the repo rate reprice faster than deposits
- Data needed: RBI decisions against forecasts; Bank Nifty
- Testable: yes
- Claim: Margins widen; Bankex +1.5% in the week
- Clarity: medium

Rule 20.2: **Avoid rate-sensitive sectors in a hiking cycle**

- Type: positional
- Market: Auto, consumer durables, real estate
- Timeframe: Months
- Entry: Underweight or avoid while the RBI is raising rates sharply
- Stop: not applicable
- Exit: Return when the cycle peaks and cuts begin
- Conditions: Aggressive tightening (50 bps step in the example)
- Data needed: Repo rate history; sector indices against Nifty
- Testable: yes
- Claim: Autos fell 0.83% in the week
- Clarity: medium

Rule 20.3: **Caution when Nifty PE is above 20 after a big month**

- Type: positional
- Market: Nifty 50
- Timeframe: 1-3 months (test suggestion)
- Entry: No fresh lump-sum buying; book part profit when forward PE > 20 and the past month's rise is 10% or more (example about 13%)
- Stop: not applicable
- Exit: Return to normal buying when either condition ends (test suggestion)
- Conditions: Both conditions together
- Data needed: Forward PE history; monthly Nifty returns
- Testable: yes
- Claim: Limited room for further sharp gains
- Clarity: high

**C. Forecasts to track**

- RBI FY27: growth 7.5%, average inflation 5.3%.

**D. Comment**

The PE > 20 plus double-digit month rule is numeric and unusual because it joins value and momentum. Few months qualify, so the sample is small.  
Weakness on banks: higher rates also cause treasury losses and later bad loans. The margin gain may reverse when deposits reprice.

### Video 21: Black Box shares: AI stock rallies 70% in 2026; what's driving the surge | Target, other key levels you may like to know | LiveMint markets (article) | 11796196968767

Useful: YES

**A. Key points**

1. Black Box: cup-and-handle on the daily chart; breakout level Rs 950; resistance zone Rs 950-970 rejected price several times since mid-October.
2. Higher highs and higher lows since support at the 200-day EMA on 4 September. RSI and ADX rising.
3. Q2 FY27: revenue +22% to Rs 1,936 crore, EBITDA +23% to Rs 175 crore, profit +31% to Rs 73 crore.
4. Order backlog $1.04 billion, +88%, giving 24-36 months of visibility. First-half orders $637 million, +62%; data centre orders above $250 million.
5. Data centre share of revenue: about 17% in FY26, 20% in Q2, about 30% expected in FY27.
6. New order of $131 million (about Rs 1,240 crore) from a US hyperscaler over three years. The share is up 70% in 2026.

**B. Rules**

Rule 21.1: **Black Box cup-and-handle breakout**

- Type: swing
- Market: Black Box
- Timeframe: Daily
- Entry: Buy on a daily close above Rs 970 (top of the Rs 950-970 zone) with strong volume; 1.5 times the 20-day average (test suggestion)
- Stop: number not given; below the handle low (test suggestion)
- Exit: number not given
- Conditions: Price above the 200-day EMA; RSI and ADX rising
- Data needed: Daily OHLCV; RSI; ADX; 200 EMA
- Testable: yes
- Claim: Breakout above a repeatedly tested resistance
- Clarity: medium

**C. Forecasts to track**

- Data centre share of revenue to about 30% in FY27.

**D. Comment**

Good mix of chart and order data. Use Rs 970, not Rs 950, because sellers appeared through the whole zone.  
Tension in the data: first-half share would have to rise sharply for the full year to reach 30% from 20%. No stop or target is given.

### Video 22: US stock market today: S&P 500 falls 1%, Nasdaq slides 2% as AI stock sell-off deepens | CNBC-TV18 market (article) | 20048675

Useful: PARTLY

**A. Key points**

1. S&P 500 fell 1% and Nasdaq 2%. Nvidia fell 7% on worries about a late 10-Q filing and softer OpenAI revenue targets.
2. Semiconductors: Micron and Broadcom -5% each, AMD -7%, iShares Semiconductor ETF -5%; CoreWeave -9%.
3. US jobs fell 6,000 against a forecast rise of 86,000 (Video 11 says 90,000); unemployment 4%. A 25 bps hike had nearly 95% probability.
4. NIIT Learning Systems: buyback of up to 82.5 lakh shares at Rs 220.
5. Other Indian news: Juniper Green 25-year contract for 50 MW wind; Rubicon Research's Satara plant received VAI status from the USFDA; Sun Pharma completed the Organon purchase and entered the top 25 global pharma companies.

**B. Rules**

Rule 22.1: **Buyback arbitrage: NIIT Learning Systems**

- Type: other
- Market: NIIT Learning Systems; general buybacks
- Timeframe: Announcement to tender
- Entry: Buy below Rs 220 if the discount is large enough. Minimum discount: number not given
- Stop: number not given
- Exit: Tender at Rs 220; sell the unaccepted shares in the market
- Conditions: Up to 82.5 lakh shares; buy before the record date; check the expected acceptance ratio and tax
- Data needed: Buyback price, size, record date, acceptance ratio, market price
- Testable: yes
- Claim: Premium in the buyback price
- Clarity: medium

Rule 22.2: **Short technology after negative payrolls**

- Type: swing
- Market: Nasdaq, AI shares
- Timeframe: Jobs release to Fed decision
- Entry: Short or reduce technology when payrolls are negative against a positive forecast
- Stop: number not given
- Exit: Before the Fed rate decision
- Conditions: Fed hike still expected
- Data needed: Payrolls; Nasdaq daily; Fed dates
- Testable: yes
- Claim: Technology fell after the report
- Clarity: low

**C. Forecasts to track**

None.

**D. Comment**

The second rule is weakly supported: the reported causes were Nvidia's filing delay and OpenAI targets, not the jobs data.  
For buybacks, profit depends on the acceptance ratio and tax, which the notes ignore.

### Video 23: Directions under Section 35 A read with Section 56 of the Banking Regulation Act, 1949 – Nagar Sahakari Bank Ltd., Maharajganj, U.P. | RBI press releases (article) | prid=64130

Useful: NO - Regulatory notice restricting one small co-operative bank (Maharajganj, U.P.) for six months; no market or trading content.

### Video 24: Nifty Outlook for December 2: Index faces resistance at higher levels ahead of expiry, RBI policy | CNBC-TV18 market (article) | 20045754

Useful: YES

**A. Key points**

1. Nifty support: 25,500-25,800, or more tightly 25,550-25,700. Resistance: 26,000-26,100.
2. A sustained move above 26,000 opens 26,373 (previous all-time high) and 26,500.
3. Bank Nifty support 63,700-63,800; resistance 64,600-64,700. Above 64,700: 65,100 and 65,500.
4. Aditya Birla Sun Life Insurance will invest Rs 250 crore in DCB Bank through a preferential issue.

**B. Rules**

Rule 24.1: **Nifty support-band buy**

- Type: swing
- Market: Nifty
- Timeframe: 1-3 days
- Entry: Buy a dip into 25,550-25,700
- Stop: Below 25,500
- Exit: 26,000-26,100
- Conditions: Price holds above the band; expiry and RBI policy near
- Data needed: Nifty intraday and daily
- Testable: yes
- Claim: Buyers usually appear in this band
- Clarity: high

Rule 24.2: **Nifty breakout above 26,000**

- Type: swing
- Market: Nifty
- Timeframe: Days
- Entry: Buy on a sustained move above 26,000
- Stop: number not given
- Exit: 26,373, then 26,500
- Conditions: How long it must sustain: number not given; hourly close (test suggestion)
- Data needed: Nifty intraday
- Testable: yes
- Claim: Opens the way to the all-time high
- Clarity: medium

Rule 24.3: **Bank Nifty breakout above 64,700**

- Type: swing
- Market: Bank Nifty
- Timeframe: Days
- Entry: Buy on a sustained move above 64,700
- Stop: Below 63,700-63,800 as given in the notes
- Exit: 65,100, then 65,500
- Conditions: Price crosses the 64,600-64,700 zone
- Data needed: Bank Nifty intraday
- Testable: yes
- Claim: Extends the uptrend
- Clarity: medium

Rule 24.4: **Follow a strategic preferential investor**

- Type: investing
- Market: Listed banks (example DCB Bank)
- Timeframe: Medium term
- Entry: Watch for accumulation after a large insurer or company takes a preferential issue
- Stop: number not given; break of support
- Exit: number not given
- Conditions: Example size Rs 250 crore
- Data needed: Preferential issue filings and price; later returns
- Testable: yes
- Claim: none in the notes
- Clarity: low

**C. Forecasts to track**

- Nifty 26,373 and 26,500 above 26,000; Bank Nifty 65,100 and 65,500 above 64,700: from 2 December 2026, end date not given.

**D. Comment**

The Bank Nifty stop is poor: about 1,000 points of risk for 400-800 points of gain. A stop just below 64,600 would be more logical (test suggestion).  
The preferential-issue idea can be studied across many past issues, using the issue price as support.

### Video 25: Laurus Labs, Bank of India shares: Top 2 stocks to buy on 11 Dec; check expected returns, stop loss, target price | LiveMint markets (article) | 11796951586429

Useful: YES

**A. Key points**

1. Laurus Labs: buy Rs 2,740, stop Rs 2,660, target Rs 2,900. Uptrend with higher highs and lows, above rising 20 and 50 DEMA, consolidating near its all-time high. Reward:risk 2.0.
2. Bank of India: buy Rs 178, stop Rs 173, target Rs 190. Close to a weekly breakout above the earlier swing high of 178.3 with a volume surge. Reward:risk 2.4.
3. Nifty range 25,500-25,900; wider range 25,300-26,100. Highest call OI 26,000 and 25,900; highest put OI 25,800 and 25,500.
4. Nifty pivot 25,750: above it 25,900-26,000; below it 25,550-25,450.
5. Bank Nifty pivot 64,000: above it 64,250-64,500; below it 63,500-63,250.

**B. Rules**

Rule 25.1: **Consolidation near all-time high above 20 and 50 DEMA (Laurus Labs)**

- Type: swing
- Market: Laurus Labs
- Timeframe: Daily
- Entry: Buy 2,740
- Stop: 2,660
- Exit: 2,900
- Conditions: Higher highs and higher lows; price above rising 20 and 50 DEMA; consolidation near the high
- Data needed: Daily OHLC
- Testable: yes
- Claim: Strong uptrend
- Clarity: high

Rule 25.2: **Weekly swing-high breakout (Bank of India)**

- Type: swing
- Market: Bank of India
- Timeframe: Weekly setup, daily entry
- Entry: Buy 178; a confirmed breakout needs a price above 178.3
- Stop: 173
- Exit: 190
- Conditions: Volume surge at the breakout
- Data needed: Daily and weekly OHLCV
- Testable: yes
- Claim: On the verge of a breakout
- Clarity: high

Rule 25.3: **Nifty 25,750 pivot trade**

- Type: intraday
- Market: Nifty
- Timeframe: 11 December 2026
- Entry: Long above 25,750 if it holds; short below 25,750 if it holds
- Stop: number not given; opposite side of 25,750 (test suggestion)
- Exit: Long: 25,900-26,000. Short: 25,550-25,450
- Conditions: Holding time: number not given
- Data needed: Nifty intraday
- Testable: yes
- Claim: Direction depends on 25,750
- Clarity: medium

Rule 25.4: **Bank Nifty 64,000 pivot trade**

- Type: intraday
- Market: Bank Nifty
- Timeframe: 11 December 2026
- Entry: Long above 64,000 if it holds; short below 64,000 if it holds
- Stop: number not given; opposite side of 64,000 (test suggestion)
- Exit: Long: 64,250-64,500. Short: 63,500-63,250
- Conditions: Holding time: number not given
- Data needed: Bank Nifty intraday
- Testable: yes
- Claim: Direction depends on 64,000
- Clarity: medium

Rule 25.5: **Expiry range from highest call and put OI**

- Type: options
- Market: Nifty options
- Timeframe: Until expiry
- Entry: Range view: highest call OI strikes (26,000, 25,900) as the top; highest put OI strikes (25,800, 25,500) as the bottom
- Stop: number not given
- Exit: Expiry or a break of 25,300-26,100
- Conditions: Recheck OI daily (test suggestion)
- Data needed: Strike-wise OI; Nifty
- Testable: yes
- Claim: Expected range 25,500-25,900
- Clarity: medium

**C. Forecasts to track**

- Laurus Labs Rs 2,900 and Bank of India Rs 190: from 11 December 2026, end date not given.
- Nifty within 25,300-26,100: immediate term from 11 December 2026.

**D. Comment**

The AI notes left out the Nifty and Bank Nifty pivot rules; I added them from the key points.  
Weakness: at Rs 178 Bank of India had not yet crossed 178.3, so this is a purchase before the breakout, not after it.

### Video 26: Reserve Bank of India (Call, Notice and Term Money Markets) Directions, 2026 | RBI notifications (article) | Id=13769

Useful: PARTLY

**A. Key points**

1. RBI's 2026 directions for the call, notice and term money markets apply immediately and replace the 2021 master direction.
2. Market hours: 9:00 am to 7:00 pm.
3. Borrowing limits: 100% of capital funds on a fortnightly average and 125% on any day for one group; 2.0% of the previous year's deposits for another; 225% of net owned fund for a third (participant names are cut off).
4. Term money can be ended only after 14 days. Trades outside NDS-CALL must be reported within 15 minutes.

**B. Rules**

No trading rule in the source.

**C. Forecasts to track**

None.

**D. Comment**

Regulation for banks and dealers, with no direct use for a retail trader.  
Possible indirect effect: easier borrowing rules can reduce sudden jumps in overnight rates.

### Video 27: Sensex, Nifty end in green as RBI rate hike lifts financials: 5 factors that drove D-Street | CNBC-TV18 market (article) | 20048408

Useful: YES

**A. Key points**

1. After the 50 bps RBI hike, banks and housing finance shares rose: Axis, Kotak, RBL, Bank of India, Bank of Baroda, LIC Housing Finance, PNB Housing Finance.
2. IT shares (Infosys, TCS, HCL Tech) rebounded 2-4% after an AI-led fall.
3. Cement (UltraTech, Shree Cement) fell about 3% on demand worries.
4. Tata Technologies and Tata Investment rose up to 8% after the RBI Governor's comments on listing.
5. Breadth was weak: advance-decline ratio 3:4.

**B. Rules**

Rule 27.1: **Buy banks and housing finance on a 50 bps hike**

- Type: swing
- Market: Banks, PSU banks, housing finance
- Timeframe: Policy day or next open
- Entry: Buy leaders on the hike day or at the next open
- Stop: Below the recent swing low
- Exit: number not given
- Conditions: 50 bps hike
- Data needed: Daily OHLC; RBI dates
- Testable: yes
- Claim: These shares rallied on the day
- Clarity: medium

Rule 27.2: **Cement breakdown short**

- Type: swing
- Market: UltraTech, Shree Cement
- Timeframe: Days to weeks
- Entry: Short when price breaks support after negative demand commentary
- Stop: Above the recent swing high
- Exit: Next support or signs of demand recovery; number not given
- Conditions: Volume pressure in cement
- Data needed: Daily OHLC; monthly cement output
- Testable: partly
- Claim: Fell about 3%
- Clarity: low

**C. Forecasts to track**

None.

**D. Comment**

Buying housing finance on a rate hike is unusual; normally higher rates hurt borrowers and these lenders' funding costs. Test it separately from banks.  
Conflict: Video 37 reports cement output up 15.4% in October, which does not support the weak-demand story.

### Video 28: Nifty Q3 earnings growth seen slowing to 15-17% after 17-quarter high in Q2 | BusinessLine markets (article) | 71754402

Useful: YES

**A. Key points**

1. Nifty 50 earnings growth: 18% in Q1 FY27, 27% in Q2 FY27 (a 17-quarter high). Q3 expected at 15-17%.
2. Reasons for slowing: inflation, input costs and a high base from the September 2025 GST cuts.
3. Retail inflation 6.09% in October against 5.54% in September, above the RBI's 6% limit.
4. At risk: auto, FMCG, cement, aviation, consumer discretionary. More resilient: banking, industrials, pharma.

**B. Rules**

Rule 28.1: **Avoid consumer-facing sectors when CPI is above 6%**

- Type: positional
- Market: FMCG, cement, auto, retail, aviation, consumer discretionary
- Timeframe: Months
- Entry: Underweight when retail inflation is above 6% and input costs are rising
- Stop: not applicable
- Exit: Return when CPI falls back below 6% (test suggestion)
- Conditions: Crude, freight, energy or wages rising
- Data needed: CPI; crude; sector indices
- Testable: yes
- Claim: Margins come under pressure
- Clarity: high

Rule 28.2: **Prefer banks, industrials and pharma when earnings slow**

- Type: positional
- Market: Banking, industrials, pharma
- Timeframe: Quarters
- Entry: Overweight when Nifty earnings growth slows to mid-teens (15-17% expected, from 27%)
- Stop: number not given
- Exit: When growth speeds up again (test suggestion)
- Conditions: Margin pressure in other sectors
- Data needed: Quarterly Nifty earnings; sector returns
- Testable: partly
- Claim: These sectors withstand the pressure better
- Clarity: medium

**C. Forecasts to track**

- Nifty Q3 FY27 earnings growth of 15-17%: results from January 2027.

**D. Comment**

The CPI > 6% switch is numeric and can be tested over many years. Use the CPI release date, not the month it describes.  
The list agrees with Video 41 on autos, but JP Morgan (Video 17) is overweight consumer discretionary. Track both.

### Video 29: Money Market Operations as on November 24, 2026 | RBI press releases (article) | prid=64036

Useful: NO - Money-market report for 24 Nov 2026 with every volume at zero (probably a market holiday); no rate or rule.

### Video 30: Gold, silver rates today, 12 December 2026: MCX gold falls 2%, silver tanks 5% this week - Where are prices headed? | LiveMint markets (article) | 11797051830263

Useful: YES

**A. Key points**

1. In the week to 12 December 2026 MCX gold fell 2% and silver 5%. Causes: US rate hikes, stronger dollar, higher Treasury yields.
2. Long-term support: central-bank buying (China buys monthly) and a silver deficit. About 70% of silver is a mining by-product.
3. Claim: gold tends to rally before the first rate cut of a cycle.
4. COMEX gold supports: $3,700 (broken), $3,550, $3,500. COMEX silver: $44.5 (broken), $41, $40.
5. MCX gold range Rs 1,22,000-1,42,500 per 10 g; fresh buying above Rs 1,42,500. MCX silver range Rs 1,46,000-1,90,000 per kg.

**B. Rules**

Rule 30.1: **MCX Gold breakout above Rs 1,42,500**

- Type: positional
- Market: MCX Gold
- Timeframe: Daily
- Entry: Buy on a daily close above Rs 1,42,500 per 10 g
- Stop: number not given
- Exit: number not given
- Conditions: Breakout from the Rs 1,22,000-1,42,500 range
- Data needed: MCX Gold daily OHLC
- Testable: yes
- Claim: Triggers fresh buying
- Clarity: medium

Rule 30.2: **Gold before the first rate cut of a cycle**

- Type: macro
- Market: Gold
- Timeframe: Months
- Entry: Buy gold after the last hike of a cycle and hold until the first cut (test suggestion)
- Stop: number not given
- Exit: At or after the first cut (test suggestion)
- Conditions: Hiking cycle finished
- Data needed: Fed rate history; monthly gold prices
- Testable: yes
- Claim: Gold tends to rally ahead of the first cut
- Clarity: medium

Rule 30.3: **Accumulate bullion while central banks buy**

- Type: investing
- Market: Gold, silver
- Timeframe: Long term
- Entry: Accumulate on dips. Dip size: number not given
- Stop: number not given
- Exit: number not given
- Conditions: High central-bank buying; silver in deficit
- Data needed: Central-bank purchases; silver supply balance
- Testable: partly
- Claim: Long-term support for prices
- Clarity: low

Rule 30.4: **No new bullion trades in Fed uncertainty**

- Type: macro
- Market: Gold, silver
- Timeframe: Around Fed meetings
- Entry: Do not open new positions before the Fed decision. Number of days: number not given
- Stop: not applicable
- Exit: not applicable
- Conditions: High volatility from hike uncertainty
- Data needed: Fed dates; gold volatility
- Testable: partly
- Claim: none in the notes
- Clarity: low

**C. Forecasts to track**

- MCX gold Rs 1,22,000-1,42,500 and MCX silver Rs 1,46,000-1,90,000: period not given, from 12 December 2026.

**D. Comment**

The 'before the first cut' idea is the most valuable one, but there are only a few cycles to test.  
The range is wide and Rs 1,42,500 is far above the recent price near Rs 1.25 lakh, so the breakout rule may not trigger for a long time.

### Video 31: Sanjay Parekh sees banks benefiting from RBI rate hike; expects 18% earnings growth | CNBC-TV18 market (article) | 20048227

Useful: PARTLY

**A. Key points**

1. Bank earnings are expected to grow about 18% in FY28, helped by better margins from higher rates and healthy credit demand.

**B. Rules**

Rule 31.1: **Bank earnings growth of 18% in FY28**

- Type: investing
- Market: Indian banks
- Timeframe: FY28
- Entry: No entry given. Hold banks while margins and credit growth improve
- Stop: number not given
- Exit: number not given
- Conditions: RBI hikes; healthy credit demand
- Data needed: Bank net interest margin; credit growth; earnings
- Testable: partly
- Claim: 18% earnings growth in FY28
- Clarity: low

**C. Forecasts to track**

- Bank sector earnings +18%: FY28.

**D. Comment**

A forecast, not a rule. Compare it with Video 7 (22% for private banks and 11% for PSU banks over FY26-28).  
A rate benefit today may fade by FY28, when deposits have also repriced.

### Video 32: Directions under Section 35 A read with Section 56 of the Banking Regulation Act, 1949 – Nirmal Urban Cooperative Bank Ltd., Nagpur | RBI press releases (article) | prid=64126

Useful: NO - Regulatory notice restricting one small co-operative bank (Nagpur) for six months; no market or trading content.

### Video 33: Money Market Operations as on November 23, 2026 | RBI press releases (article) | prid=64034

Useful: PARTLY

**A. Key points**

1. 23 Nov 2026, overnight segment: Rs 7,92,140.65 crore, 5.73%, range 4.25-6.10%.
2. Call money: Rs 13,306.12 crore, 5.74%, range 4.30-6.10%.
3. Triparty repo: Rs 5,68,390.35 crore, 5.73%, range 5.64-5.80%.
4. RBI 2-day variable rate repo, maturing 25 Nov: Rs 50,003 crore at 5.64%. A further operation is cut off.

**B. Rules**

No trading rule in the source.

**C. Forecasts to track**

None.

**D. Comment**

Macro data only. Overnight rates of 5.73% were above the then repo rate of 5.5%, so liquidity was tight even before the hike.  
That is a possible early signal of stress, but the source does not state a rule.

### Video 34: Jaipur leads jewellery searches with 78% growth, Delhi tops gold testing centre searches at 58%, says report | LiveMint markets (article) | 11795779411777

Useful: PARTLY

**A. Key points**

1. Justdial searches, Nov 2025-Oct 2026 against the year before: jewellery showrooms +53%, gold testing centres +36%, gold buyers +34%.
2. Jewellery by city: Jaipur 78%, Delhi 65%, Pune 53%, Mumbai 34%, Bengaluru 9%.
3. Testing centres: Delhi 58%, Hyderabad 49%, Mumbai 37%, Chennai 12%.
4. Gold buyers: Hyderabad 34%, Kolkata 31%, Chennai 17%, Mumbai 14%, Bengaluru 13%.
5. Prices on 27 November per 10 g: 24-karat Rs 1,24,960-1,26,550 (Rs 12,496-12,655 per gram); 22-karat Rs 1,14,560-1,16,000; 18-karat Rs 93,720-94,910, without making charges and 3% GST.

**B. Rules**

Rule 34.1: **Gold search trends as a demand signal**

- Type: other
- Market: Indian jewellery shares, gold
- Timeframe: Quarterly
- Entry: No entry given. Track growth in searches for jewellery, gold testing and gold buyers
- Stop: not applicable
- Exit: not applicable
- Conditions: Rising 'gold buyer' and 'testing' searches suggest people selling old gold
- Data needed: Justdial or Google Trends data; jeweller sales
- Testable: partly
- Claim: Shows demand and resale activity
- Clarity: low

**C. Forecasts to track**

None.

**D. Comment**

Interesting: searches for testing and buyers may measure selling of old gold, not demand.  
Doubtful figure: the national rise for gold buyers is 34%, yet the 'leading' city is also 34% and all others are lower. Both cannot easily be right.

### Video 35: Money Market Operations as on November 22, 2026 | RBI press releases (article) | prid=64023

Useful: NO - Money-market report for Sunday 22 Nov 2026; every volume is zero and there is no rule.

### Video 36: Japan's 10-year bond yield jumps as BOJ chief signals December rate hike | ET Markets (article) | 136279207

Useful: PARTLY

**A. Key points**

1. Japan's 10-year yield rose 5 bps to 2.69% after Governor Ueda signalled a possible December hike.
2. 30-year yield 3.890%; 40-year yield 4.12%.

**B. Rules**

Rule 36.1: **JGB yields as a global risk signal**

- Type: macro
- Market: JGBs, global bonds, equities
- Timeframe: Days to weeks
- Entry: No entry given. Turn cautious on long bonds and leveraged risk assets when the BOJ signals a hike and JGB yields jump. Size of jump: number not given (example 5 bps)
- Stop: number not given
- Exit: After the BOJ decision (test suggestion)
- Conditions: BOJ hike signal
- Data needed: JGB yields; USDJPY; Nifty and global bond yields
- Testable: partly
- Claim: Affects global bond sentiment
- Clarity: low

**C. Forecasts to track**

- BOJ hike in December 2026 (decision 18 December, from Video 10).

**D. Comment**

The possible link to India is the yen carry trade: test Nifty and FII flow after days when the JGB 10-year yield rises 5 bps or more.  
The notes give only an observation, with no level or action.

### Video 37: Monthly Economic Review: Consumption & demand resilient, private investment broadening gradually | CNBC-TV18 market (article) | 20043568

Useful: YES

**A. Key points**

1. Retail inflation 6.09% in October (+55 bps); food inflation about 9%; 52% of the CPI basket is still below 4%.
2. WPI fuel and power 32.8% (25.8% in September); crude and natural gas 71%.
3. IIP +6.7% in September. Core industries +10.9% in October: iron ore 26.4%, coal 23.1%, electricity 21.6%, cement 15.4%, steel 7.3%.
4. Merchandise exports a record $49.5 billion, +45%: petroleum +140.2%, electronics $6.6 billion (+62.7%), engineering $12.7 billion (+36%), gems and jewellery +40.1%.
5. Services exports $40.5 billion (+15.2%), surplus $19.8 billion, covering 49.6% of the merchandise deficit; total deficit $20.1 billion.
6. Forex reserves $705.3 billion on 13 Nov: 10 months of imports, 90.6% of external debt. Rupee +2% in FY27 to 23 Nov, 1.7% of it in November.
7. April-September: gross tax Rs 19.8 lakh crore (+6.1%), capital spending Rs 6.5 lakh crore (+12.7%), fiscal deficit Rs 7.1 lakh crore (+24.7%).
8. Unemployment 4.9%; white-collar hiring index 2,836 (+14%); MGNREGA demand +82.3%, a sign of rural stress.
9. Indian crude basket $119.9 in October against $65.1 a year earlier, below $100 by early November. Risk: Strait of Hormuz.
10. Policy support: critical minerals, electronics, energy storage, containers.

**B. Rules**

Rule 37.1: **Core industries above 10% and IIP above 6%**

- Type: positional
- Market: Industrial and capital goods shares
- Timeframe: Months
- Entry: Buy industrials when core industries growth > 10% and IIP growth > 6%
- Stop: number not given
- Exit: After two months in a row of falling growth
- Conditions: Use the release dates, not the data month
- Data needed: Core industries; IIP; capital goods index
- Testable: yes
- Claim: Broad industrial momentum
- Clarity: high

Rule 37.2: **Merchandise exports up 40% or more**

- Type: positional
- Market: Electronics, engineering, petroleum exporters
- Timeframe: Months
- Entry: Buy export sectors when monthly merchandise exports grow >= 40%
- Stop: number not given
- Exit: When export growth turns negative or slows
- Conditions: Check that growth is not only from higher oil prices (petroleum +140.2%)
- Data needed: Monthly export data by sector; sector prices
- Testable: yes
- Claim: Record exports
- Clarity: medium

Rule 37.3: **Reserves and rupee strength favour domestic cyclicals**

- Type: macro
- Market: Domestic cyclicals, banks
- Timeframe: Months
- Entry: Raise exposure when reserves exceed 10 months of imports, exceed 90% of external debt, and the rupee is rising
- Stop: number not given
- Exit: Reserves fall quickly or the rupee starts weakening. Threshold: number not given
- Conditions: All three conditions
- Data needed: RBI reserves; USDINR; imports; sector indices
- Testable: yes
- Claim: Signals macro stability
- Clarity: high

Rule 37.4: **Policy-backed themes**

- Type: investing
- Market: Critical minerals, electronics, energy storage, containers
- Timeframe: Multi-year
- Entry: Select companies in these themes while policy support and capital spending grow
- Stop: number not given
- Exit: Policy support withdrawn or growth fails
- Conditions: Government capital spending +12.7%
- Data needed: Budget data; company orders
- Testable: no
- Claim: none in the notes
- Clarity: low

**C. Forecasts to track**

None.

**D. Comment**

Good numeric conditions, but the thresholds were built by the AI from a single month of data, not by the source. Treat them as ideas.  
The data also show stress: rural job demand +82.3% and fiscal deficit +24.7%. Exports +45% came largely from oil prices.

### Video 38: Devyani Intl, DOMS Industries shares: Top 2 stocks to buy in near term; check target price, stop loss by Nagaraj Shetti | LiveMint markets (article) | 11795622752268

Useful: YES

**A. Key points**

1. Devyani International: buy Rs 124.60, stop Rs 119, target Rs 135, 2-3 weeks. Sharp breakout after 6-7 sessions of decline; higher bottom at Rs 119; rising volume; positive daily RSI. Reward:risk 1.9.
2. DOMS Industries: buy Rs 2,195, stop Rs 2,105, target Rs 2,375, 2-3 weeks. Uptrend, higher bottom, rising volume, positive daily RSI. Reward:risk 2.0.
3. Nifty support 25,400; resistance near 26,000.

**B. Rules**

Rule 38.1: **Breakout after a 6-7 session pullback (Devyani)**

- Type: swing
- Market: Devyani International; general stock setup
- Timeframe: 2-3 weeks
- Entry: Buy 124.60. General form: after 6-7 sessions of decline and a higher bottom, buy a close above the previous day's high with higher volume (test suggestion)
- Stop: 119 (the higher bottom)
- Exit: 135
- Conditions: Volume expansion; positive daily RSI (above 50 (test suggestion))
- Data needed: Daily OHLCV; RSI
- Testable: yes
- Claim: Sharp breakout after correction
- Clarity: high

Rule 38.2: **Uptrend higher-bottom buy (DOMS)**

- Type: swing
- Market: DOMS Industries
- Timeframe: 2-3 weeks
- Entry: Buy 2,195
- Stop: 2,105
- Exit: 2,375
- Conditions: Uptrend; higher bottom; volume expansion; positive daily RSI
- Data needed: Daily OHLCV; RSI
- Testable: yes
- Claim: Bullish chart pattern
- Clarity: high

**C. Forecasts to track**

- Devyani Rs 135 and DOMS Rs 2,375: within 2-3 weeks of the article (date not given).
- Nifty between 25,400 and 26,000: near term.

**D. Comment**

The Devyani setup is complete and easy to turn into a scan: count of down sessions, higher low, volume, RSI.  
It lacks a market filter; test it only when Nifty is above its 50-day average and compare.

### Video 39: Gold, silver price prediction: 25 bps or 50 bps — what US Fed rate hike means for rates movement |Experts share strategy | LiveMint markets (article) | 11796270052319

Useful: YES

**A. Key points**

1. MCX Gold February: selling near Rs 1,30,500. Do not chase; buy in parts on dips.
2. MCX Silver must go back above Rs 1,62,200 to reduce selling pressure. Hold less silver than gold because it is more volatile.
3. COMEX Gold: support $3,580-3,600, resistance $3,660-3,700. A sustained break below $3,500 could test $3,400-3,300.
4. COMEX Silver: support $42-42.50; a sustained move above $44 improves the outlook.

**B. Rules**

Rule 39.1: **COMEX Gold range buy**

- Type: swing
- Market: COMEX Gold
- Timeframe: Days
- Entry: Buy in $3,580-3,600
- Stop: Below $3,500
- Exit: $3,660-3,700
- Conditions: Price holds the support zone
- Data needed: COMEX Gold OHLC
- Testable: yes
- Claim: Support zone
- Clarity: high

Rule 39.2: **COMEX Gold breakdown below $3,500**

- Type: swing
- Market: COMEX Gold
- Timeframe: Days
- Entry: Short on a sustained break below $3,500; daily close (test suggestion)
- Stop: number not given; above $3,580 (test suggestion)
- Exit: $3,400, then $3,300
- Conditions: Sustained break
- Data needed: COMEX Gold OHLC
- Testable: yes
- Claim: Could test $3,400-3,300
- Clarity: medium

Rule 39.3: **COMEX Silver support buy**

- Type: swing
- Market: COMEX Silver
- Timeframe: Days
- Entry: Buy in $42-42.50
- Stop: Below $42
- Exit: $44; hold further above $44
- Conditions: Price holds support
- Data needed: COMEX Silver OHLC
- Testable: yes
- Claim: Above $44 the outlook strengthens
- Clarity: high

Rule 39.4: **MCX Silver recovery above Rs 1,62,200**

- Type: swing
- Market: MCX Silver
- Timeframe: Days
- Entry: Buy only above Rs 1,62,200
- Stop: number not given
- Exit: number not given
- Conditions: Smaller position than gold (size: number not given)
- Data needed: MCX Silver OHLC
- Testable: yes
- Claim: Selling pressure eases above this level
- Clarity: medium

Rule 39.5: **MCX Gold staggered buying below Rs 1,30,500**

- Type: positional
- Market: MCX Gold February
- Timeframe: Weeks
- Entry: Do not chase near Rs 1,30,500; buy in parts on dips. Dip size: number not given
- Stop: number not given
- Exit: number not given
- Conditions: Price below Rs 1,30,500
- Data needed: MCX Gold OHLC
- Testable: partly
- Claim: Sellers are active near Rs 1,30,500
- Clarity: low

**C. Forecasts to track**

- COMEX Gold $3,400-3,300 if $3,500 breaks. Time frame: around the Fed decision, no end date.

**D. Comment**

The gold range trade risks about $80-100 to gain about $60-120, so reward:risk is only about 1:1.  
By 12 December (Video 30) the silver level of $44.5 was listed as broken and $41 was the next support, so check whether the $42 stop was hit.

### Video 40: Public sector banks' business crosses ₹300 lakh crore for first time as H1 profit rises 16.9% | CNBC-TV18 market (article) | 20037058

Useful: YES

**A. Key points**

1. PSU banks' H1 FY27 profit rose 16.9% to Rs 1.10 lakh crore; fifth year of growth.
2. Total business Rs 301.6 lakh crore on 30 September 2026, +15.5%.
3. Advances +18.8% to Rs 136.4 lakh crore; deposits +13.1%, quoted as Rs 275 lakh crore (this looks wrong, see comment).
4. Credit growth: MSME 20.4%, agriculture 19.5%, retail 17%.
5. Gross NPA 1.69%, net NPA 0.33%, provision coverage above 90% at all PSU banks.
6. CRAR 16.89% (+93 bps); risk-weighted asset density 47.9% (-94 bps). Cost-to-income 47.38% (-191 bps); cost per asset 1.60% (-14 bps).

**B. Rules**

Rule 40.1: **PSU bank quality screen**

- Type: investing
- Market: PSU banks
- Timeframe: Quarterly review
- Entry: Buy PSU banks with advances growth above deposit growth, gross NPA below 1.7% and provision coverage above 90%
- Stop: number not given
- Exit: Gross NPA rises for two quarters (test suggestion)
- Conditions: Example: advances +18.8%, deposits +13.1%, gross NPA 1.69%
- Data needed: Quarterly bank results
- Testable: yes
- Claim: H1 profit +16.9%
- Clarity: high

**C. Forecasts to track**

None.

**D. Comment**

Error in the data: total business should equal advances plus deposits. 301.6 - 136.4 = 165.2, so deposits of Rs 275 lakh crore cannot be right.  
Logic problem: loans growing faster than deposits is good for margins only for a while; it later raises funding cost and risk. I would test it with and without that condition.

### Video 41: RBI Policy Impact: Nifty Bank jumps 1,050 points after 50 bps rate hike; auto, realty stocks fall | CNBC-TV18 market (article) | 20048081

Useful: YES

**A. Key points**

1. RBI raised repo by 50 bps to 6%; MSF 6.25%, SDF 5.75%. Stance stays 'calibrated tightening'.
2. Nifty Bank rose 1,050 points; Axis and Kotak up to 4%.
3. Nifty IT led, +2.34% to 33,051.10, followed by private banks.
4. Nifty Realty -1.68% to 937.85 (DLF, Lodha, Godrej Properties). Autos also fell (Eicher, Hyundai, Ashok Leyland), with consumer durables, metal and cement weak.
5. Brent $92.18, -0.8%.

**B. Rules**

Rule 41.1: **Short realty and auto on a 50 bps hike**

- Type: swing
- Market: Nifty Realty, auto shares
- Timeframe: Policy day or next open
- Entry: Short or exit on the day of a hike of 50 bps or more, or at the next open
- Stop: Recent swing high, or 1-2%
- Exit: Support or trend reversal; number not given
- Conditions: Hike of 50 bps or more
- Data needed: RBI dates; Realty and Auto indices
- Testable: yes
- Claim: Realty fell 1.68%
- Clarity: medium

Rule 41.2: **Buy Bank Nifty on a 50 bps hike**

- Type: swing
- Market: Bank Nifty, Axis Bank, Kotak Bank
- Timeframe: Policy day onward
- Entry: Buy after the announcement
- Stop: Policy-day low
- Exit: Gain of about 1,000 points, or resistance
- Conditions: 50 bps hike
- Data needed: RBI dates; Bank Nifty intraday
- Testable: yes
- Claim: Bank Nifty rose 1,050 points
- Clarity: medium

**C. Forecasts to track**

None.

**D. Comment**

The pair 'long Bank Nifty, short Realty' removes market direction and is a cleaner test than either leg alone.  
Weakness: the 1,050-point move happened on the day itself, so a next-day entry may be late. There are few 50 bps hikes; include 25 bps surprises as well.

### Video 42: RBI to conduct Second 3-day Variable Rate Repo (VRR) auction under LAF on November 20, 2026 | RBI press releases (article) | prid=64008

Useful: PARTLY

**A. Key points**

1. RBI held a second variable rate repo auction on Friday 20 November 2026: Rs 25,000 crore, 3 days, 12:45-1:15 pm, reversal Monday 23 November.

**B. Rules**

No trading rule in the source.

**C. Forecasts to track**

None.

**D. Comment**

Two auctions on one day show a clear need for cash in the banking system.  
This can be followed as a sign of tight liquidity, but the source gives no rule.

### Video 43: Opening Range Breakout "Stocks In Play" | Day Trading Strategy | Quantified Strategies | fobD-iiaFbI

Useful: YES

**A. Key points**

1. Stock filter: price above $5, 14-day average volume above 1 million shares, 14-day ATR above $0.50, high relative volume in the first 5 minutes.
2. Entry: break of the first 5-minute range, in the direction of the first candle.
3. Stop: 10% of the 14-day ATR from the entry. Risk per trade: at most 1% of capital.
4. The relative-volume threshold and the profit exit are missing from the notes.

**B. Rules**

Rule 43.1: **5-minute opening range breakout, 'stocks in play'**

- Type: intraday
- Market: US shares; adaptable to liquid NSE F&O shares
- Timeframe: First 5-minute candle, then same day
- Entry: Bullish first candle: buy above its high. Bearish first candle: short below its low (short side is my correction)
- Stop: 10% of the 14-day ATR from entry
- Exit: number not given; exit at the market close (test suggestion)
- Conditions: Price > $5; 14-day average volume > 1 million; 14-day ATR > $0.50; high relative volume (threshold: number not given). Position size = 1% of capital / stop distance
- Data needed: 5-minute OHLCV; 14-day ATR; 14-day volume
- Testable: yes
- Claim: none in the notes
- Clarity: high

**C. Forecasts to track**

None.

**D. Comment**

Corrected: the notes pair a bullish candle with a break of either the high or the low, which is contradictory.  
Weakness: a stop of 10% of ATR is very tight; slippage and Indian taxes can remove the profit. The dollar limits must be converted for NSE shares.

### Video 44: I Backtested a Strategy on 5 Years of Nifty Data: One Small Change Made It Work | @TradeHull | TradeHull | jppmjKx9GOc

Useful: YES

**A. Key points**

1. Nifty range breakout on 30-minute candles with a 40% range buffer.
2. Entry when a 30-minute candle closes above the range high; stop at the range low; target 3:1.
3. Also exit when a 30-minute candle closes below the range low.
4. Claim (title): one small change made it work on 5 years of Nifty data. The results are not in the notes.

**B. Rules**

Rule 44.1: **Nifty 30-minute range breakout with a 40% buffer**

- Type: intraday
- Market: Nifty
- Timeframe: 30 minutes
- Entry: Buy when a 30-minute candle closes above the range high. Buffer: probably range high + 40% of the range size (exact use not explained)
- Stop: Range low
- Exit: 3 times the risk; or a 30-minute close below the range low
- Conditions: Range period: number not given; first 30-minute candle (test suggestion)
- Data needed: Nifty 30-minute OHLC, 5 years
- Testable: yes
- Claim: The change made the strategy work over 5 years of data
- Clarity: medium

**C. Forecasts to track**

None.

**D. Comment**

The buffer is the new part: it filters false breakouts but makes the stop larger (1.4 times the range), so a 3:1 target becomes very far for one day.  
Problem: a stop at the range low always triggers before a close below it, so the second exit is useless. Test buffers from 0% to 60% to see whether 40% is special or curve-fitted.

### Video 45: What @Quantpedia Found in 1,000+ Quant Trading Research | StrategyQuant | nkajxO7jYLg

Useful: NO - General talk about diversification, trend following and ETFs; no rule. One remark, that 50% of results are in-sample, has no detail.

## Cross-checks between videos

1. Banks and the RBI hike: Video 7 (weak before), Videos 20, 27 and 41 (strong after). Test it as one event, not as four separate rules.
2. Gold levels: Videos 9, 30 and 39 give different resistance levels for MCX gold (Rs 1,30,000, Rs 1,42,500 and Rs 1,30,500). They use different dates and possibly different contract months.
3. US payroll forecast: 90,000 in Video 11 and 86,000 in Video 22. The actual figure, -6,000, is the same.
4. Consumer discretionary: JP Morgan is overweight (Video 17), but Video 28 lists it as vulnerable.
5. The repo rate increase of 50 bps to 6% is confirmed here by Videos 12, 20 and 41. It supports the inference in the RBI table of Packet_2026-12-12_04.

## Top 10 most promising rules

Ranked by how clear and testable they are, not by proven profit.

1. **5-minute opening range breakout, 'stocks in play'** (Video 43): Filters, entry, stop and risk size are numeric; only the exit and volume threshold must be added.
2. **Nifty 30-minute range breakout with a 40% buffer** (Video 44): Directly on Nifty, and the buffer is one parameter that can be tested cleanly.
3. **Buy Bank Nifty / short Realty on a 50 bps RBI hike** (Video 41): Two opposite legs on one event; fixed dates make it easy to study.
4. **RSI below 20 mean reversion** (Video 5): Entry and exit are exact; quick to test on Nifty and many shares.
5. **RRG leading-quadrant sector rotation** (Video 14): A systematic weekly sector method that can be coded from prices alone.
6. **Breakout after a 6-7 session pullback** (Video 38): Complete trade with entry, stop, target and holding time; convertible to a scan.
7. **Avoid consumer-facing sectors when CPI is above 6%** (Video 28): One clear switch with long data history.
8. **Caution when Nifty PE is above 20 after a double-digit month** (Video 20): Joins valuation and momentum in a numeric risk rule.
9. **Expiry settlement uses the 3:00-3:30 pm VWAP** (Video 6): An official rule, useful at once for expiry-day option decisions.
10. **Avoid long bonds when Brent is $90+ and CPI above 6%** (Video 12): Three measurable conditions for debt fund duration.

## CSV

```csv
packet,video_id,title,rule,type,market,timeframe,entry,stop,exit,conditions,data_needed,testable,claim,clarity
Packet_2026-12-12_05,1iefofmWC_E,Tier 2,Prop-firm evaluation as a capped-risk bet,futures,"NQ (Nasdaq 100) futures, funded accounts",Intraday,Any NQ day-trade method; the actual entry signal: number not given,number not given; always stay inside the firm's daily loss limit,Same-day exit,"Cost $139; 5 winning days of $150-200, or 3 trading days with a 40% consistency rule; payout limit 50% or 100%; split 90/10",NQ intraday data 2016-2026; firm rules; pass rate; payout rate,partly,Consistent over several years and market conditions,low
Packet_2026-12-12_05,KEnypJh7uG8,Nothing Good Happens Below the 200-Day Moving Average | Systematic Investor 341,200-day moving average regime filter,positional,Equity indices (market not specified),Daily,Hold or allow longs only when the close is above the 200-day moving average (test suggestion),number not given,Move to cash or reduce when the close is below the 200-day moving average (test suggestion),None stated,Daily close; 200 DMA; realised volatility,yes,More selling and higher volatility below the 200-day average,medium
Packet_2026-12-12_05,LsLv-m1AAK4,Magical RSI Trading Strategy (Backtest & Rules),RSI below 20 mean reversion,swing,Not specified,Daily (implied by 'today's close'),Buy when RSI < 20,none; number not given,"Sell when RSI > 60 or today's close > yesterday's high, whichever comes first",RSI period: number not given,Daily OHLC,yes,none in the notes,medium
Packet_2026-12-12_05,11796640127319,"CAS impact: Sensex, Nifty jump over 0.8% on 1st day of revised closing auction rules: Can markets turn positive in 2026?",Expiry settlement uses the 3:00-3:30 pm VWAP,options,"Index and stock derivatives, NSE and BSE",Expiry day 3:00-3:30 pm,No entry. Use a running VWAP of the underlying from 3:00 pm to estimate the settlement price,not applicable,Settlement at the 3:00-3:30 pm VWAP,Expiry days Tuesday and Thursday,1-minute underlying data with volume; settlement prices,yes,Official rule effective 7 December 2026,high
Packet_2026-12-12_05,11796640127319,"CAS impact: Sensex, Nifty jump over 0.8% on 1st day of revised closing auction rules: Can markets turn positive in 2026?",New closing auction timetable,other,NSE and BSE cash market,3:15-4:00 pm,Closing orders: market or limit 3:31-3:36 pm; limit only afterwards,not applicable,not applicable,Auction price limited to +/-3% of the 3:15-3:30 pm VWAP; random close in the last two minutes,Closing auction data from 7 December 2026,yes,Official rule,high
Packet_2026-12-12_05,126120300475_1,"Smaller banks under pressure ahead of RBI Policy; CUB, DCB, slide up to 6%",Short small banks before an RBI hike,swing,"Small and mid-sized private banks, PSU banks",1-3 days before the RBI decision (test suggestion),Short or underweight when these shares weaken before the policy,Above the recent swing high,On the policy announcement or at support,Rate-hike expectation; inflation pressure,Daily OHLC of bank shares; RBI policy dates,yes,Shares slid up to 6% before the policy,medium
Packet_2026-12-12_05,126120300475_1,"Smaller banks under pressure ahead of RBI Policy; CUB, DCB, slide up to 6%",Prefer private banks over PSU banks,investing,Indian banks,FY26-28,Overweight private banks against PSU banks,number not given,number not given,Earnings growth 22% against 11% a year; credit growth 16.5-19.5%,Bank earnings; index returns,yes,Private banks will outperform PSU banks,medium
Packet_2026-12-12_05,11796397375310,"MCX gold recovers ₹3,300 from day's low, silver pares losses; what changed after US jobs data ahead of US Fed meet?",Buy MCX Gold after a weak US payroll number,intraday,MCX Gold futures,US jobs release to session close,"After payrolls miss the forecast and the dollar index falls, buy when gold breaks the high of the first candle after the release (test suggestion)",Below the day's low,Day's high or session close,Both conditions: payroll miss and falling dollar index (104.8 in the example). Size of miss: number not given,Payroll actual and forecast; DXY and MCX Gold intraday,yes,"Gold rebounded Rs 3,331 from the low",medium
Packet_2026-12-12_05,11796179908032,MCX Gold rates crash from ₹1.8 lakh in Jan to ₹1.25 lakh/10 gms. Can it fall below ₹1 lakh? What 50 yrs of history say?,International gold breakdown short,positional,International gold (USD per ounce),Daily,"Daily close below $3,420","Above $3,500","$3,000","Decisive break of the $3,420-3,500 support zone. Cancel the bearish view above $3,800",Daily gold OHLC,yes,"A fall to $3,000 is possible",high
Packet_2026-12-12_05,11796179908032,MCX Gold rates crash from ₹1.8 lakh in Jan to ₹1.25 lakh/10 gms. Can it fall below ₹1 lakh? What 50 yrs of history say?,MCX Gold breakdown short,positional,MCX Gold,Daily,"Daily close below Rs 1,17,500 per 10 g","Above Rs 1,20,000","Rs 1,10,000, then Rs 1,00,000","Decisive break of the Rs 1,17,500-1,20,000 zone",MCX Gold daily OHLC,yes,A fall to Rs 1 lakh is possible,high
Packet_2026-12-12_05,11796179908032,MCX Gold rates crash from ₹1.8 lakh in Jan to ₹1.25 lakh/10 gms. Can it fall below ₹1 lakh? What 50 yrs of history say?,MCX Gold breakout long,positional,MCX Gold,Daily,"Sustained daily close above Rs 1,30,000","Below Rs 1,27,000",Next resistance or trailing stop; number not given,"Both resistance levels (Rs 1,27,000 and Rs 1,30,000) crossed",MCX Gold daily OHLC,yes,Near-term sentiment improves,medium
Packet_2026-12-12_05,20042574,"Tokyo's core CPI hits 2.9%, strengthening case for BOJ rate hike in December",Position for a BOJ hike after high Tokyo CPI,macro,"Japanese government bonds, yen",CPI release to BOJ decision,When Tokyo core CPI is about 2.9% and core-core is rising: short JGB futures and/or long yen,number not given,On the BOJ decision date (18 December),Core-core at 2.5%; BOJ decision in the following weeks,Tokyo CPI; JGB futures; USDJPY; BOJ dates,partly,Strengthens the case for a December hike,medium
Packet_2026-12-12_05,11796647974290,Gold slips from 2-week high as dollar strengthens ahead of US Fed meet: Should investors book profits or stay invested?,Negative payrolls reduce expected hikes,macro,"Fed rate futures, gold, dollar",Days after the release,"No entry stated. When payrolls are negative against a positive forecast, expect one fewer 25 bps hike to be priced for the next year",not applicable,not applicable,"Example: -6,000 against +90,000; pricing moved from 3 to 2 hikes",Payrolls against forecast; Fed funds futures,yes,2027 pricing fell from three hikes to two,medium
Packet_2026-12-12_05,11796647974290,Gold slips from 2-week high as dollar strengthens ahead of US Fed meet: Should investors book profits or stay invested?,Technology sell-off as a warning for gold and silver,macro,"Gold, silver",1-5 days (test suggestion),No new longs; consider booking profit in gold and silver during a sharp technology sell-off. Size of sell-off: number not given,number not given,number not given,Risk sentiment worsening; metals already in profit,Nasdaq or Nvidia daily; gold and silver daily,yes,Investors sell profitable positions to raise cash,medium
Packet_2026-12-12_05,136581489,India bonds bolted in place as Fed decision looms,Avoid long bonds when oil and inflation are high,investing,Indian government bonds and long-duration debt funds,Months,Hold short-duration bonds instead of long-duration when all conditions are true,number not given,Return to long duration when the hiking cycle peaks and cuts are expected,Brent at or above $90; CPI above 6%; RBI or Fed raising rates,Brent; CPI; repo rate; 10-year yield; short and long bond indices,yes,"Oil, inflation and tightening press on bonds and the rupee",high
Packet_2026-12-12_05,20051807,"Fed raises interest rates by 25 bps, signals two more hikes in 2027",Short US indices on a hawkish Fed hike,macro,"S&P 500, Nasdaq",Same day to a few days,Short after a rate hike whose dot plot shows further hikes,Above the swing high before the announcement,Cover after the index has fallen 0.5-1% from its pre-announcement level,Hike and hawkish projections together,Index intraday data on Fed days; dot plots,yes,Indices fell 0.4-0.5%,medium
Packet_2026-12-12_05,136050218,"Nifty eyes 26,200 as rally strengthens; 6 sectors signal outperformance",RRG leading-quadrant sector rotation,positional,Nifty sector indices against Nifty 500,Weekly,Buy sectors in the leading quadrant (relative strength and its momentum both above 100 (test suggestion)),number not given,Exit when the sector moves to the weakening or lagging quadrant,Weekly rebalancing (test suggestion),Weekly sector index and Nifty 500 prices,yes,Leading sectors are expected to outperform,medium
Packet_2026-12-12_05,136050218,"Nifty eyes 26,200 as rally strengthens; 6 sectors signal outperformance","No chasing near 25,950-26,200",swing,Nifty,Weekly,"No fresh long near resistance; buy nearer 25,500 or 25,350 (test suggestion)",number not given,"Book profit in 25,950-26,200",Weekly RSI 65.74; VIX 16.11 and rising with price,Nifty and India VIX data,yes,The zone is resistance,medium
Packet_2026-12-12_05,20051996,"Motilal Oswal sees 20% upside in this automaker on market share gains, margin recovery",Maruti margin and market-share recovery,investing,Maruti Suzuki,12 months or more,"Buy near Rs 13,500-13,650",number not given,"Rs 16,200",Market share holds near 40.6%; EBITDA margin rises from 8.9% to 10.5% in FY28. Exit if quarterly margin does not improve (test suggestion),"Quarterly margin, volumes, market share; price",partly,20% upside,medium
Packet_2026-12-12_05,20042274,JP Morgan sees Indian stocks rise further in 2027 after 'great comeback' of 2026,Nifty 2027 scenario range,investing,Nifty 50,To end-2027,"Hold or buy Nifty for the base case of 29,000","22,000 (bear case)","29,000 base; reduce near 31,000",Earnings growth about 14% in 2027,Nifty; MSCI India earnings,partly,About 12% upside in the base case,medium
Packet_2026-12-12_05,20042274,JP Morgan sees Indian stocks rise further in 2027 after 'great comeback' of 2026,Domestic cyclicals over IT and metals,investing,Nifty sector indices,2027,"Overweight financials, industrials, healthcare, consumer discretionary; underweight IT, metals and mining",number not given,Review at year end; number not given,Oil falling and rupee firm,Sector indices; Brent; USDINR,yes,Domestic cyclicals will beat exporters,medium
Packet_2026-12-12_05,136671799,"Gold rebounds as dollar, Treasury yields retreat; on track for weekly loss",Gold dip when dollar and yields both fall,swing,Gold,Daily,"Buy after gold makes a one-week low and then closes up, while the dollar index falls and the US 10-year yield makes a two-week low",number not given; below the one-week low (test suggestion),number not given; 5 trading days (test suggestion),Best after the Fed meeting has passed,"Gold, DXY and US 10-year yield, daily",yes,Bargain hunters enter after the Fed outlook is priced in,medium
Packet_2026-12-12_05,20045924,"Sensex Today | Stock Market LIVE Updates: Nifty may slump to 25,700 at open; auto stocks in focus",Tata Steel support buy,swing,Tata Steel,Daily,Buy in Rs 150-155,number not given; daily close below Rs 150 (test suggestion),number not given,Price dips into the zone,Daily OHLC,partly,Buy on dips,medium
Packet_2026-12-12_05,20045924,"Sensex Today | Stock Market LIVE Updates: Nifty may slump to 25,700 at open; auto stocks in focus",Aditya Birla Capital broker initiation,investing,Aditya Birla Capital,12 months (test suggestion),Buy at market price after the Nomura initiation. Price: number not given,number not given,Rs 520,New Buy coverage,Daily OHLC; initiation date,partly,Target Rs 520,medium
Packet_2026-12-12_05,20045924,"Sensex Today | Stock Market LIVE Updates: Nifty may slump to 25,700 at open; auto stocks in focus",IndiGo: sell rallies after downgrade,investing,IndiGo,Months,Existing holders sell on rallies. Level: number not given,not applicable,"Broker target Rs 5,000 (expected fall, not a profit target for holders)",Sell rating from Elara,Daily OHLC,partly,"Target Rs 5,000",medium
Packet_2026-12-12_05,20045924,"Sensex Today | Stock Market LIVE Updates: Nifty may slump to 25,700 at open; auto stocks in focus",Chemicals: CDMO and import substitution over commodity,investing,Indian specialty chemicals,Multi-year,"Prefer companies with CDMO, import-substitution or battery-material business (Jubilant Ingrevia, Godrej Agrovet, SH Kelkar)",number not given,number not given,Share of sales from these lines: number not given,Segment revenue; margins,no,Structural growth,low
Packet_2026-12-12_05,11796387873960,"Pulse of the Street: Stocks shrug off RBI’s sharp 50-bps hike, post weekly gains",Buy banks after a larger-than-expected RBI hike,swing,"Bank Nifty, bank shares","Policy day, then days to weeks",Buy bank shares after a surprise or 50 bps hike,Below the policy-day low (from Video 41),"number not given; test 1, 5, 20 and 60 days (test suggestion)",Loans linked to the repo rate reprice faster than deposits,RBI decisions against forecasts; Bank Nifty,yes,Margins widen; Bankex +1.5% in the week,medium
Packet_2026-12-12_05,11796387873960,"Pulse of the Street: Stocks shrug off RBI’s sharp 50-bps hike, post weekly gains",Avoid rate-sensitive sectors in a hiking cycle,positional,"Auto, consumer durables, real estate",Months,Underweight or avoid while the RBI is raising rates sharply,not applicable,Return when the cycle peaks and cuts begin,Aggressive tightening (50 bps step in the example),Repo rate history; sector indices against Nifty,yes,Autos fell 0.83% in the week,medium
Packet_2026-12-12_05,11796387873960,"Pulse of the Street: Stocks shrug off RBI’s sharp 50-bps hike, post weekly gains",Caution when Nifty PE is above 20 after a big month,positional,Nifty 50,1-3 months (test suggestion),No fresh lump-sum buying; book part profit when forward PE > 20 and the past month's rise is 10% or more (example about 13%),not applicable,Return to normal buying when either condition ends (test suggestion),Both conditions together,Forward PE history; monthly Nifty returns,yes,Limited room for further sharp gains,high
Packet_2026-12-12_05,11796196968767,"Black Box shares: AI stock rallies 70% in 2026; what's driving the surge | Target, other key levels you may like to know",Black Box cup-and-handle breakout,swing,Black Box,Daily,Buy on a daily close above Rs 970 (top of the Rs 950-970 zone) with strong volume; 1.5 times the 20-day average (test suggestion),number not given; below the handle low (test suggestion),number not given,Price above the 200-day EMA; RSI and ADX rising,Daily OHLCV; RSI; ADX; 200 EMA,yes,Breakout above a repeatedly tested resistance,medium
Packet_2026-12-12_05,20048675,"US stock market today: S&P 500 falls 1%, Nasdaq slides 2% as AI stock sell-off deepens",Buyback arbitrage: NIIT Learning Systems,other,NIIT Learning Systems; general buybacks,Announcement to tender,Buy below Rs 220 if the discount is large enough. Minimum discount: number not given,number not given,Tender at Rs 220; sell the unaccepted shares in the market,Up to 82.5 lakh shares; buy before the record date; check the expected acceptance ratio and tax,"Buyback price, size, record date, acceptance ratio, market price",yes,Premium in the buyback price,medium
Packet_2026-12-12_05,20048675,"US stock market today: S&P 500 falls 1%, Nasdaq slides 2% as AI stock sell-off deepens",Short technology after negative payrolls,swing,"Nasdaq, AI shares",Jobs release to Fed decision,Short or reduce technology when payrolls are negative against a positive forecast,number not given,Before the Fed rate decision,Fed hike still expected,Payrolls; Nasdaq daily; Fed dates,yes,Technology fell after the report,low
Packet_2026-12-12_05,20045754,"Nifty Outlook for December 2: Index faces resistance at higher levels ahead of expiry, RBI policy",Nifty support-band buy,swing,Nifty,1-3 days,"Buy a dip into 25,550-25,700","Below 25,500","26,000-26,100",Price holds above the band; expiry and RBI policy near,Nifty intraday and daily,yes,Buyers usually appear in this band,high
Packet_2026-12-12_05,20045754,"Nifty Outlook for December 2: Index faces resistance at higher levels ahead of expiry, RBI policy","Nifty breakout above 26,000",swing,Nifty,Days,"Buy on a sustained move above 26,000",number not given,"26,373, then 26,500",How long it must sustain: number not given; hourly close (test suggestion),Nifty intraday,yes,Opens the way to the all-time high,medium
Packet_2026-12-12_05,20045754,"Nifty Outlook for December 2: Index faces resistance at higher levels ahead of expiry, RBI policy","Bank Nifty breakout above 64,700",swing,Bank Nifty,Days,"Buy on a sustained move above 64,700","Below 63,700-63,800 as given in the notes","65,100, then 65,500","Price crosses the 64,600-64,700 zone",Bank Nifty intraday,yes,Extends the uptrend,medium
Packet_2026-12-12_05,20045754,"Nifty Outlook for December 2: Index faces resistance at higher levels ahead of expiry, RBI policy",Follow a strategic preferential investor,investing,Listed banks (example DCB Bank),Medium term,Watch for accumulation after a large insurer or company takes a preferential issue,number not given; break of support,number not given,Example size Rs 250 crore,Preferential issue filings and price; later returns,yes,none in the notes,low
Packet_2026-12-12_05,11796951586429,"Laurus Labs, Bank of India shares: Top 2 stocks to buy on 11 Dec; check expected returns, stop loss, target price",Consolidation near all-time high above 20 and 50 DEMA (Laurus Labs),swing,Laurus Labs,Daily,"Buy 2,740","2,660","2,900",Higher highs and higher lows; price above rising 20 and 50 DEMA; consolidation near the high,Daily OHLC,yes,Strong uptrend,high
Packet_2026-12-12_05,11796951586429,"Laurus Labs, Bank of India shares: Top 2 stocks to buy on 11 Dec; check expected returns, stop loss, target price",Weekly swing-high breakout (Bank of India),swing,Bank of India,"Weekly setup, daily entry",Buy 178; a confirmed breakout needs a price above 178.3,173,190,Volume surge at the breakout,Daily and weekly OHLCV,yes,On the verge of a breakout,high
Packet_2026-12-12_05,11796951586429,"Laurus Labs, Bank of India shares: Top 2 stocks to buy on 11 Dec; check expected returns, stop loss, target price","Nifty 25,750 pivot trade",intraday,Nifty,11 December 2026,"Long above 25,750 if it holds; short below 25,750 if it holds","number not given; opposite side of 25,750 (test suggestion)","Long: 25,900-26,000. Short: 25,550-25,450",Holding time: number not given,Nifty intraday,yes,"Direction depends on 25,750",medium
Packet_2026-12-12_05,11796951586429,"Laurus Labs, Bank of India shares: Top 2 stocks to buy on 11 Dec; check expected returns, stop loss, target price","Bank Nifty 64,000 pivot trade",intraday,Bank Nifty,11 December 2026,"Long above 64,000 if it holds; short below 64,000 if it holds","number not given; opposite side of 64,000 (test suggestion)","Long: 64,250-64,500. Short: 63,500-63,250",Holding time: number not given,Bank Nifty intraday,yes,"Direction depends on 64,000",medium
Packet_2026-12-12_05,11796951586429,"Laurus Labs, Bank of India shares: Top 2 stocks to buy on 11 Dec; check expected returns, stop loss, target price",Expiry range from highest call and put OI,options,Nifty options,Until expiry,"Range view: highest call OI strikes (26,000, 25,900) as the top; highest put OI strikes (25,800, 25,500) as the bottom",number not given,"Expiry or a break of 25,300-26,100",Recheck OI daily (test suggestion),Strike-wise OI; Nifty,yes,"Expected range 25,500-25,900",medium
Packet_2026-12-12_05,20048408,"Sensex, Nifty end in green as RBI rate hike lifts financials: 5 factors that drove D-Street",Buy banks and housing finance on a 50 bps hike,swing,"Banks, PSU banks, housing finance",Policy day or next open,Buy leaders on the hike day or at the next open,Below the recent swing low,number not given,50 bps hike,Daily OHLC; RBI dates,yes,These shares rallied on the day,medium
Packet_2026-12-12_05,20048408,"Sensex, Nifty end in green as RBI rate hike lifts financials: 5 factors that drove D-Street",Cement breakdown short,swing,"UltraTech, Shree Cement",Days to weeks,Short when price breaks support after negative demand commentary,Above the recent swing high,Next support or signs of demand recovery; number not given,Volume pressure in cement,Daily OHLC; monthly cement output,partly,Fell about 3%,low
Packet_2026-12-12_05,71754402,Nifty Q3 earnings growth seen slowing to 15-17% after 17-quarter high in Q2,Avoid consumer-facing sectors when CPI is above 6%,positional,"FMCG, cement, auto, retail, aviation, consumer discretionary",Months,Underweight when retail inflation is above 6% and input costs are rising,not applicable,Return when CPI falls back below 6% (test suggestion),"Crude, freight, energy or wages rising",CPI; crude; sector indices,yes,Margins come under pressure,high
Packet_2026-12-12_05,71754402,Nifty Q3 earnings growth seen slowing to 15-17% after 17-quarter high in Q2,"Prefer banks, industrials and pharma when earnings slow",positional,"Banking, industrials, pharma",Quarters,"Overweight when Nifty earnings growth slows to mid-teens (15-17% expected, from 27%)",number not given,When growth speeds up again (test suggestion),Margin pressure in other sectors,Quarterly Nifty earnings; sector returns,partly,These sectors withstand the pressure better,medium
Packet_2026-12-12_05,11797051830263,"Gold, silver rates today, 12 December 2026: MCX gold falls 2%, silver tanks 5% this week - Where are prices headed?","MCX Gold breakout above Rs 1,42,500",positional,MCX Gold,Daily,"Buy on a daily close above Rs 1,42,500 per 10 g",number not given,number not given,"Breakout from the Rs 1,22,000-1,42,500 range",MCX Gold daily OHLC,yes,Triggers fresh buying,medium
Packet_2026-12-12_05,11797051830263,"Gold, silver rates today, 12 December 2026: MCX gold falls 2%, silver tanks 5% this week - Where are prices headed?",Gold before the first rate cut of a cycle,macro,Gold,Months,Buy gold after the last hike of a cycle and hold until the first cut (test suggestion),number not given,At or after the first cut (test suggestion),Hiking cycle finished,Fed rate history; monthly gold prices,yes,Gold tends to rally ahead of the first cut,medium
Packet_2026-12-12_05,11797051830263,"Gold, silver rates today, 12 December 2026: MCX gold falls 2%, silver tanks 5% this week - Where are prices headed?",Accumulate bullion while central banks buy,investing,"Gold, silver",Long term,Accumulate on dips. Dip size: number not given,number not given,number not given,High central-bank buying; silver in deficit,Central-bank purchases; silver supply balance,partly,Long-term support for prices,low
Packet_2026-12-12_05,11797051830263,"Gold, silver rates today, 12 December 2026: MCX gold falls 2%, silver tanks 5% this week - Where are prices headed?",No new bullion trades in Fed uncertainty,macro,"Gold, silver",Around Fed meetings,Do not open new positions before the Fed decision. Number of days: number not given,not applicable,not applicable,High volatility from hike uncertainty,Fed dates; gold volatility,partly,none in the notes,low
Packet_2026-12-12_05,20048227,Sanjay Parekh sees banks benefiting from RBI rate hike; expects 18% earnings growth,Bank earnings growth of 18% in FY28,investing,Indian banks,FY28,No entry given. Hold banks while margins and credit growth improve,number not given,number not given,RBI hikes; healthy credit demand,Bank net interest margin; credit growth; earnings,partly,18% earnings growth in FY28,low
Packet_2026-12-12_05,11795779411777,"Jaipur leads jewellery searches with 78% growth, Delhi tops gold testing centre searches at 58%, says report",Gold search trends as a demand signal,other,"Indian jewellery shares, gold",Quarterly,"No entry given. Track growth in searches for jewellery, gold testing and gold buyers",not applicable,not applicable,Rising 'gold buyer' and 'testing' searches suggest people selling old gold,Justdial or Google Trends data; jeweller sales,partly,Shows demand and resale activity,low
Packet_2026-12-12_05,136279207,Japan's 10-year bond yield jumps as BOJ chief signals December rate hike,JGB yields as a global risk signal,macro,"JGBs, global bonds, equities",Days to weeks,No entry given. Turn cautious on long bonds and leveraged risk assets when the BOJ signals a hike and JGB yields jump. Size of jump: number not given (example 5 bps),number not given,After the BOJ decision (test suggestion),BOJ hike signal,JGB yields; USDJPY; Nifty and global bond yields,partly,Affects global bond sentiment,low
Packet_2026-12-12_05,20043568,"Monthly Economic Review: Consumption & demand resilient, private investment broadening gradually",Core industries above 10% and IIP above 6%,positional,Industrial and capital goods shares,Months,Buy industrials when core industries growth > 10% and IIP growth > 6%,number not given,After two months in a row of falling growth,"Use the release dates, not the data month",Core industries; IIP; capital goods index,yes,Broad industrial momentum,high
Packet_2026-12-12_05,20043568,"Monthly Economic Review: Consumption & demand resilient, private investment broadening gradually",Merchandise exports up 40% or more,positional,"Electronics, engineering, petroleum exporters",Months,Buy export sectors when monthly merchandise exports grow >= 40%,number not given,When export growth turns negative or slows,Check that growth is not only from higher oil prices (petroleum +140.2%),Monthly export data by sector; sector prices,yes,Record exports,medium
Packet_2026-12-12_05,20043568,"Monthly Economic Review: Consumption & demand resilient, private investment broadening gradually",Reserves and rupee strength favour domestic cyclicals,macro,"Domestic cyclicals, banks",Months,"Raise exposure when reserves exceed 10 months of imports, exceed 90% of external debt, and the rupee is rising",number not given,Reserves fall quickly or the rupee starts weakening. Threshold: number not given,All three conditions,RBI reserves; USDINR; imports; sector indices,yes,Signals macro stability,high
Packet_2026-12-12_05,20043568,"Monthly Economic Review: Consumption & demand resilient, private investment broadening gradually",Policy-backed themes,investing,"Critical minerals, electronics, energy storage, containers",Multi-year,Select companies in these themes while policy support and capital spending grow,number not given,Policy support withdrawn or growth fails,Government capital spending +12.7%,Budget data; company orders,no,none in the notes,low
Packet_2026-12-12_05,11795622752268,"Devyani Intl, DOMS Industries shares: Top 2 stocks to buy in near term; check target price, stop loss by Nagaraj Shetti",Breakout after a 6-7 session pullback (Devyani),swing,Devyani International; general stock setup,2-3 weeks,"Buy 124.60. General form: after 6-7 sessions of decline and a higher bottom, buy a close above the previous day's high with higher volume (test suggestion)",119 (the higher bottom),135,Volume expansion; positive daily RSI (above 50 (test suggestion)),Daily OHLCV; RSI,yes,Sharp breakout after correction,high
Packet_2026-12-12_05,11795622752268,"Devyani Intl, DOMS Industries shares: Top 2 stocks to buy in near term; check target price, stop loss by Nagaraj Shetti",Uptrend higher-bottom buy (DOMS),swing,DOMS Industries,2-3 weeks,"Buy 2,195","2,105","2,375",Uptrend; higher bottom; volume expansion; positive daily RSI,Daily OHLCV; RSI,yes,Bullish chart pattern,high
Packet_2026-12-12_05,11796270052319,"Gold, silver price prediction: 25 bps or 50 bps — what US Fed rate hike means for rates movement |Experts share strategy",COMEX Gold range buy,swing,COMEX Gold,Days,"Buy in $3,580-3,600","Below $3,500","$3,660-3,700",Price holds the support zone,COMEX Gold OHLC,yes,Support zone,high
Packet_2026-12-12_05,11796270052319,"Gold, silver price prediction: 25 bps or 50 bps — what US Fed rate hike means for rates movement |Experts share strategy","COMEX Gold breakdown below $3,500",swing,COMEX Gold,Days,"Short on a sustained break below $3,500; daily close (test suggestion)","number not given; above $3,580 (test suggestion)","$3,400, then $3,300",Sustained break,COMEX Gold OHLC,yes,"Could test $3,400-3,300",medium
Packet_2026-12-12_05,11796270052319,"Gold, silver price prediction: 25 bps or 50 bps — what US Fed rate hike means for rates movement |Experts share strategy",COMEX Silver support buy,swing,COMEX Silver,Days,Buy in $42-42.50,Below $42,$44; hold further above $44,Price holds support,COMEX Silver OHLC,yes,Above $44 the outlook strengthens,high
Packet_2026-12-12_05,11796270052319,"Gold, silver price prediction: 25 bps or 50 bps — what US Fed rate hike means for rates movement |Experts share strategy","MCX Silver recovery above Rs 1,62,200",swing,MCX Silver,Days,"Buy only above Rs 1,62,200",number not given,number not given,Smaller position than gold (size: number not given),MCX Silver OHLC,yes,Selling pressure eases above this level,medium
Packet_2026-12-12_05,11796270052319,"Gold, silver price prediction: 25 bps or 50 bps — what US Fed rate hike means for rates movement |Experts share strategy","MCX Gold staggered buying below Rs 1,30,500",positional,MCX Gold February,Weeks,"Do not chase near Rs 1,30,500; buy in parts on dips. Dip size: number not given",number not given,number not given,"Price below Rs 1,30,500",MCX Gold OHLC,partly,"Sellers are active near Rs 1,30,500",low
Packet_2026-12-12_05,20037058,Public sector banks' business crosses ₹300 lakh crore for first time as H1 profit rises 16.9%,PSU bank quality screen,investing,PSU banks,Quarterly review,"Buy PSU banks with advances growth above deposit growth, gross NPA below 1.7% and provision coverage above 90%",number not given,Gross NPA rises for two quarters (test suggestion),"Example: advances +18.8%, deposits +13.1%, gross NPA 1.69%",Quarterly bank results,yes,H1 profit +16.9%,high
Packet_2026-12-12_05,20048081,"RBI Policy Impact: Nifty Bank jumps 1,050 points after 50 bps rate hike; auto, realty stocks fall",Short realty and auto on a 50 bps hike,swing,"Nifty Realty, auto shares",Policy day or next open,"Short or exit on the day of a hike of 50 bps or more, or at the next open","Recent swing high, or 1-2%",Support or trend reversal; number not given,Hike of 50 bps or more,RBI dates; Realty and Auto indices,yes,Realty fell 1.68%,medium
Packet_2026-12-12_05,20048081,"RBI Policy Impact: Nifty Bank jumps 1,050 points after 50 bps rate hike; auto, realty stocks fall",Buy Bank Nifty on a 50 bps hike,swing,"Bank Nifty, Axis Bank, Kotak Bank",Policy day onward,Buy after the announcement,Policy-day low,"Gain of about 1,000 points, or resistance",50 bps hike,RBI dates; Bank Nifty intraday,yes,"Bank Nifty rose 1,050 points",medium
Packet_2026-12-12_05,fobD-iiaFbI,"Opening Range Breakout ""Stocks In Play"" | Day Trading Strategy","5-minute opening range breakout, 'stocks in play'",intraday,US shares; adaptable to liquid NSE F&O shares,"First 5-minute candle, then same day",Bullish first candle: buy above its high. Bearish first candle: short below its low (short side is my correction),10% of the 14-day ATR from entry,number not given; exit at the market close (test suggestion),Price > $5; 14-day average volume > 1 million; 14-day ATR > $0.50; high relative volume (threshold: number not given). Position size = 1% of capital / stop distance,5-minute OHLCV; 14-day ATR; 14-day volume,yes,none in the notes,high
Packet_2026-12-12_05,jppmjKx9GOc,I Backtested a Strategy on 5 Years of Nifty Data: One Small Change Made It Work | @TradeHull,Nifty 30-minute range breakout with a 40% buffer,intraday,Nifty,30 minutes,Buy when a 30-minute candle closes above the range high. Buffer: probably range high + 40% of the range size (exact use not explained),Range low,3 times the risk; or a 30-minute close below the range low,Range period: number not given; first 30-minute candle (test suggestion),"Nifty 30-minute OHLC, 5 years",yes,The change made the strategy work over 5 years of data,medium
```

ALL VIDEOS DONE: 45
