# Packet_2026-12-08_09 - Answer

Notes for reading:
- Videos 1-4 are Gemini notes and were checked critically. Videos 5-18 are filtered transcripts (auto-captions with lines removed).
- **[proposed]** marks a detail added here to make a rule testable. The speaker did not say it.
- "Calculated" and "Check" figures are arithmetic done here on the speaker's numbers.
- Errors found in the Gemini notes: Video 4 reverses support and resistance and the stop direction; Video 3 contains stops and exits the speaker did not give; Video 1 has an ambiguous Fibonacci convention.
- Videos 8, 16 and 18 are old Rakesh Jhunjhunwala interviews (about 2018-2020, inferred from their content). Their forecasts are mostly past.
- Upload dates are not in the file. Nifty levels differ between videos (23,650 in Video 14, above 26,000 in Video 3), so they were recorded at different times.
- Nothing was checked against outside market data.

### Video 1: Four Price Action Secrets (The Ultimate Guide To Price Action) | TradingLab | 0L6Rcgp6j7Y

**Useful: YES**

**A. Key points**

1. Large green candle without wicks = strong buying; its zone becomes support and price often rebounds from it. 'Large' is not defined in the notes.
2. Mean reversion: price far below the 50-day moving average tends to return to it; the opposite applies at extreme highs. The notes use 2% as the distance.
3. Momentum: a gradual trend, a sharp pullback, then a fast move in the original direction. The size of the pullback hints at the strength of the next leg.
4. Pullback strength uses Fibonacci levels 0, 0.382, 0.5, 0.618, 1.
5. Correction to the notes: the wording only works if 0 = swing low and 1 = swing high. Then 'stays above 0.382' means price gives back less than 61.8% of the swing. In the usual retracement notation the same number means the opposite, so fix the convention before coding.
6. Check on the Fibonacci trade: entry 0.618, stop 0.382, target 1.0 gives a reward-to-risk of 0.382 / 0.236 = 1.6, not 1:2. A true 1:2 target sits at about 1.09 of the swing, above the prior high.
7. All four ideas are said to work better when combined or confirmed by volume or VWAP.

**B. Rules**

**Rule 1.1: Large no-wick green candle long**
- Type: swing
- Market: Any liquid stock or index
- Timeframe: Not given [proposed: daily]
- Entry: Open of the next candle after a large green candle with no wicks [proposed: body at least 1.5 x ATR(14), each wick at most 5% of the range]
- Stop: Just below the candle low
- Exit: 2 x risk, or the previous high
- Conditions: Candle low is treated as support; volume or VWAP confirmation preferred
- Data needed: OHLCV
- Testable: yes
- Claim: Price often rebounds from this level
- Clarity: medium

**Rule 1.2: 50-DMA mean-reversion long**
- Type: swing
- Market: Any liquid stock or index
- Timeframe: Daily
- Entry: Close more than 2% below the 50-day MA, then a higher low forms [proposed: buy above the high of the higher-low candle]
- Stop: Recent swing low
- Exit: 50-day MA, or 1:2 reward-to-risk
- Conditions: [proposed] skip if the distance to the 50-DMA is less than the risk
- Data needed: Daily OHLC, 50-DMA
- Testable: yes
- Claim: Price far below the average tends to revert upward
- Clarity: medium

**Rule 1.3: Pullback breakout in an uptrend**
- Type: swing
- Market: Any liquid stock or index
- Timeframe: Not given [proposed: daily or 15 minute]
- Entry: Sharp upward candle breaks the prior swing high after a pullback
- Stop: Below the pullback low
- Exit: 2 x risk, or a reversal candle
- Conditions: Uptrend in place; sharp pullback first
- Data needed: OHLC, swing detection
- Testable: yes
- Claim: none
- Clarity: medium

**Rule 1.4: Fibonacci pullback-strength long**
- Type: swing
- Market: Any liquid stock or index
- Timeframe: Not given
- Entry: With 0 = swing low and 1 = swing high: the pullback holds above 0.382, then price breaks back above 0.618
- Stop: 0.382 level
- Exit: Prior swing high (reward-to-risk about 1.6, calculated), or 1:2
- Conditions: If price falls below 0.382 (a deep pullback), no long; a short may be considered
- Data needed: OHLC, swing detection
- Testable: yes
- Claim: A shallow pullback is bullish
- Clarity: medium

**Rule 1.5: Upside-extreme mean reversion (mirror rule)**
- Type: swing
- Market: Any liquid stock or index
- Timeframe: Daily
- Entry: Price far above the 50-day MA [proposed: more than 2%] and then a lower high; short or book profit
- Stop: [proposed] recent swing high
- Exit: 50-day MA
- Conditions: Mentioned only as 'the opposite holds'
- Data needed: Daily OHLC, 50-DMA
- Testable: yes
- Claim: none
- Clarity: low

**C. Forecasts to track**

- None.

**D. Comment**

- New: grading the pullback by depth before entry. The rest is standard price action.
- Weakness: the 50-DMA trade enters after a higher low, so less than 2% may remain to the average while the stop sits at the swing low. Require a minimum reward-to-risk.
- 'Large' and 'sharp' need numbers; the proposed ones below are starting points, not the speaker's.

---

### Video 2: FIIs की भारत में धमाकेदार वापसी! विदेशी निवेशकों का अचानक क्यों बदला मूड? जानिए Ajay Bagga से! | Zee Business | 4ZTQnG8ye8U

**Useful: PARTLY**

**A. Key points**

1. Mostly macro commentary. Foreign investors are split into sovereign, pension, endowment, hedge and India-focused funds, but with no criteria for telling their flows apart.
2. India's market size is about $5 trillion, compared with the US and China (their numbers not given).
3. Warning: when the US market or economy weakens, avoid aggressive long positions in Indian metal stocks.
4. AI is described as a future utility, with about $5 trillion of investment mentioned (period not given).
5. US jobs: 165,000 added in October. The effect of US rate hikes was discussed without a rule.
6. Bubble comparison with 1996-1998; no threshold or timing given. Policy risks: Texas data-centre limits and US renewable policy changes.

**B. Rules**

**Rule 2.1: Avoid aggressive longs in Indian metal stocks when the US weakens**
- Type: macro
- Market: Nifty Metal
- Timeframe: Positional
- Entry: No new metal longs while the US market is weak [proposed: S&P 500 below its 200 DMA, or US manufacturing PMI below 50]
- Stop: not applicable
- Exit: Resume when the US signal turns positive [proposed]
- Conditions: US market or economic weakness; definition not given
- Data needed: S&P 500, US PMI, Nifty Metal
- Testable: yes
- Claim: none
- Clarity: low

**C. Forecasts to track**

- None with a number and date.

**D. Comment**

- The only tradable idea is the metals filter, and it is already well known.
- The notes contain a corrupted reference ('AI-6BE9AE'), so this summary is less reliable than the others.
- FII categories matter in principle, but Indian public data does not give a clean daily split by these types.

---

### Video 3: RBI Rate Hike, Yet Market Rallied on Friday: Why? Nifty 26,000 Explained | Anil Singhvi | Zee Business | 5oOEZKtQZuU

**Useful: PARTLY**

**A. Key points**

1. RBI raised the policy rate by 0.5% on a Friday; the notes call it higher than expected.
2. Nifty closed above 26,000 after an '1,800-point intraday recovery'. This looks wrong for Nifty (about 7% in a day); it may refer to another index or a longer period.
3. The dollar index fell below 105, read as positive for gold and other commodities.
4. VIX was weak, read as supportive for equities.
5. High open interest in 26,000-strike Nifty calls, weekly and monthly, suggests possible resistance at 26,000.
6. Important: the notes themselves say the speaker gave no stop, exit or position size. So the 200-point stop, 2-day exit, 5-day exit and 5% gold stop were added by the other AI, not by the speaker.

**B. Rules**

**Rule 3.1: Bullish reaction to bad policy news**
- Type: swing
- Market: Nifty futures or options
- Timeframe: 1-2 days
- Entry: RBI hikes by 0.5% or more and Nifty still closes above a key level (26,000 here) [general form proposed: hike above consensus and Nifty closes positive]
- Stop: 200 points below entry (added by the notes, not the speaker)
- Exit: Nifty back below 26,000, or after 2 trading days (added by the notes)
- Conditions: VIX weak
- Data needed: RBI policy dates, consensus, Nifty OHLC, India VIX
- Testable: yes
- Claim: The market rallied despite the hike
- Clarity: medium

**Rule 3.2: Gold or silver long when the dollar index breaks below 105**
- Type: swing
- Market: Gold, silver
- Timeframe: 5 days
- Entry: Dollar index closes below 105 after being above it [cross requirement proposed; the notes only say 'below 105']
- Stop: 5% of the gold price (added by the notes; wide for a 5-day trade)
- Exit: Dollar index back above 105, or after 5 days (added by the notes)
- Conditions: The 105 level is specific to that week; a moving-average break would generalise better
- Data needed: Dollar index, gold, silver daily
- Testable: yes
- Claim: A dollar index below 105 is positive for gold
- Clarity: medium

**Rule 3.3: Heavy call open interest at a round strike acts as resistance**
- Type: options
- Market: Nifty weekly and monthly options
- Timeframe: Until expiry
- Entry: Expect price to stall near the strike with the highest call OI (26,000); book longs there
- Stop: number not given [proposed: rule fails on a close above the strike with call OI falling]
- Exit: At the strike
- Conditions: Same strike heavy in both weekly and monthly series
- Data needed: Strike-wise OI, Nifty OHLC
- Testable: yes
- Claim: High OI at 26,000 calls suggests resistance
- Clarity: medium

**C. Forecasts to track**

- None stated. 26,000 is the level to watch (date not given).

**D. Comment**

- Useful idea: bad news (a large rate hike) that fails to push the market down is a bullish reaction. It suits event testing.
- Weakness: 'buy above 26,000' conflicts with 26,000 calls acting as resistance; the 200-point stop is redundant if the exit is any fall below 26,000.
- Fifty-basis-point hikes are rare, so the sample will be very small; widen it to all RBI policy days.

---

### Video 4: Option Chain को देख कर Call और Put लेना सीखे | Option Chain Analysis Hindi | Techno Aavej | 8Cm2Y_A2UYM

**Useful: PARTLY**

**A. Key points**

1. Compare call OI and put OI at a strike near a psychological level (example: 21,700).
2. Call OI above put OI: the market is likely to stay below the strike, so buy a put. Put OI above call OI: likely to stay above, so buy a call.
3. ERROR in the notes: point 6 and rules 2-3 say high call OI is support and high put OI is resistance. That is the reverse of point 2 and of standard reading. Correct: heavy call OI = resistance, heavy put OI = support.
4. ERROR in the notes: the stop is '1% below support for a put' and '1% above resistance for a call'. Those are profit directions. Correct: a put is stopped when price rises above resistance, a call when price falls below support.
5. Entry is taken after the market opens near the level; the exact time and distance are not given.
6. Exit when price crosses the opposite level or the OI balance changes.
7. OI is quoted in lots. The minimum OI difference, strike choice and expiry: number not given.

**B. Rules**

**Rule 4.1: Call OI vs put OI bias at a psychological strike (corrected)**
- Type: options
- Market: Nifty options
- Timeframe: Intraday
- Entry: After the open near a round level: call OI > put OI, buy a put; put OI > call OI, buy a call [proposed: one side at least 1.5 x the other, checked at 9:45]
- Stop: Put: 1% above the resistance strike. Call: 1% below the support strike (corrected direction)
- Exit: Price reaches the opposite psychological level, or the OI balance flips
- Conditions: Price opens near the level; distance not given. Strike and expiry not given
- Data needed: Intraday strike-wise OI, Nifty 5-minute data, option prices
- Testable: yes
- Claim: none
- Clarity: medium

**Rule 4.2: OI walls as support and resistance (corrected)**
- Type: options
- Market: Nifty options
- Timeframe: Intraday
- Entry: Price holding above a strike with heavy put OI: buy a call. Price holding below a strike with heavy call OI: buy a put
- Stop: 1% beyond the strike on the losing side (corrected)
- Exit: Price crosses to the opposite side of the level
- Conditions: Heavy = highest OI in the chain [proposed]
- Data needed: Strike-wise OI, Nifty price
- Testable: yes
- Claim: none
- Clarity: medium

