# Packet_2026-12-03_14: Analysis (16 videos)

Notes on method: all times are IST. "Gemini error" marks a mistake in the earlier AI summary. "(transcript may be wrong)" marks a number heard in auto-captions that looks off. Levels tied to a specific week are date-specific: the video upload date is not in the packet, so forecasts are dated "video date not given; packet 2026-12-03".

---

### Video 1: Market Timing Secrets For Nifty Option Trader, 9:45 to 11:00 Most Prime Time | Sagar Sinha | -AHJGdaVYJ4
Useful: YES

A. Key points
1. 09:15-09:20: no trade (overnight news, GIFT Nifty, order settlement noise).
2. 09:20-09:45: observe only. Claim: most fake breakouts and stop-hunts happen here.
3. 09:45-11:00: prime entry window (claim: volume, premiums and real trend settle here).
4. 11:00-13:00: low volume, sideways, fast theta decay. No fresh option buying.
5. 13:00-14:00: secondary entry window, tied to Europe open and US futures / FII flow.
6. 14:00-14:45: intraday square-off volatility. Do not read moves as a new trend.
7. 14:45-15:30: no fresh rule-based entries, only square-off.
8. Monday: skip 09:15-09:45 (weekend gap risk).
9. Tuesday (Nifty weekly expiry): avoid cheap OTM options priced ₹2-5. Gemini error: wrote "$2-$5", should be ₹.
10. Wednesday and Thursday: claimed cleanest trend days.
11. Friday: sudden moves are often next-week positioning, not trend. Close intraday positions before the weekend.
12. Risk 1-2% of capital per trade, stop placed in the system before entry, max 2-3 trades per day.

B. Rules
- R1.1 No entries 09:15-09:20; observe only 09:20-09:45 / intraday, options / Nifty / intraday clock / Entry: none before 09:45 / Stop: n/a / Exit: n/a / Conditions: all days / Data: 1-min Nifty + option prices with timestamps / Testable: yes / Claim: fake breakouts concentrate 09:20-09:45 / Clarity: high
- R1.2 Take fresh option entries only 09:45-11:00 / options / Nifty / intraday / Entry: own setup signal inside window / Stop: pre-set SL (number not given) / Exit: target or SL; latest exit time number not given (Gemini's "before 11:00 or 13:00" is its own inference) / Conditions: none / Data: 1-min Nifty, option premiums / Testable: yes (compare same setup's expectancy by time bucket) / Claim: best window of the day / Clarity: medium
- R1.3 No fresh option buying 11:00-13:00 / options / Nifty / intraday / Entry: none / Stop: n/a / Exit: close morning scalps by 11:00 (Gemini wording) / Conditions: none / Data: ATM premium decay per hour / Testable: yes / Claim: theta + low volume make this a loss zone for buyers / Clarity: high
- R1.4 Secondary entry window 13:00-14:00 / options / Nifty / intraday / Entry: setup signal in window, aligned with Europe/US futures direction / Stop: fixed SL (number not given) / Exit: before 14:00 or target / Conditions: Europe open; note Europe cash opens 13:30 IST in winter and 12:30 IST in summer, so the window drifts / Data: 1-min Nifty, DAX/FTSE, US futures / Testable: yes / Claim: FII flow activates here / Clarity: medium
- R1.5 Do not treat 14:00-14:45 moves as new trends; no fresh entries after 14:45 / intraday / Nifty / intraday / Entry: none after 14:45 / Stop: n/a / Exit: square off all intraday / Data: 1-min Nifty / Testable: yes (does a 14:00-14:45 breakout continue to close?) / Claim: square-off volatility / Clarity: high
- R1.6 Monday: no trades 09:15-09:45 / intraday / Nifty / intraday / Entry: after 09:45 only / Data: Monday gap and first 30 min stats / Testable: yes / Clarity: high
- R1.7 Tuesday expiry: do not buy OTM options priced ₹2-5 / options / Nifty weekly / expiry day / Entry: avoid / Data: expiry-day option tick data / Testable: yes (share of ₹2-5 options expiring worthless) / Claim: maximum chance of going to zero / Clarity: high
- R1.8 Prefer trend-following on Wednesday and Thursday / intraday / Nifty / daily / Entry: confirmed breakout setups / Stop: fixed SL / Exit: target or SL / Data: intraday range and trend-day frequency by weekday / Testable: yes / Claim: cleanest trend days / Clarity: medium
- R1.9 Friday: do not chase sudden (afternoon) moves; close intraday before weekend / intraday / Nifty / Friday / Testable: yes / Clarity: medium
- R1.10 Risk 1-2% of capital per trade, SL order placed before entry, max 2-3 trades/day / other (risk) / any / any / Entry: size so SL hit = 1-2% / Stop: pre-entry SL / Data: trade log / Testable: partly / Clarity: high

C. Forecasts: none.

D. Comment: The clock map is the useful part and is easy to test with 1-min data: bucket any standard setup by entry time. Weakness: the Wed/Thu "cleanest trend" claim needs checking now that weekly expiry moved to Tuesday; the 13:00 Europe link ignores daylight-saving shifts.

---

### Video 2: Nifty 50 Live scalp trading by the trade room (Mayank) | The Trade Room Fanpage | -xTuVKMaXgg
Useful: PARTLY

A. Key points
1. Short on a clean break of a support zone; SL above breakout candle high; target 40-50 Nifty points.
2. Long scalp on a pullback candle after a short dip; 10 lots; SL at entry candle low; target ~10 points (example 165 to 175 is an option premium, not index level).
3. BankNifty support 53,900-54,000: if held and a 1-min candle closes bullish, go long; SL below 53,900; target ~54,500 (round number). Date-specific level.
4. In the last minute of a candle, enter only if the candle closes in the trade direction.
5. Rising India VIX favours option buying.
6. After a first loss, exit fast; do not let it become a double loss (vague).
7. Pre-open (09:04) readiness after a strong previous week (vague, no rule).
8. Profit-booking at ₹1-1.5 lakh and ₹16-17 lakh exposure are the trader's personal numbers, not rules; excluded.

