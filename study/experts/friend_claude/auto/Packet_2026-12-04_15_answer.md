# Packet_2026-12-04_15 — Analysis (20 videos)

Notes on method: all 20 inputs are FILTERED TRANSCRIPTS (no Gemini notes in this packet). Numbers that look garbled are written as heard + "(transcript may be wrong)". Promotion, P&L boasts and generic advice are left out. "Number not given" = the speaker did not state it.

---

### Video 1: How to Catch BIG Moves With Volume Profile (Easy Setup) | The Trading Guy | NPSk0x2kk9k
Useful: YES

A. Key points
1. Fixed-range volume profile (TradingView, premium plan) shows volume per price; marks POC, Value Area High (VAH), Value Area Low (VAL) and high-volume nodes (histogram peaks).
2. Settings: value area volume = 70%; "extend right" ticked so the profile levels extend to the latest candle.
3. Anchoring rule A: draw the profile from a swing high to the candle that later breaks that swing high; extend the biggest volume node to the right as a future reaction level.
4. Anchoring rule B (uptrend): trend = HH + HL on the last 4 swing points. Draw the profile on the previous correction leg (swing high to swing low, the leg before the current pullback). Its nodes act as support for the current pullback.
5. Context timeframe in the example: 45-min. Entry timeframe: 5-min.
6. Confluence: the volume node should line up with a Fibonacci retracement level (Fib drawn from the upswing low to its high). Which Fib level: number not given.
7. Trigger: on 5-min the pullback shows as a mini downtrend (LH/LL); entry when a strong bullish candle closes above the most recent lower high (structure flip).
8. Stop: below the volume node. Target: minimum 1:2 RR, or the next 45-min swing point/zone (1:2 used in the example).
9. Claim: volume profile works on every timeframe, if anchored with context.

B. Rules
**V1-R1 – Prior-correction volume node + Fib + 5m structure-flip long**
- Type: swing/intraday | Market: any liquid chart (instrument in example not named) | Timeframe: 45m context, 5m entry
- Entry: long on 5m candle close above the most recent lower high of the pullback, while price is at a high-volume node of the profile drawn on the previous correction leg AND that node coincides with a Fib retracement level
- Stop: just below the volume node (buffer not given)
- Exit: fixed 1:2 RR, or next 45m swing high/zone
- Conditions: 45m uptrend = last 4 swings form HH + HL; value area 70%; Fib level number not given
- Data needed: intraday OHLCV (45m + 5m) to rebuild volume profile
- Testable: partly (node "major" and Fib level are subjective) | Claim: VP works on all timeframes | Clarity: medium

**V1-R2 – Swing-high-to-break range profile as future S/R**
- Type: other (level-building) | Market: any | Timeframe: any
- Entry: number not given (level = reaction zone)
- Stop: number not given
- Exit: number not given
- Conditions: profile anchored from a swing high to the first candle that breaks that high; extend highest-volume node right
- Data needed: OHLCV with volume
- Testable: partly (measure reaction rate at extended nodes vs random levels) | Claim: price reacts at the extended node | Clarity: medium

C. Forecasts to track: none.

D. Comment: The anchoring rule (profile on the previous correction leg, not a random range) is specific and codable, which is unusual for VP videos. Weakness: Fib level and "major node" are left open, and the examples are hand-picked chart replays.

---

### Video 2: Delta Neutral Option Trading Strategy | Algo Based Option Selling in Share Market | Pushkar Raj Thakur | Ozt3N6VIOhg
Useful: PARTLY

A. Key points
1. Example: BankNifty expiry day, single 149-pt (~150) candle; argues scalping buyers get many stop-losses.
2. Basic structure: at a fixed time (example 9:20, after the 9:20 candle closes) sell ATM call + ATM put of the same strike (example 51,500 with spot ~51,450). ATM delta ~0.5.
3. Stop is on combined premium, not on each leg (e.g., sold 100 + 100 = 200 combined; one leg at 150 and other at 50 = still 200, do nothing).
4. Adjustment trigger: combined premium moves 15% against (200 → 230); then the algo re-adjusts (exact adjustment logic not disclosed, "Python code").
5. Same 15% step is used on the profit side: when combined premium falls 15%, strikes are shifted farther to lock profit.
6. Max loss stated as ₹1,250 per lot; also "SL defined at 1" (unit unclear, transcript may be wrong).
7. Strike distance vs time: far from expiry, sell farther OTM for the same premium; on expiry day you are selling near ATM.
8. Template start time heard as "9 ..." / deployed "9:22"; exit heard as "31 प" (probably 3:1x pm; transcript may be wrong).
9. Breakeven in example: no profit if BankNifty below 51,100 at expiry.

B. Rules
**V2-R1 – ATM short straddle with 15% combined-premium adjustment**
- Type: options | Market: BankNifty weekly options (expiry day example) | Timeframe: intraday
- Entry: ~9:20–9:22 sell ATM CE + ATM PE, same strike, equal qty
- Stop: adjust when combined premium rises 15%; max loss ₹1,250 per lot (as heard, transcript may be wrong)
- Exit: on 15% fall in combined premium shift strikes farther (trail); time exit ~3:1x pm (transcript may be wrong)
- Conditions: no per-leg stop; adjustment method not disclosed
- Data needed: 1-min option premiums for ATM strikes, expiry calendar
- Testable: partly (entry/stop step codable, adjustment logic unknown) | Claim: earns most when market stays in range on expiry day | Clarity: medium-low

**V2-R2 – Sell distance scales with days to expiry**
- Type: options | Market: index options | Timeframe: weekly cycle
- Entry: for a fixed target premium, choose a farther OTM strike when DTE is larger, nearer ATM on expiry day
- Stop: number not given
- Exit: number not given
- Conditions: premium target number not given
- Data needed: option chain history by DTE
- Testable: partly | Claim: none | Clarity: medium

C. Forecasts to track: none.

D. Comment: The 15% combined-premium step for both stop and trail is the only concrete, testable part. Big weakness: BankNifty weekly expiries were discontinued (Nov 2024), so the example is outdated; the real adjustment logic is hidden behind the algo product.

---

### Video 3: (title not given) | (channel not given) | QWG-taeiTcc
Useful: YES

A. Key points
1. Trigger: market falling hard (war/global news) and India VIX very high; trade put on 23 March near close (year not given).
2. Spot Nifty 22,486. Sold Dec expiry (29 Dec, ~9 months out): 19,000 PE at ₹281 and 27,000 CE at ₹300, 2 lots each.
3. Strikes = ~15.5% below and ~20% above spot (my calculation).
4. Breakevens 18,417 and 27,580 (~9,000-pt range). Check: 281+300 = 581; 19,000−581 = 18,419 and 27,000+581 = 27,581, consistent.
5. Margin ₹5.21 lakh; can be cut by buying weekly OTM options as hedges.
6. IV on trade day: put side 22.7, call side 15.3.
7. Next day ~9:10–9:30 the trade showed ~1% return on margin; later ~2% as VIX fell and margin requirement dropped.
8. Reason for "2 lots each" promised for later (not given).

B. Rules
**V3-R1 – VIX-spike long-dated far-OTM short strangle**
- Type: options | Market: Nifty long-dated monthly options | Timeframe: positional (~9 months)
- Entry: after a sharp fall with India VIX elevated (threshold number not given), near close sell PE ~15% below spot and CE ~20% above spot, each with premium ~₹280–300, equal lots
- Stop: number not given
- Exit: number not given (tracks % return on margin; IV crush as VIX normalises)
- Conditions: VIX high vs recent history; IV put ~22.7, call ~15.3 at entry
- Data needed: India VIX daily, long-dated Nifty option prices (illiquid, may need modelled prices), SPAN margin history
- Testable: partly | Claim: ~1% return on ₹5.21L margin after 1 day, ~2% later; breakevens 18,417/27,580 | Clarity: medium

C. Forecasts to track: none (trade outcome by 29 Dec expiry, year not given).

D. Comment: Selling far-OTM, long-dated options only when VIX spikes is a sensible regime filter (sell vol when it is expensive). Weakness: no stop, no exit, no VIX threshold; the early "1–2%" is mark-to-market from IV falling, not realised profit, and long-dated Nifty options have wide spreads.

---

### Video 4: VWAP Trading Strategy in Hindi | Bank Nifty Intraday Strategy 2026 | Professional Trading System | Ecom Udaan
Useful: YES

