# Packet_2026-12-04_12 — Analysis (15 videos)

Notes: All 15 inputs were FILTERED TRANSCRIPTS (auto-captions, Hindi). Numbers that look garbled are written as heard + "(transcript may be wrong)". Rule IDs = V<video>-R<n>.

---

### Video 1: Advanced Hilega Milega Trading Setup | Option Trading, Swing Trading & Investing Strategy | VarsityNomics | OJjuHnM1l7E
Useful: PARTLY

A. Key points
1. Hilega Milega (HM) panel = 3 lines: black = RSI with length 9 (not the usual 14) for faster direction; red = 21-period MA (speaker says "price 21 day MA" plotted on RSI pane); green = volume-weighted MA ("volume + strength").
2. Bullish when RSI/price line moves above red line; if green (volume/strength) falls while price is up, expect a fall.
3. A pullback that does NOT cross below the red line = strength remains (bullish continuation). Cross below = bearish.
4. HM signal is only a "start looking for entry" alert, not the entry. Entry is taken on price, not on the HM line.
5. RSI near 30 = oversold zone; HM alone gives confusing signals on 1D and 15m, so a second indicator is needed.
6. Timeframe pairs: intraday 5m + 15m; swing 15m + 1h; investing 1D + 1W; long term (5–10 yr) 1M. Same for stocks, index options, gold, crude, crypto.
7. Second indicator: SMA of High and SMA of Low (two-line channel). Default 20 gives fast, whipsaw signals (fits option buying on 5m but small profits; example: of 10 entries only ~2 work). Change length 20 → 48 (speaker also calls it "48 EMA high and low").
8. CLAIM: the full method has 5 "errors", 5 entry points, 2 "super entry points" for investing = 12 rules (not given in this transcript; transcript cut off before exact entry/exit rules of the combo).

B. Rules
- V1-R1: HM bullish alert | Type: swing/intraday | Market: any (Nifty, stocks, options, crypto) | TF: per V1-R3 | Entry: RSI(9) crosses above red 21-MA line AND green VWMA rising → start looking for price entry (exact trigger not given) | Stop: number not given | Exit: opposite cross (RSI below red) | Conditions: volume/strength line rising | Data: OHLCV | Testable: partly | Claim: "perfect entry", no problem in trade | Clarity: medium
- V1-R2: Pullback-hold continuation | Type: swing | Market: any | TF: 1D/15m | Entry: after bullish HM, price pulls back but RSI(9) stays above red 21 line → stay long / add | Stop: RSI(9) closes below red line | Exit: same | Conditions: none extra | Data: OHLC | Testable: yes | Claim: none | Clarity: medium
- V1-R3: Timeframe pairing | Type: other | Market: any | TF: 5m+15m intraday; 15m+1h swing; 1D+1W investing; 1M for 5–10 yr | Entry/Stop/Exit: n/a | Testable: partly (compare HM results across TFs) | Clarity: high
- V1-R4: 48-period High/Low MA channel filter | Type: swing/intraday | Market: any | TF: 5m/15m | Entry: HM bullish + price above SMA(High,48) (inferred; exact rule cut off) | Stop: number not given (likely SMA(Low,48)) | Exit: number not given | Data: OHLC | Testable: partly | Claim: 48 removes fake signals of 20 | Clarity: low
- V1-R5: 20-period High/Low channel for option buying | Type: options | Market: index options | TF: 5m | Entry: close above SMA(High,20) buy CE / below SMA(Low,20) buy PE | Stop: opposite band | Exit: opposite signal | Testable: yes | Claim: fast but small profits, ~2 of 10 entries work | Clarity: medium

C. Forecasts: none.

D. Comment: RSI 9 + 21-period line on RSI is the standard HM (usually EMA3 of RSI + WMA21 of RSI); the speaker's description ("price 21 MA on RSI", "green = volume") is muddled, so verify the exact indicator code before testing. The 48 High/Low channel is the only new piece, but the exact combined entry rule is missing.

---

### Video 2: Intraday Profit 27,000 | Vwap strategy power | Nifty 50 Trading | Prajwaltrades01 | OWv3Xfwkjh0
Useful: PARTLY

A. Key points
1. Read structure on 15m (market made a new lower low = trend change down).
2. Execute on 5m; speaker enters on breakout of the 1st or 2nd 5m candle.
3. Trigger = VWAP breakout on the Nifty FUTURES chart (not spot); trade options/futures off it.
4. Target = previous "extreme resistance" zone (example level 23,100; touching it = target done).
5. At target: exit 90% quantity, move SL to cost (breakeven) on the rest; later full exit because market fell fast.
6. Trade was from a lower low toward a higher-low area (counter-move inside structure).

B. Rules
- V2-R1: Futures VWAP breakout | Type: intraday | Market: Nifty (futures chart, options/futures to trade) | TF: 15m structure + 5m entry | Entry: 5m candle breaks above VWAP on Nifty futures in the direction implied by the 15m structure (first/second 5m candle breakout preferred) | Stop: number not given | Exit: prior extreme resistance/support zone (e.g. 23,100) | Conditions: 15m structure read | Data: Nifty futures 5m OHLCV, VWAP | Testable: yes | Claim: profit 27,000 (excluded as P&L) | Clarity: medium
- V2-R2: 90% scale-out | Type: intraday | Market: any | Entry: n/a | Stop: move to cost after T1 | Exit: 90% at target, 10% runner to full exit on discretion | Testable: yes | Clarity: high
- V2-R3: Opening-range breakout | Type: intraday | Market: Nifty | TF: 5m | Entry: break of 1st or 2nd 5m candle high/low | Stop: number not given | Exit: number not given | Testable: yes | Clarity: medium

