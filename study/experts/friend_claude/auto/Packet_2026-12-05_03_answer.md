# Packet_2026-12-05_03 — Analysis (7 videos)

---

### Video 1: The SIMPLE Strategy That Made Her a Millionaire | Trading with Groww | t8zJkGt_yUI
Useful: YES

**A. Key points**
1. Intraday option-selling system on Nifty (index implied by strikes 23,000 to 23,300), 5-min chart, VWAP as the only signal line.
2. Ignore the 9:15 candle. From 9:16 onward, wait for the first **complete** 5-min candle that closes fully above or fully below VWAP. "Complete" means the entire candle, wick included, must not touch VWAP.
3. Complete candle below VWAP → sell ATM call. Complete candle above VWAP → sell ATM put. Example strike: "23,000 का 200 का ATM call" (probably 23,200 CE; transcript may be wrong).
4. Hold until a complete 5-min candle forms fully on the opposite side of VWAP, then exit. If none forms, hold till day close.
5. After an exit there is a 3-minute cool-off (no checks, no new strikes). After that, the next complete 5-min candle beyond VWAP gives a new entry, usually on the opposite side (flip).
6. Daily max loss = 1.8% of deployed capital. Her example says this is 18,000 (see the inconsistency in point 8).
7. Rolling: when the sold premium has decayed 60% (sold at ₹100, now at ₹40), exit it and sell the new ATM strike on the same side (example: ATM moved to 23,300, so sell 23,350/23,300 CE; transcript unclear). Repeat at each 60% decay.
8. Sizing: total capital ₹1 Cr, with 20% allocated to this strategy. Note: 1.8% of ₹20L = ₹36,000, not ₹18,000. Either the deployed amount is ₹10L or the number is wrong (transcript may be wrong).
9. First signal in her example came at about 9:55 ("95 minutes" = transcript error for 5-min). Second example: first complete candle at 9:40.

**B. Rules**
| # | Rule | Type | Market | TF | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R1 | VWAP full-candle side → sell ATM option | options/intraday | Nifty weekly options | 5m | After 9:15 candle, first 5m candle whose full range (incl. wick) is below VWAP → short ATM CE; fully above → short ATM PE | Complete 5m candle fully on opposite side of VWAP | Opposite full candle or day close (3:30) | Skip 9:15 candle | Nifty fut/spot 5m OHLCV + VWAP, ATM option 1m prices | yes | none given | high |
| R2 | Re-entry after 3-min cool-off | options/intraday | Nifty options | 5m | After any exit wait 3 min, then next complete 5m candle fully beyond VWAP → short ATM on that side | same as R1 | same as R1 | Only if daily loss cap (R4) not hit | same | yes | none | high |
| R3 | Roll short at 60% decay | options/intraday | Nifty options | intraday | When sold premium falls 60% (e.g., 100→40), buy back and sell new ATM same side | R1 stop | R1 exit | Repeat each time 60% decay reached | option tick/1m data | yes | none | high |
| R4 | Daily max loss 1.8% of deployed capital | options/risk | Nifty options | daily | n/a | Stop trading for day at −1.8% of deployed capital | n/a | Example ₹18,000 (inconsistent with ₹20L deployed; transcript may be wrong) | P&L series | yes | none | medium |
| R5 | Allocate 20% of capital to this trend-selling system | options/sizing | Nifty options | n/a | n/a | n/a | n/a | Option sellers keep lower % allocation due to margin | n/a | partly | none | medium |

**C. Forecasts to track:** none.

**D. Comment:** The "whole candle incl. wick beyond VWAP" filter is a concrete, unusual noise filter, and the system is fully mechanical, so it's easy to backtest. Weakness: short ATM with only a VWAP-reversal exit has no hard per-trade stop, and on gap/whipsaw days the many flips stack losses before the 1.8% cap. The 18,000 vs 1.8% math doesn't reconcile.

---