A. Key points
1. Two timeframes: 15-min for trend (price above/below 15m VWAP), 5-min for entry.
2. Trend shortcut: if the first 15-min candle closes below VWAP, downtrend is confirmed for the day (example 19 Feb); above = uptrend.
3. Long (all 5 conditions): (1) price above 15m VWAP; (2)+(3) pullback to VWAP or lower band 1 on 5m and rejection candle forms there; (4) rejection candle is bullish engulfing or hammer with volume above average volume; (5) entry when price goes above the 5m confirmation candle after the rejection.
4. Stop: 5–10 points below the entry/rejection candle (heard as "510", means 5–10).
5. Targets: 50% at upper band 1, remaining 50% at upper band 2, or trail the rest.
6. Short = mirror: below 15m VWAP, rejection at VWAP or upper band 1, stop 5–10 pts above, T1 lower band 1 (50%), T2 lower band 2 (50%).
7. Minimum RR 1:2; skip the trade if 1:2 is not achievable.
8. Time filters: no trades in first 15 minutes; none 12:00–13:00; none 30 min before to 30 min after RBI policy, Union Budget, FOMC, GDP data, or the stock's results.
9. Risk: max 1% per trade; qty = ₹ risk / SL points (₹1,000 / 40 pts = 25 qty); max 3 SLs or 3% loss per day (kill switch); weekly max ₹10,000 on ₹1 lakh; after any loss, 30-min break.
10. Claim: one example gave ~350 points; "90% traders don't know this".
11. Homework: mark valid/fake VWAP bounces over the last 10 days; paper trade first.

B. Rules
**V4-R1 – VWAP / lower-band-1 rejection long**
- Type: intraday | Market: Nifty, BankNifty, high-volume stocks | Timeframe: 15m trend, 5m entry
- Entry: buy above high of the 5m confirmation candle after a bullish engulfing/hammer rejection at VWAP or lower band 1
- Stop: 5–10 points below the rejection/entry candle
- Exit: 50% at upper band 1, 50% at upper band 2 (or trail)
- Conditions: price above 15m VWAP (or first 15m candle closed above VWAP); rejection candle volume > average volume (average length not given); RR ≥ 1:2; no trade 9:15–9:30, 12:00–13:00, ±30 min of major events/results; band multipliers not given
- Data needed: 5m and 15m OHLCV, VWAP with std-dev bands, event calendar
- Testable: yes | Claim: high-probability setup; 350-pt example | Clarity: high

**V4-R2 – VWAP / upper-band-1 rejection short (mirror)**
- Type: intraday | Market: Nifty, BankNifty, high-volume stocks | Timeframe: 15m trend, 5m entry
- Entry: sell below the 5m confirmation candle after bearish rejection at VWAP or upper band 1
- Stop: 5–10 points above the rejection/confirmation candle
- Exit: 50% at lower band 1, 50% at lower band 2 (or trail)
- Conditions: price below 15m VWAP; volume spike on rejection candle; same time/event filters; RR ≥ 1:2
- Data needed: same as R1
- Testable: yes | Claim: none extra | Clarity: high

**V4-R3 – Position sizing and loss limits**
- Type: other (risk) | Market: any | Timeframe: intraday
- Entry: qty = (1% of capital) / SL points
- Stop: daily kill switch after 3 SLs or 3% loss; weekly cap ₹10,000 on ₹1L (10%)
- Exit: 30-min pause after any loss
- Conditions: none
- Data needed: trade log
- Testable: yes (overlay on any strategy backtest) | Claim: 10 straight losses still leaves ~90% capital | Clarity: high

C. Forecasts to track: none.

D. Comment: Most complete rule set in the packet: trend filter, trigger, volume filter, time/event blackouts, scaling out and sizing. Weakness: band multipliers and average-volume length are not given, and a 5–10 pt Nifty stop is very tight vs noise; title says BankNifty but examples are Nifty.

---

### Video 5: ETF Swing Trading Strategy 2026 | Market Analysis, Entry & Exit Rules | Hindi | Dr. Manoj singh | SdoXmDaZZ-g
Useful: NO — only generic "sell when market rises, buy dips, use a strategy"; no ETF, level, entry or exit rule given in the transcript.

---

### Video 6: Master VWAP Trading Strategy In Under 10 Minutes | Tom Crown | SeqVUNanFeY
Useful: PARTLY

A. Key points
1. VWAP = sum(typical price × volume) / sum(volume); unlike SMA it weights by volume.
2. Price above VWAP = bullish, below = bearish; VWAP acts as dynamic S/R.
3. Use VWAP only as confluence, never alone.
4. Long: old resistance broken, price returns to it, VWAP lines up with it → buy order there; stop below VWAP; target resistance levels above.
5. Short: new lower low (downtrend), price below VWAP; resistance zone where horizontal + 0.5 Fib + VWAP align → sell limit there, or wait for a candle pattern; example: equal highs swept with a long wick, enter at candle close, stop just above, target supports below.
6. Anchor period setting (session / weekly / monthly VWAP). A monthly VWAP tested as support several times weakens and finally breaks; afterwards it is expected to hold as resistance.
7. Example with session VWAP + Fib + support: enter on bullish hammer or next bullish close, stop below.
8. Structure flip example: prior bullish, then LH/LL; old VWAP support becomes resistance; sell on break of most recent swing low, stop above recent highs.

B. Rules
**V6-R1 – Broken resistance retest + VWAP confluence long**
- Type: intraday/swing | Market: any | Timeframe: number not given
- Entry: buy limit at retest of broken resistance (now support) when VWAP sits at that level
- Stop: below VWAP (buffer not given)
- Exit: next resistance level above
- Conditions: price above VWAP
- Data needed: OHLCV, VWAP
- Testable: partly (S/R levels subjective) | Claim: none | Clarity: medium

**V6-R2 – Triple-confluence short (horizontal + 0.5 Fib + VWAP)**
- Type: intraday/swing | Market: any | Timeframe: number not given
- Entry: sell limit at zone, or sell on candle close after a long-wick sweep of equal highs
- Stop: just above the sweep wick/high
- Exit: next support levels below
- Conditions: new lower low made; price below VWAP; Fib 0.5 of the last down-leg in the zone
- Data needed: OHLCV, VWAP, Fib calc
- Testable: partly | Claim: none | Clarity: medium

**V6-R3 – Anchored VWAP flip after repeated tests**
- Type: swing | Market: any | Timeframe: number not given (monthly anchor)
- Entry: after monthly VWAP (tested as support multiple times) breaks, short on retest from below; or short on break of most recent swing low after a bullish-to-bearish structure flip
- Stop: above recent swing highs
- Exit: lower levels (number not given)
- Conditions: number of prior tests not given
- Data needed: OHLCV, anchored VWAP
- Testable: partly | Claim: repeated tests weaken a level | Clarity: low-medium

C. Forecasts to track: none.

D. Comment: The "repeated tests weaken the VWAP until it flips" idea and the anchor-period choice are the useful bits. Weakness: no timeframe, no RR numbers; confluence trading as shown is mostly discretionary.

---

### Video 7: The DARK Secret of ORB Trading (Nobody Tells You This) | Jesse Rogers | Casper Trading | Ub_dil32xZY
Useful: YES

A. Key points
1. Classic ORB: high/low of the first 15-min candle; break above = long, break below = short.
2. Compared 5-min ORB (faster entry), 15-min, 30-min; claim: 15-min is most profitable long term and gives the most realistic stop-to-target ratio.
3. Common execution shown: mark 15m OR, drop to 5m, enter on 5m close beyond OR, stop at breakout candle or other side of OR, fixed 2:1 target.
4. Fakeout filter: swing high/low = candle with a higher high (lower low) than the candles on both sides. If a clean, obvious liquidity pool sits just outside the OR, the first breakout is likely a fakeout; skip it.
5. Value-area tool: on 5m chart, fixed-range volume profile over the first three 5m candles (9:30–9:45 ET). Row size 1 for Nasdaq (NQ), 10 for ES; volume = total; value area 70%; mark VAH, VAL, POC.
6. Setup A (fakeout reversal): after a break of OR high/low, wait for a 5m candle to close back inside the value area; trade the opposite way; stop just beyond that candle; target opposing liquidity or the other side of the OR. Example ~5:1 RR.
7. Setup B (continuation): any 5m candle after the first three that closes outside the value-area box; enter in that direction; stop 2 ticks beyond POC; target fixed 2R.
8. A sweep of a low followed by an aggressive move up inside the OR = sign the move continues (liquidity already taken).

