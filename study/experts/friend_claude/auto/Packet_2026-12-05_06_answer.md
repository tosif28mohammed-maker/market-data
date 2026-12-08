# Packet_2026-12-05_06 — Analysis (6 videos)

---

### Video 1: Swing Trading with RSI, Price Action & Moving Averages | Bharat Jhunjhunwala | qjZAUVi-o5o
Useful: YES

**A. Key points**
1. Short-term swing setup, hold max 2–4 days (speaker says "3–4 days max").
2. Plot a 5-period SMA on price. Judge trend structure (higher top/higher bottom or lower top/lower bottom) on the SMA line, not on raw price, to remove noise.
3. Momentum filter: RSI 14 (default).
4. Long: price makes a first down leg with RSI below 30; then a second leg (higher bottom on the 5-SMA) with RSI back above 30. Price and RSI must "move together".
5. Short: first top with RSI above 70; second, lower top with RSI below 70; 5-SMA shows lower top + lower bottom.
6. Entry on breakout (long) / breakdown (short) of the price-action swing, with full confirmation.
7. Stop: below the price swing low that matches the 5-SMA higher bottom (long); above the price swing high (short).
8. Exit: first partial at 1:1 risk-reward; rest trailed with Supertrend "103" (heard as "103 default value"; almost surely Supertrend 10,3 default, transcript may be wrong). Size of the partial exit: number not given.
9. Timeframes shown: 1-hour chart (long example), 4-hour chart (short example). Also says "5 minute moving average" once (transcript may be wrong; context says 5-period).
10. Trade skipped when the RSI condition is not met, even if price breaks down.

**B. Rules**
| Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|
| V1-R1 Long: 5-SMA higher-bottom + RSI 30 reclaim breakout | swing | Indian stocks (not named) | 1H (also 4H) | Buy on break above the price swing high after the 5-SMA prints a higher bottom | Below price swing low at the 5-SMA higher bottom | Partial at 1:1 (% not given); rest trailed with Supertrend (10,3) | Leg 1 down: RSI14 < 30; leg 2 (higher bottom): RSI14 > 30; HH/HL read on 5-SMA | OHLC 1H/4H, SMA5, RSI14, Supertrend | yes | Example: entry ~1470, exit ~1560, 3:1 RR; max SL 2.85% in one example | medium |
| V1-R2 Short: 5-SMA lower-top + RSI 70 loss breakdown | swing | Indian stocks (not named) | 4H (also 1H) | Sell on break below the price swing low after the 5-SMA prints a lower top/lower bottom | Above price swing high | Partial at 1:1; rest trailed with Supertrend (10,3) | Top 1: RSI14 > 70; top 2 (lower): RSI14 < 70 | same as R1 | yes | Example: 4:1 RR, 14% move captured | medium |

**C. Forecasts to track**: None.

**D. Comment**
The "read swing structure on a 5-SMA instead of price" idea is a neat, codeable de-noising trick, and the RSI 30/70 two-leg condition is basically a momentum-divergence-lite filter. Weakness: "swing" on a smoothed line needs an exact pivot definition (e.g. N-bar pivot on SMA5) or it's not testable; and a 14% move on 4H contradicts the "hold max 3–4 days" claim.

---

### Video 2: Golden Goose Strategy | Options Selling with LEAPS | IBBM Academy | sr0OuxU54qI
Useful: YES

**A. Key points**
1. Instrument: Nifty options (strikes 17000/16500 in example; strikes in multiples of 500). Index not explicitly named.
2. Chart: daily candles; Bollinger Band length 21 (changed from 20), upper/lower bands hidden, only middle band kept (= 21 SMA).
3. All decisions only at 3:15 PM, once a day.
4. Daily close (at 3:15) above BB21 midline → sell put. Below → sell call. Stay in trade until the daily close flips side; the flip is the stop and the reversal.
5. Sell "LEAPS" = quarterly expiries (Mar, Jun, Sep, Dec). If the nearest quarterly falls in the current month, skip to the next one (e.g. trade on 28 Dec → March expiry).
6. Strike: multiple of 500, premium in 200–400 range. Pick one sub-range (e.g. 200–250 or 350–400) and keep it the whole year; keep the same quantity all year.
7. Hedge always: buy a monthly option of same type ~2% away from the sold strike (example: sold 17000 PE, bought 16500 PE, which is actually ~2.9% away).
8. Roll the monthly hedge on the 18th of every month.
9. On flip, close both the sold option and the hedge, then open the opposite side.