C. Forecasts: none (23,100 was an intraday target on the recorded day; date not given).

D. Comment: Using the futures VWAP (volume exists) instead of spot is a sensible detail. Stop placement and what counts as a VWAP "breakout" (close vs touch) are not defined.

---

### Video 3: Scalping मे STOPLOSS और TARGET को समझ के करोड़ो का Profit I Step 2 | Super Trader Lakshya | PS5kW7xUYlk
Useful: PARTLY

A. Key points
1. Fix limits on both sides (target AND stop) before the trade.
2. After a gap-open and first swing settles, option buyers can take 5–15% on premium in the morning.
3. Option buying: buy ATM (at-the-money), not cheap OTM (₹20 premium); % gains are similar, ATM has lower loss risk.
4. Option selling: sell OTM at least 1% away from spot. Example BankNifty 44,000 → sell 44,500 CE and 43,500 PE (strangle).
5. Option buying R:R minimum 1:1.5. If SL = 20% of premium, exit at 50–70% gain; aiming for 100% needs ~35–40% SL.
6. Max 1–3 trades/day; good windows: morning, Europe open, closing. Speaker himself did 1 trade/day then stopped.
7. Warns about expiry-day "₹2 → ₹80" premium moves building bad habits.

B. Rules
- V3-R1: ATM-only option buying | Type: options | Market: Nifty/BankNifty | TF: intraday | Entry: buy ATM strike only | Stop: 20% of premium | Exit: 50–70% of premium | Conditions: R:R ≥ 1:1.5 | Data: option premiums intraday | Testable: yes | Claim: lower loss than OTM, same % gain | Clarity: high
- V3-R2: 1% OTM short strangle | Type: options | Market: BankNifty/Nifty | TF: intraday/expiry | Entry: sell CE and PE strikes ≥1% from spot | Stop: number not given | Exit: number not given | Data: option chain | Testable: partly | Claim: consistent money, safety | Clarity: medium
- V3-R3: Morning post-gap scalp | Type: options | Market: index options | TF: intraday | Entry: after gap open and first pullback/recovery settles, buy in trend direction | Stop: number not given | Exit: 5–15% on premium | Testable: partly | Clarity: low
- V3-R4: Time windows | Type: intraday | Entry: only in morning, Europe open (~13:30 IST, exact time not given), closing hour; max 3 trades/day | Testable: yes (compare results by time bucket) | Clarity: medium

C. Forecasts: none.

D. Comment: The "100% target needs 35–40% SL" pairing and fixed 20%/50–70% premium bracket are testable. The 1% OTM strangle has no stop rule, which is the real risk in that trade.

---

### Video 4: Moving average Consolidation | 20, 50, 100, 200 EMA | chartink scanner setup | Talent Traders | TveOho08UAE
Useful: YES

A. Key points
1. Scan for stocks where EMAs (10, 20, 50, 100, 200 daily) are bunched together = consolidation before expansion.
2. Core formula: |EMA20 − EMA50| / EMA50 < X% for each of the last 20 daily candles. X tested at 4%, 3%, down to 1%.
3. Extra condition: same test for EMA100 vs EMA200.
4. Also price range consolidation: stock trading within <8% range.
5. Example: Titan very tight EMA consolidation for 20 days before 1 Aug, then expansion/breakout (direction not specified). "297" date mentioned (likely 29 July, transcript may be wrong).
6. Names output: "Sigla 24/7 38, Power Grid" (transcript may be wrong).

B. Rules
- V4-R1: EMA squeeze scanner | Type: swing/positional | Market: NSE stocks | TF: daily | Entry: after squeeze (|EMA20−EMA50|/EMA50 < 1–4% for 20 days), enter on breakout of range (direction rule not given) | Stop: number not given (logical: other side of range) | Exit: number not given | Conditions: optionally |EMA100−EMA200|/EMA200 < X%; price range < 8% | Data: daily OHLC | Testable: yes | Claim: tight squeeze precedes expansion | Clarity: high
- V4-R2: 5-EMA bunch | Type: swing | Market: NSE stocks | TF: daily | Entry: EMA10/20/50/100/200 all within X% of each other | Stop/Exit: not given | Testable: yes | Clarity: medium

C. Forecasts: none.

D. Comment: Clean, scannable volatility-compression filter; good base for a breakout test. Missing: breakout trigger, direction, stop and holding period — you must add these (e.g., close beyond 20-day high/low).

---

### Video 5: Intraday trading strategy entry exit stoploss with price action ।। Understand market trap | RUNI SHARMA TRADING | UAaDUHA_qsk
Useful: YES

A. Key points
1. Build the day view from 3 checks: trend, gap (up/down), and where price is vs previous day's close. Previous close acts as support/resistance.
2. All three positive (uptrend + gap up + above prev close) = bullish bias for calls.
3. Mark first 5m candle (9:15–9:20) high/low. While price is inside this range, market tends to stay choppy/volatile → avoid.
4. Breakout above first-candle high → long; break below → short.
5. Pullback entry: price returns to the "base" of first candle, forms a rejection wick → enter; or enter as soon as price breaks the high of the first green candle after the bounce (before the second green candle forms).
6. Target = Fibonacci 0.5 retracement of the prior swing (speaker also marks 0.236 near the first-candle base). Stop = below the wick. Roughly 1:1 R:R; scalper keeps small targets.
7. Do not repeat the exact same logic the next day after it worked (crowd will try it).

