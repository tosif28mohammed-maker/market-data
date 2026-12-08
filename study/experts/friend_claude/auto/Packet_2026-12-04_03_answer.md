# Packet_2026-12-04_03 — Analysis (13 videos)

Notes on method: all 13 inputs are FILTERED TRANSCRIPTS (no Gemini notes). Hindi/Telugu/Tamil auto-captions were read in the original language. Numbers that look garbled are written as heard + "(transcript may be wrong)". Where a value was not spoken, it says "number not given".

---

### Video 1: पैसा बनाने वाला OPTION CHAIN ANALYSIS In HINDI EP 03 | टॉप Trading Tool - LTP Calculator | Investing Daddy | cuy900lemNU
Useful: PARTLY (education on option-chain mechanics; no complete trade setup in this episode)

**A. Key points**
1. Option chain layout: strikes in the middle, call data on the left, put data on the right; first column each side is LTP.
2. Example: 19250 CE trading at ₹83; volume shown as "18 lakh / 18159 / 189" (transcript may be wrong); OI at a strike shown as 2,10,000.
3. Volume = every lot traded during the day adds to volume (like paying a toll every pass); it never decreases intraday.
4. OI mechanics as stated: writer sells to open → OI up; writer buys back → OI down; new buyer buying from a writer → OI created; new buyer buying from an existing buyer who is exiting → no new OI.
5. Speaker's contrarian claim: many call buyers do NOT push the market up; it tends to be "the opposite" (buying options = "cutting the branch you sit on"). Promised as a support/resistance definition in a later episode (not in this video).
6. Use OI vs volume "depending on situation" (clutch vs brake analogy); no specific rule given here.

**B. Rules**
- **B1.** Rule: OI change classification — OI up = new writers opening; OI down = writers covering; volume up with flat OI = positions changing hands | Type: options | Market: Nifty options | TF: intraday/daily | Entry: number not given | Stop: number not given | Exit: number not given | Conditions: interpret per strike | Data: strike-wise OI, OI change, volume snapshots | Testable: partly (as a classifier, not a trade) | Claim: none | Clarity: medium. *Correction: OI rises when a NEW buyer meets a NEW seller; the "writer vs buyer" framing is fine as long as you remember a buyer opening is half of every new contract.*
- **B2.** Rule: heavy call (put) buying is contrarian — does not lead to up (down) move | Type: options | Market: Nifty | TF: intraday | Entry: number not given | Stop: number not given | Exit: number not given | Conditions: none specified | Data: buyer-initiated volume per side vs next-period index return | Testable: partly | Claim: "ठीक उल्टा होता है" (the opposite happens) | Clarity: low.

**C. Forecasts to track**: none.

**D. Comment**: Pure foundations; the actual S/R definition is deferred to a later episode. Weak point: volume/OI alone cannot tell you who was aggressive (buyer vs seller), so the contrarian claim can't be verified from the option chain shown.

---

### Video 2: 6 Steps to build momentum portfolio | What is a momentum portfolio? | How to measure momentum? | Zerodha Varsity | eMuGV8t3ejo
Useful: YES

**A. Key points**
1. Momentum lookback: 12 months of returns (HFT can use 1-hour or 30-min).
2. Assumption: a stock with 12-month momentum keeps it for at least another month → rebalance monthly.
3. Portfolio example: 20 stocks; equal weight OR skewed: 50% capital in top 5, 50% in remaining 15.
4. Monthly rebalancing replaces individual stock stop-loss and target (losers drop out of the ranking).
5. Market regime filter: 200-day moving average on a broad index tells if the market is trending.
6. Optional fundamental overlays: profit margin, EBITDA margin, quarterly growth (thresholds: number not given).

**B. Rules**
- **B1.** Rule: rank universe by 12-month return, hold top 20, rebalance monthly | Type: positional/investing | Market: Indian equities (universe: number not given) | TF: monthly | Entry: top 20 by 12M return at month start | Stop: none (rebalance acts as stop) | Exit: stock falls out of top 20 at next rebalance | Conditions: see B3 | Data: monthly adjusted close prices, universe membership | Testable: yes | Claim: momentum persists ≥1 month | Clarity: high.
- **B2.** Rule: skewed weighting — 50% in ranks 1-5 (10% each), 50% in ranks 6-20 (3.33% each) | Type: investing | Market: Indian equities | TF: monthly | Entry: at rebalance | Stop: none | Exit: rebalance | Conditions: 20-stock portfolio | Data: same as B1 | Testable: yes | Claim: none | Clarity: high.
- **B3.** Rule: run momentum portfolio only when broad index is above its 200-DMA | Type: investing/macro | Market: Nifty 50 / Nifty 500 (index: number not given) | TF: daily check, monthly action | Entry: index close > 200-DMA | Stop: number not given | Exit: implied when index < 200-DMA (action not specified) | Conditions: none | Data: daily index closes | Testable: yes | Claim: none | Clarity: medium.
- **B4.** Rule: filter momentum candidates by fundamentals (profit margin, EBITDA margin, quarterly growth) | Type: investing | Market: Indian equities | TF: quarterly | Entry/Stop/Exit: number not given | Conditions: thresholds not given | Data: quarterly financials | Testable: partly | Claim: none | Clarity: low.

**C. Forecasts to track**: none.

**D. Comment**: Clean, testable baseline. Missing pieces: no skip of the most recent month (academic 12-1 momentum), no universe/liquidity filter, and no rule for what to do below the 200-DMA (cash? fewer stocks?).

---

### Video 3: Option Chain Secrets: Open Interest & OI Change Strategy | Option Chain Analysis (Hindi) | Chart Padhna Sikho | fnV3TnPwcMs
Useful: YES

**A. Key points**
1. Only two columns matter for direction/bias: OI and change in OI; Greeks are for premium/entry detail.
2. OI on the NSE chain is in quantity (lakh), not lots. Nifty lot size stated as 65.
3. Read OI from the seller's perspective (sellers have the capital). Buying 1 Nifty lot ≈ ₹5,000; selling 10 lots ≈ ₹13 lakh (transcript may be wrong), less with hedges.
4. Seller max profit = premium × 65 (₹100 premium → ₹6,500), takes ~1 week with weekly expiry.
5. Claim: 90% of the time the market is range-bound; OI defines that range.
6. Example (evening, after close): spot 25,700; highest call OI at 26,000 (1,85,000 qty); highest put OI at 25,500 (₹1300 as heard — transcript may be wrong).
7. Ignore high OI at far-OTM ₹1 strikes (e.g. 1,28,000 / 1,23,000 OI); focus on strikes nearest to spot.
8. Chain updates every ~15 min (NSE site maybe 10 min). Pick one key strike (e.g. 26,000 CE) and recheck every 15 min.
9. If that strike's OI rises (e.g. to >2 lakh) and OI change goes from +31% to +45% → more sellers defending → stronger resistance.