### Video 2: Gold's Mystery: Central Bank Buying vs. Market Crash | Tradewhiz | uPaWPZBveX8
Useful: PARTLY

**A. Key points**
1. Claim: gold fell almost 7% in October.
2. Claim: on Sept 16 the Fed raised rates for the first time since 2023, to 3.75–4.00%.
3. Claim: US 10Y yield broke above 5% for the first time since 2007 and closed above 5.3% in early October.
4. Logic: when government bonds pay >5%, holding gold has a real opportunity cost, so price adjusts down.
5. Claim: after the Oct 30 low near $3,870, gold was back above $4,100 within about a week (central-bank buying implied as the support; amount not given).

**B. Rules**
| # | Rule | Type | Market | TF | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R1 | 10Y yield >5% = bearish pressure on gold | macro | Gold (XAU/USD, also MCX gold) | monthly | Reduce/avoid gold when US10Y >5% | number not given | number not given | Stronger if 10Y >5.3% | US10Y daily, gold daily, ideally real yields (TIPS) | yes | Oct gold −7% after 10Y broke 5% | medium |
| R2 | Sharp gold dips recover fast under central-bank buying | macro/swing | Gold | weeks | Buy deep dip (threshold not given) | number not given | Example rebound +6% ($3,870→$4,100) in ~1 week | Central bank buying ongoing | Gold daily, WGC central-bank flow data | partly | Rebound in ~1 week | low |

**C. Forecasts to track:** none with a date.

**D. Comment:** The useful bit is the yield-level threshold (5%) as a testable regime filter. Weakness: it uses nominal yields, when the real driver is real yields/USD, and the Fed and yield numbers are unverified claims (check against the actual 2026 data). Only one episode is shown.

---

### Video 3: VWAP + EMA Intraday Strategy in Hindi | Theta Gainers | ukIfXqaQ7hs
Useful: YES

**A. Key points**
1. Market: crypto, BTCUSDT **perpetual** (Bybit). Use the perpetual futures chart, not spot, because volume-based tools need futures volume.
2. Timeframe: entry on 5-min, exit managed on 15-min.
3. Do not trade Saturday/Sunday (low global volume). Example: BTC choppy on the 15th–17th weekend.
4. Indicators: VWAP (resets 5:30 AM IST = 00:00 UTC) + EMA length 25.
5. No-trade zone: while VWAP and EMA25 are bunched together (no gap), skip. Trade only once the gap between them widens (example: separation started with the 6:30 AM IST green candle). Gap size: number not given.
6. Best sessions: crypto morning (after 5:30 AM IST) and NY session (US open, ~7 PM IST).
7. Long setup. Condition 1: close above both EMA25 and VWAP. Condition 2: price must then make an up-move, i.e. a pullback followed by a green candle that builds/breaks a swing. Enter on 5-min. Short is the mirror (close below both, then a close below the swing low).
8. Stop: a close below EMA25 with price-action confirmation, plus a fixed hard stop of 0.5% of price (at BTC 63,000 he says ~300; his "1% = 335" is wrong math since 1% = 630, transcript may be wrong).
9. Exit is NOT indicator-based. After entry, switch to 15-min and hold until the 15-min makes an opposite swing. His example: exit after two consecutive closes breaking the prior closing low.
10. Example entry 63,150. Usually ≤2 trades per day.

