# Packet_2026-12-03_13 — Analysis (8 videos)

Notes on conventions:
- "(transcript may be wrong)" = number as heard in auto-captions, looks garbled or inconsistent.
- "number not given" = speaker did not state it; nothing guessed.
- Index lot sizes are given as the speaker states them. Check current NSE/BSE lot sizes and weekly-expiry weekdays before testing, because both changed in 2025.

---

### Video 1: Option Selling Se 300-400 Points Kaise Kamaye? | Hedging Strategy 2026 | Jabalpur Share Bazar | m8PorhAFRog
Useful: PARTLY

**A. Key points**
1. "Directional hedging" on Sensex: sold 10 lots (Sensex lot = 20, so qty 200) of an option at ~₹389–390, hedged with a bought option costing about ₹10,000 in total. The premium later fell to ~₹82, which is about 308 points × 200 = ~₹61,600. That matches the claimed ₹60–62k running profit.
2. Entry time was ~3:15 PM on the BankNifty/Sensex monthly-expiry day, after a late-day selloff. The position was still open at ~11:00 AM the next day (overnight hold).
3. Setup logic: the market had been in correction/trending one way for 2–4 days and put premiums were inflated. The speaker says that after a 2–3 day one-way trend near expiry, short covering usually comes. BankNifty broke its previous low into a "heavy support" zone with large put writing (OI), and a 3-candle reversal formed there. The view was bullish, so the inflated side was sold (put sold, implied).
4. OI rule: heavy put writing (put OI) at a strike = support, bullish view. Heavy call writing = resistance, bearish view.
5. Mirror trade: wait for the market to reach a "big resistance" area, then sell a call (hedged).
6. Capital: ₹50,000–60,000 per lot for directional hedging (₹5 lakh for 10 lots claimed). Claimed return ~10% on capital. Max loss shown: ₹17,000.
7. Option-chain tool showed "90% probability of profit". Risk:reward shown as "1:87" (transcript may be wrong). Time value of the sold option ~68 points.
8. Frequency: 1–2 directional trades per week. Target per trade: 100–300 points of premium decay (not 10–25).
9. Stated accuracy 60–80%. Claims 4–5%/month is "good" but option sellers need bigger targets (course claims of 15–20%/month excluded as promo).
10. Gap risk acknowledged: a gap-down would hurt, but the plan is to "cover the position" (no exact stop).
11. An event ("result on the 29th") was part of the context. Exact event and date: number not given.

**B. Rules**

| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1.1 | Expiry-day short-covering put sell (hedged) | options | Sensex / BankNifty | Overnight (3:15 PM to next morning) | At ~3:15 PM on monthly expiry day, sell an option with inflated put premium (strike/expiry: number not given; sold at ~₹390). Buy a far OTM hedge (~₹10,000 total for 10 lots) | number not given (max loss of hedged structure ₹17,000 for 10 lots) | Next day, once premium decays (390→82 in example). Target 100–300 points | Index trended down 2–4 consecutive days; price at a prior low / heavy support; highest put OI at or near that level; 3-candle reversal pattern near close | Intraday index OHLC, option chain OI by strike, option premiums at 3:15 PM and next day | partly | ~₹61k profit on 10 lots, 90% POP, ~10% return on ₹5L | medium |
| 1.2 | OI bias rule | options | Nifty / BankNifty / Sensex | Intraday–weekly | Bullish view where put OI is dominant at a strike; bearish where call OI dominant | n/a | n/a | Use as directional filter for which side to sell | Strike-wise OI | yes | none | medium |
| 1.3 | Sell call at resistance (mirror of 1.1) | options | Sensex / BankNifty | number not given | When index reaches a "big resistance", sell a call and hedge | number not given | number not given | Heavy call OI at the resistance | OI, price levels | partly | none | low |
| 1.4 | Sizing for directional hedge | options | Sensex | per trade | Allocate ₹50,000–60,000 capital per lot | n/a | n/a | 1–2 directional trades per week | Margin data | yes | 10% return on capital in one trade | medium |

**C. Forecasts to track**
- None with a date.

**D. Comment**
The one testable edge is "after 2–4 one-way down days, sell inflated puts into the monthly-expiry close and hold overnight for short covering". This is a mean-reversion bet that should be checked on several years of expiries. Weaknesses: the stop is undefined ("I'd cover"), the strike/expiry of the sold option is not stated, and it says the expiry was both "yesterday" and "tomorrow" (transcript may be wrong). "90% POP" is just the broker tool's estimate, not a backtest.

---

### Video 2: Catch Explosive Moves On Expiry days | Gamma Blast Strategy Revealed | Traders Guide | mATwe9Bt0Nc
Useful: YES