B. Rules
**V7-R1 – Classic 15m ORB baseline**
- Type: intraday | Market: US index futures (NQ, ES) | Timeframe: 15m range, 5m execution
- Entry: 5m close above OR high (long) / below OR low (short)
- Stop: breakout candle extreme or opposite side of OR
- Exit: fixed 2R
- Conditions: OR = 9:30–9:45 ET
- Data needed: 5m OHLC NQ/ES
- Testable: yes | Claim: 15m ORB is most profitable vs 5m/30m long term | Clarity: high

**V7-R2 – Liquidity-outside-range fakeout filter**
- Type: intraday | Market: NQ, ES | Timeframe: 15m/5m
- Entry: skip first breakout when a clean 3-bar swing high/low sits just outside the OR
- Stop: n/a
- Exit: n/a
- Conditions: distance that counts as "right outside" not given
- Data needed: 5m OHLC
- Testable: yes (needs a distance parameter) | Claim: such breakouts are usually fakeouts | Clarity: medium

**V7-R3 – Opening value-area re-entry reversal**
- Type: intraday | Market: NQ, ES | Timeframe: 5m
- Entry: after price breaks OR high/low, first 5m candle that closes back inside the value area (from first three 5m candles) → enter opposite to the breakout
- Stop: just beyond that candle's high (short) / low (long)
- Exit: opposite side of the OR or nearby opposing liquidity
- Conditions: VA 70%; row size 1 (NQ) / 10 (ES)
- Data needed: 1m or tick volume to build the profile; 5m OHLC
- Testable: yes | Claim: avoids fakeouts and gives larger RR (example ~5:1) | Clarity: high

**V7-R4 – Opening value-area breakout continuation**
- Type: intraday | Market: NQ, ES | Timeframe: 5m
- Entry: any 5m candle after the first three closes outside VAH/VAL → enter in that direction
- Stop: 2 ticks beyond POC
- Exit: fixed 2R (target distance = 2 × stop distance)
- Conditions: VA from first three 5m candles
- Data needed: same as R3
- Testable: yes | Claim: none numeric | Clarity: high

C. Forecasts to track: none.

D. Comment: Using the value area of the first 15 minutes instead of the raw OR high/low is a real, codable twist, and both setups have exact stops and targets. Weakness: R3 and R4 can fire on the same day in opposite directions (no priority rule), and "obvious liquidity" needs a distance threshold.

---

### Video 8: Nifty Still In Correction || Next Move ?🔷🔶 || Spsingh | Elliott Wave Institute | UgKJo_6N4JI
Useful: PARTLY

A. Key points
1. Current Nifty rally from bottom ≈ 18%, ≈ 3,800 points (said "₹3800", means points).
2. Speaker reads the rally as corrective; claims 80% chance of strong rejection at the current supply zone/resistance.
3. Bias: look for short setups until that level breaks (level number not given).

B. Rules
**V8-R1 – Short below supply after a corrective rally**
- Type: positional/macro | Market: Nifty | Timeframe: number not given
- Entry: short on a downside setup at the supply zone (setup not defined)
- Stop: above the level (number not given)
- Exit: number not given
- Conditions: rally counted as corrective (Elliott count not shown)
- Data needed: Nifty daily
- Testable: no | Claim: 80% chance of rejection | Clarity: low

C. Forecasts to track
- Nifty to face rejection at current resistance after ~18% rally; short bias until level breaks. Time frame not given; track from packet date 2026-12-04.

D. Comment: Only a directional opinion with a confidence number; no level, count or trigger in the transcript. The 80% figure is not checkable without a defined invalidation level.

---

### Video 9: Daily Bias Strategy : Which Day to Take Buy or Sell Trades? | Trading For Beginners | Neeraj joshi | VAZXz_ieec4
Useful: YES

A. Key points
1. To set today's bias, look at the two previous daily candles: mark high and low of the day-before-yesterday (D-2).
2. If yesterday (D-1) closed below D-2 = bearish close → bias bearish today. (Speaker says "below the previous candle"; whether it means below D-2 low or below D-2 close is ambiguous.) Above = bullish.
3. Sweep rule: if D-1 trades above D-2 high but closes back inside D-2 range → stops taken → higher chance of a fall today. Mirror for lows; example next day was a big green candle of ~2,000 points (instrument appears to be BTC).
4. On 1H chart a daily candle = 24 candles (24h market, so crypto).
5. Method 2: global day has 3 sessions (Asia/Sydney, London, New York). Mark London session high; if NY session sweeps it (stops hit) and reverses, go short. Mirror for lows. Can execute on 5m/15m. Session times not given.

B. Rules
**V9-R1 – Close-vs-prior-range daily bias**
- Type: intraday (bias) | Market: BTC/crypto, applicable to indices | Timeframe: daily bias, intraday execution
- Entry: trade only in bias direction (entry trigger not given)
- Stop: number not given
- Exit: number not given
- Conditions: D-1 close below D-2 low → bearish; above D-2 high → bullish; inside → no rule given
- Data needed: daily OHLC
- Testable: yes (measure next-day direction hit rate) | Claim: bias direction more likely | Clarity: medium

**V9-R2 – Daily sweep-and-reclaim bias**
- Type: intraday/swing | Market: BTC, indices | Timeframe: daily
- Entry: bias short today if D-1 high > D-2 high and D-1 close inside D-2 range; bias long if D-1 low < D-2 low and close inside
- Stop: number not given (logical: beyond D-1 sweep extreme)
- Exit: number not given
- Conditions: none extra
- Data needed: daily OHLC
- Testable: yes | Claim: next day likely moves opposite to the sweep (example ~2,000-pt green day) | Clarity: high

**V9-R3 – London-high sweep in NY session short (mirror long)**
- Type: intraday | Market: BTC, gold, global indices | Timeframe: 5m/15m
- Entry: short after NY session trades above London session high then reverses (reversal trigger not given)
- Stop: number not given
- Exit: number not given
- Conditions: session hours not given
- Data needed: 5m data with session timestamps
- Testable: partly | Claim: none numeric | Clarity: medium

C. Forecasts to track: none.

D. Comment: R2 is a clean daily "failed breakout" bias rule that can be tested on decades of data. Weakness: no entry/stop/target for the day itself, and R1's "closed below" is ambiguous.

---

### Video 10: NIFTY TRADING PROFIT ₹38,000 | DHANTERAS SPECIAL 🪔 POWER OF VWAP STRATEGY | Prajwaltrades01 | VrPJpkeUtXs
Useful: PARTLY

A. Key points
1. Daily line chart (closes only) to find resistance: Nifty 24,800.
2. 5-min chart: checked RSI divergence but chose not to use it (market "trapping sellers").
3. Plan: wait for a pullback into Fib 0.3–0.6 zone (also says 0.5), then enter only on a 5-min VWAP breakout inside that zone. Entry taken near Fib 0.3.
4. Target: 24,800 (resistance); "not 100%".
5. Expected either gap-down or open higher then fall before entry.

B. Rules
**V10-R1 – Fib 0.3–0.6 pullback + 5m VWAP breakout long**
- Type: intraday | Market: Nifty | Timeframe: daily line chart for levels, 5m entry
- Entry: long on 5m breakout above VWAP while price is in the 0.3–0.6 Fib retracement zone (Fib anchors not given)
- Stop: number not given
- Exit: daily resistance (example 24,800)
- Conditions: no trade outside the Fib zone
- Data needed: Nifty 5m OHLCV, daily closes
- Testable: partly | Claim: none numeric | Clarity: low

C. Forecasts to track
- Nifty can reach 24,800 (stated "in future"); video date not given (Dhanteras day); likely already stale.

D. Comment: Using a line chart of closes for resistance and a VWAP-cross trigger only inside a Fib zone is a reasonable filter. Weakness: no stop, no Fib anchors, single example.

---

### Video 11: Easy Trading Strategy for Beginners in 2026 | Perfect for Students & Job Holders. | The Trading School | W5Irol-rTsU
Useful: YES

A. Key points
1. "Candle range trading": candle high = selling pressure, low = buying pressure.
2. Short: candle 2's upper wick goes above candle 1's high, but candle 2 closes back inside candle 1's range (any colour) → price likely travels to candle 1's low.
3. Long: candle 2's lower wick breaks candle 1's low, closes back inside → price likely travels to candle 1's high.
4. Invalid: candle 2 closes beyond candle 1's high/low (range broken); or candle 2 does not breach either side.
5. Stop: at candle 2's wick extreme, but only acted on if a candle closes beyond it (close-based stop).
6. Works best when candle 1 is long-bodied. Timeframe not given.
7. Claim: 80–90% accuracy (speaker refuses to commit to a number, then says 80–90%).