**C. Forecasts to track**

- None. The 21,700 example is a past level.

**D. Comment**

- Testable after the two corrections, and it needs only strike-wise OI.
- Weakness: OI shows positions, not who started them. Near the money both sides are often close, so a minimum ratio is needed.
- A 1% stop is about 217 points at 21,700, very large for an intraday option buyer.

---

### Video 5: Gurmeet Chaddha’s Market Strategy: Where He Sees 20-25% Earnings Growth | Large Caps Vs Midcaps | ET Now | JL00zft_ooc

**Useful: YES**

**A. Key points**

1. Tata Elxsi pattern (quoted from an analyst): a quarter with growth of 2-2.5% or more brings a spurt in the stock, then two to three quarters of disappointment. This time: 2.4% constant-currency sequential growth and a 20% price move in the week.
2. Preference: own areas with 20-25% earnings growth rather than debating 1-3% quarterly growth in IT.
3. Power transmission: most companies are sold out until 2028-2029; Transformers and Rectifiers' results beat estimates.
4. Where the market pays for growth and execution: energy, selected defence, and now chemicals, helped by the yuan's rise of almost 20% against the rupee.
5. An automaker (name cut, seemingly a newer platform-based one): service is only 1% of revenue against 10% for traditional makers, so there is room to grow through subscriptions.
6. Auto ancillaries: tie-ups and R&D; leading manufacturers' revenue growth is above 20% and likely to stay there.
7. A large coming issue (name cut): valuation heard as $100-110 billion; free cash flow of Rs 40,000-50,000 crore would reduce debt.
8. Bharti (Airtel): very good risk-reward below Rs 1,800.
9. Nifty 50 problem: several heavyweights cannot sustain 15-18% earnings growth in the near term; financials are good but not a sustained 15-20%.
10. Groww ('Grow'): about 45% of new SIP registrations, 60%+ of new demat accounts, margin held at 64-65%. Capital-market stocks are high beta and suffer when cash volumes dry up.

**B. Rules**

**Rule 5.1: Fade a one-quarter growth spurt in Tata Elxsi**
- Type: swing
- Market: Tata Elxsi (extend to mid-cap IT)
- Timeframe: 1-3 quarters
- Entry: After a quarter with constant-currency sequential growth of 2-2.5% or more and a sharp jump (20% in a week here), avoid chasing or book profit
- Stop: number not given
- Exit: Review after 2-3 quarters
- Conditions: Growth not clearly sustainable
- Data needed: Quarterly constant-currency growth, daily OHLC
- Testable: yes
- Claim: A spurt, then 2-3 disappointing quarters
- Clarity: medium

**Rule 5.2: Chemicals benefit when the yuan rises strongly against the rupee**
- Type: macro
- Market: Indian chemical stocks
- Timeframe: 6-12 months [proposed]
- Entry: Overweight chemicals when CNY-INR is up strongly (almost 20% here; period not given)
- Stop: number not given
- Exit: When CNY-INR reverses [proposed]
- Conditions: Company competes with Chinese supply
- Data needed: CNY-INR, chemical index or basket
- Testable: yes
- Claim: Yuan up almost 20% against the rupee
- Clarity: medium

**Rule 5.3: Earnings-growth hurdle of 20-25%**
- Type: investing
- Market: Indian stocks
- Timeframe: 1-3 years
- Entry: Choose companies with expected earnings growth of 20-25%; avoid those with only 1-3% sequential revenue growth
- Stop: number not given
- Exit: When growth falls below the hurdle [proposed]
- Conditions: Good execution and results ahead of estimates
- Data needed: Estimates, quarterly results
- Testable: partly
- Claim: The market pays for growth and good execution
- Clarity: medium

**Rule 5.4: Order-book visibility screen**
- Type: investing
- Market: Power transmission, energy, defence
- Timeframe: Multi-year
- Entry: Buy companies with capacity sold out for 2-3 years (until 2028-2029 here) that also beat quarterly estimates
- Stop: number not given
- Exit: number not given
- Conditions: Valuation limit not given
- Data needed: Order book, revenue, estimates
- Testable: partly
- Claim: Most transmission companies are sold out until 2028-2029
- Clarity: medium

**Rule 5.5: Bharti below Rs 1,800**
- Type: investing
- Market: Bharti Airtel
- Timeframe: Not given
- Entry: Below 1,800
- Stop: number not given
- Exit: number not given
- Conditions: none given
- Data needed: Daily OHLC
- Testable: yes
- Claim: Very good risk-reward at this price
- Clarity: medium

**Rule 5.6: Capital-market stocks as a high-beta volume play**
- Type: positional
- Market: Brokers and exchanges
- Timeframe: Months
- Entry: Buy when cash-market turnover recovers from a low [timing trigger proposed]
- Stop: number not given
- Exit: When turnover falls again [proposed]
- Conditions: High beta; hurt when cash volumes dry up
- Data needed: NSE/BSE cash turnover, stock prices
- Testable: yes
- Claim: Groww has about 45% of new SIPs and 60%+ of new demat accounts
- Clarity: low

**C. Forecasts to track**

- Transmission order books full until 2028-2029.
- Leading auto manufacturers' revenue growth to stay above 20% (period not given).
- Bharti: good risk-reward below Rs 1,800 (target and date not given).
- Nifty 50 unlikely to deliver 15% earnings growth in the near term.

**D. Comment**

- New: the Tata Elxsi 'one good quarter, then two or three weak ones' pattern, and the yuan-rupee rate as a driver for chemicals.
- Weakness: the Elxsi pattern is a remark on one stock with few events. Full order books are public knowledge and may already be priced in.
- The transcript drops several company names, so some points cannot be assigned safely.

---

### Video 6: India Set For A Stock Market Breakout In 2027? Ed Yardeni Sees India Outperforming | Business News | ET Now | O7JWpknzPMc

**Useful: PARTLY**

**A. Key points**

1. A 'hawkish hike' = 25 basis points plus strong signals from Fed Chair Warsh of another quarter-point in January. This would pressure emerging-market currencies, including India's.
2. US 10-year yield: about 5% is the normal rate, and he still expects about 5% five years from now.
3. Build-up of the 5%: about 2.5% expected average inflation over 10 years + about 2.5% real yield (TIPS).
4. The anchor raises the chance of a 50 basis-point hike on strong jobs data; his answer is not in the transcript.
5. The title's India breakout or outperformance in 2027 has no supporting numbers in the filtered text.

**B. Rules**

**Rule 6.1: Hawkish Fed hike: expect emerging-market currency pressure**
- Type: macro
- Market: USD-INR, Nifty
- Timeframe: 1-20 days after the Fed [proposed]
- Entry: After a Fed hike of 25 bps with guidance for another hike at the next meeting, hedge or reduce rupee-sensitive longs
- Stop: number not given
- Exit: number not given
- Conditions: Guidance must turn more hawkish than expected
- Data needed: Fed decisions, futures-implied rates, USD-INR
- Testable: yes
- Claim: Can pressure emerging-market currencies, including the rupee
- Clarity: medium

**Rule 6.2: US 10-year fair value = expected inflation + real yield**
- Type: macro
- Market: US 10-year Treasury
- Timeframe: Long term
- Entry: Treat about 5% (2.5% + 2.5%) as fair; yields well above it are attractive for bonds [trading use proposed]
- Stop: number not given
- Exit: number not given
- Conditions: Recalculate when breakeven inflation or the TIPS yield changes
- Data needed: US 10-year, TIPS yield, breakeven inflation
- Testable: partly
- Claim: 5% is the normal rate
- Clarity: medium

**C. Forecasts to track**

- US 10-year yield about 5%, also five years from now.
- Another 25 basis-point Fed hike in January (if the signals come with the next hike).
- India to outperform in 2027 (from the title; number not given).

**D. Comment**

- Useful: separates the hike from its guidance; the signal about the next meeting moves currencies.
- The 2.5% + 2.5% split gives a fair-value check for US yields.
- Weakness: only four short extracts, and nothing that explains the bullish India title.

---

### Video 7: Emmvee Photovoltaic Q2 Interview: CEO On FY27 Guidance, Margins And Expansion Plans | ET Now | ET Now | Qh6sSXCzawA

**Useful: PARTLY**

**A. Key points**

1. Order book 10.4 GW; quarterly order inflow 1.5 GW.
2. Module plants run at 44% utilisation. Management says a module line's peak average is about 60%, not 100%, because modules are made to order.
3. Cells are made to stock in batches, so cell lines can reach about 90%.
4. Check: 44% of a practical 60% peak means about 73% of achievable output is already used.
5. New plant: about Rs 5,500 crore, of which about Rs 3,300 crore is debt (60%).
6. FY27 guidance and margins appear in the title, but no numbers are in the transcript.

**B. Rules**

**Rule 7.1: Solar maker capacity check: value modules at 60% and cells at 90% peak utilisation**
- Type: investing
- Market: Indian solar module and cell makers
- Timeframe: Quarterly
- Entry: Estimate peak revenue with these limits, not nameplate capacity; prefer companies with a large gap between current and practical peak plus a strong order book
- Stop: not applicable
- Exit: not applicable
- Conditions: Order book (10.4 GW) and inflow (1.5 GW) support the volume
- Data needed: Capacity, utilisation, order book of peers
- Testable: partly
- Claim: Module lines peak at about 60%, cells at about 90%
- Clarity: medium

**Rule 7.2: Debt-funded expansion check**
- Type: investing
- Market: Indian manufacturing
- Timeframe: At each expansion announcement
- Entry: Flag a company when debt funds about 60% or more of a new plant (3,300 of 5,500 crore here) [threshold proposed from this case]
- Stop: not applicable
- Exit: not applicable
- Conditions: Judge with current utilisation and cash flow
- Data needed: Project cost, debt, cash flow
- Testable: yes
- Claim: none
- Clarity: low

**C. Forecasts to track**

- Module utilisation peaks near 60%, cell utilisation near 90% (management view; date not given).

**D. Comment**

- New: use different peak-utilisation limits for modules (60%) and cells (90%) when valuing solar makers.
- Weakness: this is management's own explanation of a low number. Compare it with listed peers before accepting it.
- 60% debt funding of a large plant is a risk if module prices fall.

---

### Video 8: Golden years of India are ahead: Rakesh Jhunjhunwala to ET NOW | Full Interview | ET Now | SjJ3azccPt0

**Useful: PARTLY**

**A. Key points**

1. Old interview: the references suggest about 2020 (inferred; date not in the file). Treat its forecasts as history to check, not as current views.
2. A bull market does not reverse while earnings growth continues. Amazon could fall 20-25% from its top without ending its trend.
3. IT: software exports to grow at least 10-12% a year. At very large size, about 15% earnings growth with cash flow equal to profit (TCS example) is attractive; growth of 15% at a market value of Rs 8 lakh crore still finds buyers.
4. Corporate profit to GDP had fallen from 8.5% to 4% in India, while the US was at its highest ever: a mean-reversion argument.
5. Household wealth in equity: 30-32% in the US; India heard as '57%' (transcript may be wrong, probably 5-7%).
6. Nominal GDP growth of 12-14% (also heard 12-15%) could bring 20-25% corporate profit growth.
7. Equity at 12-15% against post-tax debt of 4-6% pulls money into shares. Demat accounts: 1 million opened in a month, 10 million expected in the next year.
8. Government selling overhang: in a company about 85% state-owned (heard 'Hindustan Antics', probably Hindustan Aeronautics), yearly sales of 5-8% hold the price back.
9. Time correction: FMCG stocks down 10-12% after a 60% rise is not a real fall.
10. Promoter quality: winners such as DMart and IndiGo had outstanding promoters with cost control. For Tata companies he looked at focus on cash flow.
11. PSU banks: results vary widely between them, partly because of government ownership.
12. Gold: central banks' gold share in reserves to keep rising; the best hedge in an uncertain world.
13. He expected the pharma rally to last much longer than the one seven to eight years earlier.
14. Decision speed: he has decided on a 5-7% stake in under half an hour when valuation and opportunity both fit.

