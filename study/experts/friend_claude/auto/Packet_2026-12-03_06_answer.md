# Packet_2026-12-03_06 — Analysis (14 videos)

Notes on conventions used below:
- "(transcript may be wrong)" = number written as heard in auto-captions; looks garbled or inconsistent.
- "number not given" = speaker did not state it; nothing guessed.
- Nifty lot size: one speaker says it is 65 from Jan 2026 (previously 75). Any ₹ figure per lot from older videos must be rescaled.
- CLAIM = the speaker's own statistic or result. Treat it as something to test, not as a fact.

---

### Video 1: Hit & Forget Options Trading Strategy | Equity Income | -79bvB---FQ
Useful: PARTLY

**A. Key points**
1. Nifty 4-leg cross-expiry position, 1 lot each leg: BUY monthly ATM PE, SELL weekly PE ~200 pts ITM, BUY weekly ATM (liquid) CE, SELL monthly CE 1 strike ITM.
2. CLAIM: max loss ~₹568–573 per lot (~22 Nifty points); max reward > ₹4,000 per lot; "gap risk minimal".
3. Risk reduction: sell an extra far-OTM monthly CE (described as a "3:1 credit spread") → CLAIM: max loss falls by 50%+ to ~₹243.
4. Warning: simulator payoff for mixed weekly/monthly expiries is unreliable because weekly and monthly IV/vega/theta differ.
5. Target: ~₹3,000–4,000 profit, or exit at weekly expiry close.

**Critical review of the Gemini notes**
- Leg logic: long monthly PE + short monthly ITM CE ≈ a **synthetic short monthly future**. Long weekly ATM CE + short weekly ITM PE ≈ a **synthetic long weekly future**, with a strike offset. So the net position is close to a **weekly-vs-monthly futures calendar spread**, with a small delta and P&L that mainly comes from strike offsets, carry and IV skew. A reward above ₹4,000 against a 22-point risk is very doubtful unless the price moves past the strike offsets. Re-check this on a real payoff.
- "Defined risk" is true only up to weekly expiry. After weekly expiry the two monthly legs stay open as a naked synthetic short, so the risk is **not** defined unless they are closed at weekly expiry. The notes do not say this.
- ₹568 ÷ 22 pts ≈ 26 units, which implies an old lot size (~25). At the current 65 lot, the per-lot ₹ numbers are wrong.
- "Chaotic market / start of month" entry condition is vague: number not given.
- "3:1 credit spread" adjustment: strike, quantity and premium are not given.

**B. Rules**
- **R1.1** Nifty weekly-vs-monthly 4-leg diagonal: Buy 1 monthly ATM PE, Sell 1 weekly PE ~200 pts ITM, Buy 1 weekly ATM CE, Sell 1 monthly CE 1 strike ITM. / Type: options / Market: Nifty / Timeframe: entry early in monthly series, held to weekly expiry / Entry: all 4 legs together; timing "start of month or chaotic market" (number not given) / Stop: none; relies on theoretical max loss ~22 pts / Exit: profit ₹3,000–4,000 per lot (old lot size) or square off all legs at weekly expiry close / Conditions: liquid weekly ATM strike; must close monthly legs at weekly expiry / Data needed: Nifty weekly + monthly option chain minute data, IV / Testable: yes / Claim: max loss ₹568–573 (~22 pts), reward >₹4,000 per lot / Clarity: medium
- **R1.2** Add a far-OTM monthly CE sale to the R1.1 position to cut max loss by ≥50% (~₹243). / Type: options / Market: Nifty / Timeframe: same as R1.1 / Entry: when R1.1 is active; strike and quantity not given ("3:1") / Stop: overall spread / Exit: with R1.1 / Conditions: number not given / Data needed: option chain / Testable: partly / Claim: max loss ₹568 → ~₹243 / Clarity: low
- **R1.3** Do not trust simulator payoffs for mixed-expiry option structures; stress-test weekly and monthly IV separately. / Type: other / Market: any index options / Timeframe: planning / Entry: N/A / Stop: N/A / Exit: N/A / Conditions: cross-expiry positions / Data needed: IV term structure / Testable: no / Claim: none / Clarity: high

**C. Forecasts to track:** none.

**D. Comment:** The unusual part is pairing a synthetic long weekly against a synthetic short monthly. In effect this is a futures calendar with a strike offset, not a "hit & forget" option trade. The claimed reward-to-risk is implausible for a near-delta-neutral structure. The leftover naked monthly legs after weekly expiry are an unmentioned risk.

---

### Video 2: Opening Range Breakout Strategy In Hindi, ORB Strategy Complete Course | Mahatmaji Technical | -ecnlfaneCQ
Useful: YES

**A. Key points**
1. CLAIM: plain ORB without context has only ~30% accuracy. Fix: add a daily trend filter and an open-location filter.
2. Bull scan (Chartink, daily, run after 4:00 PM): High > prev High AND Low > prev Low AND Close > prev Close. Universe: F&O stocks.
3. Long open filter (pre-open check 9:08–9:15): Open < prev Close AND Open > prev Low ("discount open").
4. Bear scan: High < prev High AND Low < prev Low AND Close < prev Close.
5. Short open filter: Open > prev Close AND Open < prev High ("premium open").
6. Mark the 9:15–9:20 5-min candle high/low; its colour does not matter. Skip if the candle is "abnormally large" (threshold not given).
7. Entry on the running candle the moment the high (long) or low (short) is crossed; do not wait for the 5-min close.
8. SL = opposite end of the first 5-min candle.
9. Exit = 3:20 PM square-off (open target), or for conservative traders Pivot R1/R2 (S1/S2) or Fibonacci 1.618 extension (base of extension not stated; most likely the first candle range). Strictly intraday, no BTST.
10. Restrict the universe to F&O or Nifty 50/100 (not the whole cash market of 2,000+ stocks).

**Review:** The Gemini notes are good. Gaps: the "abnormally large candle" threshold is not given (test as first-candle range > k × 14-day ATR, choosing k by test). Behaviour on a gap through the trigger is not stated. Position size is not given. The pre-open "Open" = the 9:08 equilibrium price.

**B. Rules**
- **R2.1** Long ORB: previous day HH+HL+HC (F&O stock), today Open between prev Low and prev Close, buy on break of the 9:15–9:20 5-min high. / Type: intraday / Market: NSE F&O stocks / Timeframe: 5-min + daily filter / Entry: tick break above the first 5-min candle high (running candle) / Stop: first 5-min candle low / Exit: 3:20 PM; alternative R1/R2 pivot or 1.618 Fib extension / Conditions: daily H>H1, L>L1, C>C1; prev Low < Open < prev Close; skip abnormally large first candle (number not given) / Data needed: daily OHLC, 5-min intraday, pre-open price / Testable: yes / Claim: plain ORB ~30% accuracy (the filter is claimed to improve it, improved number not given) / Clarity: high
- **R2.2** Short ORB: previous day LH+LL+LC, today Open between prev Close and prev High, short on break of the first 5-min low. / Type: intraday / Market: NSE F&O stocks / Timeframe: 5-min + daily / Entry: tick break below the first 5-min low / Stop: first 5-min candle high / Exit: 3:20 PM or S1/S2 or 1.618 Fib / Conditions: H<H1, L<L1, C<C1; prev Close < Open < prev High / Data needed: same as R2.1 / Testable: yes / Claim: same / Clarity: high
- **R2.3** Use only F&O or Nifty 50/100 stocks for intraday momentum ORB, not all cash stocks. / Type: intraday / Market: NSE / Timeframe: daily screener / Entry: N/A / Stop: N/A / Exit: N/A / Conditions: liquidity / Data needed: F&O list / Testable: yes (compare universes) / Claim: cleaner trends / Clarity: high

