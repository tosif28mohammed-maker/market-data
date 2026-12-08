# Packet_2026-12-04_09 — Answer

General notes for the whole packet:
- Several videos quote old Nifty lot sizes (50 or 25). Lot sizes and the weekly/monthly expiry weekday have changed since these videos were made. Re-check the current NSE lot size and expiry day before you turn any rupee figure into a backtest.
- Video 12 is the same IBBM setup as Video 1. It is covered in full under Video 1, and Video 12 only lists what it adds.

---

### Video 1: Mastering Futures Trading Strategy | Powerful Futures Trading Setup | Complete Rules Explained | IBBM Academy | UP0d4RZNL3s
Useful: YES

A. Key points
1. Instrument: Nifty futures. The speaker suggests a synthetic future (long ATM call + short ATM put) to cut brokerage. No cost numbers are given.
2. Chart: 1-hour candles.
3. Indicators: two 8-period EMAs, one on candle HIGHS and one on candle LOWS. He picked 8 because it is a Fibonacci number.
4. Long signal: a 1h candle CLOSES above EMA8(high). Example: close 24475 vs EMA 24471.
5. Short signal: a 1h candle CLOSES below EMA8(low). Example: close 25355 vs EMA 25361.
6. Target = entry ± 0.6%. Stop = entry ∓ 0.4%. Both are fixed, with no trailing. The transcript says "6" and "4", but the worked numbers prove they are percentages: 24475 × 0.6% = 146.85 gives a target of 24621, and 24475 × 0.4% = 97.9 gives a stop of 24377.
7. More examples that all fit 0.6/0.4: short 24489 → SL 24586. Long 24621 → target 24768, SL 24522. Short 24961 → target 24811, SL "2560" (it should be about 25061, so the transcript may be wrong). Short 24797 → target 24648.
8. Gaps: if the market opens past the target or the SL, the trade exits at the open price. Examples: target 24768 filled at 24942 on a gap-up, and SL 24873 hit at an open of 24907.
9. Re-entry after a stop loss when the signal has NOT flipped: wait at least one full 1h candle. Re-enter only when a candle closes again above EMA8(high) for a long or below EMA8(low) for a short. Use fresh 0.6/0.4 levels. He admits he has never actually seen this case.
10. Re-entry after a target is hit: a candle must touch the opposite band without closing beyond it, then pull back. For a long, that means a candle touches EMA8(low) and closes back above it. Then re-enter in the original direction with fresh 0.6/0.4 levels.
11. Futures have delta 1 and no theta, so a trade that waits two days for its target loses nothing to time decay.
12. Claimed results: an average of 826 points per quarter, and 596 points in Q1 FY24-25, trading 2 lots. Other quarters were called "bonanza" or "good" but no numbers were given. He also claims the setup "absorbs 99% of volatility" and that reversals come with "99.99% probability".

B. Rules
| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1.1 | 8-EMA high/low band breakout, long | futures (swing-intraday) | Nifty futures | 1h | Buy when a 1h close is above EMA8(high) | Entry − 0.4% | Entry + 0.6%. If the open gaps past target/SL, exit at the open | Fixed SL/target, no trailing | Nifty fut 1h OHLC | yes | Avg 826 pts/quarter; Q1 FY24-25 = 596 pts (2 lots) | high |
| 1.2 | 8-EMA high/low band breakdown, short | futures | Nifty futures | 1h | Sell when a 1h close is below EMA8(low) | Entry + 0.4% | Entry − 0.6%; gap rule same as 1.1 | Same | Same | yes | Same | high |
| 1.3 | Re-entry after SL (signal not flipped) | futures | Nifty futures | 1h | Wait ≥1 full 1h candle, then re-enter on a fresh close beyond the same band | Fresh 0.4% | Fresh 0.6% | Only if no opposite signal came | Same | yes | "Never happened so far" | medium |
| 1.4 | Re-entry after target (pullback to opposite band) | futures | Nifty futures | 1h | After target, a candle touches the opposite EMA without closing beyond it, then closes back → re-enter in the original direction | Fresh 0.4% | Fresh 0.6% | "Touch" = wick/body reaches the opposite EMA | Same | partly | — | medium |
| 1.5 | Use synthetic futures instead of futures | futures/options | Nifty | — | Long ATM CE + short ATM PE (or the reverse for short) | as 1.1/1.2 | as 1.1/1.2 | — | Option chain, brokerage | partly | "Huge cost difference" (number not given) | low |

C. Forecasts to track: none.

D. Comment: A clean, fully mechanical rule, so it is the easiest rule in this packet to backtest. Weaknesses: the 0.6% target vs 0.4% stop is fixed, but Nifty's 1h volatility changes by regime. The video never says what to do when an opposite signal appears while a trade is still open (flip or hold?), so test both. The 826 pts/quarter figure has no costs or drawdown attached.

---

### Video 2: How I Earn 3–4% Weekly Profit Using This Nifty Futures Strategy! | TradeTonic | Yqr-Mf0CB5E
Useful: YES

A. Key points
1. Deploy on Nifty weekly expiry day, using the next two weekly expiries. Example: on 11 Nov the trades used the 18 Nov and 25 Nov expiries.
2. Strikes come from the SYNTHETIC future of each expiry, not spot. Example: the 25 Nov synthetic was 25650, and the 18 Nov synthetic was 25600, 50 points lower.
3. Long leg (week+2 expiry): buy 1 lot call + 1 lot put at the synthetic-future strike, i.e. an ATM straddle.
4. Short leg (week+1 expiry): sell 2 lots of calls and 2 lots of puts, 100 points above and below the week+1 synthetic. Example: synthetic 25600 → sell 25700 and 25500.
5. Hedge wings: buy a call and a put priced about ₹8–9 each. The expiry is not clearly stated; it is probably week+1. Margin was "₹.5 lakh" (the transcript may be wrong; likely ₹1.5 lakh or ₹2.5 lakh).
6. Adjustment: when the week+1 synthetic future reaches a short strike, exit BOTH short legs and re-sell 2+2 lots at the new synthetic ±100. Examples: synthetic at 25700 → sell 25600/25800. Synthetic at about 25900 → sell 25800 PE / 26000 CE.
7. A 100-point gap-up at 9:16 gave only a small loss (amount not given).
8. Profit target: 2–3% of deployed capital. He also says 3–4%, which is inconsistent. In the replay, adjustments showed about 2% (~₹6000) and then about 3%.
9. Time exit: leave 1 day before the week+1 expiry, i.e. before 17 Nov for the 18 Nov expiry. Exiting on Monday is fine. Never hold through expiry.
10. End-game: exit all shorts and keep only the profitable week+2 long leg (example: the 25650 call). Then sell a call about 500 points ITM so the position becomes "no loss". Claimed: about ₹7500 by expiry if the market stays in range.