**B. Rules**

**Rule 8.1: Stay invested while earnings growth continues, even through a 20-25% fall**
- Type: investing
- Market: Large growth stocks
- Timeframe: Multi-year
- Entry: Hold existing winners
- Stop: number not given (a 20-25% price fall is not an exit)
- Exit: Exit when earnings growth reverses [proposed: two quarters of negative annual EPS growth]
- Conditions: Trend leader with strong past gains
- Data needed: Quarterly EPS, daily OHLC
- Testable: yes
- Claim: No reversal of the bull market while earnings growth continues
- Clarity: medium

**Rule 8.2: Corporate profit-to-GDP mean reversion**
- Type: macro
- Market: Nifty
- Timeframe: 3-5 years
- Entry: Overweight Indian equity when profit-to-GDP is near 4%; reduce when near 8.5% [reduction level proposed from his range]
- Stop: number not given
- Exit: number not given
- Conditions: Nominal GDP growth of 12-14%
- Data needed: Corporate profit-to-GDP series, Nifty
- Testable: partly
- Claim: The ratio fell from 8.5% to 4%
- Clarity: medium

**Rule 8.3: State-selling overhang**
- Type: investing
- Market: PSU stocks with about 85% government holding
- Timeframe: Until selling ends
- Entry: Avoid while the government holds far above the 75% limit and sells 5-8% a year; consider after the holding nears 75% [75% threshold proposed]
- Stop: number not given
- Exit: number not given
- Conditions: No defined disinvestment programme
- Data needed: Shareholding history, OFS dates, daily OHLC
- Testable: yes
- Claim: Yearly sales hold the stock back
- Clarity: medium

**Rule 8.4: Large-cap quality-growth screen: about 15% earnings growth with cash flow equal to profit**
- Type: investing
- Market: Indian large caps, especially IT
- Timeframe: Multi-year
- Entry: Buy when EPS growth is about 15% and operating cash flow / net profit is about 1 or more
- Stop: number not given
- Exit: number not given
- Conditions: Very large size is acceptable
- Data needed: EPS, operating cash flow
- Testable: yes
- Claim: 15% growth finds many buyers even at Rs 8 lakh crore
- Clarity: high

**C. Forecasts to track**

- Software exports +10-12% a year (from about 2020).
- 10 million new demat accounts in one year (from about 2020).
- Corporate profit growth of 20-25% on nominal GDP growth of 12-14% (end date not given).
- Gold share of central-bank reserves to rise (date not given).

**D. Comment**

- Still usable: profit-to-GDP as a long-cycle valuation gauge, and the state-selling overhang as an event study.
- Weakness: 'as long as earnings grow' is clear only afterwards, since earnings often turn after prices do.
- Auto-captions are poor, and several sentences are broken.

---

### Video 9: FII Selling, Market Crash And Midcap Risks: Sandeep Tandon Reveals Where He Sees Opportunity |ET Now | ET Now | Ziucz0_6xOQ

**Useful: PARTLY**

**A. Key points**

1. Cost edge: some mutual fund products that compete with bank products run at perhaps 90% lower cost, at 5, 10 or 20 basis points.
2. New-age companies often have very low promoter holding (2%, 6%, 10%) and a free float of about 75-90%.
3. A product category (name cut) should gain popularity; over the next 3-5 years its risk-adjusted returns will be seen as far superior and attract flows.
4. The title's points on FII selling, the crash and mid-cap risk have no numbers in the filtered text.

**B. Rules**

**Rule 9.1: High-float, low-promoter group: treat it separately in risk tests**
- Type: investing
- Market: New-age listed companies
- Timeframe: 12 months
- Entry: Group stocks with promoter holding of 10% or less and free float of 75-90%, and compare volatility and drawdown with promoter-led stocks (direction not stated by the speaker)
- Stop: number not given
- Exit: number not given
- Conditions: none given
- Data needed: Shareholding pattern, daily OHLC
- Testable: yes
- Claim: none
- Clarity: low

**Rule 9.2: Prefer very low-cost funds for debt-like money**
- Type: investing
- Market: Debt and arbitrage type mutual funds
- Timeframe: 1 year or more
- Entry: Choose funds with an expense ratio of 5-20 basis points when the category is the same
- Stop: not applicable
- Exit: not applicable
- Conditions: Compare return after cost and tax with bank products
- Data needed: Expense ratios, fund returns
- Testable: yes
- Claim: Cost structure may be 90% lower than banks
- Clarity: medium

**C. Forecasts to track**

- The unnamed product category to show superior risk-adjusted returns and attract flows in 3-5 years.

**D. Comment**

- Promoter holding and free float are useful screens, but he does not say in this text whether high float is good or bad.
- Weakness: only three extracts remain, and the key product name is missing.

---

### Video 10: Nifty's Next Big Rally To Be Led By Banks: Rahul Arora's Market Outlook | NDTV Profit | _T3IBCsuze0

**Useful: YES**

**A. Key points**

1. Nifty still has about 20% upside; elsewhere he says tactically bullish for 20-25%.
2. The anchor converts this to a Nifty target of 35,000-37,000. Check: at +20-25% that needs a base of about 28,000-30,800, so the figure fits only if returns compound over more than one year or the number is wrong (transcript may be wrong).
3. India earnings growth of 13-15% looking to FY2027-28.
4. Index structure: financials are about 40% of Nifty. Banks, FMCG, IT and Reliance together are about 75%.
5. Expected growth: one group 5-8% (name cut; by elimination probably IT), staples 10-13%, Reliance 11-13%, banks 15-20%. So banks must lead.
6. Non-food bank credit growth has stayed at 15-20% for about 18 months.
7. Autos are 6-7% of the index; two-wheeler earnings growth of 13-18% over the next few years, depending on the company.
8. Wedding season starting: hotels and aviation supported for the next 2-3 months. Hotel room rates rise 7-8% a year, every quarter.
9. Premium consumption has not slowed, whatever GDP, inflation or rates did. Cinema tickets at Rs 2,500-3,000 for Ramayana with nearly 100% occupancy in the first weekends.
10. Staples: volume growth of 3-5% would be a clear improvement on 0-2% over the last two and a half years; 8-10% is not expected.
11. Most people expect a 50 basis-point rate hike.
12. Structural risk: India lags in AI data centres and semiconductors. Nvidia and Anthropic grow at about 100%; even at half that (50%) they outgrow India.

**B. Rules**

**Rule 10.1: Sector leadership = index weight x expected earnings growth**
- Type: investing
- Market: Nifty sectors
- Timeframe: 6-12 months
- Entry: Overweight the sector with the highest (weight x expected growth); banks and financials here: about 40% weight, 15-20% growth
- Stop: number not given
- Exit: Re-rank every quarter [proposed]
- Conditions: Compare IT, FMCG and Reliance
- Data needed: Sector weights, consensus EPS growth, sector returns
- Testable: yes
- Claim: Banks will lead the next Nifty rally
- Clarity: high

**Rule 10.2: Bank overweight while non-food credit grows 15-20%**
- Type: positional
- Market: Nifty Bank vs Nifty
- Timeframe: Months
- Entry: Long banks relative to Nifty while non-food credit growth is 15-20% year on year
- Stop: number not given
- Exit: Credit growth below 15% [proposed]
- Conditions: Trend has held about 18 months
- Data needed: RBI fortnightly credit data, Nifty Bank, Nifty
- Testable: yes
- Claim: Credit growth in the 15-20% range for about 18 months
- Clarity: high

**Rule 10.3: Wedding-season long in hotels and aviation**
- Type: positional
- Market: Listed hotels and airlines
- Timeframe: 2-3 months
- Entry: Buy at the start of the wedding season [proposed: early November]
- Stop: number not given
- Exit: After 2-3 months [proposed: end of January]
- Conditions: Room rates up 7-8% a year
- Data needed: Daily OHLC of hotel and airline stocks, at least 10 years
- Testable: yes
- Claim: Strength to last the next 2-3 months
- Clarity: medium

**Rule 10.4: Staples turnaround trigger**
- Type: investing
- Market: Nifty FMCG
- Timeframe: Quarterly
- Entry: Add staples when volume growth reaches 3-5% after 0-2%
- Stop: number not given
- Exit: Volume growth back below 2% [proposed]
- Conditions: Do not wait for 8-10%
- Data needed: Company volume growth, Nifty FMCG
- Testable: yes
- Claim: 0-2% volume growth for the last two and a half years
- Clarity: medium

**C. Forecasts to track**

- Nifty +20% to +25% (date not given); the anchor's figure is 35,000-37,000.
- India earnings growth of 13-15% in FY2027-28.
- Bank earnings growth of 15-20%, two-wheelers 13-18% over the next few years.
- Hotels and aviation strong for 2-3 months from the interview (date not in the file).
- Staples volume growth of 3-5% (date not given).

**D. Comment**

- Best part: the weight-times-growth view, which shows why banks must lead if Nifty earnings are to grow 13-15%.
- Weakness: 20-25% price gain against 13-15% earnings growth needs P/E expansion, while rates are rising.
- The wedding-season idea is a real seasonal test, but he gives no past data.

---

### Video 11: Endurance Technologies: Can Higher CAPEX Unlock The Next Growth Phase? | Business News | ET Now | ET Now | dHCvHcXzLpU

**Useful: YES**

**A. Key points**

1. Profile: market value about Rs 37,000 crore; promoters 75%, FIIs about 12% (down 1-1.5 points), domestic institutions 11% (down from 14%).
2. Product mix: die casting 44%, suspension 25%, brakes including ABS 11%, alloy wheels 9%, aftermarket 4% (better margin), transmission and others 7%.
3. Vehicle mix: motorcycles 52%, scooters 12%, three-wheelers 8%, so 72% from two- and three-wheelers. Motorcycles are 67% of standalone revenue; cars about 50% in Europe.
4. Customers: Bajaj Auto about 35% of FY26 revenue, Royal Enfield about 6%. Geography: India 76%, Europe 24% (down from 28%).
5. Costs: raw material about 70% of revenue; aluminium alloy about 60% of purchases. Margins depend on how fast costs are passed on.
6. Three-year growth: revenue 18%, EBITDA 24%, net profit 26% a year, from a low FY23 base. EBITDA margin 12% in FY23 to 13.5%.
7. First half FY27: revenue +32%, EBITDA +19%, net profit +15%; second-quarter margin about 12.1%. Growth came with margin loss.
8. Margin path: India 10.5% now, called the likely worst; +0.5 point from customer price rises effective 1 October and +0.5 point from raw materials, giving a target of 11.5% by the third quarter (the company says 'Q3' for the 10.5% too; transcript may be wrong, it should be Q2).
9. Europe margin 17.5%, flat year on year, although energy costs are 70-80% above last year and about 300% above pre-Covid.
10. Check: 75% x 11.5% + 25% x 17.5% = 13.0% consolidated, against about 12.25% at 10.5%. That matches the 75 basis-point gain raised in the interview.
11. Capex: Rs 1,250 crore consolidated (Rs 1,100 crore also quoted) against Rs 800 crore last year, about 11% of sales. New facilities cost about 0.5 point of pre-tax margin for now.
12. Balance sheet: debt Rs 1,000 crore against EBITDA of about Rs 2,000 crore (0.5 times).
13. Valuation: P/E near its historical average of about 30; return on capital 18%, among the highest of peers, only Uno Minda higher. A return ratio (name cut) was above 17% except in FY23 and above 20% before Covid.
14. Analysts: 17 buy, 1 hold, 1 sell; 21% upside.
15. Trigger: an ABS rule for two-wheelers; the effective date has not been announced. Another segment (name cut) was about 3% of revenue last year.

**B. Rules**

**Rule 11.1: Margin-trough auto ancillary buy**
- Type: investing
- Market: Endurance Technologies (extend to auto ancillaries)
- Timeframe: 2-4 quarters
- Entry: Buy when revenue grows strongly (32%) but margin is at a trough (India 10.5%) and dated price pass-through is confirmed (1 October)
- Stop: number not given
- Exit: If the next quarter fails to show the guided margin (11.5%)
- Conditions: Debt / EBITDA about 0.5; raw-material cost easing
- Data needed: Quarterly results, aluminium price, price-revision dates
- Testable: partly
- Claim: 10.5% was probably the worst margin
- Clarity: high