**C. Forecasts to track:** none.

**D. Comment:** The new twist is the "discount/premium open" condition: buy an uptrend stock that opens weak but above yesterday's low. This is a pullback-then-breakout filter and it is easy to backtest. Weaknesses: the first-candle stop can be very wide relative to price, and the 3:20 exit with no trailing stop can give back intraday gains.

---

### Video 3: (title not given) | (channel not given) | 3Fle1TXY_gQ
Useful: YES

**A. Key points**
1. Monthly Nifty put structure, non-directional, aimed at a high probability of profit (CLAIM 70–90%, later shown POP 92.85% → 95%).
2. Example entry: Monday 3 Aug, 9:30 AM, spot 24,550, monthly expiry 25 Aug.
3. Buy 1 × 24,400 PE (₹164). Sell puts further down: started with 1 × 24,000 PE, then 2 lots, then moved the sold strike lower and added lots until **4 short puts**. Final short strike not clearly given; later prices mention a 23,850 PE. Lower breakeven ~23,573–23,646 (~900 pts below spot). No upside risk because of the net credit.
4. Margin 4.31 lakh before hedge. Bought **3 weekly 23,300 PE** (next-but-one weekly, 11 Aug) to cut margin to ~2.1 lakh. Weekly puts expiring next day (4 Aug) were rejected as useless.
5. Target: 2% on margin (~₹4,000 on ₹2 lakh) is considered good. Upside outcome is ~₹2,500 (transcript says "₹2500 ₹28", may be wrong). Downside could pay ~₹38,000.
6. Hedge roll: one day before the weekly hedge expires (10 Aug, near close), **first buy** the next weekly hedge (18 Aug 23,500 PE ×3), **then sell** the old one, to avoid a margin shortfall. Repeated later: buy 25 Aug 23,300 PE ×3, then close the 18 Aug 23,500.
7. Adjustment: when downside risk grows, move the hedge puts up (closer) and square off the 24,400 long put.
8. CLAIMED path: profit ₹761 → ₹1,086 → ₹2,700 (1.7–1.8%) → ₹8,080 → ₹9,296 → ₹11,000 (5.5% on ₹2 lakh). Sold put moved 56.4 → 29.3 (₹7,000 profit). Hedge losses ₹1,300 + ₹600.

**B. Rules**
- **R3.1** Monthly Nifty 1×4 put ratio with weekly margin hedge: buy 1 monthly PE ~150 pts OTM, sell 4 monthly PEs further OTM so lower breakeven is ~900 pts below spot with net credit, buy 3 weekly PEs further OTM (≥1 week to expiry) to cut margin. / Type: options / Market: Nifty / Timeframe: positional, ~3 weeks to monthly expiry / Entry: Monday 9:30 AM of first week of monthly series / Stop: none fixed; adjust when downside threatened / Exit: 2% on margin is acceptable; example held to ~5.5% / Conditions: net credit; lower breakeven ~900 pts below spot; exact short strike not clearly given / Data needed: Nifty monthly and weekly option chain, margin calculator / Testable: yes / Claim: POP 92.85–95%; 5.5% in ~3 weeks / Clarity: medium
- **R3.2** Roll the weekly margin hedge 1 trading day before it expires; buy the new hedge first, then close the old one. / Type: options / Market: Nifty / Timeframe: weekly / Entry: day before hedge expiry, near close / Stop: N/A / Exit: N/A / Conditions: hedge must give margin benefit on expiry day / Data needed: margin rules / Testable: partly / Claim: avoids margin shortfall / Clarity: high
- **R3.3** If price falls toward the short puts, move the weekly hedge puts up and close the long ATM-ish put. / Type: options / Market: Nifty / Timeframe: positional / Entry: trigger level not given / Stop: N/A / Exit: N/A / Conditions: number not given / Data needed: option chain / Testable: partly / Claim: none / Clarity: low

**C. Forecasts to track:** none.

**D. Comment:** Using the next-but-one weekly put purely as a margin hedge is a practical idea, and so is the "buy new before selling old" roll. Weakness: four naked-ish short puts against one long put have heavy tail risk in a gap-down. The weekly hedge rolls cost money (₹1,900 lost here). One good month is not evidence.

---

### Video 4: How to Find 100x Multibagger Stocks (and blow up your wealth) | Deepak Khatwani | 4_SmdEdM6l0
Useful: YES

**A. Key points**
1. Historic screen (screener.in): market cap > ₹10,000 cr AND price up >100x over 40 years → ~45 companies, ~30% consumer-facing (Titan, Britannia, TVS Motor, Bajaj Finance). CLAIM: among ~3,200 companies with mcap > ₹100 cr, only ~5% chance of a 100-bagger.
2. 10-year version: mcap > ₹500 cr AND 10-yr CAGR ≥ 58% (58% CAGR ≈ 96x in 10 years) → almost no large-cap names. Conclusion: picking already-large companies is "dead" because small size is rule #1.
3. Portfolio math: 100x in 35 years = only ~14% CAGR. One 1,000-bagger in a 10-stock portfolio → 100x in 20 years = ~26% CAGR. Goal: **50% annual return at portfolio level**.
4. Sizing math: 5 stocks × 20%; one stock 4x (+300%) and the others flat → portfolio +60%, post-tax ~48–52%.
5. Driver: EPS up 4x AND PE re-rating 6 → 56 (~9x) = a huge short-term move.
6. **Explosive growth trigger:** quarterly operating profit (EBITDA) YoY growth > 70% OR EPS YoY growth > 140%.
7. **Breakout quarter:** quarterly operating profit is the highest of the last 13 quarters. Both conditions must hold **in the same quarter**.
8. Refex example: Sep-2022 quarter EBITDA +208% YoY (later said "28%", transcript may be wrong), operating profit ₹38 cr (13-quarter high), price ₹25 → ₹600 within ~2 years. Also met the conditions in Dec-2018 at ~₹5.
9. **Freshness filter:** discard the stock if it met the same conditions in the previous quarter (take only the first trigger).
10. **Technical filter:** discard if MarketSmith India RS rating < 80.
11. CLAIMED results: screen of Mar-2025 results (run May 2025) → one stock (heard "Indocham", name may be wrong) ₹180 → ₹730 (+300%) in < 6 months; ASM Technologies +115%; one exit at +75%; portfolio +70% in < 6 months.
12. Sizing: capital < ₹10 lakh → 5 stocks × 20%. As capital grew, 7 → 10 → now 12 stocks. A 1% position is useless even for a 1,000-bagger.
13. Holding period and exit rule: number not given.