B. Rules
| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2.1 | Weekly double-calendar-style setup | options | Nifty weekly | Weekly (deploy on expiry day) | Buy 1 lot ATM CE+PE (week+2) at its synthetic strike; sell 2 lots CE + 2 lots PE (week+1) at synthetic ±100; buy ₹8–9 wings | number not given | 2–3% of capital (also said 3–4%) OR 1 day before week+1 expiry | Strikes from synthetic future, not spot | Intraday option chain for 2 weekly expiries, synthetic future | yes | 3–4% weekly | medium |
| 2.2 | ±100 re-centering adjustment | options | Nifty weekly | Intraday (checked every 30 min in replay) | When the week+1 synthetic touches a short strike → close both shorts, re-sell 2+2 lots at new synthetic ±100 | — | — | Unlimited adjustments implied | Same | yes | — | high |
| 2.3 | Time exit | options | Nifty weekly | — | — | — | Exit everything 1 trading day before week+1 expiry (Monday OK) | If the profit target is not hit earlier | Same | yes | — | high |
| 2.4 | End-game lock-in | options | Nifty weekly | — | Close shorts, keep the profitable week+2 leg, sell a call ~500 pts ITM | — | Hold to week+2 expiry | Range-bound market | Same | partly | ~₹7500 "guaranteed" if range holds | low |

C. Forecasts to track: none.

D. Comment: This is really a long-vega calendar with frequent re-centering. It earns from theta on the near week and loses on IV crush and big gaps. The 3–4% weekly figure comes from one replay week, and adjustment costs/slippage are ignored. The end-game step (selling an ITM call against a long call) is vague, and "no loss" depends on which strikes are actually used.

---

### Video 3: How to Hedge Nifty Futures with Options | Futures hedging Trading strategy + Adjustments | Akshat Mahajan | _BYqH-FiCCw
Useful: YES

A. Key points
1. Don't build the hedge in a futures contract that expires within about 2 days. Example: on 25 Jul with expiry 27 Jul, use the Aug future.
2. Basis risk: spot ~19665 vs Aug future ~19805 gives about 130–140 points of premium. If that premium shrinks to 60–70, the gap is a loss that the option hedge does not cover.
3. Hedge = long future + buy an ITM put (strike ABOVE the futures price).
4. For an index, drop the stock rule of "put premium should be 70–75% intrinsic". Size by max loss instead: max loss per lot = [put premium − (put strike − futures price)] × lot size.
5. Example: long fut 19800 + 20000 PE (10 Aug weekly) at 344 → (344 − 200) = 144 × 50 = ₹7200 max loss ("7000–7500"). With 20200 PE at 488 → (488 − 400) = 88 × 50 = ₹4400.
6. A deeper-ITM put means lower max loss but also lower profit. Pick the strike that fits your risk budget per lot (examples: ₹3000, ₹5000, ₹10000, ₹15000).
7. He first suggests a mid-month weekly put (10th or 17th) instead of the monthly one, then later says "stick to monthly". These two points contradict each other.
8. Income add-on: 3–4 days before each weekly expiry, sell a weekly call. Example: 20000 CE (3 Aug weekly) at ₹47. Margin rose about ₹20k (40k → 61–62k).
9. Loss on that short call only happens in an extreme case. Example: market above about 20050 at weekly expiry → about ₹3/unit loss, and the futures profit offsets it.
10. Roll weekly: sell the next weekly call, said as "₹350 की कल" (probably 350 points OTM; transcript may be wrong). Claim: 30–40 points per week, about 150 points by monthly expiry.

B. Rules
| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 3.1 | Avoid near-expiry futures for hedged positions | futures | Nifty futures | Monthly | Use next-month future if the current one expires in ≤2 days | — | — | — | Expiry calendar | yes | — | high |
| 3.2 | ITM-put hedge sized by max loss | futures+options | Nifty | Positional (≤1 month) | Long future + buy put with strike > future price; choose strike so (premium − (strike − fut)) × lot ≤ risk budget | Built-in max loss | Discretionary / at expiry | Ignore the 70–75% intrinsic rule for index | Fut price, option chain, lot size | yes | 200-ITM → ₹7200; 400-ITM → ₹4400 per lot | high |
| 3.3 | Hedge put expiry choice | options | Nifty | — | Mid-month weekly (10th/17th) vs monthly put | — | — | Speaker contradicts himself | Weekly + monthly option chains | yes (compare both) | Mid-month weekly "more benefit" (number not given) | low |
| 3.4 | Weekly covered call on a hedged future | options | Nifty weekly | Weekly | 3–4 days before each weekly expiry, sell a weekly CE (at put strike or ~350 pts OTM) | number not given | Let expire / book ~₹20–30 of a ₹47 premium; roll to next week | Only while the futures+put hedge is on | Weekly option chain | yes | 30–40 pts/week, ~150 pts per month | medium |
| 3.5 | Basis-decay risk check | futures | Nifty futures | Monthly | Check fut − spot before entry | — | — | Premium 130–140 can fall to 60–70 | Spot & futures daily | yes | — | medium |

C. Forecasts to track: none.

D. Comment: The max-loss formula is the most practical point here. The weekly covered call caps upside, which conflicts with the bullish purpose of the long future. The advice on weekly vs monthly puts contradicts itself, so test both. Lot size 50 is outdated.

---

### Video 4: This Options Strategy Can Give You 6% Every Month | Credit Spread Explained | Lemonn | _L743tDC6m8
Useful: YES

