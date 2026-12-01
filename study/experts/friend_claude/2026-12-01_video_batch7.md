# Batch 7 of 9 - Extraction Result

Files in this batch (in order): qlhjUR62fpU, qrxMG4QHPlg, reey5M_lAzk, tY96Iz_N7sc, trGsEk7_MR4. Dates of videos: not given in any file.

---

### Video 1: Bollinger Band Edge Most Trader Fail to Discover | Trading Chanakya | https://www.youtube.com/watch?v=qlhjUR62fpU
Useful: YES

**A. Detailed notes**
1. Core observation: when price closes above the upper Bollinger Band, a strong upward move often follows. Shown on the Nifty Private Bank index (daily candles implied). Example: candle closed above upper band, the next candle broke its high, the signal candle's low was never broken, and a big up move followed.
2. Not every signal works: in one example price closed above the band, momentum came but did not sustain, and the market came back down.
3. Example: a small candle closed above the upper band, next day the market gapped up and a good up move followed.
4. Mirror on the downside: a break of the lower band is often followed by a strong down move (mentioned only; the tested strategy is long-only).
5. Signal at video time: Nifty Private Bank closed above its upper band and the next day's candle showed strong momentum; speaker will "see how long it sustains" (no target given).
6. Do NOT buy blindly on the band break. Confirm with Relative Strength (RS), the William O'Neil idea: compare the instrument with all others and trade only the strongest.
7. RS sheet tracks 34 indices (Indian sector indices plus some US indices). Ranking at video time: US S&P Top 50, US Banks, Pharma, Healthcare, Private Bank, US Nasdaq 100, Metal, Bank, Nifty 50, PSU Bank, IT.
8. RS rating method: compares 1-month, 3-month, 6-month and 12-month returns to rank strength (weights: number not given). The sheet also shows % distance from the 52-week high.
9. RS thresholds: indices >= 70 (indices move slower than stocks); stocks (from speaker's previous video) minimum 80, better 80+/90+.
10. 52-week-high filter: avoid instruments far below their 52-week high even if RS is high. US S&P Top 50 had the top RS but was ~20% below its high -> avoid. Other examples rejected: 20%, 14%, 8% below. "Closer the better." Pharma RS 93 and very close to its high; Private Bank very close; Nasdaq 100 "a bit far"; Nifty 50 at 4.4% below = close enough. Exact cutoff: number not given.
11. Nifty 50's RS had been low, then rose after a 4-5 day sharp rally.
12. Bollinger Band construction: middle line = 20-period simple moving average; bands = standard deviation around it (multiplier: number not given). Bands widen with volatility and squeeze when volatility is low.
13. Claims: "66% chance market stays inside the band, only 30% outside" (with standard 2 SD the textbook figure is ~95%; 66% matches ~1 SD - transcript may be wrong). "70% of the time the market is sideways, 30% it trends." Main money is made in the trending phase; most stop-losses get hit inside the bands, so ignore the inside-band chop and act only on band breaks.
14. THE SETUP (long only), traded through index ETFs (pick the most liquid ETF for each index):
    - Step 1: RS rating >= 70.
    - Step 2: closest to its 52-week high.
    - Step 3: "Close 50" trend filter built into the sheet ("trend + RS"; probably close above a 50-period MA - not explained, transcript may be wrong).
    - Entry: a candle closes above the upper band -> buy when that candle's high is broken.
    - Stop: 1% below the low of that signal candle (not exactly at the low).
    - Target: 3x the stop distance.
    - Portfolio: max 4 ETFs (3-4); not more than 2 from the same industry.
    - Candidates at video time: Pharma, Healthcare, Private Bank.
15. Backtest claims (2015-2026, transaction costs deducted, short-term capital gains tax NOT deducted):
    - Buy-and-hold of all ETFs: drawdown ~40%, CAGR 21%.
    - BB + RS with 4 ETFs: drawdown ~12%, CAGR ~20.5%, only one negative year (-3%).
    - Best version, 3 ETFs with RS > 70: CAGR ~24%, drawdown ~12%, two negative years; ~20-21% after STCG (speaker's estimate).
    - Rs 10 lakh in 2015 -> ~Rs 1.4 crore (speaker guesses ~Rs 1 crore or Rs 80-90 lakh after tax).
    - Equity curve flat 2017-2020; did not fall in the 2020 COVID crash.
    - Down years: market -11% while strategy +2%; market -3% while strategy +2%.
    - Note: the "one negative year" (4-ETF) and "two negative years" (3-ETF) figures are both stated.
16. Money management: risk a fixed 1% of capital per trade (Rs 5 lakh capital -> Rs 5,000 max loss, target Rs 15,000); adjust quantity to keep the loss constant. Place the target in the system and wait; it may not make money for 1-2 years.
17. Alternative "holding" version: every month buy the top 4 ETFs by RS ranking, remove those whose ranking drops, add the new top ones (no backtest numbers given for this version).
18. Claimed behaviour: makes money when the market trends fast up, protects capital when it falls fast; ETFs are less volatile than stocks, so results are more stable.

**B. Rules**

**Rule 1.1** - Rule: Long-only Bollinger + Relative Strength ETF swing: when an index ETF with RS rating >= 70 that is close to its 52-week high closes above its upper Bollinger Band, buy when price breaks that candle's high; stop 1% below that candle's low; target 3x the risk; hold max 3-4 ETFs at a time.
- Type: swing
- Market: Indian index/sector ETFs (34 indices tracked: e.g. Nifty 50, Bank, Private Bank, PSU Bank, IT, Pharma, Healthcare, Metal) plus US index ETFs listed in India (US S&P Top 50, US Banks, US Nasdaq 100)
- Timeframe: Daily candles (implied by 'next day' references; not stated explicitly)
- Entry: Signal candle = close above upper Bollinger Band (middle line 20 SMA; standard-deviation multiplier: number not given). Buy when price trades above the signal candle's high. How many days the trigger stays valid: number not given
- Stop: 1% below the low of the signal candle (the candle that closed above the upper band)
- Exit/Target: Target = entry + 3 x (entry - stop). No trailing stop and no time exit mentioned
- Conditions/filters: RS rating >= 70; close to 52-week high (8%/14%/20% below = avoid, 4.4% below = acceptable; exact cutoff not given); 'Close 50' trend filter built into the sheet (probably close above 50-period MA - not explained, transcript may be wrong); max 4 open ETFs (3-ETF version did best); max 2 ETFs from the same industry; long only; risk 1% of capital per trade
- Data needed to test: daily OHLC of all 34 indices/ETFs 2015-2026; 52-week highs; transaction costs
- Testable on history: yes
- Speaker's claim (if any): Backtest 2015-2026 (transaction costs deducted, STCG tax not deducted): 4-ETF version CAGR ~20.5%, max drawdown ~12%, only one negative year (-3%); 3-ETF version CAGR ~24%, drawdown ~12%, two negative years (~20-21% after STCG); Rs 10 lakh -> ~Rs 1.4 crore (speaker guesses ~Rs 1 crore / 80-90 lakh after tax); equity flat 2017-2020; did not fall in 2020 COVID crash; in years market fell 11% and 3% strategy made +2%. Buy-and-hold of all ETFs: CAGR 21%, drawdown ~40%
- Clarity: medium

**Rule 1.2** - Rule: Relative Strength rating: rank every index/stock by its combined 1-, 3-, 6- and 12-month returns versus all others (William O'Neil style); trade indices only with RS >= 70 and stocks only with RS >= 80 (better 90+).
- Type: other
- Market: Indian indices/ETFs and stocks; some US indices
- Timeframe: Daily data; 1/3/6/12-month lookbacks
- Entry: n/a (filter)
- Stop: n/a
- Exit/Target: n/a
- Conditions/filters: Weights of the 1/3/6/12-month returns: number not given; rating scale presumably 1-99 percentile (not stated). Indices need only 70 because they move slower than stocks; stock threshold (80/90) comes from the speaker's previous video
- Data needed to test: daily OHLC
- Testable on history: yes
- Speaker's claim (if any): Bollinger breakouts work much better on high-RS instruments
- Clarity: medium

**Rule 1.3** - Rule: 52-week-high proximity filter: only trade indices/ETFs close to their 52-week high and avoid those far below it (rejected examples: 20%, 14%, 8% below; accepted example: Nifty 50 at 4.4% below) - the closer the better.
- Type: other
- Market: Indian indices/ETFs; US index ETFs
- Timeframe: Daily
- Entry: n/a (filter)
- Stop: n/a
- Exit/Target: n/a
- Conditions/filters: Applies even when RS is high (US S&P Top 50 had top RS but ~20% below its high -> avoid). Exact maximum distance: number not given
- Data needed to test: daily OHLC; 52-week high
- Testable on history: yes
- Speaker's claim (if any): Bollinger setup works well only on instruments near their 52-week high
- Clarity: medium

**Rule 1.4** - Rule: Holding/rotation version: every month buy the top 4 ETFs by RS ranking; at each monthly review sell ETFs that have dropped out of the top ranking and replace them with the new top-ranked ETFs.
- Type: positional
- Market: Indian index/sector ETFs (same 34-index universe)
- Timeframe: Monthly rebalance
- Entry: At monthly review (exact day not given) buy ETFs ranked in the top 4 by RS
- Stop: none given
- Exit/Target: Sell when an ETF drops out of the top-4 RS ranking at the monthly review
- Conditions/filters: RS method as in the RS rule; equal weighting implied (not stated)
- Data needed to test: daily OHLC
- Testable on history: yes
- Speaker's claim (if any): No numbers given; offered as a simpler alternative for people who find trading difficult
- Clarity: medium

**Rule 1.5** - Rule: Position sizing: risk a fixed 1% of capital per trade (e.g. Rs 5 lakh capital -> max Rs 5,000 loss per trade) and keep the target at 3x that (Rs 15,000); quantity = risk amount / (entry - stop).
- Type: other
- Market: Any (used with the Bollinger + RS ETF setup)
- Timeframe: Per trade
- Entry: As per setup
- Stop: As per setup
- Exit/Target: 3R target
- Conditions/filters: Keep loss per trade constant across trades; place target in the system and do not interfere
- Data needed to test: daily OHLC
- Testable on history: yes
- Speaker's claim (if any): Strategy may not make money for 1-2 years, but makes money when the market has momentum and protects capital when the market falls fast
- Clarity: high

**Rule 1.6** - Rule: Baseline to test (speaker says do NOT trade it alone): a close above the upper Bollinger Band (20 SMA) is followed by strong upward momentum - test without the RS / 52-week-high filters to measure what those filters add.
- Type: swing
- Market: Shown on Nifty Private Bank index; any index/stock
- Timeframe: Daily (implied)
- Entry: Break of the high of the candle that closed above the upper band
- Stop: Same as main setup (1% below signal candle low); in good examples the signal candle's low was never broken
- Exit/Target: Number not given (use 3R for comparison)
- Conditions/filters: No RS or 52-week filter (baseline)
- Data needed to test: daily OHLC
- Testable on history: yes
- Speaker's claim (if any): Big momentum often follows the upper-band close; some signals fail (move did not sustain and price came back)
- Clarity: medium

**Rule 1.7** - Rule: Mirror idea (mentioned only, not part of the tested strategy): a break below the lower Bollinger Band is often followed by strong downward momentum.
- Type: swing
- Market: Indices (Nifty Private Bank chart)
- Timeframe: Daily (implied)
- Entry: Break below lower band (exact trigger not given)
- Stop: number not given
- Exit/Target: number not given
- Conditions/filters: Speaker's backtested setup is long-only; no shorting
- Data needed to test: daily OHLC
- Testable on history: partly
- Speaker's claim (if any): Strong down move often follows a lower-band break
- Clarity: low

**Rule 1.8** - Rule: Statistical claims to verify: price stays inside the Bollinger Bands ~66% of the time and outside ~30%; the market is sideways ~70% of the time and trending ~30%; most stop-losses get hit while price is inside the bands.
- Type: other
- Market: Any
- Timeframe: Daily
- Entry: n/a
- Stop: n/a
- Exit/Target: n/a
- Conditions/filters: SD multiplier not given; with the standard 2 SD a normal distribution would put ~95% inside, so the 66% figure matches ~1 SD (transcript may be wrong)
- Data needed to test: daily OHLC
- Testable on history: yes
- Speaker's claim (if any): 66% inside / 30% outside the bands; 70% sideways / 30% trending; main money is made in the trending 30%
- Clarity: low

**C. Forecasts / claims to track later** (video date not given)
1. Nifty Private Bank: fresh close above the upper Bollinger Band with strong follow-through the next day; speaker watching how long it sustains (no target).
2. Strongest candidates at video time (RS >= 70 and near 52-week high): Pharma (RS 93), Healthcare, Private Bank. Nifty 50 at 4.4% below its 52-week high with rising RS.
3. All backtest numbers in Rule 1.1 are claims to verify (CAGR 20.5%/24%, drawdown 12%, Rs 10 lakh -> Rs 1.4 crore, 2015-2026).

**D. Comment**
New vs common knowledge: combines a volatility breakout (close above upper band, buy over the high) with O'Neil-style RS and 52-week-high proximity, applied to sector ETFs rather than stocks, with a fixed 1%-below-low stop and 3R target - fully codable.
Weaknesses: RS weights, BB SD multiplier, the "Close 50" filter, the 52-week cutoff and how long a buy trigger stays valid are not defined - each choice can change results a lot.
Backtest likely includes survivorship/look-ahead risk (sector ETFs that did not exist in 2015 may have been proxied by indices; US ETFs listed in India often trade at premiums to NAV).
The "66% inside the band" statistic doesn't match a 2-SD band; check which multiplier was used.

---

### Video 2: (title not given in file) | (channel not given in file) | https://www.youtube.com/watch?v=qrxMG4QHPlg
Useful: PARTLY (mostly pattern definitions and platform promotion; no entry/stop/target numbers)

**A. Detailed notes**
1. File has no title/channel header; only the link code (qrxMG4QHPlg) is known. Content is a short pattern explainer inside a broker-platform promotion (promotion excluded).
2. Pattern definitions: rectangle = market moving sideways; triangle = the two trendlines go in opposite directions; wedge = both lines go in the same direction; pennant = similar to a triangle ("closer to a triangle"), lines in opposite directions - how a pennant differs from a triangle is not explained.
3. Claim: the market broadly respects Fibonacci retracement; on the example chart it reversed from the 50% retracement "not once, not twice, many times", and also took support/resistance at other Fibonacci levels (which levels: not given).
4. Harmonic patterns = price-action patterns built from Fibonacci ratios. Named: Bat, Crab, Shark, Gartley (details promised in a later video).
5. Gartley example: connect bottom -> top -> intermediate bottom -> top -> bottom (X-A-B-C-D) and trade the breakout. The "gaps" (leg ratios) are pre-defined and should lie near Fibonacci numbers, heard as ".7721.6%" and "1.23%" (probably ~0.77, ~1.6 and ~1.23 - transcript may be wrong).
6. Claim: the example was neither a double top nor a double bottom, yet the market went up a lot after the Gartley pattern and gave good returns.
7. Instrument, timeframe, entry trigger, stop and target: not given.

**B. Rules**

**Rule 2.1** - Rule: Fibonacci 50% retracement acts repeatedly as support/resistance: after a swing, price tends to reverse from the 50% retracement level (other Fibonacci levels also mentioned, without numbers).
- Type: swing
- Market: not given
- Timeframe: not given
- Entry: number not given
- Stop: number not given
- Exit/Target: number not given
- Conditions/filters: Method for choosing the swing high/low not given
- Data needed to test: daily OHLC
- Testable on history: partly
- Speaker's claim (if any): On the example chart the market respected the 50% retracement 'not once, not twice, many times'
- Clarity: low

**Rule 2.2** - Rule: Gartley harmonic pattern: mark five swing points (bottom -> top -> intermediate bottom -> top -> bottom, i.e. X-A-B-C-D) whose leg ratios are near Fibonacci numbers, then trade the breakout of the pattern.
- Type: swing
- Market: not given
- Timeframe: not given
- Entry: Breakout of the pattern (exact level and direction rule not given)
- Stop: number not given
- Exit/Target: number not given
- Conditions/filters: Leg ratios heard as '.7721.6%' and '1.23%' - probably about 0.77, 1.6 and 1.23 (transcript may be wrong); bat, crab and shark patterns named but not defined
- Data needed to test: daily OHLC (swing-point detection)
- Testable on history: partly
- Speaker's claim (if any): Example chart was neither a double top nor a double bottom, yet the Gartley breakout gave a large up move
- Clarity: low

**Rule 2.3** - Rule: Consolidation pattern definitions: rectangle = sideways range; triangle = two trendlines sloping in opposite directions (converging); wedge = both trendlines sloping in the same direction; pennant = small triangle-like pattern with lines in opposite directions.
- Type: other
- Market: not given
- Timeframe: not given
- Entry: not given
- Stop: not given
- Exit/Target: not given
- Conditions/filters: Definitions only - no trade rules given
- Data needed to test: daily OHLC
- Testable on history: partly
- Speaker's claim (if any): none
- Clarity: medium

**C. Forecasts / claims to track later**
None (no market views). Claims only: 50% Fibonacci retracement is repeatedly respected; Gartley breakouts give good returns.

**D. Comment**
Nothing new beyond textbook definitions. The Fibonacci "respect" claim is shown on a hand-picked chart (hindsight bias) and needs an objective swing-point definition before it can be tested.
Gartley ratios are garbled in the transcript and no stop/target is given, so a test would need standard published Gartley ratios rather than the speaker's.

---

### Video 3: 17 YEARS to Get Their First Order 🤯 | Trading & Investing 1M+ | https://www.youtube.com/watch?v=reey5M_lAzk
Useful: NO - the transcript contains only the standard disclaimer line ("Investment in securities market are subject to market risks..."); no spoken content was captured, so there is nothing to extract.

---

### Video 4: Which Stocks Benefit From Nvidia’s Blow-Up? | WAYT? | The Compound | https://www.youtube.com/watch?v=tY96Iz_N7sc
Useful: PARTLY (US-market news commentary; a few testable research findings and many forecasts; personal/gossip content excluded)

Video date: not given. Context (Nvidia Q3 FY2027 results released 'after the close' that day, show on a Tuesday, BofA survey 'came out yesterday', US midterms already held) suggests around November 2026.

**A. Detailed notes**
1. Context (per the hosts): tech stocks in a sharp sell-off after Nvidia's CEO resigned; a board-led independent investigation, a reported SEC probe, and congressional testimony scheduled for 1 December (his lawyers the next day). Personal allegations discussed on the show are left out as non-market content.
2. Nvidia Q3 FY2027 results (after close): beat-and-raise; revenue beat by ~$6B ("छह अरब"); data-center revenue up 30x since 2023; FY27 year-to-date revenue $293B with Q4 still to come, already ahead of all of FY26 after three quarters; FY23 (pre-ChatGPT) revenue $27B -> heading past $300B this year. Earlier growth ~100% with ~70% margins.
3. Buyback: additional $150B authorization (announced in September). Host reads it as "at 11x forward earnings, we'll take it" (implies ~11x forward P/E; transcript may be wrong). Host: if the board is serious, it should execute the buyback now while everyone sells.
4. Price levels quoted: record high 220-240; market cap >$5T heading toward $6T at peak, now ~$3.5T; ~36% below the high touched ~3 weeks earlier; down 9 straight days; "panic open" low ~150, retouched that day; after-hours ~160 (up on results). One host might trim if it gets back to 180-185.
5. Hosts' valuation view: stock traded at a discount to the market for ~1.5 years despite ~100% growth and ~70% margins; at $6T it cannot trade at a premium (it would "swallow the market"); the bigger a stock gets the more asymmetric the risk (good news moves it less than sudden bad news).
6. Competition: Nvidia had 80-90% revenue share in 2024-25 but only 28% of announced frontier-lab compute agreements (later in the show the same chart is quoted as 20%; Broadcom 23%, AMD GPUs 18%) - numbers inconsistent, transcript may be wrong. Customers (Meta, Amazon, Alphabet) build their own chips (TPUs, ASICs); Broadcom makes custom chips for Nvidia's top customers; CUDA keeps GPU demand but the debate moves to cost per unit of compute.
7. Prediction market chart: probability the ex-CEO returns as CEO = 12.5% (as of 3:00 pm that day); Polymarket similar for end-2026/end-2027. Host: the only way back is if the stock falls ~70% or revenue falls ~20%.
8. Hosts disagree on the bottom: one would not rush to buy if not already owning (AI trade now under scrutiny: circular financing, accounting; "we won't go back to the first 3-year phase of the AI trade"); the other says the low can easily hold for a few months because memories are short. Both: rallies may be sold; one host does not think the bottom is in. Gene Munster (quoted) is buying more and says it will be the best-performing tech stock through next year.
9. Beneficiaries discussed:
    - OpenAI and Anthropic (largest compute buyers): bargaining power shifts from chip vendors to compute buyers; next GPU contracts priced against Nvidia; Anthropic said it stood up cloud instances on AMD Helios racks in 3 days.
    - Mag-7 investors who dislike the capex supercycle (any slowdown in capex welcomed).
    - AMD: biggest forward-EPS revision, +3.7% in ~1.5 weeks; only other maker of rack-scale AI systems (Helios vs Vera Rubin); data-center revenue +97% to $8.5B last quarter (transcript says "Nvidia" but context is AMD - transcript may be wrong); Q4 guide "$17B", "66% growth at midpoint" (numbers inconsistent - transcript may be wrong). Hyperscaler procurement (Microsoft, Meta, Oracle) must show supplier-concentration plans. Stock down the last 2 days with the AI sell-off.
    - HPE: builds the racks that house AMD chips (Dell is Nvidia-centric); each rack moving from Nvidia to AMD likely raises HPE's bill-of-materials share; raised FY2027 networking and growth outlook citing Helios; forward P/E halved since October.
    - Astera Labs: forward P/E from 110 (June) to 46x; "Switzerland of connectivity" - sells a non-Nvidia equivalent of NVLink, gains if data centers mix chips (Trainium, TPU, AMD); second-biggest EPS revision after AMD; Q3 revenue $585M (+154% YoY); Q4 guide $730-750M; 70% of revenue from one customer.
    - Apple: safest place for money leaving Nvidia (big enough to absorb it); opposite story (cash-paying consumers, ~2.5B devices, no data-center exposure); CFO said memory prices are 100% of its margin pressure; iPhone 18 Pro/Pro Max raised $100 due to memory; a less aggressive Nvidia could ease memory costs. Apple +30% in 2026 vs Nvidia -16%. Apple fell 4% after its last report despite a good quarter (memory/margin worries).
    - US national-security angle: stricter export controls more likely (not a trade rule).
10. Adam Parker research: penalty for missing estimates is harsher for cheap stocks than for expensive ones, and the harshest for cheap stocks in 25 years; valuation does not protect misses; cheap stocks that fell a lot before earnings do not de-risk the event (Nike -40% in 3 months as example). Universe: top 2000 stocks.
11. Semis valuation: cap-weighted forward earnings yield (inverse P/E) of semis + semi equipment; historically after its peaks, average estimated earnings growth 3 months later is 20% lower. Parker expects no 20% cut this cycle (economy resilient); host agrees demand "is not slowing at all" per earnings reports.
12. Forced-selling mechanics: multi-manager "pod shops" (Millennium, Citadel, Point72) all hold the same semis; redemptions, margin calls and cut traders force selling regardless of fundamentals; multiples become arbitrary (SMH could trade at 22x or 12x next year).
13. Neoclouds expected to scale back 2027-2028 plans (not cancel existing projects); semis expecting to sell 30-50% of output to them will see estimate cuts; declines will be exaggerated by leverage and V-recovery hopes; stocks won't return to July highs if next quarter disappoints.
14. Sentiment: BofA Global Fund Manager Survey - net % overweight tech fell 25 percentage points, the biggest one-month drop since 2006. Retail (Robinhood) bought a record amount of single stocks last week, Nvidia the top name; daily retail imbalance mostly net buying through Friday. Host sides with retail ("right more than wrong this cycle"); "I'll tell you in six months."
15. Anthropic IPO on Thursday: price talk $70-78; host expects $90-100 on day one if it opens there; Hyperliquid pre-IPO implied market cap "1.69" (unit not given - transcript may be wrong) holding up.
16. Housing debate: a guest argued for a housing boom; host disagrees. Market leads the economy by 6-12 months at turning points, but housing stocks show no turn: home construction ETF, Lennar (heard "एलएआर"; Berkshire bought another ~$1B, <1% of its stock portfolio), Home Depot "less bad", Sherwin-Williams in no-man's-land, Builders FirstSource falling, Floor & Decor weak. Mortgage rates back above 7%; existing home sales at a 6-year low; new homes doing better than existing. Floor & Decor: 20 consecutive quarters of falling transactions, average unit volume down 25%. Host: a boom needs 3-4% mortgage rates, which won't happen without a recession; "Fed has to hike in December" (as heard - transcript may be wrong).
17. Mystery chart: Berkshire Hathaway (with 50-day MA) went from 500 to 600 since 1 October after breaking out of consolidation; host says people missed it because they have no system and chase whatever is flashing.
18. Position-concentration rule (replayed July clip "I give you permission to sell Nvidia"): after the stock tripled/quadrupled and split, if it dominates your portfolio, trim; don't let a 5% position become 8%; ask how you would size it if today were the starting point - not a correction call.

**B. Rules**

**Rule 4.1** - Rule: Valuation does not protect against earnings misses: cheap stocks that miss estimates fall more than expensive stocks that miss - do not hold a stock into results just because it is cheap.
- Type: swing
- Market: US stocks (top 2000 by market cap)
- Timeframe: Earnings-announcement window (days not given)
- Entry: not given (avoidance filter)
- Stop: not given
- Exit/Target: Avoid/exit cheap names before results (implied)
- Conditions/filters: 'Cheap' = low valuation (P/E bucket cutoffs not given)
- Data needed to test: fundamentals (forward P/E); EPS estimates vs actuals; earnings dates; daily OHLC
- Testable on history: yes
- Speaker's claim (if any): Adam Parker: penalty for misses has been harsher for cheap than for expensive stocks, and the harshest for cheap stocks in the last 25 years
- Clarity: medium

**Rule 4.2** - Rule: A big pre-earnings drop does not de-risk the event: stocks that are already down sharply and cheap before results (example Nike -40% in 3 months) can still fall hard on a miss.
- Type: swing
- Market: US stocks
- Timeframe: 3-month pre-earnings drawdown + earnings reaction
- Entry: not given
- Stop: not given
- Exit/Target: not given
- Conditions/filters: Drawdown example: 40% in 3 months
- Data needed to test: daily OHLC; earnings dates; EPS estimates
- Testable on history: yes
- Speaker's claim (if any): Stocks that fall a lot before earnings and are cheap do not lower their risk into results (Adam Parker)
- Clarity: medium

**Rule 4.3** - Rule: Semiconductor valuation signal: when the cap-weighted forward earnings yield (1/forward P/E) of semis + semi equipment peaks, average estimated earnings growth 3 months later has historically been 20% lower.
- Type: macro
- Market: US semiconductors and semi equipment
- Timeframe: 3 months after a forward-earnings-yield peak
- Entry: not given
- Stop: not given
- Exit/Target: not given
- Conditions/filters: Peak definition not given
- Data needed to test: fundamentals (sector forward EPS estimate history); daily prices
- Testable on history: yes
- Speaker's claim (if any): Historically ~20% lower estimated earnings growth 3 months after FEY peaks; Parker (and host) think this cycle will NOT see the 20% cut because the economy is resilient and demand is not slowing
- Clarity: medium

**Rule 4.4** - Rule: After a sector shock, favour the stocks with the biggest upward revisions to 12-month forward EPS estimates (example: AMD +3.7% in ~1.5 weeks, Astera Labs second).
- Type: positional
- Market: US semis / AI hardware
- Timeframe: Revisions over ~1.5 weeks; holding period not given
- Entry: Buy top forward-EPS-revision names (implied; not stated as a formal rule)
- Stop: not given
- Exit/Target: not given
- Conditions/filters: Chart used: scatter of 12-month forward EPS change vs price change
- Data needed to test: EPS estimate revisions; daily OHLC
- Testable on history: yes
- Speaker's claim (if any): AMD had the biggest forward EPS revision (+3.7% in ~1.5 weeks) after the Nvidia news; the market is 'moving quickly'
- Clarity: low

**Rule 4.5** - Rule: Supplier-concentration rotation: when a dominant supplier is weakened, buy its direct rival (AMD), the rival's system integrator (HPE - each rack moving from Nvidia to AMD raises HPE's bill-of-materials share) and vendor-neutral connectivity (Astera Labs); big compute buyers (OpenAI, Anthropic) gain pricing power.
- Type: positional
- Market: US AI hardware
- Timeframe: not given
- Entry: not given
- Stop: not given
- Exit/Target: not given
- Conditions/filters: HPE forward P/E halved since October and raised FY2027 networking/growth outlook citing Helios; Astera forward P/E 110 (June) -> 46x, Q3 revenue $585M (+154% YoY), Q4 guide $730-750M, 70% of revenue from one customer
- Data needed to test: news; fundamentals; daily OHLC
- Testable on history: partly
- Speaker's claim (if any): AMD, HPE, Astera Labs, OpenAI and Anthropic are winners from Nvidia's blow-up
- Clarity: medium

**Rule 4.6** - Rule: Mega-cap safe-haven rotation: money leaving a blown-up mega-cap flows to the biggest mega-cap with the opposite story (Apple: consumers pay cash, 2.5B devices, no data-center exposure, and a less aggressive Nvidia may ease memory prices).
- Type: positional
- Market: US mega caps
- Timeframe: 2026 YTD
- Entry: not given
- Stop: not given
- Exit/Target: not given
- Conditions/filters: Apple CFO: memory prices = 100% of margin pressure; iPhone 18 Pro/Pro Max prices raised $100 due to memory; Apple fell 4% after its last report despite a good quarter
- Data needed to test: daily OHLC; news
- Testable on history: partly
- Speaker's claim (if any): Apple +30% in 2026 vs Nvidia -16%
- Clarity: low

**Rule 4.7** - Rule: Sentiment divergence: when the BofA Global Fund Manager Survey shows a record drop in tech overweight (net % overweight tech -25 points, largest one-month drop since 2006) while retail (Robinhood) buys a record amount of single stocks (mainly Nvidia), the hosts side with retail - check tech performance over the next 6 months.
- Type: macro
- Market: US tech
- Timeframe: 6 months
- Entry: not given
- Stop: not given
- Exit/Target: not given
- Conditions/filters: FMS is monthly; retail flow = daily retail buy/sell imbalance
- Data needed to test: other (BofA FMS history, retail flow data); index prices
- Testable on history: partly
- Speaker's claim (if any): Retail has been right more often than wrong in this cycle; outcome 'in six months'
- Clarity: low

**Rule 4.8** - Rule: Concentration trim rule: after a stock has run up strongly (e.g. 3-4x plus a split), trim it rather than letting the position keep growing (example: don't let a 5% position become 8%); size it as if today were the starting point.
- Type: investing
- Market: Any
- Timeframe: Portfolio review (frequency not given)
- Entry: n/a
- Stop: n/a
- Exit/Target: Trim back toward intended weight (target weight: number not given)
- Conditions/filters: Trigger: position materially above original size; 5% -> 8% example
- Data needed to test: daily OHLC (portfolio simulation)
- Testable on history: yes
- Speaker's claim (if any): Hosts' July show ('permission to sell Nvidia') came before the blow-up; not a correction call
- Clarity: medium

**Rule 4.9** - Rule: Housing turn signal: the stock market leads the economy by 6-12 months at turning points, so housing stocks (home construction ETF, Lennar, Home Depot, Sherwin-Williams, Builders FirstSource, Floor & Decor) must turn up before any housing boom; a boom also needs 30-year mortgage rates back at 3-4%.
- Type: macro
- Market: US housing stocks
- Timeframe: 6-12 month lead
- Entry: not given
- Stop: not given
- Exit/Target: not given
- Conditions/filters: Mortgage rates back above 7%; existing home sales at a 6-year low; Floor & Decor 20 straight quarters of falling transactions, average unit volume -25%
- Data needed to test: daily OHLC of housing stocks/ETF; mortgage-rate series; existing home sales
- Testable on history: partly
- Speaker's claim (if any): No housing boom within the next year; 3-4% mortgage rates only come with a recession
- Clarity: medium

**Rule 4.10** - Rule: Mega-cap breakout from consolidation: buy a top-10 mega-cap when it breaks out of a multi-month consolidation (example Berkshire Hathaway, shown with 50-day MA, ran from 500 to 600 after 1 October).
- Type: positional
- Market: US mega caps
- Timeframe: Daily; 50-day MA on chart
- Entry: Breakout above consolidation range (range length/definition not given)
- Stop: not given
- Exit/Target: not given
- Conditions/filters: 50-day MA shown but its use not explained
- Data needed to test: daily OHLC
- Testable on history: partly
- Speaker's claim (if any): Berkshire 500 -> 600 since 1 Oct after the breakout; people missed it because they have no system
- Clarity: low

**C. Forecasts / claims to track later** (date not given; context suggests ~November 2026)
1. Nvidia: one host does not think the bottom is in and expects rallies to be sold; the other thinks the low (~150 "panic open") could hold for months. One host may trim at 180-185. Gene Munster (quoted): Nvidia will be the best-performing tech stock through next year.
2. Probability the ex-CEO returns as CEO: 12.5% (prediction market, that day).
3. AI trade will not return to its first-3-year phase (more scrutiny of circular financing and accounting).
4. Semis: Parker - no 20% cut in estimated earnings growth within 3 months this cycle. Host - neocloud cutbacks will cut 2027-28 estimates for suppliers; semis won't regain July highs if next quarter disappoints.
5. Winners from the Nvidia blow-up: AMD, HPE, Astera Labs, Apple, OpenAI, Anthropic.
6. BofA FMS record tech de-rating vs record retail buying: "I'll tell you in six months" - check US tech ~6 months after the video.
7. Anthropic IPO (Thursday after the video): price talk $70-78; host forecasts $90-100 on day one if it opens there.
8. Housing: no housing boom in the next year; mortgage rates won't return to 3-4% without a recession; "Fed has to hike in December" (transcript may be wrong).
9. Berkshire Hathaway breakout (500 -> 600 since 1 Oct) - track whether it holds.

**D. Comment**
US news show, not a trading system; little applies directly to Indian markets. The useful testable ideas are research findings: earnings-miss asymmetry for cheap stocks, estimate-revision momentum, semis forward-earnings-yield peaks, and FMS sentiment extremes - all of which can be ported to Nifty 500 stocks if estimate data is available.
Weaknesses: hosts own the stocks discussed; several numbers are garbled by the translation (AMD vs Nvidia data-center figures, 28% vs 20% share, "hike" vs "cut"); beneficiaries are narratives without entry/exit rules.

---

### Video 5: Save Future Trading Cost Using Synthetic Options (100% Working) | Trading Chanakya | https://www.youtube.com/watch?v=trGsEk7_MR4
Useful: YES (execution/cost method, not a signal)

**A. Detailed notes**
1. Problem: one Nifty futures intraday round trip (1 lot) costs about Rs 1,000. Buy side ~Rs 104 (Rs 20 brokerage + exchange transaction charges, GST, SEBI fee, stamp duty, investor protection fund; no STT on the buy). Sell side ~Rs 900, of which STT ~Rs 836, ~Rs 10 other charges, SEBI fee, IPF, Rs 20 brokerage. Reason given: STT on F&O was recently raised to reduce F&O trading.
2. At 2 trades/day (~40 trades/month) that is ~Rs 40,000/month in costs.
3. Nifty lot size 65: a 100-point move = Rs 6,500 profit or loss per lot.
4. Synthetic long future: buy ATM call + sell the put of the SAME strike and SAME expiry (example: buy 25,700 CE, sell 25,700 PE). ATM or one strike either side is fine. Synthetic short: buy put + sell call of the same strike/expiry. P&L tracks futures 1:1 (+100 points = +Rs 6,500; -100 = -Rs 6,500).
5. Expiry choice: nearest weekly expiry (example had 2 days to expiry). For strategies that hold a long time use normal futures (the cost impact is small over long holds). Best for intraday or 1-2 day trades.
6. Example costs (2 days to expiry, call ~Rs 130/131, put ~Rs 89): call buy ~Rs 28 (Rs 20 brokerage + ~Rs 8.35 other), call exit ~Rs 40 -> ~Rs 70; put buy ~Rs 26-27, put exit ~Rs 35 -> ~Rs 70; total ~Rs 140 vs ~Rs 1,000 for futures.
7. Cost rises with premium: with ~7 days to expiry premiums may be ~Rs 200-250 (about double), so cost may be ~Rs 200-250. Average Rs 150-200; across the week it should not exceed ~Rs 160-170.
8. Brokerage: synthetic = 4 orders; at Rs 20/order = Rs 80 of the Rs 140 (statutory part ~Rs 60). At Rs 10/order -> ~Rs 100 total; at Rs 5/order -> ~Rs 80; zero brokerage -> ~Rs 60. Brokers at Rs 5/lot, Rs 9/lot, Rs 10/order exist (names excluded).
9. Drawback: stop-loss/target is harder because the position lives on two option charts. Fix: broker feature for combined P&L-based stop/target, or price alerts on the Nifty chart (example: bought at 25,500, exit if 100 points down, book at 150 points up) and exit both legs manually.
10. STT can be set off against profits for tax, but not when the trader is in loss, so the saving is real for losing traders.

**B. Rules**

**Rule 5.1** - Rule: Replace a Nifty futures trade with a synthetic future: long = buy ATM call + sell put of the same strike and same (nearest weekly) expiry; short = buy ATM put + sell call of the same strike/expiry - P&L tracks futures 1:1 while round-trip cost drops from ~Rs 1,000 to ~Rs 140.
- Type: options
- Market: Nifty index options (instead of Nifty futures)
- Timeframe: Intraday to 1-2 days
- Entry: Same signal you would use for futures; strike ATM (or one strike either side); nearest weekly expiry
- Stop: Same as the futures stop, managed via a combined-P&L stop in the broker platform or a price alert on the Nifty chart (manual exit of both legs)
- Exit/Target: Same as the futures target; exit both legs together
- Conditions/filters: Lot size 65 (100-point move = Rs 6,500 per lot); use regular futures for longer holds; margin for the short leg not discussed
- Data needed to test: options chain (bid/ask/premiums by expiry); Nifty futures 1-min/5-min; cost schedule (STT, exchange, GST, stamp, brokerage)
- Testable on history: yes
- Speaker's claim (if any): Futures round trip ~Rs 1,000 (buy ~Rs 104, sell ~Rs 900 incl. STT ~Rs 836); synthetic ~Rs 140 (call leg ~Rs 28 + ~Rs 40; put leg ~Rs 26-27 + ~Rs 35); at 40 trades/month futures costs ~Rs 40,000; synthetic 'works exactly like futures'
- Clarity: high

**Rule 5.2** - Rule: Cost depends on premium level: use the nearest weekly expiry; cost is ~Rs 140 with 2 days to expiry (call ~Rs 130, put ~Rs 89) but can roughly double to ~Rs 200-250 with 7 days left when premiums are ~Rs 200-250.
- Type: options
- Market: Nifty
- Timeframe: Weekly expiry cycle
- Entry: n/a
- Stop: n/a
- Exit/Target: n/a
- Conditions/filters: Nearest weekly expiry; costs rise with option premium
- Data needed to test: options chain by days-to-expiry; cost schedule
- Testable on history: yes
- Speaker's claim (if any): Average cost Rs 150-200; across the whole week should not exceed ~Rs 160-170
- Clarity: high

**Rule 5.3** - Rule: Brokerage choice for synthetics: 4 orders per round trip (2 legs in, 2 out), so at Rs 20/order brokerage is Rs 80 of the Rs 140 and statutory cost is ~Rs 60; at Rs 10/order total ~Rs 100, at Rs 5/order ~Rs 80, at zero brokerage ~Rs 60.
- Type: other
- Market: Nifty options
- Timeframe: Per round trip
- Entry: n/a
- Stop: n/a
- Exit/Target: n/a
- Conditions/filters: Brokers charging Rs 5/lot, Rs 9/lot or Rs 10/order mentioned; futures need only 2 orders (Rs 40 brokerage)
- Data needed to test: cost schedule
- Testable on history: yes
- Speaker's claim (if any): Synthetic round trip can be brought to ~Rs 60-100 vs Rs 1,000 for futures
- Clarity: high

**Rule 5.4** - Rule: Use synthetics only for short holds (intraday / 1-2 days); for long holding periods trade regular futures, because weekly synthetics expire quickly and the cost saving matters less over long holds.
- Type: futures
- Market: Nifty
- Timeframe: Holds longer than ~2 days -> futures
- Entry: n/a
- Stop: n/a
- Exit/Target: n/a
- Conditions/filters: Choose instrument by expected holding period
- Data needed to test: options chain; futures data; cost schedule
- Testable on history: yes
- Speaker's claim (if any): Transaction cost impact is small for long holds
- Clarity: medium

**Rule 5.5** - Rule: Illustrative trade (example only, no entry signal given): Nifty bought at 25,500 with stop 100 points below and target 150 points above; with synthetics, put price alerts on the Nifty chart at these levels and exit both legs when hit.
- Type: intraday
- Market: Nifty
- Timeframe: Intraday
- Entry: 25,500 (example)
- Stop: 100 points below entry
- Exit/Target: 150 points above entry
- Conditions/filters: Example only to show the stop/target handling drawback
- Data needed to test: 1-min/5-min Nifty
- Testable on history: partly
- Speaker's claim (if any): none
- Clarity: low

**C. Forecasts / claims to track later**
No market forecasts. Cost claims to verify against the current NSE charge schedule and a real options chain: futures round trip ~Rs 1,000 (STT ~Rs 836 on the sell side), synthetic ~Rs 140 (Rs 60-100 with cheaper brokerage), and 1:1 tracking of futures P&L.

**D. Comment**
Not a signal but a cost-execution swap that can be applied to every intraday Nifty-futures rule in other batches - worth testing on its own.
Ignored costs: bid-ask spread and slippage on two legs (often larger than the STT saved when legs are filled separately), margin on the short leg, and the small difference between synthetic and futures (interest/carry, early-week premium levels).
Weekly expiries also bring expiry-day risk and rollover cost if a trade is held past expiry.

---

## Top 10 most promising rules (this batch)
1. **Rule 1.1 - Bollinger close above upper band + RS >= 70 + near 52-week high, ETF swing (qlhjUR62fpU):** fully specified entry/stop/target on daily data, with concrete backtest claims (CAGR 20.5-24%, drawdown 12%) to confirm or reject.
2. **Rule 1.4 - Monthly top-4 RS ETF rotation (qlhjUR62fpU):** very simple, low-turnover, easy to compare against Rule 1.1 and buy-and-hold.
3. **Rule 1.2 + 1.3 - RS rating >= 70 with 52-week-high proximity as a filter (qlhjUR62fpU):** a reusable filter that can be bolted onto any setup in the other batches.
4. **Rule 5.1 - Synthetic futures instead of Nifty futures (trGsEk7_MR4):** deterministic cost cut (~Rs 1,000 -> ~Rs 140 per lot); test real fills/slippage before applying to all intraday futures strategies.
5. **Rule 1.6 - Bare upper-band close baseline (qlhjUR62fpU):** needed to prove the speaker's main claim that the RS filter is what creates the edge.
6. **Rule 4.1 - Cheap stocks punished more on earnings misses (tY96Iz_N7sc):** clean, data-driven hypothesis; can be ported to Nifty 500 with results dates and estimates.
7. **Rule 4.4 - Forward EPS revision leaders after a sector shock (tY96Iz_N7sc):** estimate-revision momentum is a known factor; easy to test where estimate history exists.
8. **Rule 5.2 - Weekly-expiry cost vs days to expiry (trGsEk7_MR4):** tells whether synthetics are only cheap late in the week; refines Rule 5.1.
9. **Rule 1.8 - Bollinger inside/outside statistics (qlhjUR62fpU):** quick check that also reveals which SD multiplier the speaker's numbers fit.
10. **Rule 2.1 - Fibonacci 50% retracement as support/resistance (qrxMG4QHPlg):** simple to code with a swing-point algorithm; good candidate to confirm or kill a popular belief.

## CSV - all rules from all videos

Video reey5M_lAzk has no rules (transcript is only a disclaimer), so it has no rows.

```csv
video_id,title,rule,type,market,timeframe,entry,stop,exit,conditions,data_needed,testable,claim,clarity
qlhjUR62fpU,Bollinger Band Edge Most Trader Fail to Discover,"Long-only Bollinger + Relative Strength ETF swing: when an index ETF with RS rating >= 70 that is close to its 52-week high closes above its upper Bollinger Band, buy when price breaks that candle's high; stop 1% below that candle's low; target 3x the risk; hold max 3-4 ETFs at a time.",swing,"Indian index/sector ETFs (34 indices tracked: e.g. Nifty 50, Bank, Private Bank, PSU Bank, IT, Pharma, Healthcare, Metal) plus US index ETFs listed in India (US S&P Top 50, US Banks, US Nasdaq 100)",Daily candles (implied by 'next day' references; not stated explicitly),Signal candle = close above upper Bollinger Band (middle line 20 SMA; standard-deviation multiplier: number not given). Buy when price trades above the signal candle's high. How many days the trigger stays valid: number not given,1% below the low of the signal candle (the candle that closed above the upper band),Target = entry + 3 x (entry - stop). No trailing stop and no time exit mentioned,"RS rating >= 70; close to 52-week high (8%/14%/20% below = avoid, 4.4% below = acceptable; exact cutoff not given); 'Close 50' trend filter built into the sheet (probably close above 50-period MA - not explained, transcript may be wrong); max 4 open ETFs (3-ETF version did best); max 2 ETFs from the same industry; long only; risk 1% of capital per trade",daily OHLC of all 34 indices/ETFs 2015-2026; 52-week highs; transaction costs,yes,"Backtest 2015-2026 (transaction costs deducted, STCG tax not deducted): 4-ETF version CAGR ~20.5%, max drawdown ~12%, only one negative year (-3%); 3-ETF version CAGR ~24%, drawdown ~12%, two negative years (~20-21% after STCG); Rs 10 lakh -> ~Rs 1.4 crore (speaker guesses ~Rs 1 crore / 80-90 lakh after tax); equity flat 2017-2020; did not fall in 2020 COVID crash; in years market fell 11% and 3% strategy made +2%. Buy-and-hold of all ETFs: CAGR 21%, drawdown ~40%",medium
qlhjUR62fpU,Bollinger Band Edge Most Trader Fail to Discover,"Relative Strength rating: rank every index/stock by its combined 1-, 3-, 6- and 12-month returns versus all others (William O'Neil style); trade indices only with RS >= 70 and stocks only with RS >= 80 (better 90+).",other,Indian indices/ETFs and stocks; some US indices,Daily data; 1/3/6/12-month lookbacks,n/a (filter),n/a,n/a,Weights of the 1/3/6/12-month returns: number not given; rating scale presumably 1-99 percentile (not stated). Indices need only 70 because they move slower than stocks; stock threshold (80/90) comes from the speaker's previous video,daily OHLC,yes,Bollinger breakouts work much better on high-RS instruments,medium
qlhjUR62fpU,Bollinger Band Edge Most Trader Fail to Discover,"52-week-high proximity filter: only trade indices/ETFs close to their 52-week high and avoid those far below it (rejected examples: 20%, 14%, 8% below; accepted example: Nifty 50 at 4.4% below) - the closer the better.",other,Indian indices/ETFs; US index ETFs,Daily,n/a (filter),n/a,n/a,Applies even when RS is high (US S&P Top 50 had top RS but ~20% below its high -> avoid). Exact maximum distance: number not given,daily OHLC; 52-week high,yes,Bollinger setup works well only on instruments near their 52-week high,medium
qlhjUR62fpU,Bollinger Band Edge Most Trader Fail to Discover,Holding/rotation version: every month buy the top 4 ETFs by RS ranking; at each monthly review sell ETFs that have dropped out of the top ranking and replace them with the new top-ranked ETFs.,positional,Indian index/sector ETFs (same 34-index universe),Monthly rebalance,At monthly review (exact day not given) buy ETFs ranked in the top 4 by RS,none given,Sell when an ETF drops out of the top-4 RS ranking at the monthly review,RS method as in the RS rule; equal weighting implied (not stated),daily OHLC,yes,No numbers given; offered as a simpler alternative for people who find trading difficult,medium
qlhjUR62fpU,Bollinger Band Edge Most Trader Fail to Discover,"Position sizing: risk a fixed 1% of capital per trade (e.g. Rs 5 lakh capital -> max Rs 5,000 loss per trade) and keep the target at 3x that (Rs 15,000); quantity = risk amount / (entry - stop).",other,Any (used with the Bollinger + RS ETF setup),Per trade,As per setup,As per setup,3R target,Keep loss per trade constant across trades; place target in the system and do not interfere,daily OHLC,yes,"Strategy may not make money for 1-2 years, but makes money when the market has momentum and protects capital when the market falls fast",high
qlhjUR62fpU,Bollinger Band Edge Most Trader Fail to Discover,Baseline to test (speaker says do NOT trade it alone): a close above the upper Bollinger Band (20 SMA) is followed by strong upward momentum - test without the RS / 52-week-high filters to measure what those filters add.,swing,Shown on Nifty Private Bank index; any index/stock,Daily (implied),Break of the high of the candle that closed above the upper band,Same as main setup (1% below signal candle low); in good examples the signal candle's low was never broken,Number not given (use 3R for comparison),No RS or 52-week filter (baseline),daily OHLC,yes,Big momentum often follows the upper-band close; some signals fail (move did not sustain and price came back),medium
qlhjUR62fpU,Bollinger Band Edge Most Trader Fail to Discover,"Mirror idea (mentioned only, not part of the tested strategy): a break below the lower Bollinger Band is often followed by strong downward momentum.",swing,Indices (Nifty Private Bank chart),Daily (implied),Break below lower band (exact trigger not given),number not given,number not given,Speaker's backtested setup is long-only; no shorting,daily OHLC,partly,Strong down move often follows a lower-band break,low
qlhjUR62fpU,Bollinger Band Edge Most Trader Fail to Discover,Statistical claims to verify: price stays inside the Bollinger Bands ~66% of the time and outside ~30%; the market is sideways ~70% of the time and trending ~30%; most stop-losses get hit while price is inside the bands.,other,Any,Daily,n/a,n/a,n/a,"SD multiplier not given; with the standard 2 SD a normal distribution would put ~95% inside, so the 66% figure matches ~1 SD (transcript may be wrong)",daily OHLC,yes,66% inside / 30% outside the bands; 70% sideways / 30% trending; main money is made in the trending 30%,low
qrxMG4QHPlg,(title not given in file),"Fibonacci 50% retracement acts repeatedly as support/resistance: after a swing, price tends to reverse from the 50% retracement level (other Fibonacci levels also mentioned, without numbers).",swing,not given,not given,number not given,number not given,number not given,Method for choosing the swing high/low not given,daily OHLC,partly,"On the example chart the market respected the 50% retracement 'not once, not twice, many times'",low
qrxMG4QHPlg,(title not given in file),"Gartley harmonic pattern: mark five swing points (bottom -> top -> intermediate bottom -> top -> bottom, i.e. X-A-B-C-D) whose leg ratios are near Fibonacci numbers, then trade the breakout of the pattern.",swing,not given,not given,Breakout of the pattern (exact level and direction rule not given),number not given,number not given,"Leg ratios heard as '.7721.6%' and '1.23%' - probably about 0.77, 1.6 and 1.23 (transcript may be wrong); bat, crab and shark patterns named but not defined",daily OHLC (swing-point detection),partly,"Example chart was neither a double top nor a double bottom, yet the Gartley breakout gave a large up move",low
qrxMG4QHPlg,(title not given in file),Consolidation pattern definitions: rectangle = sideways range; triangle = two trendlines sloping in opposite directions (converging); wedge = both trendlines sloping in the same direction; pennant = small triangle-like pattern with lines in opposite directions.,other,not given,not given,not given,not given,not given,Definitions only - no trade rules given,daily OHLC,partly,none,medium
tY96Iz_N7sc,Which Stocks Benefit From Nvidia’s Blow-Up? | WAYT?,Valuation does not protect against earnings misses: cheap stocks that miss estimates fall more than expensive stocks that miss - do not hold a stock into results just because it is cheap.,swing,US stocks (top 2000 by market cap),Earnings-announcement window (days not given),not given (avoidance filter),not given,Avoid/exit cheap names before results (implied),'Cheap' = low valuation (P/E bucket cutoffs not given),fundamentals (forward P/E); EPS estimates vs actuals; earnings dates; daily OHLC,yes,"Adam Parker: penalty for misses has been harsher for cheap than for expensive stocks, and the harshest for cheap stocks in the last 25 years",medium
tY96Iz_N7sc,Which Stocks Benefit From Nvidia’s Blow-Up? | WAYT?,A big pre-earnings drop does not de-risk the event: stocks that are already down sharply and cheap before results (example Nike -40% in 3 months) can still fall hard on a miss.,swing,US stocks,3-month pre-earnings drawdown + earnings reaction,not given,not given,not given,Drawdown example: 40% in 3 months,daily OHLC; earnings dates; EPS estimates,yes,Stocks that fall a lot before earnings and are cheap do not lower their risk into results (Adam Parker),medium
tY96Iz_N7sc,Which Stocks Benefit From Nvidia’s Blow-Up? | WAYT?,"Semiconductor valuation signal: when the cap-weighted forward earnings yield (1/forward P/E) of semis + semi equipment peaks, average estimated earnings growth 3 months later has historically been 20% lower.",macro,US semiconductors and semi equipment,3 months after a forward-earnings-yield peak,not given,not given,not given,Peak definition not given,fundamentals (sector forward EPS estimate history); daily prices,yes,Historically ~20% lower estimated earnings growth 3 months after FEY peaks; Parker (and host) think this cycle will NOT see the 20% cut because the economy is resilient and demand is not slowing,medium
tY96Iz_N7sc,Which Stocks Benefit From Nvidia’s Blow-Up? | WAYT?,"After a sector shock, favour the stocks with the biggest upward revisions to 12-month forward EPS estimates (example: AMD +3.7% in ~1.5 weeks, Astera Labs second).",positional,US semis / AI hardware,Revisions over ~1.5 weeks; holding period not given,Buy top forward-EPS-revision names (implied; not stated as a formal rule),not given,not given,Chart used: scatter of 12-month forward EPS change vs price change,EPS estimate revisions; daily OHLC,yes,AMD had the biggest forward EPS revision (+3.7% in ~1.5 weeks) after the Nvidia news; the market is 'moving quickly',low
tY96Iz_N7sc,Which Stocks Benefit From Nvidia’s Blow-Up? | WAYT?,"Supplier-concentration rotation: when a dominant supplier is weakened, buy its direct rival (AMD), the rival's system integrator (HPE - each rack moving from Nvidia to AMD raises HPE's bill-of-materials share) and vendor-neutral connectivity (Astera Labs); big compute buyers (OpenAI, Anthropic) gain pricing power.",positional,US AI hardware,not given,not given,not given,not given,"HPE forward P/E halved since October and raised FY2027 networking/growth outlook citing Helios; Astera forward P/E 110 (June) -> 46x, Q3 revenue $585M (+154% YoY), Q4 guide $730-750M, 70% of revenue from one customer",news; fundamentals; daily OHLC,partly,"AMD, HPE, Astera Labs, OpenAI and Anthropic are winners from Nvidia's blow-up",medium
tY96Iz_N7sc,Which Stocks Benefit From Nvidia’s Blow-Up? | WAYT?,"Mega-cap safe-haven rotation: money leaving a blown-up mega-cap flows to the biggest mega-cap with the opposite story (Apple: consumers pay cash, 2.5B devices, no data-center exposure, and a less aggressive Nvidia may ease memory prices).",positional,US mega caps,2026 YTD,not given,not given,not given,Apple CFO: memory prices = 100% of margin pressure; iPhone 18 Pro/Pro Max prices raised $100 due to memory; Apple fell 4% after its last report despite a good quarter,daily OHLC; news,partly,Apple +30% in 2026 vs Nvidia -16%,low
tY96Iz_N7sc,Which Stocks Benefit From Nvidia’s Blow-Up? | WAYT?,"Sentiment divergence: when the BofA Global Fund Manager Survey shows a record drop in tech overweight (net % overweight tech -25 points, largest one-month drop since 2006) while retail (Robinhood) buys a record amount of single stocks (mainly Nvidia), the hosts side with retail - check tech performance over the next 6 months.",macro,US tech,6 months,not given,not given,not given,FMS is monthly; retail flow = daily retail buy/sell imbalance,"other (BofA FMS history, retail flow data); index prices",partly,Retail has been right more often than wrong in this cycle; outcome 'in six months',low
tY96Iz_N7sc,Which Stocks Benefit From Nvidia’s Blow-Up? | WAYT?,"Concentration trim rule: after a stock has run up strongly (e.g. 3-4x plus a split), trim it rather than letting the position keep growing (example: don't let a 5% position become 8%); size it as if today were the starting point.",investing,Any,Portfolio review (frequency not given),n/a,n/a,Trim back toward intended weight (target weight: number not given),Trigger: position materially above original size; 5% -> 8% example,daily OHLC (portfolio simulation),yes,Hosts' July show ('permission to sell Nvidia') came before the blow-up; not a correction call,medium
tY96Iz_N7sc,Which Stocks Benefit From Nvidia’s Blow-Up? | WAYT?,"Housing turn signal: the stock market leads the economy by 6-12 months at turning points, so housing stocks (home construction ETF, Lennar, Home Depot, Sherwin-Williams, Builders FirstSource, Floor & Decor) must turn up before any housing boom; a boom also needs 30-year mortgage rates back at 3-4%.",macro,US housing stocks,6-12 month lead,not given,not given,not given,"Mortgage rates back above 7%; existing home sales at a 6-year low; Floor & Decor 20 straight quarters of falling transactions, average unit volume -25%",daily OHLC of housing stocks/ETF; mortgage-rate series; existing home sales,partly,No housing boom within the next year; 3-4% mortgage rates only come with a recession,medium
tY96Iz_N7sc,Which Stocks Benefit From Nvidia’s Blow-Up? | WAYT?,"Mega-cap breakout from consolidation: buy a top-10 mega-cap when it breaks out of a multi-month consolidation (example Berkshire Hathaway, shown with 50-day MA, ran from 500 to 600 after 1 October).",positional,US mega caps,Daily; 50-day MA on chart,Breakout above consolidation range (range length/definition not given),not given,not given,50-day MA shown but its use not explained,daily OHLC,partly,Berkshire 500 -> 600 since 1 Oct after the breakout; people missed it because they have no system,low
trGsEk7_MR4,Save Future Trading Cost Using Synthetic Options (100% Working),"Replace a Nifty futures trade with a synthetic future: long = buy ATM call + sell put of the same strike and same (nearest weekly) expiry; short = buy ATM put + sell call of the same strike/expiry - P&L tracks futures 1:1 while round-trip cost drops from ~Rs 1,000 to ~Rs 140.",options,Nifty index options (instead of Nifty futures),Intraday to 1-2 days,Same signal you would use for futures; strike ATM (or one strike either side); nearest weekly expiry,"Same as the futures stop, managed via a combined-P&L stop in the broker platform or a price alert on the Nifty chart (manual exit of both legs)",Same as the futures target; exit both legs together,"Lot size 65 (100-point move = Rs 6,500 per lot); use regular futures for longer holds; margin for the short leg not discussed","options chain (bid/ask/premiums by expiry); Nifty futures 1-min/5-min; cost schedule (STT, exchange, GST, stamp, brokerage)",yes,"Futures round trip ~Rs 1,000 (buy ~Rs 104, sell ~Rs 900 incl. STT ~Rs 836); synthetic ~Rs 140 (call leg ~Rs 28 + ~Rs 40; put leg ~Rs 26-27 + ~Rs 35); at 40 trades/month futures costs ~Rs 40,000; synthetic 'works exactly like futures'",high
trGsEk7_MR4,Save Future Trading Cost Using Synthetic Options (100% Working),"Cost depends on premium level: use the nearest weekly expiry; cost is ~Rs 140 with 2 days to expiry (call ~Rs 130, put ~Rs 89) but can roughly double to ~Rs 200-250 with 7 days left when premiums are ~Rs 200-250.",options,Nifty,Weekly expiry cycle,n/a,n/a,n/a,Nearest weekly expiry; costs rise with option premium,options chain by days-to-expiry; cost schedule,yes,Average cost Rs 150-200; across the whole week should not exceed ~Rs 160-170,high
trGsEk7_MR4,Save Future Trading Cost Using Synthetic Options (100% Working),"Brokerage choice for synthetics: 4 orders per round trip (2 legs in, 2 out), so at Rs 20/order brokerage is Rs 80 of the Rs 140 and statutory cost is ~Rs 60; at Rs 10/order total ~Rs 100, at Rs 5/order ~Rs 80, at zero brokerage ~Rs 60.",other,Nifty options,Per round trip,n/a,n/a,n/a,"Brokers charging Rs 5/lot, Rs 9/lot or Rs 10/order mentioned; futures need only 2 orders (Rs 40 brokerage)",cost schedule,yes,"Synthetic round trip can be brought to ~Rs 60-100 vs Rs 1,000 for futures",high
trGsEk7_MR4,Save Future Trading Cost Using Synthetic Options (100% Working),"Use synthetics only for short holds (intraday / 1-2 days); for long holding periods trade regular futures, because weekly synthetics expire quickly and the cost saving matters less over long holds.",futures,Nifty,Holds longer than ~2 days -> futures,n/a,n/a,n/a,Choose instrument by expected holding period,options chain; futures data; cost schedule,yes,Transaction cost impact is small for long holds,medium
trGsEk7_MR4,Save Future Trading Cost Using Synthetic Options (100% Working),"Illustrative trade (example only, no entry signal given): Nifty bought at 25,500 with stop 100 points below and target 150 points above; with synthetics, put price alerts on the Nifty chart at these levels and exit both legs when hit.",intraday,Nifty,Intraday,"25,500 (example)",100 points below entry,150 points above entry,Example only to show the stop/target handling drawback,1-min/5-min Nifty,partly,none,low
```

## Self-check
- All 5 files read completely from first to last line (qlhjUR62fpU, qrxMG4QHPlg, reey5M_lAzk, tY96Iz_N7sc, trGsEk7_MR4).
- Every numbered rule appears in Section B and in the CSV (26 rows: Video 1 = 8, Video 2 = 3, Video 3 = 0, Video 4 = 10, Video 5 = 5).
- Numbers that looked wrong in the captions are written as heard and marked "(transcript may be wrong)".

ALL FILES DONE: 5