B. Rules
**V11-R1 – Failed high-break short to candle-1 low**
- Type: intraday/swing | Market: any | Timeframe: number not given
- Entry: short at candle 2 close when its high > candle 1 high and its close < candle 1 high (and > candle 1 low)
- Stop: candle 2 high, triggered only on a candle close above it
- Exit: candle 1 low
- Conditions: candle 1 long body preferred (size number not given)
- Data needed: OHLC any timeframe
- Testable: yes | Claim: 80–90% accuracy | Clarity: high

**V11-R2 – Failed low-break long to candle-1 high**
- Type: intraday/swing | Market: any | Timeframe: number not given
- Entry: long at candle 2 close when its low < candle 1 low and close back inside candle 1 range
- Stop: candle 2 low, close-based
- Exit: candle 1 high
- Conditions: same
- Data needed: OHLC
- Testable: yes | Claim: 80–90% accuracy | Clarity: high

C. Forecasts to track: none.

D. Comment: Fully mechanical two-candle sweep pattern, the same logic as V9-R2 at candle level; easy to test across timeframes. Weakness: high hit-rate claims on such patterns often come with poor RR (target can be closer than a close-based stop); test expectancy, not just accuracy.

---

### Video 12: Most Powerful VWAP Strategy for Nifty Intraday | 70% Success Rate | Step-by-Step Tutorial | Trading With Sidhant | WM7QEwFMNJs
Useful: PARTLY

A. Key points
1. Claim: market is sideways ~70% of the time, so the setup is usable 7 days out of 10 (also says "99% of the time market doesn't trend", contradictory).
2. Use only Nifty futures chart (index has no volume).
3. 5-min chart; VWAP source HLC3; enable band multipliers 2 and 3 (std-dev bands).
4. Example: VWAP ~24,703 on 14 Aug; claim expiry settles near that day's VWAP.
5. Setup: on a sideways day, when price touches the 3rd std-dev band and an opposite-colour candle forms → enter back toward VWAP; stop beyond the 3rd std-dev band.
6. Exit: 50% at VWAP, 50% at the next std-dev band.
7. Risk 2–5% of capital per trade.
8. How to know a day will be sideways: promised (based on "opening" and "high"), not explained in transcript.
9. 1-min tested, 5-min preferred.

B. Rules
**V12-R1 – VWAP 3rd-std-dev fade on range days**
- Type: intraday | Market: Nifty futures | Timeframe: 5m
- Entry: at touch of ±3 SD band, enter opposite on the first opposite-colour candle
- Stop: beyond the 3rd SD band (buffer not given)
- Exit: 50% at VWAP, 50% at next SD band
- Conditions: sideways-day filter (not given); risk 2–5% per trade
- Data needed: Nifty futures 5m OHLCV, VWAP HLC3 with SD bands
- Testable: partly (needs a range-day filter) | Claim: 70% success rate; market sideways 70% of time | Clarity: medium

**V12-R2 – Expiry settles near VWAP**
- Type: other | Market: Nifty | Timeframe: expiry day
- Entry: number not given
- Stop: number not given
- Exit: number not given
- Conditions: none
- Data needed: daily VWAP and expiry settlement prices
- Testable: yes | Claim: expiry close stays close to day's VWAP | Clarity: low

C. Forecasts to track: none.

D. Comment: The 3-SD mean-reversion counterpart to V4's trend setup is useful for testing both together. Weakness: the key range-day filter is missing, 2–5% risk per trade is very high, and the 70%/99% numbers contradict each other.

---

### Video 13: Scalping Trading MASTERCLASS in Trading | Scalping Trading Strategy | Neeraj Joshi Hindi | YEswhH1-5Jo
Useful: PARTLY

A. Key points
1. Scalping = holding seconds to a few minutes.
2. Strategy 1: EMA 5 and EMA 20. Buy when EMA 5 crosses above EMA 20; sell when it crosses below.
3. Volume filter: add volume with its moving average; take signals when volume is around/above its MA (MA length not given).
4. Strategy 2: dots above candles = sell signal (indicator appears to be Parabolic SAR; settings not given).
5. Time stop: if target or SL is not hit within 10 minutes, exit.
6. Keep SL and target small (numbers not given); example of 2% profit within 1 minute.
7. Use bracket/robo orders (entry + SL + target together) due to slippage.

B. Rules
**V13-R1 – EMA 5/20 cross scalp with volume filter and 10-min time stop**
- Type: intraday | Market: any liquid | Timeframe: number not given (scalping)
- Entry: long on EMA5 cross above EMA20, short on cross below
- Stop: number not given (small)
- Exit: small target (number not given) or time exit at 10 minutes
- Conditions: volume ≥ volume MA (length not given)
- Data needed: 1m/3m OHLCV
- Testable: yes (needs target/stop parameters) | Claim: none numeric | Clarity: medium

C. Forecasts to track: none.

D. Comment: The 10-minute time stop is the only non-generic element and is worth testing as an overlay. EMA crossovers on scalping timeframes are well known to whipsaw; costs will dominate.

---

### Video 14: 3 दिसंबर 2026 – कल कैसा रहेगा शेयर बाजार? by Prakash Gaba | Prakash Gaba | _plKqfFgCu0
Useful: NO — only says weekly made a high but couldn't sustain, last week's close 25,607, and that he checks 75-min and 15-min charts; no levels, rules or forecast in the transcript.

---

### Video 15: ONGC Full Company Analysis | Business Model, Financials, Valuation & Future Growth | EquityPro | EQUITYPRO | b1XOBmbB6FM
Useful: YES (investing)

A. Key points
1. Value chain: upstream (explore/produce), midstream (transport/store), downstream (refine/market). Crude up = upstream profit up; downstream input cost up, margins squeezed unless passed through.
2. ONGC: ~82.5–85% of consolidated revenue from downstream (because HPCL and MRPL are consolidated), ~14% India E&P, ~3.4% petchem + overseas E&P; but ~60% of profit from upstream.
3. FY26 consolidated revenue ₹6.6 lakh crore (flat since FY2x); FY26 group capex ₹61,000 cr; FY25 capex ₹83,000 cr with operating cash flow heard as ~₹900 cr (transcript may be wrong).
4. Production heard as "15 40 MMTOE" FY26 (transcript may be wrong); reserves ~800 MMTOE (780 → 793 FY24–FY26); said reserves ≈ 16x annual production (inconsistent with ~40 MMTOE output, transcript may be wrong).
5. Reserve replacement ratio 0.83 (<1) → reserves shrinking over time; production falling continuously.
6. Growth sources: Western offshore redevelopment (Mumbai High), frontier exploration (Andaman, Mahanadi, ultra-deep water), ONGC Videsh.
7. APM gas price = 10% of Indian crude basket, with FY26 ceiling $6.75/MMBtu and floor $4/MMBtu; caps upside from higher crude. New-well/deep-water gas priced differently.
8. EBITDA fell ~12% and PAT ~31% in a recent year, then recovered (year labels garbled, transcript may be wrong).
9. ROCE 18% (FY2x) → 13.5% FY26; cash flows rising but capital efficiency falling.
10. Peer (Oil India): revenue ₹37,000 cr; EBITDA margin 34.63% vs ONGC 17.1%; ROCE 11.4% vs ONGC 13.5%; ONGC D/E slightly higher.
11. Shareholding FY2x→FY26: promoter stable; FII 7.11% → 7.97%; DII 19.9% → 19.3%; public 3.76% → 3.50%. FII buying despite rupee depreciation read as positive.
12. Governance flag: from 28 Mar 2026 independent director vacancies caused audit committee quorum issues (per FY26 annual report).

B. Rules
**V15-R1 – E&P reserve replacement filter**
- Type: investing | Market: Indian E&P stocks (ONGC, Oil India) | Timeframe: annual
- Entry: prefer when reserve replacement ratio ≥ 1
- Stop: n/a
- Exit: reduce if RRR stays < 1 (ONGC 0.83) and production keeps falling
- Conditions: reserve and production data from annual reports
- Data needed: reserves (MMTOE), production, RRR by year
- Testable: partly (few companies, annual data) | Claim: RRR < 1 hurts long-term value | Clarity: medium

**V15-R2 – Crude sensitivity by segment mix**
- Type: macro/investing | Market: Indian oil & gas | Timeframe: quarterly
- Entry: on crude rallies favour upstream-heavy profit (ONGC upstream ~60% of profit, Oil India); avoid OMC/refiners unless pass-through is allowed
- Stop: n/a
- Exit: n/a
- Conditions: APM gas cap $6.75/MMBtu limits gas-side benefit
- Data needed: Brent/Indian basket, segment EBIT, gas price notifications
- Testable: partly | Claim: upstream profit rises with crude, downstream margins fall | Clarity: medium