**B. Rules**
| # | Rule | Type | Market | TF | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R1 | Skip while VWAP and EMA25 are bunched | intraday filter | BTCUSDT perp | 5m | Only trade after VWAP–EMA25 gap widens | n/a | n/a | Gap threshold number not given | 5m OHLCV perp, VWAP (00:00 UTC reset), EMA25 | partly | none | medium |
| R2 | Close beyond VWAP+EMA25 then swing confirmation | intraday | BTCUSDT perp | 5m | Long: close above both, then pullback + green candle breaking swing; short mirror | Close below EMA25 with price action; hard max 0.5% of price | R3 | Gap open (R1); weekdays only | same | partly | ≤2 trades/day mostly | medium |
| R3 | Exit on opposite 15m swing | intraday exit | BTCUSDT perp | 15m | n/a | n/a | Long: exit after 2 consecutive 15m closes below prior closing low (opposite swing); hold otherwise | No indicator exit | 15m OHLC | yes | none | medium |
| R4 | Hard stop 0.5% of price | intraday risk | BTCUSDT perp | n/a | n/a | 0.5% of entry price (~300 at 63,000) | n/a | Overrides EMA stop | price | yes | none | high |
| R5 | Session/day filter | intraday timing | BTCUSDT perp | n/a | Trade only Mon–Fri; prefer 5:30–~9 AM IST and NY open ~7 PM IST | n/a | n/a | No weekend trades | timestamps | yes | Weekend low volume | high |
| R6 | Use perpetual futures chart for volume tools | other | crypto | n/a | n/a | n/a | n/a | Spot chart has incomplete volume | perp data | no | none | high |

**C. Forecasts to track:** none.

**D. Comment:** The VWAP–EMA25 "bunched = no trade" regime filter plus the 5m-entry/15m-structure-exit split is a sensible combo. Weakness: "swing" and "price action" are discretionary, and gap width isn't quantified. BTC at 63k means this is an old example.

---

### Video 4: Intraday Profit Rs 39,000 | Prajwaltrades01 | wovCsaes-UQ
Useful: PARTLY

**A. Key points**
1. Nifty, 26,000 = resistance zone on 30-min TF; daily TF shows a channel-pattern breakout the previous day.
2. 30-min shows a "mature" uptrend (definition not given).
3. Bias: buy-only for the day, even if the market opens a bit lower. Ignore any downside breakdowns.
4. Entry: a proper 5-min candle breaking out above VWAP → buy call near 26,000 strike.
5. Target: break of 26,000 / a new higher high (exact level not given). Moved to cost-to-cost when in profit.
6. Expiry day: expect fast/volatile moves, don't panic on wicky candles.
7. Stop-loss: number not given.

**B. Rules**
| # | Rule | Type | Market | TF | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R1 | Higher-TF breakout sets one-direction bias | intraday options | Nifty | 1D + 30m | Long-only day after daily channel breakout + 30m uptrend, even on gap-down | number not given | number not given | Ignore breakdowns | daily/30m OHLC | partly | none | low |
| R2 | 5m VWAP breakout → buy ATM call | options/intraday | Nifty weekly options | 5m | 5m candle closes above VWAP → buy ~ATM CE (26,000) | number not given; move to cost once in profit | Target: break of resistance/new HH (number not given) | R1 bias active; extra care on expiry day | 5m Nifty + VWAP, option prices | partly | none | medium |

**C. Forecasts to track:** Nifty to break 26,000 resistance on the day of the video (expiry day; date not given).

**D. Comment:** The idea of buying breakouts at resistance when the daily has already broken out (instead of shorting resistance) is a fair contrarian-to-retail angle. Weakness: it's a single cherry-picked day with no stop and no defined target, basically a P&L showcase.

---

### Video 5: How I Trade the First 15 Minutes | ORB + VWAP Pullback | Breakout with Motilal Oswal | xYJVKmOydOY
Useful: YES

**A. Key points**
1. ORB on Nifty 50: mark the high/low of the first 15-min candle (9:15–9:30). A 5-min version (first 5m candle) is also allowed. Claim: 15-min gives better trends.
2. A candle closing above the range high → buy on the next candle. Closing below the range low → short on the next candle. You can execute on the 5-min chart.
3. Stop: beyond the breakout candle / previous candle. Example: 18-point stop → 36-point target (1:2).
4. Trailing alternative: 20–25 point trailing SL (he also mentions 50–60 points; inconsistent). Example: breakout from 25,389 ran ~139 points.
5. VWAP filter: take longs only if price is above VWAP, shorts only if below.
6. VWAP as trailing stop: exit when a candle closes back across VWAP.
7. Timing claims: the first 15–30 min are volatile. A clear trend usually runs until 12–1 PM, then reverses/changes (DII/FII flows, global open). A trade typically lasts 4–5 candles (20–30 min), so you're out before 10:30.
8. After a reversal, a day-low (or day-high) break can be a re-entry.
9. Options: call on upside break, put on downside. Strike/expiry: number not given.