**A. Key points**
1. On expiry days, cheap options (₹3–5) can jump to 60–100 in the late afternoon because of gamma. Claimed 5–10x moves.
2. Entry only after 2:30 PM on expiry day.
3. Filter: the index day range (high–low) up to 2:30 PM must be under 1%.
4. Build the ATM straddle chart (same strike CE + PE combined premium). Sellers short ATM straddles, so on a sideways day the straddle chart declines from theta.
5. Trigger: wait for a breakout of the previous swing high (of the straddle chart per context, and of the index for direction). If the index breaks up, buy a call. If it breaks down, buy a put.
6. Strike: ATM or 1 strike OTM.
7. Target: 2x–3x premium (R:R 1:3). Example: entry ~15 → target 45.
8. Example 1: Sensex, 5 July expiry, range 0.49% by 2:30, ATM strike 79600, entry ~₹15, target ₹45.
9. Example 2: Nifty, ATM 23900, range 0.96%, breakout at 2:37 PM, entry ~₹50, high ~₹140, target 2x.
10. Example 3: range already above 1% ("more than 8%", transcript may be wrong) → no trade.

**B. Rules**

| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2.1 | Expiry gamma-blast option buy | options | Nifty / Sensex (expiry index) | Intraday expiry day, after 2:30 PM | After 2:30 PM, when the ATM straddle chart breaks its previous swing high, buy ATM or 1-OTM option in the direction of the index breakout (call if up, put if down) | number not given | Target 2x–3x entry premium (1:3 R:R); else exit by close | Expiry day; index (day high − day low)/price < 1% up to 2:30 PM | 1-min index data, 1-min CE+PE premiums for ATM strike, expiry calendar | yes | Options rise 5–10x; examples 15→45 target, 50→140 | high |
| 2.2 | No-trade filter | options | same | Expiry day | Skip if range by 2:30 PM ≥ 1% | n/a | n/a | — | Index intraday range | yes | none | high |

**C. Forecasts to track**
- None.

**D. Comment**
This is a clean, fully codeable rule set: a time filter, a range filter, a straddle-breakout trigger and a fixed premium target. The missing stop is the big gap. Without one, test it with something like "exit if premium falls 50%" or "exit at 3:25 PM". The tested results will also depend heavily on slippage on cheap OTM options.

---

### Video 3: (title not given) | (channel not given) | oDsf-e_UmQ8
Useful: PARTLY

**A. Key points**
1. Structure: buy 26,400 call and sell 26,600 call (bull call spread). Also sell 26,800 call and buy 26,850 call (a 50-point call credit spread above).
2. Stated max loss ₹624 for the whole position, "even for a working professional" (no monitoring needed).
3. Trade put on on the 7th, with monthly expiry on the 27th (20 days to expiry).
4. The 26,850 call was ₹22 at some point.
5. A weekly option was bought as part of the structure. Continuing the trade, it may lose another ~₹100 (rupees, decay).

**B. Rules**

| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 3.1 | Defined-risk bull call spread + far OTM call credit spread (monthly) | options | Nifty (strikes ~26,400–26,850) | Positional, ~20 days to monthly expiry | Buy 26,400 CE, sell 26,600 CE, sell 26,800 CE, buy 26,850 CE (relation to spot: number not given) | Max loss ₹624 (transcript may be wrong; looks too small for standard lot sizes) | number not given | Enter ~20 days before monthly expiry | Option chain on entry date, spot | partly | Max loss ₹624 | low |

**C. Forecasts to track**
- None.

**D. Comment**
This looks like a "set and forget" defined-risk structure for people with day jobs, but the fragment does not show spot at entry, lot count or exit rules. The ₹624 max loss is unlikely with a full Nifty lot, so maybe it is per-unit or in points. Not testable as stated.

---

### Video 4: Mota Bhai's 30-Minute Option Selling Strategy (I Don't Predict the Market) | Bull Prateek Sahni | qlTBc4epIWA
Useful: PARTLY

**A. Key points**
1. Trade only a ~30-minute window on expiry day. The speaker mentions both "2:00 PM" (actual entry) and "3:15–3:30" (stated window, "सवा5 से 3:30", transcript may be wrong). The trade shown was entered at 2:00 PM and exited at ~2:20–2:30 PM.
2. Credit spreads: put credit spread for a bullish view, call credit spread for a bearish view. Sell the expensive option, buy the cheaper one.
3. New point: on expiry day, sell an option 3 or more strikes ITM instead of ATM. Its intrinsic value stays, but time value decays fast ("theta decay is the goal").
4. Example: Nifty ~25,450. Sold 25,550 PE at ₹136–137 (counted as 3 strikes ITM: 25,450 → 25,500 → 25,550). Bought 25,400 PE at ~₹32 as hedge (one place says "2500 put" and another "25,750 put", transcript may be wrong).
5. Qty 520 (8 lots at 65). Capital ~₹6 lakh. Says 1 lot needs "500" (transcript may be wrong, likely a number of thousands).
6. Result: ₹7,500 P&L in ~20 minutes (≈14.4 points × 520).
7. Says the "Lakshman Rekha" (a defining level) will be taught. It is not explained in the transcript.
8. Contradiction: claims "direction doesn't matter" but picks a put credit spread because "market will go up".
9. Claims "option sellers don't get losses" (wrong; mark as a false claim). Claims only 1% of option buyers make money.