B. Rules
- V5-R1: 3-factor day bias | Type: intraday | Market: Nifty/BankNifty options | TF: daily+5m | Entry: bias long only if trend up + gap up + price above prev close (mirror for short) | Data: daily OHLC, open | Testable: yes | Clarity: high
- V5-R2: First 5m candle breakout | Type: intraday/options | Market: index | TF: 5m | Entry: break of first 5m candle high (long) or low (short) in bias direction | Stop: other side of first candle / wick (exact not given) | Exit: Fib 0.5 level | Conditions: skip while price inside first-candle range | Testable: yes | Claim: inside range = choppy | Clarity: medium
- V5-R3: First-candle base rejection | Type: intraday scalp | Market: index | TF: 5m | Entry: price retests first-candle base, rejection wick forms, enter on break of that candle's high | Stop: below wick low | Exit: Fib 0.5 retracement (≈1:1) | Testable: yes | Clarity: medium
- V5-R4: No-repeat filter | Type: intraday | Entry: skip setup if the same pattern paid yesterday | Testable: yes | Claim: crowd trap next day | Clarity: medium

C. Forecasts: none.

D. Comment: Combining prev-close position with gap and first-candle range is a standard ORB, but the "skip if same logic worked yesterday" filter is unusual and easy to test. Fib anchoring points are vague.

---

### Video 6: Future & Options Trading Basics Explained | Pushkar Raj Thakur | Wcno3YF18Ow
Useful: NO — basic explanation of calls/puts/futures/hedging/zero-sum with illustrative numbers (Reliance ~₹2,835, lot 250, ~₹1.5 lakh futures margin); no trading rule.

---

### Video 7: NO-LOSS Stop-Loss in RISK MANAGEMENT TRADING | Trailing Stop Loss | Neeraj joshi | Z1vAI8nJmOA
Useful: PARTLY
(Example numbers are badly garbled in captions: "₹1000000", "₹10", "990" clearly mean 100/110/90 etc. Reconstructed below, transcript may be wrong.)

A. Key points
1. Example: buy 100, SL 90, target 120.
2. 3 stop types: (a) primary SL at entry; (b) breakeven SL — when price moves up (≈110, transcript may be wrong), move SL to 100; (c) trailing SL.
3. Trailing: at/near target 120 don't exit; raise SL to ~110–120. At 140 raise SL to 130; at 150 raise to 140 (≈10 points behind price, i.e. 1R).
4. R:R minimum 1:2, better 1:3; skip trade if resistance gives only 1:1 (e.g., SL 10, target 10).
5. SL placement: if support is at 80, put SL slightly below, at 77–78 — not exactly on support.
6. Target slightly before resistance: if resistance 120, target 118.

B. Rules
- V7-R1: Step trailing stop | Type: swing/intraday | Market: stocks | TF: any | Entry: per strategy | Stop: initial below support; move to entry after ~+1R; then trail 1R (10 pts in example) behind every new +1R step | Exit: when trailed stop hit | Testable: yes | Claim: one trade can earn what 4–5 trades did | Clarity: medium
- V7-R2: Buffer stop below support | Type: any | Entry: n/a | Stop: 2–3% below support (80 → 77–78) | Testable: yes | Clarity: high
- V7-R3: Target before resistance | Type: any | Exit: ~1.5–2% below resistance (120 → 118) | Testable: yes | Clarity: high
- V7-R4: Min 1:2 R:R filter | Type: any | Entry: take only if distance to resistance ≥ 2× distance to stop | Testable: yes | Clarity: high

C. Forecasts: none.

D. Comment: Mostly standard; the concrete buffers (77–78 for support 80; 118 for resistance 120) are usable. Testing the step-trail vs fixed 1:2 target would be the useful comparison.

---

### Video 8: Nifty Prediction & Banknifty Analysis for Thursday | 3 December 2026 | Ankit Technical Analysis | Zk-yY_6CZFc
Useful: YES (levels + one rule)

A. Key points
1. Nifty (2 Dec 2026): open ~25,860 ("2586", transcript may be wrong), high 25,814, low 25,536, close (closing-session) 25,670. 25,500 = psychological support held.
2. Monday (30 Nov) "fake breakout": actual close ~25,970 at 15:45, but closing session pushed it ~180 pts to ~26,150 ("26.50", transcript may be wrong). Recent swing high after it ~26,070–26,080 (transcript may be wrong).
3. Rule: never trust a single close above a level; wait for 2 good closes.
4. Two days of lower lows and lower highs.
5. Hurdle zone 25,750–25,850/25,880 (~100 pts). If upper gap fills, up to 25,950.
6. Intraday: sustain below 25,550 → 25,400 (gap fill).
7. BankNifty: spot touched 10 SMA after ~20–21 sessions (mean reversion); close 63,785, day low 63,200 (~600 pts recovery). Fake-breakout day high 64,787; Monday high ~65,200.
8. BankNifty resistance from 64,000 up; immediate support 63,300 ("6300", transcript may be wrong); below it → 63,200, 63,000, 62,800. Gap fill needs sustain below 63,000 → 62,800.

