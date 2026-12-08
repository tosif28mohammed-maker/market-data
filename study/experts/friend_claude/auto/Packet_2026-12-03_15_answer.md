# Packet_2026-12-03_15 — Analysis (17 videos)

Notes on format: every rule in section B is written as
Rule / Type / Market / Timeframe / Entry / Stop / Exit / Conditions / Data needed / Testable / Claim / Clarity.
"(transcript may be wrong)" = auto-caption number that looks garbled. "number not given" = speaker gave no number.

---

### Video 1: Open Interest और Volume और Change in OI ऐसे काम करता | Option Chain Data देख कर Trading करो part 25 | Trade With Oi DATA | Q-Xcw-00kgQ
Useful: PARTLY

A. Key points
1. Resistance strike = call strike where volume, OI and change-in-OI are ALL the highest at the same time (example: 24200).
2. Support strike = put strike where volume, OI and change-in-OI are all highest (examples: 24800; also 23900/24000; "24900" was said as support while 24200 was resistance, which is impossible, so that one is probably 23900 (transcript may be wrong)).
3. Plan entry when price comes near the strong resistance; target is the nearest strong support where put volume is shifting (example: forecast posted at "9:2" (transcript may be wrong, likely 9:20) for a move from 24200 to 24000; 24200 premium went 110 → 230).
4. Volume vs contracts rule: if volume is high but OI (contracts) does NOT rise, treat it as positions EXITING, not fresh positions. Only count as active/fresh when OI also rises. Example: contracts 35,000 on one side vs 51,000 on the other.
5. Support-break rule: a "strong" put support that price has already pierced (24800 support, day low 24680 (heard "2468"), i.e. about 100 points below) is not really strong; if volume/change-OI is shifting to a lower strike, expect the support to break.
6. Target = NEAREST strike with big volume/OI in the trade direction (24700, OI 1,21,000 contracts), not a far strike like 24500.
7. Entry needs a "spike" confirmation: premium jumps on a volume surge (example 100 → 110 → 120 within 2–3 minutes); for the breakdown, spike momentum below 24800 was required; entry was 24850 put.
8. No counter-trade when premium is choppy after target is hit.

B. Rules
- R1.1 OI-resistance short | options | Nifty weekly options | intraday (time frame of chart number not given) | when spot approaches call strike that has highest volume AND highest OI AND highest change-OI, buy ATM/near put (or short) after a premium spike on volume | stop number not given | exit at nearest put strike with highest volume/OI (example 24200 → 24000) | all three call-side metrics must be max at the same strike; no strong support in between | live option chain volume, OI, change-OI per strike; spot; option premium tick data | partly | example premium 110→230 | medium
- R1.2 OI-support long (mirror) | options | Nifty | intraday | near put strike with highest volume+OI+change-OI, buy call after spike | number not given | nearest call strike with highest volume/OI | same as R1.1 mirrored | same | partly | none | medium
- R1.3 Volume-without-OI = exit flow | options/futures | Nifty options | intraday | filter, not entry: if strike volume rises but OI flat/falling, classify as unwinding and do not treat that strike as live S/R | n/a | n/a | compare volume vs change in contracts (example 35,000 vs 51,000) | per-strike volume + OI snapshots every few minutes | yes | none | medium
- R1.4 Pierced-support breakdown | options | Nifty | intraday | if put "support" strike (max vol/OI/COI) has already been traded through by ~100 pts and volume/COI shifts to a lower strike, buy put once spike momentum appears below that strike (example 24850 PE below 24800) | number not given | nearest lower strike with heavy volume/OI (24700, 1.21 lakh contracts) | price must have pierced the support once before; volume shifting lower | per-strike vol/OI/COI time series, spot 1-min | yes | example trade hit 24700 | medium
- R1.5 Spike entry trigger | options | Nifty options | 1–3 min | enter only when premium jumps ~10% in steps (100→110→120) within 2–3 minutes on a volume burst | number not given | number not given | used for expiry "hero-zero" trades | option tick/1-min premium + volume | yes | "big advantage" (no stat) | medium

C. Forecasts to track: none dated (all past examples).

D. Comment: The 3-way filter (volume + OI + change-OI max at same strike) and "volume without OI rise = exit" are specific and testable. Weak: levels in the transcript are contradictory (24200 resistance with 24900 support), no stop-loss, and results are cherry-picked screenshots.

---

### Video 2: I Backtested This Market Structure Strategy 100 Times… Here's What Happened | CapMint Trading | Q5J7Xs1K9Uc
Useful: YES

A. Key points
1. Pure price action. Uptrend = higher highs + higher lows; downtrend = lower highs + lower lows.
2. A swing low is "valid" only after price CLOSES above the prior high (and then comes down). A wick above does not count.
3. No trade until the current valid high (or low) is broken by a close.
4. Swing Failure Pattern (SFP): price makes a lower low (wick) below a swing low but closes back above it → reversal long. Example: Nifty 1-hour.
5. SFP trade: target previous swing high, stop below the swing low.
6. Demand zone = the base (last red candle) right before the big green impulse that made the new high. On revisit + rejection, buy; stop below zone; target previous swing high. Examples gave 1:4 and 1:2.
7. Supply zone mirror: base before the impulse down; first gap-down candle also counts as supply. Enter around close of the candle after the bearish rejection candle; stop above zone; target previous swing low.
8. Breaking a valid high = structural change to uptrend.
9. Title claims "backtested 100 times" but no win rate, sample stats or results are given (number not given).

B. Rules
- R2.1 Close-confirmed structure | swing | Nifty | 1H | a swing low/high is valid only after a candle CLOSE beyond the previous opposite swing; trade only in the direction of the last close-confirmed break | n/a | n/a | wicks don't count | OHLC 1H | yes | none | high
- R2.2 Swing Failure long | swing | Nifty (works for any) | 1H | price wicks below prior swing low but candle closes back above it → buy at close | below the SFP wick low | previous swing high | prior trend down or within range | OHLC 1H | yes | "high chance of reversal" (no number) | high
- R2.3 Swing Failure short (mirror) | swing | Nifty | 1H | wick above prior swing high, close back below → sell at close | above the wick high | previous swing low | – | OHLC 1H | yes | none | high
- R2.4 Demand-zone retest long | swing | Nifty | 1H | zone = last red candle before impulse that made a new valid high; buy on rejection candle at zone | below zone low | previous swing high | uptrend intact (HH/HL); valid high broken first | OHLC 1H | yes | example R:R 1:4 and 1:2 | high
- R2.5 Supply-zone retest short | swing | Nifty | 1H | zone = last green candle before impulse down, or first gap-down candle; enter at close of the candle after a bearish rejection at zone | above zone high | previous swing low | downtrend (LH/LL) | OHLC 1H incl. gaps | yes | none | high

C. Forecasts: none.

D. Comment: Clean, fully codable SMC-lite system with close-based confirmation (removes wick noise). Weak: "100 backtests" in the title but zero statistics shown; zone definition ("base candle") needs exact rule for multi-candle bases.

---

### Video 3: Nifty 26000 Rejected Again! Is a Bigger Fall Coming? | The N Show | Neeraj Bajpai | Ux4OXzfb4Nk
Useful: PARTLY