A. Key points
1. Credit spread = sell a near strike and buy a cheaper hedge, so you are a net seller. Example: sell CE at ₹40, buy hedge at ₹22 → net credit about ₹20 (said ₹20; 40 − 22 = 18).
2. Common mistake: selling a strike near spot with a far-away ₹5 hedge just to cut margin (₹1.97 lakh naked → ₹72k hedged).
3. Bad example (bullish, SL 24400): profit ₹4600 vs loss at SL ₹5700 (7.9% of capital). Max loss (VaR) about 41–45% of capital. ROI 6.4% per week. Risk-reward is worse than 1:1.
4. Fix: sell the strike AT your chart stop loss and put the hedge only 100 points away. Example: sell 24400 PE, buy 24300 PE. VaR drops to 11–13%, margin to under ₹50k, ROI to about 3.5%. Loss at SL about ₹1648 vs profit about ₹1700 → about 1:1.
5. Claim: probability of profit about 70%, so 1:1 is acceptable.
6. Bull example 2: spot 23655 at support, SL 23600 (50 pts below). Sell 23600 PE, buy 23500 PE → loss at SL ₹396 vs possible profit ₹1800. Selling 23300 PE / buying 22800 PE instead gave a ₹462 loss at SL (~0.7%).
7. Bear example: sell ATM CE, buy CE 100 points higher. SL 23750 → loss ₹820 vs possible profit about ₹3000.
8. Hedge distance: maximum 100 points on weekly expiries.
9. Margin about ₹44k per lot. Do NOT size by margin (₹5 lakh ≠ 10 lots).
10. Position size: ₹1 lakh of capital per lot. With 5 lots on ₹5 lakh: about 3% gain or about 3% loss per trade (2–3% risk per trade).
11. Weekly SL is normally 50–60 points from the entry level. Even a 200-point SL with 5 lots loses about ₹7400 vs ₹14000 potential.

B. Rules
| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4.1 | Bull put spread with short strike at chart SL | options | Nifty weekly | Weekly | On a bullish signal at support: sell PE at your technical SL level, buy PE 100 pts lower | Spot closes below the chart SL (~50–60 pts below entry) | Expiry / max profit | Hedge width ≤100 pts | Weekly option chain, support levels | yes | POP ~70%; VaR ~11% | high |
| 4.2 | Bear call spread ATM | options | Nifty weekly | Weekly | Bearish view: sell ATM CE, buy CE +100 pts | Spot above chart SL (example: ₹820 loss) | Expiry | Width 100 | Same | yes | ₹820 risk vs ₹3000 reward (example) | medium |
| 4.3 | Hedge width cap | options | Nifty weekly | Weekly | Never hedge >100 pts away; no ₹5 far hedges | — | — | — | Same | yes | Far hedge VaR 41–45% vs tight 11–13% | high |
| 4.4 | Credit-spread position sizing | options | Nifty | — | 1 lot per ₹1 lakh capital (not per ₹44k margin) | Risk ~2–3% of capital per trade | — | — | Account size | yes | ~3% win / ~3% loss per trade | high |

C. Forecasts to track: none.

D. Comment: The useful twist is tying the short strike to the chart stop rather than to premium, which makes the stop and the spread one level. The title says 6% monthly but the content says 6.4% weekly on the bad structure and 3.5% on the good one, so the headline is not what is recommended. The 70% POP is asserted, not shown.

---

### Video 5: Open Interest ka itna gehra analysis Video पहले कभी नहीं देखा होगा! | CA Sumeet Mongia | _hBr6oqXI00
Useful: PARTLY

A. Key points
1. OI = open positions. Count either buyers or sellers, never both (3 lots bought vs 3 sold = OI 3, not 6).
2. Volume ≠ OI: two traders can create huge intraday volume with ₹1 lakh margin and zero OI. Don't compare volume with OI.
3. OI rises only when a NEW buyer meets a NEW seller. It rises when interest rises, not when buyers win.
4. OI unchanged when a new buyer trades with an exiting buyer (volume up, OI flat).
5. Four quadrants: OI↑ price↑ (long buildup), OI↑ price↓ (short buildup → bearish), OI↓ price↓ (long unwinding), OI↓ price↑ (short covering; this quadrant is not explicit in the filtered transcript).
6. Example: OI going from 1 lakh to 1.25 lakh (+25%) together with rising price = fresh interest.

B. Rules
| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 5.1 | Long buildup = bullish | futures | Stock/index futures | Daily (implied) | OI up AND price up → expect up move | number not given | number not given | Example OI +25% | Daily futures OI + price | yes | — | medium |
| 5.2 | Short buildup = bearish | futures | Same | Daily | OI up AND price down → expect down move | number not given | number not given | — | Same | yes | — | medium |
| 5.3 | Long unwinding | futures | Same | Daily | OI down AND price down → longs exiting | — | — | — | Same | partly | — | medium |
| 5.4 | Don't read volume as OI | other | F&O | — | — | — | — | — | Volume, OI | no | — | high |

C. Forecasts to track: none.

D. Comment: This is a standard textbook explanation, well taught but not new. No thresholds, holding period or exit are given, so the quadrants need your own parameters (e.g., OI change >X% over N days) before they can be tested.

---

### Video 6: FUTURES TRADING for BEGINNERS: BASIC to ADVANCE MASTERCLASS | Neeraj joshi | bER6aDyptbw
Useful: NO. It only covers basics (what a future is, leverage, current/mid/far expiry, rollover, F&O differences) and has no testable rule. The lot size quoted (50) is outdated.

---

### Video 7: Why Most Beginners Fail at Future Trading (And How to Fix It) | EP10 | DeepakWadhwa.Official | essy7ZOtpYk
Useful: PARTLY

A. Key points
1. Futures margin is 20–25% of contract value (example ₹1 lakh contract → ~₹20k).
2. Stock futures are physically settled. The broker asks for the FULL contract value about 4 days before expiry (example: Monday before a Thursday expiry), and real contracts can be ₹15–20 lakh.
3. To avoid this, exit or roll by the Monday before expiry (example: 26–27 Dec for a 31 Dec expiry).
4. Expiry stated as the last Thursday of the month, 3:30 pm. This is outdated, so check the current NSE expiry day.
5. Claims: 93% of traders lose; brokerage contributes 10–15% of P&L (₹5 lakh loss includes 10–15% brokerage).