**V15-R3 – Capex efficiency check (capex vs OCF vs ROCE)**
- Type: investing | Market: capital-intensive stocks | Timeframe: annual
- Entry: caution when capex rises while ROCE falls (ONGC ROCE 18% → 13.5%) and OCF lags capex
- Stop: n/a
- Exit: n/a
- Conditions: compare 3–5 years
- Data needed: capex, OCF, ROCE history
- Testable: partly | Claim: none | Clarity: medium

C. Forecasts to track: none explicit (growth depends on Mumbai High redevelopment and exploration success).

D. Comment: Good qualitative framework: revenue mix ≠ profit mix, and reserve replacement < 1 is a slow-burning negative. Several numbers (production, OCF, year labels) are clearly garbled; verify against the FY26 annual report before use.

---

### Video 16: Futures Trading Strategy | Powerful Future Setup that Never Fails | Nifty Futures Trading Strategies | IBBM Academy | b4VpxcuniFA
Useful: PARTLY (claims only, rules not disclosed)

A. Key points
1. "TTFT" system run on two timeframe sets: "45-15" (45-min/15-min) and "1 day 1 hour".
2. Products: MCX gold, crude oil, Dow Jones, BTC (and Indian/intl variants).
3. Claim: Feb 2026 = 2,441 points; March (partial) = 148 points.
4. Claim: running 1 lot on 45-15 and 1 lot on 1D-1H in parallel balances drawdowns; no negative quarter since 2024 (example quarter +154 points).
5. Suggests synthetic futures (built from options) because futures costs are rising.
6. Actual entry/exit rules: not given (behind app/course).

B. Rules
**V16-R1 – Two-timeframe parallel deployment (undisclosed TTFT)**
- Type: futures | Market: MCX gold, crude, Dow Jones, BTC | Timeframe: 45m/15m and 1D/1H
- Entry: number not given (rules not disclosed)
- Stop: number not given
- Exit: number not given
- Conditions: 1 lot on each timeframe set in parallel
- Data needed: their trade-by-trade logs (said available in app)
- Testable: no | Claim: no negative quarter when both sets combined since 2024; Feb 2026 +2,441 pts | Clarity: low

C. Forecasts to track: none.

D. Comment: The only reusable idea is running the same system on two uncorrelated timeframe pairs to smooth equity. Nothing else is verifiable; "never fails" is marketing.

---

### Video 17: Option Chain से Support & Resistance कैसे निकालें? | Nitin Murarka Nifty ke Nishanebaaz | cotueWLn-yg
Useful: YES

A. Key points
1. Expiries (as stated): Nifty weekly every Tuesday; BankNifty monthly; Sensex weekly.
2. OI = open positions; COI = change in OI today.
3. Highest call OI strike = resistance; highest put OI strike = support. Example: spot 24,200, max call OI 24,500, max put OI 24,000, 3 days to expiry.
4. Don't buy OTM calls/puts at those wall strikes; sellers (speaker assumes FIs) hold them and they usually decay.
5. Also mentions "23,400 immediate resistance" while spot is 24,200 (illogical; likely 24,400, transcript may be wrong).
6. Total OI balance: calls ~50%, puts ~49% → range-bound expiry expected, both sides decay; option buyers should avoid overnight carry. Expected expiry range heard as "1000 points up and 100–200 down" from 24,200 (likely 100 up, transcript may be wrong).
7. Intraday: use COI. Carry-forward/weekly trades: use both OI and COI.
8. PCR = put OI / call OI. Example intraday COI: puts 60%, calls 39% → PCR > 1 → bullish bias → trade calls.
9. Live: watch whether new OI bars build more on puts or calls from the opening point; more put writing = market biased up.

B. Rules
**V17-R1 – OI walls as weekly range**
- Type: options | Market: Nifty weekly options | Timeframe: expiry week
- Entry: avoid buying OTM options at max-OI strikes; range = max put OI strike to max call OI strike
- Stop: n/a
- Exit: n/a
- Conditions: ~3 days to expiry in example
- Data needed: daily option chain snapshots (OI by strike)
- Testable: yes (how often expiry settles inside the OI walls) | Claim: max OI strikes act as S/R | Clarity: high

**V17-R2 – Balanced total OI → range-bound expiry**
- Type: options | Market: Nifty | Timeframe: expiry week
- Entry: when total call OI% ≈ put OI% (50/49), favour range/short-premium view; option buyers don't carry overnight
- Stop: number not given
- Exit: number not given
- Conditions: balance tolerance not given
- Data needed: option chain snapshots
- Testable: yes | Claim: both calls and puts decay to zero | Clarity: medium

**V17-R3 – Intraday COI PCR bias**
- Type: intraday/options | Market: Nifty options | Timeframe: intraday
- Entry: buy calls when intraday COI is ~60% puts vs ~39% calls (PCR > 1); buy puts on the reverse
- Stop: number not given
- Exit: number not given
- Conditions: COI measured from the day's open
- Data needed: intraday option chain snapshots (e.g., every 5–15 min)
- Testable: yes | Claim: put-heavy COI = higher chance of up move | Clarity: medium

C. Forecasts to track: example expiry (5 May contracts, year not given) expected between 24,000 and 24,500, past.

D. Comment: Standard OI-wall/PCR reading, but with explicit 60/39 and 50/49 thresholds that can be tested. Weakness: assuming all writers are FIs is not supported, and OI walls move during the week, so they are not fixed levels.

---

### Video 18: Don't Buy at the TOP! Learn to Catch Sectors at the BOTTOM | PSU Banks #ziddiinvestor | Ziddi Investor | dh9jTDTWWcI
Useful: YES

A. Key points
1. Sector: Nifty PSU Bank index; claims it gives ~100% from bottom to top when caught at the bottom; past moves 80%, "1125%" (likely 125%, transcript may be wrong).
2. Examples: from Covid low (RSI deeply oversold) to pre-fall high = 115%; "1130% in 8 months" (likely 113%, transcript may be wrong); 5,600 → 10,000 = 78%.
3. Buying plan from a top (example index top 10,000): tranche 1 at −15% (8,500), tranche 2 at −25%, tranche 3 at −50%.
4. Sell half when it reaches the "50% level", sell the rest at "100% level" (ambiguous: likely 50%/100% Fib of the fall or 50%/100% gain; not clarified).
5. Fib drawn low → high: 23.6% and 38.2% retracements are good investing levels; currently sitting on 23.6% support; will add at 38.2%, again at 50%, then hold to 100% (prior high).
6. Claim: when PSU Bank falls 50% from top (50% Fib) it goes to "1127%" (= 127% Fib extension, transcript may be wrong); from 38.2% it gives ~110%.
7. Triple support test → strong support on the 4th visit. 10,000 is existing resistance.
8. Speaker invested in October expecting 25–30% in ~6 months; got 25% in 1 month.
9. Cash only, no leverage, for this kind of holding.

B. Rules
**V18-R1 – Drawdown tranche buying of sector index**
- Type: positional/investing | Market: Nifty PSU Bank index / PSU Bank ETF | Timeframe: months
- Entry: buy 1/3 at −15%, 1/3 at −25%, 1/3 at −50% from prior top
- Stop: number not given
- Exit: half at "50% level", rest at "100% level" (meaning ambiguous; test both 50%/100% gain and 50%/100% retracement of the fall)
- Conditions: cash, no leverage
- Data needed: Nifty PSU Bank daily since inception
- Testable: yes | Claim: bottom-to-top moves of 78–115%+ | Clarity: medium

**V18-R2 – Fib retracement adds with 127% extension target**
- Type: positional/investing | Market: Nifty PSU Bank | Timeframe: months
- Entry: add at 23.6%, 38.2%, 50% retracement of the last low→high swing
- Stop: number not given
- Exit: 100% (prior high), then 127% extension
- Conditions: support confirmed by multiple tests (3 prior tests in example)
- Data needed: daily index data, swing detection
- Testable: yes | Claim: from 50% retracement → reaches 127% extension; from 38.2% → ~110% | Clarity: medium

C. Forecasts to track
- PSU Bank index: if it dips to 8,920 (gap fill), target 12,700 (= 27% above 10,000), ~39% from ~9,000; horizon 6–9 months, maybe 1 year. From packet date 2026-12-04.
- 10,000 is resistance; "still ~20% upside left" from the current cycle (stated).