**B. Rules**
- **R4.1** Buy candidates where, in the latest quarter, operating profit YoY growth > 70% (or EPS YoY > 140%) AND operating profit is the highest of the last 13 quarters. / Type: investing / Market: Indian listed stocks (small and mid caps) / Timeframe: quarterly results season / Entry: after results, once filters pass; exact entry price rule not given / Stop: number not given / Exit: number not given / Conditions: both conditions in the same quarter; small size preferred / Data needed: quarterly EBITDA and EPS history (≥13 quarters), price / Testable: yes / Claim: Refex 25 → 600; 2025 screen portfolio +70% in < 6 months / Clarity: high
- **R4.2** Only take the first quarter a stock triggers R4.1; skip it if it also triggered the previous quarter. / Type: investing / Market: Indian stocks / Timeframe: quarterly / Entry: as R4.1 / Stop: N/A / Exit: N/A / Conditions: no trigger in quarter t-1 / Data needed: quarterly history / Testable: yes / Claim: reduces the "problem of plenty" / Clarity: high
- **R4.3** Reject R4.1 candidates with RS rating < 80 (MarketSmith India). / Type: investing / Market: Indian stocks / Timeframe: at screening / Entry: RS ≥ 80 / Stop: N/A / Exit: N/A / Conditions: RS rating source MarketSmith India / Data needed: RS rating, or a 12-month relative-strength percentile as a proxy / Testable: yes / Claim: none / Clarity: high
- **R4.4** Concentrate: 5 positions × 20% when capital < ₹10 lakh; widen to 7/10/12 positions as capital grows. / Type: investing / Market: Indian stocks / Timeframe: portfolio / Entry: N/A / Stop: N/A / Exit: N/A / Conditions: capital thresholds above ₹10 lakh not given / Data needed: N/A / Testable: partly / Claim: one 4x stock → +60% portfolio (48–52% post-tax) / Clarity: medium

**C. Forecasts to track:** none (goal of 50% CAGR at portfolio level, not a forecast).

**D. Comment:** A precise, testable earnings-inflection screen (70% EBITDA growth + 13-quarter high + first trigger + RS ≥ 80), close to a CANSLIM/Minervini style. Weaknesses: survivorship and cherry-picked examples; growth from a tiny base passes easily; no exit or stop rule, so the backtest result depends on the exit you choose.

---

### Video 5: ₹10K BTST Bank Nifty Option Buying Strategy – Part 2 | Sanket Thakar, CMT | 8rgJ9-4vfyo
Useful: YES

**A. Key points**
1. Rationale: BankNifty has larger overnight moves (big gaps or a sharp move right after 9:15), which favours option **buying** held overnight ("gamma explosion" of far OTM options).
2. At **9:20 AM** every day, find the BankNifty CE and the PE whose LTP is **closest to ₹100**, regardless of moneyness. Example: CE ₹100.35 (strike heard as 61,000) and PE ₹102.75 (strike heard as 58,000/50,800; transcript may be wrong).
3. Place a **buy-stop at +50%** of the 9:20 price (₹100 → ~₹150).
4. On fill: **SL = 50% below entry price** (₹150 → ₹75; transcript says "375", may be wrong).
5. **No target.** Hold overnight, **exit next day at 9:25 AM** at market. If the SL is hit intraday or at next-day open, exit there.
6. Both CE and PE can trigger on the same day (rare); take both. If neither triggers, no trade.
7. Lot count: tested with 1 lot ("5 lots also fine"). Average capital ~₹6,000 per trade. Slippage and taxes included in the backtest.
8. Answers a viewer's objection: the backtest was re-run on monthly expiry, since BankNifty weekly options were discontinued. Expiry selection rule: number not given (current monthly implied).
9. CLAIMS (backtest, year by year): 2017 56%, 2018 ~1,200%, 2019 ~2,000%, other years 4,000/10,000/1,300/1,600% (transcript may be wrong); last year 31%; total ~3,800%; profitable every year; smooth equity curve.

**B. Rules**
- **R5.1** BankNifty BTST ₹100 breakout: at 9:20 pick the CE and PE with LTP closest to ₹100; buy whichever trades 50% higher; SL 50% below entry; exit next day 9:25. / Type: options / Market: BankNifty options (monthly expiry now) / Timeframe: intraday entry, overnight hold / Entry: buy-stop at 1.5 × 9:20 LTP / Stop: 0.5 × entry price (intraday or at next open) / Exit: next trading day 9:25 AM, no target / Conditions: no trade if not triggered; both sides allowed / Data needed: BankNifty option minute data with 9:20 LTPs, next-day 9:25 prices / Testable: yes / Claim: profitable every year since 2017; ~3,800% total; last year 31%; ~₹6,000 capital per trade / Clarity: high

**C. Forecasts to track:** none.

**D. Comment:** Very clean and mechanical, with a fixed-premium (not fixed-moneyness) strike choice. Weakness: returns quoted as % of ~₹6,000 per trade make 1,000%+ figures meaningless without a fixed-capital definition. Monthly-only BankNifty options (lower gamma early in the month) may have changed the edge since weekly expiry ended. Check post-Nov-2024 data separately.

---

### Video 6: Directional option selling | Hedged Option Selling | Rule based strategy | nifty option selling p6 | Neu Markets | 9Q-cNE-mi2E
Useful: YES

**A. Key points**
1. Directional hedged selling is used because of "non-linear theta decay" (premium sits still, then collapses in 1–2 days). Max loss is known in advance.
2. Indicator: channel indicator heard as "कैलकुलर चैनल" (probably Keltner Channel; transcript may be wrong), "volatility" setting = 1, other settings default.
3. Chart timeframe: entry candle closes at 10:15, so likely a **1-hour chart** (9:15–10:15). Not stated explicitly.
4. Rule 1 (slope): after a compression, a breakout candle from a **flat** channel = no trade (better suited to non-directional strategies).
5. Rule 2 (candle): wait for the first pullback to the mean, then a proper **bearish candle** (for downside) or **bullish candle** (for upside). Enter at that candle's close.
6. Slope check: draw a line from the last swing high of the channel top (or 7–10 candles back) to the current channel top. Slope must be **> 30°**.
7. Expiry: current weekly if **> 3 days** (e.g. 4 days) remain, else next expiry.
8. Structure (bearish example with puts): buy 1 lot **50 pts** away, sell 2 lots **250 pts** away, buy 1 lot **50 pts further** (300 pts away). This is a broken-wing ratio butterfly. Margin ~₹10 lakh (number of lots not given). CLAIM: R:R 1:3.5.
9. SL: if the entry candle is big → exit on a close beyond the entry candle's extreme. If small → exit on a candle close beyond the channel top/bottom. Conservative traders always use the channel edge.
10. Exit: at ~**85% of max profit**, or roll, or trail. On expiry day (after ~2 PM) book if return > **3%**.
11. CLAIMS: SL losses are usually **1.5–2%** of margin (or "1–2%"); a big move with rolling gives **14–15%** or more.

**B. Rules**
- **R6.1** Channel-slope pullback entry: after a flat channel, wait for the channel to slope > 30° and a pullback-to-mean candle in the trend direction to close; then open a 1-2-1 broken-wing ratio (buy 50 pts OTM, sell 2 at 250 pts, buy 1 at 300 pts) in the trend direction. / Type: options / Market: Nifty / Timeframe: likely 1-hour candles; weekly options / Entry: close of the bullish/bearish pullback candle / Stop: candle close beyond entry candle extreme (big candle) or beyond channel edge (small candle or conservative) / Exit: ~85% of max profit, or roll/trail / Conditions: channel slope > 30°; current expiry if > 3 days left else next / Data needed: Nifty hourly OHLC, Keltner-type channel (multiplier 1), weekly option chain / Testable: partly (the 30° slope depends on chart scaling; needs to be converted to % slope per bar) / Claim: R:R 1:3.5; SL losses 1.5–2%; big moves 14–15% / Clarity: medium
- **R6.2** On expiry day, book the position if the return is > 3% of margin. / Type: options / Market: Nifty / Timeframe: expiry day after ~2 PM / Entry: N/A / Stop: N/A / Exit: book if > 3% / Conditions: position from R6.1 / Data needed: P&L / Testable: yes / Claim: 3% is a good result vs 1.5–2% typical loss / Clarity: high

