# Packet_2026-12-15_04 — Answer

**Source limits.** Videos 1, 2, 6 and 7 are cut off at 10,000 characters in the input file, so later rules and results are missing. Video 10 is also very short. Videos 5 and 9 have no usable notes. Anything marked [analyst] is my own arithmetic or suggestion, not the speaker's. "Claim" means the speaker said it; it is not verified.

### Video 1: Your Broker Can Now Trade For You (Most Tarders Don't Know This) | The Trading Scholar | r-tnfqtqgGY
Useful: PARTLY

**A. Key points**

1. Nifty iron fly with a fixed 1000-point hedge, entered at 46 DTE and held for at most 20 days.
2. Entry time 3:25 pm on a Friday. Target 2% and stop 2%, both on deployed capital.
3. ATM strike only in multiples of 100; a 50-strike is rounded up (26,050 to 26,100).
4. Example: 26,000 spot: sell 26,000 CE and PE, buy 27,000 CE and 25,000 PE.
5. Margin about Rs 1.32 lakh per lot; 7 lots used for a Rs 10 lakh test.
6. Straddle near 980 points in the example; 600-700 points when VIX is 10-11. Hedge distance never changes.
7. Buy legs go first. Speaker says even a 10-second delay between legs can cause large slippage.
8. Automation text: start checking at 9:15 am on the 1st of each month; wait for the 46-DTE Friday; accept 45 DTE if 46 is missed.
9. Ready-made strategies are only named, without rules: top-5 gap-up 30-minute opening-range breakout, daily rolling straddle, Nifty ORB bull/bear spread.

**B. Rules**

**Rule 1.1: 46-DTE monthly Nifty iron fly ("Access Fly", name as heard)**

- Type: options
- Market: Nifty monthly options
- Timeframe: positional; max 20 days from entry
- Entry: Friday at 3:25 pm (3:20 also accepted), 46 DTE to the next month's monthly (Tuesday) expiry: sell 1 ATM call + 1 ATM put; buy call 1000 points above and put 1000 points below (OTM 20 on 50-point strikes)
- Stop: 2% loss on deployed capital
- Exit: 2% profit on deployed capital, or exit 20 days after entry if neither level is hit (calendar vs trading days not stated)
- Conditions: ATM strike must be a multiple of 100, rounded UP if ATM is a 50-strike (26,050 becomes 26,100); hedge stays 1000 points away whatever the premium or VIX; send buy legs before sell legs
- Data needed: Nifty option chain 1-min or EOD history, margin history, expiry and holiday calendar
- Testable: yes
- Claim: Payoff about 1:2 when the straddle is near 980-1000 points; no backtest result is present in the text
- Clarity: high

**Rule 1.2: Iron fly sizing by margin**

- Type: options
- Market: Nifty monthly options
- Timeframe: positional
- Entry: 7 lots for a basket of about Rs 10 lakh
- Stop: portfolio 2% = about Rs 20,000 on Rs 10 lakh [analyst arithmetic]
- Exit: same 2% target
- Conditions: Margin about Rs 1.32 lakh per lot (7 x 1.32 = 9.24 lakh)
- Data needed: broker margin calculator history
- Testable: yes
- Claim: Rs 1.32 lakh margin per 1-lot iron fly
- Clarity: high

**Rule 1.3: Straddle premium vs VIX at 45 DTE**

- Type: options
- Market: Nifty monthly options
- Timeframe: 45-46 DTE
- Entry: Record combined ATM straddle premium at entry
- Stop: none (observation)
- Exit: none (observation)
- Conditions: VIX 10-11: straddle about 600-700 points; speaker's example month: 600 call + 380 put = 980 points
- Data needed: India VIX, option chain history
- Testable: yes
- Claim: Premium falls to 600-700 at VIX 10-11, which worsens the fixed 1000-point structure's payoff
- Clarity: medium

**C. Forecasts to track**

- None. The backtest result is cut off in the source (text stops at the capital line).

**D. Comment**

- New: a fixed-width fly with symmetric 2% exits and a hard 20-day limit. Contradictions: spot 25,790 was sold at 25,700 in the demo, while the rule gives 25,800; "third week Friday" is also not exact (see next line).
- 46 days before a Tuesday is always a Friday, but it falls between the 8th and the 16th of the month (2026-2028 check). 45 DTE would be a Saturday, so that fallback never helps. Use 46 DTE as the rule.
- 2% of Rs 1.32 lakh is only about Rs 2,640 per lot, roughly 35 points at a 75 lot size (check the current lot size), so one weekend gap can jump past the stop. Costs on 4 legs matter.

### Video 2: Financial Derivatives - Lecture 8 -  Monte Carlo Method & Risk Management | Patrick Boyle | rTVh4CxyuoU
Useful: PARTLY

**A. Key points**

1. VaR is a threshold, not a maximum loss: 95 VaR of 1 million means a 5% chance of losing 1 million OR MORE in a day.
2. 99 VaR marks the start of the worst 1% of days. Breaches are not evenly spaced (not "once a month").
3. About 68% of outcomes lie within 1 standard deviation in a normal distribution. Standard deviation also counts big gains as risk.
4. Two methods: historical ranking, and 2.33 x expected sigma for 99%.
5. S&P 500 example over 15 years: 95 VaR of -5.4%, worst day -9% (transcript may be wrong; see comment).
6. VaR assumes normal markets and says nothing about how bad the tail is.
7. Diversification depends on correlation, which tends to fail when all assets fall together.
8. Monte Carlo is commonly used to price real options instead of Black-Scholes or binomial trees; no settings are given.

**B. Rules**

**Rule 2.1: Historical-simulation VaR**

- Type: other (risk)
- Market: any portfolio
- Timeframe: daily
- Entry: Rank past daily returns; the cut-off of the worst 1% of days is 99 VaR, of the worst 5% is 95 VaR
- Stop: n/a
- Exit: n/a
- Conditions: Compute on more than one window (speaker contrasts 15 years with 5 years)
- Data needed: daily returns of current holdings
- Testable: yes
- Claim: 5-year and 15-year windows give very different VaR
- Clarity: high

**Rule 2.2: Parametric (forward-looking) 99% one-day VaR**

- Type: other (risk)
- Market: any portfolio or index
- Timeframe: 1 day
- Entry: VaR% = 2.33 x expected daily standard deviation; sigma should come from the market's implied volatility
- Stop: n/a
- Exit: n/a
- Conditions: Example: sigma 1.25% gives 2.91%; on a $1,000,000 portfolio about $29,100 (speaker rounds to 30,000)
- Data needed: implied volatility (India VIX), portfolio value
- Testable: yes
- Claim: Loss of 2.91% or MORE on the worst 1% of normal days
- Clarity: high

**Rule 2.3: De-risk when VaR or loss limit is breached**

- Type: other (risk)
- Market: any portfolio
- Timeframe: daily
- Entry: n/a
- Stop: Start cutting positions once loss reaches a preset level (number not given)
- Exit: n/a
- Conditions: VaR rises when VIX rises even if positions are unchanged (VIX about 60-65 at the time of the lecture)
- Data needed: daily P&L, VaR series
- Testable: partly
- Claim: Some desks force cuts at a set loss level; others do not
- Clarity: low

**Rule 2.4: Diversification lowers volatility only if correlation stays low**

- Type: investing
- Market: multi-asset
- Timeframe: long term
- Entry: Combine assets with low correlation
- Stop: n/a
- Exit: n/a
- Conditions: Example: 5 assets each with 10% return and 10% volatility may give 10% return and about 5% volatility; benefit fades when assets fall together
- Data needed: return series, rolling correlations in crash periods
- Testable: yes
- Claim: About 5% portfolio volatility (4.5% if correlation is exactly zero [analyst arithmetic])
- Clarity: medium

**Rule 2.5: Fixed systems decay**

- Type: other
- Market: any
- Timeframe: ongoing
- Entry: n/a
- Stop: n/a
- Exit: Retire or revise a rule when others copy it (trigger: number not given)
- Conditions: Same action every day becomes visible and gets exploited
- Data needed: strategy returns by year
- Testable: partly
- Claim: Other traders find ways to profit from a predictable system
- Clarity: medium

**C. Forecasts to track**

- None. VIX of about 60-65 refers to the time of recording.

**D. Comment**

- Useful for position sizing, not for entries. Simple use: daily sigma = India VIX / 15.9, then 2.33 x sigma gives the 99% one-day move [analyst].
- -5.4% looks too large for a DAILY 95 VaR of the S&P 500 (usually nearer 2%); it may be another period such as weekly. Do not use it.
- Normal-distribution VaR understates crashes. Test expected shortfall as well. Source text is cut off before the end.

### Video 3: Value of Stop Loss in Gambling I Aapka Sahi Decision Ek Bade Loss Se Bacha Sakta Hai I Smart Money | Smart Money | riM1pWcJxMw
Useful: PARTLY

**A. Key points**

1. Fix the day's capital, stop and target before starting; leave when either is hit.
2. After a stop-loss, exit at once and do not look at the screen for 15 minutes.
3. Do not try to recover the loss the same day.

**B. Rules**

**Rule 3.1: Immediate exit and 15-minute screen break after stop-loss**

- Type: intraday
- Market: any
- Timeframe: intraday
- Entry: No new entry for 15 minutes after a stop-loss
- Stop: Preset rupee stop decided before trading (examples Rs 1,000 or Rs 5,000)
- Exit: Leave the market when the preset stop OR target is hit
- Conditions: Do not enter loss-recovery mode; decide before the trade that you will not continue
- Data needed: own trade log with timestamps
- Testable: partly
- Claim: Most large losses come from trying to recover after the stop
- Clarity: medium

**C. Forecasts to track**

- None.

**D. Comment**

- Only the 15-minute break is specific; the rest is general discipline.
- The video says both "do not continue" and "return after 15 minutes". Test them separately: no more trades that day vs a 15-minute pause.
- The title mentions gambling, but the text has no gambling mathematics.

### Video 4: Massive Fed's Silver Revaluation Incoming! Silver and Miners Prices Are About to SHOCK THE WORLD! | Hot Commodities | sLUfdxHKIUo
Useful: PARTLY

**A. Key points**

1. Most mined silver is a by-product of base-metal mining: more than 70% in one place, more than 75% in another.
2. Rising interest rates hurt over-indebted owners; buyers with cash flow can find better deals (20% down payment and $600,000 debt are story examples).

**B. Rules**

**Rule 4.1: Silver supply is price-inelastic**

- Type: macro
- Market: silver, silver miners
- Timeframe: multi-month to multi-year
- Entry: Qualitative: in a demand rise, silver supply may respond slowly; entry number not given
- Stop: number not given
- Exit: number not given
- Conditions: 70%+ (said once) or 75%+ (said later) of mine output is a by-product of base-metal mining
- Data needed: annual mine supply by source, base-metal output, silver price
- Testable: partly
- Claim: 70% / 75% by-product share (two different figures in the same video)
- Clarity: low

**C. Forecasts to track**

- Interest rates rising: direction only, no level or date. Not trackable.

**D. Comment**

- The title promises a Fed silver revaluation, but the text has NO evidence, number or date for it. Treat the title as clickbait.
- Most lines are from a separate real-estate and debt talk. By-product supply explains slow supply, not timing.
- It works both ways: more copper or zinc mining raises silver supply even when silver is weak.

### Video 5: Trading $5K into $50 Million With the Parabolic Short Setup - Exclusive Interview with Phil Goedeker | TraderLion | scSHPR_fZjY
Useful: NO — The notes hold no setup, number or rule; they only say it is a personal interview. The title names a "Parabolic Short" setup, so the summary may have missed it. Re-run this video with its full transcript.

### Video 6: Options Buying using Orderflow charts | Live trade | 18th Aug | #nifty #optionstrading | Momentrade | uzbM7LWaZcg
Useful: YES

**A. Key points**