**B. Rules**
| Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|
| V2-R1 BB21-midline side → sell quarterly put/call | options | Nifty options (inferred) | Daily, act at 3:15 PM | At 3:15 PM: price above 21 SMA → sell quarterly PE; below → sell quarterly CE | Daily close on opposite side of 21 SMA (flip) | Same as stop: close and reverse | Strike multiple of 500; premium 200–400 (fixed sub-range all year); same qty all year | Nifty daily + 3:15 PM price; quarterly + monthly option chain history | yes | ~2 trades/month; avg 4%/month (base not given, likely margin) over 2022–2026; "no impact of CAs" (transcript may be wrong) | high |
| V2-R2 Monthly hedge 2% away, roll on 18th | options | Nifty options | Monthly | Buy same-type monthly option ~2% OTM beyond sold strike | n/a | Close with main leg; roll every 18th of month | Example 17000 PE sold / 16500 PE bought | monthly option chain | yes | Hedge "loses strength" after 18th | medium |
| V2-R3 Quarterly expiry choice | options | Nifty options | Quarterly | Use next quarterly (Mar/Jun/Sep/Dec) that is not the current month | n/a | n/a | Example 28 Dec 2021 → March expiry; 21 Jan 2022 → March | expiry calendar | yes | none | high |

**C. Forecasts to track**: None.

**D. Comment**
Clean, fully mechanical trend-following option-selling system; very testable. Weaknesses: example sold at 412 (outside own 200–400 rule); "2%" hedge example is really ~3%; deep quarterly options can be illiquid with wide spreads, and a 21 SMA flip system will whipsaw in sideways markets. Also check that 4%/month is on margin, not capital.

---

### Video 3: Best Intraday Trading Strategies | 9 EMA ADX | Neeraj joshi | tCDjjppruBo
Useful: PARTLY

**A. Key points**
1. Premise: losses come from trading sideways markets (theta decay hurts option buyers).
2. Tools: 9 EMA on price + ADX (settings not given; probably default 14).
3. Candles above 9 EMA = uptrend; below = downtrend.
4. Long: mark high and low of the first candle that closes above 9 EMA; buy the candle that breaks that high. ADX must be rising.
5. Stop: below that first candle's low (big first candle = big stop, accepted).
6. Exit: when ADX line starts falling (not on EMA, since EMA lags).
7. Short: mirror; first candle where price goes below 9 EMA, short on break of its low, ADX rising, stop above that candle's high, exit when ADX turns down.
8. Timeframe: number not given. ADX threshold: number not given.

**B. Rules**
| Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|
| V3-R1 Long: first close above 9 EMA, break its high | intraday | Stocks/options (not named) | not given | Buy on break of high of first candle that crosses above 9 EMA | Low of that candle | Exit when ADX turns down | ADX rising at entry | intraday OHLC, EMA9, ADX | yes (needs TF + ADX period chosen) | none | medium |
| V3-R2 Short: first close below 9 EMA, break its low | intraday | same | not given | Short on break of low of first candle below 9 EMA | High of that candle | Exit when ADX turns down | ADX rising at entry | same | yes | none | medium |

**C. Forecasts to track**: None.

**D. Comment**
Only unusual piece is using an ADX peak as the profit exit instead of a price trail. Weakness: ADX is non-directional and smoothed, so "ADX rising" also fires on the counter-trend move; "ADX falling" needs a definition (1 bar lower? 2 bars?) and no timeframe or threshold given.

---

### Video 4: Straddle Selling Ke 4 Simple Rules | 45 DTE Monthly | Theta Gainers | ueO1AQS6LMk
Useful: YES