**Rule 11.2: Aluminium price as a lead signal for die-casting margins**
- Type: macro
- Market: Aluminium die-casting companies
- Timeframe: 1-2 quarters
- Entry: Favour when aluminium falls for a quarter; avoid when it rises sharply [direction derived from 70% raw-material cost and pass-through delay]
- Stop: number not given
- Exit: number not given
- Conditions: Pass-through lag of about one quarter [proposed]
- Data needed: LME or MCX aluminium, quarterly margins
- Testable: yes
- Claim: Margin depends heavily on raw-material prices
- Clarity: medium

**Rule 11.3: Regulation trigger: ABS rule for two-wheelers**
- Type: investing
- Market: Brake and ABS suppliers
- Timeframe: Event
- Entry: Build a watchlist now; buy when the effective date is officially announced [entry proposed]
- Stop: number not given
- Exit: number not given
- Conditions: Date not announced yet
- Data needed: Government notifications, stock OHLC
- Testable: partly
- Claim: Brakes raise margin and return on capital
- Clarity: medium

**Rule 11.4: Conflict check: analysts bullish while domestic institutions cut holdings**
- Type: investing
- Market: Indian mid caps
- Timeframe: Quarterly
- Entry: Be cautious when most ratings are buy (17 of 19) but domestic institutional holding has fallen 3 points (14% to 11%) [rule proposed from the data]
- Stop: not applicable
- Exit: not applicable
- Conditions: Check the period of the fall; it is not given
- Data needed: Shareholding pattern, analyst ratings
- Testable: yes
- Claim: none
- Clarity: low

**C. Forecasts to track**

- India margin of 11.5% in Q3 FY27, up from 10.5%.
- Consolidated margin up by about 75 basis points as a result.
- Analysts' 21% upside (price and date not given).
- ABS rule: effective date awaited.

**D. Comment**

- New: a clean 'margin trough plus price pass-through plus new capacity' case that can be checked in the next result.
- Weakness: 35% from one customer, 70% raw-material cost, and a P/E already at its average, so no cheapness cushion.
- Domestic institutions cut from 14% to 11% while 17 of 19 analysts say buy: a conflict worth noting.

---

### Video 12: Is India’s Bull Market Back? Anup Maheshwari Shares His Outlook | The Interview With Ayesha Faridi | ET Now | exIoOd_2ExU

**Useful: PARTLY**

**A. Key points**

1. Over the last 12 months India went nowhere while other markets caught up a lot.
2. Return expectation for Indian equity is back to 10-15% (period: presumably a year; not stated).
3. Indian investors have been diversifying overseas during those 12 months.
4. US risk markers: concentration in the top 10 companies, high ownership and wealth share, high market value, and almost all incremental free cash flow going into hardware and data centres.

**B. Rules**

**Rule 12.1: Relative catch-up: buy India after 12 months of flat returns while other markets rose**
- Type: macro
- Market: Nifty vs MSCI World or emerging markets
- Timeframe: 12 months
- Entry: Nifty 12-month return near zero and trailing global peers strongly [proposed: by 15 points or more]
- Stop: number not given
- Exit: After 12 months [proposed]
- Conditions: Expected return 10-15%
- Data needed: Nifty and MSCI index returns
- Testable: yes
- Claim: Return expectations are back to 10-15%
- Clarity: medium

**Rule 12.2: US concentration warning**
- Type: macro
- Market: US equities
- Timeframe: Long term
- Entry: Reduce US weight when top-10 concentration is at an extreme and incremental free cash flow goes mainly into AI hardware (thresholds not given)
- Stop: number not given
- Exit: number not given
- Conditions: none given
- Data needed: S&P 500 weights, capex and free cash flow of the top 10
- Testable: partly
- Claim: Nearly all incremental free cash flow goes into hardware and data centres
- Clarity: low

**C. Forecasts to track**

- Indian equity returns of 10-15% (period not stated).

**D. Comment**

- Reasonable framing: India lagged, so relative valuation has improved. No valuation number is given.
- Weakness: lagging for 12 months is not enough to expect catch-up.
- Investors often move overseas after foreign markets have already risen, so that flow can be a late signal.

---

### Video 13: Small Caps Are Still Cheap? Samit Vartak Reveals Where The Next Rally Could Come From | ET Now | ET Now | g_dZu6bZ168

**Useful: YES**

**A. Key points**

1. Main signal: in the March-April fall, the small-cap index price-to-book dropped below the 25th percentile of its last 5 years, which he found very convincing. It rarely happens.
2. Nifty is still 9-10% below its September 2024 high, and sentiment is nowhere near bullish.
3. Last quarter's median earnings growth: small caps close to 25%, mid caps about 20-23%, large caps 18-19%.
4. Own hurdle: at least 20% earnings growth.
5. Cyclical warning: in 3-4 years earnings 'may be 20% of where they are now' (the sector name is cut; transcript may be wrong).
6. Cash test: growth of 40-50% without cash flow is no longer rewarded (point raised by the anchor). A cash measure is now about 115% (its name is cut; probably operating cash flow against profit).
7. Small-cap balance sheets: working capital used to be 35-40 days, and median debt-to-equity 0.5-0.6; both are said to have improved, but today's figures are cut.
8. Small-cap return on equity: from 9-12% to about 15%, and expected to improve.

**B. Rules**

**Rule 13.1: Small-cap price-to-book percentile buy**
- Type: positional
- Market: Nifty Smallcap 250 or 100
- Timeframe: Monthly check; hold 1-3 years [proposed]
- Entry: Index P/B falls below the 25th percentile of its last 5 years; buy in parts
- Stop: number not given
- Exit: P/B above the 75th percentile of 5 years [proposed]
- Conditions: Earnings growth still positive (small-cap median close to 25%)
- Data needed: NSE index P/B history, index returns
- Testable: yes
- Claim: Rarely happens; it occurred in March-April
- Clarity: high

**Rule 13.2: Small-cap quality-growth screen**
- Type: investing
- Market: Indian small caps
- Timeframe: 2-3 years
- Entry: Earnings growth of 20% or more, ROE of 15% or more, debt-to-equity below 0.5, operating cash flow / profit of 100% or more [last two thresholds proposed from his ranges]
- Stop: number not given
- Exit: When growth falls below 20%
- Conditions: Reject 40-50% growth without cash flow
- Data needed: Screener data: EPS, ROE, debt, cash flow
- Testable: yes
- Claim: Small-cap ROE rose from 9-12% to about 15%
- Clarity: high

**Rule 13.3: Follow the market-cap segment with the fastest median earnings growth**
- Type: positional
- Market: Nifty vs Midcap vs Smallcap indices
- Timeframe: Quarterly
- Entry: Tilt to the segment with the highest median earnings growth (small 25%, mid 20-23%, large 18-19%)
- Stop: number not given
- Exit: Re-rank after each results season
- Conditions: Combine with the valuation percentile
- Data needed: Quarterly EPS of all listed companies by segment
- Testable: yes
- Claim: Growth falls with size
- Clarity: medium

**Rule 13.4: Avoid cyclicals at peak earnings**
- Type: investing
- Market: Cyclical stocks
- Timeframe: 3-4 years
- Entry: Avoid when current earnings are far above normal and could fall to a fraction in 3-4 years
- Stop: not applicable
- Exit: not applicable
- Conditions: 'Peak' not defined [proposed: margin above the 90th percentile of 10 years]
- Data needed: 10-year margin history
- Testable: partly
- Claim: Earnings may be 20% of the current level in 3-4 years (transcript may be wrong)
- Clarity: low

**C. Forecasts to track**

- Small-cap return on equity to rise above 15% (date not given).
- Further margin improvement in many companies (number and date not given).

**D. Comment**

- Best idea of the packet: a numeric valuation trigger on an index, simple and rule-based.
- Weakness: a 5-year window moves with the market, so 'cheap' is relative. Test 5- and 10-year windows, and rising against falling earnings.
- Median growth can look good when weak companies report late or leave the index.

---

### Video 14: Indian Markets Are A Compressed Spring, Ready To Bounce Back? Samit Vartak Sees Big Opportunity! | ET Now | ngK5XI1KlJU

**Useful: YES**

**A. Key points**

1. Market at the time: Nifty futures above 23,650; Reliance up nearly 8% the day before and another 1.25% that day; Infosys down nearly 1%.
2. Second-quarter results of companies above Rs 1,000 crore market value: median earnings growth about 28%, aggregate about 30%.
3. Rupee down more than 20% over the last couple of years. Foreign holders who sell 20% lower would lock in large losses, so he sees further dumping as less likely (the link is partly cut).
4. Screen: 20%+ earnings growth for the next 2-3 years; most such companies are small caps.
5. IT: P/E multiples can jump 15-20% on a mood change, without better earnings.
6. Defence mid and large caps: 80-90 times earnings for 20-25% growth. Check: P/E-to-growth of 3.2 to 4.5.
7. Small-cap risk: they can fall 30-40% in a month.
8. FMCG mostly fails his 20% hurdle; the exception is one beverages company with 20-25% growth over 2-3 years (not named).

**B. Rules**

**Rule 14.1: Growth hurdle: 20%+ earnings growth for 2-3 years**
- Type: investing
- Market: Indian stocks, mainly small caps
- Timeframe: 2-3 years
- Entry: Buy only if expected earnings growth is 20% or more for 2-3 years at a reasonable valuation
- Stop: number not given
- Exit: When expected growth falls below 20%
- Conditions: Size the position for a possible 30-40% fall in a month
- Data needed: Estimates, past EPS
- Testable: partly
- Claim: Most such companies are in small caps
- Clarity: medium

**Rule 14.2: P/E-to-growth limit: avoid 80-90 P/E for 20-25% growth**
- Type: investing
- Market: Defence and other popular themes
- Timeframe: 1-3 years
- Entry: Avoid when P/E divided by growth is above 3 [threshold proposed; his example is 3.2 to 4.5]
- Stop: not applicable
- Exit: not applicable
- Conditions: none given
- Data needed: P/E, growth estimates, forward returns
- Testable: yes
- Claim: Many defence stocks trade at 80-90 times earnings
- Clarity: medium

**Rule 14.3: Small-cap position sizing for a 30-40% monthly fall**
- Type: investing
- Market: Indian small caps
- Timeframe: Always
- Entry: Size each position so that a 40% fall costs no more than a fixed part of capital [proposed: 2%, so a 5% position]
- Stop: not applicable
- Exit: not applicable
- Conditions: none given
- Data needed: Monthly returns of small-cap stocks
- Testable: yes
- Claim: Small caps can fall 30-40% in a month
- Clarity: medium

**Rule 14.4: IT re-rating trade**
- Type: swing
- Market: Nifty IT
- Timeframe: Weeks to months
- Entry: Buy after a long P/E compression when sentiment turns [proposed: P/E below the 25th percentile of 5 years]
- Stop: number not given
- Exit: P/E up by 15-20%
- Conditions: Multiple change only, not earnings
- Data needed: Nifty IT P/E history
- Testable: yes
- Claim: IT multiples can jump 15-20%
- Clarity: low

**C. Forecasts to track**

- 20-25% growth for the unnamed beverages company over 2-3 years.
- A bounce from the 'compressed spring' (from the title; number and date not given).

**D. Comment**

- New: the P/E-to-growth contrast that rules out popular defence stocks, and a stated drawdown range for small caps.
- Weakness: the currency-loss argument is doubtful. Funds also sell at a loss when facing redemptions.
- Aggregate growth of 30% is hard to sustain; check how much comes from a few large companies.

---

### Video 15: US Markets Are My Biggest Worry! Vishal Kampani Warns Of Global Market Shake-Up | JM Financials | ET Now | oYLDwowLRr8

**Useful: YES**

**A. Key points**