**C. Forecasts to track:** none.

**D. Comment:** A clear "no trade from a flat channel" filter is a useful idea. Weakness: "30° slope" depends on screen scaling. It must be converted into something like channel midline change ≥ x% over n bars. The indicator name is uncertain.

---

### Video 7: Warren Buffett - 4 Lesson from Greatest Investor | Invest Mindset | 9S7PbKVqXqs
Useful: NO — a generic Buffett biography and motivation (compounding, read daily, understandable business, good management). The transcript is heavily garbled and has no testable or unusual numeric rule.

---

### Video 8: Options में Swing Trading कैसे करें? MTF Strategy Full Guide! Priyank Sharma | HOLD with Priyank | Ae_yoM9a144
Useful: YES

**A. Key points**
1. All analysis is done after market hours. Execution is at 9:15 with GTT orders for SL and target.
2. **Weekly step (weekend or Monday evening):** mark the previous week's High (PWH) and Low (PWL).
3. **Daily step (after the 3:30 close, Mon–Thu):** select the instrument if today's price traded above PWH but **closed back below PWH**, or traded below PWL but **closed back above PWL** (failed breakout). Any one of Mon/Tue/Wed/Thu counts; the number of candles above does not matter.
4. Universe: F&O stocks (~150–200). He drops ~50 he never trades and those whose lot size breaks risk rules, leaving ~40–50 checked. Also Nifty and other indices.
5. **15-min step:** for a failed PWH breakout, find the swing **low immediately before the highest high**. A break below it = short entry. SL above the highest high. Target = PWL. Mirror for longs: swing high before the lowest low; SL below the lowest low; target = PWH.
6. If the trigger already broke on the signal day, enter at next morning's open. Gaps are OK if R:R still holds.
7. **R:R filter:** distance to target must be ≥ 1 × risk (minimum 1:1). If 1:1 is reached before the full target, book the first part at 1:1 (fraction not given).
8. Example: Nifty week of 24 Nov (2025), next week starting Mon 1 Dec; max R:R ~1.4.
9. How to translate it into options (strike, expiry): cut off in the transcript, number not given.

**B. Rules**
- **R8.1** Weekly failed-breakout short: price trades above the previous week's high but a daily candle (Mon–Thu) closes back below it; on the 15-min chart, short on a break of the swing low before the highest high; SL above that high; target the previous week's low. / Type: swing / Market: NSE F&O stocks and Nifty (futures, cash, options) / Timeframe: weekly + daily + 15-min / Entry: 15-min break of swing low before the highest high (or next open if already broken) / Stop: above the highest high of the move / Exit: partial at 1:1, rest at PWL / Conditions: target ≥ 1R; signal only Mon–Thu / Data needed: weekly/daily/15-min OHLC / Testable: yes / Claim: none numeric / Clarity: high
- **R8.2** Weekly failed-breakdown long: mirror of R8.1 (trade below PWL, daily close back above, 15-min break of the swing high before the lowest low, SL below the lowest low, target PWH). / Type: swing / Market: same / Timeframe: same / Entry: 15-min break of swing high / Stop: below the lowest low / Exit: 1:1 partial, PWH final / Conditions: target ≥ 1R / Data needed: same / Testable: yes / Claim: none / Clarity: high
- **R8.3** Trade only F&O stocks whose lot size fits the risk budget (~40–50 names out of 150–200). / Type: swing / Market: NSE F&O / Timeframe: N/A / Entry: N/A / Stop: N/A / Exit: N/A / Conditions: risk per trade not given / Data needed: lot sizes, ATR / Testable: partly / Claim: none / Clarity: medium

**C. Forecasts to track:** none.

**D. Comment:** A clean multi-timeframe "failed weekly breakout → back to the other side of the range" swing rule, and fully codable. Weakness: the target of the full prior-week range plus a stop above the extreme often gives R:R < 1, so many signals will be filtered out. The options-specific part was not captured.

---

### Video 9: Secret Options Trading Strategy | Trade with Sanchit | ApmApFcu-SQ
Useful: PARTLY

**A. Key points**
1. Claimed rationale: the market is sideways 70% of the time ("90% now"), especially the index on its expiry day. CLAIM: Nifty does not move > 170 pts intraday ~90% of the time.
2. Timing: Nifty on the day before expiry and on expiry day (said "Monday and Thursday plan"; Nifty expiry is now Tuesday, transcript may be wrong). Midcap Nifty on "Friday and Monday" (transcript may be wrong).
3. Entry at **9:30 AM** (or 10:00).
4. Structure: **sell 2 ATM CE, buy 1 CE one strike ITM, buy 1 CE one strike OTM** (example spot ~25,4xx: sell 25,400 CE ×2, buy 25,300 and 25,500). This is a **long call butterfly (net debit)**, not true "option selling". The put-side version gives about the same payoff.
5. CLAIMS (Nifty): max loss per lot heard as "08" (transcript may be wrong), max profit ~₹2,100 per lot, R:R 1:4, POP 27%, margin ~₹31,000 per lot (heard "₹1,270", transcript may be wrong).
6. Midcap Nifty version: CLAIM R:R > 1:11, POP 15%. Wider version (one more strike away): loss ₹285, profit ₹3,465.
7. Exit rule: number not given (implicitly hold to expiry).

**B. Rules**
- **R9.1** Expiry-eve/expiry-day ATM call butterfly on Nifty at 9:30: sell 2 ATM CE, buy 1 ITM CE (1 strike) and 1 OTM CE (1 strike). / Type: options / Market: Nifty / Timeframe: intraday or overnight on the day before expiry and expiry day / Entry: 9:30–10:00 AM / Stop: none; max loss = debit / Exit: number not given (expiry) / Conditions: expiry week of the index traded / Data needed: Nifty option chain 9:30 and expiry settlement / Testable: yes / Claim: R:R 1:4, POP 27%; Nifty < 170 pts intraday 90% of the time / Clarity: medium
- **R9.2** Midcap Nifty version of R9.1 (optionally one strike wider). / Type: options / Market: Nifty Midcap Select / Timeframe: day before expiry + expiry / Entry: 9:30 / Stop: debit / Exit: expiry / Conditions: same / Data needed: Midcap Select options (liquidity check) / Testable: yes / Claim: R:R 1:11, POP 15%; wider: loss ₹285 / profit ₹3,465 / Clarity: medium

**C. Forecasts to track:** none.

**D. Comment:** This is a standard long butterfly marketed as "option selling". With POP 15–27% and quoted R:R, the expectancy is roughly zero unless the 170-pt range claim holds. Test the claim directly: the distribution of 9:30→close moves on expiry days. Many numbers are garbled.

---

### Video 10: LEAPS Options Trading Strategies | Nifty Option Selling Strategies | IBBM Academy | ArFhxqA13T8
Useful: YES