**A. Key points**
1. Sell ATM call + ATM put (straddle), Nifty monthly expiry, about 45 DTE (range 45–60; examples at 54 and 41 DTE).
2. ATM chosen from Nifty futures price, not spot (futures 23,970 → 24000 strike; futures 24,180 → 24000).
3. Naked, no hedge, no frequent adjustments ("no fire-fighting").
4. Exit rules (whichever first): profit = 50% of credit; stop = 100% of credit; time exit at 21 DTE.
5. Example: 24000 CE 338 + PE 415 → net credit ~₹49,000 (implies lot 65); margin ₹2.14L (can rise to ~₹2.5L near expiry); credit ~22–22.9% of margin. Speaker calls it 56% POP.
6. Reasoning: near expiry gamma and delta exposure rise; 45–21 DTE window = theta fights only delta, not gamma.
7. Breakeven buffer ~5% either side; a 1–1.5% move barely hurts.
8. Claimed results: trades booked at 5.4% on margin, ₹14,000 = 6% on margin, "₹950 = 12.8% of margin" (transcript may be wrong), "24% too good"; ₹52,000 and 31.9% credit in other months.
9. Survived Feb–Apr move of 14% / 3,500 Nifty points (claim).
10. Claim: SL on 1 lot rarely hit, needs ~10% Nifty move.
11. Sizing: ₹5L capital → 2 lots; target 25–30%/year (₹1.5L on ₹5L); claims 15–16% done in 4 months on 1 lot (~₹80,000+).
12. Beginners: keep loss within 2–3% of capital.
13. Claim: intraday straddles/strangles have lost their edge over the last 2 years.
14. Risk: market can gap beyond the 5% range.

**B. Rules**
| Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|
| V4-R1 45 DTE short ATM straddle on Nifty monthly | options | Nifty monthly options | ~45 DTE (41–60) | Sell ATM CE + ATM PE, ATM from futures price | Loss = 100% of credit | +50% of credit OR 21 DTE, whichever first | Naked; no adjustments | Nifty futures + monthly option chain daily EOD | yes | Credit ~22% of margin; ~5% breakeven buffer; SL needs ~10% move; survived 14% fall | high |
| V4-R2 Sizing for straddle | options | Nifty | monthly | 2 lots per ₹5L capital | 2–3% capital max loss for beginners | n/a | margin ~₹2.14–2.5L per lot | margin data | partly | 25–30%/year target; 15–16% in 4 months | medium |

**C. Forecasts to track**: None (backward-looking examples only).

**D. Comment**
This is the tastytrade 45 DTE / 50% / 21 DTE framework ported to Nifty: well defined and easily backtestable. Weakness: 100% SL vs 50% target needs a win rate above ~67% just to break even; the "SL needs a 10% move" claim is overstated (at expiry a ~₹753 credit is lost at ~6.3% move, earlier if IV spikes); and 2 naked lots on ₹5L (~85% margin use) is aggressive for gap risk.

---

### Video 5: VWAP + EMA 9/21 Strategy | Bank Nifty Intraday | Ecom Udaan | uvPBnuNWeBk
Useful: YES