**B. Rules**
- **B1.** Rule: resistance = strike with highest call OI near spot; support = strike with highest put OI near spot | Type: options/intraday | Market: Nifty | TF: intraday & next day | Entry: number not given | Stop: number not given | Exit: number not given | Conditions: strikes near spot only (distance: number not given) | Data: strike-wise OI snapshots | Testable: yes | Claim: market range-bound 90% of time | Clarity: medium.
- **B2.** Rule: level strength confirmation — re-check key strike every 15 min; rising OI and rising OI-change % (example 31% → 45%) = level holding | Type: options/intraday | Market: Nifty | TF: 15-min | Entry: number not given | Stop: number not given | Exit: number not given | Conditions: positive (green) OI change | Data: 15-min OI snapshots per strike | Testable: yes | Claim: none | Clarity: medium.
- **B3.** Rule: exclude far-OTM strikes with near-zero premium (~₹1) from max-OI calculation | Type: options | Market: Nifty | TF: any | Entry/Stop/Exit: n/a | Conditions: premium ~₹1 | Data: chain with LTP | Testable: yes (as a filter) | Claim: none | Clarity: medium.

**C. Forecasts to track**: none dated (spot 25,700 with 26,000 resistance / 25,500 support, date not given).

**D. Comment**: Standard max-OI S/R with a useful time-series twist (track one strike's OI every 15 min). Weakness: OI doesn't tell you if those calls are naked shorts or hedges; and NSE updates more often than 15 min, so the lag claim is off.

---

### Video 4: Small account Trading Strategy | weekly Trading | Low Risk Trading Strategy | Theta Gainers | gMpsKjuOwyk
Useful: YES

**A. Key points**
1. Instrument: Nifty weekly options (BankNifty weekly removed → only Nifty has weekly); edge = theta decay over 5 trading days.
2. Structure: short strangle + call and put hedges = iron condor (naked strangle rejected due to overnight risk).
3. Timing: on expiry day the old condor closes around 12-1 PM; new condor for the NEXT weekly expiry is built in the second half, ~1-3 PM (e.g. on the 9th build the 16th-expiry trade; on the 16th build the 23rd).
4. Step 2: note spot at entry time and round to ATM (e.g. 24,100; 23,750 → 23,800).
5. Step 3: open the 15-min chart of ATM CE + ATM PE combined premium; mark the recent high (example: recent high 450, current 410).
6. Step 4: strikes by delta — hedges ≈ delta 0.2 ("डेल्टा प2"); sells ≈ delta 0.4 or 0.5 as heard ("प फ / प 4") (transcript may be wrong).
7. Step 5 (adjustment = exit): if the combined ATM premium breaks above the recent high, close the whole condor. Each new day, move the reference high to the latest day's high (sliding/trailing).
8. Example: on 31st, prior day's high broken at ~9:30-9:40 → exit; profit ₹11,000 on ~₹26-28 lakh with 60 lots.
9. Re-enter only when all four previous conditions line up again.
10. Sizing: speaker trades 900 qty positionally; increase lot size only after 1-1.5 months of results, and don't double size after a 4-month winning run.
11. Claims: "~1% weekly"; ~₹83,000 for a week on 60 lots; ~₹2 lakh over last 3 weeks with same method.

**B. Rules**
- **B1.** Rule: open next-week Nifty iron condor on current expiry day 1:00-3:00 PM after closing old one | Type: options | Market: Nifty weekly | TF: weekly hold | Entry: expiry day, 1-3 PM | Stop: see B3 | Exit: see B3 or at expiry | Conditions: market sideways per B3 chart | Data: intraday option prices, expiry calendar | Testable: yes | Claim: ~1%/week | Clarity: high.
- **B2.** Rule: strike selection — sell legs at delta ~0.4/0.5 (as heard), buy hedges at delta ~0.2 | Type: options | Market: Nifty weekly | TF: weekly | Entry: at B1 time | Stop/Exit: B3 | Conditions: none | Data: option greeks | Testable: yes | Claim: none | Clarity: low (deltas unclear in audio).
- **B3.** Rule: exit whole condor when ATM straddle combined premium (15-min) breaks above prior day's high; trail the reference high to each new day's high | Type: options | Market: Nifty weekly | TF: 15-min | Entry: n/a | Stop: combined premium > prior-day high | Exit: same | Conditions: reference updated daily | Data: 15-min ATM CE+PE OHLC | Testable: yes | Claim: limits loss to ~cost-to-cost | Clarity: high.
- **B4.** Rule: re-entry only after all 4 entry conditions (time, spot, combined-premium below recent high, strikes) are valid again | Type: options | Market: Nifty | TF: 15-min | Entry: conditions met | Stop/Exit: B3 | Conditions: as listed | Data: same | Testable: partly | Claim: none | Clarity: medium.
- **B5.** Rule: increase lot size only after 1-1.5 months of stable results; never double after 4 good months in a row | Type: other (sizing) | Market: any | TF: monthly | Entry/Stop/Exit: n/a | Conditions: track record | Data: P&L history | Testable: partly | Claim: none | Clarity: medium.

**C. Forecasts to track**: none.

**D. Comment**: The best part is a mechanical volatility-based exit (combined straddle breaking prior-day high), which is easy to backtest. Weakness: deltas for legs are unclear, and the "1% weekly" was shown on a hand-picked 2-3 week window.

---

### Video 5: Best Nifty Intraday Trading Strategy || Beginner's Guide | Booming Bulls | iTWMIaqYLJg
Useful: PARTLY

**A. Key points**
1. Liquidity types: buy-side liquidity forms when price stalls/sideways at resistance (sell-side implied at support).
2. Only use these liquidity levels: previous day high (PDH), previous day low (PDL), previous day close (PDC, mark body-to-wick zone), equal highs/lows touched at least 2 times, 1-hour swing highs/lows.
3. Session high/low is for US/forex; avoid for Indian market.
4. Don't trade the first candle.
5. Setup: liquidity sweep of a level, then retest/rejection back inside; best when 2-3 levels overlap (e.g. PDC + swing high + EMA).
6. Confluence: 200 moving average (EMA mentioned too); gap-up retest + sweep = buy example.
7. Targets: round numbers; aim for quick targets when buying options.
8. Timeframe: 5-min for all examples. Max 1, at most 2 trades/day.

**B. Rules**
- **B1.** Rule: mark only PDH, PDL, PDC zone, equal highs/lows (≥2 touches), 1-hour swing H/L as levels | Type: intraday | Market: Nifty | TF: 5-min (levels from daily/1H) | Entry: see B2 | Stop: number not given | Exit: number not given | Conditions: none | Data: daily OHLC, 1H OHLC | Testable: yes | Claim: none | Clarity: high.
- **B2.** Rule: liquidity sweep + reclaim — price wicks beyond a level then closes back inside on 5-min; trade the reversal; stronger with 200 MA/EMA confluence | Type: intraday | Market: Nifty (options or index) | TF: 5-min | Entry: close back inside after sweep / on retest | Stop: number not given (likely beyond sweep wick) | Exit: next liquidity level or round number | Conditions: ≥2 levels overlapping preferred; not first candle | Data: 5-min OHLC, levels from B1 | Testable: yes | Claim: one example had 1 SL vs 2 targets | Clarity: medium.
- **B3.** Rule: skip the first 5-min candle of the session | Type: intraday | Market: Nifty | TF: 5-min | Entry: from 9:20 | Stop/Exit: n/a | Conditions: none | Data: 5-min | Testable: yes | Claim: none | Clarity: high.
- **B4.** Rule: max 1-2 trades per day | Type: intraday | Market: Nifty | TF: daily | Entry/Stop/Exit: n/a | Conditions: none | Data: trade log | Testable: yes | Claim: none | Clarity: high.

**C. Forecasts to track**: none.

**D. Comment**: ICT-style sweep logic with a concrete level list, which makes it backtestable. Missing: stop placement, minimum sweep size, and sample size (examples are cherry-picked).

---

### Video 6: Read Option Chain Like a Pro in Just 8 Minutes | Chart Padhna Sikho | k3snLfJ0x5o
Useful: PARTLY

**A. Key points**
1. Nifty close shown ₹24,168; Nifty strikes every 50 points; use LTP view (smallest) in a free chain tool.
2. OI read from seller's view; claim: "buyer can never create a new position" (WRONG — see D).
3. Capital: buy 1 Nifty lot ≈ ₹10,000-15,000; sell 1 lot ≈ ₹1.5 lakh.
4. Example: 24,000 PE OI = 97 lakh qty → support.
5. If price falls toward 24,000 and put OI change keeps rising (green) → support holds. If sellers panic (OI falling) → level can break and price can reach that strike.
6. ATM delta ≈ 0.5. Buyers: use ATM or ITM; at most 2-3 strikes OTM, because OTM loses premium fast near expiry (theta).
7. Sellers: contradictory — first "seller strike = OTM", then "never go far OTM" (₹2 premium going to ₹10 = multiple-times loss; example 2.7 premium).
8. Nifty expiry on Tuesday.

**B. Rules**
- **B1.** Rule: high-OI put strike = support, high-OI call strike = resistance; holds if OI change rises as price approaches; breaks if OI unwinds | Type: options/intraday | Market: Nifty | TF: intraday | Entry: number not given | Stop: number not given | Exit: number not given | Conditions: price approaching strike | Data: strike OI + OI change time series | Testable: yes | Claim: none | Clarity: medium.
- **B2.** Rule: option buyers buy ATM/ITM, never more than 2-3 strikes OTM (esp. near expiry) | Type: options | Market: Nifty | TF: intraday/weekly | Entry: n/a | Stop/Exit: number not given | Conditions: near expiry | Data: option prices by moneyness | Testable: yes | Claim: OTM stays stagnant due to theta | Clarity: high.
- **B3.** Rule: option sellers avoid selling far-OTM tiny premiums (~₹2) | Type: options | Market: Nifty | TF: weekly | Entry/Stop/Exit: number not given | Conditions: premium ~₹2-3 | Data: option prices | Testable: yes | Claim: ₹2 → ₹10 = multi-x loss | Clarity: medium (contradicts own OTM statement).

**C. Forecasts to track**: none.

**D. Comment**: Mostly a repeat of Video 3. Two errors: a buyer CAN open new positions (OI rises when a new buyer meets a new seller), and the seller-strike advice contradicts itself.

---

### Video 7: Call Condor Trade (1st July Expiry) Walkthrough; Risk Defined Strategy; Setup For Consistent Profits | NiftyBN - Nifty BN Channel | nPsJi26J4QM
Useful: PARTLY (auto-caption is heavily garbled; only fragments recoverable)

**A. Key points**
1. Trade: risk-defined call condor on Nifty for the 1 July weekly expiry (Nifty ~15,800-16,100 → likely 2021).
2. Numbers heard: max loss ~1628, max profit ~1022 (transcript may be wrong); expected return ~3.5% for the week on margin (transcript may be wrong).
3. Strikes referenced: 15,160 (heard "1516") and 16,110 (transcript may be wrong).
4. Spread between bought and sold legs narrowed to ~1 point; ~50% of max points already captured with 2 days left.
5. Reasoning: Nifty would need ~400+ points to hurt the position → "highly unlikely" with ~2 days left; VIX said to be near one-year lows (value: number not given).
6. Advice: don't wait for full premium decay; book when most profit is in (~30 points mentioned on another update).

**B. Rules**
- **B1.** Rule: weekly Nifty call condor, book when ~50% of max profit is captured with ~2 days to expiry | Type: options | Market: Nifty weekly | TF: weekly | Entry: start of weekly cycle (day: number not given) | Stop: number not given | Exit: ~50% max profit or near expiry | Conditions: low VIX | Data: option prices, VIX | Testable: partly | Claim: ~3.5%/week (transcript may be wrong) | Clarity: low.
- **B2.** Rule: place short strikes such that Nifty needs ~400 points to threaten them | Type: options | Market: Nifty | TF: weekly | Entry/Stop/Exit: number not given | Conditions: low VIX | Data: spot, strikes | Testable: partly | Claim: 400-pt move "highly unlikely" | Clarity: low.

**C. Forecasts to track**: Nifty not moving ~400 points before 1 July expiry (year likely 2021; historical, already resolved).

**D. Comment**: Concept is reasonable (risk-defined condor, early profit booking), but the caption is too broken to recover exact strikes or legs. Treat all numbers as unverified.

---

### Video 8: Live Trading Options Buying - Big Trend | English Subtitle | POWER OF STOCKS | pVmwL-AdeME
Useful: PARTLY

**A. Key points**
1. Instrument: BankNifty puts (bought), intraday; spot target 51,100 (or ~51,000) ≈ 100 spot points.
2. Weekly-chart logic: last 2 weeks dipped intraweek but closed positive; Friday close is key; current week trying to form a strong bearish candle → needs to reach previous week low ~51,000.
3. Divergence: Nifty already broke its previous 2-week low, BankNifty had not → expect BankNifty to catch down.
4. Daily logic: three alternating candles ("dance") → next candle more likely follow-through than reversal.
5. Entry timing: ignore the bullish first 15-min candle (he was bearish); at ~9:30-9:32 expect a bounce first, then buy puts on the up-move in tranches (360 qty first, then ~150 more, max size by ~9:38).
6. Risk fixed in rupees: ₹30,000-40,000 for the day.
7. Exit: hold until spot 51,100; actually booked once the intraday low broke (spot ~51,197 seen before).
8. Monthly chart expected to close bearish; previous day he shorted a deep-ITM 50,500 call (premium ~800/8800 as heard — transcript may be wrong).
9. Picks "big-target days" vs scalp days based on higher-timeframe context.

**B. Rules**
- **B1.** Rule: when index fails twice at weekly lows but closes weeks positive, and current week threatens a strong bearish candle, target the previous week's low intraday | Type: intraday/swing | Market: BankNifty | TF: weekly context, intraday execution | Entry: buy ATM/ITM puts (strike: number not given) | Stop: fixed ₹30-40k loss | Exit: spot at previous-week low (51,000-51,100) | Conditions: Nifty already broke its 2-week low, BankNifty not | Data: weekly/daily OHLC both indices | Testable: partly | Claim: none | Clarity: medium.
- **B2.** Rule: on a bearish-bias day, don't sell into the first bullish 15-min candle; buy puts on the post-9:30 bounce in tranches | Type: intraday | Market: BankNifty | TF: 1-5 min | Entry: 9:30-9:40 on bounce | Stop: fixed rupee | Exit: target spot level | Conditions: higher-TF bearish | Data: 1-min/5-min | Testable: partly | Claim: "chances are pretty high" of dip after 9:30 bullish candle | Clarity: medium.
- **B3.** Rule: after three alternating daily candles, expect follow-through (not reversal) on the next day's direction | Type: swing | Market: BankNifty | TF: daily | Entry/Stop/Exit: number not given | Conditions: 3 alternating colours | Data: daily OHLC | Testable: yes | Claim: probability favours follow-through | Clarity: medium.
- **B4.** Rule: fix maximum daily loss in rupees before the trade and size into it | Type: other | Market: any | TF: daily | Entry/Stop/Exit: ₹30-40k max loss | Conditions: none | Data: P&L | Testable: partly | Claim: none | Clarity: high.

**C. Forecasts to track**: BankNifty to reach ~51,000-51,100 same day (date not given, likely 2024); monthly candle to close bearish (month not given).

**D. Comment**: The useful idea is cross-index divergence (Nifty broke 2-week low, BankNifty didn't) as a "catch-down" signal. Weak: it's one live trade, discretionary, and the stop is in rupees, not price.

---

### Video 9: Nifty Weekly Iron Condor Strategy | Stock Market AtoZ EP31 | marketfeed telugu | qMEXKFlN-2U
Useful: YES

**A. Key points**
1. Target: ~1% of deployed capital per week via a hedged Nifty weekly iron condor.
2. Naked strangle: margin ~₹2,00,000, ~0.8-0.82%/week. With hedges: margin drops to ~₹88,000-90,000, return rises ~0.2% to ~1%, max loss capped.
3. Example: sell 25,150 CE at ₹10.35, hedge bought (~₹4.4 as implied; transcript may be wrong) → net ~₹5.95 per side; put side ~₹6 (short put ~24,100 as heard, transcript may be wrong). Combined net credit ~₹12 ≈ 1% of margin.
4. Rule of thumb: pick strikes giving ~₹6 net credit per side.
5. Stop: if total P&L loss > 1% of capital, close all legs, wait for next week.
6. Tool shows POP 87% (claim).
7. Annual math: 0.7% avg × 54 weeks ≈ 37% (actually 52 weeks → ~36%); "worst case 30% after charges" → ₹60,000 on ₹2 lakh.
8. Gap risk examples: 10% gap down hypothetical; 5% gap down on the Trump tariff announcement (as stated).

**B. Rules**
- **B1.** Rule: Nifty weekly hedged iron condor sized so net credit ≈ 1% of margin (~₹6 net per side, ~₹12 total) | Type: options | Market: Nifty weekly | TF: weekly | Entry: day/time not given | Stop: B2 | Exit: expiry or B2 | Conditions: hedges mandatory | Data: option chain prices, margin calculator | Testable: yes | Claim: ~1%/week, POP 87% | Clarity: high.
- **B2.** Rule: close all legs if MTM loss exceeds 1% of capital | Type: options | Market: Nifty weekly | TF: intraday monitoring | Entry: n/a | Stop: −1% of capital | Exit: same; re-enter next week | Conditions: none | Data: MTM P&L | Testable: yes | Claim: none | Clarity: high.
- **B3.** Rule: hedging a short strangle into a condor raises return on margin (0.8% → ~1%) while capping tail loss | Type: options | Market: Nifty | TF: weekly | Entry/Stop/Exit: as B1 | Conditions: SPAN margin benefit | Data: margin data | Testable: yes | Claim: +0.2% weekly | Clarity: high.

**C. Forecasts to track**: none.

**D. Comment**: Simple and fully numeric: 1% credit, 1% stop. Logic gap: with a 1:1 credit-to-stop, an 87% POP number from a tool is not the same as 87% win rate when an early stop exists; must backtest. 54-week year is an arithmetic slip.

---

### Video 10: Iron Condor Strategy Full Tutorial | Weekly Expiry Income | Options Trading Tamil | Traders World | qgdEn7goHaQ
Useful: PARTLY

**A. Key points**
1. Iron condor for weekly expiry income; claim max ~80% probability.
2. Risk per trade: max 2-5% of capital. Never trade without hedges.
3. Book profit when ~50% of max profit is reached.
4. Example: margin ~₹89,000; max profit 6%, max loss 8%, "RR ~1:1"; POP 47%; spot 25,750. One day before expiry (10th), POP shown 75%; closed with ~4% profit on ₹1.5 lakh capital.
5. Budget week check: POP only 40%, margin ~₹94,600; result ~4.3% loss (~₹4,000 as heard) due to sudden fall to ~25,300.
6. Other week: ~3.6% weekly profit; speaker considers 1.5-2% weekly a good return.

**B. Rules**
- **B1.** Rule: book weekly iron condor at 50% of max profit | Type: options | Market: Nifty weekly | TF: weekly | Entry: number not given | Stop: 2-5% of capital | Exit: 50% max profit | Conditions: hedged | Data: option prices | Testable: yes | Claim: ~80% probability | Clarity: medium.
- **B2.** Rule: avoid or cut iron condor in event weeks (Union Budget) when tool POP drops (~40%) | Type: options/macro | Market: Nifty | TF: weekly | Entry: skip | Stop/Exit: n/a | Conditions: scheduled event in expiry week | Data: event calendar, POP/IV | Testable: yes | Claim: budget week lost ~4.3% | Clarity: medium.
- **B3.** Rule: risk max 2-5% of capital per condor | Type: other | Market: any | TF: weekly | Entry/Stop/Exit: 2-5% capital loss cap | Conditions: none | Data: P&L | Testable: partly | Claim: none | Clarity: medium.

**C. Forecasts to track**: none.

**D. Comment**: Event-week filter is the useful piece. Inconsistencies: 6% max profit vs 8% max loss is not 1:1, and capital base jumps between ₹89k margin and ₹1.5 lakh.

---

### Video 11: Its Boring, But It Works | 5-15-50 EMA + Credit Spread Strategy | Dhan | usDXCygpJAc
Useful: YES

**A. Key points**
1. Indicators: 5, 15, 50 EMA (any set allowed). Timeframe: 90-min (or any larger like 2H).
2. Bearish stack (fresh signal): 5 EMA < 15 EMA < 50 EMA → bear call spread: sell 30-delta call, buy 12-delta call, monthly expiry.
3. Bullish stack: 5 > 15 > 50 → bull put spread: sell 30-delta put, buy 12-delta put.
4. Mixed/tangled EMAs (sideways) → add the opposite spread with LOWER delta (e.g. sell 20-delta, buy 10-delta) → iron condor.
5. Profit exit: when 70% of max profit is reached, book and exit.
6. When the trend re-aligns, exit only the opposite (hedge) spread and let the directional spread run.
7. Neutral trigger example: if the signal candle's high breaks and 5 EMA crosses above 15 → move to neutral.
8. Claim: condor safe for ~1.5-1.75% each side, "2 standard deviations covered", "95% chance" of profit.
9. Risk: overnight gap up/down (black swan); follow EMAs robotically, no personal views.

**B. Rules**
- **B1.** Rule: 5<15<50 EMA fresh on 90-min → sell 30Δ call / buy 12Δ call (monthly) | Type: options/positional | Market: Nifty (index not explicitly named) | TF: 90-min | Entry: close of signal candle | Stop: number not given (regime flip) | Exit: 70% max profit or EMA flip | Conditions: fresh alignment | Data: 90-min OHLC, option deltas | Testable: yes | Claim: "boring but works" | Clarity: high.
- **B2.** Rule: 5>15>50 EMA → sell 30Δ put / buy 12Δ put (monthly) | Type: options/positional | Market: Nifty | TF: 90-min | Entry: signal close | Stop: regime flip | Exit: 70% max profit | Conditions: fresh alignment | Data: same | Testable: yes | Claim: none | Clarity: high.
- **B3.** Rule: EMAs tangled → add opposite spread at lower delta (sell 20Δ / buy 10Δ) = iron condor | Type: options | Market: Nifty | TF: 90-min | Entry: when stack breaks (only one MA crossed) | Stop: number not given | Exit: 70% max profit | Conditions: sideways | Data: same | Testable: yes | Claim: 95% profit chance | Clarity: high.
- **B4.** Rule: book any spread at 70% of max profit | Type: options | Market: Nifty | TF: any | Exit: 70% max profit | Testable: yes | Clarity: high | (other fields: n/a).
- **B5.** Rule: when EMAs re-align, close the counter-trend spread only (keep trend spread) | Type: options | Market: Nifty | TF: 90-min | Entry: n/a | Exit: on realignment | Conditions: none | Data: same | Testable: yes | Claim: big profit in black swan if a put is held | Clarity: high.

**C. Forecasts to track**: none.

**D. Comment**: Most mechanical strategy in this packet; fully backtestable. Logic flaw: ~1.5-1.75% distance on a monthly Nifty option is roughly 0.5-1 SD, not 2 SD, so the "95%" claim is overstated. No hard stop for a fast move against the spread.

---

### Video 12: Big Momentum Strategy by Jabalpur Share Bazar || Best Option Strategy 2025 | Jabalpur Share Bazar | zjHP98ksBYs
Useful: PARTLY

**A. Key points**
1. Trade only trending days, not sideways.
2. Two timeframes: 30-min for trend/levels; 5-min for entry, exit, SL.
3. Check volume on breakouts.
4. After the first breakout, wait for a pullback/retracement before entering.
5. Core idea: use the last two days' closing prices to judge day 3's momentum (exact comparison rule: number not given / cut off in transcript).
6. Logic stated: "immature traders open the market, mature traders (FII/DII) close it", so closes matter more than opens.
7. Claims: 80-90% accuracy; ~10% return on capital on 4 Nov (Nifty monthly expiry day per speaker).

**B. Rules**
- **B1.** Rule: derive day-3 bias from the last two daily closes (method not specified) | Type: intraday | Market: Nifty | TF: daily → intraday | Entry/Stop/Exit: number not given | Conditions: trending day expected | Data: daily closes | Testable: partly | Claim: 80-90% accuracy | Clarity: low.
- **B2.** Rule: 30-min for levels, 5-min for execution; enter on pullback after first breakout with volume | Type: intraday | Market: Nifty options | TF: 30-min/5-min | Entry: pullback after first breakout | Stop: number not given | Exit: number not given | Conditions: volume on breakout | Data: 30m/5m OHLCV | Testable: partly | Claim: none | Clarity: medium.
- **B3.** Rule: skip sideways days | Type: intraday | Market: Nifty | TF: daily | Conditions: definition of sideways not given | Testable: partly | Clarity: low | (other fields: n/a).

**C. Forecasts to track**: none.

**D. Comment**: The "two closes predict day 3" core is never actually specified in the kept transcript. Accuracy claim (80-90%) is unsupported; the "mature traders close" premise is folklore.

---

### Video 13: Option Buying जेब खाली करती है, Option Selling तिजोरी! | Satpal Sehrawat | Josh Talks Hindi | ztMBC4YjRPE
Useful: PARTLY (mostly personal story; a few principles)

**A. Key points**
1. Neither buying nor selling is profitable by itself; risk/loss management is the difference.
2. ATM delta ≈ 0.5 → short-term market is ~random (50-50).
3. Edge = small (like 51 vs 49 in tug-of-war); option selling gives "margin of error" and room to adjust because you hold the credit; buying requires being right on direction and timing.
4. Anti-pattern: expiry-day 3:00 PM long straddle (premium ~₹7-9) worked once (₹23k in 5-7 min) then lost heavily over many Thursdays.
5. Intraday = supercar (hard for new traders); positional = slower, more controllable.
6. Benchmark: professional fund managers earn ~12-15%/yr; retail expecting 10-20%/month is unrealistic.
7. Recommended book: "Option Volatility & Pricing" (read 4 times).

**B. Rules**
- **B1.** Rule: AVOID expiry-day 3:00 PM long ATM straddle | Type: options | Market: Nifty weekly | TF: last 30 min of expiry | Entry: 3:00 PM (tested as anti-rule) | Stop/Exit: 3:30 PM expiry | Conditions: premium ~₹7-9 | Data: 1-min option prices on expiry days | Testable: yes | Claim: loses over time | Clarity: high.
- **B2.** Rule: beginners should prefer positional (weekly/monthly) option selling over intraday | Type: options | Market: Nifty | TF: weekly/monthly | Entry/Stop/Exit: number not given | Testable: partly | Claim: none | Clarity: low.
- **B3.** Rule: prefer credit structures because they allow adjustment when wrong | Type: options | Market: Nifty | TF: any | Entry/Stop/Exit: number not given | Testable: partly | Claim: built-in edge | Clarity: low.

**C. Forecasts to track**: none.

**D. Comment**: The one concrete, testable item is the negative rule on 3 PM expiry straddles. ATM delta of 0.5 doesn't prove randomness; it reflects pricing at the forward, but the conclusion (small edge) is reasonable.

---

## 1. Top 10 most promising rules

1. **V11 B1-B3 (5-15-50 EMA credit spreads, 30Δ/12Δ, 70% exit)** — fully mechanical, every parameter given.
2. **V2 B1+B3 (12-month momentum, top 20, monthly rebalance, 200-DMA filter)** — classic factor with clear data needs.
3. **V4 B3 (exit condor when ATM straddle breaks prior-day high, trailing)** — novel, objective vol-based stop.
4. **V9 B1+B2 (condor at ~1% credit on margin, stop at −1% capital)** — simple symmetric numbers, easy to backtest.
5. **V3 B2 (15-min OI + OI-change tracking at max-OI strike)** — turns static max-OI into a time-series signal.
6. **V5 B2 (liquidity sweep of PDH/PDL/PDC/equal highs on 5-min)** — explicit level list makes it codeable.
7. **V8 B1 (cross-index divergence: Nifty broke 2-week low, BankNifty not → target prior-week low)** — testable catch-down hypothesis.
8. **V10 B2 (skip/size down condors in Budget/event weeks)** — cheap filter that may remove the worst weeks.
9. **V13 B1 (anti-rule: 3 PM expiry long straddle)** — easy to confirm or reject with expiry-day data.
10. **V8 B3 (three alternating daily candles → follow-through)** — simple pattern, quick daily-data test.

## 2. CSV

```csv
packet,video_id,title,rule,type,market,timeframe,entry,stop,exit,conditions,data_needed,testable,claim,clarity
Packet_2026-12-04_03,cuy900lemNU,"Option Chain Analysis EP03 LTP Calculator","OI change classifier: OI up = new writers; OI down = writers covering; volume up with flat OI = positions changing hands",options,"Nifty options","intraday/daily","number not given","number not given","number not given","per strike","strike-wise OI, OI change, volume snapshots",partly,"none",medium
Packet_2026-12-04_03,cuy900lemNU,"Option Chain Analysis EP03 LTP Calculator","Heavy call (put) buying is contrarian: does not lead to up (down) move",options,Nifty,intraday,"number not given","number not given","number not given","none specified","buyer-initiated volume per side, next-period index return",partly,"the opposite happens",low
Packet_2026-12-04_03,eMuGV8t3ejo,"6 Steps to build momentum portfolio","Rank universe by 12-month return, hold top 20, rebalance monthly",investing,"Indian equities",monthly,"top 20 by 12M return at month start","none (rebalance acts as stop)","falls out of top 20 at rebalance","universe not given","monthly adjusted closes, universe membership",yes,"momentum persists at least 1 month",high
Packet_2026-12-04_03,eMuGV8t3ejo,"6 Steps to build momentum portfolio","Skewed weights: 50% in ranks 1-5, 50% in ranks 6-20",investing,"Indian equities",monthly,"at rebalance",none,rebalance,"20-stock portfolio","monthly prices",yes,none,high
Packet_2026-12-04_03,eMuGV8t3ejo,"6 Steps to build momentum portfolio","Run momentum only when broad index closes above 200-DMA",investing,"Nifty/broad index (not named)","daily check, monthly action","index > 200-DMA","number not given","index < 200-DMA (action not specified)",none,"daily index closes",yes,none,medium
Packet_2026-12-04_03,eMuGV8t3ejo,"6 Steps to build momentum portfolio","Filter momentum stocks by profit margin, EBITDA margin, quarterly growth",investing,"Indian equities",quarterly,"number not given","number not given","number not given","thresholds not given","quarterly financials",partly,none,low
Packet_2026-12-04_03,fnV3TnPwcMs,"Option Chain Secrets: OI & OI Change","Resistance = highest call OI strike near spot; support = highest put OI strike near spot",options,Nifty,"intraday/next day","number not given","number not given","number not given","near-spot strikes only","strike-wise OI snapshots",yes,"market range-bound 90% of time",medium
Packet_2026-12-04_03,fnV3TnPwcMs,"Option Chain Secrets: OI & OI Change","Re-check key strike every 15 min; rising OI and OI-change % (e.g. 31% to 45%) = level holding",options,Nifty,15-min,"number not given","number not given","number not given","positive OI change","15-min OI snapshots",yes,none,medium
Packet_2026-12-04_03,fnV3TnPwcMs,"Option Chain Secrets: OI & OI Change","Exclude far-OTM ~Rs1 premium strikes from max-OI analysis",options,Nifty,any,n/a,n/a,n/a,"premium ~Rs1","chain with LTP",yes,none,medium
Packet_2026-12-04_03,gMpsKjuOwyk,"Small account weekly Trading Strategy Theta Gainers","Open next-week Nifty iron condor on expiry day 1-3 PM after closing old one",options,"Nifty weekly",weekly,"expiry day 1:00-3:00 PM","see combined-premium exit","combined premium > prior-day high or expiry","sideways per straddle chart","intraday option prices, expiry calendar",yes,"~1% per week",high
Packet_2026-12-04_03,gMpsKjuOwyk,"Small account weekly Trading Strategy Theta Gainers","Sell legs at delta ~0.4/0.5 (as heard), hedges at delta ~0.2",options,"Nifty weekly",weekly,"at entry time","combined-premium exit","combined-premium exit",none,"option greeks",yes,none,low
Packet_2026-12-04_03,gMpsKjuOwyk,"Small account weekly Trading Strategy Theta Gainers","Exit whole condor when 15-min ATM CE+PE combined premium breaks prior day high; trail reference high daily",options,"Nifty weekly",15-min,n/a,"combined premium > prior-day high","same","reference updated each day","15-min ATM CE+PE OHLC",yes,"limits loss to ~cost-to-cost",high
Packet_2026-12-04_03,gMpsKjuOwyk,"Small account weekly Trading Strategy Theta Gainers","Re-enter only when all 4 entry conditions valid again",options,Nifty,15-min,"conditions met","combined-premium exit","combined-premium exit","time, spot, premium below recent high, strikes","same as above",partly,none,medium
Packet_2026-12-04_03,gMpsKjuOwyk,"Small account weekly Trading Strategy Theta Gainers","Raise lot size only after 1-1.5 months of stable results; never double after 4 winning months",other,any,monthly,n/a,n/a,n/a,"track record","P&L history",partly,none,medium
Packet_2026-12-04_03,iTWMIaqYLJg,"Best Nifty Intraday Trading Strategy","Levels only: PDH, PDL, PDC zone, equal highs/lows (2+ touches), 1H swing H/L; no session H/L",intraday,Nifty,"5-min (levels daily/1H)","see sweep rule","number not given","number not given",none,"daily and 1H OHLC",yes,none,high
Packet_2026-12-04_03,iTWMIaqYLJg,"Best Nifty Intraday Trading Strategy","Liquidity sweep then close back inside on 5-min; trade reversal; 200 MA/EMA confluence",intraday,Nifty,5-min,"close back inside after sweep or retest","number not given","next liquidity level or round number","2+ overlapping levels preferred; not first candle","5-min OHLC, levels",yes,"1 SL vs 2 targets in example",medium
Packet_2026-12-04_03,iTWMIaqYLJg,"Best Nifty Intraday Trading Strategy","Skip the first 5-min candle",intraday,Nifty,5-min,"from 9:20",n/a,n/a,none,"5-min OHLC",yes,none,high
Packet_2026-12-04_03,iTWMIaqYLJg,"Best Nifty Intraday Trading Strategy","Max 1-2 trades per day",intraday,Nifty,daily,n/a,n/a,n/a,none,"trade log",yes,none,high
Packet_2026-12-04_03,k3snLfJ0x5o,"Read Option Chain Like a Pro in 8 Minutes","High-OI strike = S/R; holds if OI change rises as price approaches; breaks if OI unwinds",options,Nifty,intraday,"number not given","number not given","number not given","price approaching strike","strike OI and OI change time series",yes,none,medium
Packet_2026-12-04_03,k3snLfJ0x5o,"Read Option Chain Like a Pro in 8 Minutes","Buyers use ATM/ITM, max 2-3 strikes OTM near expiry",options,Nifty,"intraday/weekly",n/a,"number not given","number not given","near expiry","option prices by moneyness",yes,"OTM stagnant due to theta",high
Packet_2026-12-04_03,k3snLfJ0x5o,"Read Option Chain Like a Pro in 8 Minutes","Sellers avoid far-OTM ~Rs2 premiums",options,Nifty,weekly,"number not given","number not given","number not given","premium ~Rs2-3","option prices",yes,"Rs2 to Rs10 = multi-x loss",medium
Packet_2026-12-04_03,nPsJi26J4QM,"Call Condor Trade 1st July Expiry","Weekly Nifty call condor; book ~50% max profit with ~2 days left",options,"Nifty weekly",weekly,"number not given","number not given","~50% max profit or near expiry","low VIX","option prices, VIX",partly,"~3.5% per week (transcript may be wrong)",low
Packet_2026-12-04_03,nPsJi26J4QM,"Call Condor Trade 1st July Expiry","Short strikes ~400 Nifty points away",options,Nifty,weekly,"number not given","number not given","number not given","low VIX","spot, strikes",partly,"400-pt move highly unlikely",low
Packet_2026-12-04_03,pVmwL-AdeME,"Live Trading Options Buying - Big Trend","Weeks dipped but closed positive and current week threatens strong bearish candle: target prior-week low",intraday,BankNifty,"weekly context, intraday execution","buy puts (strike not given)","fixed Rs30-40k loss","spot at prior-week low 51000-51100","Nifty broke 2-week low, BankNifty not","weekly/daily OHLC both indices",partly,none,medium
Packet_2026-12-04_03,pVmwL-AdeME,"Live Trading Options Buying - Big Trend","Bearish-bias day: ignore bullish first 15-min candle; buy puts on post-9:30 bounce in tranches",intraday,BankNifty,"1-5 min","9:30-9:40 on bounce","fixed rupee","target spot level","higher TF bearish","1-min/5-min data",partly,"high chance of dip after 9:30 bullish candle",medium
Packet_2026-12-04_03,pVmwL-AdeME,"Live Trading Options Buying - Big Trend","Three alternating daily candles: expect follow-through next",swing,BankNifty,daily,"number not given","number not given","number not given","3 alternating colours","daily OHLC",yes,"follow-through more likely than reversal",medium
Packet_2026-12-04_03,pVmwL-AdeME,"Live Trading Options Buying - Big Trend","Fix max daily loss in rupees before trade and size into it",other,any,daily,n/a,"Rs30-40k",n/a,none,P&L,partly,none,high
Packet_2026-12-04_03,qMEXKFlN-2U,"Nifty Weekly Iron Condor Strategy EP31","Hedged weekly condor with net credit ~1% of margin (~Rs6 net per side)",options,"Nifty weekly",weekly,"day/time not given","-1% of capital","expiry or stop","hedges mandatory","option prices, margin calculator",yes,"~1% per week; POP 87%",high
Packet_2026-12-04_03,qMEXKFlN-2U,"Nifty Weekly Iron Condor Strategy EP31","Close all legs if MTM loss > 1% of capital",options,"Nifty weekly","intraday monitoring",n/a,"-1% of capital","same; re-enter next week",none,"MTM P&L",yes,none,high
Packet_2026-12-04_03,qMEXKFlN-2U,"Nifty Weekly Iron Condor Strategy EP31","Hedging strangle into condor raises return on margin 0.8% to ~1% and caps loss",options,Nifty,weekly,"as condor","as condor","as condor","SPAN margin benefit","margin data",yes,"+0.2% per week",high
Packet_2026-12-04_03,qgdEn7goHaQ,"Iron Condor Strategy Full Tutorial Tamil","Book weekly iron condor at 50% of max profit",options,"Nifty weekly",weekly,"number not given","2-5% of capital","50% max profit",hedged,"option prices",yes,"~80% probability",medium
Packet_2026-12-04_03,qgdEn7goHaQ,"Iron Condor Strategy Full Tutorial Tamil","Skip or cut condor in event weeks (Budget) when POP ~40%",options,Nifty,weekly,skip,n/a,n/a,"scheduled event in expiry week","event calendar, POP/IV",yes,"budget week lost ~4.3%",medium
Packet_2026-12-04_03,qgdEn7goHaQ,"Iron Condor Strategy Full Tutorial Tamil","Risk max 2-5% of capital per condor",other,any,weekly,n/a,"2-5% of capital",n/a,none,P&L,partly,none,medium
Packet_2026-12-04_03,usDXCygpJAc,"5-15-50 EMA + Credit Spread Strategy","5<15<50 EMA fresh on 90-min: sell 30-delta call, buy 12-delta call (monthly)",options,"Nifty (not named)",90-min,"signal candle close","EMA regime flip (no hard stop)","70% max profit or flip","fresh alignment","90-min OHLC, option deltas",yes,"boring but works",high
Packet_2026-12-04_03,usDXCygpJAc,"5-15-50 EMA + Credit Spread Strategy","5>15>50 EMA: sell 30-delta put, buy 12-delta put (monthly)",options,"Nifty (not named)",90-min,"signal candle close","EMA regime flip","70% max profit","fresh alignment","90-min OHLC, option deltas",yes,none,high
Packet_2026-12-04_03,usDXCygpJAc,"5-15-50 EMA + Credit Spread Strategy","EMAs tangled: add opposite spread at lower delta (sell 20, buy 10) = iron condor",options,"Nifty (not named)",90-min,"when only one MA crosses","number not given","70% max profit",sideways,"90-min OHLC, option deltas",yes,"95% profit chance (2 SD claim)",high
Packet_2026-12-04_03,usDXCygpJAc,"5-15-50 EMA + Credit Spread Strategy","Book any spread at 70% of max profit",options,Nifty,any,n/a,n/a,"70% max profit",none,"option prices",yes,none,high
Packet_2026-12-04_03,usDXCygpJAc,"5-15-50 EMA + Credit Spread Strategy","On EMA re-alignment close only the counter-trend spread",options,Nifty,90-min,n/a,n/a,"on realignment",none,"90-min OHLC",yes,"big profit in black swan if put held",high
Packet_2026-12-04_03,zjHP98ksBYs,"Big Momentum Strategy Jabalpur Share Bazar","Use last two daily closes to set day-3 bias (method not specified)",intraday,Nifty,"daily to intraday","number not given","number not given","number not given","trending day expected","daily closes",partly,"80-90% accuracy",low
Packet_2026-12-04_03,zjHP98ksBYs,"Big Momentum Strategy Jabalpur Share Bazar","30-min levels, 5-min execution; enter pullback after first breakout with volume",intraday,"Nifty options","30-min/5-min","pullback after first breakout","number not given","number not given","volume on breakout","30m/5m OHLCV",partly,none,medium
Packet_2026-12-04_03,zjHP98ksBYs,"Big Momentum Strategy Jabalpur Share Bazar","Skip sideways days",intraday,Nifty,daily,n/a,n/a,n/a,"sideways not defined","daily OHLC",partly,none,low
Packet_2026-12-04_03,ztMBC4YjRPE,"Option Buying vs Option Selling Satpal Sehrawat Josh Talks","Avoid expiry-day 3:00 PM long ATM straddle",options,"Nifty weekly","last 30 min of expiry","3:00 PM (anti-rule test)",none,"3:30 PM expiry","premium ~Rs7-9","1-min option prices on expiry days",yes,"loses over time",high
Packet_2026-12-04_03,ztMBC4YjRPE,"Option Buying vs Option Selling Satpal Sehrawat Josh Talks","Beginners prefer positional option selling over intraday",options,Nifty,"weekly/monthly","number not given","number not given","number not given",none,"P&L by style",partly,none,low
Packet_2026-12-04_03,ztMBC4YjRPE,"Option Buying vs Option Selling Satpal Sehrawat Josh Talks","Prefer credit structures because they allow adjustment",options,Nifty,any,"number not given","number not given","number not given",none,"P&L comparison",partly,"built-in edge",low
```

ALL VIDEOS DONE: 13