**B. Rules**
| # | Rule | Type | Market | TF | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R1 | 15m ORB breakout | intraday | Nifty (fut/options) | 15m range, 5m/15m execution | Candle closes beyond 9:15–9:30 high/low → enter next candle in that direction | Opposite end of breakout candle / prior candle (e.g., 18 pts) | Target 2R (e.g., 36 pts) | none | Nifty 5m/15m OHLCV | yes | 15m ORB trends better than 5m | high |
| R2 | VWAP side filter on ORB | intraday filter | Nifty | 5m/15m | Long only if price > VWAP; short only if < VWAP | n/a | n/a | Applies to R1 | + VWAP | yes | improves entries | high |
| R3 | VWAP close as trailing exit | intraday exit | Nifty | 5m | n/a | n/a | Exit when candle closes back across VWAP | Alternative to 2R | same | yes | none | high |
| R4 | Fixed trailing stop 20–25 pts | intraday exit | Nifty | 5m | n/a | Trail 20–25 pts (also 50–60 mentioned) | Hit trailing | After 1:2 reached | same | yes | none | medium |
| R5 | Time rules: done by 10:30; trend until 12–1 PM then reversal | intraday timing | Nifty | intraday | Re-enter on day high/low break after reversal | n/a | Typical hold 20–30 min | none | intraday data | yes | Trend reverses around 12–1 PM (DII/FII) | medium |

**C. Forecasts to track:** none.

**D. Comment:** It's a standard ORB, but the VWAP-side filter and the "out by 10:30 / reversal after 12–1 PM" claims give concrete test hooks. Weakness: the stop rule is loose (candle vs previous candle), trailing numbers conflict (20–25 vs 50–60), and the midday reversal claim is anecdotal.

---

### Video 6: ETF Ki Dukan 4.0 | ETF Trading Strategy | Harsharan | ys3dSmmd_w4
Useful: YES

**A. Key points**
1. Universe: a curated list of unique, high-liquidity Indian ETFs (sectoral, smart beta, etc.; no duplicates). List not given.
2. Frequency: only 1–2 fixed days per week (v3 was daily), to avoid burning capital in 3–4 months of a bull phase.
3. Execution time: around 3:00 PM (near the closing price).
4. Ranking change vs v3: instead of distance from 20 DMA, use the % fall from the 52-week high. Filter ETFs ≥1% below their 52-week high and sort by largest fall first.
5. Buy the top-ranked ETF not already held. Quantity: number not given (cut off).
6. If all ranked ETFs are already held: buy the held ETF that's down ≥5% from its last purchase price (pick the biggest faller), then update the "previous purchase price".
7. If no held ETF is down ≥5% from its last buy → do nothing.
8. Target: sell at +5% above average buy price. No stop-loss mentioned.

**B. Rules**
| # | Rule | Type | Market | TF | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R1 | Buy most-fallen ETF from 52W high | swing/positional | Indian ETFs (NSE) | daily, 1–2x/week at ~3 PM | Rank ETFs ≥1% below 52W high by % fall; buy top one not held | none | R3 | Liquid, unique ETF universe; fixed weekdays | ETF daily closes, 52W high, holdings | yes | Better than 20 DMA ranking (v3) | high |
| R2 | Average down at −5% from last buy | swing/positional | Indian ETFs | daily | If all ranked ETFs held: buy held ETF down ≥5% from last purchase (largest fall); update last price; else no trade | none | R3 | Only when R1 gives no new ETF | holdings ledger | yes | none | high |
| R3 | Exit at +5% over average price | swing/positional | Indian ETFs | daily | n/a | none | Sell at avg buy price × 1.05 | none | same | yes | none | high |