A. Key points
1. Session of 1 Dec 2026: Bank Nifty closed about 600 points down (619 pts); small caps about +1%.
2. Most of the drop came in the LAST candle (closing/cash-settlement window), driven by futures trades.
3. Nifty failed near 26000 on 25, 26, 27, 30 Nov and again 1 Dec → repeated rejection, "close not good".
4. FII index-futures short build-up above 1 lakh contracts (said "yesterday").
5. Call premiums of ~70 went to zero same day.
6. ICICI Bank about −5.25% (heard "सवा5%").
7. RBI policy Friday 10:00 AM (likely 4 Dec 2026).
8. Fed: if the Fed cuts 0.5% it could be a "big shock" for India; otherwise gold/commodity side looks like bottom formation (logic unclear).
9. India 10Y bond yield 7.28% (heard "728"); USD/INR ~92.68 (heard "92 92 68 68") (transcript may be wrong).

B. Rules
- R3.1 Repeated-rejection bias | positional/macro | Nifty | daily | after ≥4–5 failed closes above a round level (26000) within ~1 week, keep short/neutral bias until a daily close above it | number not given | number not given | FII index-futures net short >1 lakh contracts adds weight | daily closes, FII F&O participant data | partly | none | medium
- R3.2 Last-candle futures move | intraday | Bank Nifty | 15-min / last 30 min | big daily moves concentrated in the final candle signal futures-driven flow; watch last 15–30 min | n/a | n/a | number not given | intraday OHLC + futures volume | partly | observation | low

C. Forecasts to track
- Nifty 26000 acting as resistance (from 1 Dec 2026, horizon days–weeks).
- RBI policy Friday 10:00 (likely 4 Dec 2026) – possible support event.
- Fed meeting (Dec 2026): a 0.5% cut = negative shock for Indian market (speaker view).

D. Comment: Mostly daily commentary; useful datapoint is FII short >1 lakh contracts + repeated 26000 failure. The Fed "0.5% cut = shock" logic is not explained and looks backward.

---

### Video 4: How Professionals Analyze the Options Chain | Open Interest Explained | Chart Padhna Sikho | VILApn5IlCA
Useful: PARTLY

A. Key points
1. OI = number of open positions at a strike; shown in quantity (or lakh). Nifty lot = 65, so 2 contracts = 130 OI.
2. Example: call OI 5.6 lakh vs put OI 3.2 lakh at one strike.
3. Selling 1 lot needs margin ~₹1.5 lakh; buying 1 lot at ₹100 premium = ₹6,500. Speaker treats OI as "sellers' interest" (big players).
4. Highest call OI strike = likely resistance: 24300 (130 lakh), second 24500 (128 lakh); spot was 125 points below 24300; 24300 CE premium ~51.
5. Breakout detection: as price approaches the resistance strike, if its OI starts FALLING and change-OI turns negative while the next strike's OI rises (24500 from 128 to 150–200 lakh; heard as "₹128000 → 1.5 lakh, 2 lakh" (transcript may be wrong)), sellers are running → breakout likely.
6. Low put OI = weak support.
7. Plot OI strikes on 5-min chart; combine with price action.
8. OI changes every 10–15 minutes live.

B. Rules
- R4.1 Max call OI = resistance | options/intraday | Nifty | 5-min | sell/avoid longs near strike with highest call OI | number not given | number not given | strike within ~125 pts of spot | option chain OI per strike, 5-min spot | yes | none | high
- R4.2 OI-migration breakout | intraday/options | Nifty | 5-min | buy (call) when price approaches max-call-OI strike AND that strike's change-OI turns negative AND next higher strike's OI rises | number not given | next higher OI strike (e.g. 24500) | both conditions simultaneously | per-strike OI time series (≤15-min snapshots) | yes | none | medium
- R4.3 Mirror for puts | intraday/options | Nifty | 5-min | max put OI = support; falling put OI + negative change-OI at that strike while lower strike OI rises = breakdown | number not given | next lower OI strike | – | same | yes | none | medium

C. Forecasts: "maybe gap-up tomorrow" (no date) – not trackable.

D. Comment: Standard OI reading; the useful part is the OI-migration breakout trigger (R4.2). Weak: "high OI = sellers" assumption; Video 17 correctly notes OI is equal for buyers and sellers.

---

### Video 5: How Grid Strategy Works in Nifty | Full Breakdown | joshiQuant | _OaFrOSR8ZI
Useful: YES

A. Key points
1. Grid = lines at fixed intervals around a base (reference) line; example base 17,000, interval 500 (16,500 / 17,500 / 18,000...).
2. Classic grid is mean-reverting: sell each 500 up, buy each 500 down, target = one grid (500 pts), usually NO stop-loss; optional "exit grid" level to cut all.
3. Speaker's version is DIRECTIONAL with SL and target: when a candle CLOSES beyond the next grid line (base ±500), enter in that direction; SL = entry −500, target = entry +500 (mirror for shorts).
4. Entry on candle close only (a touch is not enough). SL/target are exact price levels; on a big gap, exit at the gap price.
5. Examples: buy at close 17,557 → SL 17,057, TP 18,057; sell at close 17,043 → SL 17,543, TP 16,543.
6. Better to use a percentage interval instead of fixed 500 points (percentage number not given).
7. Optional martingale: once, double position size after a loss.
8. Claim: options tend to mean-revert because most options expire at zero.

B. Rules
- R5.1 Classic mean-revert grid | positional/futures | Nifty | any | sell each +500 grid level, buy each −500 grid level from base | none (or exit-grid level, number not given) | +/−500 one grid | ranging market | daily/intraday OHLC | yes | none | high
- R5.2 Directional grid breakout | positional/futures | Nifty futures | candle TF not given | go long when a candle closes ≥500 pts above base/last grid; short when closes ≥500 below | 500 pts from entry (exact) | 500 pts from entry (exact) | gap beyond SL/TP → exit at open; after each trade new base = entry | OHLC | yes | none | high
- R5.3 Martingale add | position sizing | Nifty | – | after one loss double size once | same 500 | same 500 | max 1 doubling | trade log | yes | none | medium

C. Forecasts: none.

D. Comment: Fully specified and easy to backtest (good). Weakness: fixed 500 pts at Nifty 17,000 (≈2.9%) vs today's 26,000 (≈1.9%) changes behaviour — use %; martingale raises risk; the "options mean-revert" claim is unrelated to a futures grid.

---

### Video 6: Price Action Momentum Trading for Option Buying | Power of Stocks | Pushkar Raj Thakur | _P-imGNAUNY
Useful: YES