B. Rules
- V8-R1: Two-close breakout confirmation | Type: positional/swing | Market: Nifty/BankNifty | TF: daily | Entry: long only after 2 consecutive daily closes above level | Stop: number not given | Exit: number not given | Testable: yes | Claim: single closes (esp. closing-session spikes) give fake breakouts | Clarity: high
- V8-R2: Closing-session distortion | Type: other | Market: Nifty | TF: daily | Entry: compare 15:30 last-traded vs official close; if close jumps >~150 pts in closing session, treat breakout as fake | Data: intraday + official close | Testable: yes | Claim: fake breakout (180 pts) | Clarity: medium
- V8-R3: 10-SMA mean reversion | Type: swing | Market: BankNifty | TF: daily | Entry: after ~20 sessions away from 10 SMA, expect touch; touch = rally pause | Testable: yes | Claim: math of touching 10 SMA | Clarity: medium
- V8-R4: Gap-fill target | Type: intraday/swing | Market: Nifty/BankNifty | Entry: sustain below level adjacent to unfilled gap → short toward gap fill | Stop: number not given | Exit: gap fill level (Nifty 25,400; BN 62,800) | Testable: yes | Clarity: medium

C. Forecasts to track (for Thu 3 Dec 2026 and following days)
- Nifty: no big rally unless 2 consecutive closes above 25,814. Hurdle 25,750–25,880; max 25,950 if upper gap fills.
- Nifty: below 25,550 sustained → 25,400.
- BankNifty: resistance 64,000+; below 63,300 → 63,200 / 63,000 / 62,800; gap fill 62,800 if sustains below 63,000.

D. Comment: Two-close confirmation and flagging closing-session spikes are useful and testable. Levels are support/resistance reading with no stop; check against actual 3–4 Dec data.

---

### Video 9: Intraday Trading Strategy | सबसे छोटा Stoploss सबसे बड़ा Target? | Kushal Varshney | Sagar Sinha | b0D4mvFZa5k
Useful: YES

A. Key points
1. 3 steps: Selection → Setup → Action.
2. Don't trade 9:15–9:25 (volatility settles in ~10 min).
3. At 9:25 check Nifty 50 advance/decline (e.g., 44 declining = bearish). Takes ~30 seconds.
4. Check 11 sectors (list built in Zerodha watchlist); pick weakest sector if declines dominate (example: Media), strongest if advances dominate. Decide by 9:26.
5. Trade only F&O stocks: better liquidity/volume and no 5/10/15/20% circuits (F&O stocks can move 25–35%).
6. Chart 5m; first 3 candles (9:15–9:30) used for analysis only.
7. Short setup ("train empty"): in falling stock, wait for an opposite-colour (GREEN) candle that has the day's LOWEST volume so far. Place sell-stop below its low; SL = its high. Not triggered and a newer green candle prints with even lower volume → shift order to that one.
8. Long setup: mirror — red candle with day's lowest volume, buy-stop above its high, SL its low (speaker says "lowest volume" for both sides).
9. Volume only; no indicators (lagging). Example PVR, candle volume 4,915.
10. Exit: trail; holding to 15:15 may give bottom exit but risks reversal; exact trailing system not given.

B. Rules
- V9-R1: Lowest-volume pullback candle | Type: intraday | Market: NSE F&O stocks | TF: 5m | Entry: short = sell-stop below low of a green candle that has the lowest volume of the day (after 9:30), in a down-trending stock from the weakest sector; long = mirror | Stop: high of that candle (short) / low (long) | Exit: trail; latest 15:15 | Conditions: 9:25 A/D breadth majority + weakest/strongest sector | Data: 5m OHLCV, Nifty 50 A/D, sector indices | Testable: yes | Claim: "world's smallest SL, unlimited target" | Clarity: high
- V9-R2: 9:25 breadth + sector selection | Type: intraday | Market: NSE | Entry: if declines > advances at 9:25 → short weakest sector's F&O stocks; else long strongest | Testable: yes | Clarity: high
- V9-R3: No trade before 9:25 | Type: intraday | Testable: yes | Clarity: high

C. Forecasts: none.

D. Comment: Most specific setup in the packet; "lowest volume of day" on a counter-trend candle as a pullback-exhaustion trigger is unusual and fully codeable. Weakness: day's-lowest-volume gets easier to hit later in the day (lunch lull), so add a time filter in testing; exit rule missing.

---

### Video 10: Trade Big Moves on the 1-Minute Chart | Ft. Mukesh Jha | Upsurge Club | b5OOqgoINdk
Useful: PARTLY

A. Key points
1. 15m/30m charts too slow to catch intraday reversals; use 1-minute chart.
2. Avoid 9:15–9:45 (volatility) and last 30 minutes → ~5 usable hours.
3. SMC terms: BOS (break of structure = new higher high), CHoCH/"chok" point = the swing low before the last BOS, IDM (inducement) = internal swings between them where retail gets trapped.
4. Reversal confirmation: a RED candle CLOSES below the CHoCH point (close matters, not wick). Mirror for bullish.
5. Don't trade inside the inducement/sideways zone; don't short an M-pattern lower-high before CHoCH breaks.
6. Example: 2 Sept gap-down, don't short on emotion just because of gap down.
7. Needs 3–6 months practice (claim).

B. Rules
- V10-R1: 1m CHoCH close reversal | Type: intraday | Market: Nifty/BankNifty/stocks | TF: 1m | Entry: short when 1m candle closes below the swing low that preceded the last BOS (long = close above swing high before last bearish BOS) | Stop: number not given (logical: last swing high) | Exit: number not given | Conditions: 9:45–14:59 only | Data: 1m OHLC | Testable: yes (swing definition needed) | Claim: catches big moves early | Clarity: medium
- V10-R2: Time filter | Type: intraday | Entry: no trades 9:15–9:45 and last 30 min | Testable: yes | Clarity: high

C. Forecasts: none.