**B. Rules**

| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4.1 | Expiry-day ITM credit spread, 30-min hold | options | Nifty / Sensex weekly expiry | Intraday, expiry day ~2:00–2:30 PM | Bullish: sell put 3+ strikes ITM, buy a lower put (example 25,550 PE sold @136, 25,400 PE bought @32 with spot ~25,450). Bearish: mirror with calls | number not given | Exit within ~30 min (example: 2:00 entry, exit ~2:20) | Expiry day only; directional view needed (method not given: "Lakshman Rekha" level) | 1-min option premiums for ITM and OTM strikes, spot | partly | ₹7,500 in 20 min on 520 qty | medium |
| 4.2 | Sell 3+ ITM on expiry instead of ATM | options | Nifty / Sensex | Expiry day | Pick strike 3 strikes ITM for the short leg | n/a | n/a | Expiry day | Option chain | yes | Time value decays while intrinsic stays | medium |

**C. Forecasts to track**
- None.

**D. Comment**
Selling deep ITM on expiry is not a theta edge. The ITM short leg is mostly intrinsic value, so this is really a directional delta bet with a small time-value cushion (here ~36 points of extrinsic). The "direction doesn't matter" claim is wrong. The timing window is also inconsistent (2:00 vs 3:15).

---

### Video 5: Nifty Weekly Option Selling Strategy | Theta Decay Advantage | Options Trading Strategies | IBBM Academy | tXmTmViiJLI
Useful: YES

**A. Key points**
1. Nifty 2-hour chart with SMA 9. Three candles per day: 9:15–11:15, 11:15–1:15, 1:15–3:15. Decisions only on candle close, at 11:15, 1:15 or 3:15 (touch does not count).
2. Bear signal: a 2H close below SMA 9 → sell a weekly OTM call with premium ₹80–100.
3. Bull signal: a 2H close above SMA 9 → sell a weekly OTM put with premium ₹80–100.
4. Use the current-week expiry. If no OTM strike at ₹80–100 exists there, use next week's expiry. Always OTM, and the further OTM the better.
5. Hedge: buy the same-expiry option 2–2.5% away from the sold strike (example: sold 23,800 CE @93.5 with spot ~23,500; 2% ≈ 476 points, so bought 24,300 CE).
6. Exit/flip: when an opposite 2H close happens, book the position and open the opposite side.
7. Roll over 1 day before expiry to next week (avoids gap-day gamma blast against you).
8. Don't trade on event days (which events: number not given).
9. Example trades: 28 Mar sold 9 Apr expiry call. 2 Apr 3:15 close above SMA 9 → booked call, sold put "230100" (transcript may be wrong, likely 23,100 PE) @90, hedge 22,600 PE. 3 Apr reverse close → put booked @97.45, loss 12 points; new call trade using 17 Apr expiry (to get further OTM), closed 8 Apr, +45 points net. 11 Apr sold 22,500 PE @94 (17 Apr expiry), hedge 22,000 PE. 16 Apr rolled to 24 Apr expiry.
10. Backtest claims (10 lots, lot 65 = 650 qty): quarterly returns 9%, 21%, 36%, 20%. Monthly average "more than 7%". Margin ~₹70,000 per lot (₹7 lakh for 10). Max drawdown 300 points, added to margin requirement.
11. Volatility (VIX) changes which strike gives ₹80–100. No VIX threshold given.

**B. Rules**

| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 5.1 | 2H SMA9 weekly credit spread (always-in) | options | Nifty weekly options | Positional (2H candles) | On 2H close below SMA 9 (checked 11:15/1:15/3:15): sell OTM weekly call priced ₹80–100, buy same-expiry call 2–2.5% further OTM. On close above SMA 9: same with puts | Opposite 2H close vs SMA 9 (no price stop) | Opposite signal → book and flip; or roll 1 day before expiry to next week's ₹80–100 OTM strike | OTM only; if current week has no ₹80–100 OTM strike, use next week; skip event days | Nifty 2H OHLC (custom 9:15 session), historical weekly option chain premiums, expiry calendar, event calendar | yes | Quarterly 9%/21%/36%/20%; >7%/month avg; max DD 300 pts | high |
| 5.2 | Pre-expiry roll | options | Nifty weekly | 1 day before expiry | Close current week's short + hedge, reopen in next week per 5.1 | n/a | n/a | Signal still in force | Option chain | yes | Avoids gap gamma | high |
| 5.3 | Margin and capital sizing | options | Nifty | per position | ~₹70,000 margin per lot + 300-point drawdown buffer | n/a | n/a | 10 lots standard | Margin calculator | yes | ₹7 lakh margin for 10 lots | medium |