B. Rules
| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 7.1 | Exit/roll stock futures before the physical-settlement window | futures | NSE stock futures | Monthly | — | — | Exit or roll by the Monday before expiry (~4 days prior) | Physically settled contracts | Expiry calendar, broker policy | partly | — | high |
| 7.2 | Cost drag check | other | F&O | — | — | — | — | — | Contract notes | partly | Brokerage = 10–15% of P&L; 93% lose | medium |

C. Forecasts to track: none.

D. Comment: Only the physical-settlement timing is practical. Everything else is beginner material. The expiry weekday quoted is no longer current.

---

### Video 8: EXCLUSIVE | TRADING STRATEGY | Futures Best Strategy | Option Sailor | f3VPYGNkQAg
Useful: YES

A. Key points
1. Futures delta = 100 vs ATM option delta = 50, so futures P&L is 1:1 with the move.
2. Standard hedge: long Sep Nifty future (~24965) + buy Sep 25000 PE for ₹3380 per lot (≈ ₹135 × lot 25). Max loss ₹8600. Margin falls from ₹70–80k to about ₹25,300 (the screen showed ₹15000, and he says real margin will be ₹25–30k).
3. Problem: the hedge dies on the monthly expiry (26 Sep), and you pay for a new hedge every month.
4. His fix: buy a far-month ATM put instead (Dec 25000 PE at ₹587 → ~₹14,675 per lot). Max loss shown ₹18500, "actual" about ₹13,100 (the transcript says "131000", so it may be wrong).
5. Keep the Dec put and roll a NEW monthly future each month. Margin stays low (~₹20–25k) for 4–5 months.
6. Annual version: in January buy the December put (12 months) once, then buy futures every month. This saves repeated brokerage and taxes.
7. He promises a follow-up video on recovering the hedge cost (not covered).

B. Rules
| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 8.1 | Long-dated put + monthly rolled futures | futures+options | Nifty | Positional (3–12 months) | Buy ATM put of a far monthly expiry (example Dec, bought in Sep); buy current-month future; roll the future each month | Put limits the downside (max loss ~₹13,100 per lot in the example) | Book futures profit when market rises; re-buy next month | Nifty only (long-dated liquid options) | Nifty monthly + far options, futures | yes | Margin ₹70–80k → ~₹25k | medium |
| 8.2 | Annual put hedge | futures+options | Nifty | 12 months | In Jan buy Dec ATM put; buy futures each month | Same | Same | — | Same | yes | Saves repeated brokerage (number not given) | medium |

C. Forecasts to track: none.

D. Comment: Cheaper per month than rolling monthly puts, but it is not "risk free". The put strike stays fixed at 25000 while new futures are bought at higher prices, so later futures are poorly hedged. Theta on the long put is paid every month. Test the cost against rolling a monthly put.

---

### Video 9: Super Advanced Future Hedging- Zero Loss Strategy | Mastering FnO | jERbE9xCj0w
Useful: YES