A. Key points
1. Option buying windows: 9:15–10:30 AM main window; 10:00/10:30–12:30 usually no momentum (avoid); second window after 12:30 till 3:30 (especially on expiry day).
2. Plan within 1–2 minutes of open using previous day's levels (prev day turning points = resistance/support where sellers' SLs sit).
3. Buy when Bank Nifty crosses a level where option sellers' stops sit (example: previous-day sellers at 41500 strike, close 41340; trigger 41600 crossing → 100-pt momentum expected).
4. Example breakdown: below 41200 after 12:30–13:00, buy ₹40–50 option with target ~3x (transcript garbled).
5. Pullback setup: move of 300 pts, 50% retracement (150 pts), then break of the last swing → enter; SL at last swing low/high; target 1:2 or nearest pre-marked support/resistance ("1:45" heard, probably 1:1.5 (transcript may be wrong)).
6. Strike: ATM or slightly ITM for short-hold trades wanting ₹20–40 per unit.
7. After-12:30 day-high/low break system: buy a ₹30–40 premium option in breakout direction, SL ₹10, risk ₹20–25 total, target min 2x–3x. Claimed works 3–4 times in 10; sometimes 5x.
8. Opening-range test: 5-min or 15-min breakout with small quantity just to test the day's direction.
9. Don't buy in the middle between support and resistance (no space). Don't chase after a gap move.
10. No-clarity day = no trade.

B. Rules
- R6.1 Morning window only | options buying | Bank Nifty | 1–5 min | take option-buying trades only 9:15–10:30 | – | – | skip 10:30–12:30 | intraday OHLC with timestamps | yes | "no momentum 10–12:30" | high
- R6.2 Prev-day seller-SL breakout | options | Bank Nifty | 5-min | buy ATM/slightly ITM call when price crosses previous day's resistance zone (sellers' SL area, e.g. 41600 when prev close 41340, sold strike 41500) | number not given | ~100 pts move / next level | inside 9:15–10:30 window | prev-day OHLC, option chain for sold strikes | partly | 100-pt momentum | medium
- R6.3 50% pullback + swing break | intraday options | Bank Nifty | 5-min | after a ~300-pt move, wait 50% retracement (~150), enter on break of last swing in original direction | last swing high/low | 1:2 or nearest S/R | within morning window | 5-min OHLC | yes | example ₹11,000 in 2 min (anecdote) | high
- R6.4 Post-12:30 day-high/low breakout | options | Bank Nifty (also Nifty) | 5-min | after 12:30 if index breaks day high (low), buy call (put) with premium ₹30–40 | ₹10 premium SL | target ≥2x–3x premium (hold for more) | especially expiry day | intraday OHLC + option premium | yes | works 3–4 of 10 trades; sometimes 5x | high
- R6.5 Opening range probe | intraday | Bank Nifty | 5-min or 15-min | trade first ORB break with small quantity as a direction test | number not given | number not given | – | OHLC | yes | none | medium

C. Forecasts: none dated.

D. Comment: R6.4 is concrete (fixed ₹10 SL, ₹30–40 premium, ≥2x target, after 12:30) and testable with historical option data. Weakness: examples are BankNifty 41,000-era (old), win-rate claim (3–4/10) needs payoff check incl. costs.

---

### Video 7: The Art of Catching Big Moves in Trading | Price Action Strategy | Chart Padhna Sikho | e822bLtQfN4
Useful: YES

A. Key points
1. Big moves come after (1) Compression: small candles, wicks both sides, range; then (2) Inducement: fake breakout/breakdown that traps traders; then (3) Entry.
2. Inducement = a big breakout candle out of the range followed by price closing back inside / below that breakout candle.
3. Failed-breakout short: wait for a close BELOW the low of the green breakout candle → short; SL above the fake-breakout high; target min 1:3, 1:4 or next big liquidity pool.
4. Breakout "success" test: price must NOT close below the breakout candle. Volume is not reliable for judging.
5. Analysis 1H (or 30-min), entry 5-min, SL can be based on hourly candle for swing trades.
6. Example: 18 May compression 3:00 PM to 6:00 PM = 3-hour compression (likely MCX/forex hours).
7. Bullish version: after compression, enter when price goes above level with small SL, min 1:2, trail SL for big moves.
8. Claim: only 3–5 of 10 breakouts succeed; most are traps.

B. Rules
- R7.1 Compression→inducement→reversal | swing/intraday | stocks, indices, MCX | analysis 1H, entry 5–15 min | after a range of small-bodied candles, a breakout candle closes outside; enter OPPOSITE when a later candle closes back beyond the breakout candle's origin (below its low for an upside fake) | beyond fake-breakout extreme | min 1:3 (1:4 or next liquidity) | compression duration number not given (example 3 h); range of 5–6 days on bigger TF | OHLC multi-TF | yes | 1:3 achievable | high
- R7.2 Breakout validity filter | swing | any | 15-min/1H | keep a breakout trade only while no candle closes below the breakout candle's low | close below breakout candle low | trail | volume ignored | OHLC | yes | 3–5 of 10 breakouts succeed | high
- R7.3 Compression breakout long | swing | any | 5-min entry | after compression, buy above range | small, below range | min 1:2, trail | – | OHLC | yes | none | medium

C. Forecasts: none.

D. Comment: Specific, codable "failed breakout" setup with a clear trigger (close back through the breakout candle). Weakness: "compression" needs a numeric definition (e.g. ATR/range %) — not given.

---

### Video 8: Peter Lynch: One Up On Wall Street Book Review Part 1 | Momentum Mantra by Manish | ja_dO9IJYvo
Useful: PARTLY

A. Key points
1. Find stocks through observed consumer behaviour (many people buying the same product) – can accumulate early at low levels.
2. Ask: can you hold through a 30% drawdown? If not, don't invest.
3. Tenbaggers are missed because people sell at 2x–3x.
4. Stock price follows earnings: as long as earnings trend up, the stock makes higher highs and the story is intact.
5. Two-minute drill: if you cannot explain in 2 minutes why you own it (business, growth reason, risk, earnings source), exit.
6. Checklist: revenue, net profit, EPS growth, cash flow, P/E, PEG, debt-to-equity.
7. PEG example: P/E 20 with 20% growth = PEG 1 = acceptable.
8. More than 30 stocks may be hard to manage; Lynch held 1,400 stocks with 50% capital in 100 stocks.
9. Categories: asset plays, cyclicals (more in next part). Perfect stock is not the popular, media-hyped one; crowd direction is not necessarily right.

B. Rules
- R8.1 PEG ≤1 screen | investing | Indian equities | yearly/quarterly | buy candidates with PEG ≤1 (P/E ÷ EPS growth %) plus positive revenue, profit, cash flow; check D/E | number not given | exit when earnings trend breaks or 2-min thesis fails | D/E threshold number not given | fundamentals (EPS growth, PE, CFO, D/E) | yes | none | medium
- R8.2 Earnings-trend hold | investing | equities | quarterly | hold while EPS trend positive | earnings trend turns negative | – | don't sell at 2–3x if story intact | quarterly EPS | partly | none | medium
- R8.3 Max 30 stocks | investing/portfolio | equities | – | keep ≤30 holdings for a retail investor | – | – | – | – | partly | none | medium

C. Forecasts: none.

D. Comment: Classic Lynch; PEG ≤1 is the only cleanly testable piece. Weak: no Indian-context thresholds for D/E or growth.

---

### Video 9: Nifty & Bank Nifty Chart Analysis: Key Levels & Next Move | Fund Guruji | kHOTSjU1jow
Useful: PARTLY