D. Comment: The staged −15/−25/−50% buying ladder is simple and testable on one sector index with long history. Weakness: sample is a handful of cycles in one cyclical sector, the exit rule is ambiguous, and "1127%" etc. are clearly Fib-extension labels misheard as returns.

---

### Video 19: Master VWAP on 5-Min NIFTY Chart | The Most Reliable Intraday Guide | Welaxis Research | gkQgph2OVgY
Useful: PARTLY

A. Key points
1. Example day: Nifty opened ~25,946, fell sharply, broke the opening low; pullback to VWAP gave a short; fall of ~117 points.
2. Previous day: price far above VWAP, took support at VWAP 3 times, each time went up.
3. If the morning structure is mostly red candles and price is below VWAP, wait for price to come back to VWAP and look for a bearish candle pattern to short. Mirror for longs.
4. VWAP slope turning down plus LH/LL confirms.
5. Suggests backtesting on 5m Nifty.

B. Rules
**V19-R1 – VWAP retest in trend direction**
- Type: intraday | Market: Nifty | Timeframe: 5m
- Entry: short on bearish candle pattern at VWAP retest when price is below VWAP with mostly red morning candles and LH/LL; long mirror above VWAP
- Stop: number not given
- Exit: number not given
- Conditions: VWAP sloping in trade direction
- Data needed: Nifty 5m OHLCV (futures for volume)
- Testable: partly | Claim: example 117-pt fall; VWAP held 3 times | Clarity: medium

C. Forecasts to track: none.

D. Comment: Same idea as V4 without stops/targets; adds the "VWAP slope + morning candle colour" context filter. Nothing new beyond V4.

---

### Video 20: One Intraday Price Action Setup for Stocks , Indices & options | Ft. Amarlal Bhatia | Upsurge Club | gt4CtI2Sa3E
Useful: YES

A. Key points
1. Mother-baby (inside bar) setup: big candle (mother) followed by a smaller candle (baby) fully inside the mother's high-low.
2. Long when a later candle breaks the baby high; short when it breaks the baby low. Do not wait for candle close (enter on the break, waiting makes you late).
3. Stop: mother low for longs, mother high for shorts.
4. Target: 1:1 (target = SL distance) for beginners.
5. Intraday on 15-min; swing/positional on daily. Setup needs just 3 candles.
6. Claimed timing: setup forms by 9:20, profit booked in 15–30 min; example "9:20 entry, 9:30 exit". This does not fit 15-min candles starting 9:15 (3 candles complete at 10:00) (transcript may be wrong or a different timeframe was used).
7. Options: buy ATM call on long signal, ATM put on short. Example Adani Enterprises ~3000 → 3000 PE, target ₹24 (premium points).
8. Scan only 10–20 stocks. Equity intraday must close same day; futures or options can be used.
9. Earlier lesson referenced: trade and exit within 20–25 min of open.

B. Rules
**V20-R1 – 15m inside-bar breakout (mother-baby)**
- Type: intraday | Market: Nifty, BankNifty, F&O stocks | Timeframe: 15m
- Entry: buy-stop at baby high / sell-stop at baby low (no close needed)
- Stop: mother low (long) / mother high (short)
- Exit: 1:1 RR
- Conditions: baby high < mother high and baby low > mother low
- Data needed: 15m OHLC
- Testable: yes | Claim: setup completes and pays within 15–30 min | Clarity: high

**V20-R2 – Daily inside-bar breakout for swing**
- Type: swing | Market: stocks (scan 10–20) | Timeframe: daily
- Entry: break of baby high/low
- Stop: mother low/high
- Exit: 1:1 RR
- Conditions: same as R1
- Data needed: daily OHLC
- Testable: yes | Claim: none numeric | Clarity: high

**V20-R3 – Option-buyer version**
- Type: options | Market: index/stock options | Timeframe: 15m
- Entry: on R1 signal buy ATM CE (long) / ATM PE (short)
- Stop: underlying hits mother candle extreme
- Exit: underlying 1:1 target (example premium target ₹24)
- Conditions: same as R1
- Data needed: option premium history + 15m underlying
- Testable: partly | Claim: none numeric | Clarity: medium

C. Forecasts to track: none.

D. Comment: Classic inside-bar breakout, fully mechanical with clear stops, so easy to test. Weakness: 1:1 RR needs >50% win rate after costs, and the 9:20 timing claim contradicts the 15-min timeframe.

---

## 1. Top 10 most promising rules

1. **V7-R3 (opening value-area re-entry reversal)** — exact entry/stop/target, codable on NQ/ES 5m data, and it targets the known weakness of plain ORB (fakeouts).
2. **V7-R4 (opening value-area continuation, stop 2 ticks past POC, 2R)** — fully fixed parameters; natural pair test against R3 and baseline R1.
3. **V4-R1/R2 (VWAP band rejection with time/event filters)** — most complete system: trend filter, volume filter, scaling out, sizing, blackouts.
4. **V20-R1 (15m inside-bar breakout, 1:1)** — simple, mechanical, works on Nifty and stocks; quick to test across many symbols.
5. **V9-R2 (daily sweep-and-reclaim bias)** — one line of code, decades of daily data, any market; good as a bias filter for other setups.
6. **V11-R1/R2 (candle-range failed breakout)** — testable on every timeframe; verify the 80–90% claim and, more importantly, expectancy.
7. **V17-R3 (intraday COI PCR 60/40 bias)** — explicit threshold; testable if intraday option chain snapshots are collected.
8. **V18-R1 (−15/−25/−50% tranche ladder on PSU Bank index)** — simple sector-cycle rule with long index history.
9. **V12-R1 (VWAP 3-SD fade)** — mean-reversion counterpart to V4; worth testing with a range-day filter of your own (e.g., opening range width).
10. **V3-R1 (VIX-spike long-dated far-OTM strangle)** — sells volatility only when expensive; test entry when India VIX is in its top decile, with a defined stop.

## 2. CSV