A. Key points
1. Stock selection: daily chart with clear higher highs AND higher lows (uptrend). Example: Dr Reddy's. Draw a trendline from swing tops to find the target zone.
2. Entry: spot 1389, future 1394 (small premium). Buy the 1420 PE (ITM, ₹50). BUY THE PUT FIRST, then the future, for the margin benefit. Future-only margin ₹15,191; with hedge the total margin is lower (exact figure garbled).
3. Max loss stated: ₹15,563. Check: (50 − 26) × lot ≈ ₹15,000 if lot = 625 (lot size not given).
4. Exit long: after a rise, exit on the first daily red/reversal candle.
5. Defensive trigger: if a daily candle closes red BELOW VWAP, the trade is wrong. Then sell a call (example: Dr Reddy's 1400 CE at ₹33) to earn decay against the put-capped loss.
6. If price keeps falling (e.g., to 1300), keep selling lower-strike calls.
7. Targets from Fibonacci retracement of the last swing: T1 about 1489–1490 (~50% level, near the trendline). T2 1562 (after trendline break). T3 garbled: number not given.

B. Rules
| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 9.1 | Hedged long stock future in an uptrend | futures+options | NSE stock futures | Daily, positional (≤ expiry) | Daily HH/HL uptrend, at/near trendline: buy ITM put (~2% ITM, example 1420 vs fut 1394), then buy future | Max loss = (put prem − (strike − fut)) × lot (example ₹15,563) | First daily red/reversal candle after the up-move; or Fib T1 ~50% level, T2 next swing | Put bought before future | Daily OHLC, option chain, lot size | partly | "Zero loss" (contradicted by ₹15,563 max loss) | medium |
| 9.2 | VWAP-break call selling | options | NSE stock options | Daily | Daily close red below VWAP → sell a near/ATM call (example 1400 CE ₹33) | Long put covers downside | Roll down to lower strikes as price falls; buy back number not given | Only while hedged long future is on | Daily VWAP (anchor not given), option chain | partly | — | low |
| 9.3 | Fibonacci targets | futures | Stocks | Daily | — | — | T1 = 50% retracement level (example 1489–1490), T2 = next level (1562) | Swing top to low selected | Daily OHLC | partly | — | medium |

C. Forecasts to track: none (the Dr Reddy's targets 1489–1490 / 1562 were tied to a past chart, date not given).

D. Comment: The VWAP-triggered call sale is the only new idea. "Daily VWAP" is ambiguous (anchored from where?), so define the anchor before testing. The title's "zero loss" is false by the speaker's own ₹15,563 max loss figure.

---

### Video 10: Story of Rakesh Jhunjhunwala Selling Stocks for Real Estate Investment | Pushkar Raj Thakur | lE0lvArl2yc
Useful: PARTLY (real-estate macro only, no trading rule)

A. Key points
1. Anecdote: a property bought for ₹27 Cr and sold for ₹48 Cr (₹21 Cr gain before tax), vs a stock that rose about 100× between 2004 and 2024 (stock name not given).
2. 5/20/40 rule: house price ≤5× annual income, loan tenure ≤20 years, EMI ≤40% of income.
3. Claimed house price-to-income: India "75 years" of salary (transcript may be wrong; probably 7.5), Mumbai over 14 years.
4. Claimed price growth: India housing +18% (to March 2024; start date not given) vs global +31%.
5. Thesis: limited supply, young population, nuclear families, work-from-home space needs and owners not selling mean prices won't crash and rents will become unaffordable in major cities.
6. Other numbers: stamp duty 5% if bought in the wife's name (male rate number not given); top tax rate over 40% with surcharge and cess. Lots of cash in real-estate deals (claimed "80%", context unclear).

B. Rules
| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 10.1 | 5/20/40 home affordability rule | investing | Indian residential real estate | Long term | Buy only if price ≤5× annual income, loan ≤20 yrs, EMI ≤40% income | — | — | — | Income, price, loan terms | partly | — | high |
| 10.2 | Housing supply-tightness thesis | macro | Indian real estate / housing stocks | Long term | — | — | — | Rising price-to-income + limited supply | Price-to-income series, rent index (e.g., RBI HPI, NHB Residex) | partly | India +18% vs global +31% house prices | low |

C. Forecasts to track
- Rents in major Indian cities will become "unaffordable" (no time frame given).
- House prices will not collapse (no time frame given).
- "90% of Indians won't be able to buy a house" (no time frame given).

D. Comment: These are opinion and macro claims with loose data (the "75 years" figure is almost certainly a transcription error). Not a trading input except perhaps as a thesis for real-estate stocks. No dated forecasts.

---

### Video 11: Iron Condor BEST Adjustment | Low Risk HIGH Profit | NIFTY | BANKNIFTY | Sttrategy Adda | lYdlmprJyNM
Useful: PARTLY

A. Key points
1. Start at 10:30 am to skip the opening volatility.
2. Sell a call and a put about 200–250 points from ATM (example Nifty 19800). Buy wings to cut margin from "₹13000" (the transcript may be wrong; probably ₹1.3 lakh) to about ₹85,000. Wing distance: number not given.
3. Roll rule: when a short leg's premium falls to half or less of its entry premium, book it and re-sell a strike whose premium is about the original entry premium. Example: the leg sold at 30 fell to 13 → book and sell a new ~30-premium strike. Don't go too close to ATM.
4. Losing leg: when a short goes ITM/up (example ₹32 → ₹42), book it and shift the strike further out. Shift the other side too when near expiry.
5. Overnight (day before expiry): buy one call and one put as gap protection, and book everything at 9:15–9:30 the next morning.
6. Profit handling: booked at about 1–1.1%. Once at 2% profit, start trailing and book 70–80% of it.

B. Rules
| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 11.1 | 10:30 iron condor | options | Nifty/BankNifty weekly | Intraday/short swing | At 10:30 sell CE & PE ~200–250 pts from ATM; buy wings (distance number not given) | number not given | Trail after 2% profit, book 70–80% | — | Intraday option chain | yes | "Low risk high profit" | medium |
| 11.2 | Half-premium roll | options | Same | Intraday | When a short leg's premium ≤50% of entry → book and re-sell a strike with ≈ original premium | — | — | Not too close to ATM | Same | yes | — | high |
| 11.3 | Overnight gap protection before expiry | options | Same | Overnight | Day before expiry, buy 1 CE + 1 PE protection | — | Book all at 9:15–9:30 next morning | — | Same | yes | — | medium |

C. Forecasts to track: none.

D. Comment: The half-premium roll is a crisp, testable adjustment. The rest of the transcript is garbled, the wing distance is missing, and the claims have no stats.

---

### Video 12: The Power of Futures Trading | Futures Trading Mastery | Strategy, Risk and Discipline | IBBM Academy | m_xMC9L-Z0Y
Useful: PARTLY (DUPLICATE of Video 1 / UP0d4RZNL3s)

A. Key points (only what is new compared with Video 1)
1. Same 1h, 8-EMA high/low band, 0.6% target / 0.4% SL setup, with the same claims (826 pts/quarter average, Q1 FY24-25 596 pts, 2 lots).
2. A gap-up that creates a NEW long signal is still taken.
3. Q2 FY24-25 is called a "bonanza", and Q3 and Q4 "good" (numbers not given).
4. A monthly free webinar is mentioned (promo, skipped).

B. Rules
| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 12.1 | Same as 1.1/1.2 + take gap-open signals | futures | Nifty futures | 1h | New signal on a gap open is valid | 0.4% | 0.6% | Duplicate of Video 1 | Nifty fut 1h | yes | Same as Video 1 | high |

C. Forecasts to track: none.

D. Comment: A duplicate. Don't count it as independent confirmation of the setup.

---

### Video 13: PERFECT Entry, Stoploss and Target MASTERCLASS in Options Trading | Neeraj joshi | pG_kH1TbT6w
Useful: PARTLY

A. Key points
1. Never enter on the breakout candle itself. Wait for it to CLOSE above resistance (wait the full 1 min or 5 min for that candle).
2. Enter on the next candle with a LIMIT order just above the breakout candle's high (example high 100 → buy 100.05, or 101 for extra safety).
3. SL slightly below the breakout candle's low, not exactly at it (example low 90 → SL 89 or 88; for large positions 89.50–89.60).
4. Target at least 2× SL, ideally 3×. Skip the trade if 2× isn't available.
5. Short mirror: wait for a close below support. Enter next candle below the breakdown candle's low (example low 90 → 89.50). SL just above the breakdown candle's high (example 100 → 100.50).
6. Example system: 50-period MA. Buy on the next candle after a close above the 50 MA, with SL below the breakout candle's low, and exit when price breaks below the 50 MA. Mirror the rules for shorts and put buying.

B. Rules
| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 13.1 | Next-candle breakout confirmation | intraday | Stocks/options (any) | 1m/5m examples | After a candle closes above resistance, limit-buy slightly above its high on the next candle | Slightly below the breakout candle's low | ≥2× risk (prefer 3×) | Skip if 2× is not possible | Intraday OHLC, S/R levels | yes | Fewer false breakouts (number not given) | high |
| 13.2 | Next-candle breakdown short | intraday | Same | 1m/5m | After a candle closes below support, sell slightly below its low on the next candle | Slightly above the breakdown candle's high | ≥2× risk | — | Same | yes | — | high |
| 13.3 | 50-MA cross with candle-close confirmation | intraday/swing | Stocks/options | Chart TF not fixed | Close above 50-period MA → buy next candle | Just below the breakout candle's low | Exit when price breaks below the 50 MA | Mirror for shorts | OHLC | yes | — | medium |

C. Forecasts to track: none.

D. Comment: The next-candle confirmation with a limit-order buffer is easy to A/B test against same-candle entry. The 1:2 minimum is generic, but the "skip trade if 2× unavailable" filter can be tested. The 50-MA system is only an illustration.

---

## 1. Top 10 most promising rules

1. **1.1/1.2 IBBM 8-EMA high/low band, 1h, 0.6% target / 0.4% SL (Video 1)**: fully mechanical, with a claimed track record (826 pts/quarter) that can be checked directly.
2. **4.1 Bull put spread with short strike at chart SL, 100-pt hedge (Video 4)**: it links technical stops to option structure and is easy to backtest against far-hedge spreads.
3. **2.1/2.2 Weekly calendar with synthetic-future ±100 re-centering (Video 2)**: clear entry, adjustment and time-exit rules. It needs a check of the 3–4% weekly claim on real chain data.
4. **3.2 ITM-put hedge sized by max-loss formula (Video 3)**: exact formula, and it lets you pick the strike by risk budget.
5. **1.4 Pullback-to-opposite-band re-entry (Video 1)**: it could add trades in strong trends, and you can test whether it adds edge on top of the base rule.
6. **11.2 Half-premium roll for short strangles/condors (Video 11)**: a crisp adjustment trigger that suits a systematic test.
7. **13.1 Next-candle breakout confirmation vs same-candle entry (Video 13)**: a simple A/B test that applies to any breakout system you already run.
8. **8.1 Far-month put + monthly rolled futures (Video 8)**: a cost comparison vs rolling monthly puts, testable with historical option prices.
9. **3.4 Weekly covered call on a hedged long future (Video 3)**: tests whether 30–40 pts/week of income beats the upside you give up.
10. **9.2 VWAP-break call selling on a hedged stock future (Video 9)**: an unusual defensive overlay. You need to define the VWAP anchor first.

## 2. CSV

```csv
packet,video_id,title,rule,type,market,timeframe,entry,stop,exit,conditions,data_needed,testable,claim,clarity
Packet_2026-12-04_09,UP0d4RZNL3s,"Mastering Futures Trading Strategy | Powerful Futures Trading Setup | Complete Rules Explained","8-EMA high/low band breakout long",futures,Nifty futures,1h,"Buy when 1h close > EMA8 of highs","Entry - 0.4%","Entry + 0.6%; if open gaps past target/SL exit at open","Fixed SL/target, no trailing","Nifty futures 1h OHLC",yes,"Avg 826 pts/quarter; Q1 FY24-25 596 pts with 2 lots",high
Packet_2026-12-04_09,UP0d4RZNL3s,"Mastering Futures Trading Strategy | Powerful Futures Trading Setup | Complete Rules Explained","8-EMA high/low band breakdown short",futures,Nifty futures,1h,"Sell when 1h close < EMA8 of lows","Entry + 0.4%","Entry - 0.6%; gap rule as long","Fixed SL/target, no trailing","Nifty futures 1h OHLC",yes,"Avg 826 pts/quarter",high
Packet_2026-12-04_09,UP0d4RZNL3s,"Mastering Futures Trading Strategy | Powerful Futures Trading Setup | Complete Rules Explained","Re-entry after SL without signal flip",futures,Nifty futures,1h,"Wait >=1 full 1h candle then re-enter on fresh close beyond same band","Fresh 0.4%","Fresh 0.6%","Only if no opposite signal","Nifty futures 1h OHLC",yes,"Speaker says case never occurred",medium
Packet_2026-12-04_09,UP0d4RZNL3s,"Mastering Futures Trading Strategy | Powerful Futures Trading Setup | Complete Rules Explained","Re-entry after target on pullback to opposite band",futures,Nifty futures,1h,"After target, candle touches opposite EMA without closing beyond and closes back; re-enter original direction","Fresh 0.4%","Fresh 0.6%","Touch definition (wick vs body) to be fixed","Nifty futures 1h OHLC",partly,,medium
Packet_2026-12-04_09,UP0d4RZNL3s,"Mastering Futures Trading Strategy | Powerful Futures Trading Setup | Complete Rules Explained","Trade via synthetic futures to cut cost",futures,Nifty options,1h,"Long ATM CE + short ATM PE (reverse for short)","As base rule","As base rule",,"Option chain, brokerage schedule",partly,"Huge cost saving (number not given)",low
Packet_2026-12-04_09,Yqr-Mf0CB5E,"How I Earn 3–4% Weekly Profit Using This Nifty Futures Strategy!","Weekly double-calendar on synthetic future strikes",options,Nifty weekly options,Weekly,"On expiry day: buy 1 lot ATM CE+PE of week+2 at its synthetic strike; sell 2 lots CE + 2 lots PE of week+1 at synthetic +/-100; buy Rs8-9 wings",number not given,"Exit at 2-3% of capital (also said 3-4%) or 1 day before week+1 expiry","Strikes from synthetic future not spot","Intraday option chains for 2 weekly expiries",yes,"3-4% weekly",medium
Packet_2026-12-04_09,Yqr-Mf0CB5E,"How I Earn 3–4% Weekly Profit Using This Nifty Futures Strategy!","+/-100 re-centering adjustment",options,Nifty weekly options,Intraday,"When week+1 synthetic touches a short strike close both shorts and re-sell 2+2 lots at new synthetic +/-100",,,"Unlimited adjustments implied","Intraday option chain",yes,,high
Packet_2026-12-04_09,Yqr-Mf0CB5E,"How I Earn 3–4% Weekly Profit Using This Nifty Futures Strategy!","Time exit 1 day before near expiry",options,Nifty weekly options,Weekly,,,"Exit all 1 trading day before week+1 expiry (Monday OK)","If profit target not hit earlier","Expiry calendar",yes,,high
Packet_2026-12-04_09,Yqr-Mf0CB5E,"How I Earn 3–4% Weekly Profit Using This Nifty Futures Strategy!","End-game lock-in with ITM call sale",options,Nifty weekly options,Weekly,"Close shorts, keep profitable week+2 leg, sell call ~500 pts ITM",,"Hold to week+2 expiry","Range-bound market","Option chain",partly,"~Rs7500 if range holds",low
Packet_2026-12-04_09,_BYqH-FiCCw,"How to Hedge Nifty Futures with Options | Futures hedging Trading strategy + Adjustments","Avoid near-expiry futures for hedges",futures,Nifty futures,Monthly,"Use next-month future if current expires in <=2 days",,,,"Expiry calendar",yes,,high
Packet_2026-12-04_09,_BYqH-FiCCw,"How to Hedge Nifty Futures with Options | Futures hedging Trading strategy + Adjustments","ITM put hedge sized by max-loss formula",futures+options,Nifty,Positional,"Long future + buy put with strike above future; pick strike so (premium - (strike - future)) x lot <= risk budget","Built-in max loss",Discretionary or expiry,"Ignore 70-75% intrinsic rule for index","Futures price, option chain, lot size",yes,"200-ITM put -> Rs7200 max loss; 400-ITM -> Rs4400 (lot 50)",high
Packet_2026-12-04_09,_BYqH-FiCCw,"How to Hedge Nifty Futures with Options | Futures hedging Trading strategy + Adjustments","Hedge put expiry: mid-month weekly vs monthly",options,Nifty,Monthly,"Compare 10th/17th weekly put vs monthly put",,,"Speaker contradicts himself","Weekly and monthly option chains",yes,"Mid-month weekly more benefit (number not given)",low
Packet_2026-12-04_09,_BYqH-FiCCw,"How to Hedge Nifty Futures with Options | Futures hedging Trading strategy + Adjustments","Weekly covered call on hedged long future",options,Nifty weekly options,Weekly,"3-4 days before each weekly expiry sell weekly CE (at put strike or ~350 pts OTM; transcript may be wrong)",number not given,"Let expire or book ~Rs20-30 of Rs47; roll weekly","Only while futures+put hedge is on","Weekly option chain",yes,"30-40 pts/week; ~150 pts per month",medium
Packet_2026-12-04_09,_BYqH-FiCCw,"How to Hedge Nifty Futures with Options | Futures hedging Trading strategy + Adjustments","Basis-decay risk check",futures,Nifty futures,Monthly,"Check future minus spot before entry",,,"Premium 130-140 can fall to 60-70","Spot and futures daily",yes,,medium
Packet_2026-12-04_09,_L743tDC6m8,"This Options Strategy Can Give You 6% Every Month | Credit Spread Explained","Bull put spread with short strike at chart SL",options,Nifty weekly options,Weekly,"Bullish signal at support: sell PE at technical SL level, buy PE 100 pts lower","Spot below chart SL (~50-60 pts)",Expiry or max profit,"Hedge width <=100 pts","Weekly option chain, support levels",yes,"POP ~70%; VaR ~11%; loss at SL ~= profit (1:1)",high
Packet_2026-12-04_09,_L743tDC6m8,"This Options Strategy Can Give You 6% Every Month | Credit Spread Explained","Bear call spread ATM with 100-pt hedge",options,Nifty weekly options,Weekly,"Bearish: sell ATM CE, buy CE +100 pts","Spot above chart SL (example Rs820 loss)",Expiry,"Width 100","Weekly option chain",yes,"Rs820 risk vs Rs3000 reward (example)",medium
Packet_2026-12-04_09,_L743tDC6m8,"This Options Strategy Can Give You 6% Every Month | Credit Spread Explained","Hedge width cap 100 pts",options,Nifty weekly options,Weekly,"Never hedge more than 100 pts away; no Rs5 far hedges",,,,"Weekly option chain",yes,"Far hedge VaR 41-45% vs tight 11-13%",high
Packet_2026-12-04_09,_L743tDC6m8,"This Options Strategy Can Give You 6% Every Month | Credit Spread Explained","Credit spread sizing Rs1 lakh per lot",options,Nifty,Weekly,"1 lot per Rs1 lakh capital, not per Rs44k margin","Risk ~2-3% of capital per trade",,,"Account size",yes,"~3% win / ~3% loss per trade",high
Packet_2026-12-04_09,_hBr6oqXI00,"Open Interest ka itna gehra analysis Video पहले कभी नहीं देखा होगा!","Long buildup = bullish",futures,Stock/index futures,Daily,"OI up and price up -> expect up move",number not given,number not given,"Example OI +25%","Daily futures OI and price",yes,,medium
Packet_2026-12-04_09,_hBr6oqXI00,"Open Interest ka itna gehra analysis Video पहले कभी नहीं देखा होगा!","Short buildup = bearish",futures,Stock/index futures,Daily,"OI up and price down -> expect down move",number not given,number not given,,"Daily futures OI and price",yes,,medium
Packet_2026-12-04_09,_hBr6oqXI00,"Open Interest ka itna gehra analysis Video पहले कभी नहीं देखा होगा!","Long unwinding",futures,Stock/index futures,Daily,"OI down and price down -> longs exiting",,,,"Daily futures OI and price",partly,,medium
Packet_2026-12-04_09,_hBr6oqXI00,"Open Interest ka itna gehra analysis Video पहले कभी नहीं देखा होगा!","Do not read volume as OI",other,F&O,,,,,,"Volume, OI",no,,high
Packet_2026-12-04_09,essy7ZOtpYk,"Why Most Beginners Fail at Future Trading (And How to Fix It) | EP10","Exit or roll stock futures before physical settlement window",futures,NSE stock futures,Monthly,,,"Exit or roll by Monday before expiry (~4 days prior)","Physically settled contracts","Expiry calendar, broker policy",partly,,high
Packet_2026-12-04_09,essy7ZOtpYk,"Why Most Beginners Fail at Future Trading (And How to Fix It) | EP10","Cost drag check",other,F&O,,,,,,"Contract notes",partly,"Brokerage = 10-15% of P&L; 93% of traders lose",medium
Packet_2026-12-04_09,f3VPYGNkQAg,"EXCLUSIVE | TRADING STRATEGY | Futures Best Strategy","Far-month ATM put + monthly rolled futures",futures+options,Nifty,Positional 3-12 months,"Buy ATM put of far monthly expiry (example Dec bought in Sep); buy current-month future; roll future monthly","Put caps downside (~Rs13100 per lot example; transcript may be wrong)","Book futures profit when up; re-buy next month","Nifty only","Nifty monthly and far options, futures",yes,"Margin Rs70-80k -> ~Rs25k",medium
Packet_2026-12-04_09,f3VPYGNkQAg,"EXCLUSIVE | TRADING STRATEGY | Futures Best Strategy","Annual December put hedge",futures+options,Nifty,12 months,"In Jan buy Dec ATM put; buy futures every month","Put caps downside",Same as above,,"Nifty long-dated options",yes,"Saves repeated brokerage (number not given)",medium
Packet_2026-12-04_09,jERbE9xCj0w,"Super Advanced Future Hedging- Zero Loss Strategy","Hedged long stock future in daily uptrend",futures+options,NSE stock futures,Daily positional,"Daily HH/HL uptrend near trendline: buy ITM put (~2% ITM, example 1420 vs fut 1394) first, then buy future","Max loss = (put premium - (strike - future)) x lot (example Rs15563)","First daily red/reversal candle after rise; or Fib T1/T2","Buy put before future","Daily OHLC, option chain, lot size",partly,"Zero loss (contradicted by Rs15563 max loss)",medium
Packet_2026-12-04_09,jERbE9xCj0w,"Super Advanced Future Hedging- Zero Loss Strategy","VWAP-break call selling overlay",options,NSE stock options,Daily,"Daily red close below VWAP -> sell near/ATM call (example 1400 CE at 33); roll to lower strikes as price falls","Long put covers downside",number not given,"Only while hedged long is on; VWAP anchor not given","Daily VWAP, option chain",partly,,low
Packet_2026-12-04_09,jERbE9xCj0w,"Super Advanced Future Hedging- Zero Loss Strategy","Fibonacci retracement targets",futures,NSE stocks,Daily,,,"T1 = 50% retracement (example 1489-1490); T2 next level (1562); T3 number not given","Swing top to low","Daily OHLC",partly,,medium
Packet_2026-12-04_09,lE0lvArl2yc,"Story of Rakesh Jhunjhunwala Selling Stocks for Real Estate Investment","5/20/40 home affordability rule",investing,Indian residential real estate,Long term,"Buy only if price <=5x annual income, loan <=20 yrs, EMI <=40% of income",,,,"Income, price, loan terms",partly,,high
Packet_2026-12-04_09,lE0lvArl2yc,"Story of Rakesh Jhunjhunwala Selling Stocks for Real Estate Investment","Housing supply-tightness thesis",macro,Indian real estate / housing stocks,Long term,,,,"Rising price-to-income and limited supply","Price-to-income series, rent index",partly,"India house prices +18% vs global +31% (to Mar 2024); Mumbai >14 yrs income; India '75 yrs' (transcript may be wrong)",low
Packet_2026-12-04_09,lYdlmprJyNM,"Iron Condor BEST Adjustment | Low Risk HIGH Profit | NIFTY | BANKNIFTY","10:30 iron condor",options,Nifty/BankNifty weekly options,Intraday/short swing,"At 10:30 sell CE and PE ~200-250 pts from ATM; buy wings (distance not given)",number not given,"Trail after 2% profit; book 70-80%",,"Intraday option chain",yes,"Low risk high profit",medium
Packet_2026-12-04_09,lYdlmprJyNM,"Iron Condor BEST Adjustment | Low Risk HIGH Profit | NIFTY | BANKNIFTY","Half-premium roll",options,Nifty/BankNifty weekly options,Intraday,"When a short leg premium <=50% of entry, book and re-sell strike with ~original premium (example 30 -> 13 -> resell ~30)",,,"Do not go too close to ATM","Intraday option chain",yes,,high
Packet_2026-12-04_09,lYdlmprJyNM,"Iron Condor BEST Adjustment | Low Risk HIGH Profit | NIFTY | BANKNIFTY","Overnight gap protection before expiry",options,Nifty/BankNifty weekly options,Overnight,"Day before expiry buy 1 CE + 1 PE as protection",,"Book all at 9:15-9:30 next morning",,"Option chain",yes,,medium
Packet_2026-12-04_09,m_xMC9L-Z0Y,"The Power of Futures Trading | Futures Trading Mastery | Strategy, Risk and Discipline","DUPLICATE of UP0d4RZNL3s 8-EMA band; gap-open signals valid",futures,Nifty futures,1h,"Same as Video 1; new signal on gap open is taken","0.4%","0.6%","Duplicate of UP0d4RZNL3s","Nifty futures 1h OHLC",yes,"Same as Video 1",high
Packet_2026-12-04_09,pG_kH1TbT6w,"PERFECT Entry, Stoploss and Target MASTERCLASS in Options Trading | Trading in Share Market","Next-candle breakout confirmation",intraday,Stocks/options,1m/5m,"After candle closes above resistance, limit-buy slightly above its high on next candle (100 -> 100.05 or 101)","Slightly below breakout candle low (90 -> 89/88; large size 89.50-89.60)",">=2x risk, prefer 3x","Skip trade if 2x not available","Intraday OHLC, S/R levels",yes,"Fewer false breakouts (number not given)",high
Packet_2026-12-04_09,pG_kH1TbT6w,"PERFECT Entry, Stoploss and Target MASTERCLASS in Options Trading | Trading in Share Market","Next-candle breakdown short",intraday,Stocks/options,1m/5m,"After candle closes below support, sell slightly below its low on next candle (90 -> 89.50)","Slightly above breakdown candle high (100 -> 100.50)",">=2x risk",,"Intraday OHLC, S/R levels",yes,,high
Packet_2026-12-04_09,pG_kH1TbT6w,"PERFECT Entry, Stoploss and Target MASTERCLASS in Options Trading | Trading in Share Market","50-MA cross with candle-close confirmation",intraday,Stocks/options,Not fixed,"Close above 50-period MA -> buy next candle","Just below breakout candle low","Exit when price breaks below 50 MA","Mirror for shorts","OHLC",yes,,medium
```

## 3.
ALL VIDEOS DONE: 13