1. 'At 80 and below it is boom time for India' - the subject is cut; probably crude oil in dollars, but not certain (it could also be read as a currency level).
2. India still growing at 7%, more than anyone expected at the start of the year.
3. Banking and financial services: the lowest valuation in his 15-year career, adjusted for growth.
4. AI funding: $600 billion of debt raised this year for computing capacity. Top-10 US companies had huge cash flows, but now borrow and have negative cash flow.
5. Chain of effects: negative cash flow, then buybacks stop, then interest eats profit, then returns fall. He expects investors to question returns on these projects in 2027-28.
6. US debt: $40 trillion rolls over within 8 years. AI productivity was expected to bring lower rates; an unwinding AI trade removes that help.
7. 40-50% of US computing power (one investor said more than 50%) is used for training leading AI models.
8. Share issues: a gap 'from filing values' was 10-15% and now averages 25-30% (probably the cut from the filing valuation to the final one; transcript unclear).
9. Anchor investors: foreign funds want to see domestic anchors in the book, and commit about 30% instead of 70%, holding on to the rest.
10. Expected dollar return of 10-12% (market not clearly stated).
11. Allocation: gold 8-10% of the portfolio, crypto 1-2%.

**B. Rules**

**Rule 15.1: AI-trade early warning: falling buybacks plus negative free cash flow in the top-10 US companies**
- Type: macro
- Market: Nasdaq 100, S&P 500
- Timeframe: Quarterly
- Entry: Reduce US AI exposure when combined free cash flow after capex turns negative and buybacks fall year on year
- Stop: number not given
- Exit: Re-enter when free cash flow turns positive [proposed]
- Conditions: Debt-funded capex rising ($600 billion this year)
- Data needed: Quarterly cash-flow statements of the top 10
- Testable: yes
- Claim: Returns will fall as buybacks stop; questions come in 2027-28
- Clarity: high

**Rule 15.2: Financials at a low growth-adjusted valuation**
- Type: investing
- Market: Nifty Financial Services
- Timeframe: 1-3 years
- Entry: Overweight when P/B or P/E divided by growth is at a 15-year low
- Stop: number not given
- Exit: When it returns to the average [proposed]
- Conditions: Credit growth healthy
- Data needed: Sector valuation and growth history
- Testable: yes
- Claim: Lowest growth-adjusted valuation in his 15-year career
- Clarity: medium

**Rule 15.3: Crude at $80 or below is positive for India (subject inferred)**
- Type: macro
- Market: Nifty
- Timeframe: Positional
- Entry: Favourable regime when Brent is at or below $80
- Stop: number not given
- Exit: Brent above $80 [proposed]
- Conditions: Subject not in the transcript; crude is an inference
- Data needed: Brent, Nifty
- Testable: yes
- Claim: '80 and below' is boom time for India (transcript unclear)
- Clarity: low

**Rule 15.4: Alternative allocation: gold 8-10%, crypto 1-2%**
- Type: investing
- Market: Multi-asset portfolio
- Timeframe: Long term; rebalance period not given
- Entry: Gold 8-10% and crypto 1-2% of the portfolio
- Stop: not applicable
- Exit: Rebalance yearly [proposed]
- Conditions: Hedge against US debt and AI risk
- Data needed: Asset returns in rupees
- Testable: yes
- Claim: none
- Clarity: high

**Rule 15.5: Use IPO valuation cut and anchor mix as demand gauges**
- Type: investing
- Market: Indian mainboard IPOs
- Timeframe: Listing to 6 months
- Entry: Prefer issues with domestic anchors present and a final valuation 25-30% below the filing value (meaning inferred)
- Stop: number not given
- Exit: number not given
- Conditions: The market-wide average cut is also a sentiment gauge
- Data needed: Draft and final prospectus, anchor lists, listing returns
- Testable: partly
- Claim: The gap rose from 10-15% to 25-30%
- Clarity: low

**C. Forecasts to track**

- AI project returns questioned in 2027-28.
- US buybacks to fall as cash flows turn negative (date not given).
- Dollar returns of 10-12% (period not given).

**D. Comment**

- New: buybacks of the top-10 US companies as an early warning for the AI trade - quarterly, public, testable.
- Weakness: the important '80 and below' has lost its subject, and 'lowest valuation in 15 years' has no number.
- He runs an investment bank, so his view of share issues is not neutral.

---

### Video 16: Rakesh Jhunjhunwala's EXCLUSIVE Interview To ET NOW | Part 2 | ET Now | rhVHVrGD4-o

**Useful: PARTLY**

**A. Key points**

1. Old interview, about 2018 (inferred from a 2018 reference). It repeats a section of Video 18.
2. Election shocks: after the BJP's surprise loss ('India Shining' campaign) the Sensex fell from 6,500 to 4,500, then reached '25,000 within four years' (the figure looks too high; transcript may be wrong).
3. When Congress won '209 seats', Nifty rose '40% in two days' and did not fall back (both numbers look wrong; transcript may be wrong).
4. Lesson: election results are hard to predict, and the first reaction can be reversed over the following years.
5. Realistic long-run equity return even for a skilled investor: 18-24% a year; do not plan on 30%.
6. Good mutual funds returned 15-18% a year over the last 5-7 years; expect no more than that long term.
7. Comparison with about 8% assets: 18% becomes about 16% after tax. Check: money doubles in about 9 years at 8% and about 4.2 years at 18%.
8. Keep 2-4% of wealth in jewellery as family insurance.
9. Savings: $3 trillion a year by 2030, with 10% going to equity = $300 billion. US households hold 32% of wealth in equity.
10. Wealth change: of the 100 richest, 98% had inherited wealth in 1991, while 80% were newly wealthy in 2018.

**B. Rules**

**Rule 16.1: Buy the index after an election-shock fall**
- Type: positional
- Market: Nifty / Sensex
- Timeframe: 1-4 years
- Entry: After a surprise general-election result, when the index falls sharply (about 31% in his example: 6,500 to 4,500), buy in parts
- Stop: number not given
- Exit: Hold 1-4 years
- Conditions: Result must be a surprise to markets
- Data needed: Election dates, Nifty and Sensex history
- Testable: partly
- Claim: Sensex 4,500 to 25,000 within four years (transcript may be wrong)
- Clarity: medium

**Rule 16.2: Return-expectation cap: plan with 15-18%, not more**
- Type: investing
- Market: Indian equity funds
- Timeframe: 5 years or more
- Entry: Use at most 15-18% a year in goal planning; 18-24% only for highly skilled investors
- Stop: not applicable
- Exit: not applicable
- Conditions: none given
- Data needed: Fund and index rolling returns
- Testable: yes
- Claim: Good funds gave 15-18% a year over 5-7 years
- Clarity: high

**Rule 16.3: Keep 2-4% of wealth in jewellery or gold**
- Type: investing
- Market: Gold
- Timeframe: Long term
- Entry: 2-4% of total wealth
- Stop: not applicable
- Exit: Only in a family emergency
- Conditions: none given
- Data needed: Gold price in rupees
- Testable: partly
- Claim: none
- Clarity: medium

**C. Forecasts to track**

- 2030: India's yearly savings of $3 trillion, $300 billion of it into equity.
- Long-term equity fund returns of 15-18% at most.

**D. Comment**

- Useful: buying after an election-shock fall is testable, though there are very few cases.
- Weakness: the historical figures as captioned look unreliable and must be replaced by real index data.
- The return figures come from a strong past period.

---

### Video 17: Prashant Jain's Diwali Market Strategy: Why He Prefers Large Caps And Warns Against AI-Themed Stocks | ET Now | tF3FcDfCpfk

**Useful: PARTLY**

**A. Key points**

1. Very little text survived. The title says he prefers large caps and warns against AI-themed stocks.
2. The anchor refers to a large reversal of the AI trade from Monday to Thursday after the US midterm elections, and asks whether it formed a new base for the Indian index.
3. The rupee has fallen 15% against the yuan. Check: this equals a yuan rise of about 18%, in line with the 'almost 20%' in Video 5.
4. Automobile companies face a 1-2% hit to margins (cause cut).
5. Taxes: the middle class pays 30-40%, companies 25%.
6. '50 70%' is heard without any context, so it is not used.

**B. Rules**

**Rule 17.1: Rupee fall against the yuan favours local makers that compete with Chinese imports**
- Type: macro
- Market: Chemicals, capital goods, import-competing manufacturers
- Timeframe: 6-12 months [proposed]
- Entry: Overweight when the rupee is down 15% or more against the yuan (period not given)
- Stop: number not given
- Exit: When the move reverses [proposed]
- Conditions: Exclude companies that import Chinese inputs. The link to stocks is inferred; only the currency figure is in the text
- Data needed: CNY-INR, sector baskets, import dependence
- Testable: yes
- Claim: Rupee down 15% against the yuan
- Clarity: low

**Rule 17.2: Large caps over AI-themed stocks**
- Type: investing
- Market: Nifty vs AI-themed basket
- Timeframe: 12 months [proposed]
- Entry: Hold Nifty or large caps; avoid stocks bought mainly for an AI story
- Stop: number not given
- Exit: number not given
- Conditions: From the title only
- Data needed: Nifty, an AI-themed basket
- Testable: partly
- Claim: none
- Clarity: low

**Rule 17.3: Auto margin caution**
- Type: investing
- Market: Nifty Auto
- Timeframe: 1-2 quarters
- Entry: Cut earnings estimates for a 1-2% margin hit before buying auto stocks
- Stop: not applicable
- Exit: not applicable
- Conditions: Cause not in the transcript
- Data needed: Quarterly auto margins
- Testable: yes
- Claim: Auto companies face a 1-2% margin hit
- Clarity: low

**C. Forecasts to track**

- Auto margins down 1-2% (period not given).
- Large caps preferred (from the title; number and date not given).

**D. Comment**

- The yuan-rupee move is confirmed by two speakers, which makes that theme worth testing.
- Weakness: the reasons for preferring large caps are not in the text.
- This video needs its full transcript before its views are used.

---

### Video 18: Rakesh Jhunjhunwala To ET NOW - Full Exclusive Interview | ET Now | xrWhmtK3vjk

**Useful: YES**

**A. Key points**