**A. Key points**
1. Nifty "LEAPS" (quarterly expiry: Mar/Jun/Sep/Dec) option-selling setup, **always in the market** (stop-and-reverse).
2. Indicator: RSI with levels **52 and 32** on **1-hour candle close**. RSI period: number not given.
3. RSI closes < 32 → **sell a quarterly CE**. RSI closes > 52 → **sell a quarterly PE**. Hold the call until RSI closes above 52, then switch to the put. Hold the put until RSI closes below 32.
4. Check only at hourly closes: 10:15, 11:15, 12:15, 1:15, 2:15 (and the last candle).
5. Strike: round strikes in multiples of 500/1000, OTM, premium **₹300–400** (some flexibility for liquidity).
6. Expiry choice: signal on or before the **15th** of the month before the quarterly expiry month → that quarter (e.g. by 15 Feb → March; by 15 May → June). After the 15th → the next quarter's contract.
7. Hedge: buy a **monthly** option about **2%** away from the sold strike (18,500 CE sold → 19,000 CE monthly bought at ₹10.45; 17,500 PE sold → 17,000 PE bought).
8. Roll the monthly hedge **on or after the 18th** of each month.
9. Example (looks like Jan 2023): 5 Jan, time heard as "25" (likely 2:15 PM, transcript may be wrong), sold 18,500 CE at ₹322 (also heard "3232"). 9 Jan switch → sold 17,500 PE at ~₹200 (heard "20030", transcript may be wrong). 25 Jan 12:15 back to call.
10. Backtest sizing: 10 lots, lot 65 (previously 75). Margin per lot "around one" (unit not given, probably ~₹1 lakh). CLAIM: only 2 red quarters in the last 3 years.
11. Advises running 5–6 setups together to reduce drawdown (other setups are course promotion, excluded).

**B. Rules**
- **R10.1** Nifty hourly RSI 52/32 stop-and-reverse with quarterly option selling: RSI 1-h close < 32 → sell quarterly OTM CE; close > 52 → sell quarterly OTM PE; switch only on the opposite signal. / Type: options / Market: Nifty quarterly options / Timeframe: 1-hour signals, positional (weeks) / Entry: at the hourly close that crosses the level / Stop: opposite RSI signal (no price stop) / Exit: on reverse signal / Conditions: RSI period not given / Data needed: Nifty hourly OHLC, quarterly + monthly option prices / Testable: yes / Claim: only 2 losing quarters in 3 years / Clarity: high
- **R10.2** Strike and expiry for R10.1: strike a multiple of 500/1000, OTM, premium ₹300–400; use the nearer quarterly if the signal comes on or before the 15th of the month before its expiry month, else the next quarterly. / Type: options / Market: Nifty / Timeframe: positional / Entry: with R10.1 / Stop: N/A / Exit: N/A / Conditions: liquidity / Data needed: option chain / Testable: yes / Claim: best liquidity in quarterly contracts / Clarity: high
- **R10.3** Hedge the quarterly short with a monthly option ~2% away from the sold strike; roll the hedge on or after the 18th of the month. / Type: options / Market: Nifty / Timeframe: monthly / Entry: with R10.1 / Stop: N/A / Exit: roll on/after 18th / Conditions: N/A / Data needed: monthly options / Testable: yes / Claim: none / Clarity: high

**C. Forecasts to track:** none.

**D. Comment:** The asymmetric RSI levels (sell puts above 52, calls only below 32) build in a bullish bias, which suits Nifty history, and it is fully codable. Weaknesses: no price stop on the short quarterly option. A monthly hedge against a quarterly short has a vega and expiry mismatch. RSI whipsaws around 32/52 could cause frequent costly switches in illiquid quarterly strikes.

---

### Video 11: 3 Best Intraday Trading Strategy By #ghanshyamtech #artoftrading | Bank nifty | TRADiNG Tube | BhprSu22Ops
Useful: PARTLY (transcript badly garbled; only 2 of the 3 setups are partly visible)

**A. Key points**
1. Setup A (15-min): the first 15-min candle is the "mother". The next 5 candles (6 including the mother) must stay **inside** its range. Breakout of the high → long, of the low → short.
2. Skip if the market gaps very large: **400 points** (BankNifty context).
3. Setup B (5-min ORB): mark the first 5-min candle high/low. A breakout must come within the next ~5 candles (max **30 minutes**). The earlier, the better. Previous-day condition not used.
4. Nifty minimum first-candle/range size heard as "minimum 80 points" (example range 18,350–18,200 = 150 pts; transcript may be wrong).
5. CLAIM: strike rate > 90% (transcript may be wrong).
6. Option execution example: buy above ₹44; SL heard as "double two" (22?). Targets heard as "double seven" (77?), "one" (100?), "1.2" (120?) (all transcript may be wrong).

**B. Rules**
- **R11.1** Inside-mother-candle breakout: first 15-min candle plus the next 5 candles all inside its range; trade the breakout of the mother candle high/low. / Type: intraday / Market: BankNifty/Nifty / Timeframe: 15-min / Entry: break of mother candle high (long) or low (short) / Stop: number not given (likely opposite end) / Exit: number not given / Conditions: skip gap ≥ 400 pts / Data needed: 15-min index OHLC / Testable: yes / Claim: none clear / Clarity: medium
- **R11.2** 5-min ORB valid only if the break happens within the first 30 minutes; Nifty range minimum ~80 pts (transcript may be wrong). / Type: intraday / Market: Nifty, BankNifty (options bought) / Timeframe: 5-min / Entry: break of first 5-min high/low within 30 min / Stop: option SL ~22 on ₹44 entry (transcript may be wrong) / Exit: targets heard 77/100/120 (transcript may be wrong) / Conditions: no trade after 30 min; skip big gaps / Data needed: 5-min index + option data / Testable: partly / Claim: > 90% strike rate / Clarity: low

**C. Forecasts to track:** none.

**D. Comment:** The "6-candle inside first 15-min" compression filter is a specific, testable variant of the opening range. A 90%+ strike-rate claim for any breakout rule is not credible and should be tested. Most option numbers are unreliable.

---

### Video 12: Expiry Trading Strategy | The Real Way to Catch Big Moves on Expiry, Gamma Move कैसे पकड़ें? | Virendra Pandey | FBjXy2m0GGM
Useful: YES

**A. Key points**
1. Expiry-day option premium spikes come from volatility/gamma (low-VIX → high-VIX mean reversion), not from chart reversal patterns. Volatility mean-reverts: low premiums tend to rise, high premiums tend to fall.
2. **No trade before 12:00** (12–1 PM) on expiry day.
3. At ~12:00 pick one OTM CE and one OTM PE each priced around **₹30** (Sensex). For Nifty heard "₹10 ₹1" (probably ~₹10; transcript may be wrong). The number of strikes OTM varies (2 to 6 OTM).
4. Build the **combined premium chart (CE + PE)** (e.g. Fyers / InstaOptions tools).
5. Mark highs and lows of the combined premium after 12:00. **Buy both** when the combined premium breaks its post-12:00 high. SL below the marked low/structure.
6. Example: combined high ₹125, low ₹75 at 12:15. With a 50-pt SL, book profit at 225–300 (100–200 pts profit).
7. Examples: Sensex expiry 30 Apr — spot ~76,400 at 12:00, 76,700 CE ~₹40, rally 76,200 → 77,252 (~1,000 pts); called 76,900 CE at ~₹30 at 12:00. Nifty expiry 28 Apr — spot ~24,400, CE 24,500, PE 23,900 (~₹10). Sensex expiry "23" — 78,000 CE ~₹40, 77,400 PE ~₹30; entry ₹90 → loss ₹45. A previous expiry made ₹300–400.
8. Profit-booking "mathematics" was promised for the next video: number not given.

