# Packet_2026-12-06_04 — Analysis (11 videos)

Notes: All 11 inputs are FILTERED TRANSCRIPTS (Hindi auto-captions). Numbers that look garbled are written as heard + "(transcript may be wrong)". Several transcripts are cut off mid-sentence; missing parts are marked "number not given".

---

### Video 1: My Secret MBP Concept Setup Revealed | How I Catch Big Moves | The Trading School | TFUYy2qzfl0
Useful: YES

**A. Key points**
1. Classic breakout = candle closes above a level; classic entry waits for a confirmation candle that closes above the breakout candle's high. Breakdown is the mirror (close below support, next candle closes below the red candle's low).
2. Fair Value Gap (FVG) = 3-candle pattern; bullish FVG = gap between candle-1 high and candle-3 low; bearish FVG = gap between candle-1 low and candle-3 high.
3. Speaker's explanation for why FVGs matter: unfilled limit orders (example: 10,000-share buy limit, only 7,500 sell available, rest pending). Transcript says "75,000 executed, 25,500 pending" — arithmetic does not match (should be 7,500 executed / 2,500 pending) (transcript may be wrong).
4. Setup ("MBP"): mark the HIGH and LOW of the FIRST 1-HOUR candle of the session (called the most volatile hour).
5. After the 1h candle completes, drop to 5-min (or 3-min) chart and wait for a breakout above / breakdown below the 1h range.
6. An FVG must form during or after the breakout/breakdown move; mark the FVG as a zone.
7. Wait for price to retrace into the FVG, then a "strong" candle in trade direction: either a full-body candle, or a candle whose opposing wick is smaller than half its body.
8. Single-candle entry at the close of that rejection candle (no extra confirmation candle needed, unlike classic price action).
9. Stop: beyond the FVG zone (long: below FVG low; short: above FVG high, or above the rejection candle's high).
10. Target: 1:2 to 1:3 called "healthy"; examples claimed 1:6.85 and 1:10 within 8–15 candles.
11. Demonstrated on gold; day reference = 1h candle that completes at 4:30 AM (timezone not given; looks like broker server/XAUUSD day start) (transcript may be wrong).
12. Speaker says this works better at breakouts/breakdowns; trading inside the range is a separate "liquidity" method (not explained).

**B. Rules**
| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R1 | First-hour range breakout + FVG retest | intraday | Gold (shown); any | Range: 1st 1h candle; execution 5m (or 3m) | After a 5m close beyond 1h high/low, an FVG forms in the breakout leg; when price retraces into FVG, enter at close of first candle that is full-body or has opposing wick < 0.5× body, in breakout direction | Long: below FVG low; short: above FVG high (alt: rejection candle high/low) | 1:2–1:3 RR (number for trailing not given) | Must have breakout/breakdown first; FVG must exist (candle1 high < candle3 low for long); only first retest implied | OHLC 5m + 1h, session start time | yes | 1:6.85 and 1:10 in 8–15 candles (examples) | medium |
| R2 | Classic breakout confirmation | intraday/swing | any | any | Breakout candle closes above level; enter when next candle closes above breakout candle high (mirror for breakdown) | number not given | number not given | — | OHLC | yes | none | high |

**C. Forecasts:** none.

**D. Comment:** Essentially an opening-range breakout filtered by an FVG pullback — mechanical and fully codable. The "wick < half body" rule is a nice exact filter. Weakness: no rule for when FVG is never retested, max trades/day, or time cutoff; examples are cherry-picked.

---

### Video 2: The Boring Trading Strategy that Actually Works (No one will tell you) | Trading Titans by InCred Money | TXG4FAHKZrk
Useful: YES

**A. Key points**
1. Nifty scalping on 1-minute chart; mean-reversion, explicitly NOT breakout scalping.
2. Indicators: Bollinger Bands (length 20, StdDev 2, basis SMA, offset 0) — middle line switched off; plus VWAP.
3. Bias rule: price above VWAP → only look for sells; price below VWAP → only look for buys (no counter trades).
4. Trigger: price at/through the outer band (a candle closes outside the band = "extreme"), then a reversal candlestick pattern at the band.
5. Allowed patterns (only 6): bullish = hammer, morning star, bullish engulfing; bearish = inverted hammer (shooting-star type), evening star, bearish engulfing.
6. Entry: above the high of the reversal pattern (buy); SL below its low with a buffer of 0.03% of price (aggressive: 0.01%). For Nifty ~22,000: 0.01% ≈ 2 pts; speaker says 0.03% ≈ 7.5–8 pts, but 0.03% × 22,000 = 6.6 pts (transcript may be wrong).
7. Place SL and target immediately on entry; if SL spikes and then target would have hit, do NOT re-enter.
8. Claimed win rate 60–70% on average with ~1:2 RR.
9. Expect 2–3 SL in a row; position sizing must let you take the 4th trade.
10. Nifty "capacity": typical daily move 0.5%–1%; cannot move 5% every month (context for mean reversion).
11. Three SL-trailing methods promised — not in transcript (number not given).

**B. Rules**
| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R1 | BB(20,2) + VWAP mean-reversion scalp — long | intraday | Nifty (index/futures) | 1m | Price below VWAP; a candle closes below lower BB; next a hammer / morning star / bullish engulfing forms; buy on break of pattern high | Pattern low − 0.03% (aggressive 0.01%) | Target 1:2 RR | Only buys below VWAP; no re-entry after spike-SL | 1m OHLCV, VWAP, BB | yes | 60–70% win rate at 1:2 | high |
| R2 | Same — short | intraday | Nifty | 1m | Price above VWAP; candle closes above upper BB; inverted hammer / evening star / bearish engulfing; sell on break of pattern low | Pattern high + 0.03% | 1:2 RR | Only sells above VWAP | same | yes | 60–70% | high |

**C. Forecasts:** none.

**D. Comment:** Clean, fully specified mean-reversion scalp — one of the most testable rules in the packet. Weakness: 1:2 targets on 1-min with 60–70% win rate is an aggressive claim; costs/slippage on 1m will matter a lot; buffer arithmetic is off.

---

### Video 3: VWAP + Liquidity Strategy for NIFTY || High Probability Intraday Trading Setup | The Chart Soldier | Uhzm74zHQmI
Useful: YES

**A. Key points**
1. Nifty intraday VWAP reversal (VWAP cross) setup, aimed at option buying.
2. No trades before 10:30 AM (even a 10:25 signal is skipped).
3. Long: price has been below VWAP; a strong bullish candle closes above VWAP; entry when the next candle breaks that candle's high; SL = that candle's low with small buffer; target min 1:2, or nearest swing high / resistance.
4. Short: mirror — strong red candle closes below VWAP; entry on break of its low; SL its high; target min 1:2 or intraday low/support.
5. Must wait for candle close; entering intrabar is called a loss source.
6. Max 2 trades per day in any condition.
7. If market has already swung both sides of VWAP (whipsaw), reduce quantity or skip.
8. Follow one index only (Nifty recommended) and one setup for 2–3 months.
9. Claims: 80% of market time sideways; reversal probability 60–80% (varies by month); trend/continuation probability 10–20%; 2–3 months per year when no setup works.
10. "Liquidity" in title not explained in transcript.

**B. Rules**
| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R1 | VWAP cross reversal long | intraday | Nifty (via options buying) | number not given (intraday chart) | After 10:30, price below VWAP, strong green candle closes above VWAP; buy on break of its high | Signal candle low − small buffer (buffer number not given) | Min 1:2 or swing high/resistance | Max 2 trades/day; skip if whipsaw both sides | Intraday OHLCV, VWAP | yes | 60–80% reversal probability | high |
| R2 | VWAP cross reversal short | intraday | Nifty | number not given | After 10:30, strong red candle closes below VWAP; sell on break of its low | Signal candle high + buffer | Min 1:2 or intraday low/support | Same | Same | yes | same | high |

**C. Forecasts:** none.

**D. Comment:** Simple and codable; the 10:30 start + 2-trade cap are useful filters. Weakness: "strong candle" undefined, timeframe not stated; the "80% sideways" stat is a generic claim with no source.

---

### Video 4: The BEST Volume Profile Trading Guide You'll EVER FIND | Data Trader | Xa2fB097ajs
Useful: YES

**A. Key points**
1. Volume profile = volume by price (vs normal volume = volume by time). High-volume nodes slow price; low-volume nodes let price move fast.
2. Tool settings: Fixed Range Volume Profile, Row Size = 60, Value Area = 70%.
3. Apply profile to the previous full session (first to last candle); use its POC, VAH, VAL to trade today. Chart TF can be 5m/10m/15m/45m/1h (example 15m).
4. Above VAH = premium, below VAL = discount (relative).
5. Strategy 1 — POC bounce: previous session must close OUTSIDE its value area (if it closed inside, invalid). Wait for price to travel to the POC; take a reaction candle (e.g. bullish engulfing) at POC; SL just beyond POC; TP 2R.
6. Strategy 2 — Reversal (back into value): previous session closed INSIDE value area. Price goes outside VAH/VAL; wait for a candle BODY to close back inside the VA (wick alone not valid); enter toward the value area; SL at swing high/low; TP 2R.
7. Strategy 3 — Breakout: price moves well beyond VAH/VAL, pulls back to that level and holds, then makes a higher high (bull) / lower low (bear) = break of structure; enter; SL just beyond the structure break; TP 2R.
8. The three are one system; pick setup by where price is. Example day: reversal −1R, breakout +2R = +1R net.

**B. Rules**
| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R1 | POC bounce | intraday | any (examples look global) | 5m–1h (example 15m) | Previous session closed outside VA; price returns to prior POC; enter on reaction candle (e.g. engulfing) in rejection direction | Slightly beyond POC | 2R | Prior close outside VA required | Intraday OHLCV, volume-at-price (row 60, VA 70%) | yes | "high win rate" (number not given) | high |
| R2 | Value-area re-entry reversal | intraday | any | 5m–1h | Previous session closed inside VA; price trades outside VAH/VAL; enter when a candle body closes back inside VA | Swing high/low of excursion | 2R | Body close, not wick | Same | yes | "high win rate" | high |
| R3 | VA breakout + structure | intraday | any | 5m–1h | Price breaks well beyond VAH/VAL, pulls back and holds the level, then HH (long)/LL (short); enter on structure break | Just beyond the structure break | 2R | "Well beyond" not quantified | Same | partly | none | medium |

**C. Forecasts:** none.

**D. Comment:** Very well-specified volume-profile playbook, fully codable with prior-day POC/VAH/VAL. R2 is close to the known "80% rule" in Market Profile — good to test on Nifty futures. Weakness: "well beyond" and "holds" undefined in R3; no time filter or max trades.

---

### Video 5: Options Trading Strategy Explained | Stop Guessing, Start Planning the Best Trades in Market | Virendra Pandey | YO8FtSB5Rp0
Useful: YES

**A. Key points**
1. Nifty options, 5-min chart. Wait for the first 5m candle (9:15–9:20); take the index OPENING price and pick the nearest 50-pt strike as ATM (example open ~25,930 → 25,950; another day ~26,066 → 26,050) (transcript says "ITM", likely ATM — transcript may be wrong).
2. Lock that strike's CE and PE for the whole day; never change strike during the day. Use current expiry (same expiry kept).
3. On each option premium chart plot 21 EMA and 34 EMA. Ignore index/futures chart.
4. Seller rule: mark the low of the option's 9:15 5m candle; when premium breaks below that low → sell; initial SL = that candle's high; trail with 34 EMA: if a candle closes above 34 EMA, exit when the next candle breaks its high; otherwise hold all day.
5. Buyer rule: premium trading below both 21 and 34 EMA; then a candle breaks upward — enter above that breakout candle's high; exit when premium closes below 21 EMA. Re-entries allowed on new setups.
6. Examples: sell ~₹70 → ~₹45 (25–30 pts); buy ~₹200 → ~₹243–245 (~20%); sell ₹160 → ₹74 (80–90 pts); buy ₹110 → ₹194, re-buy ₹205 → ₹264; a cost-to-cost exit.
7. Claims: success rate 80–90%; daily goal avg 1% of capital; made ~1.3% one day; one sell gave ~0.75%.
8. Claim 90–95% of F&O traders lose (generic).

**B. Rules**
| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R1 | Opening-ATM strike lock | options | Nifty weekly options | 5m | Strike = 50-pt strike nearest to 9:15 open; trade only that CE & PE all day | — | — | No strike change intraday | Index open, option chain | yes | — | high |
| R2 | Option sell on 1st-candle-low break | options | Nifty ATM CE/PE (locked) | 5m | Sell when premium breaks below low of option's 9:15 5m candle | High of that 9:15 candle | Trail: after a close above 34 EMA, exit on break of that candle's high; else hold to close | Strike from R1 | 5m option premium OHLC, EMA 34 | yes | 80–90% success | high |
| R3 | Option buy on EMA reclaim | options | Nifty ATM CE/PE (locked) | 5m | Premium below 21 & 34 EMA, then breakout candle; buy above its high | number not given (implied: close below 21 EMA) | Exit when premium closes below 21 EMA | Re-entry allowed | 5m option OHLC, EMA 21/34 | partly | ~20% per trade examples | medium |

**C. Forecasts:** none.

**D. Comment:** Novel and testable: trading the locked ATM premium chart instead of the index. Weakness: buyer entry wording vague ("candle breaks upward"); seller and buyer rules can fire on the same strike simultaneously; 80–90% claim on handpicked days.

---

### Video 6: Once you master this strategy, trading becomes EASY | Real P&L | Trading Titans by InCred Money | YqD4R8sCHzc
Useful: PARTLY

**A. Key points**
1. Title's "simple 3-step setup" is not explained in the transcript (number not given).
2. "Trade to lose": risk ~1% of capital per trade and accept the loss before entry.
3. Move SL from original to entry "a little in favour" (slightly beyond breakeven) as soon as possible (trigger number not given).
4. Win rate = % trades in profit; accuracy = % trades executed exactly per rules (target 90–100% accuracy; win rate secondary).
5. Statistical claim: an accuracy claim needs ≥30 losing trades before it is credible ("80% confidence interval") — the stat framing is loose, but sample-size point is valid.
6. P&L audit method: from broker's yearly P&L take script name + absolute P&L; count contracts (255 contracts in example), win rate, average loss, biggest loser vs average loser (biggest loser ~5× average = red flag).
7. Speaker's actual win rate ~50% (he counts it as 35–40%) after 20 years.
8. Average up (add to winners), never average down; big gain example ₹1.5 lakh on ₹5 lakh account in a 5% market correction.
9. Claim: during Nifty −5% over 6 consecutive weekly red candles, they earned 7–20% of capital.
10. Claim: common belief "rupee depreciates → IT stocks rise" broke during record rupee depreciation (correlation unstable).
11. Don't read volume on 1-min candles (wrong volume).

**B. Rules**
| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R1 | 1% risk + early breakeven-plus SL | other | any | any | Per own setup | Initial 1% capital risk; move to entry + small buffer early (trigger number not given) | per setup | — | Trade log | partly | — | medium |
| R2 | P&L audit: biggest loser ≤ ~5× avg loser | other | any | yearly | — | — | — | Flag if biggest loss ≥5× avg loss | Broker P&L statement | yes | — | high |
| R3 | Min 30 losses before trusting accuracy stats | other | any | — | — | — | — | — | Backtest log | yes | — | high |
| R4 | Rupee–IT correlation unreliable | macro | India IT vs USDINR | multi-month | — | — | — | — | USDINR, Nifty IT | yes | CLAIM: correlation broke | low |

**C. Forecasts:** none.

**D. Comment:** Mostly mindset; the P&L-audit method and 30-loss sample rule are practical for checking any strategy. Weakness: the actual setup is never shown; confidence-interval stat is misused.

---

### Video 7: Trap Trading Strategy | 80% Accurate Fake Breakout Strategy | Price Lesson हिंदी | ZZmdF9hDEAw
Useful: YES

**A. Key points**
1. Real breakout: volume rises during the up-move; pullback to breakout level on small candles with LOW volume (below breakout volume); then a big green candle breaks the recent swing high with volume > pullback volume → buy.
2. Fake breakout: after breakout, pullback closes BELOW the breakout level with LARGE red volume bars; weak rally on small green candles with volume < red bars; mark swing low; big red candle closes below swing low with volume > previous few candles → sell.
3. Fake-breakout hotspots: previous day high/low, current day high/low (when broken directly), psychological round levels (e.g. 25,000).
4. Do NOT fade if price spends time above/below the level — that indicates a real breakout; trade with it.
5. BankNifty options (best accuracy there), 1-min chart: before 9:15 mark PDH, PDL, recent swing high/low. Mark high/low of first 1-min candle (or a group of consecutive same-colour opening candles).
6. When price breaks below that low and then a strong bullish candle (hammer, engulfing, morning star) forms → buy CE. SL = 10% of premium; target = swing high or 1:2 (e.g. premium 200 → SL 20, target 40). Mirror for the high implied (number not given).
7. Works only on small timeframes (most manipulation); beginners should avoid options.
8. Title claim: 80% accurate.

**B. Rules**
| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R1 | Volume-confirmed real breakout | intraday/swing | any | number not given | After breakout, pullback with volume < breakout volume; buy when big green candle closes above swing high with volume > pullback volume | number not given | number not given | — | OHLCV | yes | "most of the time" | medium |
| R2 | Volume-confirmed fake breakout short | intraday | any | number not given | Close back below breakout level on high red volume, weak low-volume bounce, then red candle closes below swing low with volume > prior few candles → sell | number not given | number not given | Best at PDH/PDL, day H/L, round numbers | OHLCV, PDH/PDL | yes | — | medium |
| R3 | BankNifty first-candle trap (long) | options | BankNifty CE | 1m | Price breaks below first 1m candle (or same-colour group) low, then strong bullish candle (hammer/engulfing/morning star) → buy CE | 10% of premium | Swing high or 1:2 (2× SL = 20% of premium) | Levels marked pre-open | 1m index + option premium | yes | 80% accuracy | high |
| R4 | Don't fade a level price accepts | intraday | any | any | If price spends time beyond level, trade breakout direction | number not given | number not given | "time" not quantified | OHLC | partly | — | low |

**C. Forecasts:** none.

**D. Comment:** R3 is a concrete, codable opening-range failure ("trap") with fixed premium-% risk. Volume-pattern rules are logical but need numeric definitions (e.g. volume vs 10-bar average). Weakness: "spends time" and "strong candle" undefined; no time cutoff.

---

### Video 8: Stoploss Trick : No Loss Stoploss in Trading | Crypto Trading in Delta Exchange India | Neeraj joshi | c53uc0V8PEk
Useful: PARTLY

**A. Key points**
1. Use ATR to size the stop if strategy doesn't define one. BTC 1-min ATR ~25–30 pts; speaker still uses a 500-pt stop (ATR timeframe for 500 not given).
2. Example: BTC long ~94,900, SL ~94,400 (safer 94,390), 10 lots, 15× leverage.
3. Use trailing stop = ATR-based distance (500 pts on BTC). Once price moves the trail distance beyond entry, SL is at/above entry → "no-loss" trade. Speaker's example: price 95,500 → SL 95,000.
4. SOL example: entry 141.39, initial SL ~139 (≈2 pts); trailing distance 1.2 (ATR based); later price 149.47, SL 148.47; ~84% profit (on leverage).
5. Risk: too-tight trailing stops get hit by noise.

**B. Rules**
| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R1 | ATR trailing stop | futures | Crypto perpetuals (BTC, SOL) | ATR TF number not given (1m ATR shown) | Any entry | Fixed distance ≈ ATR-based (BTC 500 pts; SOL 1.2) | Trail at fixed distance; exit when hit | Distance must be > noise | OHLC, ATR | partly | "no loss" after +1× trail move | medium |

**C. Forecasts:** none.

**D. Comment:** Standard trailing stop, nothing new. Weakness: the 500-pt stop isn't actually derived from the 27-pt 1m ATR shown; ATR multiple and timeframe missing; "no-loss" ignores gaps, fees and funding.

---

### Video 9: 10 Years of Option Selling Experience in 1 Strategy | Blaze Butterfly | Zero Adjustment | The Trading Scholar | cS8tk9_Y9zk
Useful: YES

**A. Key points**
1. "Blaze Butterfly" = Nifty broken-wing put ratio butterfly (1 : 2 : 1), no adjustments.
2. Entry: Monday, 3:30–3:35 PM, using NEXT week's expiry (8 DTE; Tuesday expiry). Backtests used 3:16 PM when market closed 3:30; speaker says market now closes 3:40 (transcript may be wrong / unverified).
3. Strikes: ATM = nearest 100-multiple strike (avoid 50s for liquidity). Buy 1 put ATM−200; sell 2 puts ATM−400; buy 1 put ATM−800 (i.e., 400 below the short strike). Example spot 23,100 → +22,900P, −2×22,700P, +22,300P.
4. Target = +1% of deployed capital; SL = −1% of deployed capital; hold up to Friday (duration ~5 days).
5. Entry filter: net credit must be ≤0.6% of capital (transcript says "6%" once, later "0.6%"); net debit ≤0.7%. If credit > 0.6%, shift all strikes further OTM in 100-pt steps until within limit, checking liquidity/OI at new strikes.
6. High VIX example: VIX 30.5 → first buy leg ~900 pts (~3.5%) below spot after shifting.
7. Capital example ~₹10 lakh margin, 10–11 lots.
8. Backtest claim: Jan–Aug 2026, 27 trades, 26 wins (96%), avg profit ₹9,000, avg loss ₹2,100 (reward:risk ~4.3:1, speaker says 1:4.5), >23% return in 2026; only one losing week.

**B. Rules**
| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R1 | Blaze put butterfly 1:2:1 (200/400 wings) | options | Nifty weekly options | Weekly, entry Mon 8 DTE | Mon 3:30–3:35 PM (backtest 3:16): +1P(ATM−200), −2P(ATM−400), +1P(ATM−800); ATM = nearest 100 | −1% of deployed capital | +1% of capital, else exit by Friday | Net credit ≤0.6% & debit ≤0.7% of capital; else shift strikes 100 pts OTM; liquid strikes only | Nifty option chain EOD/intraday, margin data, VIX | yes | 96% win (26/27), avg win ₹9k vs loss ₹2.1k, >23% YTD 2026 | high |

**C. Forecasts:** none.

**D. Comment:** The most backtest-ready options rule in the packet: exact strikes, time, filters, exits. Weakness: 27 trades is a tiny sample (only 1 loss); broken lower wing means a large gap-down loss (≈200 pts × lots) that 8 months of 2026 may not have shown; market-close time claim needs checking.

---

### Video 10: FREE Masterclass: Swing Trading Multi-Year Breakout Strategy Revealed! | Dhan | dEvF8biE02M
Useful: PARTLY

**A. Key points**
1. Positional/swing breakout on stocks using only price + volume (no indicators).
2. Setup: multi-year horizontal consolidation; resistance must be at least 5 years old.
3. Resistance must be the ALL-TIME HIGH (not a base after a crash). Stocks that fell ~90% and are basing (example Vi, ₹300–400 → ₹10) are excluded.
4. Resistance need not be repeatedly tested (e.g. 2016 high, retested only in 2026 is fine).
5. Breakout must have strong volume (multiple not given).
6. No market-cap filter.
7. Hold 6–8 months; multibagger definition = ≥100% in 2 years; claims some cases >200% within a year.
8. Allocation: 30% of capital to swing trades; only 5–7 trades a year.
9. Breakout-vs-fakeout rules exist; transcript cuts off at "candle closes hardly 10–20% above resistance…" (transcript may be wrong; rule not given). Claim: rules improve accuracy from 50% to 60%.
10. Entry/target/SL/trailing details promised but cut off (number not given).

**B. Rules**
| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R1 | 5-year ATH consolidation breakout | positional | Indian stocks (any cap) | Weekly/monthly (implied) | Buy on breakout above all-time high that has capped price ≥5 years, with strong volume | number not given | Hold 6–8 months (target number not given) | Resistance = ATH; not a post-crash base; volume multiple not given | Long-history OHLCV (10+ yrs) | partly | 100%+ in 2 yrs possible; accuracy 50→60% with fakeout rules | medium |

**C. Forecasts:** none.

**D. Comment:** Logical idea (long base at ATH = no overhead supply) and easy to scan. Weakness: core entry/fakeout/SL rules were cut off; survivorship bias in "20 examples".

---

### Video 11: 99% of Traders Get Risk-Reward Ratios Wrong | Ft. Rajesh Jain | Upsurge Club | fpJzyzf5ve8
Useful: PARTLY

**A. Key points**
1. Claim: RR determines accuracy — 1:1 → ~100% (with indicators 85–90%), 1:2 → 70%, 1:3 → 50% (stated as universal; not true in general).
2. Worked example (10 trades, ₹5 risk): 1:1 @100% → ₹50; 1:2 @70% → ₹55; 1:3 @50% → ₹50. Conclusion: 1:1 to 1:1.5 is best for beginners/psychology.
3. Setup: a moving average (settings not given) + MACD. Buy when price crosses and a candle closes above the MA AND MACD gives a buy crossover; entry on break of signal candle high; SL = "other end of the moving average" (unclear — maybe a second MA/band); target 1:1 (can run to 1:3). Sell = mirror (close below MA, MACD sell, break of low).
4. MACD filter: buy crossovers that occur "inside" (below) the divergence/zero area succeed; sell crossovers from above succeed; crossovers on the wrong side fail (exact definition unclear).
5. Skip a sell if the signal candle opened = its low (gap-down then rising); sells should come from above.
6. Timeframes shown: 1m and 15m; also applied to natural gas, commodities, crypto.
7. Claim: 85–90% accuracy and RR up to 1:3.

**B. Rules**
| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R1 | MA + MACD crossover with candle-break entry | intraday | Any (indices, commodities, crypto) | 1m / 15m | Close above MA + MACD bullish cross (below zero line implied) → buy on break of signal candle high; mirror for sells | "Other end" of MA (number not given) | 1:1 (optionally trail to 1:3) | Skip sell if signal candle open = low; MA/MACD settings not given | OHLC, MA, MACD | partly | 85–90% accuracy | low |
| R2 | RR-vs-accuracy claim | other | any | any | — | — | — | — | Any backtest | yes | 1:1→100%, 1:2→70%, 1:3→50% | medium |

**C. Forecasts:** none.

**D. Comment:** The RR→win-rate table is presented as law but depends entirely on the setup — worth testing only as a claim. The MACD-zero-line filter is a reasonable idea but settings are missing. Weakness: "100% accuracy" talk is a red flag.

---

## 1. Top 10 most promising rules

1. **V9-R1 Blaze put butterfly** — fully specified (time, DTE, strikes, credit filter, 1%/1% exits); directly backtestable on Nifty option data.
2. **V2-R1/R2 BB(20,2)+VWAP 1m mean-reversion** — exact settings, pattern list, % buffer; easy to code.
3. **V4-R2 Value-area re-entry** — classic Market Profile edge, exact settings (row 60, VA 70%, body close).
4. **V4-R1 POC bounce with prior-close-outside-VA filter** — clear precondition that is easy to test.
5. **V5-R2 Locked-ATM option sell on first-candle-low break** — novel premium-chart approach with exact SL and EMA34 trail.
6. **V1-R1 First-hour range breakout + FVG retest** — mechanical ORB variant with precise candle filter.
7. **V7-R3 BankNifty first-candle trap** — fixed 10% premium SL / 20% target, simple opening logic.
8. **V3-R1/R2 VWAP cross after 10:30, max 2 trades** — time filter + trade cap make it robust and simple.
9. **V10-R1 5-year ATH consolidation breakout** — easy stock scan, logical (no overhead supply), positional.
10. **V4-R3 VA breakout + structure** — completes the VP system; needs quantifying "well beyond".

## 2. CSV

```csv
packet,video_id,title,rule,type,market,timeframe,entry,stop,exit,conditions,data_needed,testable,claim,clarity
Packet_2026-12-06_04,TFUYy2qzfl0,"My Secret MBP Concept Setup Revealed | How I Catch Big Moves","First-hour range breakout + FVG retest",intraday,"Gold (shown); any","1st 1h candle range; execute 5m (or 3m)","After 5m close beyond 1h high/low, FVG forms in breakout leg; on retrace into FVG enter at close of full-body candle or candle with opposing wick < 0.5x body","Long: below FVG low; short: above FVG high (alt: rejection candle extreme)","1:2 to 1:3 RR","Breakout must occur first; FVG must exist; gold day starts 4:30 AM (timezone not given)","5m + 1h OHLC, session start",yes,"Examples 1:6.85 and 1:10 in 8-15 candles",medium
Packet_2026-12-06_04,TFUYy2qzfl0,"My Secret MBP Concept Setup Revealed | How I Catch Big Moves","Classic breakout with confirmation candle","intraday/swing",any,any,"Breakout candle closes above level; enter when next candle closes above breakout candle high (mirror for breakdown)",number not given,number not given,none,OHLC,yes,none,high
Packet_2026-12-06_04,TXG4FAHKZrk,"The Boring Trading Strategy that Actually Works (No one will tell you)","BB(20,2,SMA)+VWAP mean-reversion scalp long",intraday,Nifty,1m,"Price below VWAP; candle closes below lower BB; then hammer/morning star/bullish engulfing; buy on break of pattern high","Pattern low minus 0.03% (aggressive 0.01%)",1:2 RR,"Only buys below VWAP; BB middle line off; no re-entry after spike SL","1m OHLCV, VWAP, Bollinger Bands",yes,"60-70% win rate at 1:2",high
Packet_2026-12-06_04,TXG4FAHKZrk,"The Boring Trading Strategy that Actually Works (No one will tell you)","BB(20,2,SMA)+VWAP mean-reversion scalp short",intraday,Nifty,1m,"Price above VWAP; candle closes above upper BB; then inverted hammer/evening star/bearish engulfing; sell on break of pattern low","Pattern high plus 0.03% (aggressive 0.01%)",1:2 RR,"Only sells above VWAP","1m OHLCV, VWAP, Bollinger Bands",yes,"60-70% win rate at 1:2",high
Packet_2026-12-06_04,Uhzm74zHQmI,"VWAP + Liquidity Strategy for NIFTY || High Probability Intraday Trading Setup","VWAP cross reversal long",intraday,"Nifty (options buying)",number not given,"After 10:30; price below VWAP then strong green candle closes above VWAP; buy on break of its high","Signal candle low minus small buffer","Min 1:2 or swing high/resistance","No trades before 10:30; max 2 trades/day; reduce size or skip after whipsaw","Intraday OHLCV, VWAP",yes,"Reversal probability 60-80%; market sideways 80%",high
Packet_2026-12-06_04,Uhzm74zHQmI,"VWAP + Liquidity Strategy for NIFTY || High Probability Intraday Trading Setup","VWAP cross reversal short",intraday,"Nifty (options buying)",number not given,"After 10:30; strong red candle closes below VWAP; sell on break of its low","Signal candle high plus small buffer","Min 1:2 or intraday low/support","Same as long","Intraday OHLCV, VWAP",yes,"Reversal probability 60-80%",high
Packet_2026-12-06_04,Xa2fB097ajs,"The BEST Volume Profile Trading Guide You'll EVER FIND","POC bounce",intraday,any,"5m-1h (example 15m)","Prior session closed outside value area; price reaches prior POC; enter on reaction candle (e.g. engulfing)","Slightly beyond POC",2R,"Profile on full prior session; row size 60; VA 70%","Intraday OHLCV, volume at price",yes,"High win rate (number not given)",high
Packet_2026-12-06_04,Xa2fB097ajs,"The BEST Volume Profile Trading Guide You'll EVER FIND","Value-area re-entry reversal",intraday,any,"5m-1h","Prior session closed inside VA; price trades outside VAH/VAL; enter when candle body closes back inside VA","Swing high/low of excursion",2R,"Body close required, wick not valid","Intraday OHLCV, volume at price",yes,"High win rate (number not given)",high
Packet_2026-12-06_04,Xa2fB097ajs,"The BEST Volume Profile Trading Guide You'll EVER FIND","VA breakout + break of structure",intraday,any,"5m-1h","Price breaks well beyond VAH/VAL, pulls back and holds level, then HH (long) or LL (short); enter","Just beyond structure break",2R,"'Well beyond' and 'holds' not quantified","Intraday OHLCV, volume at price",partly,"Example day -1R +2R = +1R",medium
Packet_2026-12-06_04,YO8FtSB5Rp0,"Options Trading Strategy Explained | Stop Guessing, Start Planning the Best Trades in Market","Opening-ATM strike lock",options,"Nifty weekly options",5m,"Strike = 50-pt strike nearest 9:15 open; trade only that CE and PE all day",none,none,"No strike change intraday; same expiry","Index open, option chain",yes,none,high
Packet_2026-12-06_04,YO8FtSB5Rp0,"Options Trading Strategy Explained | Stop Guessing, Start Planning the Best Trades in Market","Option sell on 9:15 candle low break",options,"Nifty locked ATM CE/PE",5m,"Sell when premium breaks below low of option's 9:15 5m candle","High of 9:15 5m candle","Trail with 34 EMA: after close above 34 EMA exit on break of that candle's high; else hold to close","Strike from opening-ATM lock","5m option OHLC, EMA 34",yes,"80-90% success; daily goal 1% of capital",high
Packet_2026-12-06_04,YO8FtSB5Rp0,"Options Trading Strategy Explained | Stop Guessing, Start Planning the Best Trades in Market","Option buy on 21/34 EMA reclaim",options,"Nifty locked ATM CE/PE",5m,"Premium below 21 and 34 EMA; buy above high of the upside breakout candle","number not given (implied 21 EMA close)","Exit when premium closes below 21 EMA","Re-entries allowed","5m option OHLC, EMA 21/34",partly,"~20% per trade in examples",medium
Packet_2026-12-06_04,YqD4R8sCHzc,"Once you master this strategy, trading becomes EASY | Real P&L","1% risk + early breakeven-plus SL",other,any,any,"Per own setup","1% of capital initially; move to entry plus small buffer early (trigger not given)",per setup,none,Trade log,partly,none,medium
Packet_2026-12-06_04,YqD4R8sCHzc,"Once you master this strategy, trading becomes EASY | Real P&L","P&L audit: biggest loser vs average loser",other,any,yearly,none,none,none,"Red flag if biggest loss >= ~5x average loss","Broker yearly P&L",yes,none,high
Packet_2026-12-06_04,YqD4R8sCHzc,"Once you master this strategy, trading becomes EASY | Real P&L","Need >=30 losses before trusting accuracy",other,any,none,none,none,none,none,"Backtest log",yes,"80% confidence after 30 losses",high
Packet_2026-12-06_04,YqD4R8sCHzc,"Once you master this strategy, trading becomes EASY | Real P&L","Rupee depreciation vs IT stocks correlation unreliable",macro,"Nifty IT vs USDINR",multi-month,none,none,none,none,"USDINR, Nifty IT",yes,"Correlation broke during record rupee depreciation",low
Packet_2026-12-06_04,ZZmdF9hDEAw,"Trap Trading Strategy | 80% Accurate Fake Breakout Strategy","Volume-confirmed real breakout","intraday/swing",any,number not given,"After breakout, pullback with volume below breakout volume; buy when big green candle closes above swing high with volume > pullback volume",number not given,number not given,none,OHLCV,yes,"Works most of the time",medium
Packet_2026-12-06_04,ZZmdF9hDEAw,"Trap Trading Strategy | 80% Accurate Fake Breakout Strategy","Volume-confirmed fake breakout short",intraday,any,number not given,"Close back below breakout level on high red volume; weak low-volume bounce; sell when red candle closes below swing low with volume > prior few candles",number not given,number not given,"Best at PDH/PDL, current day H/L, round numbers like 25000","OHLCV, PDH/PDL",yes,none,medium
Packet_2026-12-06_04,ZZmdF9hDEAw,"Trap Trading Strategy | 80% Accurate Fake Breakout Strategy","BankNifty first-candle trap long",options,"BankNifty CE",1m,"Price breaks below first 1m candle (or same-colour group) low then strong bullish candle (hammer/engulfing/morning star); buy CE","10% of premium","Swing high or 1:2 (20% of premium)","PDH/PDL and swings marked pre-open","1m index + option premium",yes,"80% accuracy",high
Packet_2026-12-06_04,ZZmdF9hDEAw,"Trap Trading Strategy | 80% Accurate Fake Breakout Strategy","Don't fade a level price accepts",intraday,any,any,"If price spends time beyond level, trade breakout direction",number not given,number not given,"'Time' not quantified",OHLC,partly,none,low
Packet_2026-12-06_04,c53uc0V8PEk,"Stoploss Trick : No Loss Stoploss in Trading | Crypto Trading in Delta Exchange India","ATR-based trailing stop",futures,"Crypto perpetuals (BTC, SOL)","ATR timeframe not given",Any entry,"Fixed ATR-based distance (BTC 500 pts; SOL 1.2)","Trail at fixed distance; exit when hit","Distance must exceed noise; 15x leverage shown","OHLC, ATR",partly,"No-loss once price moves 1x trail distance",medium
Packet_2026-12-06_04,cS8tk9_Y9zk,"10 Years of Option Selling Experience in 1 Strategy | Blaze Butterfly | Zero Adjustment","Blaze put butterfly 1:2:1",options,"Nifty weekly options","Weekly; entry Monday 8 DTE","Mon 3:30-3:35 PM (backtest 3:16 PM): buy 1 put ATM-200, sell 2 puts ATM-400, buy 1 put ATM-800; ATM = nearest 100","-1% of deployed capital","+1% of capital, else exit by Friday","Net credit <=0.6% and debit <=0.7% of capital; else shift strikes 100 pts OTM; liquid strikes only","Nifty option chain, margin, VIX",yes,"Jan-Aug 2026: 26/27 wins (96%), avg win Rs 9000, avg loss Rs 2100, >23% return",high
Packet_2026-12-06_04,dEvF8biE02M,"FREE Masterclass: Swing Trading Multi-Year Breakout Strategy Revealed!","5-year ATH consolidation breakout",positional,"Indian stocks (any cap)","Weekly/monthly (implied)","Buy on breakout above all-time high that capped price >= 5 years, with strong volume",number not given,"Hold 6-8 months (target not given)","Resistance must be ATH; exclude post-crash bases; 30% capital in swing; 5-7 trades/yr","10+ yrs OHLCV",partly,"100%+ in 2 years; accuracy 50% to 60% with fakeout rules",medium
Packet_2026-12-06_04,fpJzyzf5ve8,"99% of Traders Get Risk-Reward Ratios Wrong | Ft. Rajesh Jain","MA + MACD crossover candle-break entry",intraday,"Any (index, commodities, crypto)","1m / 15m","Close above MA plus MACD bullish cross (below zero implied); buy on break of signal candle high; mirror for sells","Other end of MA (not defined)","1:1 (optionally to 1:3)","Skip sell if signal candle open = low; MA/MACD settings not given","OHLC, MA, MACD",partly,"85-90% accuracy",low
Packet_2026-12-06_04,fpJzyzf5ve8,"99% of Traders Get Risk-Reward Ratios Wrong | Ft. Rajesh Jain","RR determines accuracy",other,any,any,none,none,none,none,"Any backtest",yes,"1:1 ~100%, 1:2 70%, 1:3 50%",medium
```

ALL VIDEOS DONE: 11