1. Nifty opened about 300 points up with India VIX rising, so the speaker bought options instead of his usual directional selling.
2. Setup: a high-volume imbalance should be defended. If a candle closes below it, the trapped side must unwind, so buy a put.
3. Live trade: 25,000 put, entry 133.50 (heard as "13350"), stop near 120, target 166 (the option's opening high).
4. Filters: Nifty futures below VWAP, option above its own VWAP, sellers hitting lower prices.
5. Exit early if buyers pay higher prices above VWAP and the candle closes there. If the candle falls back, it was absorption: hold.
6. Pyramiding: 4 lots first, add above each option swing high, up to 18 lots.
7. First put attempt failed near VWAP (about Rs 5,500 loss); re-entered on the second breakdown.
8. Long trade booked early at an old gap level. Its entry ("pocket position" plus rejection) is not defined.

**B. Rules**

**Rule 6.1: Failed high-volume imbalance breakdown - buy put**

- Type: options
- Market: Nifty futures for signal; Nifty weekly put to trade
- Timeframe: intraday
- Entry: Find a high-volume buy imbalance on the order-flow chart; buy a put when a candle CLOSES below it (defenders must unwind)
- Stop: Below the signal candle on the option chart; in the live trade entry 133.50, stop about 120 (12-13 points)
- Exit: Target = option's opening high (166 in the live trade); leave earlier on the buyer-strength exit rule
- Conditions: Nifty futures below VWAP; option price above its own VWAP; sellers printing at lower prices; candle volume size that counts as "high": number not given
- Data needed: footprint / tick bid-ask data for Nifty futures, option 1-min data
- Testable: partly
- Claim: About 32.5 points reward for 13.5 risk, near 1:2.4 [analyst arithmetic]
- Clarity: medium

**Rule 6.2: Buyer-strength early exit**

- Type: options
- Market: Nifty put positions
- Timeframe: intraday
- Entry: n/a
- Stop: Do not wait for the full stop
- Exit: Exit when strong buying (high positive delta + high imbalance, dark green/black cells) prints at successively higher prices, above VWAP, AND the candle closes above it
- Conditions: If the candle falls back, the buying was absorbed: stay in the trade. Wait for the close
- Data needed: footprint data with delta
- Testable: partly
- Claim: Absorbed buying keeps the short view valid
- Clarity: medium

**Rule 6.3: Pyramid on the option's new swing highs**

- Type: options
- Market: Nifty options
- Timeframe: intraday
- Entry: Pilot 4 lots (300 qty); place buy-stop orders above each new option swing high; live example added 2 lots to reach 6 lots (450 qty); maximum 18 lots for that account
- Stop: Initial stop is taken only on the pilot size; rupee cap about Rs 4,000-5,000 (also said 5,000-6,000)
- Exit: Keep adding only while the setup is valid; trailing level: number not given
- Conditions: Adds do not trigger if the market goes sideways or reverses
- Data needed: option 1-min data, lot-size history
- Testable: yes
- Claim: Small size on losers, large size on winners
- Clarity: medium

**Rule 6.4: When to buy options instead of selling**

- Type: options
- Market: Nifty
- Timeframe: intraday
- Entry: Choose directional option buying when there is a large gap (about 300 points up that day), an initial directional move AND India VIX is rising; otherwise directional option selling
- Stop: n/a
- Exit: n/a
- Conditions: VIX rise threshold: number not given
- Data needed: Nifty open gap, India VIX intraday
- Testable: yes
- Claim: Natural edge of option sellers is 66%
- Clarity: medium

**Rule 6.5: Strike for intraday option buying**

- Type: options
- Market: Nifty weekly options
- Timeframe: intraday
- Entry: ATM or 1-2 strikes ITM (live trade: 25,000 put)
- Stop: n/a
- Exit: n/a
- Conditions: Speaker's method also weighs IV and where option writers sold; details not given
- Data needed: option chain
- Testable: partly
- Claim: none
- Clarity: medium

**Rule 6.6: Re-entry after first attempt fails at VWAP**

- Type: options
- Market: Nifty
- Timeframe: intraday
- Entry: After a small loss while price sits on VWAP, wait for the SECOND breakdown and buy the put again
- Stop: Same as first setup
- Exit: Same as first setup
- Conditions: First attempt lost about Rs 5,500; second made about Rs 16,000 as stated
- Data needed: footprint or 1-min futures data
- Testable: partly
- Claim: One-day example only
- Clarity: medium

**Rule 6.7: Take profit early at an old gap level**

- Type: options
- Market: Nifty
- Timeframe: intraday
- Entry: n/a
- Stop: n/a
- Exit: Book a long when price reaches an unfilled or old gap level; hold longer only if no such level is near
- Conditions: Old gap acts as support or resistance
- Data needed: daily OHLC, 1-min data
- Testable: yes
- Claim: First trade made about Rs 6,000 this way
- Clarity: medium

**C. Forecasts to track**

- None (18 August, live intraday trade; year not stated).

**D. Comment**

- Good: the stop is taken on the small pilot size, and exits use orders, not candle size. "High volume" needs a number; try the top 5% of 5-minute imbalances that day [analyst].
- Figures do not match: 6,000 + 16,000 is 22,000, not 21,000, and the 5,500 loss is unclear. Risk of 13.5 x 300 is about Rs 4,050, not 3,000.
- Adding up to 18 lots raises the average price, so one reversal can erase the gain. The 66% seller edge has no proof. Source is cut off before the trade ends.

### Video 7: 🔴Morning Call LIVE | Stock Market | Top Stocks Today | Morning Business News | Anuj Singhal | CNBC Awaaz. | vltkQ6MuBMY
Useful: YES

**A. Key points**

1. Nifty closed above 25,800 after a sideways phase; strong put writing at 25,800. On weekly expiry day or the day before, 26,040 is the short-covering trigger.
2. Bank Nifty: above 64,397 look for 64,588. Call writers at 64,500 and 65,000. Dip-buy level is the 10 DEMA.
3. Nifty IT moved above its 100- and 200-week EMA; next resistance named at about 37,500.
4. Trades: Grasim 3070-71 (stop 3030, target 3135); IndiGo 5550-51 (5500, 5650); Gold Mini 1,27,800 (1,27,000, 1,29,400); Aluminium December 299 (stop and target cut off).
5. Flows: one cash figure of 684 crore (label unclear, probably FII), DII 3,344 crore. FII index futures: net +32 crore, Nifty +249 crore, Bank Nifty -276 crore. Stock futures longs about 30,000 contracts.
6. AU Small Finance Bank QIP: 4,000 crore, option up to 6,000 crore; floor price 992.25, indicative price about 950.
7. Fortis buys 99.2% of Gleneagles Healthcare India for about 2,182 crore by share swap: 2.57 crore shares at 850.
8. Bharat Forge consortium (with BEML, Data Patterns): 15,000 crore AMCA project, five prototypes.
9. Global: Nvidia -6%, other chip stocks -5% to -11%, Tesla -10% or -11% (both said) after SpaceX merger talks ended, Brent below $90. Whirlpool's US parent down 90% in 5 years.

**B. Rules**

**Rule 7.1: Third call-writer zone break before expiry**

- Type: options
- Market: Nifty weekly expiry (Tuesday)
- Timeframe: intraday to 1 day
- Entry: Go long when spot crosses the third-highest strike zone of call writers before expiry; example zones 25,800 / 25,900 / 26,040
- Stop: number not given
- Exit: number not given (looks for a vertical short-covering rise)
- Conditions: On the eve or day of weekly expiry; range trade between Base 1 and R1 applies below that level (values not in the text)
- Data needed: strike-wise OI snapshots, Nifty 1-min
- Testable: yes
- Claim: Big short covering follows the break of the third zone
- Clarity: medium

**Rule 7.2: Bank Nifty R1 breakout**

- Type: options/futures
- Market: Bank Nifty
- Timeframe: intraday
- Entry: Long above 64,397 after the open
- Stop: number not given
- Exit: 64,588 first, then R2 (value not given)
- Conditions: Heaviest call OI at 64,500; 65,000 still large but reducing
- Data needed: strike-wise OI, 1-min data
- Testable: yes
- Claim: Crossing the 64,500 writers opens R2
- Clarity: medium

**Rule 7.3: Bank Nifty buy-on-dip at 10 DEMA**

- Type: swing/intraday
- Market: Bank Nifty
- Timeframe: daily average, intraday entry
- Entry: Buy a dip to the 10-day EMA (equal to Base 1 that day; value not given)
- Stop: number not given
- Exit: number not given
- Conditions: Use if the opening weakens near 9:15; works only while the index keeps holding its 10 DEMA
- Data needed: daily OHLC
- Testable: yes
- Claim: Index is currently rewarding dips to 10 DEMA
- Clarity: medium

**Rule 7.4: Nifty IT above 100 and 200-week EMA**

- Type: swing/positional
- Market: Nifty IT index
- Timeframe: weekly
- Entry: Long on a weekly CLOSE above both the 100-week and 200-week EMA
- Stop: number not given (a weekly close back below is the logical test [analyst])
- Exit: 37,500 (heard as "37 500")
- Conditions: Weekly close needed; FII stock-futures longs about 30,000 contracts added the day before
- Data needed: weekly OHLC
- Testable: yes
- Claim: No resistance until about 37,500
- Clarity: medium

**Rule 7.5: Grasim futures long**

- Type: futures
- Market: Grasim
- Timeframe: 1 day to few days
- Entry: 3070-3071 (cash level; adjust for futures)
- Stop: 3030 ("30" also heard; transcript may be wrong)
- Exit: 3135
- Conditions: Double rounded-bottom breakout and close above the Bollinger Band
- Data needed: daily OHLC
- Testable: yes
- Claim: Reward about 1.6 times risk [analyst arithmetic]
- Clarity: high

**Rule 7.6: IndiGo futures long on falling crude**

- Type: futures
- Market: InterGlobe Aviation
- Timeframe: 1 day to few days
- Entry: 5550-5551
- Stop: 5500
- Exit: 5650
- Conditions: Brent fell below $90 from 92.7; analyst admits the chart itself is not very positive
- Data needed: daily OHLC, Brent
- Testable: yes
- Claim: Crude fall helps the airline; 1:2 reward
- Clarity: high

**Rule 7.7: Double bottom + Bollinger Band close**

- Type: swing
- Market: stocks
- Timeframe: daily
- Entry: Buy when price breaks a double rounded bottom and closes above the upper Bollinger Band
- Stop: number not given (pattern low is a natural test [analyst])
- Exit: number not given
- Conditions: Band length and width not given; test 20,2 first [analyst]
- Data needed: daily OHLC
- Testable: partly
- Claim: none
- Clarity: medium

**Rule 7.8: Gold Mini buy on dip**

- Type: futures
- Market: MCX Gold Mini
- Timeframe: 1 to few days
- Entry: near 1,27,800
- Stop: below 1,27,000
- Exit: 1,29,400
- Conditions: Day before the Fed decision; gold had just slipped from a two-week high
- Data needed: MCX Gold Mini data
- Testable: yes
- Claim: 1:2 reward [analyst arithmetic]
- Clarity: high

**Rule 7.9: Aluminium December long**

- Type: futures
- Market: MCX Aluminium December contract
- Timeframe: 1 to few days
- Entry: 299
- Stop: cut off in the source
- Exit: cut off in the source
- Conditions: 298 holding as support; base metals firm
- Data needed: MCX Aluminium data
- Testable: partly
- Claim: none
- Clarity: low

**C. Forecasts to track**

- Nifty: above 26,040, fast short covering. Frame: that weekly expiry.
- Bank Nifty: 64,588 after 64,397. Frame: same day.
- Nifty IT: about 37,500. Frame: not given.
- Grasim 3135, IndiGo 5650, Gold Mini 1,29,400. Frame: not given; treat as 1-3 sessions [analyst].
- The broadcast date is not in the text (a Tuesday, one day before a Fed decision). Add the upload date before scoring.

**D. Comment**

- Most useful and checkable: third call-writer zone, 100/200-week EMA on Nifty IT, and 10 DEMA dips. One-day stock tips have little lasting value.
- The IT view relies on a positive handover from Wall Street, yet the same show reports an AI and chip sell-off. These conflict.
- IndiGo is a macro trade with a weak chart, as the analyst admits. A floor price of 992.25 with a 950 indicative price means about a 4% discount.

### Video 8: 🔴Top 20 Stocks Picks LIVE | Stock Market | Top 20 Stocks | Business News | Anuj Singhal | CNBC Awaaz | CNBC Awaaz. | wmWOwQQbWWw
Useful: PARTLY

**A. Key points**

1. Nifty cleared 26,000 after four days of rejection at 25,900-25,950 and closed near the day high. Previous record: 26,373.
2. Host's view: if wrong, be wrong on the long side. A 4-5% rally is possible after a new record.
3. November inflow 1,35,000 crore, called the highest ever; September 44,000 crore.
4. Tata Chemicals owns 2.53% of Tata Sons, worth about Rs 30,000-45,000 crore at a Rs 12-18 lakh crore value.
5. Aditya Birla Capital: promoter Grasim raised its holding to 53.6%.
6. ITC Hotels: British American Tobacco sold its last block, about 13 crore shares, and exited.
7. IndiGo domestic share rose from 65.4% to 66.2% in October (DGCA).
8. Federal Bank +5% at new highs; Vedanta Aluminium about +3%, positive for two days.
9. Broker targets: 11,600 (stock name cut; possibly Polycab), Nomura 1450 (name cut), and for one lender-type stock with ROE 16-18%: HSBC 1620, Bernstein 1600, IIFL 1790 (name cut; possibly Axis Bank).

**B. Rules**

**Rule 8.1: All-time-high breakout continuation**

- Type: swing/positional
- Market: Nifty
- Timeframe: daily
- Entry: Long on a daily close above the previous all-time high of 26,373
- Stop: number not given
- Exit: +4% to +5% from the breakout = about 27,430 to 27,690 [analyst arithmetic]
- Conditions: Index first cleared 26,000 after four days of rejection at 25,900-25,950
- Data needed: daily OHLC
- Testable: yes
- Claim: Bank Nifty quickly added 2,000 points after its own record high
- Clarity: medium

**Rule 8.2: Multi-day rejection zone break with close near high**

- Type: swing
- Market: Nifty
- Timeframe: daily
- Entry: Buy when price gaps up and closes near the day high above a zone that rejected it for 4 straight days (25,900-25,950)
- Stop: number not given
- Exit: next resistance = previous record 26,373
- Conditions: Round number 26,000 crossed the same day
- Data needed: daily OHLC
- Testable: yes
- Claim: none
- Clarity: medium

**Rule 8.3: Err on the long side near record highs**

- Type: positional
- Market: Nifty
- Timeframe: daily
- Entry: Prefer long setups while the index is within reach of its record high (distance not given)
- Stop: number not given
- Exit: number not given
- Conditions: Monthly inflow strong: 1,35,000 crore in November vs 44,000 crore in September (which flow is meant is not clear)
- Data needed: daily OHLC, monthly flow data
- Testable: yes
- Claim: November inflow was the highest monthly figure in Indian market history; dips bounce quickly
- Clarity: low

**Rule 8.4: Large-holder exit removes overhang**

- Type: swing
- Market: stocks (example ITC Hotels)
- Timeframe: daily
- Entry: Buy after a known large seller completes its full exit by block deal (British American Tobacco sold about 13 crore shares)
- Stop: number not given
- Exit: number not given
- Conditions: The sale must be the LAST tranche and expected by the market
- Data needed: block/bulk deal data, daily OHLC
- Testable: yes
- Claim: ITC Hotels rose about 6.5% on the day
- Clarity: medium

**Rule 8.5: Promoter raises stake**

- Type: investing
- Market: stocks (example Aditya Birla Capital)
- Timeframe: weeks to months
- Entry: Buy after the promoter buys a large secondary block (Grasim raised its holding to 53.6%)
- Stop: number not given
- Exit: number not given
- Conditions: Block size heard only as ".7%"; the leading digit is cut
- Data needed: bulk deals, shareholding pattern
- Testable: yes
- Claim: Good signal for the subsidiary
- Clarity: medium

**Rule 8.6: Holding-company value gap with IPO trigger**

- Type: investing
- Market: Tata Chemicals (proxy for Tata Sons)
- Timeframe: event-driven
- Entry: Buy when the stated stake value is well above the company's own market value (gap size: number not given)
- Stop: number not given
- Exit: On a concrete Tata Sons IPO timeline
- Conditions: 2.53% stake; at Tata Sons value of Rs 12-18 lakh crore it is worth about Rs 30,000-45,000 crore
- Data needed: market cap, stake, news dates
- Testable: partly
- Claim: An IPO timeline would compress the gap at once
- Clarity: medium

**C. Forecasts to track**

- Nifty +4% to +5% after a new record above 26,373, about 27,430-27,690. Frame: not given.
- Broker targets above: usually 12 months, but the frame is not stated and the stock names must be confirmed.
- The broadcast date is not in the text (a Tuesday).

**D. Comment**

- Best ideas are event rules: last-tranche exit of a large holder and promoter buying. Both can be tested on block-deal data.
- The record-high idea rests on one Bank Nifty example. Test all past records with a fixed stop. The 4-5% is a host's guess.
- The overhang trade may be late: ITC Hotels had already risen 6.5% that day.

### Video 9: Session 19: Cloture on Intrinsic Valuation and First Steps on Pricing | Aswath Damodaran | yDZjZA4ZvOA
Useful: NO — The notes are empty (only headings, no text). Nothing can be extracted without guessing. Re-run this video with its full transcript.

### Video 10: कौन-से Sectors बनेंगे Market Hero? Deepan Mehta से जानिए Investment Strategy! | Zee Business | zym0D2eGuk4
Useful: PARTLY

**A. Key points**

1. Copper, steel, aluminium and lead prices are down 10-25%, which supports company margins in India.
2. Crude below 80 would be a further help.
3. Small and mid caps lag; many portfolios trail the index by at least 5-10%, though earnings growth is still good.
4. Liquidity problem has turned, so the market should cross its record high. Bank Nifty already has.

**B. Rules**

**Rule 10.1: Input-cost fall helps margins**

- Type: macro/investing
- Market: Indian companies that use metals and crude
- Timeframe: 1-4 quarters
- Entry: Prefer metal- and crude-using companies after copper, steel, aluminium and lead fall 10-25% (sector names are not in the text)
- Stop: number not given
- Exit: number not given
- Conditions: Further positive if crude slips below 80
- Data needed: metal and crude prices, quarterly margins, sector indices
- Testable: yes
- Claim: Very good for Indian corporate earnings
- Clarity: medium

**Rule 10.2: Small/mid-cap catch-up**

- Type: investing
- Market: Nifty Midcap / Smallcap vs Nifty
- Timeframe: months
- Entry: Add small/mid caps when they lag the large-cap index by 5-10% near its record high AND their earnings growth is still good
- Stop: number not given
- Exit: number not given
- Conditions: Liquidity has turned positive; Bank Nifty already at a record
- Data needed: index OHLC, earnings growth by index
- Testable: yes
- Claim: Typical portfolios trail the index by at least 5-10%
- Clarity: medium

**C. Forecasts to track**

- Nifty to cross its record high. Date: not given.
- Small/mid caps to join the rally. Date: not given.

**D. Comment**

- Clear cause and effect, and simple to test with a 1-2 quarter lag. Metal producers are hurt by the same price fall.
- Portfolio lag of 5-10% is an impression, not a statistic. Lower metal prices can also mean weak demand.
- The sector picks promised in the title are not in this short, cut-off text.

## Top 10 most promising rules

Ranked by how clearly they can be tested and how sensible the logic is. None is proven by this packet.

1. **46-DTE Nifty iron fly (1.1)** — the only complete rule set: entry, strikes, stop, target and time exit are all given.
2. **Third call-writer zone break (7.1)** — specific, with a clear cause (short covering) and easy to check with OI history.
3. **Failed imbalance breakdown, buy put (6.1)** — trapped-trader logic with a defined stop and target; needs order-flow data.
4. **Pyramid from a 4-lot pilot (6.3)** — losses stay on small size; can be tested on any entry signal.
5. **Large-holder final exit (8.4)** — a clean event with dates available in block-deal data.
6. **Promoter raises stake (8.5)** — sound logic and public data; test 1, 3 and 6-month returns.
7. **Nifty IT above 100/200-week EMA (7.4)** — simple weekly trend rule that can be run on every sector index.
8. **Nifty record-high breakout (8.1)** — easy to test on all past records; check whether +4-5% comes before a -2% fall.
9. **Input-cost fall helps margins (10.1)** — clear economic link; test metal-using sectors 1-2 quarters later.
10. **VaR sizing from implied volatility (2.2)** — not an entry rule, but a quick way to cut size when VIX rises.

## CSV

Videos 5 and 9 have no rows because they contain no rules.

```csv
packet,video_id,title,rule,type,market,timeframe,entry,stop,exit,conditions,data_needed,testable,claim,clarity
Packet_2026-12-15_04,r-tnfqtqgGY,Your Broker Can Now Trade For You (Most Tarders Don't Know This),"46-DTE monthly Nifty iron fly (""Access Fly"", name as heard)",options,Nifty monthly options,positional; max 20 days from entry,"Friday at 3:25 pm (3:20 also accepted), 46 DTE to the next month's monthly (Tuesday) expiry: sell 1 ATM call + 1 ATM put; buy call 1000 points above and put 1000 points below (OTM 20 on 50-point strikes)",2% loss on deployed capital,"2% profit on deployed capital, or exit 20 days after entry if neither level is hit (calendar vs trading days not stated)","ATM strike must be a multiple of 100, rounded UP if ATM is a 50-strike (26,050 becomes 26,100); hedge stays 1000 points away whatever the premium or VIX; send buy legs before sell legs","Nifty option chain 1-min or EOD history, margin history, expiry and holiday calendar",yes,Payoff about 1:2 when the straddle is near 980-1000 points; no backtest result is present in the text,high
Packet_2026-12-15_04,r-tnfqtqgGY,Your Broker Can Now Trade For You (Most Tarders Don't Know This),Iron fly sizing by margin,options,Nifty monthly options,positional,7 lots for a basket of about Rs 10 lakh,"portfolio 2% = about Rs 20,000 on Rs 10 lakh [analyst arithmetic]",same 2% target,Margin about Rs 1.32 lakh per lot (7 x 1.32 = 9.24 lakh),broker margin calculator history,yes,Rs 1.32 lakh margin per 1-lot iron fly,high
Packet_2026-12-15_04,r-tnfqtqgGY,Your Broker Can Now Trade For You (Most Tarders Don't Know This),Straddle premium vs VIX at 45 DTE,options,Nifty monthly options,45-46 DTE,Record combined ATM straddle premium at entry,none (observation),none (observation),VIX 10-11: straddle about 600-700 points; speaker's example month: 600 call + 380 put = 980 points,"India VIX, option chain history",yes,"Premium falls to 600-700 at VIX 10-11, which worsens the fixed 1000-point structure's payoff",medium
Packet_2026-12-15_04,rTVh4CxyuoU,Financial Derivatives - Lecture 8 -  Monte Carlo Method & Risk Management,Historical-simulation VaR,other (risk),any portfolio,daily,"Rank past daily returns; the cut-off of the worst 1% of days is 99 VaR, of the worst 5% is 95 VaR",n/a,n/a,Compute on more than one window (speaker contrasts 15 years with 5 years),daily returns of current holdings,yes,5-year and 15-year windows give very different VaR,high
Packet_2026-12-15_04,rTVh4CxyuoU,Financial Derivatives - Lecture 8 -  Monte Carlo Method & Risk Management,Parametric (forward-looking) 99% one-day VaR,other (risk),any portfolio or index,1 day,VaR% = 2.33 x expected daily standard deviation; sigma should come from the market's implied volatility,n/a,n/a,"Example: sigma 1.25% gives 2.91%; on a $1,000,000 portfolio about $29,100 (speaker rounds to 30,000)","implied volatility (India VIX), portfolio value",yes,Loss of 2.91% or MORE on the worst 1% of normal days,high
Packet_2026-12-15_04,rTVh4CxyuoU,Financial Derivatives - Lecture 8 -  Monte Carlo Method & Risk Management,De-risk when VaR or loss limit is breached,other (risk),any portfolio,daily,n/a,Start cutting positions once loss reaches a preset level (number not given),n/a,VaR rises when VIX rises even if positions are unchanged (VIX about 60-65 at the time of the lecture),"daily P&L, VaR series",partly,Some desks force cuts at a set loss level; others do not,low
Packet_2026-12-15_04,rTVh4CxyuoU,Financial Derivatives - Lecture 8 -  Monte Carlo Method & Risk Management,Diversification lowers volatility only if correlation stays low,investing,multi-asset,long term,Combine assets with low correlation,n/a,n/a,Example: 5 assets each with 10% return and 10% volatility may give 10% return and about 5% volatility; benefit fades when assets fall together,"return series, rolling correlations in crash periods",yes,About 5% portfolio volatility (4.5% if correlation is exactly zero [analyst arithmetic]),medium
Packet_2026-12-15_04,rTVh4CxyuoU,Financial Derivatives - Lecture 8 -  Monte Carlo Method & Risk Management,Fixed systems decay,other,any,ongoing,n/a,n/a,Retire or revise a rule when others copy it (trigger: number not given),Same action every day becomes visible and gets exploited,strategy returns by year,partly,Other traders find ways to profit from a predictable system,medium
Packet_2026-12-15_04,riM1pWcJxMw,Value of Stop Loss in Gambling I Aapka Sahi Decision Ek Bade Loss Se Bacha Sakta Hai I Smart Money,Immediate exit and 15-minute screen break after stop-loss,intraday,any,intraday,No new entry for 15 minutes after a stop-loss,"Preset rupee stop decided before trading (examples Rs 1,000 or Rs 5,000)",Leave the market when the preset stop OR target is hit,Do not enter loss-recovery mode; decide before the trade that you will not continue,own trade log with timestamps,partly,Most large losses come from trying to recover after the stop,medium
Packet_2026-12-15_04,sLUfdxHKIUo,Massive Fed's Silver Revaluation Incoming! Silver and Miners Prices Are About to SHOCK THE WORLD!,Silver supply is price-inelastic,macro,"silver, silver miners",multi-month to multi-year,"Qualitative: in a demand rise, silver supply may respond slowly; entry number not given",number not given,number not given,70%+ (said once) or 75%+ (said later) of mine output is a by-product of base-metal mining,"annual mine supply by source, base-metal output, silver price",partly,70% / 75% by-product share (two different figures in the same video),low
Packet_2026-12-15_04,uzbM7LWaZcg,Options Buying using Orderflow charts | Live trade | 18th Aug | #nifty #optionstrading,Failed high-volume imbalance breakdown - buy put,options,Nifty futures for signal; Nifty weekly put to trade,intraday,Find a high-volume buy imbalance on the order-flow chart; buy a put when a candle CLOSES below it (defenders must unwind),"Below the signal candle on the option chart; in the live trade entry 133.50, stop about 120 (12-13 points)",Target = option's opening high (166 in the live trade); leave earlier on the buyer-strength exit rule,"Nifty futures below VWAP; option price above its own VWAP; sellers printing at lower prices; candle volume size that counts as ""high"": number not given","footprint / tick bid-ask data for Nifty futures, option 1-min data",partly,"About 32.5 points reward for 13.5 risk, near 1:2.4 [analyst arithmetic]",medium
Packet_2026-12-15_04,uzbM7LWaZcg,Options Buying using Orderflow charts | Live trade | 18th Aug | #nifty #optionstrading,Buyer-strength early exit,options,Nifty put positions,intraday,n/a,Do not wait for the full stop,"Exit when strong buying (high positive delta + high imbalance, dark green/black cells) prints at successively higher prices, above VWAP, AND the candle closes above it","If the candle falls back, the buying was absorbed: stay in the trade. Wait for the close",footprint data with delta,partly,Absorbed buying keeps the short view valid,medium
Packet_2026-12-15_04,uzbM7LWaZcg,Options Buying using Orderflow charts | Live trade | 18th Aug | #nifty #optionstrading,Pyramid on the option's new swing highs,options,Nifty options,intraday,Pilot 4 lots (300 qty); place buy-stop orders above each new option swing high; live example added 2 lots to reach 6 lots (450 qty); maximum 18 lots for that account,"Initial stop is taken only on the pilot size; rupee cap about Rs 4,000-5,000 (also said 5,000-6,000)",Keep adding only while the setup is valid; trailing level: number not given,Adds do not trigger if the market goes sideways or reverses,"option 1-min data, lot-size history",yes,"Small size on losers, large size on winners",medium
Packet_2026-12-15_04,uzbM7LWaZcg,Options Buying using Orderflow charts | Live trade | 18th Aug | #nifty #optionstrading,When to buy options instead of selling,options,Nifty,intraday,"Choose directional option buying when there is a large gap (about 300 points up that day), an initial directional move AND India VIX is rising; otherwise directional option selling",n/a,n/a,VIX rise threshold: number not given,"Nifty open gap, India VIX intraday",yes,Natural edge of option sellers is 66%,medium
Packet_2026-12-15_04,uzbM7LWaZcg,Options Buying using Orderflow charts | Live trade | 18th Aug | #nifty #optionstrading,Strike for intraday option buying,options,Nifty weekly options,intraday,"ATM or 1-2 strikes ITM (live trade: 25,000 put)",n/a,n/a,Speaker's method also weighs IV and where option writers sold; details not given,option chain,partly,none,medium
Packet_2026-12-15_04,uzbM7LWaZcg,Options Buying using Orderflow charts | Live trade | 18th Aug | #nifty #optionstrading,Re-entry after first attempt fails at VWAP,options,Nifty,intraday,"After a small loss while price sits on VWAP, wait for the SECOND breakdown and buy the put again",Same as first setup,Same as first setup,"First attempt lost about Rs 5,500; second made about Rs 16,000 as stated",footprint or 1-min futures data,partly,One-day example only,medium
Packet_2026-12-15_04,uzbM7LWaZcg,Options Buying using Orderflow charts | Live trade | 18th Aug | #nifty #optionstrading,Take profit early at an old gap level,options,Nifty,intraday,n/a,n/a,Book a long when price reaches an unfilled or old gap level; hold longer only if no such level is near,Old gap acts as support or resistance,"daily OHLC, 1-min data",yes,"First trade made about Rs 6,000 this way",medium
Packet_2026-12-15_04,vltkQ6MuBMY,🔴Morning Call LIVE | Stock Market | Top Stocks Today | Morning Business News | Anuj Singhal,Third call-writer zone break before expiry,options,Nifty weekly expiry (Tuesday),intraday to 1 day,"Go long when spot crosses the third-highest strike zone of call writers before expiry; example zones 25,800 / 25,900 / 26,040",number not given,number not given (looks for a vertical short-covering rise),On the eve or day of weekly expiry; range trade between Base 1 and R1 applies below that level (values not in the text),"strike-wise OI snapshots, Nifty 1-min",yes,Big short covering follows the break of the third zone,medium
Packet_2026-12-15_04,vltkQ6MuBMY,🔴Morning Call LIVE | Stock Market | Top Stocks Today | Morning Business News | Anuj Singhal,Bank Nifty R1 breakout,options/futures,Bank Nifty,intraday,"Long above 64,397 after the open",number not given,"64,588 first, then R2 (value not given)","Heaviest call OI at 64,500; 65,000 still large but reducing","strike-wise OI, 1-min data",yes,"Crossing the 64,500 writers opens R2",medium
Packet_2026-12-15_04,vltkQ6MuBMY,🔴Morning Call LIVE | Stock Market | Top Stocks Today | Morning Business News | Anuj Singhal,Bank Nifty buy-on-dip at 10 DEMA,swing/intraday,Bank Nifty,"daily average, intraday entry",Buy a dip to the 10-day EMA (equal to Base 1 that day; value not given),number not given,number not given,Use if the opening weakens near 9:15; works only while the index keeps holding its 10 DEMA,daily OHLC,yes,Index is currently rewarding dips to 10 DEMA,medium
Packet_2026-12-15_04,vltkQ6MuBMY,🔴Morning Call LIVE | Stock Market | Top Stocks Today | Morning Business News | Anuj Singhal,Nifty IT above 100 and 200-week EMA,swing/positional,Nifty IT index,weekly,Long on a weekly CLOSE above both the 100-week and 200-week EMA,number not given (a weekly close back below is the logical test [analyst]),"37,500 (heard as ""37 500"")","Weekly close needed; FII stock-futures longs about 30,000 contracts added the day before",weekly OHLC,yes,"No resistance until about 37,500",medium
Packet_2026-12-15_04,vltkQ6MuBMY,🔴Morning Call LIVE | Stock Market | Top Stocks Today | Morning Business News | Anuj Singhal,Grasim futures long,futures,Grasim,1 day to few days,3070-3071 (cash level; adjust for futures),"3030 (""30"" also heard; transcript may be wrong)",3135,Double rounded-bottom breakout and close above the Bollinger Band,daily OHLC,yes,Reward about 1.6 times risk [analyst arithmetic],high
Packet_2026-12-15_04,vltkQ6MuBMY,🔴Morning Call LIVE | Stock Market | Top Stocks Today | Morning Business News | Anuj Singhal,IndiGo futures long on falling crude,futures,InterGlobe Aviation,1 day to few days,5550-5551,5500,5650,Brent fell below $90 from 92.7; analyst admits the chart itself is not very positive,"daily OHLC, Brent",yes,Crude fall helps the airline; 1:2 reward,high
Packet_2026-12-15_04,vltkQ6MuBMY,🔴Morning Call LIVE | Stock Market | Top Stocks Today | Morning Business News | Anuj Singhal,Double bottom + Bollinger Band close,swing,stocks,daily,Buy when price breaks a double rounded bottom and closes above the upper Bollinger Band,number not given (pattern low is a natural test [analyst]),number not given,"Band length and width not given; test 20,2 first [analyst]",daily OHLC,partly,none,medium
Packet_2026-12-15_04,vltkQ6MuBMY,🔴Morning Call LIVE | Stock Market | Top Stocks Today | Morning Business News | Anuj Singhal,Gold Mini buy on dip,futures,MCX Gold Mini,1 to few days,"near 1,27,800","below 1,27,000","1,29,400",Day before the Fed decision; gold had just slipped from a two-week high,MCX Gold Mini data,yes,1:2 reward [analyst arithmetic],high
Packet_2026-12-15_04,vltkQ6MuBMY,🔴Morning Call LIVE | Stock Market | Top Stocks Today | Morning Business News | Anuj Singhal,Aluminium December long,futures,MCX Aluminium December contract,1 to few days,299,cut off in the source,cut off in the source,298 holding as support; base metals firm,MCX Aluminium data,partly,none,low
Packet_2026-12-15_04,wmWOwQQbWWw,🔴Top 20 Stocks Picks LIVE | Stock Market | Top 20 Stocks | Business News | Anuj Singhal | CNBC Awaaz,All-time-high breakout continuation,swing/positional,Nifty,daily,"Long on a daily close above the previous all-time high of 26,373",number not given,"+4% to +5% from the breakout = about 27,430 to 27,690 [analyst arithmetic]","Index first cleared 26,000 after four days of rejection at 25,900-25,950",daily OHLC,yes,"Bank Nifty quickly added 2,000 points after its own record high",medium
Packet_2026-12-15_04,wmWOwQQbWWw,🔴Top 20 Stocks Picks LIVE | Stock Market | Top 20 Stocks | Business News | Anuj Singhal | CNBC Awaaz,Multi-day rejection zone break with close near high,swing,Nifty,daily,"Buy when price gaps up and closes near the day high above a zone that rejected it for 4 straight days (25,900-25,950)",number not given,"next resistance = previous record 26,373","Round number 26,000 crossed the same day",daily OHLC,yes,none,medium
Packet_2026-12-15_04,wmWOwQQbWWw,🔴Top 20 Stocks Picks LIVE | Stock Market | Top 20 Stocks | Business News | Anuj Singhal | CNBC Awaaz,Err on the long side near record highs,positional,Nifty,daily,Prefer long setups while the index is within reach of its record high (distance not given),number not given,number not given,"Monthly inflow strong: 1,35,000 crore in November vs 44,000 crore in September (which flow is meant is not clear)","daily OHLC, monthly flow data",yes,November inflow was the highest monthly figure in Indian market history; dips bounce quickly,low
Packet_2026-12-15_04,wmWOwQQbWWw,🔴Top 20 Stocks Picks LIVE | Stock Market | Top 20 Stocks | Business News | Anuj Singhal | CNBC Awaaz,Large-holder exit removes overhang,swing,stocks (example ITC Hotels),daily,Buy after a known large seller completes its full exit by block deal (British American Tobacco sold about 13 crore shares),number not given,number not given,The sale must be the LAST tranche and expected by the market,"block/bulk deal data, daily OHLC",yes,ITC Hotels rose about 6.5% on the day,medium
Packet_2026-12-15_04,wmWOwQQbWWw,🔴Top 20 Stocks Picks LIVE | Stock Market | Top 20 Stocks | Business News | Anuj Singhal | CNBC Awaaz,Promoter raises stake,investing,stocks (example Aditya Birla Capital),weeks to months,Buy after the promoter buys a large secondary block (Grasim raised its holding to 53.6%),number not given,number not given,"Block size heard only as "".7%""; the leading digit is cut","bulk deals, shareholding pattern",yes,Good signal for the subsidiary,medium
Packet_2026-12-15_04,wmWOwQQbWWw,🔴Top 20 Stocks Picks LIVE | Stock Market | Top 20 Stocks | Business News | Anuj Singhal | CNBC Awaaz,Holding-company value gap with IPO trigger,investing,Tata Chemicals (proxy for Tata Sons),event-driven,Buy when the stated stake value is well above the company's own market value (gap size: number not given),number not given,On a concrete Tata Sons IPO timeline,"2.53% stake; at Tata Sons value of Rs 12-18 lakh crore it is worth about Rs 30,000-45,000 crore","market cap, stake, news dates",partly,An IPO timeline would compress the gap at once,medium
Packet_2026-12-15_04,zym0D2eGuk4,कौन-से Sectors बनेंगे Market Hero? Deepan Mehta से जानिए Investment Strategy!,Input-cost fall helps margins,macro/investing,Indian companies that use metals and crude,1-4 quarters,"Prefer metal- and crude-using companies after copper, steel, aluminium and lead fall 10-25% (sector names are not in the text)",number not given,number not given,Further positive if crude slips below 80,"metal and crude prices, quarterly margins, sector indices",yes,Very good for Indian corporate earnings,medium
Packet_2026-12-15_04,zym0D2eGuk4,कौन-से Sectors बनेंगे Market Hero? Deepan Mehta से जानिए Investment Strategy!,Small/mid-cap catch-up,investing,Nifty Midcap / Smallcap vs Nifty,months,Add small/mid caps when they lag the large-cap index by 5-10% near its record high AND their earnings growth is still good,number not given,number not given,Liquidity has turned positive; Bank Nifty already at a record,"index OHLC, earnings growth by index",yes,Typical portfolios trail the index by at least 5-10%,medium
```

ALL VIDEOS DONE: 10

---

# Packet_2026-12-15_05 — Answer

**Source notes**

- Items 11-51 are news articles, not videos. Their ID is the article number in the web address.
- Video 1 is cut off at 10,000 characters.
- [analyst] marks my own arithmetic or suggestion. "Claim" is what the source said, not a verified fact.
- Some stops and targets in the Gemini notes do not appear among the article's facts. They are marked as added by the note-writer; check them before use.
- Broker calls are recorded for testing, not as advice.

### Video 1: 3 Forging Stocks Growing at 33–55%: Who Grows Fastest? | RK Forging vs Happy Forging vs Nelcast | Scientific Investing | 3Bw_ndvzDDo
Useful: YES

**A. Key points**

1. EBITDA per kg is the quality yardstick: Happy Forgings about Rs 82 (revenue about Rs 265 per kg), Ramkrishna Forgings (RKF) about 33, Nelcast about 12.
2. EBITDA margin: Happy 30-31%, RKF 18.2-18.5% (was 20-21% at peak, fell to 13.5-14%), Nelcast below 10%.
3. Q2 sales growth: RKF 55%, Nelcast 35%, Happy 33% (26% from volume, 6% from price).
4. RKF: sales about Rs 4,000 crore, capacity about 4 lakh tonnes, exports about 33%, utilisation 72% (can reach 75-80%), press lines 61%. EBITDA rose over 100% on 55% sales growth.
5. RKF guidance: Rs 8,000 crore revenue by FY29; debt from Rs 2,000 crore to 1,500 crore, saving about Rs 40 crore.
6. Happy: sales about Rs 1,500 crore; machining use rose from 77% to 90%; 70% of new capex goes to machining; data-centre parts order worth about Rs 300 crore a year, may reach 500 crore.
7. RKF was at about Rs 600 and Rs 12,000 crore market value a month earlier, and is up about 25% since.
8. Happy mix: CV 33%, farm 31%, industrial 16%, PV 12%.
9. When ROCE (19%), asset turn (1.2x) or EV/EBITDA (30x) look poor, check how much of the asset base is under 1 year old or still under construction.

**B. Rules**

**Rule 1.1: Operating-leverage turnaround in forging**

- Type: investing
- Market: Indian auto-component / forging stocks
- Timeframe: quarterly, 1-3 years
- Entry: Buy when quarterly EBITDA growth is at least about twice sales growth (example 100%+ vs 55%), margin is rising from a trough (13.5% to 18.2%) but still below the old peak (20-21%), and utilisation is below 75-80%
- Stop: number not given
- Exit: Re-rate case: FY29 EBITDA x 20 EV/EBITDA; apply a 10-20% haircut
- Conditions: Debt has peaked; management guides for further margin gains
- Data needed: quarterly results, utilisation, EV/EBITDA
- Testable: yes
- Claim: Worst case still about 15% return
- Clarity: high

**Rule 1.2: EBITDA per kg quality rank**

- Type: investing
- Market: forging and casting stocks
- Timeframe: quarterly
- Entry: Prefer the highest EBITDA per kg and the highest share of machined parts (Happy about 90% machined)
- Stop: number not given
- Exit: number not given
- Conditions: Compare only similar products
- Data needed: tonnage, EBITDA, product mix
- Testable: yes
- Claim: Happy earns 2.5x RKF and about 7x Nelcast per kg
- Clarity: high

**Rule 1.3: Pilot position then scale**

- Type: investing (position size)
- Market: stocks
- Timeframe: months
- Entry: Start at 1% of portfolio when value is available in a beaten-down stock
- Stop: About 15% loss on the position = 0.15% of portfolio
- Exit: Raise in steps to 2, 3, 4, 5% as results confirm
- Conditions: 3-4 failed pilots cost only about 0.5%
- Data needed: portfolio log
- Testable: yes
- Claim: One working bet in three is enough
- Clarity: high

**Rule 1.4: Adjust return ratios for new assets**

- Type: investing
- Market: capital-heavy companies
- Timeframe: annual
- Entry: Recalculate ROCE and asset turn after removing work in progress and assets under 1 year old
- Stop: n/a
- Exit: n/a
- Conditions: Use when ROCE looks low during heavy capex
- Data needed: annual report fixed-asset and CWIP notes
- Testable: partly
- Claim: none
- Clarity: medium

**C. Forecasts to track**

- RKF: Rs 8,000 crore sales, 20% margin, Rs 1,600 crore EBITDA by FY29 (or FY30).
- RKF: enterprise value about Rs 32,000 crore at 20x EV/EBITDA, FY29-FY30.
- RKF: second half of the year better than the first (about 50% growth in H1).

**D. Comment**

- New: EBITDA per kg plus utilisation gives a clean way to spot operating leverage early. Position rule is precise.
- Arithmetic: a 20% haircut on 32,000 is 25,600, not 27,000. The 20x multiple on peak margin is generous for a cyclical company.
- Speaker owns RKF and admits guidance fails in weak cycles. Source is cut off, so the Nelcast section is missing.

### Video 2: Ex-Dividend के दिन शेयर क्यों गिरता हैं ? | What is Record Date and Ex-Dividend Date ? | Anil Kumar Verma | 3HCYN6aK3Ro
Useful: YES

**A. Key points**

1. On the ex-dividend date the opening reference price falls by about the dividend. You must own the share before the ex-date.
2. Torrent Pharma: closed 2601.85 on 12 Feb 2021, Rs 20 dividend, ex-date 15 Feb, adjusted 2581.85, record date 16 Feb.
3. Second example (name missing): 104.10 close, 99.80 open on the ex-date.
4. Extreme case: close 985.65, dividend Rs 974, ex-date 23 Dec 2020.

**B. Rules**

**Rule 2.1: No dividend capture**

- Type: swing
- Market: Indian stocks
- Timeframe: 2 days
- Entry: Do not buy on the day before ex-date only to sell on the ex-date
- Stop: n/a
- Exit: n/a
- Conditions: Measure (cum close - ex open) / dividend and total return after tax
- Data needed: ex-dates, dividends, daily OHLC
- Testable: yes
- Claim: Selling on the ex-date loses in 99% of cases
- Clarity: high

**C. Forecasts to track**

- None.

**D. Comment**

- Correct idea. The exact date rule is out of date: the video uses T+2, while India now settles T+1, so ex-date and record date are normally the same day. Check the exchange notice.
- The "99% lose" claim ignores the dividend received. Test total return, before and after tax.
- A possible edge is in how much the price falls compared with the dividend.

### Video 3: SILVER SUPPLY SHOCK! The Deficit Nobody Is Watching | FINANCE BY JOHN AG | EGburhimZKQ
Useful: PARTLY

**A. Key points**

1. Silver Institute November update: demand exceeds supply by about 35 million ounces.
2. Recycling up about 6% to about 100 million ounces as heard (transcript may be wrong).
3. 2026 industrial demand excluding solar up about 4.5% to about 492 million ounces.
4. Total demand down about 5% (final figure cut). High prices speed up thrifting and substitution in solar.

**B. Rules**

**Rule 3.1: Silver deficit needs price confirmation**

- Type: macro
- Market: silver
- Timeframe: yearly
- Entry: Deficit year AND weekly uptrend; trend test not given by speaker (use Video 28's two weekly closes above $43 [analyst])
- Stop: number not given
- Exit: number not given
- Conditions: Solar thrifting reduces demand when price is high
- Data needed: annual supply-demand balance, weekly silver
- Testable: partly
- Claim: Deficit about 35 million ounces
- Clarity: low

**C. Forecasts to track**

- 2026 deficit of about 35 million ounces.
- 2026 industrial demand excluding solar about 492 million ounces.

**D. Comment**

- A deficit is not a buy signal by itself: total demand is also falling in the same report.
- Video 28 reports silver down 42% in 2026 and 65% from its high, so the "breakout" hint conflicts with price.
- No entry, stop or date is given.

### Video 4: Big Move Chance | Market Analysis Banknifty Sensex Nifty50 Prediction | 14 December 2026 | PRAAVEEN | M7y0RmIfHSY
Useful: PARTLY

**A. Key points**

1. For 14 December 2026: Nifty target and possible breakout level 26,000.
2. Sensex had already broken out; buyers' stops are likely below 84,200.

**B. Rules**

**Rule 4.1: Sensex breakout hold**

- Type: intraday/swing
- Market: Sensex
- Timeframe: 14 Dec 2026 session
- Entry: Long while the breakout holds
- Stop: below 84,200
- Exit: number not given
- Conditions: Price has already spent time above the breakout
- Data needed: Sensex 15-min
- Testable: partly
- Claim: none
- Clarity: low

**Rule 4.2: Nifty 26,000 test**

- Type: intraday/swing
- Market: Nifty
- Timeframe: 14 Dec 2026 session
- Entry: Long toward 26,000; a new long only on a break above it
- Stop: number not given
- Exit: 26,000 (first target)
- Conditions: none
- Data needed: Nifty 15-min
- Testable: partly
- Claim: Market may break 26,000
- Clarity: low

**C. Forecasts to track**

- Nifty to reach and break 26,000. Frame: around 14 December 2026.
- Sensex breakout valid while above 84,200.

**D. Comment**

- Only two usable levels.
- Stops gathering below 84,200 means a quick dip under it could be a stop hunt; speaker does not give a trade for that.
- No Bank Nifty number in the text although the title names it.

### Video 5: Multibagger Penny Stocks कैसे ढूंढे | How To Select Penny Stocks | Multibagger Share | Akash Prasad 03 | Nlk-gp2ofV4
Useful: YES

**A. Key points**

1. Penny-stock screen: price below Rs 100; 3-year sales growth above 10%; debt-to-equity below 1; promoter holding above 50%; pledge below 5%.
2. Avoid very small companies of Rs 10-20 crore market value. The chosen minimum value is cut from the text.
3. The list shrank from 9 to 8 to 7 to 1 company.

**B. Rules**

**Rule 5.1: Low-debt penny-stock screen**

- Type: investing
- Market: Indian small stocks priced below Rs 100
- Timeframe: yearly rebalance [analyst]
- Entry: Price < 100; 3-year sales CAGR > 10%; D/E < 1; promoter holding > 50%; pledged shares < 5%
- Stop: number not given
- Exit: number not given
- Conditions: Exclude market value of Rs 10-20 crore; add a liquidity limit [analyst]
- Data needed: fundamental database including delisted stocks
- Testable: yes
- Claim: none
- Clarity: high

**C. Forecasts to track**

- None.

**D. Comment**

- Mistake in the video: the speaker types pledge "greater than 5" although he wants less than 5%. The single company left may be the wrong one.
- Price below Rs 100 says nothing about value. Use market value instead.
- Some filters were lost in the cut text. Test with delisted companies included.

### Video 6: Ex Dividend Date, Book Closure, Record Date, Spot Date in PSX | Easy Stock Exchange | SDWY2jAoyxo
Useful: PARTLY

**A. Key points**

1. Pakistan Stock Exchange (PSX): ex-date is 2 working days before book closure starts; record date is 1 day before.
2. Last day to buy is 3 working days before book closure. Example: closure 17 March 2022, record 16, ex-date 15, last buy 14 March.
3. A 20% dividend is on face value: Rs 2 per share in the example.

**B. Rules**

**Rule 6.1: PSX book-closure date rule**

- Type: other
- Market: Pakistan stocks
- Timeframe: days
- Entry: Buy at least 3 working days before book closure
- Stop: n/a
- Exit: n/a
- Conditions: Skip holidays; T+2 settlement
- Data needed: PSX notices
- Testable: yes
- Claim: none
- Clarity: high

**C. Forecasts to track**

- None.

**D. Comment**

- Applies to Pakistan under T+2 only. Check the present PSX settlement cycle first.
- Not usable for Indian shares.
- The price-drop examples are garbled (transcript may be wrong).

### Video 7: Long Term Investment के 5 मंत्र | ये सीख लिया तो बाजार से बड़ा पैसा छापोगे | stock market classes smc | STOCK MARKET CLASSES | V8Lgr8Tljxw
Useful: PARTLY

**A. Key points**

1. Rule of 72: years to double = 72 / annual return.
2. Bank deposit at an average 5%: about 14 years. Equity at 12-14%: about 5-6 years.

**B. Rules**

**Rule 7.1: Rule of 72**

- Type: investing
- Market: any
- Timeframe: long term
- Entry: n/a
- Stop: n/a
- Exit: n/a
- Conditions: Use the return after tax and cost
- Data needed: expected return
- Testable: yes
- Claim: Indian equity returns 12-14% a year
- Clarity: high

**C. Forecasts to track**

- None.

**D. Comment**

- Basic arithmetic, not a trading edge.
- The 12-14% equity return is an assumption, and deposit tax is ignored in the 14-year figure.
- The Wipro example (96 lakh shares after bonuses) is hindsight selection.

### Video 8: Directional option selling | Hedged Option Selling | Rule based strategy | nifty option selling p9 | Neu Markets | YCDrKljgeJQ
Useful: YES

**A. Key points**

1. 1-hour Nifty chart with Keltner Channels. After a pullback into the channel, wait for a candle to CLOSE outside it.
2. Range filter: join the entry candle's extreme to the last swing point; a slope near 30 degrees is preferred. Too steep means a bounce is likely.
3. Bearish structure: buy 1 put 50 points from ATM, sell 2 puts 250 points from ATM, buy 1 put 50 points further.
4. Expiry: if the current one is near, use the next weekly.
5. Examples: entry 15 Sept 11:15, stopped 18 Sept 2:15 after being up 1.8% (about -1.5%). Entry 28 Sept 10:15, 6 October expiry, rose to about 3% and then 7%.

**B. Rules**

**Rule 8.1: Keltner pullback close - directional hedged ratio**

- Type: options
- Market: Nifty weekly options
- Timeframe: 1-hour; held several days
- Entry: After a pullback, 1-hour candle closes below the lower channel (bearish): buy 1 put ATM-50, sell 2 puts ATM-250, buy 1 put ATM-300; margin about Rs 10 lakh
- Stop: High of the entry candle; if that candle is very small, the channel high. Typical loss 1.5-2%, maximum 2.5%
- Exit: Lock most of the profit at 4%+; book at once if 7% comes quickly; trail the stop to the high of later signal candles
- Conditions: Slope about 30 degrees to the last swing; mirror with calls for bullish signals [analyst]
- Data needed: Nifty 1-hour, option chain 1-min
- Testable: yes
- Claim: 50% win rate gives about 5% net over 4 trades
- Clarity: high

**C. Forecasts to track**

- None.

**D. Comment**

- One of the better rule sets: fixed loss and a hedged structure. At expiry the strikes pay 200 points at the short strike and 150 points below it, less the cost [analyst].
- Degrees change with chart zoom. Replace with points per hour divided by ATR. Keltner length and multiplier are not given; test 20 and 1.5 or 2 [analyst].
- Only two trades are shown. At 50% wins the claim is +8% -3% = +5% over 4 trades, before costs.

### Video 9: I Backtested the ORB Breakout + Pullback Strategy (5 Years of Data) | Trading Steady | ZF8uKPqAu8M
Useful: YES

**A. Key points**

1. S&P 500, 5-year backtest, 15-minute opening range (9:30-9:45 New York).
2. Base version: 15-minute candle closes outside the range; enter at the next open. No entry after the 12:00 candle.
3. Pullback version: on the 5-minute chart, breakout of at least 1 ATR, a candle dips into the range and closes back above it, then buy the break of that candle's high.
4. Stop at the range low; target 1.5 times risk. Very small or very large ranges (by ATR) are skipped.
5. Finding: waiting for a pullback misses the strongest breakouts and the entry price is almost the same.

**B. Rules**

**Rule 9.1: 15-minute opening range breakout, close entry**

- Type: intraday
- Market: S&P 500 (test on Nifty)
- Timeframe: 15-min
- Entry: First 15-minute candle that closes above the range high; enter next open (mirror for shorts [analyst])
- Stop: range low
- Exit: 1.5 x risk (stated for the pullback version)
- Conditions: No entry after 12:00 New York; skip very small or very large ranges by ATR (limits not given)
- Data needed: 15-min OHLC, 5 years
- Testable: yes
- Claim: Consistently profitable for 6 months
- Clarity: high

**Rule 9.2: Opening range breakout with pullback**

- Type: intraday
- Market: S&P 500 (test on Nifty)
- Timeframe: 5-min
- Entry: Breakout at least 1 ATR beyond range; a later candle enters the range and closes back above; buy the break of its high
- Stop: range low
- Exit: 1.5 x risk
- Conditions: Same time and range-size filters
- Data needed: 5-min OHLC, 5 years
- Testable: yes
- Claim: Selects weaker breakouts; not better than the base version
- Clarity: high

**Rule 9.3: Strong-momentum breakout only**

- Type: intraday
- Market: S&P 500 (test on Nifty)
- Timeframe: 5/15-min
- Entry: Trade only breakouts with strong momentum (level not given; start with 1 ATR [analyst])
- Stop: range low
- Exit: 1.5 x risk [analyst]
- Conditions: Do not wait for a pullback
- Data needed: 5-min OHLC
- Testable: partly
- Claim: Best breakouts often never return to the range
- Clarity: medium

**C. Forecasts to track**

- None.

**D. Comment**

- Valuable negative result: the popular pullback entry does not add value by the speaker's test.
- The win rate, profit factor and returns are NOT in the text. "Profitable for 6 months" is an unverified claim.
- For India, test 9:15-9:30 on Nifty. ATR length and range limits must be chosen.

### Video 10: Warren Buffett Explains Berkshire Hathaways Business Model (2013) | Daily Investor Wisdom | _Gd5_sUZYpQ
Useful: NO — Only two broken fragments of a 2013 Buffett talk; no method or number.

### Video 11: KEC International shares rise 8% despite 57% fall in 2026 so far | What should investors do? Target, stop-loss | LiveMint markets (article) | 11796896170391
Useful: YES

**A. Key points**

1. KEC: 318.25; stop 288; targets 328, 348, 360+ (Kantilal Chhaganlal).
2. Down 56.86% this year, up 9.71% in one week.
3. Religare: buy, target 456. Margin recovery expected from Q4 FY27 as old low-margin contracts end.
4. Orders this year Rs 15,000 crore, including Rs 2,872 crore from PGCIL.

**B. Rules**

**Rule 11.1: KEC short-term long**

- Type: swing
- Market: KEC International
- Timeframe: days to weeks
- Entry: about 318.25
- Stop: 288
- Exit: 328 / 348 / 360+
- Conditions: positive momentum
- Data needed: daily OHLC
- Testable: yes
- Claim: Reward/risk 0.3 / 1.0 / 1.4 [analyst]
- Clarity: high

**Rule 11.2: KEC margin recovery**

- Type: investing
- Market: KEC International
- Timeframe: 6-12 months
- Entry: near 318; better after margin rises in Q4 FY27 results
- Stop: number not given
- Exit: 456
- Conditions: legacy contracts finished
- Data needed: quarterly results
- Testable: partly
- Claim: 48.6% upside
- Clarity: medium

**C. Forecasts to track**

- 328 / 348 / 360+. Frame: short term, not exact.
- 456 (Religare). Frame: not given.
- Margin recovery from Q4 FY27.

**D. Comment**

- Poor reward: risk is 30.25; rewards are 9.75, 29.75 and 41.75. The first target gives only 0.3 times risk.
- 456 is 43% above 318.25, not 48.6%; the broker used a lower price near 307.
- Long-term idea has no stop. Wait for the margin figure, not the date.

### Video 12: Japan’s senior finance ministry officials warn speculators after Yen stumbles past 161 | CNBC-TV18 market (article) | 20052637
Useful: PARTLY

**A. Key points**

1. USD/JPY above 161.70; past intervention area about 164.
2. US CPI 3.7% in November; Bank of Japan may raise to 1.5%.
3. USD/INR range 92.19-92.75.

**B. Rules**

**Rule 12.1: USD/JPY after intervention**

- Type: macro
- Market: USD/JPY
- Timeframe: days
- Entry: Short only after confirmed intervention in the 161.70-164 area
- Stop: above 164.50 (added by the note-writer, not in the article facts)
- Exit: number not given
- Conditions: Wide US-Japan rate gap works against the short
- Data needed: USD/JPY 1-hour, intervention dates
- Testable: partly
- Claim: Officials warned speculators
- Clarity: low

**Rule 12.2: USD/INR range trade**

- Type: macro
- Market: USD/INR
- Timeframe: days
- Entry: Buy near 92.19 or sell near 92.75
- Stop: 92.00 / 92.90 (added by the note-writer, not in the article facts)
- Exit: opposite side of the range
- Conditions: Softer crude helps the rupee
- Data needed: USD/INR daily
- Testable: yes
- Claim: Range later broke at 91.89 (Video 38)
- Clarity: medium

**C. Forecasts to track**

- Bank of Japan rate rise to 1.5%. Date: not given.
- Japan may intervene near 164.
- USD/INR 92.19-92.75: already broken, as Video 38 reports 91.89.

**D. Comment**

- The notes mix two opposite trades: their long USD/JPY entry has a stop ABOVE the price, which fits only a short. I rewrote it as a short after intervention.
- Buying just below an intervention zone has small upside and sudden downside.
- The USD/INR range failed within days, a good reminder to honour the stop.

### Video 13: India-US trade deal winners? 6 sectors, 50 listed companies that could become big beneficiaries | ET Markets (article) | 136749276
Useful: PARTLY

**A. Key points**

1. India-US interim trade deal announced 15 December 2026: 17% tariff on Indian goods; trade goal $500 billion by 2030.
2. Textiles and apparel: Indo Count, Pearl Global, KPR Mills, Gokaldas Exports, Trident, Arvind Fashions, Vardhman Textiles, Kitex Garments (current exports to the US about $10 billion).
3. Auto components: Sona BLW, Bharat Forge, Samvardhana Motherson, Balkrishna Industries, Rane Holdings, Sansera Engineering, Suprajit Engineering, Uno Minda (up to 43% US exposure).
4. Pharma: Gland Pharma, Aurobindo Pharma, Dr Reddy's, Glenmark Pharma, Zydus Lifesciences, Biocon, Lupin, Sun Pharma, Cipla (zero duty on generics continues; $247 billion US import market).
5. Leather and footwear: Mirza International, Superhouse, Zenith Exports, Mayur Uniquoters, Bata India, Metro Brands, Relaxo, Bhartiya International, Sarup Industries (preferential tariff).
6. Shrimp and marine: Avanti Feeds, Apex Frozen, Coastal Corp, Waterbase, Zeal Aqua, Kings Infra Ventures (US takes about 48% of India's shrimp exports; $24.9 billion US import market).
7. Gems and jewellery: Titan, Kalyan Jewellers, Goldiam International, Sky Gold, Asian Star, International Gemmological Institute, Renaissance Global, Vaibhav Global ($44 billion US import market).

**B. Rules**

**Rule 13.1: Trade-deal basket: Textiles and apparel**

- Type: investing/event
- Market: Indian stocks
- Timeframe: 5-60 trading days [analyst]
- Entry: First close after the 15 Dec 2026 announcement, only if US sales exceed 25% of revenue [analyst filter]
- Stop: number not given
- Exit: number not given
- Conditions: Indo Count, Pearl Global, KPR Mills, Gokaldas Exports, Trident, Arvind Fashions, Vardhman Textiles, Kitex Garments; current exports to the US about $10 billion
- Data needed: US revenue share, daily OHLC, Nifty
- Testable: yes
- Claim: Sector benefits from the 17% tariff deal
- Clarity: medium

**Rule 13.2: Trade-deal basket: Auto components**

- Type: investing/event
- Market: Indian stocks
- Timeframe: 5-60 trading days [analyst]
- Entry: First close after the 15 Dec 2026 announcement, only if US sales exceed 25% of revenue [analyst filter]
- Stop: number not given
- Exit: number not given
- Conditions: Sona BLW, Bharat Forge, Samvardhana Motherson, Balkrishna Industries, Rane Holdings, Sansera Engineering, Suprajit Engineering, Uno Minda; up to 43% US exposure
- Data needed: US revenue share, daily OHLC, Nifty
- Testable: yes
- Claim: Sector benefits from the 17% tariff deal
- Clarity: medium

**Rule 13.3: Trade-deal basket: Pharma**

- Type: investing/event
- Market: Indian stocks
- Timeframe: 5-60 trading days [analyst]
- Entry: First close after the 15 Dec 2026 announcement, only if US sales exceed 25% of revenue [analyst filter]
- Stop: number not given
- Exit: number not given
- Conditions: Gland Pharma, Aurobindo Pharma, Dr Reddy's, Glenmark Pharma, Zydus Lifesciences, Biocon, Lupin, Sun Pharma, Cipla; zero duty on generics continues; $247 billion US import market
- Data needed: US revenue share, daily OHLC, Nifty
- Testable: yes
- Claim: Sector benefits from the 17% tariff deal
- Clarity: medium

**Rule 13.4: Trade-deal basket: Leather and footwear**

- Type: investing/event
- Market: Indian stocks
- Timeframe: 5-60 trading days [analyst]
- Entry: First close after the 15 Dec 2026 announcement, only if US sales exceed 25% of revenue [analyst filter]
- Stop: number not given
- Exit: number not given
- Conditions: Mirza International, Superhouse, Zenith Exports, Mayur Uniquoters, Bata India, Metro Brands, Relaxo, Bhartiya International, Sarup Industries; preferential tariff
- Data needed: US revenue share, daily OHLC, Nifty
- Testable: yes
- Claim: Sector benefits from the 17% tariff deal
- Clarity: medium

**Rule 13.5: Trade-deal basket: Shrimp and marine**

- Type: investing/event
- Market: Indian stocks
- Timeframe: 5-60 trading days [analyst]
- Entry: First close after the 15 Dec 2026 announcement, only if US sales exceed 25% of revenue [analyst filter]
- Stop: number not given
- Exit: number not given
- Conditions: Avanti Feeds, Apex Frozen, Coastal Corp, Waterbase, Zeal Aqua, Kings Infra Ventures; US takes about 48% of India's shrimp exports; $24.9 billion US import market
- Data needed: US revenue share, daily OHLC, Nifty
- Testable: yes
- Claim: Sector benefits from the 17% tariff deal
- Clarity: medium

**Rule 13.6: Trade-deal basket: Gems and jewellery**

- Type: investing/event
- Market: Indian stocks
- Timeframe: 5-60 trading days [analyst]
- Entry: First close after the 15 Dec 2026 announcement, only if US sales exceed 25% of revenue [analyst filter]
- Stop: number not given
- Exit: number not given
- Conditions: Titan, Kalyan Jewellers, Goldiam International, Sky Gold, Asian Star, International Gemmological Institute, Renaissance Global, Vaibhav Global; $44 billion US import market
- Data needed: US revenue share, daily OHLC, Nifty
- Testable: yes
- Claim: Sector benefits from the 17% tariff deal
- Clarity: medium

**C. Forecasts to track**

- Sector baskets should beat Nifty after 15 December 2026. Track at 5, 20 and 60 trading days [analyst].

**D. Comment**

- Good list for an event study, but the notes give no real entry, stop or target.
- Exposure differs a lot. Names such as Bata, Relaxo, Metro Brands, Titan and Arvind Fashions sell mainly in India. Filter by US revenue share.
- Pharma only keeps its zero duty, so it has no new benefit. Much may already be in the price.

### Video 14: CMR Green Technologies share price down 20% in six months - Choice sees 39% upside potential - Check target, rationale | LiveMint markets (article) | 11797074204088
Useful: PARTLY

**A. Key points**

1. CMR Green: 195; Choice target 270 at 10x Sep-28E EV/EBITDA (now 7.8x).
2. Capacity about 615 KT in FY26 to 850 KT by FY29; capex Rs 400 crore; volume growth 15.4% a year to about 629 KT.
3. Plants beside customers supply molten metal, saving them 6-7%; 97% repeat revenue.

**B. Rules**

**Rule 14.1: CMR Green re-rating**

- Type: investing
- Market: CMR Green Technologies
- Timeframe: 12 months+ (frame not given)
- Entry: about 195
- Stop: number not given
- Exit: 270
- Conditions: Risks: aluminium price, scrap supply, auto slowdown
- Data needed: valuation, quarterly volume
- Testable: partly
- Claim: 39.6% upside
- Clarity: medium

**Rule 14.2: On-site supplier moat**

- Type: investing
- Market: industrial suppliers
- Timeframe: years
- Entry: Prefer suppliers located beside customers with repeat revenue above 95% and 6-7% customer savings
- Stop: number not given
- Exit: number not given
- Conditions: Check customer concentration [analyst]
- Data needed: annual reports
- Testable: no
- Claim: 97% repeat revenue
- Clarity: medium

**C. Forecasts to track**

- 270. Frame: not stated.
- Volume about 629 KT and capacity about 850 KT by FY29.

**D. Comment**

- 270 is 38.5% above 195, close to the 39.6% stated.
- 629 KT on 850 KT is only about 74% use, so capacity is not the limit. Demand is.
- The customer-location advantage is a useful way to judge switching cost.

### Video 15: Here's why shares of United Sprits, Radico Khaitan and other AlcoBev names fell up to 4% | CNBC-TV18 market (article) | 20037312
Useful: NO — The notes have no details beyond the title (shares fell up to 4% after a higher duty on bulk Scotch imports). Re-run to get duty rates.

### Video 16: Sharp rupee appreciation may cut IT firms' FY27 earnings by up to 13%: Report | ET Markets (article) | 136021296
Useful: PARTLY

**A. Key points**

1. A sharp rupee rise may cut Indian IT companies' FY27 earnings by up to 13% (from the title; the notes have no details).

**B. Rules**

**Rule 16.1: Strong rupee hurts IT earnings**

- Type: macro/investing
- Market: Nifty IT, USD/INR
- Timeframe: 1-4 quarters
- Entry: Underweight IT when USD/INR falls sharply (size not given; test a 3% fall in 3 months [analyst])
- Stop: number not given
- Exit: number not given
- Conditions: Larger effect on companies with less hedging
- Data needed: USD/INR, Nifty IT, EPS revisions
- Testable: yes
- Claim: FY27 earnings lower by up to 13%
- Clarity: low

**C. Forecasts to track**

- IT FY27 earnings cut of up to 13% if the rupee rise lasts.

**D. Comment**

- The notes called this useless, but the title alone holds a testable macro link.
- Needs the rupee level assumed in the report. Hedges delay the effect.
- Re-run with the full article to get company-wise numbers.

### Video 17: Gold muted as rate-hike bets weigh; US inflation report in focus | ET Markets (article) | 136744316
Useful: NO — General gold news with no level or rule in the notes. See Videos 25 and 29.

### Video 18: Indian bonds may gain as inflation undershoots, oil eases | BusinessLine markets (article) | 71816428
Useful: NO — The notes give no numbers. The same bond and inflation story is covered in Video 38.

### Video 19: India-US trade deal: 17% tariff on Indian exports — Big boost for Sensex, Nifty? Experts decode | LiveMint markets (article) | 11797300270327
Useful: YES

**A. Key points**

1. Tariffs: India 17%, Bangladesh and Indonesia 18%, Vietnam and China 20%.
2. Sensex support 84,000-84,300; breakout 85,000-85,200; hourly rising channel and bullish Supertrend.
3. Nifty resistance 26,000-26,050, then 26,150-26,200.

**B. Rules**

**Rule 19.1: Sensex buy dip**

- Type: swing
- Market: Sensex
- Timeframe: 1-hour/daily
- Entry: 84,000-84,300
- Stop: hourly close below 84,000
- Exit: 85,000-85,200 [analyst: first resistance]
- Conditions: rising hourly channel intact
- Data needed: 1-hour OHLC
- Testable: yes
- Claim: none
- Clarity: high

**Rule 19.2: Sensex breakout**

- Type: swing
- Market: Sensex
- Timeframe: 1-hour/daily
- Entry: close above 85,000-85,200
- Stop: back below 85,000 [analyst]
- Exit: number not given
- Conditions: bullish Supertrend (settings not given)
- Data needed: 1-hour OHLC
- Testable: yes
- Claim: Further upside opens
- Clarity: medium

**Rule 19.3: Nifty 26,050 breakout**

- Type: swing
- Market: Nifty
- Timeframe: 1-hour/daily
- Entry: sustained close above 26,000-26,050
- Stop: 25,950 (added by the note-writer, not in the article facts)
- Exit: 26,150-26,200
- Conditions: No aggressive longs below 26,000
- Data needed: 1-hour OHLC
- Testable: yes
- Claim: none
- Clarity: high

**Rule 19.4: Relative tariff edge**

- Type: macro/investing
- Market: Indian export stocks
- Timeframe: months
- Entry: Overweight exporters when India's tariff is lower than rivals' (17% vs 18-20%)
- Stop: number not given
- Exit: when the tariff gap closes
- Conditions: Textiles, pharma, jewellery, engineering, auto parts
- Data needed: tariff tables, sector indices
- Testable: partly
- Claim: none
- Clarity: medium

**C. Forecasts to track**

- Nifty 26,150-26,200 after a sustained break of 26,000-26,050. Frame: short term.
- Sensex higher after 85,200; no target.

**D. Comment**

- Clear levels. Nifty entry at 26,050 with a 25,950 stop risks 100 for 100-150.
- India's tariff edge is only 1-3 points, small compared with currency and cost differences.
- Many people watch 26,000, so wait for an hourly or daily close.

### Video 20: JSW Energy among 5 stocks closing above VWAP | ET Markets (article) | 136715203
Useful: NO — The VWAP scan is mentioned but stock data and the limit are missing. It is the opposite of the scan in Video 35.

### Video 21: PSU banks face downside risk if 1% ROA is tested, says Macquarie's Suresh Ganapathy | CNBC-TV18 market (article) | 20054095
Useful: YES

**A. Key points**

1. PSU banks' ROA 1.11% in H1 FY27; 9 of 12 banks above 1%.
2. Pension order: about Rs 3,524 crore a year plus arrears from March 2019, due within 3 months.
3. Expected credit loss rules from April 2027: about 120 bps hit to CET1 (CRISIL).
4. KPI Green arm to invest Rs 5,000 crore in a 20 GWh battery park.

**B. Rules**

**Rule 21.1: PSU bank 1% ROA line**

- Type: investing
- Market: PSU banks
- Timeframe: quarterly
- Entry: Hold only banks with ROA above 1.00%
- Stop: ROA below 1.00%
- Exit: Reduce or exit when bank or sector ROA slips below 1.00%
- Conditions: Adjust for pension cost and ECL
- Data needed: quarterly ROA, CET1
- Testable: yes
- Claim: Valuation and FII/DII buying depend on ROA above 1%
- Clarity: high

**Rule 21.2: KPI Green battery capex**

- Type: investing
- Market: KPI Green Energy
- Timeframe: years
- Entry: Track after execution milestones, not on the announcement
- Stop: number not given
- Exit: delay in execution
- Conditions: Rs 5,000 crore, 20 GWh
- Data needed: filings
- Testable: partly
- Claim: none
- Clarity: low

**C. Forecasts to track**

- PSU bank ROA may test 1% as pension and provision costs arrive. Watch Q3-Q4 FY27 and Q1 FY28 results.
- ECL rules start April 2027.

**D. Comment**

- A clear line in the sand with dated triggers.
- Reported ROA comes late; price will usually fall first. Use estimated ROA after pension cost. The ECL figure hits capital, not directly ROA.
- The KPI Green rule is weak: a capex announcement alone is not a reason to buy.

### Video 22: Stocks To Buy: Newly listed firm can rise 37% in 'bull case' scenario, Motilal Oswal projects | CNBC-TV18 market (article) | 20053949
Useful: NO — Only a 37% bull-case figure for Rentomojo; price, target and triggers are missing. Re-run if you want the target.

### Video 23: RBI's rupee measures dominate Malhotra's 2-year governorship | BusinessLine markets (article) | 71810479
Useful: NO — Review of the RBI governor's rupee measures; no rule or number in the notes.

### Video 24: Shalimar Paints shares: Anand Rathi, Centrum, Lakshmishree see over 20% gains | Target price, stop-loss | LiveMint markets (article) | 11797321588525
Useful: YES

**A. Key points**

1. Anand Rathi: buy 136-142, target 168, stop 125; above 20/50/200 EMA; RSI 82.95.
2. Centrum: about 139, target 165, stop 128; MACD crossover; promoter pledge released; Rs 138 crore order.
3. Lakshmishree: 12-month target 155 from about 127; EBITDA margin 9.5% in FY28.

**B. Rules**

**Rule 24.1: Shalimar base breakout**

- Type: swing
- Market: Shalimar Paints
- Timeframe: daily
- Entry: 136-142 after breakout from a long base, above 20/50/200 EMA
- Stop: 125
- Exit: 168
- Conditions: RSI 82.95
- Data needed: daily OHLC
- Testable: yes
- Claim: Over 20% gain
- Clarity: high

**Rule 24.2: Shalimar MACD + pledge release**

- Type: swing
- Market: Shalimar Paints
- Timeframe: daily
- Entry: near 139 on a bullish MACD crossover
- Stop: 128
- Exit: 165
- Conditions: Pledge fully released; order win
- Data needed: daily OHLC, pledge data
- Testable: yes
- Claim: none
- Clarity: high

**Rule 24.3: Shalimar 12-month case**

- Type: investing
- Market: Shalimar Paints
- Timeframe: 12 months
- Entry: about 127 (only 11.5% upside from 139)
- Stop: number not given
- Exit: 155
- Conditions: High risk: debt, dilution, execution
- Data needed: annual results
- Testable: partly
- Claim: FY28 EBITDA margin 9.5%
- Clarity: medium

**C. Forecasts to track**

- 168 and 165. Frame: not given.
- 155 within 12 months.

**D. Comment**

- Reward/risk: 2.1 at 139 but only 1.5 at 142 for the first call; 2.4 for the second.
- RSI 82.95 is praised here, but Videos 31 and 34 say avoid fresh buying at RSI 83-88. Test this conflict.
- FY28 revenue of Rs 25,000 crore is almost certainly wrong for this company (source may be wrong).

### Video 25: Gold Silver Rate Today Live: MCX Gold slips Rs 400/10g, silver drops Rs 1,200/kg as Fed signals further rate hikes | ET Markets (article) | 136610037
Useful: PARTLY

**A. Key points**

1. After the December 2026 Fed rate rise, MCX gold fell Rs 400 per 10 g and silver Rs 1,200 per kg.
2. US CPI is the next trigger. Gold ETFs in India took in $1 billion in November.
3. Multi-asset funds beat gold and silver ETFs in 2026.

**B. Rules**

**Rule 25.1: Short gold/silver after hawkish Fed rise**

- Type: futures
- Market: MCX gold, silver
- Timeframe: days
- Entry: Open after a rate rise with more rises signalled
- Stop: above the Fed-day swing high
- Exit: at the next US CPI release
- Conditions: Skip if the dots are softer than expected [analyst]
- Data needed: Fed dates, CPI dates, MCX data
- Testable: yes
- Claim: Near-term downside pressure
- Clarity: high

**Rule 25.2: Multi-asset fund over metal ETF**

- Type: investing
- Market: Indian mutual funds
- Timeframe: long term SIP
- Entry: Regular SIP in multi-asset funds
- Stop: number not given
- Exit: at the goal
- Conditions: none
- Data needed: fund and ETF NAV, 10+ years
- Testable: yes
- Claim: Multi-asset funds outperformed in 2026
- Clarity: medium

**C. Forecasts to track**

- Gold direction depends on the next US CPI. A cooler figure helps; a hotter one hurts.

**D. Comment**

- Event rule is testable across past Fed meetings. The first move is already done at the open, so test entry at that open.
- Multi-asset funds winning in one year when silver crashed proves little.
- Packet 04 had a Gold Mini buy on dips before the Fed; this is the opposite view.

### Video 26: Gold imports may shift to unofficial channels despite 40% fall in official imports: Kotak report | BusinessLine markets (article) | 71817011
Useful: PARTLY

**A. Key points**

1. Import duty 15%. Unofficial gold imports about 50 tonnes ($6 billion) in Q3 2026.
2. Official imports down 40% to $25 billion in the first 7 months of FY27.
3. Kotak suggests raising GST from 3% to high single digits.

**B. Rules**

**Rule 26.1: Do not read high-duty import falls as weak demand**

- Type: macro
- Market: gold, jewellery stocks
- Timeframe: months
- Entry: n/a
- Stop: n/a
- Exit: n/a
- Conditions: Import duty high (15%)
- Data needed: import data, duty history
- Testable: partly
- Claim: Demand dips, then rebounds when duty normalises
- Clarity: low

**C. Forecasts to track**

- Possible GST rise on gold from 3%. Date: not given; it is only a broker's suggestion.

**D. Comment**

- Useful warning for reading import data, not a trade.
- Any duty cut would shift demand back to official channels and organised jewellers.
- No duty level is given at which smuggling starts.

### Video 27: Dynacons Systems and Solutions secures ₹122 crore BHEL project for digital workplace services | CNBC-TV18 market (article) | 20054347
Useful: NO — Order news only (Rs 122 crore from BHEL); no rule.

### Video 28: Silver price forecast: White metal tanks 42% in 2026 YTD, worst annual fall since 1981; can silver rate recover in 2027? | LiveMint markets (article) | 11797322082214
Useful: YES

**A. Key points**

1. Silver: $121.64 record (January 2026) to $42.58 in December, down 65%. MCX: 4,20,048 to 1,48,409, down 64.67%.
2. Support $37-39.50 (PL Capital). Trend signal: two weekly closes in a row above $43.
3. 61.8% retracement and trendline at $41.67-41.72.
4. Expected range: Rs 1,46,000-1,90,000 ($42-54).

**B. Rules**

**Rule 28.1: Silver two weekly closes**

- Type: swing/positional
- Market: spot silver
- Timeframe: weekly
- Entry: Two consecutive positive weekly closes above $43
- Stop: weekly close below $37 (added by the note-writer, not in the article facts)
- Exit: $54 or trailing
- Conditions: A test of $37-39.50 first is the note-writer's version; the source needs only the closes
- Data needed: weekly OHLC
- Testable: yes
- Claim: Early sign of stabilisation
- Clarity: high

**Rule 28.2: Silver 61.8% support**

- Type: swing
- Market: spot silver
- Timeframe: daily
- Entry: $41.67-41.72 if the band holds
- Stop: below $41.50 (added by the note-writer, not in the article facts)
- Exit: number not given
- Conditions: rising long-term trendline
- Data needed: daily OHLC
- Testable: yes
- Claim: none
- Clarity: medium

**Rule 28.3: MCX silver range**

- Type: futures
- Market: MCX silver
- Timeframe: weeks
- Entry: near 1,46,000
- Stop: below 1,44,000 (added by the note-writer, not in the article facts)
- Exit: 1,90,000
- Conditions: range must hold; downtrend is still strong
- Data needed: daily OHLC
- Testable: yes
- Claim: Range 1,46,000-1,90,000
- Clarity: medium

**C. Forecasts to track**

- Silver range $42-54 / Rs 1,46,000-1,90,000. Frame: not given (2027 outlook).
- Trend stabilises after two weekly closes above $43.

**D. Comment**

- The two-weekly-close rule is best: exact and patient. It needs both positive AND above $43.
- The $41.50 stop is only about $0.20 away, too tight for silver. The Rs 2,000 stop in the range trade gives a 22:1 ratio, which is not realistic.
- These stops were added by the note-writer.

### Video 29: Gold, silver prices today, 10 Dec 2026: MCX gold, silver rates in India dips after US Fed meet, hawkish 2027 dot print | LiveMint markets (article) | 11796872873441
Useful: YES

**A. Key points**

1. 10 December 2026: Fed rate 4-4.25%; two more rises signalled for 2027; January rise odds about 70%.
2. MCX gold 1,29,701; support 1,26,000 and 1,22,800; resistance 1,32,000 and 1,35,500.
3. MCX silver 1,60,223; support 1,52,000 and 1,46,000; resistance 1,68,000 and 1,77,000.
4. 2027 core PCE forecast raised to 2.7% from 2.5%; about 50 bps of cuts in 2028.

**B. Rules**

**Rule 29.1: MCX gold levels**

- Type: futures
- Market: MCX gold
- Timeframe: days to weeks
- Entry: near 1,26,000 or 1,22,800; or breakout above 1,32,000
- Stop: below the support used (distance not given)
- Exit: 1,32,000 / 1,35,500
- Conditions: US CPI is the trigger; staggered entries
- Data needed: MCX daily
- Testable: yes
- Claim: none
- Clarity: medium

**Rule 29.2: MCX silver levels**

- Type: futures
- Market: MCX silver
- Timeframe: days to weeks
- Entry: near 1,52,000 or 1,46,000
- Stop: below the support used (distance not given)
- Exit: 1,68,000 / 1,77,000
- Conditions: US CPI is the trigger
- Data needed: MCX daily
- Testable: yes
- Claim: First support probably broken (Video 28)
- Clarity: medium

**C. Forecasts to track**

- Fed: two rises in 2027; about 50 bps cuts in 2028.
- Gold and silver levels above, from 10 December 2026.

**D. Comment**

- Easy to test as plain support and resistance, but no stop distance is given.
- Silver's 1,52,000 support seems to have failed already: Video 28 quotes 1,48,409.
- Check that both prices are from the same contract month.

### Video 30: Concurrent Gainers: These 13 stocks gained for 5 days in a row, all rose over 27% | ET Markets (article) | 136047969
Useful: NO — Says 13 stocks rose over 27% in 5 days but the names are missing. A 5-day winning-streak test could be run separately.

### Video 31: Quick Heal shares jump 10% today, 81% in 1 month: Is the cybersecurity stock still worth buying after a massive rally? | LiveMint markets (article) | 11797309354559
Useful: YES

**A. Key points**

1. Quick Heal: up 81% in a month; broke a 140-160 base; RSI about 88; 52-week high 285.20.
2. View 1: do not chase; buy a pullback at 225-235.
3. View 2: above 284, target 298, stop 228.

**B. Rules**

**Rule 31.1: Quick Heal breakout**

- Type: swing
- Market: Quick Heal
- Timeframe: daily
- Entry: sustained above 284
- Stop: 228
- Exit: 298
- Conditions: RSI about 88
- Data needed: daily OHLC
- Testable: yes
- Claim: Reward/risk 0.25 [analyst]
- Clarity: high

**Rule 31.2: Overbought pullback entry**

- Type: swing
- Market: stocks after a vertical rise
- Timeframe: daily
- Entry: If 1-month gain > 80% and RSI near 88, do not buy; wait for old support (Quick Heal: 225-235)
- Stop: daily close below 225
- Exit: 280-285
- Conditions: Pullback or sideways base must form
- Data needed: daily OHLC
- Testable: yes
- Claim: none
- Clarity: high

**Rule 31.3: Cybersecurity theme**

- Type: investing
- Market: Indian cybersecurity stocks
- Timeframe: years
- Entry: Base breakout or pullback
- Stop: number not given
- Exit: growth slows
- Conditions: AI and quantum threats raise spending
- Data needed: order book, revenue
- Testable: no
- Claim: none
- Clarity: low

**C. Forecasts to track**

- 298 after a sustained move above 284. Frame: not given.
- Pullback to 225-235. Frame: not given.

**D. Comment**

- The breakout trade is bad: risk 56 for reward 14 (0.25 times).
- The pullback trade is far better: entry 230 targets 280-285. A stop just under 225 is tight, so use a daily close.
- The quantum and AI theme has no number.

### Video 32: Stocks To Buy: Macquarie 'double upgrades' two hospital stocks for up to 37% upside | CNBC-TV18 market (article) | 20038280
Useful: YES

**A. Key points**

1. Macquarie moved both stocks from Underperform to Outperform.
2. Max Healthcare target 825 to 1,450 (37% upside); revenue growth 20% and EBITDA 22% a year, FY26-FY29.
3. Apollo target 6,230 to 10,500 (20% upside).

**B. Rules**

**Rule 32.1: Double upgrade drift**

- Type: investing/event
- Market: Indian large stocks
- Timeframe: 1-6 months [analyst]
- Entry: Next open after a broker moves a stock two steps, Underperform to Outperform
- Stop: number not given
- Exit: broker target: Max 1,450; Apollo 10,500
- Conditions: Implied prices at the time about 1,058 and 8,750 [analyst]
- Data needed: broker rating history, daily OHLC
- Testable: yes
- Claim: 37% and 20% upside
- Clarity: high

**Rule 32.2: Hospital capacity cycle**

- Type: investing
- Market: hospital stocks
- Timeframe: 1-3 years
- Entry: Buy when estimates stop falling, valuations have eased and new beds fill quickly
- Stop: new beds fail to fill
- Exit: peak valuation or wider drug price caps
- Conditions: Watch share of institutional patients
- Data needed: occupancy, EPS revisions
- Testable: partly
- Claim: Estimates have bottomed
- Clarity: medium

**C. Forecasts to track**

- Max 1,450 and Apollo 10,500. Frame: not stated (broker targets are often 12 months).

**D. Comment**

- The double upgrade is a good event to test across all brokers: returns after 1, 3 and 6 months.
- A jump from 825 to 1,450 shows how much broker targets follow price.
- The stops in the notes are business events, not price levels.

### Video 33: 11:11 | US Fed hikes rates, India-EU FTA, Modi-Carney meet, Nvidia at SEC and more | CNBC-TV18 market (article) | 20051815
Useful: PARTLY

**A. Key points**

1. Broadcom Q4 revenue up 97% to $35.44 billion; stock up over 4% after hours.
2. Fed raised 25 bps to 4-4.25%; two more rises projected for 2027.
3. Goldman: S&P 500 up about 1% IF the 2027 median dot showed one rise.
4. Fibe IPO 10-14 December; Rs 424.3 crore from anchors. India-EU trade deal cleared for signing.

**B. Rules**

**Rule 33.1: Post-earnings drift**

- Type: swing
- Market: large stocks (example Broadcom)
- Timeframe: days to weeks
- Entry: Next open after revenue and guidance both beat
- Stop: number not given
- Exit: number not given
- Conditions: Very high growth (97%)
- Data needed: earnings surprise, daily OHLC
- Testable: yes
- Claim: +4% after hours
- Clarity: medium

**Rule 33.2: One-rise dot plot**

- Type: macro
- Market: S&P 500
- Timeframe: 1 day
- Entry: Long if the next-year median dot shows exactly one rise
- Stop: number not given
- Exit: about +1%
- Conditions: Condition failed in December 2026
- Data needed: dot plots, S&P 1-min
- Testable: yes
- Claim: About 1% rise
- Clarity: medium

**Rule 33.3: IPO with anchor book**

- Type: investing
- Market: Fibe IPO
- Timeframe: 10-14 Dec 2026
- Entry: Apply in the window
- Stop: number not given
- Exit: listing day or later
- Conditions: Anchor Rs 424.3 crore; valuation not given
- Data needed: anchor lists, listing returns
- Testable: yes
- Claim: none
- Clarity: low

**Rule 33.4: India-EU trade deal**

- Type: macro/investing
- Market: Indian exporters
- Timeframe: months
- Entry: On formal signing
- Stop: number not given
- Exit: number not given
- Conditions: Engineering, manufacturing, consumer goods
- Data needed: tariff lists, sector indices
- Testable: partly
- Claim: none
- Clarity: low

**C. Forecasts to track**

- Fed: two rises in 2027, possibly a third.
- India-EU deal signing around the 16 December 2026 visit.

**D. Comment**

- The Goldman condition was NOT met: the dots showed two rises, not one. Do not count it as a live trade.
- The Broadcom idea is post-earnings drift, worth testing on many stocks.
- An anchor book alone is a weak reason to apply. The Fibe window has closed.

### Video 34: Small-cap textile stock Trident shares jump 19% in 2 sessions, just 7% away from 52-week high: Will the rally continue? | LiveMint markets (article) | 11796883199910
Useful: YES

**A. Key points**

1. Trident: high 28.56; four EMAs (20/50/100/200) packed between 23.57 and 24.53.
2. Breakout zone 25.50-26.00; target 30.50-30.94; support 23.50-24.50.
3. RSI 83.16-83.60; heavy turnover. Second analyst: no fresh buying, book part, trail at 25.50-26.00.

**B. Rules**

**Rule 34.1: EMA cluster breakout**

- Type: swing
- Market: Trident (scan all stocks)
- Timeframe: daily
- Entry: 20/50/100/200 EMA within a narrow band (23.57-24.53, about 4%); price holds above 25.50-26.00
- Stop: 23.50-24.50
- Exit: 30.50-30.94
- Conditions: High turnover
- Data needed: daily OHLCV
- Testable: yes
- Claim: none
- Clarity: high

**Rule 34.2: RSI above 83 - no fresh buy**

- Type: swing
- Market: stocks
- Timeframe: daily
- Entry: No new long if RSI > 83 after a >11% day on high volume
- Stop: trail at breakout zone (25.50-26.00)
- Exit: book part at once; rest at 30.50-30.94
- Conditions: Above 10/20/100 DEMA and Ichimoku cloud
- Data needed: daily OHLCV
- Testable: yes
- Claim: none
- Clarity: high

**Rule 34.3: US patent catalyst**

- Type: investing
- Market: textile exporters
- Timeframe: months
- Entry: Track after a US patent for a key export product
- Stop: number not given
- Exit: number not given
- Conditions: Revenue from the product must be meaningful [analyst]
- Data needed: patent dates
- Testable: no
- Claim: none
- Clarity: low

**C. Forecasts to track**

- 30.50-30.94. Frame: not given.

**D. Comment**

- The tight EMA cluster then breakout is a good scan idea. From 26 with a 23.50 stop, reward is about 1.8-2 times risk; from 28.50 it is poor.
- RSI above 83 as "avoid" needs proof, since strong trends stay overbought.
- The gain is described as 2 sessions in the title and 4 in the notes.

### Video 35: Central Bank of India among 3 stocks close crossing below VWAP | ET Markets (article) | 136745812
Useful: YES

**A. Key points**

1. Scan: Nifty 500 stocks closing more than 2% below the day's VWAP.
2. 14 December 2026: EIH 369.85 vs 379.09; Central Bank 34.22 vs 35.03; FACT 794 vs 810.43.

**B. Rules**

**Rule 35.1: Close 2% below VWAP**

- Type: swing
- Market: Nifty 500
- Timeframe: daily
- Entry: Exit or avoid longs (short via futures only as a test) when close < VWAP x 0.98
- Stop: number not given
- Exit: test 1, 3, 5, 10 days [analyst]
- Conditions: Gaps: -2.4%, -2.3%, -2.0%
- Data needed: intraday VWAP, daily OHLC
- Testable: yes
- Claim: Shows weakness
- Clarity: high

**C. Forecasts to track**

- These three names: check weakness over the next 5-10 sessions from 14 December 2026 [analyst frame].

**D. Comment**

- Simple and easy to backtest. A weak close may lead to more selling OR a next-day bounce; test both.
- The article only says weakness; "short" was added by the note-writer.
- Remove result days and ex-dividend days.

### Video 36: Go Digit General Insurance faces ₹204 crore arbitration claim from Girnar Insurance Brokers | CNBC-TV18 market (article) | 20053117
Useful: NO — Legal news only (Rs 204 crore claim); no rule.

### Video 37: Graphite India among 4 stocks closing below VWAP | ET Markets (article) | 136642038
Useful: YES

**A. Key points**

1. Same scan on 10 December 2026: Elecon Engineering, Samvardhana Motherson, Graphite India, Aditya Infotech.

**B. Rules**

**Rule 37.1: Close 2% below VWAP (duplicate of Video 35)**

- Type: swing
- Market: Nifty 500
- Timeframe: daily
- Entry: close < VWAP x 0.98
- Stop: number not given
- Exit: number not given
- Conditions: Duplicate rule
- Data needed: intraday VWAP, daily OHLC
- Testable: yes
- Claim: none
- Clarity: high

**C. Forecasts to track**

- These four names from 10 December 2026, same test.

**D. Comment**

- Duplicate of Video 35 with different stocks.
- Adds four more sample trades. No prices are given.

### Video 38: Indian benchmark bond yield drops to 3-week low on easing oil, Treasury yields | ET Markets (article) | 136746786
Useful: YES

**A. Key points**

1. 10-year bond (6.94% 2036) yield 7.1845%, from 7.2050%.
2. November CPI 6.17% vs 6.3% forecast (October 6.09%).
3. Brent below $85; rupee 91.89; US 10-year about 4.85%.
4. Market now expects a 25 bps RBI rise, not 50.

**B. Rules**

**Rule 38.1: CPI below forecast + Brent < $85 = long bonds**

- Type: macro
- Market: India 10-year G-Sec
- Timeframe: days to weeks
- Entry: CPI print below consensus (6.17 vs 6.30) while Brent is below $85
- Stop: Brent above $88 (added by the note-writer, not in the article facts)
- Exit: yield 7.15-7.18% (added by the note-writer, not in the article facts) or before the RBI meeting
- Conditions: US 10-year stable near 4.85%
- Data needed: CPI vs consensus, yields, Brent
- Testable: yes
- Claim: Yield fell 2 bps that day
- Clarity: high

**Rule 38.2: Rupee up on US trade deal**

- Type: macro
- Market: USD/INR
- Timeframe: days
- Entry: Short USD/INR on a signed large trade deal
- Stop: pre-announcement USD/INR high
- Exit: 91.89 was the level already reached
- Conditions: One-time event; small sample
- Data needed: USD/INR intraday
- Testable: partly
- Claim: Rupee at a 2-week high
- Clarity: medium

**C. Forecasts to track**

- RBI rise of 25 bps rather than 50. Date: next policy, not stated.
- 10-year yield toward 7.15-7.18% (added by the note-writer, not in the article facts).

**D. Comment**

- Good two-factor rule: inflation surprise plus oil. Inflation is still rising, only less than feared.
- The notes' stop uses a CPI revision, which is not practical. Use a yield level.
- The $88 oil stop and yield target are not in the source facts.

### Video 39: Gold vs oil vs Dollar in 2026: How Iran war upended forecasts and reshaped global markets for investors worldwide | LiveMint markets (article) | 11797259886027
Useful: NO — Review of oil, gold and the dollar in 2026; the notes hold no numbers.

### Video 40: 137% up in 3 years! Multibagger jewellery stock jumps 8% despite Sensex, Nifty 50 fall | Here's why, target, stop-loss | LiveMint markets (article) | 11797317169708
Useful: YES

**A. Key points**

1. Goldiam up over 8% on the trade deal, RSI 57.06.
2. Above 20-EMA 290.40 and 50-EMA 300.78; below 100-EMA 309.67 and 200-EMA 307.68.
3. Buy only above 332.

**B. Rules**

**Rule 40.1: Goldiam 332 breakout**

- Type: swing
- Market: Goldiam International
- Timeframe: daily
- Entry: daily close above 332
- Stop: number not given
- Exit: number not given
- Conditions: No buying while below 100 and 200 EMA
- Data needed: daily OHLC
- Testable: yes
- Claim: none
- Clarity: high

**Rule 40.2: Jewellery exporters on trade deal (duplicate of Video 13)**

- Type: investing/event
- Market: Goldiam, Vaibhav Global, Renaissance Global
- Timeframe: weeks
- Entry: on the announcement
- Stop: number not given
- Exit: number not given
- Conditions: $44 billion US market
- Data needed: daily OHLC
- Testable: partly
- Claim: none
- Clarity: low

**C. Forecasts to track**

- Trend change above 332. Target: not given.

**D. Comment**

- Sound patience rule: good news, but the long-term trend is still down.
- No stop. The 50-EMA near 301 is a natural test stop [analyst].
- The news rule repeats Video 13.

### Video 41: 26% up in 2026! Small-cap multibagger textile stock hits 52-week high on India-Canada trade deal | Check share returns | LiveMint markets (article) | 11797239748242
Useful: PARTLY

**A. Key points**

1. India-Canada deal: tariffs up to 18% on textiles end from the start date; 97.77% of tariff lines, 99.64% of trade value.
2. Trade goal $17.4 billion to $50 billion by 2030.
3. Names: Gokaldas Exports, Kitex Garments, Arvind, Indo Count.

**B. Rules**

**Rule 41.1: Tariff-to-zero textile basket**

- Type: investing/event
- Market: Gokaldas Exports, Kitex Garments, Arvind, Indo Count
- Timeframe: months
- Entry: Conclusion date and implementation date, tested separately [analyst]
- Stop: number not given
- Exit: when tariff benefits are complete
- Conditions: Tariff falls from up to 18% to 0
- Data needed: daily OHLC, Canada revenue share
- Testable: yes
- Claim: none
- Clarity: medium

**C. Forecasts to track**

- Bilateral trade $50 billion by 2030.

**D. Comment**

- Stronger than the US deal per unit (18% to zero), but Canada is a small market.
- Talks concluding is not the same as the deal starting. Test both dates.
- Gokaldas was already at a 52-week high.

### Video 42: Sensex Today | Stock Market Live Updates: Nifty slips below 25,650 again; Swiggy surges 10% | CNBC-TV18 market (article) | 20052588
Useful: YES

**A. Key points**

1. 11 December 2026: Nifty 25,922 (+202), Sensex 84,605 (+765).
2. Swiggy: buy dip 209, target 235, stop 192, after very high volume.
3. Brent fell over 4%; IndiGo rose 3%. PI Industries fell 10% after partner Kumiai's weak outlook.
4. Crompton up 4-5% on industrial motors. EAAA target 2,550, bull case 3,400. BHEL order Rs 2,000-2,500 crore.

**B. Rules**

**Rule 42.1: Swiggy dip buy**

- Type: swing
- Market: Swiggy
- Timeframe: days
- Entry: 209
- Stop: 192
- Exit: 235
- Conditions: Very high volume day
- Data needed: daily OHLCV
- Testable: yes
- Claim: none
- Clarity: high

**Rule 42.2: Crude shock aviation long**

- Type: intraday/swing
- Market: InterGlobe Aviation
- Timeframe: intraday to days
- Entry: Brent down more than 4% in a day
- Stop: number not given
- Exit: test same-day close, 1, 5 days [analyst]
- Conditions: Exclude demand-crash days [analyst]
- Data needed: Brent and IndiGo 15-min
- Testable: yes
- Claim: IndiGo +3% that day
- Clarity: high

**Rule 42.3: Partner guidance warning**

- Type: swing
- Market: agrochemicals (PI Industries - Kumiai)
- Timeframe: daily
- Entry: Exit when a key global partner gives a weak outlook
- Stop: number not given
- Exit: number not given
- Conditions: Depends on customer concentration
- Data needed: partner results dates
- Testable: partly
- Claim: PI fell 10%
- Clarity: medium

**Rule 42.4: Supply-chain-owning platforms**

- Type: investing
- Market: new-age stocks (Eternal, Urban Company)
- Timeframe: years
- Entry: Prefer deep supply-chain control over pure intermediaries
- Stop: number not given
- Exit: number not given
- Conditions: When funding is tight
- Data needed: annual reports
- Testable: no
- Claim: none
- Clarity: low

**Rule 42.5: EAAA broker target (see Video 43)**

- Type: investing
- Market: EAAA India Alternatives
- Timeframe: not given
- Entry: market price at initiation
- Stop: number not given
- Exit: 2,550 base / 3,400 bull
- Conditions: none
- Data needed: daily OHLC
- Testable: yes
- Claim: none
- Clarity: medium

**Rule 42.6: New industrial segment entry**

- Type: investing
- Market: Crompton Greaves
- Timeframe: months
- Entry: announcement day
- Stop: number not given
- Exit: number not given
- Conditions: Industrial motors
- Data needed: segment sales
- Testable: partly
- Claim: +4-5% that day
- Clarity: low

**C. Forecasts to track**

- Swiggy 235. Frame: not given.
- EAAA 2,550 base, 3,400 bull. Frame: not given.

**D. Comment**

- Brent -4% then IndiGo is a clean test; it supports the IndiGo trade in Packet 04.
- Swiggy reward/risk is 1.5. The PI rule works as a warning, but after a 10% lock you may not be able to exit.
- Business-model and product-launch ideas have no numbers.

### Video 43: 35% upside potential! Motilal Oswal initiates coverage on newly listed stock with ₹2,550 target; should you buy? | LiveMint markets (article) | 11797266181252
Useful: PARTLY

**A. Key points**

1. EAAA 1,894; target 2,550 (about 35%).
2. Fee-paying assets Rs 49,200 crore to 92,900 crore by FY29; fees 130-140 bps; about 70% recurring; PAT yield 65-70 bps.
3. Carry pool to about Rs 620 crore by FY29. India alternatives 3.9% of GDP vs 31% in the US.

**B. Rules**

**Rule 43.1: EAAA sum-of-parts buy**

- Type: investing
- Market: EAAA India Alternatives
- Timeframe: not given
- Entry: about 1,894
- Stop: number not given
- Exit: 2,550
- Conditions: 77% of fee assets from repeat clients
- Data needed: quarterly fee assets
- Testable: yes
- Claim: 35% upside
- Clarity: medium

**Rule 43.2: Alternative asset managers theme**

- Type: investing
- Market: Indian alternative managers
- Timeframe: years
- Entry: Accumulate scaled multi-strategy managers
- Stop: number not given
- Exit: number not given
- Conditions: Private credit 0.6% and real assets 0.8% of GDP
- Data needed: industry AUM
- Testable: no
- Claim: none
- Clarity: low

**C. Forecasts to track**

- 2,550. Frame: not given.
- Fee-paying assets Rs 92,900 crore by FY29.

**D. Comment**

- Growth to 92,900 over 3 full years is about 24% a year; the stated 28% fits a shorter period. Check the base date.
- Carry income is uneven and should get a lower multiple.
- Comparing India and US share of GDP does not show when growth will come.

### Video 44: Govt benchmark bond yield drops to 3-week low on easing oil, Treasury yields | BusinessLine markets (article) | 71816563
Useful: YES

**A. Key points**

1. Same news as Video 38: yield 7.1845%, Brent below $85, CPI 6.17% vs 6.3%, rupee 91.89.
2. 2-year OIS 6.4075%, 5-year OIS 6.4050%.

**B. Rules**

**Rule 44.1: Brent < $85 + US 10-year near 4.85% = long G-Sec (duplicate of Video 38)**

- Type: macro
- Market: India 10-year G-Sec
- Timeframe: days to weeks
- Entry: Brent below $85 and US 10-year stable near 4.85%
- Stop: yield above 7.21% (added by the note-writer, not in the article facts)
- Exit: Brent above $88 (added by the note-writer, not in the article facts)
- Conditions: Duplicate
- Data needed: yields, Brent
- Testable: yes
- Claim: none
- Clarity: medium

**Rule 44.2: Rupee on trade deal (duplicate of Video 38)**

- Type: macro
- Market: USD/INR
- Timeframe: days
- Entry: after the signed deal
- Stop: pre-announcement high
- Exit: number not given
- Conditions: Duplicate
- Data needed: USD/INR
- Testable: partly
- Claim: none
- Clarity: low

**C. Forecasts to track**

- Same as Video 38.

**D. Comment**

- Duplicate of Video 38; count it once.
- The 7.21% stop is only about 2.5 bps from entry, inside normal daily noise.
- Equal 2-year and 5-year OIS shows a flat curve.

### Video 45: Sebi weighs rules for pre-IPO trading platform to ensure they don't become substitute for listing | ET Markets (article) | 136729115
Useful: NO — Regulation news on a pre-IPO platform; no rule.

### Video 46: Swiggy among 4 Nifty 500 stocks showing RSI trending up | ET Markets (article) | 136641911
Useful: YES

**A. Key points**

1. Scan: Nifty 500 stock gains over 4% AND RSI crosses above 50.
2. 11 December 2026: Capri Global 239.97 (RSI 49.43 to 58.59); KEC 318.25 (37.74 to 54.87); Swiggy 192.8 (45.35 to 53.46); Aavas 1,120.7 (34.46 to 53.36).

**B. Rules**

**Rule 46.1: RSI 50 cross with 4% gain**

- Type: swing
- Market: Nifty 500
- Timeframe: daily
- Entry: Close up > 4% and RSI(14 assumed) crosses above 50
- Stop: number not given
- Exit: test 5, 10, 20 days; or RSI back below 50 [analyst]
- Conditions: Split tests: previous RSI below 40 vs 45-50
- Data needed: daily OHLC
- Testable: yes
- Claim: Momentum is strengthening
- Clarity: high

**Rule 46.2: Capri Global scan trade**

- Type: swing
- Market: Capri Global Capital
- Timeframe: daily
- Entry: 239.97
- Stop: number not given
- Exit: number not given
- Conditions: RSI 49.43 to 58.59
- Data needed: daily OHLC
- Testable: yes
- Claim: none
- Clarity: medium

**Rule 46.3: Aavas scan trade**

- Type: swing
- Market: Aavas Financiers
- Timeframe: daily
- Entry: 1,120.70
- Stop: number not given
- Exit: number not given
- Conditions: RSI 34.46 to 53.36
- Data needed: daily OHLC
- Testable: yes
- Claim: none
- Clarity: medium

**C. Forecasts to track**

- These four names: check 5, 10 and 20 sessions from 11 December 2026 [analyst frame].

**D. Comment**

- Very easy to backtest. Aavas and KEC, with RSI jumping from the 30s, are sharper reversals than Capri.
- The Swiggy price of 192.8 matches the day's low area in Video 42, so prices or dates may be one day old.
- RSI length is not stated; use 14.

### Video 47: Trident shares jump 8% after India-US trade deal media reports: Will rally continue? Check analyst views, key levels | LiveMint markets (article) | 11797308007946
Useful: YES

**A. Key points**

1. Trident: resistance 28.50-29.00; support 24.50 (200-day EMA); RSI 69.17.
2. Buy above 28.62 with volume; stop 24.50; target 30.57.

**B. Rules**

**Rule 47.1: Trident 28.62 breakout**

- Type: swing
- Market: Trident
- Timeframe: daily
- Entry: above 28.62 on high volume
- Stop: below 24.50
- Exit: 30.57
- Conditions: RSI above 69; above 20/50/100/200 EMA
- Data needed: daily OHLCV
- Testable: yes
- Claim: Reward/risk 0.47 [analyst]
- Clarity: high

**Rule 47.2: Textile tariff edge (duplicate of Video 19)**

- Type: macro/investing
- Market: Trident, Gokaldas Exports, Welspun Living
- Timeframe: months
- Entry: on confirmed deal news
- Stop: number not given
- Exit: number not given
- Conditions: 17% vs 18-20%
- Data needed: sector data
- Testable: partly
- Claim: none
- Clarity: low

**C. Forecasts to track**

- 30.57. Frame: not given.

**D. Comment**

- Poor trade: risk 4.12 for reward 1.95 (0.47 times).
- A tighter stop near 27 would be needed to make sense [analyst].
- The tariff rule repeats Videos 13 and 19.

### Video 48: Motilal Oswal sees 56% upside on this technical textile stock- up 13% from its IPO price - Do you own? Check target | LiveMint markets (article) | 11797086403311
Useful: NO — Broker target on Lohia Corp (56% upside, up 13% from IPO price), but the target price is missing. Re-run to get it.

### Video 49: Indian bonds lose steam ahead of new 10-year supply | ET Markets (article) | 136611609
Useful: YES

**A. Key points**

1. 10-year yield rose to 7.259% before a Rs 34,000 crore auction of a new 10-year bond.
2. This happened even though US yields fell overnight.
3. OIS: 6.66% (1-year), 6.5475% (2-year), 6.55% (5-year).
4. ADB $500 million credit-support facility for infrastructure bonds.

**B. Rules**

**Rule 49.1: Pre-auction bond short**

- Type: macro
- Market: India 10-year G-Sec / futures
- Timeframe: 1-3 days
- Entry: Reduce duration or short before a large new 10-year auction, yield 7.23-7.24% (added by the note-writer, not in the article facts)
- Stop: yield below 7.22% (added by the note-writer, not in the article facts)
- Exit: after the auction cut-off, or 7.26%+ (added by the note-writer, not in the article facts)
- Conditions: Auction size about Rs 34,000 crore; tight liquidity
- Data needed: RBI auction calendar, yields
- Testable: yes
- Claim: Yields rise before supply
- Clarity: high

**Rule 49.2: ADB-backed infrastructure bonds**

- Type: investing
- Market: Indian infrastructure bonds
- Timeframe: to maturity
- Entry: Buy credit-enhanced issues after approval
- Stop: rating downgrade
- Exit: spread narrows (size not given)
- Conditions: $500 million facility
- Data needed: bond spreads, ratings
- Testable: partly
- Claim: none
- Clarity: low

**C. Forecasts to track**

- At least another 50 bps of US rate rises in 2027.

**D. Comment**

- Auction concession is a known, repeatable effect, and auction dates are public. Good backtest.
- The exact yields are the note-writer's. The gain is only 2-3 bps, so costs can remove it.
- Yield later fell to 7.1845% (Video 38), so covering after the auction mattered.

### Video 50: Rupee rises 15 paise to 92.27 against US dollar: 5 factors supporting the currency | CNBC-TV18 market (article) | 20053823
Useful: NO — Rupee at 92.27, five reasons without numbers. Covered by Videos 12 and 38.

### Video 51: 15% rally in one month! Penny stock Kellton Tech Solutions jumps despite choppy trends on Dalal Street; do you own? | LiveMint markets (article) | 11797319368903
Useful: PARTLY

**A. Key points**

1. Kellton Tech: resistance near 14.30 (200-day average), target 15.80, support 12.90.
2. Business news: 3-year Kuwait-based Action Energy deal; GPU partnership with ESDS on 9 December.

**B. Rules**

**Rule 51.1: Kellton 200-day average breakout**

- Type: swing
- Market: Kellton Tech Solutions
- Timeframe: daily
- Entry: daily close above 14.30
- Stop: 12.90
- Exit: 15.80
- Conditions: Sustained above the 200-day average
- Data needed: daily OHLC
- Testable: yes
- Claim: Reward/risk 1.07 [analyst]
- Clarity: high

**C. Forecasts to track**

- 15.80 after a hold above 14.30. Frame: not given.

**D. Comment**

- Reward/risk is only 1.07 (1.50 vs 1.40).
- Deal values are not disclosed, so the news cannot be measured.
- Low-priced stock: check liquidity and circuit limits.

## Top 10 most promising rules

Ranked by how clearly they can be tested and how sensible the logic is. None is proven by this packet.

1. **Keltner pullback hedged ratio (8.1)** — full rule set with fixed loss, structure and profit booking; needs a numeric slope and channel setting.
2. **RSI 50 cross with a 4% gain (46.1)** — can be tested on the whole Nifty 500 in one run.
3. **15-minute opening range breakout (9.1)** — clear rules, and the test suggests the popular pullback version adds nothing.
4. **Close 2% below VWAP (35.1)** — exact scan; test both continued weakness and bounce.
5. **CPI below forecast with Brent under $85 (38.1)** — two measurable factors with a sound economic link.
6. **Pre-auction bond short (49.1)** — public dates and a known supply effect; watch costs.
7. **EMA cluster breakout (34.1)** — measurable squeeze pattern that can be scanned on all stocks.
8. **Brent falls over 4%, buy IndiGo (42.2)** — clean cause and effect, easy to test.
9. **PSU bank 1% ROA line (21.1)** — clear exit rule with known cost dates in FY27-FY28.
10. **Operating-leverage turnaround (1.1)** — margin, utilisation and growth can all be screened each quarter.

## CSV

Items marked "Useful: NO" have no rows because they contain no rules.

```csv
packet,video_id,title,rule,type,market,timeframe,entry,stop,exit,conditions,data_needed,testable,claim,clarity
Packet_2026-12-15_05,3Bw_ndvzDDo,3 Forging Stocks Growing at 33–55%: Who Grows Fastest? | RK Forging vs Happy Forging vs Nelcast,Operating-leverage turnaround in forging,investing,Indian auto-component / forging stocks,"quarterly, 1-3 years","Buy when quarterly EBITDA growth is at least about twice sales growth (example 100%+ vs 55%), margin is rising from a trough (13.5% to 18.2%) but still below the old peak (20-21%), and utilisation is below 75-80%",number not given,Re-rate case: FY29 EBITDA x 20 EV/EBITDA; apply a 10-20% haircut,Debt has peaked; management guides for further margin gains,"quarterly results, utilisation, EV/EBITDA",yes,Worst case still about 15% return,high
Packet_2026-12-15_05,3Bw_ndvzDDo,3 Forging Stocks Growing at 33–55%: Who Grows Fastest? | RK Forging vs Happy Forging vs Nelcast,EBITDA per kg quality rank,investing,forging and casting stocks,quarterly,Prefer the highest EBITDA per kg and the highest share of machined parts (Happy about 90% machined),number not given,number not given,Compare only similar products,"tonnage, EBITDA, product mix",yes,Happy earns 2.5x RKF and about 7x Nelcast per kg,high
Packet_2026-12-15_05,3Bw_ndvzDDo,3 Forging Stocks Growing at 33–55%: Who Grows Fastest? | RK Forging vs Happy Forging vs Nelcast,Pilot position then scale,investing (position size),stocks,months,Start at 1% of portfolio when value is available in a beaten-down stock,About 15% loss on the position = 0.15% of portfolio,"Raise in steps to 2, 3, 4, 5% as results confirm",3-4 failed pilots cost only about 0.5%,portfolio log,yes,One working bet in three is enough,high
Packet_2026-12-15_05,3Bw_ndvzDDo,3 Forging Stocks Growing at 33–55%: Who Grows Fastest? | RK Forging vs Happy Forging vs Nelcast,Adjust return ratios for new assets,investing,capital-heavy companies,annual,Recalculate ROCE and asset turn after removing work in progress and assets under 1 year old,n/a,n/a,Use when ROCE looks low during heavy capex,annual report fixed-asset and CWIP notes,partly,none,medium
Packet_2026-12-15_05,3HCYN6aK3Ro,Ex-Dividend के दिन शेयर क्यों गिरता हैं ? | What is Record Date and Ex-Dividend Date ?,No dividend capture,swing,Indian stocks,2 days,Do not buy on the day before ex-date only to sell on the ex-date,n/a,n/a,Measure (cum close - ex open) / dividend and total return after tax,"ex-dates, dividends, daily OHLC",yes,Selling on the ex-date loses in 99% of cases,high
Packet_2026-12-15_05,EGburhimZKQ,SILVER SUPPLY SHOCK! The Deficit Nobody Is Watching,Silver deficit needs price confirmation,macro,silver,yearly,Deficit year AND weekly uptrend; trend test not given by speaker (use Video 28's two weekly closes above $43 [analyst]),number not given,number not given,Solar thrifting reduces demand when price is high,"annual supply-demand balance, weekly silver",partly,Deficit about 35 million ounces,low
Packet_2026-12-15_05,M7y0RmIfHSY,Big Move Chance | Market Analysis Banknifty Sensex Nifty50 Prediction | 14 December 2026,Sensex breakout hold,intraday/swing,Sensex,14 Dec 2026 session,Long while the breakout holds,"below 84,200",number not given,Price has already spent time above the breakout,Sensex 15-min,partly,none,low
Packet_2026-12-15_05,M7y0RmIfHSY,Big Move Chance | Market Analysis Banknifty Sensex Nifty50 Prediction | 14 December 2026,"Nifty 26,000 test",intraday/swing,Nifty,14 Dec 2026 session,"Long toward 26,000; a new long only on a break above it",number not given,"26,000 (first target)",none,Nifty 15-min,partly,"Market may break 26,000",low
Packet_2026-12-15_05,Nlk-gp2ofV4,Multibagger Penny Stocks कैसे ढूंढे | How To Select Penny Stocks | Multibagger Share,Low-debt penny-stock screen,investing,Indian small stocks priced below Rs 100,yearly rebalance [analyst],Price < 100; 3-year sales CAGR > 10%; D/E < 1; promoter holding > 50%; pledged shares < 5%,number not given,number not given,Exclude market value of Rs 10-20 crore; add a liquidity limit [analyst],fundamental database including delisted stocks,yes,none,high
Packet_2026-12-15_05,SDWY2jAoyxo,"Ex Dividend Date, Book Closure, Record Date, Spot Date in PSX",PSX book-closure date rule,other,Pakistan stocks,days,Buy at least 3 working days before book closure,n/a,n/a,Skip holidays; T+2 settlement,PSX notices,yes,none,high
Packet_2026-12-15_05,V8Lgr8Tljxw,Long Term Investment के 5 मंत्र | ये सीख लिया तो बाजार से बड़ा पैसा छापोगे | stock market classes smc,Rule of 72,investing,any,long term,n/a,n/a,n/a,Use the return after tax and cost,expected return,yes,Indian equity returns 12-14% a year,high
Packet_2026-12-15_05,YCDrKljgeJQ,Directional option selling | Hedged Option Selling | Rule based strategy | nifty option selling p9,Keltner pullback close - directional hedged ratio,options,Nifty weekly options,1-hour; held several days,"After a pullback, 1-hour candle closes below the lower channel (bearish): buy 1 put ATM-50, sell 2 puts ATM-250, buy 1 put ATM-300; margin about Rs 10 lakh","High of the entry candle; if that candle is very small, the channel high. Typical loss 1.5-2%, maximum 2.5%",Lock most of the profit at 4%+; book at once if 7% comes quickly; trail the stop to the high of later signal candles,Slope about 30 degrees to the last swing; mirror with calls for bullish signals [analyst],"Nifty 1-hour, option chain 1-min",yes,50% win rate gives about 5% net over 4 trades,high
Packet_2026-12-15_05,ZF8uKPqAu8M,I Backtested the ORB Breakout + Pullback Strategy (5 Years of Data),"15-minute opening range breakout, close entry",intraday,S&P 500 (test on Nifty),15-min,First 15-minute candle that closes above the range high; enter next open (mirror for shorts [analyst]),range low,1.5 x risk (stated for the pullback version),No entry after 12:00 New York; skip very small or very large ranges by ATR (limits not given),"15-min OHLC, 5 years",yes,Consistently profitable for 6 months,high
Packet_2026-12-15_05,ZF8uKPqAu8M,I Backtested the ORB Breakout + Pullback Strategy (5 Years of Data),Opening range breakout with pullback,intraday,S&P 500 (test on Nifty),5-min,Breakout at least 1 ATR beyond range; a later candle enters the range and closes back above; buy the break of its high,range low,1.5 x risk,Same time and range-size filters,"5-min OHLC, 5 years",yes,Selects weaker breakouts; not better than the base version,high
Packet_2026-12-15_05,ZF8uKPqAu8M,I Backtested the ORB Breakout + Pullback Strategy (5 Years of Data),Strong-momentum breakout only,intraday,S&P 500 (test on Nifty),5/15-min,Trade only breakouts with strong momentum (level not given; start with 1 ATR [analyst]),range low,1.5 x risk [analyst],Do not wait for a pullback,5-min OHLC,partly,Best breakouts often never return to the range,medium
Packet_2026-12-15_05,11796896170391,"KEC International shares rise 8% despite 57% fall in 2026 so far | What should investors do? Target, stop-loss",KEC short-term long,swing,KEC International,days to weeks,about 318.25,288,328 / 348 / 360+,positive momentum,daily OHLC,yes,Reward/risk 0.3 / 1.0 / 1.4 [analyst],high
Packet_2026-12-15_05,11796896170391,"KEC International shares rise 8% despite 57% fall in 2026 so far | What should investors do? Target, stop-loss",KEC margin recovery,investing,KEC International,6-12 months,near 318; better after margin rises in Q4 FY27 results,number not given,456,legacy contracts finished,quarterly results,partly,48.6% upside,medium
Packet_2026-12-15_05,20052637,Japan’s senior finance ministry officials warn speculators after Yen stumbles past 161,USD/JPY after intervention,macro,USD/JPY,days,Short only after confirmed intervention in the 161.70-164 area,"above 164.50 (added by the note-writer, not in the article facts)",number not given,Wide US-Japan rate gap works against the short,"USD/JPY 1-hour, intervention dates",partly,Officials warned speculators,low
Packet_2026-12-15_05,20052637,Japan’s senior finance ministry officials warn speculators after Yen stumbles past 161,USD/INR range trade,macro,USD/INR,days,Buy near 92.19 or sell near 92.75,"92.00 / 92.90 (added by the note-writer, not in the article facts)",opposite side of the range,Softer crude helps the rupee,USD/INR daily,yes,Range later broke at 91.89 (Video 38),medium
Packet_2026-12-15_05,136749276,"India-US trade deal winners? 6 sectors, 50 listed companies that could become big beneficiaries",Trade-deal basket: Textiles and apparel,investing/event,Indian stocks,5-60 trading days [analyst],"First close after the 15 Dec 2026 announcement, only if US sales exceed 25% of revenue [analyst filter]",number not given,number not given,"Indo Count, Pearl Global, KPR Mills, Gokaldas Exports, Trident, Arvind Fashions, Vardhman Textiles, Kitex Garments; current exports to the US about $10 billion","US revenue share, daily OHLC, Nifty",yes,Sector benefits from the 17% tariff deal,medium
Packet_2026-12-15_05,136749276,"India-US trade deal winners? 6 sectors, 50 listed companies that could become big beneficiaries",Trade-deal basket: Auto components,investing/event,Indian stocks,5-60 trading days [analyst],"First close after the 15 Dec 2026 announcement, only if US sales exceed 25% of revenue [analyst filter]",number not given,number not given,"Sona BLW, Bharat Forge, Samvardhana Motherson, Balkrishna Industries, Rane Holdings, Sansera Engineering, Suprajit Engineering, Uno Minda; up to 43% US exposure","US revenue share, daily OHLC, Nifty",yes,Sector benefits from the 17% tariff deal,medium
Packet_2026-12-15_05,136749276,"India-US trade deal winners? 6 sectors, 50 listed companies that could become big beneficiaries",Trade-deal basket: Pharma,investing/event,Indian stocks,5-60 trading days [analyst],"First close after the 15 Dec 2026 announcement, only if US sales exceed 25% of revenue [analyst filter]",number not given,number not given,"Gland Pharma, Aurobindo Pharma, Dr Reddy's, Glenmark Pharma, Zydus Lifesciences, Biocon, Lupin, Sun Pharma, Cipla; zero duty on generics continues; $247 billion US import market","US revenue share, daily OHLC, Nifty",yes,Sector benefits from the 17% tariff deal,medium
Packet_2026-12-15_05,136749276,"India-US trade deal winners? 6 sectors, 50 listed companies that could become big beneficiaries",Trade-deal basket: Leather and footwear,investing/event,Indian stocks,5-60 trading days [analyst],"First close after the 15 Dec 2026 announcement, only if US sales exceed 25% of revenue [analyst filter]",number not given,number not given,"Mirza International, Superhouse, Zenith Exports, Mayur Uniquoters, Bata India, Metro Brands, Relaxo, Bhartiya International, Sarup Industries; preferential tariff","US revenue share, daily OHLC, Nifty",yes,Sector benefits from the 17% tariff deal,medium
Packet_2026-12-15_05,136749276,"India-US trade deal winners? 6 sectors, 50 listed companies that could become big beneficiaries",Trade-deal basket: Shrimp and marine,investing/event,Indian stocks,5-60 trading days [analyst],"First close after the 15 Dec 2026 announcement, only if US sales exceed 25% of revenue [analyst filter]",number not given,number not given,"Avanti Feeds, Apex Frozen, Coastal Corp, Waterbase, Zeal Aqua, Kings Infra Ventures; US takes about 48% of India's shrimp exports; $24.9 billion US import market","US revenue share, daily OHLC, Nifty",yes,Sector benefits from the 17% tariff deal,medium
Packet_2026-12-15_05,136749276,"India-US trade deal winners? 6 sectors, 50 listed companies that could become big beneficiaries",Trade-deal basket: Gems and jewellery,investing/event,Indian stocks,5-60 trading days [analyst],"First close after the 15 Dec 2026 announcement, only if US sales exceed 25% of revenue [analyst filter]",number not given,number not given,"Titan, Kalyan Jewellers, Goldiam International, Sky Gold, Asian Star, International Gemmological Institute, Renaissance Global, Vaibhav Global; $44 billion US import market","US revenue share, daily OHLC, Nifty",yes,Sector benefits from the 17% tariff deal,medium
Packet_2026-12-15_05,11797074204088,"CMR Green Technologies share price down 20% in six months - Choice sees 39% upside potential - Check target, rationale",CMR Green re-rating,investing,CMR Green Technologies,12 months+ (frame not given),about 195,number not given,270,"Risks: aluminium price, scrap supply, auto slowdown","valuation, quarterly volume",partly,39.6% upside,medium
Packet_2026-12-15_05,11797074204088,"CMR Green Technologies share price down 20% in six months - Choice sees 39% upside potential - Check target, rationale",On-site supplier moat,investing,industrial suppliers,years,Prefer suppliers located beside customers with repeat revenue above 95% and 6-7% customer savings,number not given,number not given,Check customer concentration [analyst],annual reports,no,97% repeat revenue,medium
Packet_2026-12-15_05,136021296,Sharp rupee appreciation may cut IT firms' FY27 earnings by up to 13%: Report,Strong rupee hurts IT earnings,macro/investing,"Nifty IT, USD/INR",1-4 quarters,Underweight IT when USD/INR falls sharply (size not given; test a 3% fall in 3 months [analyst]),number not given,number not given,Larger effect on companies with less hedging,"USD/INR, Nifty IT, EPS revisions",yes,FY27 earnings lower by up to 13%,low
Packet_2026-12-15_05,11797300270327,"India-US trade deal: 17% tariff on Indian exports — Big boost for Sensex, Nifty? Experts decode",Sensex buy dip,swing,Sensex,1-hour/daily,"84,000-84,300","hourly close below 84,000","85,000-85,200 [analyst: first resistance]",rising hourly channel intact,1-hour OHLC,yes,none,high
Packet_2026-12-15_05,11797300270327,"India-US trade deal: 17% tariff on Indian exports — Big boost for Sensex, Nifty? Experts decode",Sensex breakout,swing,Sensex,1-hour/daily,"close above 85,000-85,200","back below 85,000 [analyst]",number not given,bullish Supertrend (settings not given),1-hour OHLC,yes,Further upside opens,medium
Packet_2026-12-15_05,11797300270327,"India-US trade deal: 17% tariff on Indian exports — Big boost for Sensex, Nifty? Experts decode","Nifty 26,050 breakout",swing,Nifty,1-hour/daily,"sustained close above 26,000-26,050","25,950 (added by the note-writer, not in the article facts)","26,150-26,200","No aggressive longs below 26,000",1-hour OHLC,yes,none,high
Packet_2026-12-15_05,11797300270327,"India-US trade deal: 17% tariff on Indian exports — Big boost for Sensex, Nifty? Experts decode",Relative tariff edge,macro/investing,Indian export stocks,months,Overweight exporters when India's tariff is lower than rivals' (17% vs 18-20%),number not given,when the tariff gap closes,"Textiles, pharma, jewellery, engineering, auto parts","tariff tables, sector indices",partly,none,medium
Packet_2026-12-15_05,20054095,"PSU banks face downside risk if 1% ROA is tested, says Macquarie's Suresh Ganapathy",PSU bank 1% ROA line,investing,PSU banks,quarterly,Hold only banks with ROA above 1.00%,ROA below 1.00%,Reduce or exit when bank or sector ROA slips below 1.00%,Adjust for pension cost and ECL,"quarterly ROA, CET1",yes,Valuation and FII/DII buying depend on ROA above 1%,high
Packet_2026-12-15_05,20054095,"PSU banks face downside risk if 1% ROA is tested, says Macquarie's Suresh Ganapathy",KPI Green battery capex,investing,KPI Green Energy,years,"Track after execution milestones, not on the announcement",number not given,delay in execution,"Rs 5,000 crore, 20 GWh",filings,partly,none,low
Packet_2026-12-15_05,11797321588525,"Shalimar Paints shares: Anand Rathi, Centrum, Lakshmishree see over 20% gains | Target price, stop-loss",Shalimar base breakout,swing,Shalimar Paints,daily,"136-142 after breakout from a long base, above 20/50/200 EMA",125,168,RSI 82.95,daily OHLC,yes,Over 20% gain,high
Packet_2026-12-15_05,11797321588525,"Shalimar Paints shares: Anand Rathi, Centrum, Lakshmishree see over 20% gains | Target price, stop-loss",Shalimar MACD + pledge release,swing,Shalimar Paints,daily,near 139 on a bullish MACD crossover,128,165,Pledge fully released; order win,"daily OHLC, pledge data",yes,none,high
Packet_2026-12-15_05,11797321588525,"Shalimar Paints shares: Anand Rathi, Centrum, Lakshmishree see over 20% gains | Target price, stop-loss",Shalimar 12-month case,investing,Shalimar Paints,12 months,about 127 (only 11.5% upside from 139),number not given,155,"High risk: debt, dilution, execution",annual results,partly,FY28 EBITDA margin 9.5%,medium
Packet_2026-12-15_05,136610037,"Gold Silver Rate Today Live: MCX Gold slips Rs 400/10g, silver drops Rs 1,200/kg as Fed signals further rate hikes",Short gold/silver after hawkish Fed rise,futures,"MCX gold, silver",days,Open after a rate rise with more rises signalled,above the Fed-day swing high,at the next US CPI release,Skip if the dots are softer than expected [analyst],"Fed dates, CPI dates, MCX data",yes,Near-term downside pressure,high
Packet_2026-12-15_05,136610037,"Gold Silver Rate Today Live: MCX Gold slips Rs 400/10g, silver drops Rs 1,200/kg as Fed signals further rate hikes",Multi-asset fund over metal ETF,investing,Indian mutual funds,long term SIP,Regular SIP in multi-asset funds,number not given,at the goal,none,"fund and ETF NAV, 10+ years",yes,Multi-asset funds outperformed in 2026,medium
Packet_2026-12-15_05,71817011,Gold imports may shift to unofficial channels despite 40% fall in official imports: Kotak report,Do not read high-duty import falls as weak demand,macro,"gold, jewellery stocks",months,n/a,n/a,n/a,Import duty high (15%),"import data, duty history",partly,"Demand dips, then rebounds when duty normalises",low
Packet_2026-12-15_05,11797322082214,"Silver price forecast: White metal tanks 42% in 2026 YTD, worst annual fall since 1981; can silver rate recover in 2027?",Silver two weekly closes,swing/positional,spot silver,weekly,Two consecutive positive weekly closes above $43,"weekly close below $37 (added by the note-writer, not in the article facts)",$54 or trailing,A test of $37-39.50 first is the note-writer's version; the source needs only the closes,weekly OHLC,yes,Early sign of stabilisation,high
Packet_2026-12-15_05,11797322082214,"Silver price forecast: White metal tanks 42% in 2026 YTD, worst annual fall since 1981; can silver rate recover in 2027?",Silver 61.8% support,swing,spot silver,daily,$41.67-41.72 if the band holds,"below $41.50 (added by the note-writer, not in the article facts)",number not given,rising long-term trendline,daily OHLC,yes,none,medium
Packet_2026-12-15_05,11797322082214,"Silver price forecast: White metal tanks 42% in 2026 YTD, worst annual fall since 1981; can silver rate recover in 2027?",MCX silver range,futures,MCX silver,weeks,"near 1,46,000","below 1,44,000 (added by the note-writer, not in the article facts)","1,90,000",range must hold; downtrend is still strong,daily OHLC,yes,"Range 1,46,000-1,90,000",medium
Packet_2026-12-15_05,11796872873441,"Gold, silver prices today, 10 Dec 2026: MCX gold, silver rates in India dips after US Fed meet, hawkish 2027 dot print",MCX gold levels,futures,MCX gold,days to weeks,"near 1,26,000 or 1,22,800; or breakout above 1,32,000",below the support used (distance not given),"1,32,000 / 1,35,500",US CPI is the trigger; staggered entries,MCX daily,yes,none,medium
Packet_2026-12-15_05,11796872873441,"Gold, silver prices today, 10 Dec 2026: MCX gold, silver rates in India dips after US Fed meet, hawkish 2027 dot print",MCX silver levels,futures,MCX silver,days to weeks,"near 1,52,000 or 1,46,000",below the support used (distance not given),"1,68,000 / 1,77,000",US CPI is the trigger,MCX daily,yes,First support probably broken (Video 28),medium
Packet_2026-12-15_05,11797309354559,"Quick Heal shares jump 10% today, 81% in 1 month: Is the cybersecurity stock still worth buying after a massive rally?",Quick Heal breakout,swing,Quick Heal,daily,sustained above 284,228,298,RSI about 88,daily OHLC,yes,Reward/risk 0.25 [analyst],high
Packet_2026-12-15_05,11797309354559,"Quick Heal shares jump 10% today, 81% in 1 month: Is the cybersecurity stock still worth buying after a massive rally?",Overbought pullback entry,swing,stocks after a vertical rise,daily,"If 1-month gain > 80% and RSI near 88, do not buy; wait for old support (Quick Heal: 225-235)",daily close below 225,280-285,Pullback or sideways base must form,daily OHLC,yes,none,high
Packet_2026-12-15_05,11797309354559,"Quick Heal shares jump 10% today, 81% in 1 month: Is the cybersecurity stock still worth buying after a massive rally?",Cybersecurity theme,investing,Indian cybersecurity stocks,years,Base breakout or pullback,number not given,growth slows,AI and quantum threats raise spending,"order book, revenue",no,none,low
Packet_2026-12-15_05,20038280,Stocks To Buy: Macquarie 'double upgrades' two hospital stocks for up to 37% upside,Double upgrade drift,investing/event,Indian large stocks,1-6 months [analyst],"Next open after a broker moves a stock two steps, Underperform to Outperform",number not given,"broker target: Max 1,450; Apollo 10,500","Implied prices at the time about 1,058 and 8,750 [analyst]","broker rating history, daily OHLC",yes,37% and 20% upside,high
Packet_2026-12-15_05,20038280,Stocks To Buy: Macquarie 'double upgrades' two hospital stocks for up to 37% upside,Hospital capacity cycle,investing,hospital stocks,1-3 years,"Buy when estimates stop falling, valuations have eased and new beds fill quickly",new beds fail to fill,peak valuation or wider drug price caps,Watch share of institutional patients,"occupancy, EPS revisions",partly,Estimates have bottomed,medium
Packet_2026-12-15_05,20051815,"11:11 | US Fed hikes rates, India-EU FTA, Modi-Carney meet, Nvidia at SEC and more",Post-earnings drift,swing,large stocks (example Broadcom),days to weeks,Next open after revenue and guidance both beat,number not given,number not given,Very high growth (97%),"earnings surprise, daily OHLC",yes,+4% after hours,medium
Packet_2026-12-15_05,20051815,"11:11 | US Fed hikes rates, India-EU FTA, Modi-Carney meet, Nvidia at SEC and more",One-rise dot plot,macro,S&P 500,1 day,Long if the next-year median dot shows exactly one rise,number not given,about +1%,Condition failed in December 2026,"dot plots, S&P 1-min",yes,About 1% rise,medium
Packet_2026-12-15_05,20051815,"11:11 | US Fed hikes rates, India-EU FTA, Modi-Carney meet, Nvidia at SEC and more",IPO with anchor book,investing,Fibe IPO,10-14 Dec 2026,Apply in the window,number not given,listing day or later,Anchor Rs 424.3 crore; valuation not given,"anchor lists, listing returns",yes,none,low
Packet_2026-12-15_05,20051815,"11:11 | US Fed hikes rates, India-EU FTA, Modi-Carney meet, Nvidia at SEC and more",India-EU trade deal,macro/investing,Indian exporters,months,On formal signing,number not given,number not given,"Engineering, manufacturing, consumer goods","tariff lists, sector indices",partly,none,low
Packet_2026-12-15_05,11796883199910,"Small-cap textile stock Trident shares jump 19% in 2 sessions, just 7% away from 52-week high: Will the rally continue?",EMA cluster breakout,swing,Trident (scan all stocks),daily,"20/50/100/200 EMA within a narrow band (23.57-24.53, about 4%); price holds above 25.50-26.00",23.50-24.50,30.50-30.94,High turnover,daily OHLCV,yes,none,high
Packet_2026-12-15_05,11796883199910,"Small-cap textile stock Trident shares jump 19% in 2 sessions, just 7% away from 52-week high: Will the rally continue?",RSI above 83 - no fresh buy,swing,stocks,daily,No new long if RSI > 83 after a >11% day on high volume,trail at breakout zone (25.50-26.00),book part at once; rest at 30.50-30.94,Above 10/20/100 DEMA and Ichimoku cloud,daily OHLCV,yes,none,high
Packet_2026-12-15_05,11796883199910,"Small-cap textile stock Trident shares jump 19% in 2 sessions, just 7% away from 52-week high: Will the rally continue?",US patent catalyst,investing,textile exporters,months,Track after a US patent for a key export product,number not given,number not given,Revenue from the product must be meaningful [analyst],patent dates,no,none,low
Packet_2026-12-15_05,136745812,Central Bank of India among 3 stocks close crossing below VWAP,Close 2% below VWAP,swing,Nifty 500,daily,Exit or avoid longs (short via futures only as a test) when close < VWAP x 0.98,number not given,"test 1, 3, 5, 10 days [analyst]","Gaps: -2.4%, -2.3%, -2.0%","intraday VWAP, daily OHLC",yes,Shows weakness,high
Packet_2026-12-15_05,136642038,Graphite India among 4 stocks closing below VWAP,Close 2% below VWAP (duplicate of Video 35),swing,Nifty 500,daily,close < VWAP x 0.98,number not given,number not given,Duplicate rule,"intraday VWAP, daily OHLC",yes,none,high
Packet_2026-12-15_05,136746786,"Indian benchmark bond yield drops to 3-week low on easing oil, Treasury yields",CPI below forecast + Brent < $85 = long bonds,macro,India 10-year G-Sec,days to weeks,CPI print below consensus (6.17 vs 6.30) while Brent is below $85,"Brent above $88 (added by the note-writer, not in the article facts)","yield 7.15-7.18% (added by the note-writer, not in the article facts) or before the RBI meeting",US 10-year stable near 4.85%,"CPI vs consensus, yields, Brent",yes,Yield fell 2 bps that day,high
Packet_2026-12-15_05,136746786,"Indian benchmark bond yield drops to 3-week low on easing oil, Treasury yields",Rupee up on US trade deal,macro,USD/INR,days,Short USD/INR on a signed large trade deal,pre-announcement USD/INR high,91.89 was the level already reached,One-time event; small sample,USD/INR intraday,partly,Rupee at a 2-week high,medium
Packet_2026-12-15_05,11797317169708,"137% up in 3 years! Multibagger jewellery stock jumps 8% despite Sensex, Nifty 50 fall | Here's why, target, stop-loss",Goldiam 332 breakout,swing,Goldiam International,daily,daily close above 332,number not given,number not given,No buying while below 100 and 200 EMA,daily OHLC,yes,none,high
Packet_2026-12-15_05,11797317169708,"137% up in 3 years! Multibagger jewellery stock jumps 8% despite Sensex, Nifty 50 fall | Here's why, target, stop-loss",Jewellery exporters on trade deal (duplicate of Video 13),investing/event,"Goldiam, Vaibhav Global, Renaissance Global",weeks,on the announcement,number not given,number not given,$44 billion US market,daily OHLC,partly,none,low
Packet_2026-12-15_05,11797239748242,26% up in 2026! Small-cap multibagger textile stock hits 52-week high on India-Canada trade deal | Check share returns,Tariff-to-zero textile basket,investing/event,"Gokaldas Exports, Kitex Garments, Arvind, Indo Count",months,"Conclusion date and implementation date, tested separately [analyst]",number not given,when tariff benefits are complete,Tariff falls from up to 18% to 0,"daily OHLC, Canada revenue share",yes,none,medium
Packet_2026-12-15_05,20052588,"Sensex Today | Stock Market Live Updates: Nifty slips below 25,650 again; Swiggy surges 10%",Swiggy dip buy,swing,Swiggy,days,209,192,235,Very high volume day,daily OHLCV,yes,none,high
Packet_2026-12-15_05,20052588,"Sensex Today | Stock Market Live Updates: Nifty slips below 25,650 again; Swiggy surges 10%",Crude shock aviation long,intraday/swing,InterGlobe Aviation,intraday to days,Brent down more than 4% in a day,number not given,"test same-day close, 1, 5 days [analyst]",Exclude demand-crash days [analyst],Brent and IndiGo 15-min,yes,IndiGo +3% that day,high
Packet_2026-12-15_05,20052588,"Sensex Today | Stock Market Live Updates: Nifty slips below 25,650 again; Swiggy surges 10%",Partner guidance warning,swing,agrochemicals (PI Industries - Kumiai),daily,Exit when a key global partner gives a weak outlook,number not given,number not given,Depends on customer concentration,partner results dates,partly,PI fell 10%,medium
Packet_2026-12-15_05,20052588,"Sensex Today | Stock Market Live Updates: Nifty slips below 25,650 again; Swiggy surges 10%",Supply-chain-owning platforms,investing,"new-age stocks (Eternal, Urban Company)",years,Prefer deep supply-chain control over pure intermediaries,number not given,number not given,When funding is tight,annual reports,no,none,low
Packet_2026-12-15_05,20052588,"Sensex Today | Stock Market Live Updates: Nifty slips below 25,650 again; Swiggy surges 10%",EAAA broker target (see Video 43),investing,EAAA India Alternatives,not given,market price at initiation,number not given,"2,550 base / 3,400 bull",none,daily OHLC,yes,none,medium
Packet_2026-12-15_05,20052588,"Sensex Today | Stock Market Live Updates: Nifty slips below 25,650 again; Swiggy surges 10%",New industrial segment entry,investing,Crompton Greaves,months,announcement day,number not given,number not given,Industrial motors,segment sales,partly,+4-5% that day,low
Packet_2026-12-15_05,11797266181252,"35% upside potential! Motilal Oswal initiates coverage on newly listed stock with ₹2,550 target; should you buy?",EAAA sum-of-parts buy,investing,EAAA India Alternatives,not given,"about 1,894",number not given,"2,550",77% of fee assets from repeat clients,quarterly fee assets,yes,35% upside,medium
Packet_2026-12-15_05,11797266181252,"35% upside potential! Motilal Oswal initiates coverage on newly listed stock with ₹2,550 target; should you buy?",Alternative asset managers theme,investing,Indian alternative managers,years,Accumulate scaled multi-strategy managers,number not given,number not given,Private credit 0.6% and real assets 0.8% of GDP,industry AUM,no,none,low
Packet_2026-12-15_05,71816563,"Govt benchmark bond yield drops to 3-week low on easing oil, Treasury yields",Brent < $85 + US 10-year near 4.85% = long G-Sec (duplicate of Video 38),macro,India 10-year G-Sec,days to weeks,Brent below $85 and US 10-year stable near 4.85%,"yield above 7.21% (added by the note-writer, not in the article facts)","Brent above $88 (added by the note-writer, not in the article facts)",Duplicate,"yields, Brent",yes,none,medium
Packet_2026-12-15_05,71816563,"Govt benchmark bond yield drops to 3-week low on easing oil, Treasury yields",Rupee on trade deal (duplicate of Video 38),macro,USD/INR,days,after the signed deal,pre-announcement high,number not given,Duplicate,USD/INR,partly,none,low
Packet_2026-12-15_05,136641911,Swiggy among 4 Nifty 500 stocks showing RSI trending up,RSI 50 cross with 4% gain,swing,Nifty 500,daily,Close up > 4% and RSI(14 assumed) crosses above 50,number not given,"test 5, 10, 20 days; or RSI back below 50 [analyst]",Split tests: previous RSI below 40 vs 45-50,daily OHLC,yes,Momentum is strengthening,high
Packet_2026-12-15_05,136641911,Swiggy among 4 Nifty 500 stocks showing RSI trending up,Capri Global scan trade,swing,Capri Global Capital,daily,239.97,number not given,number not given,RSI 49.43 to 58.59,daily OHLC,yes,none,medium
Packet_2026-12-15_05,136641911,Swiggy among 4 Nifty 500 stocks showing RSI trending up,Aavas scan trade,swing,Aavas Financiers,daily,"1,120.70",number not given,number not given,RSI 34.46 to 53.36,daily OHLC,yes,none,medium
Packet_2026-12-15_05,11797308007946,"Trident shares jump 8% after India-US trade deal media reports: Will rally continue? Check analyst views, key levels",Trident 28.62 breakout,swing,Trident,daily,above 28.62 on high volume,below 24.50,30.57,RSI above 69; above 20/50/100/200 EMA,daily OHLCV,yes,Reward/risk 0.47 [analyst],high
Packet_2026-12-15_05,11797308007946,"Trident shares jump 8% after India-US trade deal media reports: Will rally continue? Check analyst views, key levels",Textile tariff edge (duplicate of Video 19),macro/investing,"Trident, Gokaldas Exports, Welspun Living",months,on confirmed deal news,number not given,number not given,17% vs 18-20%,sector data,partly,none,low
Packet_2026-12-15_05,136611609,Indian bonds lose steam ahead of new 10-year supply,Pre-auction bond short,macro,India 10-year G-Sec / futures,1-3 days,"Reduce duration or short before a large new 10-year auction, yield 7.23-7.24% (added by the note-writer, not in the article facts)","yield below 7.22% (added by the note-writer, not in the article facts)","after the auction cut-off, or 7.26%+ (added by the note-writer, not in the article facts)","Auction size about Rs 34,000 crore; tight liquidity","RBI auction calendar, yields",yes,Yields rise before supply,high
Packet_2026-12-15_05,136611609,Indian bonds lose steam ahead of new 10-year supply,ADB-backed infrastructure bonds,investing,Indian infrastructure bonds,to maturity,Buy credit-enhanced issues after approval,rating downgrade,spread narrows (size not given),$500 million facility,"bond spreads, ratings",partly,none,low
Packet_2026-12-15_05,11797319368903,15% rally in one month! Penny stock Kellton Tech Solutions jumps despite choppy trends on Dalal Street; do you own?,Kellton 200-day average breakout,swing,Kellton Tech Solutions,daily,daily close above 14.30,12.90,15.80,Sustained above the 200-day average,daily OHLC,yes,Reward/risk 1.07 [analyst],high
```

ALL VIDEOS DONE: 51

---

# Packet_2026-12-15_06 — Answer

**Source notes**

- Items 1-24 are articles or forum posts, not videos. Their ID is the number in the web address.
- This packet's text is complete (no 10,000-character cut), but several Gemini notes left out the article's numbers.
- [analyst] marks my own arithmetic or suggestion. "Claim" is what the source said, not a verified fact.
- Some stops and targets in the Gemini notes do not appear among the article's facts. They are marked as added by the note-writer; check them before use.
- Broker calls are recorded for testing, not as advice.

### Video 1: Sensex, Nifty end flat as retail inflation rises over 6% in November | BusinessLine markets (article) | 71813777
Useful: YES

**A. Key points**

1. November CPI 6.17% (October 6.09%), above the RBI's 6% limit. Food inflation 9.04% (8.94%).
2. Nifty could not hold 26,000; market is range-bound.
3. Supreme Court ordered PSU banks to revise pensions with arrears from 1 March 2019. Nifty PSU Bank index fell 2.59%.
4. Religare: in this range prefer private banks, autos, pharma, healthcare and capital markets, stock by stock.
5. Realty and healthcare indices gained 1.5%; PSU banks, IT and FMCG lagged.
6. LKP: MCX gold range 1,25,000-1,27,000, with spot gold near $3,685 and USD/INR 92.25. Gold fell from 1,26,400.

**B. Rules**

**Rule 1.1: Legal-cost shock in PSU banks**

- Type: swing/event
- Market: PSU banks
- Timeframe: 1-5 days
- Entry: Underweight or exit on the ruling; short only as a test from the next open
- Stop: announcement-day high (added by the note-writer, not in the article facts)
- Exit: after the cost is quantified and price is flat for 2-3 days (added by the note-writer, not in the article facts)
- Conditions: Pension arrears from 1 March 2019
- Data needed: ruling dates, Nifty PSU Bank
- Testable: partly
- Claim: Index fell 2.59% that day
- Clarity: medium

**Rule 1.2: MCX gold narrow range**

- Type: futures
- Market: MCX gold
- Timeframe: days
- Entry: Long near 1,25,000 on a reversal candle; short near 1,27,000
- Stop: 1,24,500 for longs; 1,27,500 for shorts (added by the note-writer, not in the article facts)
- Exit: opposite end of the range
- Conditions: Spot gold near $3,685, USD/INR near 92.25
- Data needed: MCX gold 1-hour
- Testable: yes
- Claim: Range 1,25,000-1,27,000
- Clarity: high

**Rule 1.3: Sector rotation while Nifty is capped at 26,000**

- Type: swing
- Market: Nifty sector indices
- Timeframe: daily/weekly
- Entry: When Nifty is rejected at 26,000, buy the strongest sectors by relative strength (named: private banks, autos, pharma, healthcare, capital markets)
- Stop: last swing low of the sector index
- Exit: Nifty closes clearly above 26,000, or the sector loses relative strength
- Conditions: CPI above 6%
- Data needed: sector indices
- Testable: yes
- Claim: none
- Clarity: medium

**C. Forecasts to track**

- MCX gold 1,25,000-1,27,000. Frame: near term.
- Nifty to stay range-bound below 26,000. Frame: near term.

**D. Comment**

- The gold range is clear, but the Rs 500 stop is the note-writer's and is small for MCX gold.
- The notes call realty a defensive sector. It is not; Religare did not name it either.
- A court-cost shock is a one-day event first. Test whether shorting the next open still works.

### Video 2: Rupee rises 0.18% to 92.01 per dollar, hits two-week high as US-India trade deal lifts sentiment | ET Markets (article) | 136745695
Useful: YES

**A. Key points**

1. Rupee at 92.01, a two-week high, after the US trade deal (17% tariff).
2. LKP range for USD/INR: 92.00-92.65 with a stronger-rupee bias.
3. Foreign investors put about $18 billion into Indian shares in November and December.
4. RBI dollar buying and 2027 Fed rises may limit gains beyond 92.00.
5. Brent $84.85, WTI $78.00.

**B. Rules**

**Rule 2.1: USD/INR sell near range top**

- Type: macro
- Market: USD/INR
- Timeframe: days to weeks
- Entry: Short near 92.65
- Stop: above 92.75 (added by the note-writer, not in the article facts)
- Exit: 92.00
- Conditions: Strong foreign inflow ($18 billion in 2 months) and Brent below $85
- Data needed: USD/INR daily, flows, Brent
- Testable: yes
- Claim: none
- Clarity: high

**Rule 2.2: Tariff-edge exporters (duplicate of Packet 05, Video 19)**

- Type: macro/investing
- Market: Indian exporters
- Timeframe: months
- Entry: After the deal is in force
- Stop: number not given
- Exit: when the tariff gap closes
- Conditions: 17% vs 18-20%
- Data needed: sector indices
- Testable: partly
- Claim: none
- Clarity: medium

**C. Forecasts to track**

- USD/INR 92.00-92.65. Frame: near term. Packet 05 (Video 38) already shows 91.89, so the lower end broke.

**D. Comment**

- Entry at 92.65 was far from the 92.01 price, so this trade may never have filled.
- RBI buying is a sound reason not to chase rupee strength below 92.
- The tariff rule repeats Packet 05.

### Video 3: Fed may hike rates once more before pausing in 2027, says Yardeni Research's Ed Yardeni | CNBC-TV18 market (article) | 20051880
Useful: PARTLY

**A. Key points**

1. Ed Yardeni: one more 25 bps Fed rise in January 2027, then a pause that depends on data.
2. Stable oil and better productivity should cool inflation.
3. Nvidia's CEO-related swings are short-term noise in his view; he sees rotation from AI leaders to the wider market.

**B. Rules**

**Rule 3.1: January 2027 Fed rise then pause**

- Type: macro
- Market: US rates
- Timeframe: to January 2027
- Entry: Rate positions before the January 2027 meeting
- Stop: number not given
- Exit: when the Fed signals a pause
- Conditions: Compare with market odds before entry
- Data needed: FedWatch, 2-year yield
- Testable: partly
- Claim: One more 25 bps rise
- Clarity: medium

**Rule 3.2: Rotate from AI leaders to the wider market**

- Type: macro/investing
- Market: US equities
- Timeframe: months
- Entry: When equal-weight S&P 500 starts to beat the cap-weight index [analyst test]
- Stop: number not given
- Exit: number not given
- Conditions: Oil stable, inflation easing
- Data needed: index data
- Testable: partly
- Claim: none
- Clarity: low

**Rule 3.3: Hold Nvidia through news noise**

- Type: investing
- Market: Nvidia
- Timeframe: long term
- Entry: dips caused by sentiment only
- Stop: number not given
- Exit: number not given
- Conditions: Long-term demand unchanged
- Data needed: earnings
- Testable: no
- Claim: none
- Clarity: low

**C. Forecasts to track**

- Fed +25 bps in January 2027, then a pause.

**D. Comment**

- A clear, dated forecast. It is softer than the Fed's own signal of two rises in 2027.
- A January rise is already 70-77% priced in, so there is little gain from being right.
- The Nvidia and rotation ideas have no test level.

### Video 4: Gold and silver prices fall after Fed decision: Can bullion recover in the near term | CNBC-TV18 market (article) | 20052208
Useful: YES

**A. Key points**

1. Fed at 4.00-4.25% and two more rises signalled for 2027.
2. PL Capital ranges: MCX gold 1,22,000-1,42,500 (next 2-3 months); silver 1,46,000-1,90,000; crude 7,200-8,300; copper 1,140-1,220; natural gas 325-348.
3. IEA sees an oil surplus of about 3.8 million barrels a day in 2027.
4. Bonanza: gold may recover to 1.50 lakh IF US CPI is soft, the Fed is less hawkish and the dollar and yields fall.
5. A stronger rupee deepens falls in Indian gold prices.

**B. Rules**

**Rule 4.1: MCX gold wide range**

- Type: futures
- Market: MCX gold
- Timeframe: 2-3 months
- Entry: near 1,22,000
- Stop: close below 1,20,000 (added by the note-writer, not in the article facts)
- Exit: 1,42,500
- Conditions: Consolidation after the Fed rise
- Data needed: MCX daily
- Testable: yes
- Claim: none
- Clarity: high

**Rule 4.2: MCX silver wide range (duplicate of Packet 05, Video 28)**

- Type: futures
- Market: MCX silver
- Timeframe: weeks to months
- Entry: near 1,46,000
- Stop: close below 1,44,000 (added by the note-writer, not in the article facts)
- Exit: 1,90,000
- Conditions: Duplicate
- Data needed: MCX daily
- Testable: yes
- Claim: none
- Clarity: medium

**Rule 4.3: MCX crude range**

- Type: futures
- Market: MCX crude oil
- Timeframe: weeks
- Entry: short near 8,300 (or long near 7,200)
- Stop: 8,450 / 7,050 (added by the note-writer, not in the article facts)
- Exit: opposite end
- Conditions: 2027 surplus favours the short side
- Data needed: MCX daily
- Testable: yes
- Claim: none
- Clarity: high

**Rule 4.4: MCX copper range**

- Type: futures
- Market: MCX copper
- Timeframe: weeks
- Entry: near 1,140
- Stop: below 1,120 (added by the note-writer, not in the article facts)
- Exit: 1,220
- Conditions: sideways market
- Data needed: MCX daily
- Testable: yes
- Claim: none
- Clarity: high

**Rule 4.5: MCX natural gas range**

- Type: futures
- Market: MCX natural gas
- Timeframe: weeks
- Entry: near 325
- Stop: below 318 (added by the note-writer, not in the article facts)
- Exit: 348
- Conditions: sideways market; gas is very volatile
- Data needed: MCX daily
- Testable: yes
- Claim: none
- Clarity: high

**Rule 4.6: Rupee filter for gold and silver longs**

- Type: futures
- Market: MCX gold, silver
- Timeframe: daily
- Entry: No new longs while USD/INR is falling AND COMEX gold is falling
- Stop: cut or hedge existing longs when both fall
- Exit: number not given
- Conditions: Trend measure not given; try price below its 20-day average [analyst]
- Data needed: USD/INR, COMEX, MCX daily
- Testable: yes
- Claim: Rupee strength speeds up domestic falls
- Clarity: high

**C. Forecasts to track**

- MCX gold 1,22,000-1,42,500 within 2-3 months from about 10 December 2026.
- Silver 1,46,000-1,90,000; crude 7,200-8,300; copper 1,140-1,220; natural gas 325-348. Frame: not fully stated.
- Gold 1,50,000, conditional. Frame: not given.
- Oil surplus about 3.8 million barrels a day in 2027.

**D. Comment**

- The ranges are from the source; all stops are the note-writer's.
- Buying crude at 7,200 goes against the surplus story, so the short near 8,300 is the more logical side.
- The rupee filter is the best idea here: MCX gold = world gold x USD/INR, so both should not be falling when you buy.

### Video 5: Gold heads for weekly drop as Fed signals more rate hikes | ET Markets (article) | 136640780
Useful: PARTLY

**A. Key points**

1. After the Fed rise: spot gold $3,650.79 (-0.8%; over -3% for the week), US futures $3,672.70 (-1.9%).
2. Silver $42.63, platinum $1,284.07, palladium $885.93.
3. CME odds of a January rise: 77%.

**B. Rules**

**Rule 5.1: Hawkish Fed + odds above 70% = bearish metals**

- Type: macro/futures
- Market: gold, silver, platinum, palladium
- Timeframe: days
- Entry: Short or cut longs after a 25 bps rise with more signalled and FedWatch odds above 70%
- Stop: number not given
- Exit: number not given
- Conditions: Test from the close of the Fed day
- Data needed: Fed dates, FedWatch, metals daily
- Testable: yes
- Claim: Gold lost over 3% in the week
- Clarity: medium

**C. Forecasts to track**

- January 2027 Fed rise: 77% market odds.

**D. Comment**

- Same idea as Packet 05, Video 25, with an added odds limit of 70%.
- Most of the fall had happened before the article. Test the return AFTER the first day.
- No stop or exit.

### Video 6: Rupee steady; Goldman sees appeal as hedge against global growth worries | ET Markets (article) | 136720899
Useful: NO — The notes hold no data. Title says Goldman likes the rupee as a hedge against global growth worries; reasons and levels are missing. Re-run with the full article.

### Video 7: MCX gold prices in India fall for third day, down ₹2,000 per 10 grams. Is ₹1.23 lakh the next crucial support? | LiveMint markets (article) | 11797265282980
Useful: NO — MCX gold down Rs 2,000 in three days, with Rs 1.23 lakh as possible support (title only). The other levels were dropped from the notes. Re-run; this one is useful for gold.

### Video 8: Nifty 50 hovers at 26,000: Can the benchmark reclaim its record high next week? Key resistance and support levels | LiveMint markets (article) | 11797168538312
Useful: NO — The notes say levels exist but do not give them. Re-run; Videos 22, 23 and 28 cover the same Nifty zone.

### Video 9: Natco Pharma shares jump 5% after 3% fall in 2026; market experts see more returns in future | Check target, stop-loss | LiveMint markets (article) | 11797224607139
Useful: YES

**A. Key points**

1. Natco rose 5% in a weak market without a clear trigger.
2. Q2 FY27: profit Rs 203 crore (-60.8%), revenue Rs 967 crore (-29%), EBITDA margin 26.7% (down 1,580 bps).
3. View 1: buy 800-820, stop 760, target 880-920. Do not chase.
4. View 2: wait for earnings recovery and US FDA clarity on the Kothur plant.

**B. Rules**

**Rule 9.1: Natco dip buy**

- Type: swing
- Market: Natco Pharma
- Timeframe: days to weeks
- Entry: 800-820
- Stop: 760
- Exit: 880-920
- Conditions: Do not chase higher
- Data needed: daily OHLC
- Testable: yes
- Claim: none
- Clarity: high

**Rule 9.2: Pharma wait rule**

- Type: investing
- Market: pharma stocks with US FDA issues
- Timeframe: quarters
- Entry: Buy only after profit and revenue recover for more than one quarter and FDA issues close
- Stop: number not given
- Exit: exit if the FDA issue gets worse
- Conditions: none
- Data needed: quarterly results, FDA letters
- Testable: partly
- Claim: none
- Clarity: medium

**C. Forecasts to track**

- 880-920. Frame: not given.

**D. Comment**

- Reward is about 1.4-2.2 times risk from 810.
- A 5% jump with no news after such results is weak evidence. The second view is more careful.
- Plant news can cause a price gap beyond the stop.

### Video 10: Gold, silver price forecast: Will US inflation data trigger a recovery or deepen market losses this week? | LiveMint markets (article) | 11797243275228
Useful: YES

**A. Key points**

1. Spot gold failed above $3,850 and broke its long-term rising trendline.
2. Gold: key support $3,570; below it $3,400-3,500, then $3,100. Above $3,850: $3,900-4,000.
3. Silver: key support $42.50; below it $40, then $38-40. Above $47.30: $50.25 (50-day average).
4. US producer price data (PPI): hot is bad for metals, soft is good.

**B. Rules**

**Rule 10.1: Spot gold two-way trigger**

- Type: swing
- Market: XAU/USD
- Timeframe: daily
- Entry: Short below $3,570; long when holding above $3,850
- Stop: close back across the trigger level
- Exit: Short: $3,400-3,500, then $3,100. Long: $3,900-4,000
- Conditions: No trade between the two levels
- Data needed: XAU/USD 4-hour and daily
- Testable: yes
- Claim: Make-or-break level $3,570
- Clarity: high

**Rule 10.2: Spot silver two-way trigger**

- Type: swing
- Market: XAG/USD
- Timeframe: daily
- Entry: Short below $42.50; long above $47.30
- Stop: close back across the trigger level
- Exit: Short: $40, then $38. Long: $50.25
- Conditions: No trade between the two levels
- Data needed: XAG/USD daily
- Testable: yes
- Claim: none
- Clarity: high

**Rule 10.3: US PPI surprise trade**

- Type: macro
- Market: gold, silver
- Timeframe: intraday to 2 days
- Entry: PPI below forecast: long; above forecast: short
- Stop: other side of the first spike (added by the note-writer, not in the article facts)
- Exit: nearest key level ($3,570 / $3,850; $42.50 / $47.30)
- Conditions: Size of surprise needed: not given
- Data needed: PPI vs forecast, 1-min prices
- Testable: yes
- Claim: Soft data lifts metals
- Clarity: medium

**C. Forecasts to track**

- Gold $3,400-3,500 and $3,100 below $3,570; or $3,900-4,000 above $3,850. Frame: this week / near term.
- Silver $38-40 below $42.50; or $50.25 above $47.30.

**D. Comment**

- The clearest gold map in this bundle: two triggers and no trade in between ($3,570-3,850).
- A stop right at the breakout level will be hit often. Use a 4-hour or daily close, or an ATR gap [analyst].
- On data days spreads widen; wait for the first 15-minute candle to close [analyst].

### Video 11: GAIL (India) shares crash 7% as JPMorgan questions valuation upside: What should investors watch? Can the stock recover? | LiveMint markets (article) | 11797310063578
Useful: YES

**A. Key points**

1. JPMorgan cut GAIL from Overweight to Neutral, target 210. Stock fell about 7%.
2. Gas trading may see negative spreads by Q4 as crude softens.
3. Breakout plan: above 203.55, target 220, stop 184.
4. Support near 185 (50-day average); resistance 196; price is below its 20-day average.

**B. Rules**

**Rule 11.1: GAIL breakout**

- Type: swing
- Market: GAIL
- Timeframe: daily
- Entry: daily close above 203.55
- Stop: 184
- Exit: 220
- Conditions: Above 50/100/200-day EMA
- Data needed: daily OHLC
- Testable: yes
- Claim: Reward/risk 0.84 [analyst]
- Clarity: high

**Rule 11.2: Soft crude hurts gas trading margin**

- Type: macro/investing
- Market: GAIL, petrochemicals, LPG
- Timeframe: quarters
- Entry: Avoid or reduce when crude falls and the stock is near the broker's target (210)
- Stop: number not given
- Exit: on downgrade or target
- Conditions: Crude fall size not given
- Data needed: Brent, segment EBITDA
- Testable: partly
- Claim: Negative spreads by Q4
- Clarity: medium

**C. Forecasts to track**

- GAIL 210 (JPMorgan). Frame: not given.
- 220 above 203.55. Frame: not given.
- Negative gas trading spreads by Q4.

**D. Comment**

- The breakout trade risks 19.55 for 16.45 (0.84 times). Poor.
- Its 220 target is above JPMorgan's 210, so the two views conflict.
- The crude link is useful: softer crude helps IndiGo but hurts GAIL's margins.

### Video 12: India's palm oil imports in November rose over 10% month-on-month, trade body says | BusinessLine markets (article) | 71816945
Useful: PARTLY

**A. Key points**

1. November palm oil imports 965,528 tonnes, up over 10%, a 15-month high, because prices fell.
2. Soyoil imports 401,164 tonnes (-39.3%); sunflower oil 114,855 tonnes (-48.7%).
3. Vegetable oil stocks 2.43 million tonnes on 1 December, highest since January 2025.

**B. Rules**

**Rule 12.1: Imports up + stocks high = do not buy edible oil**

- Type: macro
- Market: palm oil, edible oil
- Timeframe: 1-3 months
- Entry: Skip longs when imports rise over 10% in a month and stocks are at a 12-month high
- Stop: number not given
- Exit: when stocks start to fall
- Conditions: Rewritten by [analyst]
- Data needed: SEA monthly imports, stocks, palm oil price
- Testable: yes
- Claim: none
- Clarity: medium

**Rule 12.2: Palm vs soyoil switch**

- Type: macro
- Market: palm oil, soyoil
- Timeframe: 1-3 months
- Entry: Track the palm-soyoil price gap when soyoil imports fall over 35%
- Stop: number not given
- Exit: number not given
- Conditions: Gap size not given
- Data needed: monthly imports, price spread
- Testable: partly
- Claim: none
- Clarity: low

**C. Forecasts to track**

- None.

**D. Comment**

- The notes' rule (buy palm oil when imports jump) is illogical here. Its own exit, stocks at multi-month highs, was already true on day one.
- I rewrote it: high stocks mean good supply, so do not buy on import growth alone.
- The fall in soyoil and sunflower imports looks like switching to cheaper palm oil, not weak total demand only.

### Video 13: PNB Housing Finance shares rally 25% in one year- Motilal Oswal sees another 34% upside - Should you buy? Target price | LiveMint markets (article) | 11797157250750
Useful: NO — Broker call with 34% upside on PNB Housing Finance, but the price and target are missing. Re-run to get them.

### Video 14: AI trade, inflation and central bank decisions: 5 global market themes to watch this week | ET Markets (article) | 136722143
Useful: NO — General list of weekly global events; no number or rule.

### Video 15: Godrej Properties share price: ICICI Securities raises target, sees 36% upside despite 14% rally - Buy, sell or hold? | LiveMint markets (article) | 11797321741644
Useful: PARTLY

**A. Key points**

1. Godrej Properties: ICICI Securities target raised to 2,508 from 2,293 (March 2028 asset value); 36% upside.
2. H1 FY27 bookings Rs 167 billion (+7%); launches Rs 160 billion.
3. Net debt Rs 79 billion in September 2026, expected to have peaked.

**B. Rules**

**Rule 15.1: Godrej Properties target**

- Type: investing
- Market: Godrej Properties
- Timeframe: 12 months+ (frame not given)
- Entry: current price or dips
- Stop: number not given
- Exit: 2,508
- Conditions: Bookings growth, net debt below Rs 79 billion, better cash flow
- Data needed: quarterly bookings, debt
- Testable: partly
- Claim: 36% upside
- Clarity: medium

**C. Forecasts to track**

- 2,508. Frame: not stated; value is based on March 2028.
- Net debt to fall from H2 FY27 to FY29.

**D. Comment**

- The 36% upside implies a price near 1,844 [analyst].
- Bookings grew only 7% even with Rs 160 billion of launches, so demand is not clearly strong.
- Best check is operating cash flow: debt must actually fall.

### Video 16: Sensex, Nifty end flat: PSU banks slide 3%, Sun Pharma gains 4%; auto ancillaries rally | CNBC-TV18 market (article) | 20054179
Useful: NO — Market report only. Title facts: PSU banks -3%, Sun Pharma +4%, auto parts up. See Video 1 for the reason.

### Video 17: Govt allows duty-free raw sugar imports without volume cap until July 2027 | BusinessLine markets (article) | 71810052
Useful: YES

**A. Key points**

1. Raw sugar can be imported duty-free without a volume cap until July 2027.
2. The earlier quota was 10 lakh tonnes; only about 4 lakh tonnes had shipped.
3. Output estimate for 2026-27: 26.5 million tonnes, vs 27.97 million last season.
4. Trade body AISTA: 40 lakh tonnes of imports needed to keep 60 lakh tonnes of closing stock.

**B. Rules**

**Rule 17.1: Duty-free sugar caps mill prices**

- Type: macro/investing
- Market: Indian sugar stocks
- Timeframe: to July 2027
- Entry: Avoid or hedge domestic sugar mills after the uncapped duty-free notice; track port-based refiners
- Stop: number not given
- Exit: when import cost reaches the local price, output recovers, or July 2027
- Conditions: Compare import parity price with ex-mill price
- Data needed: DGFT notices, sugar prices, mill margins
- Testable: partly
- Claim: none
- Clarity: high

**C. Forecasts to track**

- 2026-27 sugar output 26.5 million tonnes.
- Policy valid to July 2027; import need about 4 million tonnes.

**D. Comment**

- Strong, dated policy rule. Open imports put a ceiling on local prices near import cost.
- Low output also supports prices, and the earlier quota was not even used. So the ceiling matters only if world prices stay low.
- Port-based refiners gain volume; split mills by type before testing.

### Video 18: Down 31% in 2026! This small-cap stock skyrockets 12% on India-US trade deal, fall in gold prices | Target, stop-loss | LiveMint markets (article) | 11797311305794
Useful: YES

**A. Key points**

1. Vaibhav Global: previous close 148.57, high 171.97; up over 12%; RSI 52.60.
2. Above the 20-day EMA (156.20) but below 50 (170.76), 100 (188.79) and 200 (206.12).
3. View: no new buying until it clears the 200-day EMA.
4. Cheaper metal helps: gold near 1,25,000 and silver below 1,50,000.

**B. Rules**

**Rule 18.1: No buying below the 200-day EMA**

- Type: swing/positional
- Market: stocks in a downtrend
- Timeframe: daily
- Entry: After a high-volume bounce, buy only on a daily close above the 200-day EMA (Vaibhav: 206.12)
- Stop: below the swing low or 20-day EMA (added by the note-writer, not in the article facts)
- Exit: trail below the 200-day EMA
- Conditions: Price was below 50, 100 and 200 EMA
- Data needed: daily OHLCV
- Testable: yes
- Claim: none
- Clarity: high

**Rule 18.2: Jewellery exporters: trade deal + falling gold**

- Type: macro/investing
- Market: Vaibhav Global, Goldiam, Renaissance Global
- Timeframe: months
- Entry: Deal announced and gold falling
- Stop: number not given
- Exit: if second-half sales do not recover
- Conditions: $44 billion US market
- Data needed: daily OHLC, US sales
- Testable: partly
- Claim: none
- Clarity: low

**C. Forecasts to track**

- Trend change only above 206.12. No target above it.

**D. Comment**

- Good general filter and easy to test. The stock was turned back almost exactly at the 50-day EMA.
- The notes' exit levels (174.80 and 197.17) are BELOW the 206.12 entry, so they cannot be targets. Treat them as resistance before entry.
- Waiting for the 200-day EMA misses the first 20% or more of a recovery.

### Video 19: Sensex, Nifty see modest gains after US Fed move, IT stocks weigh on sentiment | BusinessLine markets (article) | 71798309
Useful: YES

**A. Key points**

1. Nifty IT rose 8.8% in four sessions before the Fed, then fell nearly 2% early after it.
2. Chemicals, realty, cement, autos and PSU banks held up; IT, metals, media, oil and gas, healthcare and pharma fell.
3. Brent about $89.7, down over 6% for the month.
4. A rate gap of only about 2.5% between India and the US may slow foreign inflows.

**B. Rules**

**Rule 19.1: Book IT gains before the Fed**

- Type: swing
- Market: Nifty IT
- Timeframe: 4 sessions before a Fed decision
- Entry: Book or avoid longs if Nifty IT is up more than 8% in 4 sessions before the Fed
- Stop: n/a
- Exit: before the decision; re-enter 1-3 days later [analyst]
- Conditions: Example: +8.8%, then about -2%
- Data needed: Fed dates, Nifty IT daily
- Testable: yes
- Claim: none
- Clarity: high

**Rule 19.2: Domestic sectors during global tightening**

- Type: investing
- Market: chemicals, realty, cement, autos, PSU banks
- Timeframe: weeks to months
- Entry: Prefer domestic sectors when the Fed signals more rises
- Stop: number not given
- Exit: trail by sector strength
- Conditions: none
- Data needed: sector indices
- Testable: partly
- Claim: none
- Clarity: low

**C. Forecasts to track**

- Fed: two more rises in 2027. Foreign inflows may slow.

**D. Comment**

- The pre-Fed run-up rule is new and testable: look for any rise above 8% in 4 sessions before a Fed day.
- One event is not proof. Compare with the same rise on non-Fed days.
- The resilient-sector list aged quickly: PSU banks fell within days on the pension ruling (Video 1).

### Video 20: Nifty 50 beaters! These 5 large-cap stocks have stayed ahead across 1, 3 and 6 months. Are they in your portfolio? | ET Markets (article) | 136748248
Useful: YES

**A. Key points**

1. Five Nifty 50 stocks beat the index over 1, 3 and 6 months (to 14 December 2026).
2. Zomato (Eternal): about 11%, 28%, 61%. HCL Tech: 10%, 21%, 36%. TCS: 9%, 16%, 21%.
3. M&M: 5.76%, 16.34%, 12.47%. Eicher Motors: 10%, 11%, 9%.

**B. Rules**

**Rule 20.1: Relative strength in 1, 3 and 6 months**

- Type: swing/positional
- Market: Nifty 50 stocks
- Timeframe: monthly
- Entry: Buy stocks that beat Nifty 50 over 1, 3 AND 6 months; equal weight, review monthly [analyst]
- Stop: number not given
- Exit: sell when any of the three turns below the index [analyst]; source: when strength reverses
- Conditions: Use point-in-time index members
- Data needed: daily prices, index history
- Testable: yes
- Claim: none
- Clarity: high

**C. Forecasts to track**

- None.

**D. Comment**

- Simple relative-strength rule that is ideal for a monthly backtest.
- Figures do not fit: Eicher's 9% in 6 months cannot beat an index gain of about 10%. The index numbers (3%, 11%, 10%) may be wrong.
- Momentum works in groups, not single names. Buy all that qualify, and include past Nifty members.

### Video 21: Angel One shares climb 5% on reports of scrapping of LTCG tax in Budget 2027 | Should you buy, sell or hold? | LiveMint markets (article) | 11797236838446
Useful: NO — Angel One rose 5% on reports that long-term capital gains tax may end in Budget 2027. Only a report; no rule or level.

### Video 22: Market Outlook: Can Nifty bulls reclaim 26,300 this week? | ET Markets (article) | 136697015
Useful: PARTLY

**A. Key points**

1. A sustained move above 26,150 improves the chance of testing old highs near 26,300.

**B. Rules**

**Rule 22.1: Nifty 26,150 breakout**

- Type: swing
- Market: Nifty
- Timeframe: daily
- Entry: daily close above 26,150
- Stop: back below 26,000 [analyst]
- Exit: 26,300 (record 26,373 from Packet 04)
- Conditions: none
- Data needed: daily OHLC
- Testable: yes
- Claim: Better odds of 26,300
- Clarity: medium

**C. Forecasts to track**

- Nifty 26,300 after holding above 26,150. Frame: that week (mid-December 2026).

**D. Comment**

- Fits other sources: resistance at 26,000-26,150 (Video 23), last week's high 26,142 (Video 28).
- Three sources with the same level make 26,150 the key trigger.
- No stop; India VIX numbers were lost in the notes.

### Video 23: H-1B wage shock hits IT stocks, Infosys in focus | BusinessLine markets (article) | 71802976
Useful: YES

**A. Key points**

1. New US minimum wage levels for H-1B and similar visas start 9 February 2027 for new filings.
2. Percentiles: Level I 17 to 34, II 34 to 52, III 50 to 70, IV 67 to 88. Cost rise 20.79-33.39%.
3. Nifty IT -0.96% to 34,163.45 (low 33,964.20).
4. Nifty: support 25,500, then 25,260-25,300; resistance 26,000-26,150.

**B. Rules**

**Rule 23.1: H-1B wage cost filter**

- Type: investing
- Market: Indian IT services
- Timeframe: from 9 Feb 2027
- Entry: Underweight firms with the highest share of new H-1B staff
- Stop: number not given
- Exit: if the rule is blocked or softened
- Conditions: Cost +20.79% to +33.39% on affected staff
- Data needed: visa filings, US staff mix
- Testable: partly
- Claim: none
- Clarity: medium

**Rule 23.2: Nifty 25,500 breakdown**

- Type: swing
- Market: Nifty
- Timeframe: 1-hour/daily
- Entry: close below 25,500
- Stop: back above 25,500 (added by the note-writer, not in the article facts)
- Exit: 25,260-25,300
- Conditions: none
- Data needed: 1-hour OHLC
- Testable: yes
- Claim: none
- Clarity: high

**Rule 23.3: Nifty resistance 26,000-26,150**

- Type: swing
- Market: Nifty
- Timeframe: daily
- Entry: Book longs or short in the zone; no aggressive new longs
- Stop: above 26,150
- Exit: support 25,500 [analyst]
- Conditions: Opposite of Video 22's breakout
- Data needed: daily OHLC
- Testable: yes
- Claim: none
- Clarity: medium

**C. Forecasts to track**

- Rule starts 9 February 2027.
- Nifty 25,260-25,300 if 25,500 breaks.

**D. Comment**

- The cost rise applies only to new filings, so the effect grows over years and is smaller for firms that hire locally.
- The index fell under 1%, so the market sees it as mild.
- The Nifty short offers 200-240 points; a stop just above 25,500 needs a closing basis.

### Video 24: Building a point-in-time multi-asset research & verification engine for independent quants (bi-temporal data, CPCV/DSR, tamper-proof OOS track records | TradingQnA (article) | 200065
Useful: PARTLY

**A. Key points**

1. Forum post about a research platform for independent quants.
2. Uses data as it was known on each date (point-in-time), CPCV and the Deflated Sharpe Ratio, plus locked out-of-sample records.

**B. Rules**

**Rule 24.1: Backtest validation checklist**

- Type: other (method)
- Market: any
- Timeframe: before live use
- Entry: Use point-in-time data; CPCV; Deflated Sharpe Ratio; keep a final untouched test period
- Stop: n/a
- Exit: reject a rule that fails out of sample
- Conditions: Count every rule tried
- Data needed: full trial log, delisted stocks
- Testable: yes
- Claim: none
- Clarity: medium

**C. Forecasts to track**

- None.

**D. Comment**

- Not a trading rule, but it is the right way to test the rules in this bundle.
- With over 150 rules tested, a few will look good by luck. The Deflated Sharpe Ratio corrects for that.
- It is also a product pitch; the same methods can be done in Python.

### Video 25: The Dividend Waterfall Strategy - DRIP but Better? | Bob Sharpe | b0Ixk3dH8n0
Useful: PARTLY

**A. Key points**

1. Instead of reinvesting a dividend in the same share, use it to buy another payer that pays later ("waterfall").
2. Example: $0.23 x 500 shares of Realty Income (O) = $115; buys 2.16 shares of JEPI at $53.22.

**B. Rules**

**Rule 25.1: Dividend waterfall**

- Type: investing
- Market: US dividend shares/ETFs (O, JEPI)
- Timeframe: monthly
- Entry: Use each payout to buy the next payer before its ex-date [analyst detail]
- Stop: n/a
- Exit: n/a
- Conditions: Compare with normal reinvestment after tax
- Data needed: dividend dates, prices
- Testable: yes
- Claim: Better than normal reinvestment (implied by title)
- Clarity: medium

**C. Forecasts to track**

- None.

**D. Comment**

- Arithmetic is correct: 115 / 53.22 = 2.16. But it has no edge by itself; total return depends on what you buy.
- It can help only if you direct cash to the underweight or cheaper holding.
- US income shares; dividend tax for non-US residents reduces the benefit.

### Video 26: Nifty at 26,000: Breakout or Trap? IT, Realty & PSU Banks Set for a Massive Rally? Business News | ET Now | g-Ui3A4EuIU
Useful: YES

**A. Key points**

1. Nifty IT rose about 35% (26,000 to 35,000) in 4-4.5 months; guest sees about 20% more, near 40,000. Buy a 3-5% dip.
2. Realty index up about 25%; guest sees 25% more.
3. PSU Bank index preparing a breakout above 10,000; 12-15% more, with the top five banks up 15-40%.
4. Gold and silver: 20-25% higher in 1 to 1.5 years.
5. Defence index: 10-15% more, not a big return.

**B. Rules**

**Rule 26.1: Nifty IT dip buy**

- Type: positional
- Market: Nifty IT
- Timeframe: weeks to months
- Entry: 3-5% fall from the high (about 33,250-33,950 from 35,000 [analyst])
- Stop: number not given
- Exit: about 40,000
- Conditions: After a 35% rally
- Data needed: daily OHLC
- Testable: yes
- Claim: About 20% more upside
- Clarity: medium

**Rule 26.2: PSU Bank index 10,000 breakout**

- Type: positional
- Market: Nifty PSU Bank
- Timeframe: weekly
- Entry: weekly close above 10,000
- Stop: number not given
- Exit: +12-15% (11,200-11,500 [analyst])
- Conditions: Pension cost and the 1% ROA line (Packet 05, Video 21)
- Data needed: weekly OHLC
- Testable: yes
- Claim: none
- Clarity: medium

**C. Forecasts to track**

- Nifty IT 40,000. Frame: not given.
- Realty index +25%. Frame: not given.
- PSU Bank index +12-15% above 10,000; top five +15-40%. Frame: not given.
- Gold and silver +20-25% by about December 2027 to June 2028.
- Defence index +10-15%. Frame: not given.

**D. Comment**

- 20% from 35,000 is 42,000; 40,000 is only 14%. The text also says 30,000 is a good buying level, which does not fit a 3-5% dip (33,250-33,950).
- The PSU bank view was followed by the pension ruling, and the gold view is opposite to Videos 5 and 10.
- Every sector is bullish with no stop and no point where the view is wrong.

### Video 27: Indian Share Market king MrRakesh Jhunjhunwala interview in hindi  Aajtak | INVESTOR IDEA | mHfIGg5-UjA
Useful: NO — The captions of this Jhunjhunwala interview are too broken to read. No usable method.

### Video 28: December का सबसे Important Week! Nifty 26,000 पार या Trap? | Nifty Prediction & Bank Nifty Analysis | HOLD with Priyank | rATLGLlsYQA
Useful: YES

**A. Key points**

1. Week after the Fed rise; Nifty made a bullish candle but has two weeks of inside range.
2. Previous week high 26,142, close 25,921 (low not stated). Bullish above 26,000, the previous day's high.
3. S&P 500: weekly close below 6,950 is bearish. It fell about 2.9% from open to close after the Fed.
4. Gold: no change in the bearish plan unless 3,800 breaks; then 4,150.
5. Silver: levels $39, $37.50, $35.40; long-term target $35-36. Bullish only above $46.
6. Bitcoin: above the marked high, target 60 as heard (probably 60,000; transcript may be wrong); another fall possible in January.

**B. Rules**

**Rule 28.1: Two-week inside range breakout**

- Type: swing
- Market: Nifty
- Timeframe: weekly/daily
- Entry: Long above the previous week high 26,142; short below the previous week low (number not given)
- Stop: other side of the previous week close 25,921 [analyst]
- Exit: number not given
- Conditions: Two inside weeks; on a gap open, use 25,921 as the first reference level
- Data needed: weekly and 15-min OHLC
- Testable: yes
- Claim: none
- Clarity: medium

**Rule 28.2: Gold 3,800 trigger**

- Type: swing
- Market: XAU/USD
- Timeframe: daily
- Entry: Long only on a break above 3,800
- Stop: number not given
- Exit: 4,150
- Conditions: Bearish plan stays below 3,800
- Data needed: XAU/USD daily
- Testable: yes
- Claim: none
- Clarity: medium

**Rule 28.3: Silver staged levels**

- Type: positional
- Market: XAG/USD
- Timeframe: weeks to months
- Entry: Bearish below $46; possible buying areas $39, $37.50, $35.40
- Stop: bearish view ends above $46
- Exit: $35-36
- Conditions: none
- Data needed: XAG/USD daily
- Testable: yes
- Claim: Long-term target $35
- Clarity: medium

**Rule 28.4: S&P 500 weekly close filter**

- Type: swing
- Market: S&P 500
- Timeframe: weekly
- Entry: Bearish for the next week after a weekly close below 6,950
- Stop: number not given
- Exit: number not given
- Conditions: none
- Data needed: weekly OHLC
- Testable: yes
- Claim: none
- Clarity: medium

**C. Forecasts to track**

- Silver $35-36. Frame: long term.
- Gold 4,150 only after a break of 3,800. Frame: not given.
- S&P 500 bearish next week if it closes the week below 6,950.
- Bitcoin may fall again after December or in January.

**D. Comment**

- Using previous week's high, low and close is a simple, testable frame. It matches the PWH/PWL levels many gold traders use.
- Holiday weeks have low volume, so breakouts fail more often. Wait for a close.
- The video says Fed rise "25%"; the real figure is 25 bps (0.25%).

### Video 29: How I Find Intraday Stocks in the First 5 Minutes | VWAP + Inside Bar Strategy | Breakout with Motilal Oswal | vEt_iAmFfEY
Useful: YES

**A. Key points**

1. Choose stocks that trend with volume in the first 5 minutes (9:15-9:20).
2. The first 5-minute candle is the mother candle. The second must stay INSIDE it.
3. Enter only when a 5-minute candle CLOSES beyond the mother candle: long if price is above VWAP, short if below.
4. Coforge (28 October): entry 1,951; stop 1,920 (or 1,905); high 1,977.
5. TCS (23 November): the 6th candle gave the close above; entry 2,442; stop at that candle's low.
6. Aim is small, 5-20 points. Works only on trending days.

**B. Rules**

**Rule 29.1: First 5-minute inside bar + VWAP**

- Type: intraday
- Market: F&O stocks (Nifty 500 test)
- Timeframe: 5-min
- Entry: Candle 2 inside candle 1; later 5-min close above candle 1 high and above VWAP = long; close below candle 1 low and below VWAP = short
- Stop: inside-candle or entry-candle low (high for shorts); wider option: previous base
- Exit: at first weakness (not defined); usual gain 5-20 points; test 1R, 1.5R and 3:15 pm exit [analyst]
- Conditions: Strong first-5-minute volume; trending day
- Data needed: 5-min OHLCV, VWAP
- Testable: yes
- Claim: Works on trending days
- Clarity: high

**C. Forecasts to track**

- None.

**D. Comment**

- Best intraday rule in this packet: exact pattern, close-based entry and a VWAP filter.
- The Coforge example made at most 26 points for 31 risk (0.84 times), or 46 risk with the wide stop. Costs matter at 5-10 points.
- No win rate is given and both examples are winners. "Trending with volume" needs a number, e.g. first-candle volume 3 times its 20-day average [analyst].

### Video 30: OYO (PRISM) IPO में कितना दम? जानिए Anil Singhvi की राय | Zee Business | wI-c0KAfKC4
Useful: PARTLY

**A. Key points**

1. OYO (Prism/Oravel) IPO: price about Rs 12-13 as heard; lot about Rs 15,000.
2. Debt over Rs 8,000 crore and interest over Rs 1,300-1,400 crore. IPO money should halve both.
3. A promoter company's 20% stake is pledged. Private equity holders may sell slowly.
4. Private-market high Rs 18-20 after bonus adjustment.
5. Speaker's view: a 2-3 year holding; low-risk investors should use a stop (level not given).

**B. Rules**

**Rule 30.1: Debt-cut IPO**

- Type: investing
- Market: OYO / Prism IPO
- Timeframe: 2-3 years
- Entry: Apply or buy only if IPO money halves debt of Rs 8,000+ crore; confirm in the first two quarterly results [analyst]
- Stop: own stop (level not given)
- Exit: number not given
- Conditions: Promoter company pledge of 20%; price Rs 12-13 vs Rs 18-20 private high
- Data needed: prospectus, quarterly interest cost
- Testable: partly
- Claim: Interest cost also halves
- Clarity: medium

**C. Forecasts to track**

- Debt and interest to fall by about half after the IPO.
- Speaker's holding frame: 2-3 years.

**D. Comment**

- Halving interest would save about Rs 650-700 crore a year; this is the main reason for the IPO. Check it in the first two results.
- The pledge and later selling by funds are real risks, though the speaker says there is only one.
- A lower price than the private-market high is not proof of value. No P/E or EV/EBITDA is given.

## Top 10 most promising rules

Ranked by how clearly they can be tested and how sensible the logic is. None is proven by this packet.

1. **Spot gold two-way trigger (10.1)** — clear levels on both sides and a defined no-trade zone.
2. **First 5-minute inside bar with VWAP (29.1)** — exact intraday pattern; test costs and a fixed exit.
3. **1, 3 and 6-month relative strength (20.1)** — simple monthly momentum rule with long history available.
4. **Rupee filter for gold and silver longs (4.6)** — sound logic; can improve any MCX gold system.
5. **Book IT gains before the Fed (19.1)** — exact 8% in 4 sessions condition with known event dates.
6. **No buying below the 200-day EMA (18.1)** — easy filter to test on all bounce trades.
7. **Duty-free sugar import cap (17.1)** — dated policy with a direct effect on mill prices.
8. **Nifty 26,150 breakout (22.1)** — three separate sources point to the same level.
9. **Two-week inside range breakout (28.1)** — testable squeeze on weekly levels.
10. **US PPI surprise trade (10.3)** — public data and forecasts; needs a minimum surprise size.

## CSV

Items marked "Useful: NO" have no rows because they contain no rules.

```csv
packet,video_id,title,rule,type,market,timeframe,entry,stop,exit,conditions,data_needed,testable,claim,clarity
Packet_2026-12-15_06,71813777,"Sensex, Nifty end flat as retail inflation rises over 6% in November",Legal-cost shock in PSU banks,swing/event,PSU banks,1-5 days,Underweight or exit on the ruling; short only as a test from the next open,"announcement-day high (added by the note-writer, not in the article facts)","after the cost is quantified and price is flat for 2-3 days (added by the note-writer, not in the article facts)",Pension arrears from 1 March 2019,"ruling dates, Nifty PSU Bank",partly,Index fell 2.59% that day,medium
Packet_2026-12-15_06,71813777,"Sensex, Nifty end flat as retail inflation rises over 6% in November",MCX gold narrow range,futures,MCX gold,days,"Long near 1,25,000 on a reversal candle; short near 1,27,000","1,24,500 for longs; 1,27,500 for shorts (added by the note-writer, not in the article facts)",opposite end of the range,"Spot gold near $3,685, USD/INR near 92.25",MCX gold 1-hour,yes,"Range 1,25,000-1,27,000",high
Packet_2026-12-15_06,71813777,"Sensex, Nifty end flat as retail inflation rises over 6% in November","Sector rotation while Nifty is capped at 26,000",swing,Nifty sector indices,daily/weekly,"When Nifty is rejected at 26,000, buy the strongest sectors by relative strength (named: private banks, autos, pharma, healthcare, capital markets)",last swing low of the sector index,"Nifty closes clearly above 26,000, or the sector loses relative strength",CPI above 6%,sector indices,yes,none,medium
Packet_2026-12-15_06,136745695,"Rupee rises 0.18% to 92.01 per dollar, hits two-week high as US-India trade deal lifts sentiment",USD/INR sell near range top,macro,USD/INR,days to weeks,Short near 92.65,"above 92.75 (added by the note-writer, not in the article facts)",92.00,Strong foreign inflow ($18 billion in 2 months) and Brent below $85,"USD/INR daily, flows, Brent",yes,none,high
Packet_2026-12-15_06,136745695,"Rupee rises 0.18% to 92.01 per dollar, hits two-week high as US-India trade deal lifts sentiment","Tariff-edge exporters (duplicate of Packet 05, Video 19)",macro/investing,Indian exporters,months,After the deal is in force,number not given,when the tariff gap closes,17% vs 18-20%,sector indices,partly,none,medium
Packet_2026-12-15_06,20051880,"Fed may hike rates once more before pausing in 2027, says Yardeni Research's Ed Yardeni",January 2027 Fed rise then pause,macro,US rates,to January 2027,Rate positions before the January 2027 meeting,number not given,when the Fed signals a pause,Compare with market odds before entry,"FedWatch, 2-year yield",partly,One more 25 bps rise,medium
Packet_2026-12-15_06,20051880,"Fed may hike rates once more before pausing in 2027, says Yardeni Research's Ed Yardeni",Rotate from AI leaders to the wider market,macro/investing,US equities,months,When equal-weight S&P 500 starts to beat the cap-weight index [analyst test],number not given,number not given,"Oil stable, inflation easing",index data,partly,none,low
Packet_2026-12-15_06,20051880,"Fed may hike rates once more before pausing in 2027, says Yardeni Research's Ed Yardeni",Hold Nvidia through news noise,investing,Nvidia,long term,dips caused by sentiment only,number not given,number not given,Long-term demand unchanged,earnings,no,none,low
Packet_2026-12-15_06,20052208,Gold and silver prices fall after Fed decision: Can bullion recover in the near term,MCX gold wide range,futures,MCX gold,2-3 months,"near 1,22,000","close below 1,20,000 (added by the note-writer, not in the article facts)","1,42,500",Consolidation after the Fed rise,MCX daily,yes,none,high
Packet_2026-12-15_06,20052208,Gold and silver prices fall after Fed decision: Can bullion recover in the near term,"MCX silver wide range (duplicate of Packet 05, Video 28)",futures,MCX silver,weeks to months,"near 1,46,000","close below 1,44,000 (added by the note-writer, not in the article facts)","1,90,000",Duplicate,MCX daily,yes,none,medium
Packet_2026-12-15_06,20052208,Gold and silver prices fall after Fed decision: Can bullion recover in the near term,MCX crude range,futures,MCX crude oil,weeks,"short near 8,300 (or long near 7,200)","8,450 / 7,050 (added by the note-writer, not in the article facts)",opposite end,2027 surplus favours the short side,MCX daily,yes,none,high
Packet_2026-12-15_06,20052208,Gold and silver prices fall after Fed decision: Can bullion recover in the near term,MCX copper range,futures,MCX copper,weeks,"near 1,140","below 1,120 (added by the note-writer, not in the article facts)","1,220",sideways market,MCX daily,yes,none,high
Packet_2026-12-15_06,20052208,Gold and silver prices fall after Fed decision: Can bullion recover in the near term,MCX natural gas range,futures,MCX natural gas,weeks,near 325,"below 318 (added by the note-writer, not in the article facts)",348,sideways market; gas is very volatile,MCX daily,yes,none,high
Packet_2026-12-15_06,20052208,Gold and silver prices fall after Fed decision: Can bullion recover in the near term,Rupee filter for gold and silver longs,futures,"MCX gold, silver",daily,No new longs while USD/INR is falling AND COMEX gold is falling,cut or hedge existing longs when both fall,number not given,Trend measure not given; try price below its 20-day average [analyst],"USD/INR, COMEX, MCX daily",yes,Rupee strength speeds up domestic falls,high
Packet_2026-12-15_06,136640780,Gold heads for weekly drop as Fed signals more rate hikes,Hawkish Fed + odds above 70% = bearish metals,macro/futures,"gold, silver, platinum, palladium",days,Short or cut longs after a 25 bps rise with more signalled and FedWatch odds above 70%,number not given,number not given,Test from the close of the Fed day,"Fed dates, FedWatch, metals daily",yes,Gold lost over 3% in the week,medium
Packet_2026-12-15_06,11797224607139,"Natco Pharma shares jump 5% after 3% fall in 2026; market experts see more returns in future | Check target, stop-loss",Natco dip buy,swing,Natco Pharma,days to weeks,800-820,760,880-920,Do not chase higher,daily OHLC,yes,none,high
Packet_2026-12-15_06,11797224607139,"Natco Pharma shares jump 5% after 3% fall in 2026; market experts see more returns in future | Check target, stop-loss",Pharma wait rule,investing,pharma stocks with US FDA issues,quarters,Buy only after profit and revenue recover for more than one quarter and FDA issues close,number not given,exit if the FDA issue gets worse,none,"quarterly results, FDA letters",partly,none,medium
Packet_2026-12-15_06,11797243275228,"Gold, silver price forecast: Will US inflation data trigger a recovery or deepen market losses this week?",Spot gold two-way trigger,swing,XAU/USD,daily,"Short below $3,570; long when holding above $3,850",close back across the trigger level,"Short: $3,400-3,500, then $3,100. Long: $3,900-4,000",No trade between the two levels,XAU/USD 4-hour and daily,yes,"Make-or-break level $3,570",high
Packet_2026-12-15_06,11797243275228,"Gold, silver price forecast: Will US inflation data trigger a recovery or deepen market losses this week?",Spot silver two-way trigger,swing,XAG/USD,daily,Short below $42.50; long above $47.30,close back across the trigger level,"Short: $40, then $38. Long: $50.25",No trade between the two levels,XAG/USD daily,yes,none,high
Packet_2026-12-15_06,11797243275228,"Gold, silver price forecast: Will US inflation data trigger a recovery or deepen market losses this week?",US PPI surprise trade,macro,"gold, silver",intraday to 2 days,PPI below forecast: long; above forecast: short,"other side of the first spike (added by the note-writer, not in the article facts)","nearest key level ($3,570 / $3,850; $42.50 / $47.30)",Size of surprise needed: not given,"PPI vs forecast, 1-min prices",yes,Soft data lifts metals,medium
Packet_2026-12-15_06,11797310063578,GAIL (India) shares crash 7% as JPMorgan questions valuation upside: What should investors watch? Can the stock recover?,GAIL breakout,swing,GAIL,daily,daily close above 203.55,184,220,Above 50/100/200-day EMA,daily OHLC,yes,Reward/risk 0.84 [analyst],high
Packet_2026-12-15_06,11797310063578,GAIL (India) shares crash 7% as JPMorgan questions valuation upside: What should investors watch? Can the stock recover?,Soft crude hurts gas trading margin,macro/investing,"GAIL, petrochemicals, LPG",quarters,Avoid or reduce when crude falls and the stock is near the broker's target (210),number not given,on downgrade or target,Crude fall size not given,"Brent, segment EBITDA",partly,Negative spreads by Q4,medium
Packet_2026-12-15_06,71816945,"India's palm oil imports in November rose over 10% month-on-month, trade body says",Imports up + stocks high = do not buy edible oil,macro,"palm oil, edible oil",1-3 months,Skip longs when imports rise over 10% in a month and stocks are at a 12-month high,number not given,when stocks start to fall,Rewritten by [analyst],"SEA monthly imports, stocks, palm oil price",yes,none,medium
Packet_2026-12-15_06,71816945,"India's palm oil imports in November rose over 10% month-on-month, trade body says",Palm vs soyoil switch,macro,"palm oil, soyoil",1-3 months,Track the palm-soyoil price gap when soyoil imports fall over 35%,number not given,number not given,Gap size not given,"monthly imports, price spread",partly,none,low
Packet_2026-12-15_06,11797321741644,"Godrej Properties share price: ICICI Securities raises target, sees 36% upside despite 14% rally - Buy, sell or hold?",Godrej Properties target,investing,Godrej Properties,12 months+ (frame not given),current price or dips,number not given,"2,508","Bookings growth, net debt below Rs 79 billion, better cash flow","quarterly bookings, debt",partly,36% upside,medium
Packet_2026-12-15_06,71810052,Govt allows duty-free raw sugar imports without volume cap until July 2027,Duty-free sugar caps mill prices,macro/investing,Indian sugar stocks,to July 2027,Avoid or hedge domestic sugar mills after the uncapped duty-free notice; track port-based refiners,number not given,"when import cost reaches the local price, output recovers, or July 2027",Compare import parity price with ex-mill price,"DGFT notices, sugar prices, mill margins",partly,none,high
Packet_2026-12-15_06,11797311305794,"Down 31% in 2026! This small-cap stock skyrockets 12% on India-US trade deal, fall in gold prices | Target, stop-loss",No buying below the 200-day EMA,swing/positional,stocks in a downtrend,daily,"After a high-volume bounce, buy only on a daily close above the 200-day EMA (Vaibhav: 206.12)","below the swing low or 20-day EMA (added by the note-writer, not in the article facts)",trail below the 200-day EMA,"Price was below 50, 100 and 200 EMA",daily OHLCV,yes,none,high
Packet_2026-12-15_06,11797311305794,"Down 31% in 2026! This small-cap stock skyrockets 12% on India-US trade deal, fall in gold prices | Target, stop-loss",Jewellery exporters: trade deal + falling gold,macro/investing,"Vaibhav Global, Goldiam, Renaissance Global",months,Deal announced and gold falling,number not given,if second-half sales do not recover,$44 billion US market,"daily OHLC, US sales",partly,none,low
Packet_2026-12-15_06,71798309,"Sensex, Nifty see modest gains after US Fed move, IT stocks weigh on sentiment",Book IT gains before the Fed,swing,Nifty IT,4 sessions before a Fed decision,Book or avoid longs if Nifty IT is up more than 8% in 4 sessions before the Fed,n/a,before the decision; re-enter 1-3 days later [analyst],"Example: +8.8%, then about -2%","Fed dates, Nifty IT daily",yes,none,high
Packet_2026-12-15_06,71798309,"Sensex, Nifty see modest gains after US Fed move, IT stocks weigh on sentiment",Domestic sectors during global tightening,investing,"chemicals, realty, cement, autos, PSU banks",weeks to months,Prefer domestic sectors when the Fed signals more rises,number not given,trail by sector strength,none,sector indices,partly,none,low
Packet_2026-12-15_06,136748248,"Nifty 50 beaters! These 5 large-cap stocks have stayed ahead across 1, 3 and 6 months. Are they in your portfolio?","Relative strength in 1, 3 and 6 months",swing/positional,Nifty 50 stocks,monthly,"Buy stocks that beat Nifty 50 over 1, 3 AND 6 months; equal weight, review monthly [analyst]",number not given,sell when any of the three turns below the index [analyst]; source: when strength reverses,Use point-in-time index members,"daily prices, index history",yes,none,high
Packet_2026-12-15_06,136697015,"Market Outlook: Can Nifty bulls reclaim 26,300 this week?","Nifty 26,150 breakout",swing,Nifty,daily,"daily close above 26,150","back below 26,000 [analyst]","26,300 (record 26,373 from Packet 04)",none,daily OHLC,yes,"Better odds of 26,300",medium
Packet_2026-12-15_06,71802976,"H-1B wage shock hits IT stocks, Infosys in focus",H-1B wage cost filter,investing,Indian IT services,from 9 Feb 2027,Underweight firms with the highest share of new H-1B staff,number not given,if the rule is blocked or softened,Cost +20.79% to +33.39% on affected staff,"visa filings, US staff mix",partly,none,medium
Packet_2026-12-15_06,71802976,"H-1B wage shock hits IT stocks, Infosys in focus","Nifty 25,500 breakdown",swing,Nifty,1-hour/daily,"close below 25,500","back above 25,500 (added by the note-writer, not in the article facts)","25,260-25,300",none,1-hour OHLC,yes,none,high
Packet_2026-12-15_06,71802976,"H-1B wage shock hits IT stocks, Infosys in focus","Nifty resistance 26,000-26,150",swing,Nifty,daily,Book longs or short in the zone; no aggressive new longs,"above 26,150","support 25,500 [analyst]",Opposite of Video 22's breakout,daily OHLC,yes,none,medium
Packet_2026-12-15_06,200065,"Building a point-in-time multi-asset research & verification engine for independent quants (bi-temporal data, CPCV/DSR, tamper-proof OOS track records",Backtest validation checklist,other (method),any,before live use,Use point-in-time data; CPCV; Deflated Sharpe Ratio; keep a final untouched test period,n/a,reject a rule that fails out of sample,Count every rule tried,"full trial log, delisted stocks",yes,none,medium
Packet_2026-12-15_06,b0Ixk3dH8n0,The Dividend Waterfall Strategy - DRIP but Better?,Dividend waterfall,investing,"US dividend shares/ETFs (O, JEPI)",monthly,Use each payout to buy the next payer before its ex-date [analyst detail],n/a,n/a,Compare with normal reinvestment after tax,"dividend dates, prices",yes,Better than normal reinvestment (implied by title),medium
Packet_2026-12-15_06,g-Ui3A4EuIU,"Nifty at 26,000: Breakout or Trap? IT, Realty & PSU Banks Set for a Massive Rally? Business News",Nifty IT dip buy,positional,Nifty IT,weeks to months,"3-5% fall from the high (about 33,250-33,950 from 35,000 [analyst])",number not given,"about 40,000",After a 35% rally,daily OHLC,yes,About 20% more upside,medium
Packet_2026-12-15_06,g-Ui3A4EuIU,"Nifty at 26,000: Breakout or Trap? IT, Realty & PSU Banks Set for a Massive Rally? Business News","PSU Bank index 10,000 breakout",positional,Nifty PSU Bank,weekly,"weekly close above 10,000",number not given,"+12-15% (11,200-11,500 [analyst])","Pension cost and the 1% ROA line (Packet 05, Video 21)",weekly OHLC,yes,none,medium
Packet_2026-12-15_06,rATLGLlsYQA,"December का सबसे Important Week! Nifty 26,000 पार या Trap? | Nifty Prediction & Bank Nifty Analysis",Two-week inside range breakout,swing,Nifty,weekly/daily,"Long above the previous week high 26,142; short below the previous week low (number not given)","other side of the previous week close 25,921 [analyst]",number not given,"Two inside weeks; on a gap open, use 25,921 as the first reference level",weekly and 15-min OHLC,yes,none,medium
Packet_2026-12-15_06,rATLGLlsYQA,"December का सबसे Important Week! Nifty 26,000 पार या Trap? | Nifty Prediction & Bank Nifty Analysis","Gold 3,800 trigger",swing,XAU/USD,daily,"Long only on a break above 3,800",number not given,"4,150","Bearish plan stays below 3,800",XAU/USD daily,yes,none,medium
Packet_2026-12-15_06,rATLGLlsYQA,"December का सबसे Important Week! Nifty 26,000 पार या Trap? | Nifty Prediction & Bank Nifty Analysis",Silver staged levels,positional,XAG/USD,weeks to months,"Bearish below $46; possible buying areas $39, $37.50, $35.40",bearish view ends above $46,$35-36,none,XAG/USD daily,yes,Long-term target $35,medium
Packet_2026-12-15_06,rATLGLlsYQA,"December का सबसे Important Week! Nifty 26,000 पार या Trap? | Nifty Prediction & Bank Nifty Analysis",S&P 500 weekly close filter,swing,S&P 500,weekly,"Bearish for the next week after a weekly close below 6,950",number not given,number not given,none,weekly OHLC,yes,none,medium
Packet_2026-12-15_06,vEt_iAmFfEY,How I Find Intraday Stocks in the First 5 Minutes | VWAP + Inside Bar Strategy,First 5-minute inside bar + VWAP,intraday,F&O stocks (Nifty 500 test),5-min,Candle 2 inside candle 1; later 5-min close above candle 1 high and above VWAP = long; close below candle 1 low and below VWAP = short,inside-candle or entry-candle low (high for shorts); wider option: previous base,"at first weakness (not defined); usual gain 5-20 points; test 1R, 1.5R and 3:15 pm exit [analyst]",Strong first-5-minute volume; trending day,"5-min OHLCV, VWAP",yes,Works on trending days,high
Packet_2026-12-15_06,wI-c0KAfKC4,OYO (PRISM) IPO में कितना दम? जानिए Anil Singhvi की राय,Debt-cut IPO,investing,OYO / Prism IPO,2-3 years,"Apply or buy only if IPO money halves debt of Rs 8,000+ crore; confirm in the first two quarterly results [analyst]",own stop (level not given),number not given,Promoter company pledge of 20%; price Rs 12-13 vs Rs 18-20 private high,"prospectus, quarterly interest cost",partly,Interest cost also halves,medium
```

ALL VIDEOS DONE: 30