**B. Rules**
- **R12.1** Expiry-day combined-premium breakout: after 12:00 buy an OTM CE + OTM PE (~₹30 each on Sensex, ~₹10 on Nifty) when their combined premium breaks the high made after 12:00; SL below the combined-premium swing low. / Type: options / Market: Sensex and Nifty on their expiry days / Timeframe: expiry day 12:00–close, likely 5-min/15-min combined chart / Entry: combined premium > post-12:00 high / Stop: below post-12:00 low or a fixed ~50 pts on combined premium / Exit: book at +100–200 (method not given) / Conditions: expiry day only; no entry before 12:00 / Data needed: minute option data for expiry days, combined premium series / Testable: yes / Claim: catches the 800–1,000 pt expiry rallies; example loss ₹45 on ₹90 / Clarity: medium

**C. Forecasts to track:** none.

**D. Comment:** Trading a breakout of the combined strangle premium (not the spot) is an unusual, mechanical way to buy expiry gamma, and it is easy to backtest on minute data. Weakness: combined premium usually decays after 12:00, so most days give no signal or a false break. Exit logic is missing, and examples are cherry-picked.

---

### Video 13: Option Trading Full Course ऐसा किसी ने नहीं बताया होगा | Sagar Sinha | I3FRILfdE7o
Useful: NO — a beginner explanation of option terms (premium, strike, expiry, lot, buyer/seller, leverage example). The only factual number is: Nifty lot size is 65 from Jan 2026 (was 75), useful as a reference only.

---

### Video 14: Where I'm looking for India's next big stocks | SOIC | ICz5ejNhJFc
Useful: PARTLY (thematic investing; qualitative)

**A. Key points**
1. Past cycle: around 2011, quality companies (Page, Asian Paints, ITC) traded at ~14–16 PE; Mayur Uniquoters at 5–6 PE; PI Industries at 15–16. After COVID, consumer stocks went to 100–130 PE with slow growth. The cycle has changed.
2. Deglobalization: countries now act in self-interest, leading to a self-reliance manufacturing boom in India. Five themes: space, aerospace & defence, semiconductors, data centres, EV, plus EMS/electronics.
3. Framework: find **J-curve / S-curve industries** that are opening up (localization starting).
4. Semis: basic chips (heard "48 nm", transcript may be wrong; likely 28 nm+) to be made in India. Incentives heard: fab 40% of eligible capex, OSAT 35%, machines/materials 30%, design-linked 9% of net sales for 5 years, R&D up to 75% of project cost (transcript may be wrong). India has ~20% of global chip-design talent. CG Power ₹7,600 cr JV (CG 92% equity). Named: Aculyst/"Acutas" Chemicals (photoresist), Navin Fluorine (advanced-materials subsidiary), C2i Semiconductors, Saankhya Labs.
5. Data centres: India capacity ~1.6–2 GW → ~10 GW (**5x in 5 years**). Drivers: data localization, digitization, hyperscalers, AI. US AI-capex ancillary opportunity heard: power & electrical ~$16 bn, land & shell $11 bn, cooling $7 bn, servers $90 bn. Named: Airtel (Nxtra), TD Power (US power exports), KRN Heat Exchanger (claimed 4–5x growth), Valiant Communications; one company with a ~₹1,000 cr single order (name garbled).
6. EV: India penetration could reach **30%**, but over 10–15 years, not 3–4 (S-curve). Value chain: aluminium, copper and recycling, rare earths, battery chemicals (Himadri Speciality, Gujarat Fluorochemicals), graphite/HEG-linked cathode or anode entity with **₹1,500 cr EBITDA guidance in 4 years** (transcript may be wrong).
7. Space: downstream = ~70% of the global space economy. Propellants: Solar Industries, Premier Explosives. Materials and parts: MTAR/Dynamatic/PTC Industries/Azad Engineering (names partly garbled; "some are expensive"). Launch: L&T. Startups: Skyroot (Vikram-1, founded 2018), Pixxel (NASA contract), Agnikul (raised ~$76 mn; single-piece 3D-printed semi-cryogenic engine).
8. Aerospace: India supplies only ~1% of global aero parts, which can grow many times.
9. EMS: previously 99% of smartphones sold in India were assembled offshore with < 15% of value captured onshore. India is now the 2nd-largest mobile exporter. ECMS target: **$50 bn of components by FY31**, total electronics **$500 bn**. Display = 8–9% of phone BOM, camera = 7–8% (Dixon, Syrma). PCBs $5–7 bn, ~90% imported (Amber Enterprises building a PCB plant). Electronics localization could reach 50%.

**B. Rules**
- **R14.1** Thematic screen: favour listed suppliers in industries at the start of localization (semis, data centres, EMS components/PCBs, space, aerospace parts) where import share is ≥ ~90% or India's share is ≤ ~1–15%; avoid already-expensive names. / Type: investing / Market: Indian stocks / Timeframe: long-term (5–15 years) / Entry: valuation threshold not given / Stop: number not given / Exit: number not given / Conditions: localization or PLI/ISM incentive support / Data needed: import data, segment revenue, order books, valuation / Testable: partly / Claim: data centres 5x in 5 years; EV 30% penetration in 10–15 years / Clarity: low
- **R14.2** Prefer early S-curve/J-curve industries over mature consumer names trading at 100+ PE. / Type: investing / Market: Indian stocks / Timeframe: long-term / Entry: number not given / Stop: N/A / Exit: N/A / Conditions: PE cut-off not given / Data needed: sector PE history, growth / Testable: partly / Claim: consumer PE 100–130 post-COVID with low growth / Clarity: low

**C. Forecasts to track (from video date)**
- India data-centre capacity ~1.6–2 GW → ~10 GW within 5 years (check ~2031).
- EV penetration in India → up to 30% in 10–15 years (check ~2036–2041).
- ECMS: $50 bn of components and $500 bn electronics by FY31 (government target).
- Electronics localization content → up to 50% (time frame not given).
- Graphite/cathode company: ₹1,500 cr EBITDA in 4 years (check ~2030; company name unclear).
- KRN Heat Exchanger: 4–5x growth (time frame not given).

**D. Comment:** A useful theme map with concrete industry sizes, import shares and named listed companies. It is not a trading rule: there are no entry, valuation or exit criteria. Many company and incentive numbers are garbled. Several themes (defence, EMS, data centres) were already richly valued by 2025–26.

---

## 1. Top 10 most promising rules
1. **R2.1/R2.2 (V2) ORB + daily trend + discount/premium open** — fully mechanical, cheap to backtest on F&O stocks, with a clear logical filter on top of plain ORB.
2. **R5.1 (V5) BankNifty ₹100-premium +50% BTST** — exact entry, stop and time exit; claimed multi-year backtest is easy to verify on minute data (test monthly-only era separately).
3. **R4.1 + R4.2 + R4.3 (V4) earnings-inflection screen** — precise fundamental triggers (EBITDA +70% YoY, 13-quarter high, first trigger, RS ≥ 80); testable on quarterly data.
4. **R8.1/R8.2 (V8) failed weekly breakout swing** — multi-timeframe, objective levels, natural target; codable across F&O stocks and indices.
5. **R10.1 (V10) hourly RSI 52/32 stop-and-reverse quarterly selling** — asymmetric bullish-biased levels, simple, always-in-market; verify the "2 red quarters" claim.
6. **R12.1 (V12) expiry-day combined-premium breakout after 12:00** — novel volatility-breakout trigger for gamma moves; easy minute-level test.
7. **R6.1 (V6) channel-slope pullback + broken-wing ratio** — sensible "no trade from flat channel" filter with defined risk; needs the slope converted to a numeric value.
8. **R3.1/R3.2 (V3) monthly 1×4 put ratio with weekly margin-hedge rolls** — practical margin-efficiency method; test tail risk across past crashes.
9. **R11.1 (V11) 6-candle inside first-15-min breakout** — specific compression filter, simple to code on index data.
10. **R9.1 (V9) expiry-day ATM butterfly** — weak alone, but the testable claim "Nifty moves < 170 pts intraday 90% of expiry days" is worth checking and informs all expiry selling.