D. Comment: CHoCH-on-close is codeable if you fix a swing-pivot definition (e.g., 3-bar fractal). 1m signals will have heavy noise and slippage; stop/target not given.

---

### Video 11: Isse Aasaan Option Buying Strategy Kahin Nahi Milegi! | Mayank Trades | bXXvPTDC-3g
Useful: PARTLY

A. Key points
1. Uses an indicator that prints BUY/SELL signals plus an EMA (indicator name and EMA length not given).
2. Sell signal: mark LOW of the signal candle. If next candle goes up, do nothing. Enter short the moment price breaks that low — don't wait for candle close.
3. SL: slightly above the EMA (preferred) or the signal candle high.
4. Example target 1:3; CLAIM 1:5–1:7 possible with small SL.
5. Buy signal → buy call; sell signal → buy put ("पुट सेल" heard — logically put BUY, transcript may be wrong).
6. Only take signals where SL is small and target room is large. Example: one SL wiped two days of profit.

B. Rules
- V11-R1: Signal-candle break | Type: options/intraday | Market: index options | TF: number not given | Entry: on sell signal, short/buy PE when price trades below signal-candle low (intrabar); buy-side mirror | Stop: just beyond EMA (length not given) or signal candle high | Exit: 1:3 (claims up to 1:7) | Conditions: skip if SL distance large | Data: OHLC + the unnamed indicator | Testable: partly | Claim: 1:5–1:7 achievable | Clarity: low

C. Forecasts: none.

D. Comment: Untestable as-is without the indicator name and EMA length. The "break of signal-candle low, no close wait" mechanic is fine; the 1:5–1:7 claim is unsupported.

---

### Video 12: Perfect Entry, Target And Stoploss Masterclass | Neeraj joshi | dFkB-__wEac
Useful: PARTLY