**C. Forecasts to track:** none.

**D. Comment:** The rules are fully mechanical, and swapping 20 DMA for distance from the 52-week high is a real change worth A/B testing against v3. Weakness: the "≥1% below 52W high" filter catches almost every ETF, so ranking does all the work. There's no stop and no capital cap per ETF, so in a long bear phase sectoral ETFs can trap capital (averaging every −5%).

---

### Video 7: PCR + VWAP Option Buying Strategy | Pushkar Raj Thakur | zs3hTZP-h1E
Useful: PARTLY

**A. Key points**
1. Rule 1 (direction): check PCR at or after 11:00 AM. PCR >1 = bullish → only calls. He also says PCR >1.35 for calls (inconsistent threshold). Bearish ("negative") PCR → puts; the exact put threshold is not given (presumably <1). Example: BankNifty PCR 2.6.
2. Rule 2 (entry): don't chase. For calls, buy when futures price comes near or below VWAP. For puts, buy when price pulls up to VWAP and gets rejected. Claim: entry near VWAP raises win probability.
3. VWAP must be plotted on the **futures** chart (spot has no volume).
4. Example: 11:15, BankNifty futures ~45,300 near VWAP, closed ~45,900 (+600 pts), and the call roughly 3x.
5. Example 8 Feb 2024 (RBI policy day), PCR negative: around 1 PM at VWAP, buy Nifty next-week 21800 PE at 140, SL 110, target 190 (hit; high ~220). Also mentions 21800 PE going 39 → ~150 the same day (conflicting numbers; transcript may be wrong).
6. Example: Nifty fell from 22,058 (heard as 20258, transcript may be wrong) to ~21,420 between 9:00 and 11:45, with strong call writing at 21,900/22,000.
7. Pre-trade checklist: PCR, VWAP level, 30-min chart, SL + target set.
8. Poll claims: 79–80% of voters had a "clear view" with PCR; 67% trading with PCR were profitable. These are self-reported polls, weak evidence.

**B. Rules**
| # | Rule | Type | Market | TF | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R1 | 11 AM PCR sets direction | options/intraday | Nifty/BankNifty options | intraday | After 11:00: PCR >1 (or >1.35) → calls only; PCR <1 → puts only | n/a | n/a | Threshold inconsistent (1 vs 1.35) | Intraday OI-based PCR snapshots | yes | 67% with-PCR traders profitable (poll) | medium |
| R2 | Buy options on pullback to futures VWAP | options/intraday | Nifty/BankNifty options | 1m/5m (tick chart shown) | Calls: fut price at/below VWAP; puts: at/above VWAP with rejection | Example premium 140 → SL 110 (~−21%) | Example target 190 (~+36%) | R1 direction | Futures VWAP, option prices | yes | VWAP entry raises win rate | medium |
| R3 | Plot VWAP on futures, not spot | other | Index futures | n/a | n/a | n/a | n/a | Spot index has no volume | futures data | no | none | high |
| R4 | Pre-trade checklist incl. 30m chart | options/intraday | Nifty/BankNifty | 30m | Trade only if PCR, VWAP and 30m chart align | Preset SL | Preset target | 30m criteria not given | 30m OHLC | partly | none | low |

**C. Forecasts to track:** none (examples are historical, e.g., 8 Feb 2024).

**D. Comment:** Combining a mid-session PCR direction filter (fixed 11 AM time) with a VWAP-pullback entry is concrete enough to backtest if you have intraday OI history. Weakness: thresholds shift (1 vs 1.35), PCR can be read contrarian, and the "evidence" is viewer polls plus a product pitch (Autotrender, excluded).

---