**A. Key points**
1. Market: BankNifty or Nifty; 5-min candlestick chart.
2. Indicators: VWAP (bias), EMA 9 + EMA 21 (momentum timing), ADX 14 (trend strength; heard as "ADX4", transcript may be wrong).
3. Bias: price above VWAP = long only; below = short only.
4. Momentum: EMA 9 crosses EMA 21 in bias direction.
5. Strength: ADX must be above 20; below 20, ignore crossover.
6. Location: price must be in/near EMA 9–21 zone, not stretched; best = pullback into zone after the crossover (don't enter on the crossover candle itself).
7. Trigger: candle closes beyond the pullback's high (long) / low (short) with volume expansion.
8. Space to trade: skip if a major resistance (long) / support (short) is near.
9. All 8 checklist steps must align (only some listed in transcript).
10. Entry on the next candle after the trigger candle closes.
11. Stop: just beyond the pullback swing low (long) / swing high (short).
12. Target: minimum 1:2 fixed, OR trail until EMA 9 crosses back over EMA 21.
13. Risk 1–2% per trade; qty = risk ₹ / (entry − SL). Example: ₹100 entry, ₹90 SL, ₹1,000 risk → 100 qty.
14. Same-day exit compulsory; broker auto square-off time heard as "सवा 5" (5:15, transcript may be wrong; likely 3:15 PM-ish), with extra charges.
15. Examples: ADX 14 at 14:55 → no trade; long example ADX 35.84.
16. Market states: trending, sideways, transition.

**B. Rules**
| Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|
| V5-R1 Long: VWAP + 9/21 cross + pullback trigger | intraday | BankNifty / Nifty (futures/options) | 5-min | Next candle after a candle closes above the pullback high | Just below pullback swing low | 1:2 min OR trail till EMA9 < EMA21; force exit same day | Price > VWAP; EMA9 > EMA21 after cross; ADX14 > 20; pullback into EMA zone; volume expansion on trigger; no major resistance near | 5-min OHLCV (futures volume), VWAP, EMA9/21, ADX14 | yes (except "major S/R" step) | none numeric | high |
| V5-R2 Short: mirror | intraday | BankNifty / Nifty | 5-min | Next candle after close below pullback low | Just above pullback swing high | 1:2 OR trail till EMA9 > EMA21; same day | Price < VWAP; EMA9 < EMA21; ADX14 > 20; volume up; no major support near | same | yes | none | high |
| V5-R3 Fixed-risk sizing | other | any | per trade | qty = (1–2% capital) / (entry − SL) | n/a | n/a | never widen risk to fit qty | capital, SL | yes | none | high |

**C. Forecasts to track**: None.

**D. Comment**
Not new individually, but the stacked filter (VWAP side + cross + ADX>20 + pullback + volume) is fully specified and testable. Weakness: index spot has no volume, so you must use futures volume; "major S/R nearby" is subjective; heavy filtering means few trades on many days.

---

### Video 6: How to Build a Weekly Swing Trading Watchlist in 15 Minutes Every Sunday | Trading Edge by PhonePe Invest | wl0nbcFIamQ
Useful: PARTLY

**A. Key points**
1. Spend 15 min–1 hour every Sunday building the week's watchlist.
2. Band: 34 EMA on highs (green) + 34 EMA on lows.
3. Normal candles not used (replacement candle type not given; likely Heikin Ashi, unconfirmed).
4. MACD histogram must be on the green (positive) side when entry direction appears (MACD settings not given).
5. A green candle inside the band is not a signal (implied: needs close outside the band). "Two conditions to remember" = band break + MACD.
6. Example: BankNifty, Friday 6 March: MACD below zero line → no/later trade; trade planned next Tuesday (or on close) gave 4–5 days momentum.
7. Speaker says: convert to rules and backtest at least 5 years on different stocks.
8. Chart timeframe for the scan: number not given (likely daily).

**B. Rules**
| Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|
| V6-R1 34 EMA high/low band breakout + MACD green | swing | Indian stocks / BankNifty | not given (likely daily); scan Sundays | Long when candle closes above 34 EMA(high) and MACD histogram > 0 | not given | not given | Candle inside band = no trade; non-standard candles (type not given) | OHLC, EMA34 of high and low, MACD | partly | 4–5 days of momentum in example | low |

**C. Forecasts to track**: None.

**D. Comment**
34 EMA high/low channel (Wilder/Gann-style "wave" band) + MACD histogram is a decent, simple screen, and the Sunday routine is practical. But stop, exit, candle type, timeframe and MACD settings are all missing, so it's a watchlist filter, not a full strategy.

---

## 1. Top 10 most promising rules
1. **V4-R1** 45 DTE ATM Nifty straddle, 50% TP / 100% SL / 21 DTE exit: fully defined, ready for EOD option-chain backtest.
2. **V2-R1** BB21-midline flip, sell quarterly put/call at 3:15 PM: mechanical, low screen time, claims 4%/month to verify.
3. **V5-R1** VWAP + EMA 9/21 + ADX>20 pullback long on BankNifty 5-min: every filter numeric.
4. **V5-R2** Short mirror of V5-R1: lets you test symmetry of the edge.
5. **V2-R2** Monthly 2% hedge rolled on the 18th: test whether the hedge cost kills returns versus naked.
6. **V1-R1** 5-SMA structure + RSI 30 reclaim swing long: unusual de-noising idea worth coding with pivot rules.
7. **V1-R2** Mirror short with RSI 70: test on 4H for symmetry.
8. **V3-R1** First-close-above-9EMA breakout with ADX-peak exit: interesting exit logic to compare against trailing stops.
9. **V6-R1** 34 EMA high/low band + MACD>0 weekly screen: cheap Sunday filter once stop/exit are added.
10. **V5-R3** Fixed-risk position sizing: apply across all intraday rules in backtests.

## 2. CSV

```csv
packet,video_id,title,rule,type,market,timeframe,entry,stop,exit,conditions,data_needed,testable,claim,clarity
Packet_2026-12-05_06,qjZAUVi-o5o,"Swing Trading with RSI, Price Action & Moving Averages","Long: 5-SMA higher bottom + RSI14 reclaim of 30 then breakout",swing,"Indian stocks","1H (also 4H)","Buy on break above price swing high after 5-SMA prints higher bottom","Below price swing low at the 5-SMA higher bottom","Partial at 1:1 (size not given); rest trailed with Supertrend 10,3 (heard as 103)","Leg 1 down RSI14<30; leg 2 higher bottom RSI14>30; HH/HL read on SMA5 not price; hold 2-4 days","OHLC 1H/4H, SMA5, RSI14, Supertrend",yes,"Example entry ~1470 exit ~1560 (3:1 RR); max SL 2.85% in example",medium
Packet_2026-12-05_06,qjZAUVi-o5o,"Swing Trading with RSI, Price Action & Moving Averages","Short: 5-SMA lower top + RSI14 first top >70 second top <70 then breakdown",swing,"Indian stocks","4H (also 1H)","Sell on break below price swing low after 5-SMA prints lower top/lower bottom","Above price swing high","Partial at 1:1; rest trailed with Supertrend 10,3","Top 1 RSI14>70; lower top 2 RSI14<70; skip if RSI condition not met","OHLC 1H/4H, SMA5, RSI14, Supertrend",yes,"Example 4:1 RR and 14% move",medium
Packet_2026-12-05_06,sr0OuxU54qI,"Golden Goose Strategy | Options Selling with LEAPS","Daily close vs BB21 midline at 3:15 PM: above sell quarterly put, below sell quarterly call",options,"Nifty options (inferred)","Daily; act only at 3:15 PM","At 3:15 PM sell quarterly PE if price > 21 SMA else quarterly CE","Daily close on opposite side of 21 SMA","Close both legs and reverse on flip","Strike multiple of 500; premium 200-400 with fixed sub-range all year; same quantity all year","Nifty daily + 3:15 PM price; quarterly and monthly option chain history",yes,"~2 trades/month; avg 4%/month (base not given) 2022-2026; no impact of CAs (transcript may be wrong)",high
Packet_2026-12-05_06,sr0OuxU54qI,"Golden Goose Strategy | Options Selling with LEAPS","Hedge with monthly same-type option ~2% beyond sold strike; roll on 18th of every month",options,"Nifty options",Monthly,"Buy monthly option ~2% OTM from sold strike","n/a","Close with main leg; roll every 18th","Example sold 17000 PE bought 16500 PE (actually ~2.9%)","Monthly option chain",yes,"Hedge loses strength after the 18th",medium
Packet_2026-12-05_06,sr0OuxU54qI,"Golden Goose Strategy | Options Selling with LEAPS","Use next quarterly expiry (Mar/Jun/Sep/Dec) that is not in current month",options,"Nifty options",Quarterly,"Pick next non-current-month quarterly expiry","n/a","n/a","28 Dec -> March; 21 Jan -> March","Expiry calendar",yes,"none",high
Packet_2026-12-05_06,tCDjjppruBo,"9 EMA ADX Intraday Trading Strategy","Long: break of high of first candle closing above 9 EMA with ADX rising",intraday,"Stocks/options (not named)","number not given","Buy on break of high of first candle above 9 EMA","Low of that first candle","Exit when ADX line starts falling","ADX rising at entry; ADX period and threshold not given","Intraday OHLC, EMA9, ADX",yes,"none",medium
Packet_2026-12-05_06,tCDjjppruBo,"9 EMA ADX Intraday Trading Strategy","Short: break of low of first candle closing below 9 EMA with ADX rising",intraday,"Stocks/options (not named)","number not given","Short on break of low of first candle below 9 EMA","High of that first candle","Exit when ADX line starts falling","ADX rising at entry","Intraday OHLC, EMA9, ADX",yes,"none",medium
Packet_2026-12-05_06,ueO1AQS6LMk,"Straddle Selling Ke 4 Simple Rules | 45 DTE Monthly","Sell naked ATM straddle on Nifty monthly at ~45 DTE (41-60), ATM from futures",options,"Nifty monthly options","~45 DTE","Sell ATM CE + ATM PE using futures price for ATM","Loss = 100% of credit","Profit = 50% of credit OR 21 DTE, whichever first","No hedge, no adjustments","Nifty futures + monthly option chain EOD",yes,"Credit ~22% of margin (49k on 2.14L); ~5% breakeven; SL needs ~10% move; survived 14%/3500 pt fall",high
Packet_2026-12-05_06,ueO1AQS6LMk,"Straddle Selling Ke 4 Simple Rules | 45 DTE Monthly","Sizing: 2 lots per Rs 5L capital; beginners cap loss at 2-3% of capital",options,"Nifty",Monthly,"2 lots per Rs 5L","2-3% capital max loss (beginners)","n/a","Margin ~2.14-2.5L per lot","Margin data",partly,"Target 25-30%/year; 15-16% achieved in 4 months on 1 lot",medium
Packet_2026-12-05_06,uvPBnuNWeBk,"VWAP + EMA 9/21 Strategy | Bank Nifty Intraday","Long: above VWAP + EMA9>EMA21 + ADX14>20 + pullback to EMA zone + trigger close above pullback high with volume",intraday,"BankNifty / Nifty",5-min,"Next candle after trigger candle closes above pullback high","Just below pullback swing low","Min 1:2 OR trail until EMA9 crosses below EMA21; same-day exit","Price>VWAP; ADX14>20; not stretched from EMA zone; volume expansion; no major resistance near","5-min OHLCV (futures volume), VWAP, EMA9/21, ADX14",yes,"none",high
Packet_2026-12-05_06,uvPBnuNWeBk,"VWAP + EMA 9/21 Strategy | Bank Nifty Intraday","Short: below VWAP + EMA9<EMA21 + ADX14>20 + pullback + trigger close below pullback low with volume",intraday,"BankNifty / Nifty",5-min,"Next candle after trigger candle closes below pullback low","Just above pullback swing high","Min 1:2 OR trail until EMA9 crosses above EMA21; same-day exit","Price<VWAP; ADX14>20; volume expansion; no major support near","5-min OHLCV (futures volume), VWAP, EMA9/21, ADX14",yes,"none",high
Packet_2026-12-05_06,uvPBnuNWeBk,"VWAP + EMA 9/21 Strategy | Bank Nifty Intraday","Position size = (1-2% of capital) / (entry - stop)",other,"Any","Per trade","qty = risk Rs / (entry - SL); e.g. 1000/(100-90)=100","n/a","n/a","Never widen risk to fit quantity","Capital, entry, SL",yes,"none",high
Packet_2026-12-05_06,wl0nbcFIamQ,"How to Build a Weekly Swing Trading Watchlist in 15 Minutes Every Sunday","Long when close above 34 EMA of highs and MACD histogram > 0",swing,"Indian stocks / BankNifty","number not given (likely daily); scan Sundays","Close above 34 EMA(high) band with MACD histogram green","number not given","number not given","Candle inside band = no trade; non-standard candle type (not given); MACD settings not given","OHLC, EMA34 of high and low, MACD",partly,"4-5 days of momentum in BankNifty example",low
```

ALL VIDEOS DONE: 6