A. Key points
1. Mark 1h high and low; drop to 5m.
2. CISD confirmation: draw a line at the high of the last candle (speaker says last green candle; standard CISD uses last opposite candle's open) — a 5m break above it confirms long.
3. Don't chase: enter on retest of that level with a limit order.
4. Scale-in: 50% at a slightly higher level (so you get filled), 50% at exact level → better average (e.g., 100 lots = 50+50; example 35 lots at 1825).
5. For close-based strategies, wait for candle close (1–4 min).
6. SL slightly below swing low (long) / above swing high (short), with buffer.
7. Target slightly before the opposite swing high/low; minimum 1:2, prefer 1:3. Example reached ~1:3 with buffer, would have missed with exact swing high.
8. (Delta Exchange/crypto promo, 200x leverage excluded.)

B. Rules
- V12-R1: 1h range + 5m CISD retest | Type: intraday/crypto/stocks | Market: any | TF: 1h + 5m | Entry: after 5m CISD break, limit buy on retest of the CISD line; 50% slightly above, 50% at line | Stop: below swing low with buffer (size not given) | Exit: just below next swing high / 1h high; min 1:2, target 1:3 | Testable: partly (CISD definition ambiguous) | Clarity: medium
- V12-R2: Split entry 50/50 | Type: any | Entry: half near level, half at exact level | Testable: yes | Clarity: high

C. Forecasts: none.

D. Comment: The CISD line definition given contradicts common usage (last opposite candle open), so fix it before testing. Rest (buffered stops/targets, 50/50 scale-in) is standard.

---

### Video 13: How to do Intraday Trading? | Select Best Momentum Stocks for Day Trade | Pushkar Raj Thakur | e5ye17EHZos
Useful: PARTLY

A. Key points
1. Pick leading sector (buy) and lagging sector (sell) via a software tool (name not given / promo).
2. Intraday on 5m and 15m charts; intraday margin ~5x (shorting allowed).
3. Example 1 (stock name not given): buy signal on cross of 3073 after 10:00; T1 3134 (hit), T2 3180 (touched); SL 3043. CMP 3160.
4. Example 2 M&M ~3036: SL "36" (transcript may be wrong), T1 3096.
5. Place exit order at target (GTT/limit) after entry.

B. Rules
- V13-R1: Leader/laggard sector momentum | Type: intraday | Market: NSE stocks | TF: 5m/15m | Entry: buy top stock of leading sector above a breakout level after 10:00 (sell lagging sector mirror) | Stop: ~1% below breakout (3073→3043) | Exit: T1 ~+2% (3134), T2 ~+3.5% (3180) | Data: sector performance, 5m OHLC | Testable: partly (level source is software) | Clarity: medium

C. Forecasts: none.

D. Comment: The level generator is a black-box tool, so only the ratios (~1% SL, ~2%/3.5% targets ≈ 1:2/1:3.5) are transferable. Sector leader/laggard selection overlaps with V9 — test together.

---

### Video 14: Crypto Futures Trading Full Course | Sagar Sinha | fmHPUP-6abc
Useful: NO — beginner crypto futures basics (perpetual vs expiry, leverage, BTC ~₹90 lakh example, typical daily move 2–10%); the claim that India's 30% crypto tax does not apply to crypto futures is a legal/tax CLAIM that should be verified with a tax professional, not acted on.

---

### Video 15: Grid Trading Strategy Backtest on Nifty 50: whooping 200% returns! | TradeNvest | i1_C8wuaLOo
Useful: YES

A. Key points
1. Nifty grid of 50 points (grid size adjustable; code to be shared).
2. Signal: when a candle's low and high straddle a grid level (crosses it), open BOTH a long and a short at once.
3. SL = 3×ATR, target = 9×ATR (ATR period not given) — 1:3 each leg.
4. Max 2 open trades at a time; if 2 are open, no new trades.
5. Intraday only: close remaining trades at "151" (likely 15:15 or 15:10, transcript may be wrong).
6. Backtest from 2017 with Python backtesting.py library. Results: total return % not given in transcript (title claims 200%); annual return ~11%; max drawdown ~6%.
7. One-day example (data 2023-10-11): grid ~19,150; short leg stopped, long leg ran; mentions daily P&L figures (excluded).
8. Same strategy on another instrument previously gave ~500% (claim).

B. Rules
- V15-R1: Nifty 50-pt grid straddle | Type: intraday/futures | Market: Nifty (futures/index) | TF: number not given (intraday bars) | Entry: candle crosses a 50-point grid level → open 1 long + 1 short | Stop: 3×ATR each leg | Exit: 9×ATR each leg or EOD (~15:15) | Conditions: max 2 open trades | Data: Nifty intraday OHLC, ATR | Testable: yes | Claim: 200% total, ~11% annual, 6% max DD since 2017 | Clarity: high

C. Forecasts: none.

D. Comment: Fully codeable and claims a backtest — top candidate to replicate. Weaknesses: costs/slippage likely ignored (two legs per signal doubles costs), ATR period and bar size missing, and "max 2 trades" means one signal fills the limit, so it is really one straddle at a time. 11% annual vs "200%" title needs reconciling.

---

## 1. Top 10 most promising rules

1. V15-R1 Nifty 50-pt grid straddle (3/9 ATR) — fully specified, claims backtest with DD; replicate with costs.
2. V9-R1 Lowest-volume counter-candle entry — precise, codeable, tight stop by design.
3. V4-R1 EMA squeeze scanner — clean numeric filter; good breakout pre-condition.
4. V8-R1 Two-close breakout confirmation — simple, tests a common fake-breakout problem.
5. V9-R2 9:25 breadth + weakest/strongest sector — easy regime filter for any intraday rule.
6. V5-R2 First 5m candle breakout with prev-close/gap bias — classic ORB with filters, easy test.
7. V3-R1 ATM option buying, 20% SL / 50–70% target — concrete premium bracket.
8. V2-R1 Nifty futures VWAP breakout + 90% scale-out — specific instrument choice and exit split.
9. V10-R1 1m CHoCH close reversal — codeable with fixed pivot definition; tests SMC claim.
10. V8-R2 Closing-session spike = fake breakout — unusual, measurable data-quality filter.

## 2. CSV

```csv
packet,video_id,title,rule,type,market,timeframe,entry,stop,exit,conditions,data_needed,testable,claim,clarity
Packet_2026-12-04_12,OJjuHnM1l7E,"Advanced Hilega Milega Trading Setup","V1-R1 HM bullish alert",swing/intraday,"any (Nifty, stocks, options, crypto)","5m+15m / 15m+1h","RSI(9) crosses above red 21-MA line and green VWMA rising; then look for price entry (trigger not given)",number not given,"opposite cross (RSI below red)","volume/strength line rising",OHLCV,partly,"perfect entry",medium
Packet_2026-12-04_12,OJjuHnM1l7E,"Advanced Hilega Milega Trading Setup","V1-R2 Pullback holds above red line",swing,any,"1D / 15m","after bullish HM, pullback with RSI(9) staying above red 21 line = stay long/add","RSI(9) closes below red line","RSI(9) closes below red line",none,OHLC,yes,none,medium
Packet_2026-12-04_12,OJjuHnM1l7E,"Advanced Hilega Milega Trading Setup","V1-R3 Timeframe pairing",other,any,"5m+15m intraday; 15m+1h swing; 1D+1W invest; 1M long term",n/a,n/a,n/a,none,OHLC,partly,"best timeframes",high
Packet_2026-12-04_12,OJjuHnM1l7E,"Advanced Hilega Milega Trading Setup","V1-R4 48-period High/Low MA channel with HM",swing/intraday,any,"5m / 15m","HM bullish + price above SMA(High,48) (inferred; cut off)","number not given (likely SMA(Low,48))",number not given,HM alert,OHLC,partly,"48 removes fake signals of 20",low
Packet_2026-12-04_12,OJjuHnM1l7E,"Advanced Hilega Milega Trading Setup","V1-R5 20-period High/Low channel for option buying",options,index options,5m,"close above SMA(High,20) buy CE; below SMA(Low,20) buy PE",opposite band,opposite signal,none,OHLC,yes,"fast but small profits; ~2 of 10 entries work",medium
Packet_2026-12-04_12,OWv3Xfwkjh0,"Intraday Profit 27,000 | Vwap strategy power","V2-R1 Nifty futures VWAP breakout",intraday,"Nifty futures/options","15m structure + 5m entry","5m candle breaks VWAP on Nifty futures chart in 15m structure direction (1st/2nd candle preferred)",number not given,"prior extreme resistance/support zone (e.g. 23100)","15m structure",Nifty futures 5m OHLCV + VWAP,yes,none,medium
Packet_2026-12-04_12,OWv3Xfwkjh0,"Intraday Profit 27,000 | Vwap strategy power","V2-R2 90% scale-out",intraday,any,intraday,n/a,"move SL to cost after target","90% at target, rest on discretion",none,intraday OHLC,yes,none,high
Packet_2026-12-04_12,OWv3Xfwkjh0,"Intraday Profit 27,000 | Vwap strategy power","V2-R3 First/second 5m candle breakout",intraday,Nifty,5m,"break of 1st or 2nd 5m candle high/low",number not given,number not given,none,5m OHLC,yes,none,medium
Packet_2026-12-04_12,PS5kW7xUYlk,"Scalping मे STOPLOSS और TARGET","V3-R1 ATM-only option buying bracket",options,"Nifty/BankNifty options",intraday,"buy ATM strike only","20% of premium","50-70% of premium","R:R >= 1:1.5",option premium intraday,yes,"ATM loses less than cheap OTM",high
Packet_2026-12-04_12,PS5kW7xUYlk,"Scalping मे STOPLOSS और TARGET","V3-R2 1% OTM short strangle",options,"BankNifty/Nifty options",intraday/expiry,"sell CE and PE >= 1% from spot (BN 44000 -> 44500 CE, 43500 PE)",number not given,number not given,none,option chain,partly,"consistent money",medium
Packet_2026-12-04_12,PS5kW7xUYlk,"Scalping मे STOPLOSS और TARGET","V3-R3 Morning post-gap scalp",options,index options,intraday,"after gap open and first swing settles, buy in trend direction",number not given,"5-15% on premium",gap open,option premium intraday,partly,none,low
Packet_2026-12-04_12,PS5kW7xUYlk,"Scalping मे STOPLOSS और TARGET","V3-R4 Time windows and max 3 trades",intraday,index options,intraday,"trade only morning, Europe open, closing hour; max 1-3 trades/day",n/a,n/a,none,intraday data with timestamps,yes,none,medium
Packet_2026-12-04_12,TveOho08UAE,"Moving average Consolidation | 20, 50, 100, 200 EMA","V4-R1 EMA squeeze scanner",swing/positional,NSE stocks,daily,"|EMA20-EMA50|/EMA50 < 1-4% for each of last 20 days; then breakout (direction rule not given)","number not given (other side of range)",number not given,"optional |EMA100-EMA200|/EMA200 < X%; price range < 8%",daily OHLC,yes,"squeeze precedes expansion",high
Packet_2026-12-04_12,TveOho08UAE,"Moving average Consolidation | 20, 50, 100, 200 EMA","V4-R2 5-EMA bunch",swing,NSE stocks,daily,"EMA10/20/50/100/200 all within X% of each other",number not given,number not given,none,daily OHLC,yes,none,medium
Packet_2026-12-04_12,UAaDUHA_qsk,"Intraday trading strategy entry exit stoploss with price action","V5-R1 3-factor day bias",intraday,"Nifty/BankNifty options","daily + 5m","long bias only if trend up + gap up + price above prev close; mirror for short",n/a,n/a,none,"daily OHLC, open",yes,"prev close acts as S/R",high
Packet_2026-12-04_12,UAaDUHA_qsk,"Intraday trading strategy entry exit stoploss with price action","V5-R2 First 5m candle breakout",intraday/options,index,5m,"break of first 5m candle high (long) / low (short) in bias direction","other side of first candle / wick (exact not given)","Fib 0.5 retracement","skip while inside first-candle range",5m OHLC,yes,"inside range = choppy",medium
Packet_2026-12-04_12,UAaDUHA_qsk,"Intraday trading strategy entry exit stoploss with price action","V5-R3 First-candle base rejection",intraday,index,5m,"retest of first-candle base with rejection wick; enter on break of that candle high",below wick low,"Fib 0.5 (about 1:1)",none,5m OHLC,yes,none,medium
Packet_2026-12-04_12,UAaDUHA_qsk,"Intraday trading strategy entry exit stoploss with price action","V5-R4 No-repeat filter",intraday,index,5m,"skip setup if same pattern paid previous day",n/a,n/a,none,5m OHLC history,yes,"crowd trap next day",medium
Packet_2026-12-04_12,Z1vAI8nJmOA,"NO-LOSS Stop-Loss in RISK MANAGEMENT TRADING | Trailing Stop Loss","V7-R1 Step trailing stop",swing/intraday,stocks,any,per strategy,"below support; to entry after +1R; then trail 1R behind each new +1R step",trailed stop hit,none,OHLC,yes,"one trade can earn what 4-5 trades did",medium
Packet_2026-12-04_12,Z1vAI8nJmOA,"NO-LOSS Stop-Loss in RISK MANAGEMENT TRADING | Trailing Stop Loss","V7-R2 Buffer stop below support",any,stocks,any,n/a,"2-3% below support (80 -> 77-78)",n/a,none,OHLC,yes,none,high
Packet_2026-12-04_12,Z1vAI8nJmOA,"NO-LOSS Stop-Loss in RISK MANAGEMENT TRADING | Trailing Stop Loss","V7-R3 Target before resistance",any,stocks,any,n/a,n/a,"about 1.5-2% below resistance (120 -> 118)",none,OHLC,yes,none,high
Packet_2026-12-04_12,Z1vAI8nJmOA,"NO-LOSS Stop-Loss in RISK MANAGEMENT TRADING | Trailing Stop Loss","V7-R4 Min 1:2 R:R filter",any,stocks,any,"take only if distance to resistance >= 2x distance to stop",n/a,n/a,none,OHLC,yes,none,high
Packet_2026-12-04_12,Zk-yY_6CZFc,"Nifty Prediction & Banknifty Analysis for Thursday | 3 December 2026","V8-R1 Two-close breakout confirmation",positional/swing,"Nifty/BankNifty",daily,"long only after 2 consecutive daily closes above level",number not given,number not given,none,daily OHLC,yes,"single closes give fake breakouts",high
Packet_2026-12-04_12,Zk-yY_6CZFc,"Nifty Prediction & Banknifty Analysis for Thursday | 3 December 2026","V8-R2 Closing-session spike = fake breakout",other,Nifty,daily,"if official close jumps ~150+ pts vs 15:30 price in closing session, treat breakout as fake",n/a,n/a,none,"intraday + official close",yes,"30 Nov close pushed ~180 pts (fake)",medium
Packet_2026-12-04_12,Zk-yY_6CZFc,"Nifty Prediction & Banknifty Analysis for Thursday | 3 December 2026","V8-R3 10-SMA mean reversion",swing,BankNifty,daily,"after ~20 sessions away from 10 SMA expect touch; touch = rally pause",number not given,number not given,none,daily OHLC,yes,"BN touched 10 SMA after ~20-21 sessions",medium
Packet_2026-12-04_12,Zk-yY_6CZFc,"Nifty Prediction & Banknifty Analysis for Thursday | 3 December 2026","V8-R4 Gap-fill target",intraday/swing,"Nifty/BankNifty","daily/15m","sustain below level next to unfilled gap -> short",number not given,"gap fill (Nifty 25400; BN 62800)",none,"OHLC, gap list",yes,none,medium
Packet_2026-12-04_12,b0D4mvFZa5k,"Intraday Trading Strategy | सबसे छोटा Stoploss सबसे बड़ा Target?","V9-R1 Lowest-volume counter-candle entry",intraday,NSE F&O stocks,5m,"short: sell-stop below low of green candle with day's lowest volume (after 9:30) in falling stock; shift to newer lower-volume green candle if untriggered; long mirror","high of that candle (short) / low (long)","trail; latest 15:15 (exact trail not given)","9:25 A/D majority; weakest/strongest sector","5m OHLCV, Nifty50 A/D, sector indices",yes,"smallest SL, unlimited target",high
Packet_2026-12-04_12,b0D4mvFZa5k,"Intraday Trading Strategy | सबसे छोटा Stoploss सबसे बड़ा Target?","V9-R2 9:25 breadth + sector selection",intraday,NSE F&O stocks,5m,"if declines > advances at 9:25 short weakest sector F&O stocks; else long strongest",n/a,n/a,F&O stocks only,"A/D, 11 sector indices",yes,none,high
Packet_2026-12-04_12,b0D4mvFZa5k,"Intraday Trading Strategy | सबसे छोटा Stoploss सबसे बड़ा Target?","V9-R3 No trade before 9:25",intraday,NSE,5m,no entries 9:15-9:25,n/a,n/a,none,timestamps,yes,"volatility settles in 10 min",high
Packet_2026-12-04_12,b5OOqgoINdk,"Trade Big Moves on the 1-Minute Chart | Ft. Mukesh Jha","V10-R1 1m CHoCH close reversal",intraday,"Nifty/BankNifty/stocks",1m,"short when 1m candle closes below swing low preceding last BOS; long mirror","number not given (logical: last swing high)",number not given,"9:45 to last 30 min only",1m OHLC,yes,"catches big moves early",medium
Packet_2026-12-04_12,b5OOqgoINdk,"Trade Big Moves on the 1-Minute Chart | Ft. Mukesh Jha","V10-R2 Time filter",intraday,NSE,1m,"no trades 9:15-9:45 and last 30 min",n/a,n/a,none,timestamps,yes,none,high
Packet_2026-12-04_12,bXXvPTDC-3g,"Isse Aasaan Option Buying Strategy Kahin Nahi Milegi!","V11-R1 Signal-candle break",options/intraday,index options,number not given,"on sell signal buy PE when price breaks signal-candle low intrabar (no close wait); buy-side mirror with CE","just beyond EMA (length not given) or signal candle high","1:3 (claims up to 1:7)","skip if SL distance large","OHLC + unnamed signal indicator",partly,"1:5-1:7 achievable",low
Packet_2026-12-04_12,dFkB-__wEac,"Perfect Entry, Target And Stoploss Masterclass","V12-R1 1h range + 5m CISD retest",intraday,"any (stocks, crypto, forex)","1h + 5m","after 5m CISD break, limit buy on retest of CISD line; 50% slightly above, 50% at line","below swing low with buffer (size not given)","just below next swing high / 1h high; min 1:2 target 1:3",none,"1h and 5m OHLC",partly,none,medium
Packet_2026-12-04_12,dFkB-__wEac,"Perfect Entry, Target And Stoploss Masterclass","V12-R2 50/50 split entry",any,any,any,"half near level, half at exact level",n/a,n/a,none,OHLC,yes,"better average price",high
Packet_2026-12-04_12,e5ye17EHZos,"How to do Intraday Trading? | Select Best Momentum Stocks for Day Trade","V13-R1 Leader/laggard sector momentum",intraday,NSE stocks,"5m / 15m","buy top stock of leading sector above breakout level after 10:00; sell lagging sector mirror","about 1% below breakout (3073 -> 3043)","T1 about +2% (3134), T2 about +3.5% (3180)",none,"sector performance, 5m OHLC",partly,none,medium
Packet_2026-12-04_12,i1_C8wuaLOo,"Grid Trading Strategy Backtest on Nifty 50: whooping 200% returns!","V15-R1 Nifty 50-pt grid straddle",intraday/futures,Nifty,number not given (intraday bars),"candle crosses a 50-pt grid level -> open 1 long + 1 short","3x ATR each leg (ATR period not given)","9x ATR each leg or EOD ~15:15","max 2 open trades",Nifty intraday OHLC + ATR,yes,"200% total; ~11% annual; ~6% max DD since 2017",high
```

ALL VIDEOS DONE: 15