## 1. Top 10 most promising rules
1. **V1-R1 VWAP full-candle ATM selling (Nifty, 5m):** fully mechanical, unusual wick-free confirmation, easy to backtest with option data.
2. **V5-R1 + R2 15m ORB with VWAP side filter:** simple, objective, and the VWAP filter should cut false breakouts, which is directly testable.
3. **V6-R1 52W-high distance ETF rotation:** mechanical low-frequency investing rule that can be compared against the 20 DMA version.
4. **V1-R3 Roll at 60% decay:** a specific number for re-centering short gamma that can be tested in isolation.
5. **V3-R1 VWAP–EMA25 bunching = no trade:** a generic regime filter that could also be ported to Nifty/BankNifty.
6. **V7-R1 + R2 11 AM PCR direction + VWAP pullback entry:** a fixed time plus objective PCR threshold, if intraday OI history is available.
7. **V3-R3 Exit on opposite 15m swing (2 closes below prior closing low):** a structure exit decoupled from entry TF, worth testing vs fixed R:R.
8. **V5-R5 Midday reversal (12–1 PM) / out by 10:30:** a time-of-day claim that's simple to verify on Nifty intraday history.
9. **V2-R1 US10Y >5% as a gold headwind:** a clear macro regime threshold to test on gold returns.
10. **V6-R2/R3 −5% averaging, +5% exit:** clean exit/scale rules, though it needs drawdown/capital-lock testing.

## 2. CSV