1. Old interview, about 2018 (inferred). One section is the same as Video 16; those points and rules are not repeated here.
2. Mid-cap excess: stocks rose five times (100 to 500) and then gave back 40% of that gain. He judged that 50-60% of the excess had been corrected. This is a time correction, not a bear market.
3. Of a 70% gain in 2017, he assumed only 40-50% of the rise would last. 95% of the market rose in 2017 (the anchor's figure); selection was to matter more afterwards.
4. High P/E is deserved only with a good business, governance and cash profile.
5. Credit rule: credit growth = 1.25 to 1.5 times nominal GDP growth. With nominal growth of at least 12% (7-8% real + 4-5% inflation), credit must grow 15-18%.
6. Share shift: about 70% of the banking sector can grow only 5-10%, so the rest could grow up to '50%'. Check: this needs about 27-48% growth from the other 30%, so 50% is the upper end.
7. Corporate lender recovery: return on equity 6-8% now, but 17-18% before provisions. As provisions end, it returns to 17-18% by 2020-21.
8. Double gain: price = EPS x P/E; both rise. Banks at 4 times book had a steady 18% return on equity and 1.5% return on assets.
9. Consumer companies: good margins, cash flow, payouts and governance explain high P/E; whether this can last was an open question.
10. Pharma: bullish. Example: Rs 5,000 crore sales on Rs 500 crore capital employed, with return on equity near 100%.
11. Deleveraging case: a Jaypee group infrastructure company, where about Rs 5,000 crore debt was settled with banks, against a cement business he valued above that (names partly cut).
12. Global risks: China's very high debt; the second risk is cut.

**B. Rules**

**Rule 18.1: Bank turnaround: normal pre-provision return hidden by provisions**
- Type: investing
- Market: Indian corporate lenders
- Timeframe: 2-3 years
- Entry: Buy when ROE is 6-8% but pre-provision ROE is 17-18%, and provisions start falling [proposed: credit cost down two quarters in a row]
- Stop: number not given
- Exit: When ROE returns to 17-18% or P/B reaches its normal range [second part proposed]
- Conditions: Legacy bad loans already recognised; credit growing
- Data needed: Bank results: ROE, pre-provision profit, credit cost, P/B
- Testable: yes
- Claim: ROE to return to 17-18% by 2020-21; both EPS and P/E rise
- Clarity: high

**Rule 18.2: Credit growth = 1.25-1.5 x nominal GDP growth**
- Type: macro
- Market: Nifty Bank
- Timeframe: Yearly
- Entry: Positive on banks when actual credit growth is below this range and starts rising [use proposed]
- Stop: number not given
- Exit: When credit growth is far above 1.5 x nominal GDP (overheating) [proposed]
- Conditions: Nominal GDP growth of 12% implies 15-18%
- Data needed: RBI credit data, nominal GDP
- Testable: yes
- Claim: A worldwide relation
- Clarity: high

**Rule 18.3: Mid-cap excess correction gauge**
- Type: positional
- Market: Nifty Midcap
- Timeframe: 6-18 months
- Entry: Start buying good mid caps after they give back 40% of a large rise
- Stop: number not given
- Exit: number not given
- Conditions: Good business, governance and cash flow; expect a time correction
- Data needed: Midcap index and stock OHLC
- Testable: yes
- Claim: 50-60% of the excess had been corrected
- Clarity: medium

**Rule 18.4: After a year in which most stocks rise, expect selective returns**
- Type: investing
- Market: Indian equities
- Timeframe: The next 12 months
- Entry: When about 95% of stocks rose in a year (or the market gained like 2017), move from broad exposure to high-quality stocks
- Stop: number not given
- Exit: number not given
- Conditions: Assume only 40-50 points of a 70% gain may last
- Data needed: Yearly percentage of advancing stocks, following-year returns
- Testable: yes
- Claim: 95% of the market rose in 2017
- Clarity: medium

**Rule 18.5: P/E premium only for governance, cash flow and payout**
- Type: investing
- Market: Indian consumer and quality stocks
- Timeframe: Multi-year
- Entry: Accept a high P/E only if return ratios, cash conversion and dividend payout are high and governance is clean
- Stop: number not given
- Exit: number not given
- Conditions: P/E limit not given
- Data needed: ROE, cash flow, payout, governance record
- Testable: partly
- Claim: These factors explain why high P/Es hold
- Clarity: medium

**C. Forecasts to track**

- Corporate banks' return on equity back to 17-18% by 2020-21 (already past; check against results).
- Credit growth of 15-18% (from about 2018).
- 2030: savings of $3 trillion, as in Video 16.

**D. Comment**

- Very useful: the credit-growth multiplier and the 'pre-provision profit versus provisions' bank turnaround screen.
- Weakness: his deadline can be checked today, and any delay shows the timing risk. Provisions can also stay high for years.
- The Jaypee case shows why a stated asset value is not proof of equity value.

---

## 1. Top 10 most promising rules

Ranked by how clear and testable they are, not by proven profit. None has been backtested here.

1. **Rule 13.1 - Small-cap P/B below its 5-year 25th percentile:** a fixed numeric trigger on free NSE index data; only the exit has to be designed.
2. **Rule 10.2 - Bank overweight while non-food credit grows 15-20%:** RBI publishes the data every fortnight, and the signal has a clear on/off range.
3. **Rule 18.1 - Bank turnaround: normal pre-provision return hidden by provisions:** exact return levels plus a logical double effect on EPS and valuation.
4. **Rule 15.1 - Top-10 US free cash flow and buybacks:** an early warning for the AI trade based on reported numbers, not opinion.
5. **Rule 13.2 - Small-cap quality-growth screen:** four measurable filters (growth, ROE, debt, cash) that any screener can run.
6. **Rule 10.3 - Wedding-season trade in hotels and aviation:** a defined yearly window; ten or more years of data can prove or reject it quickly.
7. **Rule 5.2 - Chemicals when the yuan rises against the rupee:** two speakers quote a similar move (about 18-20%), and the currency data is free.
8. **Rule 4.1 - Call OI vs put OI at a round strike (corrected):** a direct intraday options test once the two errors in the notes are fixed.
9. **Rule 1.4 - Fibonacci pullback-strength long:** fully mechanical levels; the real reward-to-risk (about 1.6) is known in advance.
10. **Rule 8.3 - State-selling overhang in PSU stocks:** offer-for-sale dates and holdings are public, so a clean event study is possible.

## 2. CSV block

```csv
packet,video_id,title,rule,type,market,timeframe,entry,stop,exit,conditions,data_needed,testable,claim,clarity
Packet_2026-12-08_09,0L6Rcgp6j7Y,Four Price Action Secrets (The Ultimate Guide To Price Action),Large no-wick green candle long,swing,Any liquid stock or index,Not given [proposed: daily],"Open of the next candle after a large green candle with no wicks [proposed: body at least 1.5 x ATR(14), each wick at most 5% of the range]",Just below the candle low,"2 x risk, or the previous high",Candle low is treated as support; volume or VWAP confirmation preferred,OHLCV,yes,Price often rebounds from this level,medium
Packet_2026-12-08_09,0L6Rcgp6j7Y,Four Price Action Secrets (The Ultimate Guide To Price Action),50-DMA mean-reversion long,swing,Any liquid stock or index,Daily,"Close more than 2% below the 50-day MA, then a higher low forms [proposed: buy above the high of the higher-low candle]",Recent swing low,"50-day MA, or 1:2 reward-to-risk",[proposed] skip if the distance to the 50-DMA is less than the risk,"Daily OHLC, 50-DMA",yes,Price far below the average tends to revert upward,medium
Packet_2026-12-08_09,0L6Rcgp6j7Y,Four Price Action Secrets (The Ultimate Guide To Price Action),Pullback breakout in an uptrend,swing,Any liquid stock or index,Not given [proposed: daily or 15 minute],Sharp upward candle breaks the prior swing high after a pullback,Below the pullback low,"2 x risk, or a reversal candle",Uptrend in place; sharp pullback first,"OHLC, swing detection",yes,none,medium
Packet_2026-12-08_09,0L6Rcgp6j7Y,Four Price Action Secrets (The Ultimate Guide To Price Action),Fibonacci pullback-strength long,swing,Any liquid stock or index,Not given,"With 0 = swing low and 1 = swing high: the pullback holds above 0.382, then price breaks back above 0.618",0.382 level,"Prior swing high (reward-to-risk about 1.6, calculated), or 1:2","If price falls below 0.382 (a deep pullback), no long; a short may be considered","OHLC, swing detection",yes,A shallow pullback is bullish,medium
Packet_2026-12-08_09,0L6Rcgp6j7Y,Four Price Action Secrets (The Ultimate Guide To Price Action),Upside-extreme mean reversion (mirror rule),swing,Any liquid stock or index,Daily,Price far above the 50-day MA [proposed: more than 2%] and then a lower high; short or book profit,[proposed] recent swing high,50-day MA,Mentioned only as 'the opposite holds',"Daily OHLC, 50-DMA",yes,none,low
Packet_2026-12-08_09,4ZTQnG8ye8U,FIIs की भारत में धमाकेदार वापसी! विदेशी निवेशकों का अचानक क्यों बदला मूड? जानिए Ajay Bagga से!,Avoid aggressive longs in Indian metal stocks when the US weakens,macro,Nifty Metal,Positional,"No new metal longs while the US market is weak [proposed: S&P 500 below its 200 DMA, or US manufacturing PMI below 50]",not applicable,Resume when the US signal turns positive [proposed],US market or economic weakness; definition not given,"S&P 500, US PMI, Nifty Metal",yes,none,low
Packet_2026-12-08_09,5oOEZKtQZuU,"RBI Rate Hike, Yet Market Rallied on Friday: Why? Nifty 26,000 Explained | Anil Singhvi",Bullish reaction to bad policy news,swing,Nifty futures or options,1-2 days,"RBI hikes by 0.5% or more and Nifty still closes above a key level (26,000 here) [general form proposed: hike above consensus and Nifty closes positive]","200 points below entry (added by the notes, not the speaker)","Nifty back below 26,000, or after 2 trading days (added by the notes)",VIX weak,"RBI policy dates, consensus, Nifty OHLC, India VIX",yes,The market rallied despite the hike,medium
Packet_2026-12-08_09,5oOEZKtQZuU,"RBI Rate Hike, Yet Market Rallied on Friday: Why? Nifty 26,000 Explained | Anil Singhvi",Gold or silver long when the dollar index breaks below 105,swing,"Gold, silver",5 days,Dollar index closes below 105 after being above it [cross requirement proposed; the notes only say 'below 105'],5% of the gold price (added by the notes; wide for a 5-day trade),"Dollar index back above 105, or after 5 days (added by the notes)",The 105 level is specific to that week; a moving-average break would generalise better,"Dollar index, gold, silver daily",yes,A dollar index below 105 is positive for gold,medium
Packet_2026-12-08_09,5oOEZKtQZuU,"RBI Rate Hike, Yet Market Rallied on Friday: Why? Nifty 26,000 Explained | Anil Singhvi",Heavy call open interest at a round strike acts as resistance,options,Nifty weekly and monthly options,Until expiry,"Expect price to stall near the strike with the highest call OI (26,000); book longs there",number not given [proposed: rule fails on a close above the strike with call OI falling],At the strike,Same strike heavy in both weekly and monthly series,"Strike-wise OI, Nifty OHLC",yes,"High OI at 26,000 calls suggests resistance",medium
Packet_2026-12-08_09,8Cm2Y_A2UYM,Option Chain को देख कर Call और Put लेना सीखे | Option Chain Analysis Hindi,Call OI vs put OI bias at a psychological strike (corrected),options,Nifty options,Intraday,"After the open near a round level: call OI > put OI, buy a put; put OI > call OI, buy a call [proposed: one side at least 1.5 x the other, checked at 9:45]",Put: 1% above the resistance strike. Call: 1% below the support strike (corrected direction),"Price reaches the opposite psychological level, or the OI balance flips",Price opens near the level; distance not given. Strike and expiry not given,"Intraday strike-wise OI, Nifty 5-minute data, option prices",yes,none,medium
Packet_2026-12-08_09,8Cm2Y_A2UYM,Option Chain को देख कर Call और Put लेना सीखे | Option Chain Analysis Hindi,OI walls as support and resistance (corrected),options,Nifty options,Intraday,Price holding above a strike with heavy put OI: buy a call. Price holding below a strike with heavy call OI: buy a put,1% beyond the strike on the losing side (corrected),Price crosses to the opposite side of the level,Heavy = highest OI in the chain [proposed],"Strike-wise OI, Nifty price",yes,none,medium
Packet_2026-12-08_09,JL00zft_ooc,Gurmeet Chaddha’s Market Strategy: Where He Sees 20-25% Earnings Growth | Large Caps Vs Midcaps,Fade a one-quarter growth spurt in Tata Elxsi,swing,Tata Elxsi (extend to mid-cap IT),1-3 quarters,"After a quarter with constant-currency sequential growth of 2-2.5% or more and a sharp jump (20% in a week here), avoid chasing or book profit",number not given,Review after 2-3 quarters,Growth not clearly sustainable,"Quarterly constant-currency growth, daily OHLC",yes,"A spurt, then 2-3 disappointing quarters",medium
Packet_2026-12-08_09,JL00zft_ooc,Gurmeet Chaddha’s Market Strategy: Where He Sees 20-25% Earnings Growth | Large Caps Vs Midcaps,Chemicals benefit when the yuan rises strongly against the rupee,macro,Indian chemical stocks,6-12 months [proposed],Overweight chemicals when CNY-INR is up strongly (almost 20% here; period not given),number not given,When CNY-INR reverses [proposed],Company competes with Chinese supply,"CNY-INR, chemical index or basket",yes,Yuan up almost 20% against the rupee,medium
Packet_2026-12-08_09,JL00zft_ooc,Gurmeet Chaddha’s Market Strategy: Where He Sees 20-25% Earnings Growth | Large Caps Vs Midcaps,Earnings-growth hurdle of 20-25%,investing,Indian stocks,1-3 years,Choose companies with expected earnings growth of 20-25%; avoid those with only 1-3% sequential revenue growth,number not given,When growth falls below the hurdle [proposed],Good execution and results ahead of estimates,"Estimates, quarterly results",partly,The market pays for growth and good execution,medium
Packet_2026-12-08_09,JL00zft_ooc,Gurmeet Chaddha’s Market Strategy: Where He Sees 20-25% Earnings Growth | Large Caps Vs Midcaps,Order-book visibility screen,investing,"Power transmission, energy, defence",Multi-year,Buy companies with capacity sold out for 2-3 years (until 2028-2029 here) that also beat quarterly estimates,number not given,number not given,Valuation limit not given,"Order book, revenue, estimates",partly,Most transmission companies are sold out until 2028-2029,medium
Packet_2026-12-08_09,JL00zft_ooc,Gurmeet Chaddha’s Market Strategy: Where He Sees 20-25% Earnings Growth | Large Caps Vs Midcaps,"Bharti below Rs 1,800",investing,Bharti Airtel,Not given,"Below 1,800",number not given,number not given,none given,Daily OHLC,yes,Very good risk-reward at this price,medium
Packet_2026-12-08_09,JL00zft_ooc,Gurmeet Chaddha’s Market Strategy: Where He Sees 20-25% Earnings Growth | Large Caps Vs Midcaps,Capital-market stocks as a high-beta volume play,positional,Brokers and exchanges,Months,Buy when cash-market turnover recovers from a low [timing trigger proposed],number not given,When turnover falls again [proposed],High beta; hurt when cash volumes dry up,"NSE/BSE cash turnover, stock prices",yes,Groww has about 45% of new SIPs and 60%+ of new demat accounts,low
Packet_2026-12-08_09,O7JWpknzPMc,India Set For A Stock Market Breakout In 2027? Ed Yardeni Sees India Outperforming | Business News,Hawkish Fed hike: expect emerging-market currency pressure,macro,"USD-INR, Nifty",1-20 days after the Fed [proposed],"After a Fed hike of 25 bps with guidance for another hike at the next meeting, hedge or reduce rupee-sensitive longs",number not given,number not given,Guidance must turn more hawkish than expected,"Fed decisions, futures-implied rates, USD-INR",yes,"Can pressure emerging-market currencies, including the rupee",medium
Packet_2026-12-08_09,O7JWpknzPMc,India Set For A Stock Market Breakout In 2027? Ed Yardeni Sees India Outperforming | Business News,US 10-year fair value = expected inflation + real yield,macro,US 10-year Treasury,Long term,Treat about 5% (2.5% + 2.5%) as fair; yields well above it are attractive for bonds [trading use proposed],number not given,number not given,Recalculate when breakeven inflation or the TIPS yield changes,"US 10-year, TIPS yield, breakeven inflation",partly,5% is the normal rate,medium
Packet_2026-12-08_09,Qh6sSXCzawA,"Emmvee Photovoltaic Q2 Interview: CEO On FY27 Guidance, Margins And Expansion Plans | ET Now",Solar maker capacity check: value modules at 60% and cells at 90% peak utilisation,investing,Indian solar module and cell makers,Quarterly,"Estimate peak revenue with these limits, not nameplate capacity; prefer companies with a large gap between current and practical peak plus a strong order book",not applicable,not applicable,Order book (10.4 GW) and inflow (1.5 GW) support the volume,"Capacity, utilisation, order book of peers",partly,"Module lines peak at about 60%, cells at about 90%",medium
Packet_2026-12-08_09,Qh6sSXCzawA,"Emmvee Photovoltaic Q2 Interview: CEO On FY27 Guidance, Margins And Expansion Plans | ET Now",Debt-funded expansion check,investing,Indian manufacturing,At each expansion announcement,"Flag a company when debt funds about 60% or more of a new plant (3,300 of 5,500 crore here) [threshold proposed from this case]",not applicable,not applicable,Judge with current utilisation and cash flow,"Project cost, debt, cash flow",yes,none,low
Packet_2026-12-08_09,SjJ3azccPt0,Golden years of India are ahead: Rakesh Jhunjhunwala to ET NOW | Full Interview,"Stay invested while earnings growth continues, even through a 20-25% fall",investing,Large growth stocks,Multi-year,Hold existing winners,number not given (a 20-25% price fall is not an exit),Exit when earnings growth reverses [proposed: two quarters of negative annual EPS growth],Trend leader with strong past gains,"Quarterly EPS, daily OHLC",yes,No reversal of the bull market while earnings growth continues,medium
Packet_2026-12-08_09,SjJ3azccPt0,Golden years of India are ahead: Rakesh Jhunjhunwala to ET NOW | Full Interview,Corporate profit-to-GDP mean reversion,macro,Nifty,3-5 years,Overweight Indian equity when profit-to-GDP is near 4%; reduce when near 8.5% [reduction level proposed from his range],number not given,number not given,Nominal GDP growth of 12-14%,"Corporate profit-to-GDP series, Nifty",partly,The ratio fell from 8.5% to 4%,medium
Packet_2026-12-08_09,SjJ3azccPt0,Golden years of India are ahead: Rakesh Jhunjhunwala to ET NOW | Full Interview,State-selling overhang,investing,PSU stocks with about 85% government holding,Until selling ends,Avoid while the government holds far above the 75% limit and sells 5-8% a year; consider after the holding nears 75% [75% threshold proposed],number not given,number not given,No defined disinvestment programme,"Shareholding history, OFS dates, daily OHLC",yes,Yearly sales hold the stock back,medium
Packet_2026-12-08_09,SjJ3azccPt0,Golden years of India are ahead: Rakesh Jhunjhunwala to ET NOW | Full Interview,Large-cap quality-growth screen: about 15% earnings growth with cash flow equal to profit,investing,"Indian large caps, especially IT",Multi-year,Buy when EPS growth is about 15% and operating cash flow / net profit is about 1 or more,number not given,number not given,Very large size is acceptable,"EPS, operating cash flow",yes,15% growth finds many buyers even at Rs 8 lakh crore,high
Packet_2026-12-08_09,Ziucz0_6xOQ,"FII Selling, Market Crash And Midcap Risks: Sandeep Tandon Reveals Where He Sees Opportunity |ET Now","High-float, low-promoter group: treat it separately in risk tests",investing,New-age listed companies,12 months,"Group stocks with promoter holding of 10% or less and free float of 75-90%, and compare volatility and drawdown with promoter-led stocks (direction not stated by the speaker)",number not given,number not given,none given,"Shareholding pattern, daily OHLC",yes,none,low
Packet_2026-12-08_09,Ziucz0_6xOQ,"FII Selling, Market Crash And Midcap Risks: Sandeep Tandon Reveals Where He Sees Opportunity |ET Now",Prefer very low-cost funds for debt-like money,investing,Debt and arbitrage type mutual funds,1 year or more,Choose funds with an expense ratio of 5-20 basis points when the category is the same,not applicable,not applicable,Compare return after cost and tax with bank products,"Expense ratios, fund returns",yes,Cost structure may be 90% lower than banks,medium
Packet_2026-12-08_09,_T3IBCsuze0,Nifty's Next Big Rally To Be Led By Banks: Rahul Arora's Market Outlook,Sector leadership = index weight x expected earnings growth,investing,Nifty sectors,6-12 months,"Overweight the sector with the highest (weight x expected growth); banks and financials here: about 40% weight, 15-20% growth",number not given,Re-rank every quarter [proposed],"Compare IT, FMCG and Reliance","Sector weights, consensus EPS growth, sector returns",yes,Banks will lead the next Nifty rally,high
Packet_2026-12-08_09,_T3IBCsuze0,Nifty's Next Big Rally To Be Led By Banks: Rahul Arora's Market Outlook,Bank overweight while non-food credit grows 15-20%,positional,Nifty Bank vs Nifty,Months,Long banks relative to Nifty while non-food credit growth is 15-20% year on year,number not given,Credit growth below 15% [proposed],Trend has held about 18 months,"RBI fortnightly credit data, Nifty Bank, Nifty",yes,Credit growth in the 15-20% range for about 18 months,high
Packet_2026-12-08_09,_T3IBCsuze0,Nifty's Next Big Rally To Be Led By Banks: Rahul Arora's Market Outlook,Wedding-season long in hotels and aviation,positional,Listed hotels and airlines,2-3 months,Buy at the start of the wedding season [proposed: early November],number not given,After 2-3 months [proposed: end of January],Room rates up 7-8% a year,"Daily OHLC of hotel and airline stocks, at least 10 years",yes,Strength to last the next 2-3 months,medium
Packet_2026-12-08_09,_T3IBCsuze0,Nifty's Next Big Rally To Be Led By Banks: Rahul Arora's Market Outlook,Staples turnaround trigger,investing,Nifty FMCG,Quarterly,Add staples when volume growth reaches 3-5% after 0-2%,number not given,Volume growth back below 2% [proposed],Do not wait for 8-10%,"Company volume growth, Nifty FMCG",yes,0-2% volume growth for the last two and a half years,medium
Packet_2026-12-08_09,dHCvHcXzLpU,Endurance Technologies: Can Higher CAPEX Unlock The Next Growth Phase? | Business News | ET Now,Margin-trough auto ancillary buy,investing,Endurance Technologies (extend to auto ancillaries),2-4 quarters,Buy when revenue grows strongly (32%) but margin is at a trough (India 10.5%) and dated price pass-through is confirmed (1 October),number not given,If the next quarter fails to show the guided margin (11.5%),Debt / EBITDA about 0.5; raw-material cost easing,"Quarterly results, aluminium price, price-revision dates",partly,10.5% was probably the worst margin,high
Packet_2026-12-08_09,dHCvHcXzLpU,Endurance Technologies: Can Higher CAPEX Unlock The Next Growth Phase? | Business News | ET Now,Aluminium price as a lead signal for die-casting margins,macro,Aluminium die-casting companies,1-2 quarters,Favour when aluminium falls for a quarter; avoid when it rises sharply [direction derived from 70% raw-material cost and pass-through delay],number not given,number not given,Pass-through lag of about one quarter [proposed],"LME or MCX aluminium, quarterly margins",yes,Margin depends heavily on raw-material prices,medium
Packet_2026-12-08_09,dHCvHcXzLpU,Endurance Technologies: Can Higher CAPEX Unlock The Next Growth Phase? | Business News | ET Now,Regulation trigger: ABS rule for two-wheelers,investing,Brake and ABS suppliers,Event,Build a watchlist now; buy when the effective date is officially announced [entry proposed],number not given,number not given,Date not announced yet,"Government notifications, stock OHLC",partly,Brakes raise margin and return on capital,medium
Packet_2026-12-08_09,dHCvHcXzLpU,Endurance Technologies: Can Higher CAPEX Unlock The Next Growth Phase? | Business News | ET Now,Conflict check: analysts bullish while domestic institutions cut holdings,investing,Indian mid caps,Quarterly,Be cautious when most ratings are buy (17 of 19) but domestic institutional holding has fallen 3 points (14% to 11%) [rule proposed from the data],not applicable,not applicable,Check the period of the fall; it is not given,"Shareholding pattern, analyst ratings",yes,none,low
Packet_2026-12-08_09,exIoOd_2ExU,Is India’s Bull Market Back? Anup Maheshwari Shares His Outlook | The Interview With Ayesha Faridi,Relative catch-up: buy India after 12 months of flat returns while other markets rose,macro,Nifty vs MSCI World or emerging markets,12 months,Nifty 12-month return near zero and trailing global peers strongly [proposed: by 15 points or more],number not given,After 12 months [proposed],Expected return 10-15%,Nifty and MSCI index returns,yes,Return expectations are back to 10-15%,medium
Packet_2026-12-08_09,exIoOd_2ExU,Is India’s Bull Market Back? Anup Maheshwari Shares His Outlook | The Interview With Ayesha Faridi,US concentration warning,macro,US equities,Long term,Reduce US weight when top-10 concentration is at an extreme and incremental free cash flow goes mainly into AI hardware (thresholds not given),number not given,number not given,none given,"S&P 500 weights, capex and free cash flow of the top 10",partly,Nearly all incremental free cash flow goes into hardware and data centres,low
Packet_2026-12-08_09,g_dZu6bZ168,Small Caps Are Still Cheap? Samit Vartak Reveals Where The Next Rally Could Come From | ET Now,Small-cap price-to-book percentile buy,positional,Nifty Smallcap 250 or 100,Monthly check; hold 1-3 years [proposed],Index P/B falls below the 25th percentile of its last 5 years; buy in parts,number not given,P/B above the 75th percentile of 5 years [proposed],Earnings growth still positive (small-cap median close to 25%),"NSE index P/B history, index returns",yes,Rarely happens; it occurred in March-April,high
Packet_2026-12-08_09,g_dZu6bZ168,Small Caps Are Still Cheap? Samit Vartak Reveals Where The Next Rally Could Come From | ET Now,Small-cap quality-growth screen,investing,Indian small caps,2-3 years,"Earnings growth of 20% or more, ROE of 15% or more, debt-to-equity below 0.5, operating cash flow / profit of 100% or more [last two thresholds proposed from his ranges]",number not given,When growth falls below 20%,Reject 40-50% growth without cash flow,"Screener data: EPS, ROE, debt, cash flow",yes,Small-cap ROE rose from 9-12% to about 15%,high
Packet_2026-12-08_09,g_dZu6bZ168,Small Caps Are Still Cheap? Samit Vartak Reveals Where The Next Rally Could Come From | ET Now,Follow the market-cap segment with the fastest median earnings growth,positional,Nifty vs Midcap vs Smallcap indices,Quarterly,"Tilt to the segment with the highest median earnings growth (small 25%, mid 20-23%, large 18-19%)",number not given,Re-rank after each results season,Combine with the valuation percentile,Quarterly EPS of all listed companies by segment,yes,Growth falls with size,medium
Packet_2026-12-08_09,g_dZu6bZ168,Small Caps Are Still Cheap? Samit Vartak Reveals Where The Next Rally Could Come From | ET Now,Avoid cyclicals at peak earnings,investing,Cyclical stocks,3-4 years,Avoid when current earnings are far above normal and could fall to a fraction in 3-4 years,not applicable,not applicable,'Peak' not defined [proposed: margin above the 90th percentile of 10 years],10-year margin history,partly,Earnings may be 20% of the current level in 3-4 years (transcript may be wrong),low
Packet_2026-12-08_09,ngK5XI1KlJU,"Indian Markets Are A Compressed Spring, Ready To Bounce Back? Samit Vartak Sees Big Opportunity!",Growth hurdle: 20%+ earnings growth for 2-3 years,investing,"Indian stocks, mainly small caps",2-3 years,Buy only if expected earnings growth is 20% or more for 2-3 years at a reasonable valuation,number not given,When expected growth falls below 20%,Size the position for a possible 30-40% fall in a month,"Estimates, past EPS",partly,Most such companies are in small caps,medium
Packet_2026-12-08_09,ngK5XI1KlJU,"Indian Markets Are A Compressed Spring, Ready To Bounce Back? Samit Vartak Sees Big Opportunity!",P/E-to-growth limit: avoid 80-90 P/E for 20-25% growth,investing,Defence and other popular themes,1-3 years,Avoid when P/E divided by growth is above 3 [threshold proposed; his example is 3.2 to 4.5],not applicable,not applicable,none given,"P/E, growth estimates, forward returns",yes,Many defence stocks trade at 80-90 times earnings,medium
Packet_2026-12-08_09,ngK5XI1KlJU,"Indian Markets Are A Compressed Spring, Ready To Bounce Back? Samit Vartak Sees Big Opportunity!",Small-cap position sizing for a 30-40% monthly fall,investing,Indian small caps,Always,"Size each position so that a 40% fall costs no more than a fixed part of capital [proposed: 2%, so a 5% position]",not applicable,not applicable,none given,Monthly returns of small-cap stocks,yes,Small caps can fall 30-40% in a month,medium
Packet_2026-12-08_09,ngK5XI1KlJU,"Indian Markets Are A Compressed Spring, Ready To Bounce Back? Samit Vartak Sees Big Opportunity!",IT re-rating trade,swing,Nifty IT,Weeks to months,Buy after a long P/E compression when sentiment turns [proposed: P/E below the 25th percentile of 5 years],number not given,P/E up by 15-20%,"Multiple change only, not earnings",Nifty IT P/E history,yes,IT multiples can jump 15-20%,low
Packet_2026-12-08_09,oYLDwowLRr8,US Markets Are My Biggest Worry! Vishal Kampani Warns Of Global Market Shake-Up | JM Financials,AI-trade early warning: falling buybacks plus negative free cash flow in the top-10 US companies,macro,"Nasdaq 100, S&P 500",Quarterly,Reduce US AI exposure when combined free cash flow after capex turns negative and buybacks fall year on year,number not given,Re-enter when free cash flow turns positive [proposed],Debt-funded capex rising ($600 billion this year),Quarterly cash-flow statements of the top 10,yes,Returns will fall as buybacks stop; questions come in 2027-28,high
Packet_2026-12-08_09,oYLDwowLRr8,US Markets Are My Biggest Worry! Vishal Kampani Warns Of Global Market Shake-Up | JM Financials,Financials at a low growth-adjusted valuation,investing,Nifty Financial Services,1-3 years,Overweight when P/B or P/E divided by growth is at a 15-year low,number not given,When it returns to the average [proposed],Credit growth healthy,Sector valuation and growth history,yes,Lowest growth-adjusted valuation in his 15-year career,medium
Packet_2026-12-08_09,oYLDwowLRr8,US Markets Are My Biggest Worry! Vishal Kampani Warns Of Global Market Shake-Up | JM Financials,Crude at $80 or below is positive for India (subject inferred),macro,Nifty,Positional,Favourable regime when Brent is at or below $80,number not given,Brent above $80 [proposed],Subject not in the transcript; crude is an inference,"Brent, Nifty",yes,'80 and below' is boom time for India (transcript unclear),low
Packet_2026-12-08_09,oYLDwowLRr8,US Markets Are My Biggest Worry! Vishal Kampani Warns Of Global Market Shake-Up | JM Financials,"Alternative allocation: gold 8-10%, crypto 1-2%",investing,Multi-asset portfolio,Long term; rebalance period not given,Gold 8-10% and crypto 1-2% of the portfolio,not applicable,Rebalance yearly [proposed],Hedge against US debt and AI risk,Asset returns in rupees,yes,none,high
Packet_2026-12-08_09,oYLDwowLRr8,US Markets Are My Biggest Worry! Vishal Kampani Warns Of Global Market Shake-Up | JM Financials,Use IPO valuation cut and anchor mix as demand gauges,investing,Indian mainboard IPOs,Listing to 6 months,Prefer issues with domestic anchors present and a final valuation 25-30% below the filing value (meaning inferred),number not given,number not given,The market-wide average cut is also a sentiment gauge,"Draft and final prospectus, anchor lists, listing returns",partly,The gap rose from 10-15% to 25-30%,low
Packet_2026-12-08_09,rhVHVrGD4-o,Rakesh Jhunjhunwala's EXCLUSIVE Interview To ET NOW | Part 2,Buy the index after an election-shock fall,positional,Nifty / Sensex,1-4 years,"After a surprise general-election result, when the index falls sharply (about 31% in his example: 6,500 to 4,500), buy in parts",number not given,Hold 1-4 years,Result must be a surprise to markets,"Election dates, Nifty and Sensex history",partly,"Sensex 4,500 to 25,000 within four years (transcript may be wrong)",medium
Packet_2026-12-08_09,rhVHVrGD4-o,Rakesh Jhunjhunwala's EXCLUSIVE Interview To ET NOW | Part 2,"Return-expectation cap: plan with 15-18%, not more",investing,Indian equity funds,5 years or more,Use at most 15-18% a year in goal planning; 18-24% only for highly skilled investors,not applicable,not applicable,none given,Fund and index rolling returns,yes,Good funds gave 15-18% a year over 5-7 years,high
Packet_2026-12-08_09,rhVHVrGD4-o,Rakesh Jhunjhunwala's EXCLUSIVE Interview To ET NOW | Part 2,Keep 2-4% of wealth in jewellery or gold,investing,Gold,Long term,2-4% of total wealth,not applicable,Only in a family emergency,none given,Gold price in rupees,partly,none,medium
Packet_2026-12-08_09,tF3FcDfCpfk,Prashant Jain's Diwali Market Strategy: Why He Prefers Large Caps And Warns Against AI-Themed Stocks,Rupee fall against the yuan favours local makers that compete with Chinese imports,macro,"Chemicals, capital goods, import-competing manufacturers",6-12 months [proposed],Overweight when the rupee is down 15% or more against the yuan (period not given),number not given,When the move reverses [proposed],Exclude companies that import Chinese inputs. The link to stocks is inferred; only the currency figure is in the text,"CNY-INR, sector baskets, import dependence",yes,Rupee down 15% against the yuan,low
Packet_2026-12-08_09,tF3FcDfCpfk,Prashant Jain's Diwali Market Strategy: Why He Prefers Large Caps And Warns Against AI-Themed Stocks,Large caps over AI-themed stocks,investing,Nifty vs AI-themed basket,12 months [proposed],Hold Nifty or large caps; avoid stocks bought mainly for an AI story,number not given,number not given,From the title only,"Nifty, an AI-themed basket",partly,none,low
Packet_2026-12-08_09,tF3FcDfCpfk,Prashant Jain's Diwali Market Strategy: Why He Prefers Large Caps And Warns Against AI-Themed Stocks,Auto margin caution,investing,Nifty Auto,1-2 quarters,Cut earnings estimates for a 1-2% margin hit before buying auto stocks,not applicable,not applicable,Cause not in the transcript,Quarterly auto margins,yes,Auto companies face a 1-2% margin hit,low
Packet_2026-12-08_09,xrWhmtK3vjk,Rakesh Jhunjhunwala To ET NOW - Full Exclusive Interview,Bank turnaround: normal pre-provision return hidden by provisions,investing,Indian corporate lenders,2-3 years,"Buy when ROE is 6-8% but pre-provision ROE is 17-18%, and provisions start falling [proposed: credit cost down two quarters in a row]",number not given,When ROE returns to 17-18% or P/B reaches its normal range [second part proposed],Legacy bad loans already recognised; credit growing,"Bank results: ROE, pre-provision profit, credit cost, P/B",yes,ROE to return to 17-18% by 2020-21; both EPS and P/E rise,high
Packet_2026-12-08_09,xrWhmtK3vjk,Rakesh Jhunjhunwala To ET NOW - Full Exclusive Interview,Credit growth = 1.25-1.5 x nominal GDP growth,macro,Nifty Bank,Yearly,Positive on banks when actual credit growth is below this range and starts rising [use proposed],number not given,When credit growth is far above 1.5 x nominal GDP (overheating) [proposed],Nominal GDP growth of 12% implies 15-18%,"RBI credit data, nominal GDP",yes,A worldwide relation,high
Packet_2026-12-08_09,xrWhmtK3vjk,Rakesh Jhunjhunwala To ET NOW - Full Exclusive Interview,Mid-cap excess correction gauge,positional,Nifty Midcap,6-18 months,Start buying good mid caps after they give back 40% of a large rise,number not given,number not given,"Good business, governance and cash flow; expect a time correction",Midcap index and stock OHLC,yes,50-60% of the excess had been corrected,medium
Packet_2026-12-08_09,xrWhmtK3vjk,Rakesh Jhunjhunwala To ET NOW - Full Exclusive Interview,"After a year in which most stocks rise, expect selective returns",investing,Indian equities,The next 12 months,"When about 95% of stocks rose in a year (or the market gained like 2017), move from broad exposure to high-quality stocks",number not given,number not given,Assume only 40-50 points of a 70% gain may last,"Yearly percentage of advancing stocks, following-year returns",yes,95% of the market rose in 2017,medium
Packet_2026-12-08_09,xrWhmtK3vjk,Rakesh Jhunjhunwala To ET NOW - Full Exclusive Interview,"P/E premium only for governance, cash flow and payout",investing,Indian consumer and quality stocks,Multi-year,"Accept a high P/E only if return ratios, cash conversion and dividend payout are high and governance is clean",number not given,number not given,P/E limit not given,"ROE, cash flow, payout, governance record",partly,These factors explain why high P/Es hold,medium
```

ALL VIDEOS DONE: 18