**C. Forecasts to track**
- None.

**D. Comment**
This is the most complete, fully mechanical rule in the packet. Possible weaknesses: whipsaw on 2H SMA 9 in sideways markets (the 2 Apr → 3 Apr flip shows it), and max loss per lot ≈ (strike width − credit) × lot (~₹26k with 500-point width). Weekly expiry moved from Thursday to Tuesday in Sept 2025, so rebuild the 2H candles and the roll day to match.

---

### Video 6: Rakesh Jhunjhunwala, Partner, Rare Enterprises - 24 June 2014 | CNBC-TV18 | uPW2Z6uI4rw
Useful: PARTLY (investing principles and 2014 forecasts that can now be checked)

**A. Key points**
1. Bullish on India because of demographics (contrast with US baby boomers, Russia, Europe, Japan) and consumption needs of 125 crore people. Demand is the global shortage.
2. Savings: India saves ~$600B/year, expected to reach $1 trillion by 2021. US: ~30% of savings go into stocks. India: 17% in 1993, 11% in 2007. If 10% comes in, that is ~$100B/year of local money into equities.
3. Indian market returned 18% CAGR since 1985. Equity returns should be ~1.5x nominal GDP growth and normally not below nominal GDP growth. He expected 15–16% (then tax-free) returns. 18% compounding doubles money in about 4 years (transcript; actually ~4 years at 18% is right by rule of 72).
4. Price matters as much as quality: in 1999 he bought 5% of United Spirits for ~₹6 crore. The company had 55% of the Indian liquor industry at an enterprise value of ~₹200 crore. Titan grew to an ₹11,000 crore company.
5. Stock selection: judge whether the company can scale. Red flags: promoter won't delegate, no systems/processes, limited opportunity, high competitive intensity.
6. Retail: market ~$500B, organized share ~8%. Expects $1 trillion market with organized at 20% (date not given).
7. DMart (Avenue Supermarts) model: ~75 stores, ~₹4,000 crore turnover, growing ~25%/year. Owns most stores (no rent; owns all but ~4–5 of ~75 per transcript, wording unclear). Every product ≥5% cheaper than any retailer within 10 km. Very low overheads. ~5% pre-tax margin.
8. Too many "me-too" retailers. He mentions Zara as a rule-breaker.
9. Seat count "22 seats" is transcript error (the 2014 BJP result was 282). "India will not grow 9–10%… 17–18…" is garbled.

**B. Rules**

| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 6.1 | Market return ≈ 1.5× nominal GDP | macro | India equities (Sensex/Nifty) | Long term | n/a | n/a | n/a | Long-run average | Nominal GDP series, index TRI | yes | 18% CAGR 1985–2014 | medium |
| 6.2 | Domestic flow thesis | macro | India equities | Multi-year | Rising share of household savings into equity = structural bid | n/a | n/a | Savings → equity share rising toward 10% | Household savings data, MF/SIP flows | yes | $100B/yr if 10% of savings | medium |
| 6.3 | Buy dominance at low EV | investing | India stocks | Long term | Buy a market leader when EV is tiny relative to its market share (United Spirits: 55% share at ₹200 cr EV) | n/a | Hold (regretted selling) | Dominant share, low valuation | EV, market share | partly | Large gains | medium |
| 6.4 | Scalability screen | investing | India stocks | Long term | Prefer firms with systems, delegation, large opportunity, low competitive intensity | n/a | n/a | Qualitative | Management/annual reports | no | none | medium |
| 6.5 | Low-cost retailer screen (DMart template) | investing | India retail | Long term | Owns stores (no rent), prices ≥5% below local rivals, low overheads, ~25% growth | n/a | n/a | Organized retail share rising | Store count, owned vs leased, growth, margins | partly | 25% growth, 5% pre-tax margin | high |

**C. Forecasts to track (made 24 June 2014)**
- India annual savings reach ~$1 trillion by 2021. Check against actual data.
- Indian retail market reaches $1 trillion and organized share rises from 8% to 20% (date not given).
- Equity returns ~15–16%/year long term (≈1.5× nominal GDP). Check Nifty TRI CAGR 2014–2026.

**D. Comment**
The useful parts are the flows thesis (largely right, given the 2020s SIP boom) and the DMart pre-IPO description (the template played out). "Tax-free 15–16%" is outdated, since LTCG tax returned in 2018. These are principles, not trading rules.

---

### Video 7: How to use moving averages in Nifty Banknifty? Best Trading Setup | Learning Markets With Manish | ucTHmo3rsm4
Useful: YES