A. Key points
1. Nifty 15-min: W pattern; if it breaks out, high chance to sustain because RSI supports it (RSI value number not given).
2. Expiry-day Nifty close 25,893.
3. Resistance zone said "25100 to 25150"; with close 25,893 this is likely 26,100–26,150 (transcript may be wrong). S/R is a zone, not a line.
4. Trade management example: SL 50 points → target 100 points; book, don't wait for "life high".
5. Crude +~3% that day; crude moves of 1–2% usually don't move the Indian market.
6. US futures consolidating in a zone.
7. Bank Nifty settlement close 64,168 (heard "64 16 8"); 15-min head & shoulders, sitting on the neckline; last candle big red.
8. Round number 64,000 = support; below it, gap-fill move likely. Supports: 63,800, then 63,400, then 63,000 (no support before 63,000). Upside liquidity 400–500 points above.
9. Operators sell both calls and puts near life highs on expiry (claim).

B. Rules
- R9.1 Fixed 1:2 index scalp | intraday | Nifty | 15-min | breakout of W-pattern neckline with RSI confirmation | 50 pts | 100 pts | RSI level number not given | 15-min OHLC, RSI | yes | none | medium
- R9.2 Round-number support | intraday/swing | Bank Nifty | 15-min | treat round 1000s (64,000) as S/R; a break with gap-down targets the next gap/support | number not given | 63,800 / 63,400 / 63,000 | H&S on neckline | 15-min OHLC, gaps | partly | none | medium
- R9.3 Crude filter | macro | Nifty | daily | ignore crude moves of 1–2%; only ≥3% may matter | – | – | – | crude daily % change vs Nifty | yes | "market doesn't react to 1–2%" | medium

C. Forecasts to track (from video date ~early Dec 2026, likely 2 Dec expiry)
- Nifty resistance 26,100–26,150 (stated 25,100–25,150, transcript may be wrong); W breakout would sustain.
- Bank Nifty: below 64,000 → 63,800 → 63,400 → 63,000; next session gap-down = gap fill.

D. Comment: Level map is useful for tracking; the 50/100 fixed bracket is simple to test. Weak: the resistance numbers don't match the close, and "RSI supports it" has no value.

---

### Video 10: ₹10,000 से मशीन करेगी ट्रेडिंग | Start Algo Trading with ₹10,000 | Harsh Vira | knxV3iyYaHY
Useful: PARTLY (mostly platform promotion; stats listed as CLAIMS only)

