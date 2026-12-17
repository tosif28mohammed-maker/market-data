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