```csv
packet,video_id,title,rule,type,market,timeframe,entry,stop,exit,conditions,data_needed,testable,claim,clarity
"Packet_2026-12-04_15","NPSk0x2kk9k","How to Catch BIG Moves With Volume Profile (Easy Setup)","V1-R1 Prior-correction volume node + Fib + 5m structure-flip long","swing","any (instrument not named)","45m context; 5m entry","Long on 5m close above most recent lower high while price at HVN of profile drawn on previous correction leg that coincides with a Fib level","Just below the volume node (buffer not given)","Fixed 1:2 RR or next 45m swing high/zone","45m uptrend = last 4 swings HH+HL; value area 70%; Fib level number not given","Intraday OHLCV 45m and 5m","partly","Volume profile works on every timeframe","medium"
"Packet_2026-12-04_15","NPSk0x2kk9k","How to Catch BIG Moves With Volume Profile (Easy Setup)","V1-R2 Swing-high-to-break range profile as future S/R","other","any","any","number not given (reaction zone)","number not given","number not given","Profile from swing high to first candle breaking it; extend highest-volume node right","OHLCV with volume","partly","Price reacts at extended node","medium"
"Packet_2026-12-04_15","Ozt3N6VIOhg","Delta Neutral Option Trading Strategy | Algo Based Option Selling in Share Market","V2-R1 ATM short straddle with 15% combined-premium adjustment","options","BankNifty weekly options","intraday (expiry day)","~9:20-9:22 sell ATM CE + ATM PE same strike equal qty","Adjust when combined premium rises 15%; max loss Rs1250 per lot (as heard; transcript may be wrong)","On 15% fall in combined premium shift strikes farther; time exit ~3:1x pm (transcript may be wrong)","No per-leg stop; adjustment logic not disclosed","1-min ATM option premiums; expiry calendar","partly","Earns most when market ranges on expiry day","medium-low"
"Packet_2026-12-04_15","Ozt3N6VIOhg","Delta Neutral Option Trading Strategy | Algo Based Option Selling in Share Market","V2-R2 Sell distance scales with days to expiry","options","index options","weekly cycle","For fixed target premium sell farther OTM when DTE larger; near ATM on expiry day","number not given","number not given","Target premium number not given","Option chain history by DTE","partly","none","medium"
"Packet_2026-12-04_15","QWG-taeiTcc","(title not given)","V3-R1 VIX-spike long-dated far-OTM short strangle","options","Nifty long-dated monthly options","positional (~9 months)","After sharp fall with India VIX elevated (threshold not given) sell PE ~15% below and CE ~20% above spot at ~Rs280-300 each; equal lots near close","number not given","number not given (track return on margin as VIX falls)","IV put ~22.7 and call ~15.3 at entry; example spot 22486; strikes 19000 PE @281 and 27000 CE @300; 2 lots each","India VIX daily; long-dated Nifty option prices; margin history","partly","~1% return on Rs5.21L margin after 1 day then ~2%; breakevens 18417/27580","medium"
"Packet_2026-12-04_15","SBE8ACQj08Y","VWAP Trading Strategy in Hindi | Bank Nifty Intraday Strategy 2026 | Professional Trading System","V4-R1 VWAP / lower-band-1 rejection long","intraday","Nifty, BankNifty, high-volume stocks","15m trend; 5m entry","Buy above 5m confirmation candle after bullish engulfing/hammer rejection at VWAP or lower band 1","5-10 points below rejection/entry candle","50% at upper band 1; 50% at upper band 2 or trail","Price above 15m VWAP (or first 15m candle closed above); rejection volume > average; RR >= 1:2 else skip; no trade first 15 min, 12:00-13:00, or +/-30 min of RBI/Budget/FOMC/GDP/results","5m and 15m OHLCV; VWAP with SD bands; event calendar","yes","High-probability; 350-point example","high"
"Packet_2026-12-04_15","SBE8ACQj08Y","VWAP Trading Strategy in Hindi | Bank Nifty Intraday Strategy 2026 | Professional Trading System","V4-R2 VWAP / upper-band-1 rejection short","intraday","Nifty, BankNifty, high-volume stocks","15m trend; 5m entry","Sell below 5m confirmation candle after bearish rejection at VWAP or upper band 1","5-10 points above rejection/confirmation candle","50% at lower band 1; 50% at lower band 2 or trail","Price below 15m VWAP; volume spike on rejection; same time/event filters; RR >= 1:2","5m and 15m OHLCV; VWAP with SD bands; event calendar","yes","none","high"
"Packet_2026-12-04_15","SBE8ACQj08Y","VWAP Trading Strategy in Hindi | Bank Nifty Intraday Strategy 2026 | Professional Trading System","V4-R3 Position sizing and loss limits","other","any","intraday","Qty = 1% of capital / SL points (Rs1000/40 = 25)","Kill switch after 3 SLs or 3% daily loss; weekly cap Rs10000 on Rs1L","30-min pause after any loss","none","Trade log","yes","10 straight losses still leaves ~90% capital","high"
"Packet_2026-12-04_15","SeqVUNanFeY","Master VWAP Trading Strategy In Under 10 Minutes","V6-R1 Broken resistance retest + VWAP confluence long","swing","any","number not given","Buy limit at retest of broken resistance when VWAP sits at that level","Below VWAP","Next resistance above","Price above VWAP","OHLCV; VWAP","partly","none","medium"
"Packet_2026-12-04_15","SeqVUNanFeY","Master VWAP Trading Strategy In Under 10 Minutes","V6-R2 Triple-confluence short (horizontal + 0.5 Fib + VWAP)","swing","any","number not given","Sell limit at zone or on candle close after long-wick sweep of equal highs","Just above sweep wick/high","Next supports below","New lower low made; price below VWAP; 0.5 Fib in zone","OHLCV; VWAP; Fib","partly","none","medium"
"Packet_2026-12-04_15","SeqVUNanFeY","Master VWAP Trading Strategy In Under 10 Minutes","V6-R3 Anchored VWAP flip after repeated tests","swing","any","monthly anchor; chart TF not given","Short on retest from below after monthly VWAP (tested as support multiple times) breaks; or short on break of latest swing low after bullish-to-bearish structure flip","Above recent swing highs","number not given","Number of prior tests not given","OHLCV; anchored VWAP","partly","Repeated tests weaken a level","low-medium"
"Packet_2026-12-04_15","Ub_dil32xZY","The DARK Secret of ORB Trading (Nobody Tells You This)","V7-R1 Classic 15m ORB baseline","intraday","US index futures NQ ES","15m range; 5m execution","5m close above OR high (long) or below OR low (short)","Breakout candle extreme or opposite side of OR","Fixed 2R","OR = 9:30-9:45 ET","5m OHLC NQ/ES","yes","15m ORB most profitable vs 5m/30m long term","high"
"Packet_2026-12-04_15","Ub_dil32xZY","The DARK Secret of ORB Trading (Nobody Tells You This)","V7-R2 Liquidity-outside-range fakeout filter","intraday","NQ ES","15m/5m","Skip first breakout if clean 3-bar swing high/low sits just outside OR","n/a","n/a","Distance threshold not given","5m OHLC","yes","Such breakouts usually fake out","medium"
"Packet_2026-12-04_15","Ub_dil32xZY","The DARK Secret of ORB Trading (Nobody Tells You This)","V7-R3 Opening value-area re-entry reversal","intraday","NQ ES","5m","After OR high/low break, first 5m candle closing back inside value area of first three 5m candles -> trade opposite to breakout","Just beyond that candle's high (short) or low (long)","Opposite side of OR or nearby opposing liquidity","Value area 70%; row size 1 NQ / 10 ES; volume total","1m or tick volume for profile; 5m OHLC","yes","Avoids fakeouts; example ~5:1 RR","high"
"Packet_2026-12-04_15","Ub_dil32xZY","The DARK Secret of ORB Trading (Nobody Tells You This)","V7-R4 Opening value-area breakout continuation","intraday","NQ ES","5m","Any 5m candle after first three closing outside VAH/VAL -> enter in that direction","2 ticks beyond POC","Fixed 2R","Value area from first three 5m candles","1m or tick volume; 5m OHLC","yes","none","high"
"Packet_2026-12-04_15","UgKJo_6N4JI","Nifty Still In Correction || Next Move ?🔷🔶 || Spsingh","V8-R1 Short below supply after corrective rally","positional","Nifty","number not given","Short on downside setup at supply zone (setup not defined)","Above level (number not given)","number not given","Rally of ~18% (~3800 pts) counted as corrective","Nifty daily","no","80% chance of rejection","low"
"Packet_2026-12-04_15","VAZXz_ieec4","Daily Bias Strategy : Which Day to Take Buy or Sell Trades? | Trading For Beginners","V9-R1 Close-vs-prior-range daily bias","intraday","BTC/crypto; indices","daily bias; intraday execution","Trade only in bias direction (trigger not given)","number not given","number not given","D-1 close below D-2 low -> bearish; above D-2 high -> bullish ('below previous candle' ambiguous)","Daily OHLC","yes","Bias direction more likely","medium"
"Packet_2026-12-04_15","VAZXz_ieec4","Daily Bias Strategy : Which Day to Take Buy or Sell Trades? | Trading For Beginners","V9-R2 Daily sweep-and-reclaim bias","intraday","BTC; indices","daily","Bias short if D-1 high > D-2 high and D-1 close inside D-2 range; bias long if D-1 low < D-2 low and close inside","number not given (logical: beyond D-1 sweep extreme)","number not given","none","Daily OHLC","yes","Next day moves opposite to sweep; example ~2000-pt green day","high"
"Packet_2026-12-04_15","VAZXz_ieec4","Daily Bias Strategy : Which Day to Take Buy or Sell Trades? | Trading For Beginners","V9-R3 London-high sweep in NY session short","intraday","BTC; gold; global indices","5m/15m","Short after NY session trades above London session high then reverses (mirror long at London low)","number not given","number not given","Session hours not given","5m data with session timestamps","partly","none","medium"
"Packet_2026-12-04_15","VrPJpkeUtXs","NIFTY TRADING PROFIT ₹38,000 | DHANTERAS SPECIAL 🪔 POWER OF VWAP STRATEGY","V10-R1 Fib 0.3-0.6 pullback + 5m VWAP breakout long","intraday","Nifty","daily line chart levels; 5m entry","Long on 5m breakout above VWAP while price in 0.3-0.6 Fib zone (anchors not given)","number not given","Daily resistance (example 24800)","No trade outside Fib zone","Nifty 5m OHLCV; daily closes","partly","none","low"
"Packet_2026-12-04_15","W5Irol-rTsU","Easy Trading Strategy for Beginners in 2026 | Perfect for Students & Job Holders.","V11-R1 Failed high-break short to candle-1 low","swing","any","number not given","Short at candle 2 close when its high > candle 1 high and close back inside candle 1 range","Candle 2 high; only on a candle close above","Candle 1 low","Candle 1 long body preferred (size not given)","OHLC any timeframe","yes","80-90% accuracy","high"
"Packet_2026-12-04_15","W5Irol-rTsU","Easy Trading Strategy for Beginners in 2026 | Perfect for Students & Job Holders.","V11-R2 Failed low-break long to candle-1 high","swing","any","number not given","Long at candle 2 close when its low < candle 1 low and close back inside candle 1 range","Candle 2 low; only on a candle close below","Candle 1 high","Candle 1 long body preferred","OHLC any timeframe","yes","80-90% accuracy","high"
"Packet_2026-12-04_15","WM7QEwFMNJs","Most Powerful VWAP Strategy for Nifty Intraday | 70% Success Rate | Step-by-Step Tutorial","V12-R1 VWAP 3rd-std-dev fade on range days","intraday","Nifty futures","5m","At touch of +/-3 SD band enter opposite on first opposite-colour candle","Beyond 3rd SD band (buffer not given)","50% at VWAP; 50% at next SD band","Sideways-day filter not given; VWAP source HLC3; bands 2 and 3; risk 2-5% per trade","Nifty futures 5m OHLCV; VWAP SD bands","partly","70% success; market sideways 70% of time","medium"
"Packet_2026-12-04_15","WM7QEwFMNJs","Most Powerful VWAP Strategy for Nifty Intraday | 70% Success Rate | Step-by-Step Tutorial","V12-R2 Expiry settles near VWAP","other","Nifty","expiry day","number not given","number not given","number not given","none","Daily VWAP and expiry settlement prices","yes","Expiry close near day's VWAP (example VWAP 24703 on 14 Aug)","low"
"Packet_2026-12-04_15","YEswhH1-5Jo","Scalping Trading MASTERCLASS in Trading | Scalping Trading Strategy | Neeraj Joshi Hindi","V13-R1 EMA 5/20 cross scalp with volume filter and 10-min time stop","intraday","any liquid","number not given (scalping)","Long on EMA5 cross above EMA20; short on cross below","number not given (small)","Small target (not given) or exit after 10 minutes","Volume >= volume MA (length not given)","1m/3m OHLCV","yes","none","medium"
"Packet_2026-12-04_15","b1XOBmbB6FM","ONGC Full Company Analysis | Business Model, Financials, Valuation & Future Growth | EquityPro","V15-R1 E&P reserve replacement filter","investing","Indian E&P stocks (ONGC, Oil India)","annual","Prefer when reserve replacement ratio >= 1","n/a","Reduce if RRR < 1 (ONGC 0.83) and production falling","Reserve and production data from annual reports","Reserves, production, RRR by year","partly","RRR < 1 hurts long-term value","medium"
"Packet_2026-12-04_15","b1XOBmbB6FM","ONGC Full Company Analysis | Business Model, Financials, Valuation & Future Growth | EquityPro","V15-R2 Crude sensitivity by segment mix","macro","Indian oil & gas","quarterly","On crude rallies favour upstream-heavy profit names; avoid refiners/OMCs unless pass-through","n/a","n/a","ONGC ~82.5-85% revenue downstream but ~60% profit upstream; APM gas ceiling $6.75/MMBtu, floor $4","Crude prices; segment EBIT; gas price notifications","partly","Upstream profit rises with crude; downstream margins fall","medium"
"Packet_2026-12-04_15","b1XOBmbB6FM","ONGC Full Company Analysis | Business Model, Financials, Valuation & Future Growth | EquityPro","V15-R3 Capex efficiency check","investing","capital-intensive stocks","annual","Caution when capex rises while ROCE falls (ONGC 18% -> 13.5%) and OCF lags capex","n/a","n/a","Compare 3-5 years","Capex; OCF; ROCE history","partly","none","medium"
"Packet_2026-12-04_15","b4VpxcuniFA","Futures Trading Strategy | Powerful Future Setup that Never Fails | Nifty Futures Trading Strategies","V16-R1 Two-timeframe parallel deployment (undisclosed TTFT)","futures","MCX gold, crude, Dow Jones, BTC","45m/15m and 1D/1H","number not given (rules not disclosed)","number not given","number not given","1 lot on each timeframe set in parallel","Their trade logs","no","No negative quarter combined since 2024; Feb 2026 +2441 pts; March partial +148","low"
"Packet_2026-12-04_15","cotueWLn-yg","Option Chain से Support & Resistance कैसे निकालें? | Nitin Murarka Nifty ke Nishanebaaz","V17-R1 OI walls as weekly range","options","Nifty weekly options (Tuesday expiry)","expiry week","Avoid buying OTM options at max-OI strikes; range = max put OI strike to max call OI strike","n/a","n/a","~3 days to expiry in example (spot 24200; walls 24000/24500)","Daily option chain OI by strike","yes","Max OI strikes act as S/R","high"
"Packet_2026-12-04_15","cotueWLn-yg","Option Chain से Support & Resistance कैसे निकालें? | Nitin Murarka Nifty ke Nishanebaaz","V17-R2 Balanced total OI -> range-bound expiry","options","Nifty","expiry week","When total call OI% ~ put OI% (50/49) favour range view; buyers avoid overnight carry","number not given","number not given","Balance tolerance not given","Option chain snapshots","yes","Both calls and puts decay","medium"
"Packet_2026-12-04_15","cotueWLn-yg","Option Chain से Support & Resistance कैसे निकालें? | Nitin Murarka Nifty ke Nishanebaaz","V17-R3 Intraday COI PCR bias","intraday","Nifty options","intraday","Buy calls when intraday COI ~60% puts vs ~39% calls (PCR > 1); buy puts on reverse","number not given","number not given","COI measured from day's open","Intraday option chain snapshots","yes","Put-heavy COI = higher chance of up move","medium"
"Packet_2026-12-04_15","dh9jTDTWWcI","Don't Buy at the TOP! Learn to Catch Sectors at the BOTTOM | PSU Banks #ziddiinvestor","V18-R1 Drawdown tranche buying of sector index","positional","Nifty PSU Bank index / ETF","months","Buy 1/3 at -15%, 1/3 at -25%, 1/3 at -50% from prior top","number not given","Half at '50% level', rest at '100% level' (ambiguous)","Cash only, no leverage","Nifty PSU Bank daily history","yes","Bottom-to-top moves 78-115%+","medium"
"Packet_2026-12-04_15","dh9jTDTWWcI","Don't Buy at the TOP! Learn to Catch Sectors at the BOTTOM | PSU Banks #ziddiinvestor","V18-R2 Fib retracement adds with 127% extension target","positional","Nifty PSU Bank index","months","Add at 23.6%, 38.2%, 50% retracement of last low-high swing","number not given","100% (prior high) then 127% extension","Support confirmed by multiple tests (3 in example)","Daily index data; swing detection","yes","From 50% retracement reaches 127% extension; from 38.2% ~110%","medium"
"Packet_2026-12-04_15","gkQgph2OVgY","Master VWAP on 5-Min NIFTY Chart | The Most Reliable Intraday Guide","V19-R1 VWAP retest in trend direction","intraday","Nifty","5m","Short on bearish candle pattern at VWAP retest when below VWAP with mostly red morning candles and LH/LL; long mirror","number not given","number not given","VWAP sloping in trade direction","Nifty 5m OHLCV (futures)","partly","Example 117-pt fall; VWAP held 3 times","medium"
"Packet_2026-12-04_15","gt4CtI2Sa3E","One Intraday Price Action Setup for Stocks , Indices & options | Ft. Amarlal Bhatia","V20-R1 15m inside-bar breakout (mother-baby)","intraday","Nifty, BankNifty, F&O stocks","15m","Buy-stop at baby high / sell-stop at baby low (no close needed)","Mother low (long) / mother high (short)","1:1 RR","Baby range fully inside mother range","15m OHLC","yes","Pays within 15-30 min (timing inconsistent with 15m bars)","high"
"Packet_2026-12-04_15","gt4CtI2Sa3E","One Intraday Price Action Setup for Stocks , Indices & options | Ft. Amarlal Bhatia","V20-R2 Daily inside-bar breakout for swing","swing","stocks (scan 10-20)","daily","Break of baby high/low","Mother low/high","1:1 RR","Baby inside mother","Daily OHLC","yes","none","high"
"Packet_2026-12-04_15","gt4CtI2Sa3E","One Intraday Price Action Setup for Stocks , Indices & options | Ft. Amarlal Bhatia","V20-R3 Option-buyer version of inside-bar breakout","options","index/stock options","15m","On V20-R1 signal buy ATM CE (long) / ATM PE (short)","Underlying hits mother candle extreme","Underlying 1:1 target (example premium target Rs24)","Same as V20-R1","Option premium history; 15m underlying","partly","none","medium"
```

ALL VIDEOS DONE: 20