A. Key points
1. "Credit spread expiry" algo (hedged: buys one option and sells another; no naked options): capital ₹1,20,000; 1-month +20%, 3-month +40%, 6-month +36% (note: 6m < 3m, inconsistent); cumulative 187%, CAGR 216%.
2. Monthly: May +16.74% (13 trades), April +23.98% (6 trades), March +14.29% (8 trades).
3. Avg drawdown 4.31%, max drawdown 22.17% (speaker said ≈ ₹2,000 on ₹1 lakh — wrong, it's ≈ ₹22,170); win rate 57.48%; avg profit/trade 6% of capital, avg loss 4.5%; time to recover ~8.5 days.
4. "Skew Hunter": 3-month +30%, 6-month +117%, 1-year +33% (6m > 1y, inconsistent); buys Nifty calls when market up, puts when down; highly volatile.
5. Simple algo example: if Nifty breaks its first-15-minute high after 9:20, buy a call; exit at +20% profit.

B. Rules
- R10.1 First-15-min-high breakout call | intraday options | Nifty | 1-min/5-min | after 9:20, if Nifty trades above the 9:15–9:30 high, buy ATM call (strike not given) | number not given | +20% on premium | – | 1-min Nifty + option premiums | yes | none | medium
- R10.2 Hedged expiry credit spread | options | Nifty | expiry | sell option + buy farther option (strikes/time number not given) | number not given | number not given | – | option chain | no (unspecified) | win 57.48%, avg win 6%, avg loss 4.5%, max DD 22.17%, CAGR 216% | low

C. Forecasts: none.

D. Comment: Stats are vendor claims with internal inconsistencies (CAGR 216% vs 187% cumulative; drawdown money mis-stated). Only R10.1 is usable; it needs a stop and costs.

---

### Video 11: Volume Breakout Scanner on Chartink | Find Breakout Stocks for Swing Trading | TAMIL RETAIL TRADER | l02qmdRE6PM
Useful: PARTLY (thin; mostly course offer)

A. Key points
1. Avoid a scanned stock that already rose ~6% on the last day.
2. Filter stocks that rose more than 3% and up to 5% on the day, then check price-action/technicals before swing entry.
3. Volume-breakout scanner thresholds (volume multiple, lookback) – number not given.

B. Rules
- R11.1 3–5% day-gain swing filter | swing | Indian stocks (Chartink) | daily | shortlist stocks with day change >3% and ≤5% on a volume breakout, then confirm on chart | number not given | number not given | skip if last-day gain ≥~6% | daily OHLCV | partly | none | low

C. Forecasts: none.

D. Comment: Only one numeric filter (3–5%, avoid ~6%). Scanner conditions not given, so can't be replicated fully.

---

### Video 12: STOCK MARKET में CAREER कैसे बनाएं? | CFA | CMT | FRM | NISM | Nitin Murarka | orYR2w3VRp8
Useful: NO — career/certification and book list (Murphy, McMillan, Kirkpatrick), no trading rules.

---

### Video 13: How Professionals Trade Without Guessing Direction | Long Straddle Trading Strategy | The Trading School | pB7qmjknGmo
Useful: YES

A. Key points
1. Long straddle = buy ATM call + ATM put at same time; profit if a big move either way; loss if expiry near ATM.
2. Use ONLY when a volatile move is expected: breakout/breakdown of a level, or liquidity grab then reversal. Not just because it is expiry day.
3. Choose strikes so the two premiums are almost equal (example: Nifty 25,713; 25700 CE ₹81 vs put at 25750 ₹19 (transcript may be wrong) = unbalanced; picked 25650 CE ₹110 + 25750 PE ₹109 = ₹219 paid, called "₹210").
4. Equal premiums so the gain on one side at least offsets the loss on the other.
5. Lot 65; 1 lot each = 2 lots.
6. Loss zone stated ≈ 25,500–25,850 at expiry (math: breakevens 25,650+219 = 25,869 and 25,750−219 = 25,531 → matches).
7. With ₹100 + ₹100 premiums, one side must exceed ₹200 for profit at expiry.

B. Rules
- R13.1 Event/breakout long straddle | options | Nifty | intraday–expiry | buy call + put near ATM with near-equal premiums (difference ≤ ~₹1–10; exact tolerance number not given) at a level where breakout/breakdown or liquidity grab is expected | number not given (max loss = premium) | number not given (exit when one side's gain > total premium) | expected sharp move; avoid using it blindly on expiry | option chain premiums, spot, level map | yes | none | high

C. Forecasts: none.

D. Comment: Good detail on premium-balancing strike choice (a strangle-like tweak). Weakness: no exit rule, no IV filter — IV crush after the event is the main risk and is not discussed.

---

### Video 14: Bollinger Band + RSI Trading Strategy That Actually Works | TradingLab | pCmJ8wsAS_w
Useful: YES

A. Key points
1. Bollinger Bands length 30 (std-dev number not given); RSI added (period number not given).
2. Mean reversion: long only when price is below the lower band AND RSI < 25; short only when price is above upper band AND RSI > 75.
3. Example Apple: entry when RSI reached ~20; exit at return to the average (middle band).
4. Avoid when the bands are narrow/squeezed (sideways, low movement) and when price keeps trending through the band.
5. Extra-strong entry: bullish divergence (price lower low, RSI higher low) after RSI was < 25 and price was below the lower band.
6. Claim (other video): MACD strategy with 86% win rate.

B. Rules
- R14.1 BB30 + RSI25 long | swing/intraday | any (stocks, indices) | TF not given | buy when close < lower BB(30) and RSI < 25 | number not given | middle band (30 SMA) | skip if bands narrow (width threshold not given) | OHLC | yes | none | high
- R14.2 BB30 + RSI75 short | same | – | sell when close > upper BB(30) and RSI > 75 | number not given | middle band | same | OHLC | yes | none | high
- R14.3 RSI divergence add-on | swing | any | TF not given | after R14.1 conditions, enter on price LL + RSI HL | below the lower low | middle band | – | OHLC, RSI | yes | "great sign" | medium

C. Forecasts: none.

D. Comment: Easy to backtest on Nifty 50 stocks. Missing: RSI period, std dev, stop-loss and squeeze threshold; mean reversion fails in trends (speaker admits).

---

### Video 15: Bandhan Mutual Fund's Plan to Become a Top Five AMC | Value Research | qVkECsyfZ1Q
Useful: PARTLY (investing principles, numbers usable)

A. Key points
1. Active share range 40–75% for diversified funds (at least 40% in India because expense ratios are high; globally ~30% OK; above 70–75% not favoured). Funds have custom "casing", e.g. 35–60 or 40–75.
2. Spending 80–90% of time in the top two quartiles over 5-year periods tends to put a fund in the top decile.
3. Once a year, all stocks classified L1/L2/L3 by five parameters (3 business, 2 management); L1 = long-term quality, L3 = cyclical/low ROE (e.g. Ashok Leyland, SAIL as examples).
4. Money in cyclicals (L3) is made when ROE moves from −5% to +15%.
5. Big money: buying L2 names before they become L1 (e.g., TVS Motors, Varun Beverages, Trent ~10 years ago).
6. Concentrated-fund target: stocks with high probability of doubling in 3–4 years (18–24% CAGR); portfolio aim high-teens/low-20s on 10-year basis.
7. Long-term equity return expectation: 6–7% above inflation → ~10–12%.
8. Alpha targets: large cap 3–4%, large & mid 5–6%, small cap 7–8%.
9. Small-cap addressable universe: market cap above ₹2,500 cr (buying 5% of smaller companies doesn't move the needle); small-cap fund ₹34,000 cr with 258 stocks, ~13% outside equities in August.
10. Small-cap analyst process: each analyst gets 15 small caps and must beat the equal-weighted portfolio of those 15.
11. Mean-reversion model on small-cap share of BSE 500 market cap kept them underweight small/mid.
12. Valuation framework: FMCG growing 10–12% at P/E 45 not cheap globally; B2B manufacturing at P/E 40–70 only if IP/nonlinear growth; when global rates rise, high-P/E stocks fall more.
13. ~₹1 lakh cr AUM seen as a turning point where many AMCs stall. Sat on 16% cash in one fund.

B. Rules
- R15.1 ROE turnaround cyclical buy | investing | Indian cyclicals | annual/quarterly | buy L3 cyclicals when ROE is low/negative (~−5%) with turn visible; exit as ROE nears ~15% | number not given | ROE ~15% | low ROE, cyclical sector | ROE history, sector cycle | partly | "money made −5 → +15 ROE" | medium
- R15.2 Double-in-3–4-years hurdle | investing | Indian equities | 3–4 yrs | buy only if base case doubles in 3–4 yrs (18–24% CAGR) | thesis break | target met | – | earnings forecasts, valuation | partly | none | medium
- R15.3 Small-cap liquidity floor | investing | Indian small caps | – | consider only mcap > ₹2,500 cr + growth/governance filter | – | – | filter details number not given | mcap, growth | yes | none | high
- R15.4 Smallcap-share mean reversion | macro/allocation | BSE 500 | monthly | underweight small/mid when their share of BSE 500 mcap is above long-run mean; overweight below | – | – | mean/threshold number not given | historic mcap shares | yes | "model prevented overexposure" | medium
- R15.5 Valuation sanity | investing | FMCG / B2B manufacturing | – | avoid FMCG at ~45 P/E with 10–12% growth; avoid B2B at 40–70 P/E without IP/nonlinear growth | – | – | – | P/E, growth | partly | none | medium

C. Forecasts to track: Indian equities long-term 10–12% CAGR (6–7% over inflation), 10-yr horizon (from Dec 2026).

D. Comment: Rare concrete institutional numbers (active share 40–75, mcap ₹2,500 cr floor, ROE −5→+15 cyclical window). Weak: L1/L2/L3 five parameters not disclosed.

---

### Video 16: Turtle Trading Strategy Indicator | 3 सालों से लगातार प्रॉफिट? | Richard Dennis | Trading Chanakya | qVrlZ-8Sjpw
Useful: YES

A. Key points
1. Donchian channel 20: upper = 20-candle high, lower = 20-candle low.
2. System 1: buy when CLOSE crosses above 20-day high; exit when price breaks 20-day low (lower band). System 2: 55-day high breakout.
3. Platform SL set to 99% and target to extreme ("10x") so only the Donchian exit triggers.
4. Long-only example on Nifty 50, stocks, commodities; gold rose 25–30% in example period.
5. Claims: ~40% return over 3 years; Nifty 500 test: 24 wins, 23 losses (~50% accuracy) yet profitable; equity flat for last 1–1.5 years.
6. Original turtle selection: ~1,000 applicants, about 20–25 chosen (heard "2025" (transcript may be wrong)).

B. Rules
- R16.1 Donchian 20/20 breakout | positional | Nifty 500 stocks, indices, gold/commodities | daily | long when daily close > prior 20-day high | exit only via 20-day low break (no fixed SL) | 20-day low break | long only | daily OHLC | yes | 24W/23L, ~40% in 3 yrs, flat last 1–1.5 yrs | high
- R16.2 Donchian 55-day breakout | positional | same | daily | long when close > prior 55-day high | number not given (exit band not specified; 20-day low assumed) | 20-day low (assumed) | – | daily OHLC | yes | none | medium

C. Forecasts: none.

D. Comment: Fully codable trend system with honest-ish stats (≈50% win). Note it differs from original Turtles (System 1 exit = 10-day low, volatility (N) sizing, pyramiding); no position sizing given.

---

### Video 17: OPEN INTEREST से Market Direction समझो — Expiry Day Special | CA Sumeet Mongia | qyBtJDMPY34
Useful: YES

A. Key points
1. OI is always equal for buyers and option writers; study it from the BUYER angle because writers hedge (spreads) and their net position is unclear.
2. Logic: if call OI is much larger, market "won't go up" (house would pay too many winners); if put OI is larger, market "won't go down" → bullish.
3. Method: on expiry day, compare call OI vs put OI on the strikes around spot; re-check every ~10–20 minutes.
4. Example (2 June expiry, year not given): 12:20 Nifty 23,290, call OI ~2–4.5 lakh per strike vs put OI 5–6 lakh (23,200–23,300) → up. 12:38: 23,333 (+~40 in 20 min); call OI falling, put OI rising (5.9 lakh, 5.32 lakh, 6.1 lakh). 12:48: ~100-pt jump. ~13:30: 23,512. 14:25: 23,528 (only 14 pts in ~1 hour → premium decay for both sides).
5. Caution signal: when call OI starts rising again (3-lakh-level strikes reappear), reduce bullishness.

B. Rules
- R17.1 Expiry-day OI tilt | intraday options | Nifty weekly expiry | 10–20 min snapshots | after midday (example 12:20), if put OI on the ~3–4 strikes around spot clearly exceeds call OI (example 5–6 lakh vs ≤4 lakh) → buy call/long; mirror for puts | number not given | exit when call OI starts rebuilding / tilt reverses | rising put OI + falling call OI confirms | per-strike OI snapshots on expiry, spot | yes | example +~240 pts (23,290 → 23,528) | high
- R17.2 Stall = decay exit | intraday options | Nifty expiry | 1H | if index moves <~15 pts in an hour on expiry afternoon, exit bought options (theta) | – | time-based | expiry after ~13:30 | spot + premium | yes | none | medium

C. Forecasts: none (past example).

D. Comment: Same directional conclusion as seller-based OI reading but with a clearer ratio logic. Weakness: "ratio" threshold not defined; one cherry-picked expiry; no stop.

---

## 1. Top 10 most promising rules

1. R16.1 Donchian 20/20 breakout — fully mechanical, daily data, stats given (24W/23L) to verify.
2. R5.2 Directional grid (close beyond ±500, SL/TP 500) — completely specified, convert to % and test on Nifty futures.
3. R2.2 Swing Failure Pattern (1H Nifty) — clean close-back-inside trigger with defined SL/target.
4. R7.1 Compression → inducement → failed-breakout reversal — specific trigger (close back through breakout candle), R:R ≥1:3.
5. R6.4 Post-12:30 day-high/low option buy (₹30–40 premium, ₹10 SL, ≥2x target) — testable with option history; claimed 3–4/10 hit rate.
6. R14.1/R14.2 BB(30) + RSI 25/75 mean reversion — simple screen, easy to test on Nifty 50 stocks.
7. R17.1 Expiry-day put/call OI tilt — needs OI snapshots, but direct and repeatable on every expiry.
8. R1.4 Pierced-support + volume-shift breakdown — unusual OI logic (a support already broken is not strong), testable with intraday OI.
9. R4.2 OI-migration breakout (falling OI at max-call strike + rising OI at next) — concrete breakout confirmation.
10. R15.1 ROE −5% → +15% cyclical turnaround — institutional rule, testable on Indian cyclical stocks' ROE history.

## 2. CSV

```csv
packet,video_id,title,rule,type,market,timeframe,entry,stop,exit,conditions,data_needed,testable,claim,clarity
Packet_2026-12-03_15,Q-Xcw-00kgQ,"Open Interest Volume Change in OI part 25","R1.1 OI-resistance short: call strike with max volume+OI+change-OI = resistance",options,"Nifty weekly options",intraday,"Near max call vol/OI/COI strike buy put after premium spike","number not given","Nearest put strike with max volume/OI (e.g. 24200 to 24000)","All three metrics max at same strike; no strong support between","Per-strike volume, OI, change-OI; spot; premiums",partly,"Example premium 110 to 230",medium
Packet_2026-12-03_15,Q-Xcw-00kgQ,"Open Interest Volume Change in OI part 25","R1.2 OI-support long (mirror of R1.1)",options,"Nifty weekly options",intraday,"Near max put vol/OI/COI strike buy call after spike","number not given","Nearest call strike with max volume/OI","Mirror of R1.1","Per-strike volume, OI, change-OI",partly,none,medium
Packet_2026-12-03_15,Q-Xcw-00kgQ,"Open Interest Volume Change in OI part 25","R1.3 Volume rising without OI rising = exit/unwinding flow",options,"Nifty options",intraday,"Filter only","n/a","n/a","Compare volume vs change in contracts (e.g. 35000 vs 51000)","Per-strike volume and OI snapshots",yes,none,medium
Packet_2026-12-03_15,Q-Xcw-00kgQ,"Open Interest Volume Change in OI part 25","R1.4 Pierced-support breakdown with volume shift",options,Nifty,intraday,"Buy put when spike momentum below pierced support (e.g. 24850 PE below 24800)","number not given","Nearest lower heavy strike (24700; 1.21 lakh contracts)","Support already pierced ~100 pts (low 24680); volume/COI shifting lower","Per-strike vol/OI/COI time series; 1-min spot",yes,"Example hit 24700",medium
Packet_2026-12-03_15,Q-Xcw-00kgQ,"Open Interest Volume Change in OI part 25","R1.5 Spike entry: premium jumps ~10% steps in 2-3 min on volume",options,"Nifty options","1-3 min","Enter on 100-110-120 premium jump within 2-3 min","number not given","number not given","Expiry hero-zero","Option tick/1-min premium and volume",yes,none,medium
Packet_2026-12-03_15,Q5J7Xs1K9Uc,"I Backtested This Market Structure Strategy 100 Times","R2.1 Swing valid only after candle close beyond prior opposite swing",swing,Nifty,1H,"Trade only in direction of last close-confirmed break","n/a","n/a","Wicks do not count","1H OHLC",yes,none,high
Packet_2026-12-03_15,Q5J7Xs1K9Uc,"I Backtested This Market Structure Strategy 100 Times","R2.2 Swing failure long: wick below swing low then close back above",swing,Nifty,1H,"Buy at close of SFP candle","Below SFP wick low","Previous swing high","Prior downtrend or range","1H OHLC",yes,"High chance of reversal (no number)",high
Packet_2026-12-03_15,Q5J7Xs1K9Uc,"I Backtested This Market Structure Strategy 100 Times","R2.3 Swing failure short (mirror)",swing,Nifty,1H,"Sell at close after wick above swing high and close back below","Above wick high","Previous swing low",none,"1H OHLC",yes,none,high
Packet_2026-12-03_15,Q5J7Xs1K9Uc,"I Backtested This Market Structure Strategy 100 Times","R2.4 Demand-zone retest long (last red candle before impulse)",swing,Nifty,1H,"Buy rejection candle at zone","Below zone low","Previous swing high","Uptrend HH/HL; valid high broken","1H OHLC",yes,"Example R:R 1:4 and 1:2",high
Packet_2026-12-03_15,Q5J7Xs1K9Uc,"I Backtested This Market Structure Strategy 100 Times","R2.5 Supply-zone retest short (incl. first gap-down candle)",swing,Nifty,1H,"Enter at close of candle after bearish rejection at zone","Above zone high","Previous swing low","Downtrend LH/LL","1H OHLC with gaps",yes,none,high
Packet_2026-12-03_15,Ux4OXzfb4Nk,"Nifty 26000 Rejected Again! Is a Bigger Fall Coming?","R3.1 Repeated rejection at round level = short/neutral bias",positional,Nifty,daily,"Bias short after 4-5 failed closes above 26000 in ~1 week","number not given","Daily close above level","FII index futures short >1 lakh contracts","Daily closes; FII F&O data",partly,none,medium
Packet_2026-12-03_15,Ux4OXzfb4Nk,"Nifty 26000 Rejected Again! Is a Bigger Fall Coming?","R3.2 Big daily moves concentrated in last candle = futures flow",intraday,"Bank Nifty","15-min / last 30 min","Watch last 15-30 min","n/a","n/a","number not given","Intraday OHLC; futures volume",partly,Observation,low
Packet_2026-12-03_15,VILApn5IlCA,"How Professionals Analyze the Options Chain","R4.1 Max call OI strike = resistance",options,Nifty,5-min,"Sell/avoid longs near max call OI strike","number not given","number not given","Strike within ~125 pts of spot","Option chain OI; 5-min spot",yes,none,high
Packet_2026-12-03_15,VILApn5IlCA,"How Professionals Analyze the Options Chain","R4.2 OI-migration breakout: max call OI falling and next strike OI rising",options,Nifty,5-min,"Buy call when change-OI at max call strike turns negative and next strike OI rises","number not given","Next higher OI strike (e.g. 24500)","Both conditions together","Per-strike OI time series",yes,none,medium
Packet_2026-12-03_15,VILApn5IlCA,"How Professionals Analyze the Options Chain","R4.3 Put-side mirror: falling max put OI = breakdown",options,Nifty,5-min,"Buy put when max put OI strike OI falls and lower strike OI rises","number not given","Next lower OI strike",none,"Per-strike OI time series",yes,none,medium
Packet_2026-12-03_15,_OaFrOSR8ZI,"How Grid Strategy Works in Nifty","R5.1 Classic mean-revert grid 500 pts",futures,Nifty,any,"Sell each +500 level; buy each -500 level from base","none (optional exit grid)","One grid (500 pts)","Ranging market","OHLC",yes,none,high
Packet_2026-12-03_15,_OaFrOSR8ZI,"How Grid Strategy Works in Nifty","R5.2 Directional grid: candle close beyond +/-500 from base",futures,"Nifty futures","candle TF not given","Long on close >=500 above base; short on close >=500 below","500 pts exact","500 pts exact","Gap beyond SL/TP exit at open; new base = entry; % interval suggested","OHLC",yes,none,high
Packet_2026-12-03_15,_OaFrOSR8ZI,"How Grid Strategy Works in Nifty","R5.3 Martingale: double size once after a loss",other,Nifty,any,"Double size after one loss","500 pts","500 pts","Max one doubling","Trade log",yes,none,medium
Packet_2026-12-03_15,_P-imGNAUNY,"Price Action Momentum Trading for Option Buying","R6.1 Option buying only 9:15-10:30; skip 10:30-12:30",options,"Bank Nifty","1-5 min","Trades only in 9:15-10:30","n/a","n/a","Second window after 12:30","Timestamped intraday OHLC",yes,"No momentum 10-12:30",high
Packet_2026-12-03_15,_P-imGNAUNY,"Price Action Momentum Trading for Option Buying","R6.2 Prev-day seller-SL level breakout",options,"Bank Nifty",5-min,"Buy ATM/slightly ITM call on cross of prev-day resistance (e.g. 41600; prev close 41340)","number not given","~100 pts move / next level","Within 9:15-10:30","Prev-day OHLC; option chain",partly,"100-pt momentum",medium
Packet_2026-12-03_15,_P-imGNAUNY,"Price Action Momentum Trading for Option Buying","R6.3 50% pullback then swing break",options,"Bank Nifty",5-min,"After ~300 pt move and 50% (~150) retrace enter on last swing break","Last swing high/low","1:2 or nearest S/R","Morning window","5-min OHLC",yes,"Anecdote 11000 in 2 min",high
Packet_2026-12-03_15,_P-imGNAUNY,"Price Action Momentum Trading for Option Buying","R6.4 After 12:30 day-high/low break buy 30-40 premium option",options,"Bank Nifty / Nifty",5-min,"Buy call (put) with premium 30-40 when day high (low) breaks after 12:30","10 premium","Min 2x-3x premium","Especially expiry day","Intraday OHLC; option premiums",yes,"Works 3-4 of 10; sometimes 5x",high
Packet_2026-12-03_15,_P-imGNAUNY,"Price Action Momentum Trading for Option Buying","R6.5 Opening range probe with small qty",intraday,"Bank Nifty","5-min or 15-min","Trade first ORB break small size","number not given","number not given",none,"OHLC",yes,none,medium
Packet_2026-12-03_15,e822bLtQfN4,"The Art of Catching Big Moves in Trading","R7.1 Compression then fake breakout then reversal on close back through breakout candle",swing,"Stocks, indices, MCX","1H analysis; 5-15 min entry","Short when candle closes below low of fake upside breakout candle (mirror for downside)","Beyond fake breakout extreme","Min 1:3 (1:4 or next liquidity)","Compression of small candles (example 3 hours); range on higher TF","Multi-TF OHLC",yes,"1:3 achievable",high
Packet_2026-12-03_15,e822bLtQfN4,"The Art of Catching Big Moves in Trading","R7.2 Breakout valid only while no close below breakout candle low",swing,any,"15-min/1H","Hold breakout trade","Close below breakout candle low","Trail","Volume ignored","OHLC",yes,"Only 3-5 of 10 breakouts succeed",high
Packet_2026-12-03_15,e822bLtQfN4,"The Art of Catching Big Moves in Trading","R7.3 Compression breakout long with small SL",swing,any,5-min,"Buy above range after compression","Below range","Min 1:2; trail",none,"OHLC",yes,none,medium
Packet_2026-12-03_15,ja_dO9IJYvo,"Peter Lynch One Up On Wall Street Book Review Part 1","R8.1 PEG <=1 with positive revenue/profit/cash flow",investing,"Indian equities","yearly/quarterly","Buy PEG <=1 (e.g. PE 20 growth 20%)","number not given","Exit when earnings trend breaks or 2-min thesis fails","D/E threshold number not given","EPS growth, PE, CFO, D/E",yes,none,medium
Packet_2026-12-03_15,ja_dO9IJYvo,"Peter Lynch One Up On Wall Street Book Review Part 1","R8.2 Hold while EPS trend positive; don't sell at 2-3x",investing,equities,quarterly,"Hold","Earnings trend turns negative","n/a","Story intact","Quarterly EPS",partly,none,medium
Packet_2026-12-03_15,ja_dO9IJYvo,"Peter Lynch One Up On Wall Street Book Review Part 1","R8.3 Retail portfolio max ~30 stocks",investing,equities,n/a,"n/a","n/a","n/a",none,none,partly,none,medium
Packet_2026-12-03_15,kHOTSjU1jow,"Nifty & Bank Nifty Chart Analysis Key Levels","R9.1 W-pattern breakout with RSI; SL 50 target 100",intraday,Nifty,15-min,"Buy W neckline breakout with RSI support","50 pts","100 pts","RSI level number not given","15-min OHLC; RSI",yes,none,medium
Packet_2026-12-03_15,kHOTSjU1jow,"Nifty & Bank Nifty Chart Analysis Key Levels","R9.2 Round-number support break with gap targets next supports",intraday,"Bank Nifty",15-min,"Short on break of 64000 / gap-down","number not given","63800 / 63400 / 63000","H&S at neckline","15-min OHLC; gaps",partly,none,medium
Packet_2026-12-03_15,kHOTSjU1jow,"Nifty & Bank Nifty Chart Analysis Key Levels","R9.3 Ignore crude moves of 1-2%",macro,Nifty,daily,"n/a","n/a","n/a","Only >=3% crude moves may matter","Crude daily % vs Nifty",yes,"Market doesn't react to 1-2%",medium
Packet_2026-12-03_15,knxV3iyYaHY,"Start Algo Trading with 10000","R10.1 First 15-min high break after 9:20 buy call; exit +20%",options,Nifty,"1-5 min","Buy call when Nifty breaks 9:15-9:30 high after 9:20","number not given","+20% premium",none,"1-min Nifty; option premiums",yes,none,medium
Packet_2026-12-03_15,knxV3iyYaHY,"Start Algo Trading with 10000","R10.2 Hedged expiry credit spread (vendor algo)",options,Nifty,expiry,"Sell option + buy farther option (strikes not given)","number not given","number not given",none,"Option chain",no,"Win 57.48%; avg win 6%; avg loss 4.5%; max DD 22.17%; CAGR 216%",low
Packet_2026-12-03_15,l02qmdRE6PM,"Volume Breakout Scanner on Chartink","R11.1 Day gain >3% and <=5% on volume breakout; skip ~6% movers",swing,"Indian stocks",daily,"Shortlist then confirm on chart","number not given","number not given","Volume scanner thresholds number not given","Daily OHLCV",partly,none,low
Packet_2026-12-03_15,pB7qmjknGmo,"Long Straddle Trading Strategy","R13.1 Long straddle with near-equal premiums at expected breakout/liquidity grab",options,Nifty,"intraday-expiry","Buy call + put near ATM with equal premiums (e.g. 25650 CE 110 + 25750 PE 109)","Max loss = premium (number not given)","Exit when one side gain > total premium (number not given)","Expected sharp move; not blindly on expiry; loss zone ~25531-25869","Option chain; spot; level map",yes,none,high
Packet_2026-12-03_15,pCmJ8wsAS_w,"Bollinger Band + RSI Trading Strategy","R14.1 Close below lower BB(30) and RSI<25 = long",swing,any,"TF not given","Buy","number not given","Middle band","Skip narrow bands (threshold not given)","OHLC; RSI",yes,none,high
Packet_2026-12-03_15,pCmJ8wsAS_w,"Bollinger Band + RSI Trading Strategy","R14.2 Close above upper BB(30) and RSI>75 = short",swing,any,"TF not given","Sell","number not given","Middle band","Skip narrow bands","OHLC; RSI",yes,none,high
Packet_2026-12-03_15,pCmJ8wsAS_w,"Bollinger Band + RSI Trading Strategy","R14.3 Bullish RSI divergence after RSI<25 below lower band",swing,any,"TF not given","Enter on price LL + RSI HL","Below lower low","Middle band",none,"OHLC; RSI",yes,"Great sign (no number)",medium
Packet_2026-12-03_15,qVkECsyfZ1Q,"Bandhan Mutual Fund's Plan to Become a Top Five AMC","R15.1 Buy cyclicals when ROE ~-5% turning; exit near +15%",investing,"Indian cyclicals",annual,"Buy at low/negative ROE with visible turn","number not given","ROE ~15%","Low-ROE cyclical sector","ROE history",partly,"Money made as ROE -5 to +15",medium
Packet_2026-12-03_15,qVkECsyfZ1Q,"Bandhan Mutual Fund's Plan to Become a Top Five AMC","R15.2 Buy only if base case doubles in 3-4 years (18-24% CAGR)",investing,"Indian equities","3-4 yrs","Buy","Thesis break","Target met",none,"Earnings forecasts; valuation",partly,none,medium
Packet_2026-12-03_15,qVkECsyfZ1Q,"Bandhan Mutual Fund's Plan to Become a Top Five AMC","R15.3 Small-cap universe floor mcap > 2500 cr",investing,"Indian small caps",n/a,"Filter","n/a","n/a","Plus growth/governance filter (not given)","Market cap; growth",yes,none,high
Packet_2026-12-03_15,qVkECsyfZ1Q,"Bandhan Mutual Fund's Plan to Become a Top Five AMC","R15.4 Small-cap share of BSE 500 mcap mean reversion",macro,"BSE 500",monthly,"Underweight small/mid when share above mean; overweight below","n/a","n/a","Mean/threshold not given","Historic mcap shares",yes,"Model prevented overexposure",medium
Packet_2026-12-03_15,qVkECsyfZ1Q,"Bandhan Mutual Fund's Plan to Become a Top Five AMC","R15.5 Avoid FMCG at ~45 PE with 10-12% growth; B2B at 40-70 PE without IP",investing,"Indian equities",n/a,"Avoid","n/a","n/a",none,"PE; growth",partly,none,medium
Packet_2026-12-03_15,qVrlZ-8Sjpw,"Turtle Trading Strategy Indicator","R16.1 Donchian 20: close above 20-day high long; exit on 20-day low",positional,"Nifty 500 stocks, indices, gold",daily,"Close > prior 20-day high","20-day low break (no fixed SL)","20-day low break","Long only","Daily OHLC",yes,"24W/23L; ~40% in 3 yrs; flat last 1-1.5 yrs",high
Packet_2026-12-03_15,qVrlZ-8Sjpw,"Turtle Trading Strategy Indicator","R16.2 Donchian 55-day high breakout",positional,"Nifty 500 stocks, indices, gold",daily,"Close > prior 55-day high","number not given","20-day low (assumed)",none,"Daily OHLC",yes,none,medium
Packet_2026-12-03_15,qyBtJDMPY34,"OPEN INTEREST se Market Direction Expiry Day Special","R17.1 Expiry-day put OI > call OI around spot = long",options,"Nifty weekly expiry","10-20 min snapshots","Buy call when put OI on strikes near spot clearly exceeds call OI (e.g. 5-6 lakh vs <=4 lakh)","number not given","Exit when call OI rebuilds / tilt reverses","Rising put OI + falling call OI confirms","Per-strike OI snapshots; spot",yes,"Example 23290 to 23528",high
Packet_2026-12-03_15,qyBtJDMPY34,"OPEN INTEREST se Market Direction Expiry Day Special","R17.2 Expiry afternoon stall (<~15 pts/hour) = exit bought options",options,"Nifty expiry",1H,"n/a","n/a","Time-based exit","After ~13:30 on expiry","Spot; premiums",yes,none,medium
```

ALL VIDEOS DONE: 17