```csv
packet,video_id,title,rule,type,market,timeframe,entry,stop,exit,conditions,data_needed,testable,claim,clarity
Packet_2026-12-05_03,t8zJkGt_yUI,The SIMPLE Strategy That Made Her a Millionaire,VWAP full-candle side then sell ATM option,options,Nifty weekly options,5m,"Ignore 9:15 candle; first 5m candle fully below VWAP (incl wick) -> short ATM CE; fully above -> short ATM PE",Complete 5m candle fully on opposite side of VWAP,Opposite full candle or day close,Skip 9:15 candle,"Nifty 5m OHLCV + VWAP, ATM option prices",yes,none,high
Packet_2026-12-05_03,t8zJkGt_yUI,The SIMPLE Strategy That Made Her a Millionaire,Re-entry after 3-min cool-off,options,Nifty weekly options,5m,"After exit wait 3 min, then next 5m candle fully beyond VWAP -> short ATM on that side",Same as VWAP reversal rule,Opposite full candle or day close,Daily loss cap 1.8% not hit,"Nifty 5m OHLCV + VWAP, option prices",yes,none,high
Packet_2026-12-05_03,t8zJkGt_yUI,The SIMPLE Strategy That Made Her a Millionaire,Roll short at 60% premium decay,options,Nifty weekly options,intraday,"When sold premium decays 60% (100->40), buy back and sell new ATM same side",VWAP reversal rule,VWAP reversal or day close,Repeat at every 60% decay,Option 1m/tick prices,yes,none,high
Packet_2026-12-05_03,t8zJkGt_yUI,The SIMPLE Strategy That Made Her a Millionaire,Daily max loss 1.8% of deployed capital,options,Nifty weekly options,daily,n/a,Stop for day at -1.8% of deployed capital,n/a,"Example 18,000 inconsistent with 20L deployed (transcript may be wrong)",Daily P&L,yes,none,medium
Packet_2026-12-05_03,t8zJkGt_yUI,The SIMPLE Strategy That Made Her a Millionaire,Allocate 20% of capital to trend-selling system,options,Nifty weekly options,n/a,n/a,n/a,n/a,Lower allocation due to selling margin,n/a,partly,none,medium
Packet_2026-12-05_03,uPaWPZBveX8,Gold's Mystery: Central Bank Buying vs. Market Crash,US 10Y yield above 5% is bearish for gold,macro,Gold,monthly,Reduce gold exposure when US10Y >5%,number not given,number not given,Stronger above 5.3%,"US10Y daily, gold daily, real yields",yes,Gold fell ~7% in October after 10Y broke 5%,medium
Packet_2026-12-05_03,uPaWPZBveX8,Gold's Mystery: Central Bank Buying vs. Market Crash,Sharp gold dips recover fast under central bank buying,macro,Gold,weeks,Buy deep dip (threshold not given),number not given,number not given,Central bank buying ongoing,"Gold daily, central bank flow data",partly,"Oct 30 low ~3,870 back above 4,100 within ~1 week",low
Packet_2026-12-05_03,ukIfXqaQ7hs,VWAP + EMA Intraday Strategy in Hindi,Skip while VWAP and EMA25 are bunched,intraday,BTCUSDT perpetual,5m,Trade only after VWAP-EMA25 gap widens,n/a,n/a,Gap size number not given,"5m perp OHLCV, VWAP 00:00 UTC reset, EMA25",partly,none,medium
Packet_2026-12-05_03,ukIfXqaQ7hs,VWAP + EMA Intraday Strategy in Hindi,Close beyond VWAP and EMA25 then swing confirmation,intraday,BTCUSDT perpetual,5m,"Long: close above both, then pullback + green candle breaking swing; short mirror","Close below EMA25 with price action; hard max 0.5% of price",Opposite 15m swing,"Gap open, weekdays only","5m perp OHLCV, VWAP, EMA25",partly,Usually max 2 trades per day,medium
Packet_2026-12-05_03,ukIfXqaQ7hs,VWAP + EMA Intraday Strategy in Hindi,Exit on opposite 15m swing,intraday,BTCUSDT perpetual,15m,n/a,n/a,"Long: exit after 2 consecutive 15m closes below prior closing low",Exit not indicator based,15m OHLC,yes,none,medium
Packet_2026-12-05_03,ukIfXqaQ7hs,VWAP + EMA Intraday Strategy in Hindi,Hard stop 0.5% of price,intraday,BTCUSDT perpetual,n/a,n/a,"0.5% of entry (~300 at 63,000)",n/a,Overrides EMA stop,Price,yes,none,high
Packet_2026-12-05_03,ukIfXqaQ7hs,VWAP + EMA Intraday Strategy in Hindi,Weekday and session filter,intraday,BTCUSDT perpetual,n/a,"Trade Mon-Fri only; prefer 5:30-9 AM IST and NY open ~7 PM IST",n/a,n/a,No weekend trades,Timestamps,yes,Weekend volume low,high
Packet_2026-12-05_03,ukIfXqaQ7hs,VWAP + EMA Intraday Strategy in Hindi,Use perpetual futures chart for volume tools,other,Crypto,n/a,n/a,n/a,n/a,Spot volume incomplete,Perp data,no,none,high
Packet_2026-12-05_03,wovCsaes-UQ,Intraday Profit Rs 39000,Higher-TF breakout sets buy-only bias,intraday,Nifty,1D + 30m,"Long-only after daily channel breakout + 30m mature uptrend, even on gap-down",number not given,number not given,Ignore breakdowns,Daily and 30m OHLC,partly,none,low
Packet_2026-12-05_03,wovCsaes-UQ,Intraday Profit Rs 39000,5m VWAP breakout then buy ATM call,options,Nifty weekly options,5m,"5m candle closes above VWAP -> buy ~ATM CE (26,000)","number not given; move to cost in profit","Break of 26,000 / new higher high",Bias rule active; caution on expiry day,"5m Nifty + VWAP, option prices",partly,none,medium
Packet_2026-12-05_03,xYJVKmOydOY,How I Trade the First 15 Minutes,15m opening range breakout,intraday,Nifty,15m range / 5m exec,"Candle closes beyond 9:15-9:30 high/low -> enter next candle",Opposite end of breakout or prior candle (e.g. 18 pts),2R target (e.g. 36 pts),none,Nifty 5m/15m OHLCV,yes,15m ORB trends better than 5m,high
Packet_2026-12-05_03,xYJVKmOydOY,How I Trade the First 15 Minutes,VWAP side filter on ORB,intraday,Nifty,5m/15m,"Long only if price > VWAP; short only if < VWAP",n/a,n/a,Applies to ORB,Nifty OHLCV + VWAP,yes,Improves entries,high
Packet_2026-12-05_03,xYJVKmOydOY,How I Trade the First 15 Minutes,VWAP close as trailing exit,intraday,Nifty,5m,n/a,n/a,Exit when candle closes back across VWAP,Alternative to 2R,Nifty OHLCV + VWAP,yes,none,high
Packet_2026-12-05_03,xYJVKmOydOY,How I Trade the First 15 Minutes,Fixed trailing stop 20-25 pts,intraday,Nifty,5m,n/a,"Trail 20-25 pts (also 50-60 mentioned)",Trailing stop hit,After 1:2 reached,Nifty OHLC,yes,none,medium
Packet_2026-12-05_03,xYJVKmOydOY,How I Trade the First 15 Minutes,Time rules: out by 10:30; reversal after 12-1 PM,intraday,Nifty,intraday,Re-enter on day high/low break after reversal,n/a,Typical hold 20-30 min,none,Nifty intraday data,yes,Trend reverses around 12-1 PM due to DII/FII,medium
Packet_2026-12-05_03,ys3dSmmd_w4,ETF Ki Dukan 4.0,Buy most-fallen ETF from 52W high,positional,Indian ETFs,"daily, 1-2x/week ~3 PM","Rank ETFs >=1% below 52W high by % fall; buy top one not held",none,Sell at +5% over avg price,"Liquid unique ETF universe, fixed weekdays","ETF daily closes, 52W high, holdings",yes,Better than 20 DMA ranking (v3),high
Packet_2026-12-05_03,ys3dSmmd_w4,ETF Ki Dukan 4.0,Average down at -5% from last purchase,positional,Indian ETFs,daily,"If all ranked ETFs held: buy held ETF down >=5% from last buy (largest fall); update last price; else no trade",none,Sell at +5% over avg price,Only when no new ETF to buy,Holdings ledger,yes,none,high
Packet_2026-12-05_03,ys3dSmmd_w4,ETF Ki Dukan 4.0,Exit at +5% over average buy price,positional,Indian ETFs,daily,n/a,none,Sell at avg price x 1.05,none,Holdings ledger,yes,none,high
Packet_2026-12-05_03,zs3hTZP-h1E,PCR + Vwap Option Buying Strategy,11 AM PCR sets direction,options,Nifty/BankNifty options,intraday,"After 11:00: PCR >1 (or >1.35) -> calls only; PCR <1 -> puts only",n/a,n/a,Threshold inconsistent (1 vs 1.35),Intraday OI-based PCR,yes,67% trading with PCR profitable (viewer poll),medium
Packet_2026-12-05_03,zs3hTZP-h1E,PCR + Vwap Option Buying Strategy,Buy options on pullback to futures VWAP,options,Nifty/BankNifty options,1m/5m,"Calls: fut at/below VWAP; puts: at/above VWAP with rejection",Example premium 140 -> SL 110,Example target 190,PCR direction rule,"Futures VWAP, option prices",yes,Entry near VWAP raises win rate,medium
Packet_2026-12-05_03,zs3hTZP-h1E,PCR + Vwap Option Buying Strategy,Plot VWAP on futures not spot,other,Index futures,n/a,n/a,n/a,n/a,Spot index has no volume,Futures data,no,none,high
Packet_2026-12-05_03,zs3hTZP-h1E,PCR + Vwap Option Buying Strategy,Pre-trade checklist incl. 30m chart,options,Nifty/BankNifty,30m,"Trade only if PCR, VWAP and 30m chart align",Preset SL,Preset target,30m criteria not given,30m OHLC,partly,none,low
```

ALL VIDEOS DONE: 7