B. Rules
- R2.1 Support-break short / intraday, futures or options / Nifty / 1-min likely (timeframe number not given) / Entry: immediately on break of a marked support zone / Stop: high of breakout candle / Exit: 40-50 points below entry / Conditions: support zone must be "clear" (definition not given) / Data: 1-min Nifty / Testable: partly (needs objective support definition, e.g. prior swing low) / Claim: none / Clarity: medium
- R2.2 Pullback long scalp / intraday, options / Nifty options / 1-min / Entry: first pullback candle after a dip in an uptrend / Stop: low of entry candle / Exit: +10 option points / Conditions: 10 lots / Data: 1-min option premium / Testable: partly / Clarity: medium
- R2.3 BankNifty level long / intraday / BankNifty / 1-min / Entry: price above 53,900-54,000 zone and 1-min bullish close / Stop: just below 53,900 / Exit: ~54,500 / Conditions: level valid only for that session / Data: 1-min BankNifty / Testable: partly (generalise to "held round-number support + bullish 1-min close") / Clarity: medium
- R2.4 Last-minute close filter / intraday / any / any / Entry: only if candle closes in trade direction / Testable: yes (compare entry pre-close vs on close) / Clarity: high
- R2.5 India VIX rising = buy options rather than sell / options / Nifty / intraday / Entry: VIX change > 0 and rising / Stop/Exit: number not given / Data: intraday India VIX / Testable: partly / Claim: rising VIX supports premium / Clarity: low (Gemini's "VIX > 0" is meaningless; VIX is always > 0, it means VIX change > 0)

C. Forecasts: none beyond the live-session BankNifty level (date not given).

D. Comment: Live scalping log, not a system. Rules R2.1 and R2.4 are worth testing; the rest is discretionary. Risk-reward of R2.2 depends entirely on candle size, which is not given.

---

### Video 3: Most Intraday Traders Enter at the Worst Time, Here's the Fix | ChartEase | 0T729ElXZ78
Useful: PARTLY

A. Key points
1. 5-min intraday chart, stocks or index.
2. VWAP as bias: above VWAP = buy side only, below = sell side only.
3. EMA 9 as a fast confirmation; VWAP is slow.
4. Entry "near-perfect" when price reverses near VWAP.
5. Small SL, bigger target; no numbers given. Volume/position size not given.

B. Rules
- R3.1 VWAP bias filter / intraday / stocks, index / 5-min / Entry: longs only above VWAP, shorts only below / Stop: number not given / Exit: number not given / Data: 5-min OHLCV / Testable: yes (as a filter on another setup) / Clarity: high
- R3.2 VWAP pullback with EMA9 confirmation (testable version written by me, not stated in video) / intraday / stocks, index / 5-min / Entry: price above VWAP, pulls back to touch VWAP, a candle then closes back above EMA9 (mirror for shorts) / Stop: below the pullback low (not stated) / Exit: number not given / Data: 5-min OHLCV / Testable: partly / Clarity: low

C. Forecasts: none.

D. Comment: Standard VWAP + EMA9 idea, no exact trigger, stop or target in the source. Only usable as a bias filter.

---

### Video 4: Avoid Losses using Trading Psychology | Pushkar Raj Thakur | 0b8lWx7LRNM
Useful: NO. Generic psychology (book small profits/losses, plan, discipline, don't overtrade) with no numbers or conditions. Also note "book small profits immediately" contradicts standard let-winners-run logic.

---

### Video 5: 9 and 15 EMA strategy + VWAP Scalping strategy | Trading icon Official | 0cWun7A4sUg
Useful: YES (with corrections)

A. Key points
1. Bias from VWAP on 3-min chart: price above = bullish, below = bearish.
2. EMA 9 and EMA 15 on 5-min chart must be touching or crossing, price near the cluster.
3. Three-candle trigger: candle 1 near the EMA cluster; candle 2 strong with small wick; candle 3 strong with no opposite wick (bull: close = high; bear: close = low).
4. Enter at close of candle 3 (5-min).
5. SL at low of entry candle (long) / high (short).
6. Target 2-3 candles of move; trail on prior-candle break.
7. Backtest before live use.
8. Gemini numbers "≤0.1% EMA distance" and "wick ≤10% of range" are probably added by the summariser; treat as my-suggested thresholds, not speaker's.
9. Gemini error: "10 lots ≈ ₹16-17 L" is copied from Video 2 notes; not from this video.
10. Gemini logic error: "exit when price breaks the HIGH of the preceding candle (long)" is backwards; a long should exit on a break of the prior candle LOW (and short on prior candle HIGH).

B. Rules
- R5.1 Long: 3-min VWAP bullish + 5-min EMA9/EMA15 touching + 3 bullish candles (candle 2 small wick, candle 3 close = high) / intraday scalp / Nifty, BankNifty or stocks (instrument number not given) / 5-min with 3-min VWAP / Entry: close of candle 3 / Stop: low of candle 3 / Exit: trail exit on break of prior candle low, or 2-3 candle target / Conditions: EMA gap ≤0.1% and wick ≤10% are suggested thresholds / Data: 3-min and 5-min OHLC, VWAP / Testable: yes / Claim: none / Clarity: medium
- R5.2 Short: mirror of R5.1 (VWAP bearish, 3 bearish candles, candle 3 close = low) / Entry: close of candle 3 / Stop: high of candle 3 / Exit: break of prior candle high or 2-3 candle target / Testable: yes / Clarity: medium

C. Forecasts: none.

D. Comment: Fully codable once thresholds are fixed. Weakness: candle 3 closing at its extreme makes the stop the full candle range, often wide after three strong candles; entry is late in the move. Test whether waiting for candle 3 beats entering on candle 2.

---

### Video 6: Nifty Next Week: BIG MOVE Ahead? 3 Important Market Drivers | Buvanesh The Trader | 2EP8PemsN-o
Useful: PARTLY (date-specific levels)

A. Key points
1. Drivers: FII buying (claim: ~₹18,000 cr bought in the past week), crude (Brent above $90; a higher high means crude rises further), Iran news.
2. Claim: monthly candle "99.99%" sure to close above a level with one day left (level not stated in kept lines).
3. If Nifty crosses 26,000 with a daily (or 1-hour) Fair Value Gap, next stop is all-time high (ATH value not given).
4. GIFT Nifty swept liquidity on 15-min Friday then moved up; if Nifty repeats it, read as AMD (accumulation, manipulation, distribution).
5. Monday's first 1-hour candle decides direction.
6. First 1-hour candle close above 25,700 = liquidity sweep, expect 26,000.
7. Friday's low = key support. Break below it with a bearish 1-hour FVG = time correction toward 25,346, then 25,103, then weekly FVG.
8. BankNifty also has a 15-min AMD; same first-hour logic.

B. Rules
- R6.1 First-hour direction rule / positional, intraday / Nifty, BankNifty / 1-hour / Entry: Monday 09:15-10:15 candle close above 25,700 → long bias / Stop: below Friday low (implied) / Exit: 26,000, then ATH if 26,000 breaks with FVG / Data: 1-hour Nifty / Testable: partly (generalise: first-hour close above prior week key level) / Clarity: medium
- R6.2 FVG breakout continuation / positional / Nifty / daily or 1-hour / Entry: price crosses key level (26,000) leaving a bullish FVG / Stop: number not given / Exit: ATH / Data: daily and 1-hour OHLC / Testable: yes (FVG = 3-candle gap where candle 1 high < candle 3 low) / Clarity: medium
- R6.3 Breakdown below Friday low / positional / Nifty / 1-hour / Entry: break of Friday low + bearish 1-hour FVG / Stop: number not given / Exit: 25,346, then 25,103, then weekly FVG / Data: 1-hour, weekly OHLC / Testable: partly / Clarity: medium
- R6.4 15-min AMD liquidity sweep / intraday / Nifty, BankNifty, GIFT Nifty / 15-min / Entry: after sweep of a prior low and reclaim / Stop/Exit: number not given / Testable: partly / Clarity: low

C. Forecasts to track (video date not given; packet 2026-12-03)
- Nifty above 26,000 with FVG → ATH (week after video).
- Nifty break of Friday low → 25,346 and 25,103 (week after video).
- Brent higher high above $90 → crude rises further.

D. Comment: Mostly ICT vocabulary on fixed levels; the general "first-hour candle vs prior-week extreme" idea is testable. "99.99%" is not a probability, it's a figure of speech.

---

### Video 7: सिर्फ Open Interest मत देखो! Option Chain Analysis | Ganesh Sharma | 8uFt46S0UKo
Useful: PARTLY

A. Key points
1. Read the option chain from the writer (seller) side only.
2. Highest call OI strike = Resistance 1; next highest = Resistance 2. Example: 25,700 call 99 lakh OI (R1), 25,800 call 83 lakh (R2), 26,000 call 85 lakh, ATM call 69 lakh.
3. Low OI between two high-OI strikes is ignored; next resistance after R1 breaks is R2 (25,800), not the in-between 25,750.
4. Writer shift: if OI at R1 is falling while OI at R2 (or higher strikes) is rising, writers are rolling up, lose confidence at R1, resistance shifts up.
5. Fast position shifts show up as fast-rising IV.
6. Choose strikes with highest OI and volume for liquidity.
7. Put-side mirror (highest put OI = support) is implied; transcript cut before it.

B. Rules
- R7.1 OI resistance map / options, intraday or positional / Nifty / intraday or EOD / Entry: treat highest call OI strike as R1, 2nd as R2 / Stop: n/a / Exit: n/a / Data: option chain OI by strike, snapshots / Testable: yes (does spot close below max call OI strike on expiry?) / Claim: writers defend their strike / Clarity: high
- R7.2 Call-writer roll-up = bullish break / options / Nifty / intraday / Entry: long when R1 call OI falls and R2 call OI rises as spot nears R1 (threshold number not given) / Stop: number not given / Exit: R2 / Data: intraday OI snapshots by strike / Testable: yes (with 3-5 min OI data) / Clarity: medium

C. Forecasts: none (levels illustrative).

D. Comment: Clear max-OI method. Weakness: assumes all OI is writer-driven and that writers are "smart"; OI shift thresholds (how many lakh, what time window) are not given, so needs calibration.

---

### Video 8: King Of Swing Trading Strategy 2026 | HOLD with Priyank Live | Aq8_xZAFj0Q
Useful: YES

A. Key points
1. Multi-timeframe: weekly for levels, daily for the setup, 15-min for entry. Analysis done after market hours.
2. Mark previous week high (PWH) and previous week low (PWL).
3. Bear setup: on any of the next 4 trading days (speaker says "next four"), price trades above PWH and the daily candle closes back below PWH. Bull setup: trades below PWL and closes back above it. Fade the crowd that buys breakouts.
4. Inside day (no break of either level) = do nothing.
5. Check closing after 15:30 and before next 09:15.
6. Go to 15-min, wait for market structure shift (MSS) in the reversal direction. If MSS already happened, enter next day at 09:16. Otherwise enter when it breaks; entry near the level is fine.
7. SL slightly beyond the swept high (short) / low (long).
8. T1 = 1:1, book part, move SL near entry; T2 = opposite side of previous week range (PWL for shorts, PWH for longs) as maximum target.
9. Universe: F&O stocks (100-150) or Nifty 50/100/200. Also used on Bitcoin and Nifty.
10. Claim: targets or SL usually hit within 2-4 days (can take up to 10).

B. Rules
- R8.1 Weekly false-breakout fade, short / swing / Indian F&O stocks, Nifty, Bitcoin / weekly + daily + 15-min / Entry: day trades above PWH and closes below it, then 15-min MSS down; enter next day 09:16 if MSS done / Stop: slightly above the swept high / Exit: T1 1:1 (partial, SL to near entry), T2 PWL / Conditions: setup valid days 1-4 of current week; skip inside days / Data: daily and 15-min OHLC, weekly H/L / Testable: yes / Claim: resolves in 2-4 days / Clarity: high
- R8.2 Weekly false-breakdown fade, long / mirror of R8.1 (trade below PWL, close back above, 15-min MSS up) / Exit: T1 1:1, T2 PWH / Testable: yes / Clarity: high
- R8.3 Scan universe after close / swing / NSE / daily / Entry: scan F&O list or Nifty 50/100/200 after 15:30 / Data: EOD data / Testable: yes / Clarity: high

C. Forecasts: none.

D. Comment: The strongest swing rule in the packet; it is a classic "turtle soup" weekly-level fade and fully codable (MSS = 15-min close beyond last opposite swing). Weakness: MSS definition is visual, and with T2 at the other side of last week's range the R:R varies a lot per trade; test the 1:1 partial separately.

---

### Video 9: Expiry Special Strategy with 90%+ Accuracy | Pushkar Raj Thakur | DlxwEbnS3L8
Useful: YES (with big caveats)

A. Key points
1. India VIX gives expected move: daily % = VIX / √365. Example VIX 16.8 → 16.8 / 19.1 = 0.88%.
2. Nifty 17,783 (old data) ± 0.88% → range 17,626 to 17,939. Speaker treats this as "market will not go beyond" (wrong: it's roughly a 1-sigma, ~68% band).
3. Weekly move = VIX / √52 (example uses 7.2 → 2.34%; 16.8 / 7.21 = 2.33%). Monthly = VIX / √12 (16.8 / 3.46 = 4.86%; speaker says 4.87%).
4. Expiry-day iron condor executed at 09:15: sell 17,550 PE (₹66) buy 17,350 PE (₹30); sell 17,950 CE (₹64) buy 18,150 CE (₹20). Short strikes outside the computed range, wings 200 points further.
5. Claimed stats: max profit about 0.5% on expiry day; max loss 12%; POP 56% before expiry, close to 78-80% on expiry day; ₹4,000 profit on ₹48,000 margin.
6. Short strangle on same strikes: ~6% profit, POP 64%, unlimited loss (transcript says "limited" then "unlimited"; unlimited is correct).
7. Claim: 0.5% per week → ~2%/month → 24%/year → money doubles in 4 years.
8. Check PCR / POP after 10:00 (incomplete in transcript).
9. Lot size 50 and Nifty ~17,800 mean the example is from around 2022-23.

B. Rules
- R9.1 VIX expected-move band / options, macro / Nifty / daily, weekly, monthly / Entry: n/a / Data: India VIX, Nifty spot / Formula: daily = VIX/√365 (√252 is more standard), weekly = VIX/√52, monthly = VIX/√12 / Testable: yes (share of days Nifty closes inside band; expect ~68% if well calibrated) / Claim: market stays inside band / Clarity: high
- R9.2 Expiry-day iron condor / options / Nifty weekly / expiry day / Entry: 09:15 on expiry, sell OTM PE and CE just outside VIX/√365 band, buy wings ~200 pts further / Stop: number not given (max loss defined by wings) / Exit: hold to expiry / Conditions: band computed from opening spot and morning VIX / Data: expiry-day option chain at 09:15, VIX, closing spot / Testable: yes / Claim: 90%+ accuracy (title); POP ~80%; 0.5% profit vs 12% max loss / Clarity: high
- R9.3 Expiry-day short strangle on same strikes / options / Nifty / expiry day / Entry: 09:15 / Stop: number not given / Exit: expiry / Testable: yes / Claim: POP 64%, ~6% return / Clarity: medium

C. Forecasts: none.

D. Comment: The VIX band formula is useful. Weakness: with +0.5% max gain and -12% max loss, the break-even win rate is 12 / 12.5 = 96%, above the claimed 80% POP, so on the speaker's own numbers this loses money. Also ₹4,000 on ₹48,000 is 8.3%, not 0.5%, so the numbers don't agree; and 0.5% weekly compounds to ~30% a year, not 24%.

---

### Video 10: OI & Change in Open Interest | Pushkar Raj Thakur | EHBAP49rtqU
Useful: PARTLY

A. Key points
1. Biggest put OI strike = support (put writers defend it); biggest call OI = resistance.
2. Change in OI shows who is leaving: negative call OI change (writers cutting) after a gap-up → upside momentum; put writers leaving → downside momentum.
3. Example: BankNifty call OI dropped 3.36 lakh after a gap-up.
4. Both call and put OI adding at the same strike (51,200) = support and resistance at the same place → sideways.
5. BankNifty: biggest put OI 51,000 (strong support); resistance building at 51,200, "5300" and "500" (likely 51,300 and 51,500, transcript may be wrong); call writers ~20 lakh qty at the top strike.
6. If call OI change at the biggest strike turns negative, next target 52,000 in a week to 10 days.
7. Nifty: biggest put OI 25,000 (support), biggest call OI 25,500 (resistance); support stronger than resistance → range-bound to bullish. 25,300 call OI also being cut.

B. Rules
- R10.1 Call-writer unwinding = upside / options, intraday or positional / Nifty, BankNifty / intraday / Entry: long bias when change in call OI at the dominant resistance strike turns negative and put OI adds / Stop: number not given / Exit: next big call OI strike / Data: intraday change in OI by strike / Testable: yes / Clarity: medium
- R10.2 Same-strike call + put OI build = range / options / Nifty, BankNifty / intraday / Entry: avoid directional; range trade around that strike / Data: OI by strike / Testable: yes / Claim: pin around the strike / Clarity: medium
- R10.3 Max put OI floor / positional / Nifty, BankNifty / weekly / Entry: low probability of close below max put OI strike / Testable: yes / Clarity: high

C. Forecasts to track (video date not given; packet 2026-12-03)
- BankNifty to 52,000 within a week to 10 days, if call OI at top strike unwinds; 51,000 as support.
- Nifty range-bound to bullish, 25,000 support, 25,500 resistance.

D. Comment: Overlaps Video 7 but adds change-in-OI direction. Weakness: no thresholds (how big an OI drop counts) and the forecasts are conditional, so hard to score.

---

### Video 11: Batman Strategy With No Adjustment on Nifty | Theta Gainers | FZRFbOrI7ug
Useful: YES

A. Key points
1. Batman = two ratio spreads, one on calls and one on puts.
2. Per side: buy 1 lot at ~20 delta, sell 2 lots at ~16 delta (17 if 16 isn't available).
3. Days to expiry at least 40 (uses monthly; example December expiry 57 days away, November 21 days rejected).
4. Tune strikes so profit at the center (spot unchanged at expiry) is about 4% of margin (3-4% acceptable; move buy legs inward to raise it).
5. POP ~80-90%; breakevens about ±7% for 30 days; ~150 points of hedge gap per side in one example.
6. TP = 4% of margin, SL = 4% of margin, no adjustments. Example margin ₹2.24 lakh, SL ≈ ₹9,000.
7. Pin zones (the short strikes) can pay 12-20% but are not targets.
8. Claim: market closes within 1.5 sigma 80-85% of the time.
9. Backtest shown includes an overnight gap loss of ₹18,000, double the ₹9,000 SL.

B. Rules
- R11.1 Batman entry / options positional / Nifty monthly / DTE ≥40 / Entry: each side buy 1×20δ, sell 2×16δ; adjust to get 3-4% center profit and POP ≥80% / Stop: 4% of margin / Exit: 4% of margin profit / Conditions: no adjustments; breakevens ~±7% for 30 days / Data: historical option chain with deltas, margin calculator / Testable: yes (needs option history) / Claim: 1.5-sigma closes 80-85% of time; POP ~90% / Clarity: high
- R11.2 Expiry-day version (other video by same channel): 0.5-1% per expiry / options / Nifty / expiry / Testable: no (details not given) / Clarity: low

C. Forecasts: none.

D. Comment: Well-specified and testable. Weakness: each side is net short 1 extra option, so losses are open-ended; a 1:1 TP/SL with gap risk (₹18,000 vs ₹9,000 SL in their own replay) needs the high POP to hold. Test across 2020 and 2024-25 drawdown months.

---

### Video 12: Forget Nifty! P.C. Jain Reveals His Simple Money-Making Strategy | Neeraj Bajpai | JlOBBqcC1Ms
Useful: PARTLY

A. Key points
1. Covered call: hold the stock in delivery and sell OTM calls each month. Example: a steel stock down ₹27-28 in 3-4 days; sell the ₹170 call (premium ₹5-6) or ₹150 call.
2. If the shares get called away, sell an OTM put (₹140 or ₹145) to buy them back at strike minus premium, then restart calls (a wheel).
3. Far OTM options sell for ₹2-3; selling 10 months collects ~₹20-30.
4. Claim: over 2 years a script can earn ₹35-40 in call premium plus ~₹10 dividend; check by picking any F&O stock over the last 2 years.
5. Claim: with money and patience, ~80% chance of winning.
6. Claim: F&O stocks rarely move 10% quickly.
7. Nifty / Sensex P/E roughly 21.
8. Macro: crude came back from $115-117 to $93-94; unlikely to cross $100 soon unless a big war.
9. Policy opinions (flat 20-25% margin, ₹1 lakh lot size, abolish STT, 12.5% LTCG fine) excluded as not trading rules.

B. Rules
- R12.1 Covered call on F&O stock / options, investing / NSE F&O stocks / monthly / Entry: own shares, sell monthly OTM call (strike distance number not given; example ~10-15% OTM) / Stop: none / Exit: let expire or get assigned / Data: stock prices, monthly option premiums, dividends / Testable: yes / Claim: ₹35-40 calls + ₹10 dividend over 2 years / Clarity: medium
- R12.2 Wheel re-entry after assignment / options / NSE F&O stocks / monthly / Entry: after call-away, sell OTM put (₹140/145 in example) / Exit: assignment or expiry; then resume calls / Testable: yes / Clarity: medium
- R12.3 Sell far OTM monthly options at ₹2-3 / options / NSE F&O / monthly / Testable: yes / Claim: ~80% win rate / Clarity: low

C. Forecasts to track (video date not given; packet 2026-12-03)
- Brent/crude will not cross $100 in the near future unless a major war (time frame not given).

D. Comment: The covered-call/wheel numbers are concrete enough to backtest on any F&O stock. Weakness: covered calls cap the upside and keep the full downside; the "80%" figure has no basis given.

---

### Video 13: Option Chain देख कर Accurate Option Buying | Kunal Saraogi | K7rnp29DDzE
Useful: YES

A. Key points
1. PCR = total put OI / total call OI, current weekly series (example ~1.2).
2. Record PCR daily or plot it under the Nifty daily chart.
3. Claim: PCR leads Nifty because institutions build option positions a day early.
4. Rule: PCR rising + Nifty green candle → buy calls for next day. PCR falling + red candle → buy puts for next day.
5. Rejects the contrarian reading (high PCR = bearish).
6. Says weekly series is Thursday; outdated, Nifty weekly expiry is now Tuesday.
7. Stop, target, strike choice not given.

B. Rules
- R13.1 PCR momentum next-day direction / options, swing (overnight) / Nifty / daily / Entry: at close, if PCR up vs previous day and Nifty closed green, buy call; if PCR down and red, buy put / Stop: number not given / Exit: next day (exact time not given) / Data: EOD PCR (weekly series OI), Nifty daily OHLC / Testable: yes / Claim: PCR leads Nifty; big accuracy improvement / Clarity: high

C. Forecasts: none.

D. Comment: Easy EOD test, good candidate. Weakness: requires one-day follow-through, no exit or stop; mixed signals (PCR up + red day) not covered; test also against the contrarian version.

---

### Video 14: How to Find Multibagger Stocks in India | 5 Powerful Stock Selection Criteria | Trade X Dhiman | O4AsgNdu-9Y
Useful: PARTLY

A. Key points
1. Market cap ₹500-5,000 cr (doubling from ₹5,000 cr is easier than from ₹1 lakh cr).
2. P/E below 50.
3. ROCE above 15%.
4. Revenue growth / CAGR 25% or more per year.
5. Net profit growth above 20%; EBITDA growth 20-25%.
6. Check for scams and SEBI action (Google/AI search); SEBI-hit companies fall for 5-10 years.
7. Avoid buying stocks only because the price is low (Vodafone, Yes Bank, Suzlon examples).
8. Claimed examples: one stock +505% in 1 year with 70-80% revenue jump and ~10x profit (name as heard "STLite / Starlin Technology", transcript may be wrong); Sigma Advanced Systems +445%; another +1,100% over 10 years; one down 94% since 2008 listing with revenue down "3035%" (transcript may be wrong).

B. Rules
- R14.1 Multibagger screen / investing / NSE/BSE small caps / annual / Entry: mcap ₹500-5,000 cr AND P/E < 50 AND ROCE > 15% AND revenue growth ≥25% AND net profit growth > 20% AND EBITDA growth ≥20% AND no SEBI action / Stop: number not given / Exit: number not given / Data: fundamentals (Screener-type), SEBI orders / Testable: yes (point-in-time fundamentals needed to avoid look-ahead) / Claim: these produce multibaggers / Clarity: high

C. Forecasts: none.

D. Comment: Clean screen. Weakness: examples are hand-picked winners (survivorship bias); 25% growth on 1 year is noisy, test 3-year CAGR too.

---

### Video 15: How to Read Option Chain Volume & Open Interest (2026) | Ganesh Sharma Live | P86-fiM-ALc
Useful: PARTLY

A. Key points
1. Volume = contracts traded today (activity); OI = contracts still open (positions). Transfers between traders add volume but not OI.
2. Volume starts at 0 each morning while OI carries over.
3. Volume counts quantity (lot 65 or 100 shares means one lot adds 65/100), so it shows in lakhs.
4. Case 1: OI up + volume up at a strike = fresh positions, move coming.
5. Case 2: OI down + volume up = square-off / exit at that strike.
6. Case 3/4: volume up + OI flat = transfer, nothing new at that strike.
7. OI falling at strike A and rising at strike B = positions migrating, market likely moves toward B.
8. Example: ATM OI change 3,135% with volume "11,129 lakh" (transcript may be wrong; likely 11.29 lakh), later OI change falling to ~2,500%.

B. Rules
- R15.1 OI + volume state classifier / options / Nifty / intraday / Entry: flag strikes with OI↑ and volume↑ as active; OI↓ volume↑ as unwinding; volume↑ OI flat as noise / Data: intraday OI and volume by strike / Testable: yes / Claim: OI↑+Vol↑ precedes movement / Clarity: medium
- R15.2 OI migration direction / options / Nifty / intraday / Entry: bias toward strike B when OI falls at A and rises at B / Stop/Exit: number not given / Testable: partly / Clarity: medium

C. Forecasts: none.

D. Comment: Mostly education; the migration rule matches Video 7 R7.2. No thresholds, so "OI up" needs a defined size before testing.

---

### Video 16: Perfect Entry & Exit Strategy for Intraday Trading | AbhishekXTrades | Pv1K3OwPIuc
Useful: YES

A. Key points
1. Nifty, 15-min chart.
2. Ignore the first candle (09:15-09:30).
3. Mark the highest high and lowest low of candles 2 and 3 (09:30-09:45). Range ready at 09:45.
4. Whichever side breaks first: enter on the running candle (do not wait for close).
5. SL = opposite side of the range.
6. Target / exit not given (risk-reward "later in the series").
7. Backtest sample (max move in favour): 70, fail, 114, 112, 147, break-even, 180, 130, small, 44, 117 points. Entries seen at 10:30 and 12:15 too.
8. Claim: about 1 wrong day in 5-6; 400-500 points in 3 days.

B. Rules
- R16.1 Second-third candle range breakout / intraday / Nifty (index, futures or options) / 15-min / Entry: first break of high or low of 09:30-09:45 range, on the running candle / Stop: opposite end of range / Exit: number not given (test EOD exit and fixed R multiples) / Conditions: skip 09:15-09:30 candle; first break only / Data: 15-min or 1-min Nifty / Testable: yes / Claim: ~83% direction correct; 100+ point moves common / Clarity: high

C. Forecasts: none.

D. Comment: A delayed opening-range breakout, simple to test and consistent with Video 1's 09:45 start. Weakness: the sample measures maximum favourable excursion, not realised profit; range width (SL) is not reported, so R:R is unknown.

---

## 1. Top 10 most promising rules
1. R8.1/R8.2 (V8) Weekly false-breakout fade with 15-min MSS: fully codable, clear stop, two targets, multi-market.
2. R16.1 (V16) 09:30-09:45 range breakout: simplest intraday rule here, exact times, easy to test on years of data.
3. R13.1 (V13) PCR + candle colour next-day direction: EOD data only, cheap to test.
4. R11.1 (V11) Batman with 4%/4% TP/SL: every parameter is numeric (delta, DTE, margin %).
5. R9.1 (V9) VIX/√365 expected-move band: a calibration tool usable by many other rules.
6. R1.2-R1.5 (V1) Time-of-day windows: turns into a filter that can improve any intraday setup.
7. R5.1/R5.2 (V5) EMA9/15 + VWAP 3-candle trigger (with corrected exit): fully mechanical.
8. R14.1 (V14) Small-cap growth screen: explicit thresholds for mcap, P/E, ROCE, growth.
9. R7.2 / R10.1 (V7, V10) Call-writer unwinding or roll-up: testable with intraday OI snapshots, logic is sound.
10. R12.1/R12.2 (V12) Covered call + put wheel on F&O stocks: concrete premium claims to verify over 2 years.

## 2. CSV

```csv
packet,video_id,title,rule,type,market,timeframe,entry,stop,exit,conditions,data_needed,testable,claim,clarity
"Packet_2026-12-03_14","-AHJGdaVYJ4","Market Timing Secrets For Nifty Option Trader","R1.1 No entries 09:15-09:20; observe only 09:20-09:45","intraday","Nifty options","intraday clock","none before 09:45","n/a","n/a","all days","1-min Nifty and option premiums","yes","fake breakouts concentrate 09:20-09:45","high"
"Packet_2026-12-03_14","-AHJGdaVYJ4","Market Timing Secrets For Nifty Option Trader","R1.2 Fresh option entries only 09:45-11:00","options","Nifty options","intraday","setup signal inside 09:45-11:00","pre-set SL (number not given)","target or SL; latest exit time number not given","none","1-min Nifty and option premiums","yes","best window of day","medium"
"Packet_2026-12-03_14","-AHJGdaVYJ4","Market Timing Secrets For Nifty Option Trader","R1.3 No fresh option buying 11:00-13:00","options","Nifty options","intraday","none","n/a","close morning scalps by 11:00","none","ATM premium decay per hour","yes","theta and low volume make it a loss zone","high"
"Packet_2026-12-03_14","-AHJGdaVYJ4","Market Timing Secrets For Nifty Option Trader","R1.4 Secondary entry window 13:00-14:00","options","Nifty options","intraday","setup signal aligned with Europe open and US futures","fixed SL (number not given)","before 14:00 or target","Europe open 12:30 or 13:30 IST depending on DST","1-min Nifty; DAX/FTSE; US futures","yes","FII flow active","medium"
"Packet_2026-12-03_14","-AHJGdaVYJ4","Market Timing Secrets For Nifty Option Trader","R1.5 Ignore 14:00-14:45 moves as trend; no entries after 14:45","intraday","Nifty","intraday","none after 14:45","n/a","square off all intraday","none","1-min Nifty","yes","square-off volatility","high"
"Packet_2026-12-03_14","-AHJGdaVYJ4","Market Timing Secrets For Nifty Option Trader","R1.6 Monday no trades 09:15-09:45","intraday","Nifty","intraday","after 09:45 only","n/a","n/a","Monday","Monday gap and first 30 min data","yes","weekend gap risk","high"
"Packet_2026-12-03_14","-AHJGdaVYJ4","Market Timing Secrets For Nifty Option Trader","R1.7 Expiry Tuesday avoid buying OTM options priced Rs 2-5","options","Nifty weekly options","expiry day","avoid","n/a","n/a","Tuesday expiry","expiry-day option tick data","yes","these go to zero most often","high"
"Packet_2026-12-03_14","-AHJGdaVYJ4","Market Timing Secrets For Nifty Option Trader","R1.8 Prefer trend-following on Wednesday and Thursday","intraday","Nifty","daily","confirmed breakout setups","fixed SL (number not given)","target or SL","Wed/Thu only","trend-day frequency by weekday","yes","cleanest trend days","medium"
"Packet_2026-12-03_14","-AHJGdaVYJ4","Market Timing Secrets For Nifty Option Trader","R1.9 Friday do not chase sudden afternoon moves; close intraday before weekend","intraday","Nifty","intraday","avoid Friday afternoon breakouts","n/a","close before weekend","Friday","intraday Friday data","yes","next-week positioning not trend","medium"
"Packet_2026-12-03_14","-AHJGdaVYJ4","Market Timing Secrets For Nifty Option Trader","R1.10 Risk 1-2% per trade; SL placed before entry; max 2-3 trades/day","other","any","any","size so SL = 1-2% of capital","pre-entry SL","SL or target","max 2-3 trades per day","trade log","partly","","high"
"Packet_2026-12-03_14","-xTuVKMaXgg","Nifty 50 Live scalp trading by the trade room (Mayank)","R2.1 Short on break of clear support","intraday","Nifty","1-min likely (number not given)","immediately on support break","high of breakout candle","40-50 points lower","support must be clear (undefined)","1-min Nifty","partly","","medium"
"Packet_2026-12-03_14","-xTuVKMaXgg","Nifty 50 Live scalp trading by the trade room (Mayank)","R2.2 Pullback long scalp","options","Nifty options","1-min","pullback candle after dip","low of entry candle","+10 option points","10 lots","1-min option premiums","partly","","medium"
"Packet_2026-12-03_14","-xTuVKMaXgg","Nifty 50 Live scalp trading by the trade room (Mayank)","R2.3 BankNifty hold 53900-54000 + bullish 1-min close = long","intraday","BankNifty","1-min","price above 53900 and bullish 1-min close","below 53900","about 54500","level valid that session only","1-min BankNifty","partly","","medium"
"Packet_2026-12-03_14","-xTuVKMaXgg","Nifty 50 Live scalp trading by the trade room (Mayank)","R2.4 Last minute of candle: enter only if candle closes in trade direction","intraday","any","any","on candle close in direction","per setup","per setup","none","intraday OHLC","yes","","high"
"Packet_2026-12-03_14","-xTuVKMaXgg","Nifty 50 Live scalp trading by the trade room (Mayank)","R2.5 Rising India VIX favours option buying","options","Nifty options","intraday","VIX change > 0 and rising","number not given","number not given","none","intraday India VIX","partly","rising VIX supports premium","low"
"Packet_2026-12-03_14","0T729ElXZ78","Most Intraday Traders Enter at the Worst Time","R3.1 VWAP bias: longs above VWAP, shorts below","intraday","stocks, index","5-min","direction filter only","number not given","number not given","none","5-min OHLCV","yes","","high"
"Packet_2026-12-03_14","0T729ElXZ78","Most Intraday Traders Enter at the Worst Time","R3.2 VWAP pullback + close back above EMA9 (analyst-built version)","intraday","stocks, index","5-min","touch VWAP then close above EMA9 (mirror short)","pullback low (not stated)","number not given","price on bias side of VWAP","5-min OHLCV","partly","","low"
"Packet_2026-12-03_14","0cWun7A4sUg","9 and 15 EMA strategy + VWAP Scalping strategy","R5.1 Long: 3-min VWAP bullish + 5-min EMA9/15 touching + 3-candle bullish pattern","intraday","index or stocks (number not given)","5-min with 3-min VWAP","close of candle 3 (close = high)","low of candle 3","trail on prior candle low break or 2-3 candle target","EMA gap <=0.1% and wick <=10% are suggested thresholds","3-min and 5-min OHLC; VWAP","yes","","medium"
"Packet_2026-12-03_14","0cWun7A4sUg","9 and 15 EMA strategy + VWAP Scalping strategy","R5.2 Short: mirror of R5.1","intraday","index or stocks (number not given)","5-min with 3-min VWAP","close of candle 3 (close = low)","high of candle 3","trail on prior candle high break or 2-3 candle target","as R5.1","3-min and 5-min OHLC; VWAP","yes","","medium"
"Packet_2026-12-03_14","2EP8PemsN-o","Nifty Next Week: BIG MOVE Ahead?","R6.1 Monday first 1h candle close above 25700 = long bias to 26000","positional","Nifty","1-hour","first hour close > 25700","below Friday low (implied)","26000 then ATH","date-specific level","1-hour Nifty","partly","","medium"
"Packet_2026-12-03_14","2EP8PemsN-o","Nifty Next Week: BIG MOVE Ahead?","R6.2 Cross 26000 with daily/1h bullish FVG = target ATH","positional","Nifty","daily or 1-hour","break of 26000 leaving bullish FVG","number not given","ATH","FVG = candle1 high < candle3 low","daily and 1-hour OHLC","yes","","medium"
"Packet_2026-12-03_14","2EP8PemsN-o","Nifty Next Week: BIG MOVE Ahead?","R6.3 Break of Friday low + bearish 1h FVG = 25346 then 25103","positional","Nifty","1-hour","break Friday low with bearish FVG","number not given","25346; 25103; weekly FVG","date-specific","1-hour and weekly OHLC","partly","","medium"
"Packet_2026-12-03_14","2EP8PemsN-o","Nifty Next Week: BIG MOVE Ahead?","R6.4 15-min AMD liquidity sweep then reclaim","intraday","Nifty, BankNifty, GIFT Nifty","15-min","after sweep of prior low and reclaim","number not given","number not given","none","15-min OHLC","partly","","low"
"Packet_2026-12-03_14","8uFt46S0UKo","Option Chain Analysis (Ganesh Sharma)","R7.1 Highest call OI strike = R1, second highest = R2","options","Nifty","intraday or EOD","map levels","n/a","n/a","read from writer side","OI by strike","yes","writers defend strikes","high"
"Packet_2026-12-03_14","8uFt46S0UKo","Option Chain Analysis (Ganesh Sharma)","R7.2 R1 call OI falling while R2 call OI rising = resistance shifts up","options","Nifty","intraday","long bias near R1 on writer roll-up","number not given","R2","threshold number not given","intraday OI snapshots by strike","yes","","medium"
"Packet_2026-12-03_14","Aq8_xZAFj0Q","King Of Swing Trading Strategy 2026","R8.1 Short: day trades above prev week high and closes back below + 15-min MSS down","swing","NSE F&O stocks, Nifty, Bitcoin","weekly + daily + 15-min","after MSS; next day 09:16 if already shifted","slightly above swept high","T1 1:1 partial then SL near entry; T2 prev week low","setup within days 1-4 of week; skip inside days","daily and 15-min OHLC","yes","resolves within 2-4 days","high"
"Packet_2026-12-03_14","Aq8_xZAFj0Q","King Of Swing Trading Strategy 2026","R8.2 Long: day trades below prev week low and closes back above + 15-min MSS up","swing","NSE F&O stocks, Nifty, Bitcoin","weekly + daily + 15-min","after MSS; next day 09:16 if already shifted","slightly below swept low","T1 1:1 partial then SL near entry; T2 prev week high","as R8.1","daily and 15-min OHLC","yes","resolves within 2-4 days","high"
"Packet_2026-12-03_14","Aq8_xZAFj0Q","King Of Swing Trading Strategy 2026","R8.3 Scan F&O list or Nifty 50/100/200 after 15:30","swing","NSE","daily","scan between 15:30 and 09:15","n/a","n/a","none","EOD data","yes","","high"
"Packet_2026-12-03_14","DlxwEbnS3L8","Expiry Special Strategy with 90%+ Accuracy","R9.1 VIX expected move: daily VIX/sqrt(365), weekly VIX/sqrt(52), monthly VIX/sqrt(12)","macro","Nifty","daily, weekly, monthly","n/a","n/a","n/a","sqrt(252) more standard","India VIX; Nifty spot","yes","market stays inside band","high"
"Packet_2026-12-03_14","DlxwEbnS3L8","Expiry Special Strategy with 90%+ Accuracy","R9.2 Expiry-day iron condor: short strikes outside VIX/sqrt(365) band, wings ~200 pts","options","Nifty weekly options","expiry day","09:15 on expiry","defined by wings (number not given)","hold to expiry","band from open spot and morning VIX","expiry-day option chain; VIX; closing spot","yes","90%+ accuracy; POP ~80%; +0.5% vs -12% max","high"
"Packet_2026-12-03_14","DlxwEbnS3L8","Expiry Special Strategy with 90%+ Accuracy","R9.3 Expiry-day short strangle on same strikes","options","Nifty weekly options","expiry day","09:15","number not given","expiry","unlimited risk","expiry-day option chain","yes","POP 64%; ~6% return","medium"
"Packet_2026-12-03_14","EHBAP49rtqU","OI & Change in Open Interest","R10.1 Call OI unwinding at resistance + put OI adding = upside","options","Nifty, BankNifty","intraday","long bias on negative call OI change at dominant strike","number not given","next big call OI strike","none","intraday change in OI by strike","yes","","medium"
"Packet_2026-12-03_14","EHBAP49rtqU","OI & Change in Open Interest","R10.2 Call and put OI adding at same strike = range/pin","options","Nifty, BankNifty","intraday","avoid directional","n/a","n/a","none","OI by strike","yes","pin around strike","medium"
"Packet_2026-12-03_14","EHBAP49rtqU","OI & Change in Open Interest","R10.3 Max put OI strike = floor","positional","Nifty, BankNifty","weekly","n/a","n/a","n/a","none","OI by strike; closing prices","yes","low chance of close below","high"
"Packet_2026-12-03_14","FZRFbOrI7ug","Batman Strategy With No Adjustment on Nifty","R11.1 Batman: each side buy 1x20 delta, sell 2x16 delta; DTE>=40; center profit 3-4%","options","Nifty monthly options","DTE >= 40","delta-based strikes tuned to ~4% center profit and POP >= 80%","4% of margin","4% of margin profit","no adjustments; breakevens ~+-7% per 30 days","historical option chain with deltas; margin","yes","1.5-sigma closes 80-85% of time; POP ~90%","high"
"Packet_2026-12-03_14","FZRFbOrI7ug","Batman Strategy With No Adjustment on Nifty","R11.2 Expiry-day variant earning 0.5-1% per expiry","options","Nifty","expiry day","number not given","number not given","number not given","details in other video","n/a","no","0.5-1% per expiry","low"
"Packet_2026-12-03_14","JlOBBqcC1Ms","Forget Nifty! P.C. Jain Reveals His Simple Money-Making Strategy","R12.1 Covered call: own shares, sell monthly OTM call","options","NSE F&O stocks","monthly","sell OTM call (example 170 call at Rs 5-6)","none","expire or assignment","strike distance number not given","stock prices; option premiums; dividends","yes","Rs 35-40 premium + Rs 10 dividend in 2 years","medium"
"Packet_2026-12-03_14","JlOBBqcC1Ms","Forget Nifty! P.C. Jain Reveals His Simple Money-Making Strategy","R12.2 After call-away sell OTM put to re-enter then resume calls","options","NSE F&O stocks","monthly","sell OTM put (example 140/145)","none","assignment or expiry","after shares called away","option premiums","yes","","medium"
"Packet_2026-12-03_14","JlOBBqcC1Ms","Forget Nifty! P.C. Jain Reveals His Simple Money-Making Strategy","R12.3 Sell far OTM monthly options at Rs 2-3","options","NSE F&O","monthly","sell at Rs 2-3 premium","none","expiry","none","option premium history","yes","about 80% win chance","low"
"Packet_2026-12-03_14","K7rnp29DDzE","Option Chain देख कर Accurate Option Buying","R13.1 PCR up + green day = buy calls next day; PCR down + red day = buy puts","options","Nifty","daily","at close per signal","number not given","next day (time not given)","PCR = put OI / call OI current weekly series","EOD PCR; Nifty daily OHLC","yes","PCR leads Nifty","high"
"Packet_2026-12-03_14","O4AsgNdu-9Y","How to Find Multibagger Stocks in India","R14.1 Screen: mcap Rs 500-5000 cr, PE<50, ROCE>15%, revenue growth>=25%, profit growth>20%, EBITDA growth>=20%, no SEBI action","investing","NSE/BSE","annual","buy screen passes","number not given","number not given","point-in-time fundamentals","fundamentals; SEBI orders","yes","produces multibaggers","high"
"Packet_2026-12-03_14","P86-fiM-ALc","How to Read Option Chain Volume & Open Interest (2026)","R15.1 OI and volume states: OI up+Vol up fresh; OI down+Vol up unwinding; Vol up+OI flat noise","options","Nifty","intraday","flag active strikes","n/a","n/a","size thresholds not given","intraday OI and volume by strike","yes","OI up + Vol up precedes movement","medium"
"Packet_2026-12-03_14","P86-fiM-ALc","How to Read Option Chain Volume & Open Interest (2026)","R15.2 OI falling at strike A and rising at B = move toward B","options","Nifty","intraday","bias toward B","number not given","number not given","none","intraday OI by strike","partly","","medium"
"Packet_2026-12-03_14","Pv1K3OwPIuc","Perfect Entry & Exit Strategy for Intraday Trading","R16.1 Skip 09:15 candle; trade first break of 09:30-09:45 high/low","intraday","Nifty","15-min","on running candle at first break","opposite end of range","number not given","first break only","15-min or 1-min Nifty","yes","~1 wrong day in 5-6; 100+ pt moves","high"
```

ALL VIDEOS DONE: 16