**A. Key points**
1. Intraday: 5-min chart with EMA 20, 50, 100, 200 (exponential). Confirm on 15-min. Positional: hourly and daily.
2. 20 became a standard because of ~20 trading days per month.
3. All EMAs stacked in order = clean trend. A 20 crossing 50 is an early signal. A 50 crossing 100 = trend change. The 200 EMA is the last support.
4. Bias: on 5-min, below EMA 20 → don't be bullish. Above EMA 20 → don't be bearish.
5. Positional short: daily EMA 20 is the stop (example level "2580", transcript may be wrong).
6. Entry at a resistance cluster (day's opening high + 5-min EMA 50 + 15-min EMA 20 at the same level). Wait for a candle close above it. On the first attempt at a level, always wait for the close. Best: wait for a 15-min close above the 15-min EMA 20.
7. Stop = low of the entry (breakout) candle. If the candle is big (40/50/200 points), don't take the full wick (exact alternative: number not given). Example: entry above 450, stop 430 (20 points), target 40–45 points.
8. Trail with a 1–2 candle stop. Move stop to entry (450). Exit if price retraces to 450.
9. First target 490–495 (hourly EMA 200 at 490 + 5-min EMA 100 there). Book out, or trail. Remainder targets 534 (15-min EMA 50) with reduced qty.
10. Exit timing: if an EMA is close to price, wait for candle close before taking the stop (it may bounce off the EMA). If price is "hanging in air" far from any EMA, exit in the running candle (it will go test the EMA). Re-entry possible after the test.
11. Daily golden cross (50 EMA crosses above 200 EMA): stay long until a daily close below the 50 EMA. Example: Nifty went to ~22,000 in that phase.
12. Options: use index-chart levels for stop/exit, not premium levels.

**B. Rules**

| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 7.1 | EMA-cluster breakout long | intraday | Nifty / BankNifty (index, or options keyed to index) | 5-min with 15-min confirm | Buy on candle close above a cluster of ≥2–3 resistances (day open-high, 5m EMA 50, 15m EMA 20); preferably after 15m close above 15m EMA 20 | Low of entry candle (example 20 pts) | T1 = next higher-TF EMA (example hourly EMA 200 / 5m EMA 100, ~40–45 pts); trail 1–2 candle lows; move SL to entry; remainder to 15m EMA 50 | 5m EMA 20 > EMA 50; first touch → wait for close | 5m/15m/60m index OHLC, EMAs | yes | Example 450→490/495 | high |
| 7.2 | EMA 20 bias filter | intraday | Nifty / BankNifty | 5-min | Longs only above 5m EMA 20, shorts only below | n/a | n/a | — | 5m OHLC | yes | none | high |
| 7.3 | Trend-change definition | intraday / swing | Nifty / BankNifty | 5-min, 15-min | EMA 20×50 cross = early; EMA 50×100 cross = trend change; EMA 200 = last support | n/a | n/a | — | EMAs | yes | none | high |
| 7.4 | Stop-execution rule near MAs | intraday | Nifty / BankNifty | 5-min | n/a | If an EMA is near stop: wait for candle close. If no EMA nearby: exit intrabar | n/a | Define "near" (number not given) | OHLC, EMAs | partly | Avoids stop-outs before bounce | medium |
| 7.5 | Golden-cross hold | positional | Nifty | Daily | Long after daily EMA 50 crosses above EMA 200 | Daily close below EMA 50 | Daily close below EMA 50 | — | Daily OHLC | yes | Nifty ran to ~22,000 in example | high |
| 7.6 | Positional short stop | positional | Nifty / BankNifty | Daily | Short trend below daily EMA 20 | Daily EMA 20 (example "2580", transcript may be wrong) | number not given | Price below daily EMA 20 | Daily OHLC | yes | none | medium |

**C. Forecasts to track**
- None.

**D. Comment**
A useful, specific idea: confluence of the day's opening high with EMAs from 2–3 timeframes, plus the "near MA = wait for close, far from MA = exit intrabar" stop rule. Weakness: "cluster" and "near" have no numeric tolerance, so you need to set one (for example within 0.1% of price) before backtesting.

---

### Video 8: 200 EMA Strategy Explained for Beginners | Timeframes, Breakouts & Trade Structure | Devansh Rai | yT9sjaAhJSQ
Useful: PARTLY

**A. Key points**
1. 200 EMA (exponential) is the regime filter. Price above → only long trades on trendline breakouts. Price below → only short trades on trendline breakdowns.
2. Trendline = line connecting 2 candles' highs (for longs) or lows (for shorts). Trade the break with a small stop (size: number not given).
3. Timeframes: 15-min (slower) or 1-min. Use 1-min when 15-min gives no setup for hours (example: 15 hours with no 15-min trade while price moved ~80 points, levels "375 → 3170", transcript may be wrong).
4. A 5 EMA is sometimes used for exits only (reversal clue). A 13 EMA is mentioned but not used.
5. Applied to crypto (Delta Exchange futures) and Indian market.
6. Claims: "200 points" moves, "capital 2x/3x" (vague, no basis). Weak in sideways markets (admitted).

**B. Rules**

| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 8.1 | 200 EMA + 2-point trendline breakout | intraday | Crypto futures, Indian indices | 1-min or 15-min | Above 200 EMA: buy on break of descending trendline drawn through 2 candle highs. Below: sell on break of ascending trendline through 2 lows | "Small" (number not given) | number not given (5 EMA used sometimes for exit) | Only with-regime trades; avoid sideways | 1-min / 15-min OHLC, EMA 200, trendline algorithm (pivot detection) | partly | "200 points", "2x–3x capital" | low |

**C. Forecasts to track**
- None.

**D. Comment**
A standard regime filter plus trendline breaks. Trendlines through just 2 points are subjective, and stop and target are both undefined, so you'd need to define pivots (for example 3-bar swing) to test it. Nothing new beyond the 1-min fallback when 15-min goes quiet.

---

## 1. Top 10 most promising rules

1. **5.1 (2H SMA9 weekly credit spread):** fully mechanical (signal, strike by premium, hedge width, flip, roll) with claimed backtest stats you can check.
2. **2.1 (Expiry gamma-blast after 2:30 PM):** clear time, range (<1%) and straddle-breakout filters. Easy to backtest on 1-min option data.
3. **7.1 (EMA-cluster breakout):** specific multi-timeframe confluence with defined stop (entry candle low) and EMA-based targets.
4. **7.5 (Daily golden cross, exit on close below EMA 50):** simple positional trend rule, easy to test over decades.
5. **2.2 (Skip expiry trade if range ≥1% by 2:30):** a standalone volatility filter that can improve other expiry strategies.
6. **5.2 (Roll 1 day before weekly expiry):** testable risk control. Compare P&L and tail losses vs holding to expiry.
7. **1.1 (Sell inflated puts at 3:15 PM monthly expiry after 2–4 down days):** a distinct mean-reversion/short-covering hypothesis worth a backtest despite the vague stop.
8. **7.2 (5-min EMA 20 bias filter):** cheap filter to add to any intraday system. Easy to measure win-rate impact.
9. **7.4 (Near-MA wait-for-close vs far-from-MA exit intrabar):** an unusual stop-execution rule. Testable once "near" is defined.
10. **6.2 / 6.1 (Domestic savings flows; equity ≈ 1.5× nominal GDP):** 12-year-old forecasts that can now be scored and used as a long-term return assumption.

## 2. CSV

```csv
packet,video_id,title,rule,type,market,timeframe,entry,stop,exit,conditions,data_needed,testable,claim,clarity
Packet_2026-12-03_13,m8PorhAFRog,"Option Selling Se 300-400 Points Kaise Kamaye? | Hedging Strategy 2026","1.1 Expiry-day short-covering put sell (hedged)",options,"Sensex, BankNifty","Overnight 3:15 PM to next morning","At ~3:15 PM monthly expiry day sell option with inflated put premium (sold ~390; strike/expiry number not given), buy far OTM hedge (~Rs10000 for 10 lots)","number not given (structure max loss Rs17000 for 10 lots)","Next day after premium decay (390 to 82); target 100-300 points","Index down 2-4 consecutive days; at prior low/heavy support; max put OI near level; 3-candle reversal near close","Intraday index OHLC, strike-wise OI, option premiums 3:15 PM and next day",partly,"~Rs61k on 10 lots (200 qty), 90% POP, ~10% on Rs5L",medium
Packet_2026-12-03_13,m8PorhAFRog,"Option Selling Se 300-400 Points Kaise Kamaye? | Hedging Strategy 2026","1.2 OI bias: heavy put OI = bullish, heavy call OI = bearish",options,"Nifty, BankNifty, Sensex",Intraday-weekly,"Bullish view where put OI dominant; bearish where call OI dominant",n/a,n/a,"Directional filter for which side to sell","Strike-wise OI",yes,none,medium
Packet_2026-12-03_13,m8PorhAFRog,"Option Selling Se 300-400 Points Kaise Kamaye? | Hedging Strategy 2026","1.3 Sell hedged call at big resistance",options,"Sensex, BankNifty","number not given","Sell call when index reaches big resistance, with hedge","number not given","number not given","Heavy call OI at resistance","OI, price levels",partly,none,low
Packet_2026-12-03_13,m8PorhAFRog,"Option Selling Se 300-400 Points Kaise Kamaye? | Hedging Strategy 2026","1.4 Capital Rs50000-60000 per lot for directional hedge; 1-2 directional trades/week",options,Sensex,"Per trade","Allocate Rs50-60k per lot",n/a,n/a,"1-2 directional trades per week","Margin data",yes,"10% return on capital in one trade",medium
Packet_2026-12-03_13,mATwe9Bt0Nc,"Catch Explosive Moves On Expiry days | Gamma Blast Strategy Revealed","2.1 Expiry gamma-blast option buy after 2:30 PM",options,"Nifty, Sensex","Intraday expiry day after 2:30 PM","After 2:30 PM when ATM straddle chart breaks previous swing high, buy ATM or 1-OTM option in direction of index breakout","number not given","Target 2x-3x entry premium (1:3 R:R)","Expiry day; index day range < 1% up to 2:30 PM","1-min index, 1-min ATM CE+PE premiums, expiry calendar",yes,"Options rise 5-10x; examples 15 to 45 target, 50 to 140",high
Packet_2026-12-03_13,mATwe9Bt0Nc,"Catch Explosive Moves On Expiry days | Gamma Blast Strategy Revealed","2.2 Skip expiry trade if range >=1% by 2:30 PM",options,"Nifty, Sensex","Expiry day","No trade if (high-low)/price >= 1% by 2:30 PM",n/a,n/a,none,"Intraday index range",yes,none,high
Packet_2026-12-03_13,oDsf-e_UmQ8,"(title not given)","3.1 Bull call spread 26400/26600 plus call credit spread 26800/26850",options,Nifty,"Positional ~20 days to monthly expiry","Buy 26400 CE, sell 26600 CE, sell 26800 CE, buy 26850 CE (spot not given)","Max loss Rs624 (transcript may be wrong)","number not given","Entered 7th, expiry 27th","Option chain on entry date, spot",partly,"Max loss Rs624",low
Packet_2026-12-03_13,qlTBc4epIWA,"Mota Bhai's 30-Minute Option Selling Strategy (I Don't Predict the Market)","4.1 Expiry-day ITM credit spread, ~30 min hold",options,"Nifty, Sensex","Intraday expiry day ~2:00-2:30 PM","Bullish: sell put 3+ strikes ITM, buy lower put (25550 PE @136 sold, 25400 PE @32 bought, spot ~25450); bearish mirror with calls","number not given","Exit within ~30 min (2:00 entry, ~2:20 exit)","Expiry day; directional view needed (Lakshman Rekha level, method not given)","1-min option premiums, spot",partly,"Rs7500 in 20 min on 520 qty",medium
Packet_2026-12-03_13,qlTBc4epIWA,"Mota Bhai's 30-Minute Option Selling Strategy (I Don't Predict the Market)","4.2 On expiry sell 3+ strikes ITM instead of ATM",options,"Nifty, Sensex","Expiry day","Short leg 3 strikes ITM",n/a,n/a,"Expiry day","Option chain",yes,"Time value decays while intrinsic stays",medium
Packet_2026-12-03_13,tXmTmViiJLI,"Nifty Weekly Option Selling Strategy | Theta Decay Advantage","5.1 2H SMA9 weekly credit spread (always-in)",options,"Nifty weekly options","Positional, 2H candles (9:15/11:15/1:15/3:15)","2H close below SMA9: sell OTM weekly call priced 80-100, buy same-expiry call 2-2.5% further OTM; close above SMA9: same with puts","Opposite 2H close vs SMA9","Flip on opposite signal; or roll 1 day before expiry to next week","OTM only; next-week expiry if no 80-100 OTM strike in current week; skip event days","Nifty 2H OHLC, historical weekly option premiums, expiry and event calendars",yes,"Quarterly 9/21/36/20%; >7% monthly avg; max DD 300 pts",high
Packet_2026-12-03_13,tXmTmViiJLI,"Nifty Weekly Option Selling Strategy | Theta Decay Advantage","5.2 Roll short weekly 1 day before expiry",options,"Nifty weekly","1 day before expiry","Close current week short+hedge, reopen next week per 5.1",n/a,n/a,"Signal still in force","Option chain",yes,"Avoids gap gamma blast",high
Packet_2026-12-03_13,tXmTmViiJLI,"Nifty Weekly Option Selling Strategy | Theta Decay Advantage","5.3 Margin ~Rs70000/lot plus 300-pt drawdown buffer",options,Nifty,"Per position","Size 10 lots (lot 65 = 650 qty)",n/a,n/a,none,"Margin calculator",yes,"Rs7L margin for 10 lots",medium
Packet_2026-12-03_13,uPW2Z6uI4rw,"Rakesh Jhunjhunwala, Partner, Rare Enterprises - 24 June 2014","6.1 Equity return ~1.5x nominal GDP growth",macro,"India equities","Long term",n/a,n/a,n/a,"Long-run average","Nominal GDP, index TRI",yes,"18% CAGR 1985-2014",medium
Packet_2026-12-03_13,uPW2Z6uI4rw,"Rakesh Jhunjhunwala, Partner, Rare Enterprises - 24 June 2014","6.2 Rising savings-to-equity flows = structural bid",macro,"India equities",Multi-year,"Bullish while share of household savings into equity rises toward 10%",n/a,n/a,"Savings $600B to $1T by 2021","Household savings, MF/SIP flows",yes,"$100B/yr local money if 10% of savings",medium
Packet_2026-12-03_13,uPW2Z6uI4rw,"Rakesh Jhunjhunwala, Partner, Rare Enterprises - 24 June 2014","6.3 Buy market leader at tiny EV vs market share",investing,"India stocks","Long term","Buy dominant-share company at very low EV (United Spirits 55% share at Rs200 cr EV)",n/a,Hold,"Dominant share, low valuation","EV, market share",partly,"Large gains (5% bought for ~Rs6 cr in 1999)",medium
Packet_2026-12-03_13,uPW2Z6uI4rw,"Rakesh Jhunjhunwala, Partner, Rare Enterprises - 24 June 2014","6.4 Scalability screen (systems, delegation, opportunity, competition)",investing,"India stocks","Long term","Prefer firms with systems, delegation, large opportunity, low competitive intensity",n/a,n/a,Qualitative,"Management, annual reports",no,none,medium
Packet_2026-12-03_13,uPW2Z6uI4rw,"Rakesh Jhunjhunwala, Partner, Rare Enterprises - 24 June 2014","6.5 Low-cost retailer screen (DMart template)",investing,"India retail","Long term","Owned stores (no rent), prices >=5% below rivals within 10 km, low overheads, ~25% growth",n/a,n/a,"Organized retail share rising 8% to 20%","Store count, owned vs leased, growth, margins",partly,"25% growth, ~5% pre-tax margin, Rs4000 cr turnover on ~75 stores",high
Packet_2026-12-03_13,ucTHmo3rsm4,"How to use moving averages in Nifty Banknifty? Best Trading Setup","7.1 EMA-cluster breakout long",intraday,"Nifty, BankNifty","5-min with 15-min confirm","Buy on candle close above cluster (day open-high, 5m EMA50, 15m EMA20); preferably after 15m close above 15m EMA20","Low of entry candle (example 20 pts)","T1 next higher-TF EMA (~40-45 pts); trail 1-2 candle lows; SL to entry; remainder to 15m EMA50","5m EMA20 > EMA50; first touch wait for close","5m/15m/60m OHLC, EMAs",yes,"Example 450 to 490/495",high
Packet_2026-12-03_13,ucTHmo3rsm4,"How to use moving averages in Nifty Banknifty? Best Trading Setup","7.2 5-min EMA20 bias filter",intraday,"Nifty, BankNifty",5-min,"Longs only above 5m EMA20, shorts only below",n/a,n/a,none,"5m OHLC",yes,none,high
Packet_2026-12-03_13,ucTHmo3rsm4,"How to use moving averages in Nifty Banknifty? Best Trading Setup","7.3 Trend change: EMA20x50 early, EMA50x100 change, EMA200 last support",intraday,"Nifty, BankNifty","5-min, 15-min","Use crosses as trend-state definitions",n/a,n/a,none,EMAs,yes,none,high
Packet_2026-12-03_13,ucTHmo3rsm4,"How to use moving averages in Nifty Banknifty? Best Trading Setup","7.4 Near-MA wait for close; far-from-MA exit intrabar",intraday,"Nifty, BankNifty",5-min,n/a,"If EMA near stop wait for candle close; if no EMA nearby exit in running candle",n/a,"Define near (number not given)","OHLC, EMAs",partly,"Avoids stop-outs before bounce",medium
Packet_2026-12-03_13,ucTHmo3rsm4,"How to use moving averages in Nifty Banknifty? Best Trading Setup","7.5 Daily golden cross hold",positional,Nifty,Daily,"Long after daily EMA50 crosses above EMA200","Daily close below EMA50","Daily close below EMA50",none,"Daily OHLC",yes,"Nifty to ~22000 in example",high
Packet_2026-12-03_13,ucTHmo3rsm4,"How to use moving averages in Nifty Banknifty? Best Trading Setup","7.6 Positional short with daily EMA20 stop",positional,"Nifty, BankNifty",Daily,"Short while below daily EMA20","Daily EMA20 (example 2580, transcript may be wrong)","number not given","Price below daily EMA20","Daily OHLC",yes,none,medium
Packet_2026-12-03_13,yT9sjaAhJSQ,"200 EMA Strategy Explained for Beginners | Timeframes, Breakouts & Trade Structure","8.1 200 EMA regime + 2-point trendline breakout",intraday,"Crypto futures, Indian indices","1-min or 15-min","Above 200 EMA buy break of trendline through 2 candle highs; below sell break of trendline through 2 lows","Small (number not given)","number not given (5 EMA sometimes for exit)","With-regime only; avoid sideways; use 1-min when 15-min gives no setup","1/15-min OHLC, EMA200, pivot detection",partly,"200 points, 2x-3x capital",low
```

## 3. Self-check
- All 8 videos covered (1–8).
- Numbers with no clear meaning are marked "(transcript may be wrong)". Missing stops/targets are marked "number not given".
- Course/app/testimonial promo removed (Video 1 course 15–20%/month, Video 5 testimonials and other setup names).

ALL VIDEOS DONE: 8