## 2. CSV

```csv
packet,video_id,title,rule,type,market,timeframe,entry,stop,exit,conditions,data_needed,testable,claim,clarity
Packet_2026-12-03_06,-79bvB---FQ,"Hit & Forget Options Trading Strategy","R1.1 4-leg weekly-monthly diagonal: buy 1 monthly ATM PE; sell 1 weekly PE ~200 pts ITM; buy 1 weekly ATM CE; sell 1 monthly CE 1 strike ITM",options,Nifty,"entry early in monthly series; hold to weekly expiry","all 4 legs together; start of month or chaotic market (number not given)","none; theoretical max loss ~22 pts","profit Rs3000-4000/lot (old lot) or square off all legs at weekly expiry close","monthly legs must be closed at weekly expiry; per-lot Rs figures use old lot size","weekly+monthly Nifty option minute data; IV",yes,"max loss Rs568-573 (~22 pts); reward >Rs4000/lot",medium
Packet_2026-12-03_06,-79bvB---FQ,"Hit & Forget Options Trading Strategy","R1.2 sell an extra far-OTM monthly CE (3:1) to cut R1.1 max loss by 50%+",options,Nifty,"same as R1.1","when R1.1 active; strike/qty not given","overall spread","with R1.1","number not given","option chain",partly,"max loss Rs568 -> ~Rs243",low
Packet_2026-12-03_06,-79bvB---FQ,"Hit & Forget Options Trading Strategy","R1.3 do not trust simulator payoff for mixed weekly/monthly structures; stress IV separately",other,"index options",planning,N/A,N/A,N/A,"cross-expiry positions","IV term structure",no,none,high
Packet_2026-12-03_06,-ecnlfaneCQ,"Opening Range Breakout Strategy In Hindi, ORB Strategy Complete Course","R2.1 long ORB: prior day H>H1 L>L1 C>C1; prev Low < Open < prev Close; buy break of 9:15-9:20 5-min high",intraday,"NSE F&O stocks","5-min + daily","tick break above first 5-min high on running candle","first 5-min candle low","3:20 PM; alt R1/R2 pivot or Fib 1.618","skip abnormally large first candle (number not given); no overnight","daily OHLC; 5-min intraday; pre-open price",yes,"plain ORB ~30% accuracy",high
Packet_2026-12-03_06,-ecnlfaneCQ,"Opening Range Breakout Strategy In Hindi, ORB Strategy Complete Course","R2.2 short ORB: prior day H<H1 L<L1 C<C1; prev Close < Open < prev High; short break of first 5-min low",intraday,"NSE F&O stocks","5-min + daily","tick break below first 5-min low","first 5-min candle high","3:20 PM; alt S1/S2 or Fib 1.618","skip abnormally large first candle (number not given)","daily OHLC; 5-min intraday; pre-open price",yes,"plain ORB ~30% accuracy",high
Packet_2026-12-03_06,-ecnlfaneCQ,"Opening Range Breakout Strategy In Hindi, ORB Strategy Complete Course","R2.3 restrict ORB universe to F&O or Nifty 50/100 stocks",intraday,NSE,"daily screener",N/A,N/A,N/A,liquidity,"F&O list",yes,"cleaner trends",high
Packet_2026-12-03_06,3Fle1TXY_gQ,"(title not given)","R3.1 monthly 1x4 put ratio: buy 1 PE ~150 pts OTM; sell 4 PEs lower (breakeven ~900 pts below spot; net credit); buy 3 weekly PEs further OTM as margin hedge",options,Nifty,"~3 weeks to monthly expiry","Monday 9:30 AM first week of monthly series","none fixed; adjust on downside threat","2% on margin acceptable; example held to ~5.5%","net credit; short strike not clearly given","Nifty monthly+weekly option chain; margin calculator",yes,"POP 92.85-95%; 5.5% on Rs2 lakh in ~3 weeks",medium
Packet_2026-12-03_06,3Fle1TXY_gQ,"(title not given)","R3.2 roll weekly hedge 1 day before its expiry: buy new hedge first then close old",options,Nifty,weekly,"day before hedge expiry near close",N/A,N/A,"hedge must give margin benefit","margin rules",partly,"avoids margin shortfall",high
Packet_2026-12-03_06,3Fle1TXY_gQ,"(title not given)","R3.3 on downside threat move hedge puts up and close long put",options,Nifty,positional,"trigger level not given",N/A,N/A,"number not given","option chain",partly,none,low
Packet_2026-12-03_06,4_SmdEdM6l0,"How to Find 100x Multibagger Stocks","R4.1 quarterly operating profit YoY >70% (or EPS YoY >140%) AND operating profit highest of last 13 quarters, same quarter",investing,"Indian stocks (small/mid)","quarterly results","after results when filters pass","number not given","number not given","both conditions same quarter","quarterly EBITDA/EPS 13+ quarters; price",yes,"Refex 25->600 in 2 yrs; 2025 screen portfolio +70% in <6 months",high
Packet_2026-12-03_06,4_SmdEdM6l0,"How to Find 100x Multibagger Stocks","R4.2 take only first quarter a stock triggers R4.1; skip if triggered previous quarter",investing,"Indian stocks",quarterly,"as R4.1",N/A,N/A,"no trigger in quarter t-1","quarterly history",yes,"reduces problem of plenty",high
Packet_2026-12-03_06,4_SmdEdM6l0,"How to Find 100x Multibagger Stocks","R4.3 reject candidates with RS rating <80 (MarketSmith India)",investing,"Indian stocks","at screening","RS >= 80",N/A,N/A,"MarketSmith RS rating","RS rating or 12-month RS percentile proxy",yes,none,high
Packet_2026-12-03_06,4_SmdEdM6l0,"How to Find 100x Multibagger Stocks","R4.4 5 positions x 20% when capital <Rs10 lakh; widen to 7/10/12 as capital grows",investing,"Indian stocks",portfolio,N/A,N/A,N/A,"higher capital thresholds not given",N/A,partly,"one 4x stock -> +60% portfolio (48-52% post-tax)",medium
Packet_2026-12-03_06,8rgJ9-4vfyo,"Rs10K BTST Bank Nifty Option Buying Strategy - Part 2","R5.1 at 9:20 pick BankNifty CE and PE with LTP closest to Rs100; buy-stop at +50%; SL 50% below entry; exit next day 9:25; no target",options,"BankNifty options (monthly)","intraday entry; overnight hold","buy-stop at 1.5x 9:20 LTP","0.5x entry price","next trading day 9:25 AM","no trade if not triggered; both sides allowed","BankNifty option minute data; 9:20 LTPs; next-day 9:25 prices",yes,"profitable every year since 2017; ~3800% total; last year 31%; ~Rs6000 per trade",high
Packet_2026-12-03_06,9Q-cNE-mi2E,"Directional option selling | Hedged Option Selling | nifty option selling p6","R6.1 after flat channel wait for channel slope >30 deg and pullback-to-mean trend candle close; open 1-2-1 broken-wing (buy 50 pts OTM; sell 2 at 250; buy 1 at 300)",options,Nifty,"likely 1-hour candles; weekly options","close of pullback trend candle","close beyond entry candle extreme (big candle) or beyond channel edge (small/conservative)","~85% of max profit or roll/trail","slope >30 deg; current expiry if >3 days left else next; channel indicator heard as Keltner-type with volatility 1","Nifty hourly OHLC; channel indicator; weekly option chain",partly,"R:R 1:3.5; SL losses 1.5-2%; big moves 14-15%",medium
Packet_2026-12-03_06,9Q-cNE-mi2E,"Directional option selling | Hedged Option Selling | nifty option selling p6","R6.2 on expiry day book position if return >3% of margin",options,Nifty,"expiry day after ~2 PM",N/A,N/A,"book if >3%","position from R6.1","P&L",yes,"3% good vs 1.5-2% typical loss",high
Packet_2026-12-03_06,Ae_yoM9a144,"Options me Swing Trading kaise karein? MTF Strategy Full Guide","R8.1 price trades above prev week high but daily close (Mon-Thu) back below; 15-min short on break of swing low before highest high",swing,"NSE F&O stocks; Nifty","weekly + daily + 15-min","15-min break of swing low before highest high (or next open)","above highest high","partial at 1:1; rest at prev week low","target >= 1R; signal Mon-Thu","weekly/daily/15-min OHLC",yes,none,high
Packet_2026-12-03_06,Ae_yoM9a144,"Options me Swing Trading kaise karein? MTF Strategy Full Guide","R8.2 mirror long: trade below prev week low then daily close back above; 15-min long on break of swing high before lowest low",swing,"NSE F&O stocks; Nifty","weekly + daily + 15-min","15-min break of swing high before lowest low","below lowest low","partial at 1:1; rest at prev week high","target >= 1R","weekly/daily/15-min OHLC",yes,none,high
Packet_2026-12-03_06,Ae_yoM9a144,"Options me Swing Trading kaise karein? MTF Strategy Full Guide","R8.3 trade only F&O stocks whose lot size fits risk budget (~40-50 of 150-200)",swing,"NSE F&O",N/A,N/A,N/A,N/A,"risk per trade not given","lot sizes; ATR",partly,none,medium
Packet_2026-12-03_06,ApmApFcu-SQ,"Secret Options Trading Strategy","R9.1 at 9:30 on day before expiry and expiry day: sell 2 ATM CE; buy 1 CE 1 strike ITM and 1 CE 1 strike OTM (long butterfly)",options,Nifty,"day before expiry + expiry day","9:30-10:00 AM","max loss = debit","number not given (expiry)","expiry week of the index","Nifty option chain at 9:30; expiry settlement",yes,"R:R 1:4; POP 27%; Nifty <170 pts intraday 90% of time",medium
Packet_2026-12-03_06,ApmApFcu-SQ,"Secret Options Trading Strategy","R9.2 Midcap Nifty version of R9.1 (optionally one strike wider)",options,"Nifty Midcap Select","day before expiry + expiry","9:30","debit",expiry,"same as R9.1","Midcap Select options; liquidity",yes,"R:R 1:11; POP 15%; wider: loss Rs285 profit Rs3465",medium
Packet_2026-12-03_06,ArFhxqA13T8,"LEAPS Options Trading Strategies | Nifty Option Selling Strategies","R10.1 Nifty hourly RSI close <32 sell quarterly OTM CE; close >52 sell quarterly OTM PE; switch only on opposite signal",options,"Nifty quarterly options","1-hour signals; positional","at hourly close crossing level","opposite RSI signal (no price stop)","on reverse signal","RSI period not given","Nifty hourly OHLC; quarterly + monthly option prices",yes,"only 2 losing quarters in 3 years",high
Packet_2026-12-03_06,ArFhxqA13T8,"LEAPS Options Trading Strategies | Nifty Option Selling Strategies","R10.2 strike multiple of 500/1000 OTM with premium Rs300-400; use nearer quarterly if signal on/before 15th of month before its expiry month else next quarterly",options,Nifty,positional,"with R10.1",N/A,N/A,liquidity,"option chain",yes,"best liquidity in quarterly contracts",high
Packet_2026-12-03_06,ArFhxqA13T8,"LEAPS Options Trading Strategies | Nifty Option Selling Strategies","R10.3 hedge quarterly short with monthly option ~2% away from sold strike; roll hedge on/after 18th of month",options,Nifty,monthly,"with R10.1",N/A,"roll on/after 18th",N/A,"monthly options",yes,none,high
Packet_2026-12-03_06,BhprSu22Ops,"3 Best Intraday Trading Strategy By ghanshyamtech | Bank nifty","R11.1 first 15-min candle plus next 5 candles inside its range; trade breakout of mother candle high/low",intraday,"BankNifty; Nifty",15-min,"break of mother candle high (long) or low (short)","number not given","number not given","skip gap >= 400 pts","15-min index OHLC",yes,none,medium
Packet_2026-12-03_06,BhprSu22Ops,"3 Best Intraday Trading Strategy By ghanshyamtech | Bank nifty","R11.2 5-min ORB valid only if break within first 30 min; Nifty min range ~80 pts (transcript may be wrong)",intraday,"Nifty; BankNifty options",5-min,"break of first 5-min high/low within 30 min","option SL ~22 on Rs44 entry (transcript may be wrong)","targets 77/100/120 (transcript may be wrong)","no trade after 30 min; skip big gaps","5-min index + option data",partly,">90% strike rate",low
Packet_2026-12-03_06,FBjXy2m0GGM,"Expiry Trading Strategy | The Real Way to Catch Big Moves on Expiry","R12.1 expiry day after 12:00: buy OTM CE + OTM PE (~Rs30 each Sensex; ~Rs10 Nifty) when combined premium breaks its post-12:00 high",options,"Sensex; Nifty (expiry days)","expiry day 12:00-close","combined premium > post-12:00 high","below post-12:00 low or ~50 pts on combined premium","book at +100-200 (method not given)","expiry day only; no entry before 12:00","minute option data; combined premium series",yes,"catches 800-1000 pt expiry rallies; example loss Rs45 on Rs90",medium
Packet_2026-12-03_06,ICz5ejNhJFc,"Where I'm looking for India's next big stocks","R14.1 favour listed suppliers in industries starting localization (semis, data centres, EMS/PCBs, space, aero parts) with high import share; avoid already-expensive names",investing,"Indian stocks","long-term 5-15 yrs","valuation threshold not given","number not given","number not given","localization or PLI/ISM support","import data; segment revenue; order books; valuation",partly,"data centres 5x in 5 yrs; EV 30% penetration in 10-15 yrs",low
Packet_2026-12-03_06,ICz5ejNhJFc,"Where I'm looking for India's next big stocks","R14.2 prefer early S-curve/J-curve industries over mature consumer names at 100+ PE",investing,"Indian stocks",long-term,"number not given",N/A,N/A,"PE cut-off not given","sector PE history; growth",partly,"consumer PE 100-130 post-COVID with low growth",low
```

ALL VIDEOS DONE: 14
