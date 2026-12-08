# Packet_2026-12-04_02 — Analysis (18 videos)

General notes for this packet:
- 15 of 18 videos are about iron condors or credit spreads, so the packet is mostly option-selling. Short-delta and DTE rules repeat across videos and can be backtested side by side (see Top 10).
- Indian market structure has changed since several of these were recorded: NSE stopped weekly BankNifty options in Nov 2024, Nifty weekly expiry moved to Tuesday from Sep 2025, and lot sizes changed (Nifty 75, BankNifty 35 as of late 2025). Thursday-expiry or BankNifty-weekly rules have to be re-mapped before testing.
- "(transcript may be wrong)" marks numbers that don't make sense as heard.

---

### Video 1: Low Risk Option Trading Strategy | Iron Condor Strategy in Stock Market | Theta Gainers | LgI3TLiTBtk
Useful: YES

A. Key points
1. Monthly Nifty iron condor, opened about 45 DTE (any day from 50 to 40 DTE is OK).
2. Short strikes at about 30 delta call and 30 delta put (31 is OK). Long wings at about 16–17 delta (17/18 is OK). The call wing can go further out if the call side is closer to price.
3. There are three exits, and whichever comes first applies: (a) time exit at 15 DTE, (b) take-profit at 50% of credit received, (c) stop-loss at 100% of credit (example: credit ≈ ₹15,000, TP = ₹7,500 profit, SL = ₹15,000 loss).
4. No adjustments.
5. Why exit at 15 DTE: from 45 to 15 DTE theta decays roughly linearly and gamma is small. Inside 15 DTE, gamma and delta dominate, so one move can wipe out several days of theta (example: 15 pts of theta vs a 60-pt adverse move ≈ "5 days back").
6. CLAIM: 80–85% of trades exit on the 15-DTE rule. The 50% TP and 100% SL are both hit rarely.
7. Realistic return expectation is 20–35% a year. The speaker says not to target 40–50% a year or 10% a month.
8. POP is not edge. 90% POP while winning ₹1 each time and losing big on the 10th trade is a bad trade.
9. Examples: max profit 12k vs max loss 20k, which is 11% on margin. Widening the call hedge gives 13k/19k. A July trade hit TP on 9 Jul at 3:15 PM for +₹7,345, 7% on margin. Another trade: an Aug-expiry trade (25 Aug expiry, opened mid-July) reached about ₹7,380 profit at the 10 Aug (15 DTE) exit. May example: 20k max profit / 24k max loss at 49 DTE.

B. Rules
- R1.1 — 45→15 DTE Iron Condor / options / Nifty (monthly) / positional / Entry: 40–50 DTE, sell ~30Δ CE+PE, buy ~16–17Δ CE+PE, 1 lot each / Stop: loss = 100% of credit / Exit: first of TP = 50% of credit, 15 DTE close, SL / Conditions: no adjustments; nudge wings so max-profit:max-loss is about 12:20 or better / Data: Nifty option chain with greeks (delta), EOD or 3:15 PM snapshots / Testable: yes / Claim: 80–85% of exits at 15 DTE; 20–35% a year / Clarity: high
- R1.2 — Entry timing check / options / Nifty / positional / Entry: check risk:reward before placing (max profit ≥ ~55–65% of max loss in examples) / Stop: — / Exit: — / Conditions: none / Data: payoff calc / Testable: partly / Claim: none / Clarity: medium

C. Forecasts: none.

D. Comment: This is basically the tastytrade 45/21 DTE framework with 15 DTE as the exit and 30Δ shorts, which is more aggressive than the usual 16Δ. Only 2–3 hand-picked months are shown. The claim that 80–85% of trades exit on time is easy to check in a backtest. 30Δ shorts on Nifty may get stopped often in trending months.

---

### Video 2: First Candle Trading Strategy for Nifty & Bank Nifty | High Accuracy | Kumar Singh | NxhzUWzXGKE
Useful: PARTLY

A. Key points
1. Chart: Nifty 1-min (1, 2, 3, 5 or 20-min also OK). Plot two Anchored VWAPs anchored on the first candle (9:15), one with source = open and one with source = close.
2. Wait for the 2nd candle to close relative to the close-VWAP line. Confirm with the 3rd candle, and wait for the 4th if the 3rd is ambiguous (closes between or on the lines).
3. Example (12 Feb 2025): the 2nd candle closed below the close-AVWAP, the 3rd was ambiguous, the 4th closed below, so buy a put on the 4th candle.
4. SL for a put is above the open-source AVWAP line. Mirror this for calls.
5. Trend holds while price stays on the same side of the close-AVWAP and flips when price crosses it.
6. CLAIM: when the open-AVWAP and close-AVWAP cross each other, a strong trend reversal follows.
7. Target is not fixed (number not given). Optional exit when the 21-period "colour DMA/EMA" flips colour.
8. Avoid trades when the AVWAP is flat (consolidation).
9. Plan is to catch the first 15–20 min of trend and stop.
10. After 2 PM, anchor a new AVWAP (source = high) at the day's swing high, or at the swing low (source = low), to judge the second-half direction.

B. Rules
- R2.1 — First-candle AVWAP direction / intraday / Nifty, BankNifty options (buy CE/PE) / 1-min / Entry: anchor AVWAP(open) and AVWAP(close) at the 9:15 candle; take the side where candles 2–4 close beyond both lines (2 consecutive closes same side) / Stop: other side of AVWAP(open) / Exit: number not given; 21 colour-MA flip, or ~15–20 min hold / Conditions: skip if AVWAP is flat / Data: 1-min OHLCV, option premiums / Testable: yes / Claim: "high accuracy" (number not given) / Clarity: medium
- R2.2 — Post-2PM swing AVWAP / intraday / Nifty / 1–5 min / Entry: after 14:00, anchor AVWAP at swing high (src high) or swing low (src low); trade the break / Stop: number not given / Exit: number not given / Conditions: — / Data: intraday OHLCV / Testable: partly / Claim: none / Clarity: low

C. Forecasts: none.

D. Comment: Two AVWAPs from the same 1-min anchor (open vs close source) are almost the same line, so the system is really "price vs day VWAP after the first few minutes." The "crossing = big reversal" claim is unlikely to hold for lines that close together. No target or numeric stats are given.

---

### Video 3: credit spread strategy part 2 || option hedging strategy || safest option strategy | Being Trader | QMv-RGbIW1M
Useful: PARTLY

A. Key points
1. Directional credit spread entered on a support/resistance break. Example: BankNifty on 13 Sep, support broke at 9:35, so sell a bear call spread.
2. Spread examples: max loss ≈ ₹1,000 / max profit ≈ ₹2,000. Moving the short closer (45300 CE) gives loss ₹594 / profit ≈ ₹900 (old BankNifty lot = 15).
3. Adjustment when the market goes against the spread: work out the points needed to cover max loss (max loss ÷ lot size, e.g. 594 / 15 ≈ 40 pts). Then sell a far OTM option on the other side collecting about that premium, and buy a further OTM option to cut margin. This turns the spread into an iron-condor-like position.
4. If price later comes back to about 50% of the move (example: ~45400), exit the adjustment leg so the original spread works again.
5. Nifty example (14 Sep expiry): bull put spread at ATM at 9:20. Market broke down around 10:05 and max loss was ₹720, so 720 / 50 ≈ 14 pts needed. Sell a far call at ~₹20 (later a cheaper ~₹10–32 is suggested) plus a further hedge. Max loss falls from ₹720 to ₹220.
6. Brokerage is ≈ ₹100–120 per 2-leg spread round trip, and adjustments cost the same again.
7. The speaker says time windows matter: "if it hasn't worked by ~10:00–10:05, the view failed."

B. Rules
- R3.1 — Breakout credit spread / intraday, options / BankNifty, Nifty weekly / 5–15 min / Entry: on S/R break, sell ATM/near-OTM spread in break direction (e.g. 9:20–9:35) / Stop: technical SL at prior level / Exit: number not given / Conditions: — / Data: intraday chart, option chain / Testable: partly / Claim: none / Clarity: medium
- R3.2 — Loss-offset adjustment / options / BankNifty, Nifty / intraday / Entry: when spread goes against you, sell opposite-side far OTM option with premium ≈ max_loss ÷ lot_size points, and buy a further OTM hedge / Stop: if price retraces ~50% back toward the original short, exit the adjustment leg / Exit: expiry or with spread / Conditions: account for ₹100–120 brokerage per spread / Data: option chain, intraday prices / Testable: yes / Claim: loss cut from ₹720 to ₹220 in example / Clarity: medium

C. Forecasts: none.

D. Comment: The "loss near zero" framing is misleading. The adjustment moves risk to the other side, and a whipsaw back can lose on both legs. The premium ≈ max loss ÷ lot size sizing formula is a concrete, testable rule. Lot sizes in the video are old.

---

### Video 4: Index Credit Spreads & Iron Condors option selling strategies Are Now Optimum For The Current Stock | Monthly Cash Thru Options | QOQtL9K4Pb8
Useful: PARTLY (US market, old webinar)

A. Key points
1. Non-directional index iron condors and credit spreads (RUT, SPX, NDX). Shorts are far OTM with 87–91% probability of expiring OTM and usually 30 days or less to expiry.
2. Their IC1 service holds to expiration. A second service opens at 30–90 DTE and closes at 40–70% of collected premium before expiry.
3. CLAIM: 15–30% a year historically. About 3 negative months out of 12, kept to around −3%, −5%, −7% by rolling and adjusting.
4. Trade example: RUT ≈ 830, opened at 55 DTE. Sell 890C / buy 900C (credit ≈ $0.60) and sell 760P / buy 750P (credit ≈ $0.90), total ≈ $1.50 = $150 per IC. Max risk ≈ $850 on 10-wide wings. Return on risk ≈ 15–17%, with 90% probability of max profit.
5. Speaker's own allocation: 25% directional, 35% non-directional, 30% Europe/Asia. Avoids chasing breakouts at 52-week or 180-day highs.
6. Technicals used: CCI ≥ 200 = very overbought; 13/15-day EMA and 100/200-day MAs; an up day on ~60% volume = low conviction.
7. Market at 17.2× forward earnings = expensive. A next leg higher of 3–5% is possible.

B. Rules
- R4.1 — 90% prob index IC / options / US indices (RUT/SPX) / positional / Entry: ≤30–55 DTE, short strikes at ~87–91% prob OTM (~9–13Δ), 10-pt wings / Stop: adjust/roll when tested (rules number not given) / Exit: hold to expiry (IC1) or close at 40–70% of credit (other service) / Conditions: — / Data: index option chain with delta/prob / Testable: yes / Claim: 15–30% a year; ~3 losing months/yr at −3 to −7% / Clarity: medium
- R4.2 — Breakout avoidance / swing / US stocks / daily / Entry: don't buy fresh 52-week/180-day-high breakouts; wait for a pullback-test then a high-volume bounce / Stop: number not given / Exit: number not given / Conditions: up day volume ≤ ~60% of average = low conviction / Data: daily OHLCV / Testable: partly / Claim: none / Clarity: medium
- R4.3 — CCI overbought / swing / US index / daily / Entry: CCI ≥ 200 → expect short-term pullback / Stop: — / Exit: — / Conditions: — / Data: daily OHLC / Testable: yes / Claim: none / Clarity: medium

C. Forecasts: "next leg higher 3–5%" for US indices. Date and time frame not given; webinar is old (RUT ≈ 830), so it can't be tracked.

D. Comment: The DTE claims contradict each other ("30 days or less" vs a 55 DTE example). A 90% POP with $150 credit against $850 risk needs about 85% wins just to break even, so the edge depends entirely on the adjustments, which aren't shown. The 15–30% yearly claim comes from a vendor.

---

### Video 5: (untitled) | (channel not given) | R3cUxhdYIV8
Useful: PARTLY

A. Key points
1. Source: NSE option chain website, totals of call OI and put OI for the selected expiry.
2. Rule: if total call OI > total put OI, the market is more likely to fall. If put OI > call OI, it's more likely to rise.
3. Examples: Nifty calls 15.69 lakh vs puts 12.63 lakh. Nifty calls 28 lakh vs puts 18 lakh, and price fell sharply about 15 min after a "fake breakout." BankNifty calls 71,000 vs puts 63,000, so bearish.
4. Trade window: enter between 9:15 and 9:30 AM, buy CE or PE in the OI-implied direction.
5. Target and SL: number not given. The speaker suggests 10 days of paper trading.

B. Rules
- R5.1 — Opening OI imbalance / intraday, options buying / Nifty, BankNifty / day / Entry: 9:15–9:30, total CE OI > total PE OI → buy PE; PE OI > CE OI → buy CE / Stop: number not given / Exit: number not given / Conditions: current expiry totals / Data: option-chain OI snapshot at ~9:15–9:30, intraday prices / Testable: yes / Claim: none (asks viewers to test) / Clarity: medium

C. Forecasts: none.

D. Comment: This is just PCR < 1 = bearish. OI at 9:15 is mostly yesterday's positions and says little about the next hour. A big gap in total OI may simply reflect where spot sits relative to round strikes. It's easy to test and likely weak, but worth a quick check as a filter.

---

### Video 6: How to Backtest Options in Python (Iron Condors, Credit Spreads — Full Code) | Backtest Everything | SoNuHVa7wL4
Useful: YES

A. Key points
1. Data: daily options EOD with greeks and IV. Sources named are DoltHub (heard "DLHub", transcript may be wrong) options database and ThetaData. CSV columns: date, expiry, strike, type, bid, ask, delta, gamma, theta, vega, IV, OI.
2. Select strikes by delta, not price. A 10Δ put has ~10% chance of finishing ITM.
3. IC: shorts at target delta, longs 1–2 strikes further out. Credit = short call + short put − long call − long put. Daily mark = same formula on that day's prices.
4. Parameters: target delta, target DTE, profit-target %, stop-loss %.
5. Break-even win rate: avg win $50 vs avg loss $200 needs an 80% win rate.
6. Put credit spread = put side only, same logic. A butterfly uses 3 legs, same framework.
7. CLAIM (best of 20 configs tested): SPY IC at 10Δ, 30 DTE, 50% profit target, no stop-loss, over 5 years gave a 77% win rate and +$18,186 total.
8. CLAIM: 16Δ instead of 10Δ makes profit about $17,000 lower. Adding a stop-loss cuts profit by about 60%.

B. Rules
- R6.1 — 10Δ 30DTE IC, no SL / options / US (SPY) / positional / Entry: 30 DTE, sell 10Δ put and call, buy 1–2 strikes further / Stop: none / Exit: 50% of credit, else expiry / Conditions: — / Data: SPY daily options with delta / Testable: yes / Claim: 77% win, +$18,186 over 5 yrs; SL reduces profit 60%; 16Δ ≈ −$17k / Clarity: high
- R6.2 — Breakeven win-rate check / other / any / — / Entry: required win% = avg_loss ÷ (avg_win + avg_loss) / Stop: — / Exit: — / Conditions: — / Data: trade log / Testable: yes / Claim: $50/$200 → 80% / Clarity: high

C. Forecasts: none.

D. Comment: This is the most backtest-ready video and good as code scaffolding. Picking the best of 20 configs is in-sample curve fitting, so you need a walk-forward or out-of-sample check. Fills at mid vs bid/ask aren't stated and would change results a lot at 10Δ.

---

### Video 7: Calendar Spreads vs Iron Condors - Which One Wins? | Sasha the Options Coach | Tb-raMRs6rg
Useful: PARTLY

A. Key points
1. ATM or near-ATM calendars get the fastest theta decay.
2. ICs can be skewed for a directional lean (example: 3 put contracts vs 1 call contract). This works, but less well than calendars because all legs share one expiry.
3. Rolling calendar example: long a 60-DTE option, short a 7-DTE option, and re-sell the short leg repeatedly like a covered call.
4. Speaker calls calendars the winner for directional bias. No stats.

B. Rules
- R7.1 — Rolling calendar / options / any index / positional / Entry: buy ~60 DTE ATM, sell ~7 DTE same strike / Stop: number not given / Exit: re-sell short leg each week; exit level number not given / Conditions: — / Data: option chain 2 expiries / Testable: partly / Claim: none / Clarity: medium
- R7.2 — Skewed IC / options / any / positional / Entry: unequal contracts, e.g. 3 puts : 1 call for a bullish tilt / Stop: number not given / Exit: number not given / Conditions: — / Data: option chain / Testable: partly / Claim: none / Clarity: low

C. Forecasts: none.

D. Comment: This is mostly opinion. The only concrete items are the 60/7 DTE calendar and the 3:1 skew. Calendars are long vega, which the video doesn't flag, so an IV crush hurts them.

---

### Video 8: Every Middle Class Person Should Watch This #Rakeshjhunjhunwala | Wise Owl Wealth (WoW) | UXrGaeVP1Ws
Useful: NO — speech excerpt on social welfare and charity (25% of income), no trading or investing rules.

---

### Video 9: Smart Adjustments for Nifty Weekly Iron Condors | Advanced Options Strategy | Profit Breakout | VcPQafgXnuA
Useful: YES

A. Key points
1. Nifty weekly IC opened on the previous expiry day (then Thursday) late in the session. Heard as "सवा5 बजे" (5:15 PM), which is after market close, so probably 3:15 PM (transcript may be wrong).
2. Sell about 20Δ call and put (21/22 used). Buy about 8–9Δ wings ("a bit more than half" the short delta).
3. Profit targets: weekly 1%+ on margin is good. Exit early when ~1–1.25% comes quickly. Monthly target 3.5–4% (4 × ~1.25% ≈ 5%).
4. Adjustment A (ratio rule): when the short call and short put premiums reach a 1:4 ratio, close the cheaper short (the "1") and re-sell closer at the strike priced at about half of the expensive leg (example: other leg ₹62, so sell the ~₹31 strike, 30.60). Repeat until it becomes an iron fly (both shorts on the same strike).
5. Adjustment B (after the iron fly): if more range is needed, sell 1 extra lot one strike further. Exit that extra lot on the first pullback. Margin rises to ≈ ₹3 lakh (normal ≈ ₹2.5 lakh).
6. Hard exit: if Nifty spot hits a preset level, about 200–250 pts from current (examples: exit at 23,200; "as soon as it reaches 250").
7. Penultimate day (day before expiry, evening) and in profit: close the far long wings and buy nearer call and put to lock profit.
8. Results shown (Feb–Mar 2025, one week skipped): 1.22% day 1; 1% despite a big move; 2.8% (₹8,340) at expiry; 4.56%; 1.16% / 1.4% / 1.76%; 3.25% after margin release; 4.96%; 4.72%. Includes a week with two gap-downs (one of 174 pts).

B. Rules
- R9.1 — 20Δ/8Δ weekly IC / options / Nifty weekly / positional (1 week) / Entry: previous expiry day near close (~3:15 PM, transcript may be wrong), sell ~20Δ CE+PE, buy ~8–9Δ CE+PE / Stop: spot reaches preset level ~200–250 pts away / Exit: ≥1–1.25% on margin early, or expiry / Conditions: — / Data: Nifty weekly chain with delta, intraday spot / Testable: yes / Claim: weekly ~1%+, monthly 3.5–4% / Clarity: high
- R9.2 — 1:4 premium-ratio roll / options / Nifty weekly / intraday checks / Entry: when cheap short : rich short premium ≤ 1:4, close the cheap short, re-sell strike priced at ~½ of the rich leg / Stop: stop rolling at iron fly / Exit: — / Conditions: repeat until shorts on same strike / Data: intraday option prices (30-min steps used) / Testable: yes / Claim: lets IC survive big moves (1% kept in example) / Clarity: high
- R9.3 — Iron-fly extra lot / options / Nifty weekly / intraday / Entry: after iron fly forms and more range needed, sell +1 lot one strike further / Stop: — / Exit: exit extra lot on first pullback / Conditions: margin ~₹3 lakh / Data: intraday prices / Testable: partly / Claim: none / Clarity: medium
- R9.4 — Pre-expiry profit lock / options / Nifty weekly / day before expiry / Entry: on the evening before expiry, if in profit, close far wings and buy nearer CE+PE / Stop: — / Exit: expiry / Conditions: position in profit / Data: option prices / Testable: yes / Claim: no loss on either side after lock (example) / Clarity: medium

C. Forecasts: none.

D. Comment: The 1:4 roll is a clean, mechanical rule and testable on 30-min data. The sample covers about 4 weeks in a range market. Percent returns swing with margin, so judge by ₹ P&L. Expiry is now Tuesday, so re-map "Thursday/Wednesday."

---

### Video 10: Option Trading Strategy for Beginners - Iron Condor & It's Adjustment | Apna Trader | VprI-nhPx1w
Useful: YES

A. Key points
1. A near-ATM weekly IC has bad risk:reward (example max profit 708 vs max loss 791), and some versions even reach 1:9.
2. Fix: use the monthly expiry, entered at the start of the month (example: 9 July for the 31 July expiry).
3. BankNifty ≈ 52,537 (ATM 52,500). Sell calls and puts 500 pts out each side (1,000-pt profit zone), with wings 300 pts further. Example: sell 53000C / buy 53300C, sell 52000P / buy 51700P.
4. Balance the two sides: move strikes until short premiums are about equal (53000C → 53100C, wings moved 2 strikes) so both sides have equal max profit and loss.
5. Max profit ≈ ₹3,375/lot. Margin ≈ ₹55,300/lot; heard "55 lakh" for 10 lots, but it's actually ₹5.53 lakh (transcript may be wrong).
6. Adjustment: when price reaches one short strike (the edge), exit the untested profitable side and pull it near price, which turns the IC into an iron fly.
7. Use limit orders (a mistake was made with a market order).

B. Rules
- R10.1 — Monthly ±500 IC / options / BankNifty monthly / positional (~3 weeks) / Entry: start of month, shorts ±500 pts from ATM, wings +300 pts further, balance short premiums ≈ equal / Stop: number not given / Exit: expiry or adjust / Conditions: — / Data: BankNifty monthly chain / Testable: yes / Claim: max profit ~₹3,375/lot, margin ~₹55k/lot / Clarity: high
- R10.2 — Edge-touch to iron fly / options / BankNifty / positional / Entry: when spot touches a short strike, close untested side and re-sell it at/near ATM (iron fly) / Stop: number not given / Exit: number not given / Conditions: — / Data: daily/intraday spot and chain / Testable: yes / Claim: none / Clarity: medium

C. Forecasts: none.

D. Comment: The fixed-point (±500) strike rule is easy to backtest but ignores IV. Use a % or ATR-based distance to compare across periods. The "1,000 range covered" logic ignores time to expiry (about 3 weeks).

---

### Video 11: Iron Condors: Options Strategy Management | tastylive | VunSjw7JpuM
Useful: YES

A. Key points
1. Short put spread below price plus short call spread above, equal widths.
2. Entry: collect about 1/3 of the strike width (example: 5-wide spread needs ≈ 1.67 credit).
3. Take profit at 50% of max profit, "and don't look back."
4. At 21 DTE: roll out for a credit if possible.
5. Tested side: roll the untested spread toward price (up if stock rallies, down if it falls). This narrows the profit zone and makes the trade harder to win.
6. Very wide wings make an IC behave like a short strangle.
7. Entry DTE / delta: number not given in this video.

B. Rules
- R11.1 — tasty IC management / options / US equities, indices / positional / Entry: equal-width IC, credit ≥ 1/3 of width / Stop: none explicit (defined risk) / Exit: 50% of max profit; at 21 DTE roll for credit if possible / Conditions: — / Data: chain with bid/ask / Testable: yes / Claim: none numeric / Clarity: high
- R11.2 — Roll untested side / options / any / positional / Entry: on big move, roll untested spread toward price for extra credit / Stop: — / Exit: same as R11.1 / Conditions: — / Data: chain / Testable: yes / Claim: none / Clarity: medium

C. Forecasts: none.

D. Comment: The 1/3-of-width credit filter is the useful bit, since it's a strict entry filter. In Nifty terms, a 200-pt wide IC would need about 67 pts of credit per side.

---

### Video 12: Weekly options strategy | iron condor asymmetrical | hedged Option Selling | Jeep strategy nifty p1 | Neu Markets | XN8s1SqzxI4
Useful: YES (structure partly unclear)

A. Key points
1. Asymmetric weekly Nifty structure for range-bound or mildly bullish markets. CLAIM: deployable about 70% of the time, since markets are range-bound or mildly bullish most of the time and down moves are fast.
2. Regime filter: deploy if market structure is bullish or RSI > 50 on daily or 2H. Don't deploy if 2H Nifty RSI > 70 (strong bullish). Their separate "directional iron fly" is not built when RSI > 60.
3. Timing: Friday at about 10:15 AM for the coming expiry. If Friday is a holiday, Thursday at about 3:00 PM. Use Monday only in a high-premium environment.
4. Put side, as heard: buy 1 lot of put at ~3Δ, sell 1 lot of put 150 pts away, then sell 4 lots 100 pts further from that. Direction of the "away" steps is unclear (transcript may be wrong). It works like a put ratio/broken-wing structure.
5. Black-swan hedge: buy 5–6 lots of far put at ~₹10 premium, or ~₹5 if you watch the market. Cost ≈ 0.3–0.4 of return (1.8% → 1.4%). With ₹10 hedges they cost about 4% of the result, and ~2% with ₹5.
6. Optional extra hedge around the 315 strike area to flatten the T-line (transcript may be wrong).
7. Call side: sell 2 lots at about 15Δ (heard "155 delta", transcript may be wrong) and buy 200 pts further out.
8. Exits: when price reaches the sold put strike area, exit (simple version). Also exit if 2H RSI drops below 50.
9. Profit: 1–2% a week normally, 2–3% in high-premium weeks, up to 2.5% if held to expiry (but margin and gamma rise). Trail example: at 1.7%, exit if it falls below 1.2%; held and reached ~2% (1.6% net of hedges).

B. Rules
- R12.1 — Jeep asymmetric weekly / options / Nifty weekly / positional (1 week) / Entry: Friday ~10:15 (or Thu ~15:00 if Fri holiday); put side: buy ~3Δ 1 lot, sell 1 lot +150 pts, sell 4 lots +100 further; call side: sell 2 lots ~15Δ, buy +200 pts; buy 5–6 lots far PE at ~₹10 (or ₹5) / Stop: spot reaches sold-put area OR 2H RSI < 50 / Exit: 1–2% on margin, or trail (lock ≥1.2% after 1.7%), max ~2.5% at expiry / Conditions: RSI(2H or daily) > 50 and 2H RSI ≤ 70 / Data: Nifty weekly chain with delta, 2H/daily RSI, intraday prices / Testable: partly (leg directions unclear) / Claim: deployable ~70% of time; 1–2% weekly / Clarity: medium
- R12.2 — RSI regime gate for option selling / options / Nifty / 2H / Entry: allow bullish-skewed selling only if 50 < RSI(2H) ≤ 70 / Stop: RSI(2H) < 50 → exit / Exit: — / Conditions: — / Data: 2H Nifty OHLC / Testable: yes / Claim: none / Clarity: high
- R12.3 — Profit trail for credit structures / options / Nifty / intraday / Entry: — / Stop: once profit ≥1.7% on margin, exit if it falls below 1.2% / Exit: trail / Conditions: — / Data: intraday MTM / Testable: yes / Claim: none / Clarity: high

C. Forecasts: none.

D. Comment: The RSI regime gate and the cheap far-put black-swan hedge are both good, testable ideas. The put-side leg geometry needs the actual video to pin down. A 4-lot short vs 1-lot long is heavy downside exposure without the hedge.

---

### Video 13: Iron Condor Strategy Explained! | What Is Iron Condor Strategy In Options Trading? | 5paisa | YnESQ9tWUuI
Useful: PARTLY (basic education)

A. Key points
1. Non-directional IC for a range view. Example: Nifty 22,000 with a range view of 21,800–22,200. Sell 22200C / buy 22300C, sell 21800P / buy 21700P (100-pt wings).
2. Max profit if expiry is between 21,800 and 22,200.
3. Breakevens: upper = 22,200 + net premium, lower = 21,800 − net premium. Transcript says "2,200" and "net premium paid," but it should be 22,200 and net premium received (transcript may be wrong).
4. Margin can be somewhat high (number not given).

B. Rules
- R13.1 — Basic ±200 IC / options / Nifty / positional / Entry: shorts ±200 pts, wings +100 pts / Stop: number not given / Exit: expiry / Conditions: range view / Data: chain / Testable: yes / Claim: none / Clarity: high

C. Forecasts: none.

D. Comment: This is textbook only, with no edge. It's useful just as a baseline config (fixed ±200 / 100-wide) to compare against delta-based ICs.

---

### Video 14: (untitled) | (channel not given) | ZK38ElI5Kms
Useful: YES

A. Key points
1. Structure: monthly bear put spread plus an extra far OTM naked put sold, with a cheap weekly put bought as a tail hedge. Example (Nifty ≈ 26,188, monthly expiry 27 Jan): buy 26000P, sell 25800P, sell 25300P (sold at ~₹26).
2. Tail hedge: buy a put in the nearest weekly expiry (6 Jan) just above the lower breakeven 25,170 (heard "2517"). Choose 25200P at ₹2.9 over 25150P at ₹2.8, which also reduces margin.
3. Bear put spread alone, as heard: profit potential ~23%, loss if market rises ₹283 (~6% of capital, unclear) and RR 1:3.6. There's no net credit, hence the extra put sold. Low VIX meant it couldn't cover the full 250 debit.
4. Sizing: ~₹5 lakh capital, 3 lots, so profits can be booked 1 lot at a time.
5. P&L path: 1.2% (₹5,811) in 8–9 days; 2% (₹11,895); 2.3% then booked 1 lot, then another; ₹18,104 at 27 Jan close (kept "for academics").
6. Benchmark: FD 6.5–7%. Speaker says 1.2%/month ≈ 12%+ a year plus 5–6% from liquid funds on idle cash.
7. CLAIM (framing): such strategies are profitable ~90% of the time and the 10% losers are small.

B. Rules
- R14.1 — Bear put spread + extra put + weekly tail hedge / options / Nifty monthly + weekly / positional (~1 month) / Entry: buy ~ATM-200 PE, sell 200 lower, sell an extra far PE (~900 pts OTM) to fund the debit; buy nearest-weekly PE just above lower breakeven (~₹3) / Stop: number not given (adjust at lower breakeven) / Exit: book 1 lot at a time as profit builds (2%+); expiry / Conditions: low VIX limits credit / Data: Nifty monthly and weekly chains / Testable: partly / Claim: ~90% win; 1.2%/month target / Clarity: medium

C. Forecasts: none.

D. Comment: The weekly hedge expires weeks before the monthly short put, so after it expires the position has naked downside risk. That's the key weakness. It's an interesting low-cost hedge idea that needs a roll rule to be complete.

---

### Video 15: EXCLUSIVE | IRON CONDOR | NO ADJUSTMENT REQUIRED | ADJUSTMENT FREE OPTION SELLING | Option Sailor | ZW2flJn5Zg4
Useful: YES

A. Key points
1. Entry quality rule: the credit of each spread should ≈ short-strike delta × spread width.
2. Put side example: sell 25300P (Δ 0.41) / buy 25100P, width 200, so target 0.41 × 200 = 82. Actual 284 − 220 = 64, which is 18 short, so reject or rework.
3. Call side example: sell 25800C (Δ 0.38) / buy 26000C, width 200, so target 76. Actual ≈ 76, OK.
4. Tolerance: a 5–7 pt shortfall is acceptable. An 18-pt shortfall per lot is not.
5. Example strikes are about 300 pts from spot. Title says "no adjustment," but no management rules are in the transcript (number not given).

B. Rules
- R15.1 — Delta×width credit filter / options / Nifty / positional / Entry: take spread only if credit ≥ short Δ × width − 7 pts / Stop: number not given / Exit: number not given / Conditions: apply per side / Data: chain with delta and bid/ask / Testable: yes / Claim: none numeric / Clarity: high

C. Forecasts: none.

D. Comment: Delta × width is roughly the fair (zero-edge) price of a vertical, so meeting it means you're not overpaying rather than that you have an edge. That's still a useful filter against bad fills. 0.41Δ shorts are near-ATM, closer to a broken iron fly than a typical IC.

---

### Video 16: Nifty Iron Condor Strategy for Passive Income | Hedged Option Selling | Dhan ⚡ | aaIWncLNImw
Useful: YES

A. Key points
1. Always trade the next monthly expiry, and exit before that expiry's last week.
2. Sell 25–35Δ (30/34 used) and buy 15–17Δ. Example (27 Oct expiry): sell 24100C / buy 24500C, sell 23200P / buy 22800P (400-pt wings).
3. Exits, whichever first: (a) time, about 9–10 days before expiry (17–18 Oct for 27 Oct); (b) take profit at 60–70% of credit, and don't wait beyond 70%; (c) stop when loss = credit (example: ₹11,000 potential profit means exit at ₹11,000 loss).
4. Alternative per-leg SL: about 2.2–2.3× the short premium. Heard "₹310–320" and "~₹250 on the 155 option, ~₹350 on the 200 option," which are inconsistent (transcript may be wrong).
5. Margin < ₹1 lakh for the IC (example ₹64,000). Example: a 3% Nifty move with the put side removed would have made ~₹19,000. Target ≈ 7% on margin.
6. Optional: with a triple-MA trend setup, on a clear bearish signal remove the put side (keep the call spread).

B. Rules
- R16.1 — Next-month 30Δ/15Δ IC / options / Nifty monthly / positional (~3–5 weeks) / Entry: next monthly expiry, sell 25–35Δ CE+PE, buy 15–17Δ CE+PE / Stop: total loss = credit (1×), or per-leg 2.2–2.3× premium / Exit: 60–70% of credit, or ~9–10 days before expiry / Conditions: — / Data: Nifty monthly chain with delta / Testable: yes / Claim: ~7% on margin per cycle / Clarity: high
- R16.2 — Trend-filter leg removal / options / Nifty / daily / Entry: on clear triple-MA bear signal, close the put spread and keep the call spread (mirror for bull) / Stop: — / Exit: same as R16.1 / Conditions: MA lengths number not given / Data: daily OHLC / Testable: partly / Claim: +₹19k vs ₹64k margin in example / Clarity: medium

C. Forecasts: none.

D. Comment: Very close to Video 1 (30Δ/15Δ shorts and longs, time exit, credit-based SL and TP), so the two can be tested together as one family with different exit parameters (15 DTE / 50% / 100% vs ~10 DTE / 60–70% / 100%).

---

### Video 17: Daily Income from Trading Iron Condor | Neutral Option Trading Strategy | Pushkar Raj Thakur | bh-QJayhADM
Useful: PARTLY

A. Key points
1. Hedging a strangle into an IC cuts margin by about 60%+. Margin per lot: Nifty IC ≈ ₹25,000, BankNifty IC ≈ ₹35–40k. Margin rises when IV rises.
2. Don't use the default IC builder. Sell ~25Δ (20Δ used on the put) and buy ~17Δ. Example (BankNifty weekly, old): sell 50300C / 47800P, buy 51200C / 46900P. Another version sells 48100P.
3. Premium logic: on Monday weekly shorts sit ~700–1,000 pts away, but on expiry day only 200–300 pts. The speaker uses ~500 pts OTM as an average. Hedges cost ~40% of the sold premium (heard "near half, actually 40%").
4. Intraday version: 4 lots BankNifty (60 qty at old lot 15), capital ~₹1–1.25 lakh. SL ≈ 1–1.5% of capital (example ₹1,250 = 1%), plus a trailing profit.
5. Theta ≈ ₹1,000/day on the example position (heard, unclear).
6. Backtest shown (2 years, no trail): profit ₹40,000, max drawdown ₹32,000, win streak 9, loss streak 11. CLAIM: adding the trail lowers the loss streak and drawdown and raises win-days % (after-numbers not given).

B. Rules
- R17.1 — Intraday IC with %SL / intraday, options / BankNifty (weekly, now discontinued) / day / Entry: morning, sell ~500 pts OTM CE+PE (or ~25Δ), buy ~17Δ / Stop: 1–1.5% of capital / Exit: trailing profit (parameters number not given), else EOD / Conditions: — / Data: intraday option prices / Testable: yes / Claim: 2-yr backtest ₹40k profit vs ₹32k DD without trail / Clarity: medium
- R17.2 — 25Δ/17Δ positional IC / options / Nifty, BankNifty / positional / Entry: sell ~25Δ, buy ~17Δ / Stop: number not given / Exit: number not given / Conditions: — / Data: chain / Testable: partly / Claim: none / Clarity: medium

C. Forecasts: none.

D. Comment: The speaker's own backtest is honest and poor (DD ≈ 80% of total profit). That's a useful data point against intraday ICs without a trail. BankNifty weeklies are gone, so retest on Nifty or Sensex weeklies.

---

### Video 18: Iron Condor v/s Credit Spread कौनसी Strategy Better है? | Option Selling Webinar Part 3 | Raj Sir | AOC Calculator | Advance Option Chain | cHw-vC1FFok
Useful: PARTLY

A. Key points
1. IC example: margin ≈ ₹75–80k, max reward ₹3,000, max loss ₹10,000. An OTM strangle gives max profit ₹34,000 (likely 3,400, transcript may be wrong) on ≈ ₹1.5 lakh margin, and the IC "gets the same on half the margin with defined risk."
2. Bull put spread example: buy 23700P, sell 23850P at ₹30, so breakeven = 23,850 − 29 (net credit 29). POP 71%, margin ≈ ₹60,000.
3. Wider wings mean higher margin, higher max loss and higher max profit, but lower POP.
4. Choice rule: if you have a direction, use a 2-leg credit spread (less margin, similar profit, or about ₹1,500 less than an IC). With no direction, use an IC.
5. Execution: place orders after ~9:20 (4–5 min after open), and buy hedges first.
6. Uses the vendor's option-chain "expiry support/resistance" lines. Example: premium at the support line ₹60 vs the resistance side ₹5–10, and the IC vs spread decision is left as a question (unresolved).

B. Rules
- R18.1 — Direction-based structure choice / options / Nifty weekly / positional (≤1 week) / Entry: after 9:20; directional view → credit spread on that side; neutral → IC / Stop: number not given / Exit: number not given / Conditions: buy hedge legs first / Data: chain, view signal / Testable: partly / Claim: credit spread POP 71% in example / Clarity: medium

C. Forecasts: none.

D. Comment: This is mostly structure comparison. Margin figures are broker- and date-specific, and "direction known" isn't defined. The S/R-line premium-imbalance idea is interesting but incomplete here.

---

## 1. Top 10 most promising rules

1. **R1.1 (45→15 DTE Nifty IC, 30Δ/16Δ, TP 50%, SL 100% of credit).** Fully mechanical, with a falsifiable claim (80–85% time-exits).
2. **R16.1 (next-month IC, 25–35Δ/15–17Δ, TP 60–70%, SL 1× credit, exit ~10 days before).** Same family as R1.1, so the exit parameters can be compared directly.
3. **R9.2 (1:4 premium-ratio roll to ½-price strike).** A clear numeric adjustment trigger that's rare in YouTube content and testable on 30-min data.
4. **R6.1 (10Δ 30DTE IC, 50% TP, no SL).** Comes with a claimed 5-yr result (77% win) to replicate, and checks the "SL hurts" claim for Nifty.
5. **R12.2 (2H RSI 50–70 regime gate for bullish-skewed selling, exit < 50).** A simple filter that can be bolted onto any IC rule.
6. **R15.1 (credit ≥ Δ × width − 7 pts).** A cheap entry-quality filter that removes overpriced, underpaid spreads.
7. **R11.1 (credit ≥ 1/3 width, 50% TP, 21 DTE roll).** A well-known baseline. Use it as the control group for Indian variants.
8. **R9.1 (20Δ/8Δ weekly IC, exit at 1–1.25% early, spot-level hard stop).** The weekly counterpart to the monthly rules. Re-map to Tuesday expiry.
9. **R3.2 (opposite-side sale sized at max_loss ÷ lot size points).** A concrete adjustment sizing formula, and whether it reduces losses or just shifts them is testable.
10. **R5.1 (9:15–9:30 total OI imbalance → direction).** Probably weak, but very cheap to test and useful as a negative control or as a filter.

## 2. CSV

```csv
packet,video_id,title,rule,type,market,timeframe,entry,stop,exit,conditions,data_needed,testable,claim,clarity
Packet_2026-12-04_02,LgI3TLiTBtk,"Low Risk Option Trading Strategy | Iron Condor Strategy in Stock Market","R1.1 45-15 DTE iron condor 30d short 16-17d long",options,Nifty monthly options,positional,"40-50 DTE; sell ~30 delta CE and PE; buy ~16-17 delta CE and PE",loss = 100% of credit,"first of: profit 50% of credit, 15 DTE time exit, SL","no adjustments; widen call wing if call side closer; max profit:max loss ~12:20 or better","Nifty option chain with delta, EOD or 3:15PM",yes,"80-85% of exits on 15 DTE; 20-35% per year",high
Packet_2026-12-04_02,LgI3TLiTBtk,"Low Risk Option Trading Strategy | Iron Condor Strategy in Stock Market","R1.2 pre-entry risk:reward check",options,Nifty,positional,"max profit >= ~55-65% of max loss before entry",number not given,number not given,none,payoff calculator,partly,none,medium
Packet_2026-12-04_02,NxhzUWzXGKE,"First Candle Trading Strategy for Nifty & Bank Nifty | High Accuracy","R2.1 first-candle anchored VWAP (open and close source)",intraday,"Nifty, BankNifty options buying",1-min,"anchor AVWAP(open) and AVWAP(close) at 9:15 candle; enter when candles 2-4 close on same side beyond lines (e.g. 4th candle)",beyond AVWAP(open) line,"number not given; 21 colour MA flip; ~15-20 min",skip when AVWAP flat (consolidation),"1-min OHLCV, option premiums",yes,high accuracy (number not given),medium
Packet_2026-12-04_02,NxhzUWzXGKE,"First Candle Trading Strategy for Nifty & Bank Nifty | High Accuracy","R2.2 post-2PM swing anchored VWAP",intraday,Nifty,1-5 min,"after 14:00 anchor AVWAP at swing high (src high) or swing low (src low); trade the break",number not given,number not given,none,intraday OHLCV,partly,none,low
Packet_2026-12-04_02,QMv-RGbIW1M,"credit spread strategy part 2 || option hedging strategy || safest option strategy","R3.1 breakout credit spread",options,"BankNifty, Nifty weekly",5-15 min,"on support/resistance break (e.g. 9:20-9:35) sell ATM/near-OTM credit spread in break direction",technical level,number not given,"view fails if not working by ~10:00-10:05","intraday chart, option chain",partly,none,medium
Packet_2026-12-04_02,QMv-RGbIW1M,"credit spread strategy part 2 || option hedging strategy || safest option strategy","R3.2 loss-offset opposite-side sale",options,"BankNifty, Nifty weekly",intraday,"when spread goes against, sell far OTM opposite option with premium ~ max_loss / lot_size points, plus buy further OTM hedge","exit adjustment leg if price retraces ~50% back",with spread or expiry,"brokerage ~Rs100-120 per spread","option chain, intraday prices",yes,"max loss cut Rs720 to Rs220 in example",medium
Packet_2026-12-04_02,QOQtL9K4Pb8,"Index Credit Spreads & Iron Condors option selling strategies Are Now Optimum For The Current Stock","R4.1 90% probability index iron condor",options,"US indices RUT, SPX, NDX",positional,"<=30 to 55 DTE; shorts at ~87-91% prob OTM; 10-pt wings",roll/adjust when tested (number not given),"hold to expiry, or close at 40-70% of credit",none,"index option chain with delta/prob",yes,"15-30% per year; ~3 losing months/yr at -3 to -7%",medium
Packet_2026-12-04_02,QOQtL9K4Pb8,"Index Credit Spreads & Iron Condors option selling strategies Are Now Optimum For The Current Stock","R4.2 avoid fresh breakouts",swing,US stocks,daily,"do not buy new 52-week/180-day high breakouts; wait for pullback test and high-volume bounce",number not given,number not given,"up day volume <= ~60% of average = low conviction",daily OHLCV,partly,none,medium
Packet_2026-12-04_02,QOQtL9K4Pb8,"Index Credit Spreads & Iron Condors option selling strategies Are Now Optimum For The Current Stock","R4.3 CCI >= 200 overbought",swing,US index,daily,CCI >= 200 expect short-term pullback,number not given,number not given,none,daily OHLC,yes,none,medium
Packet_2026-12-04_02,R3cUxhdYIV8,(untitled),"R5.1 opening OI imbalance direction",intraday,"Nifty, BankNifty options buying",day,"9:15-9:30: total CE OI > total PE OI buy PE; PE OI > CE OI buy CE",number not given,number not given,current expiry totals,"option-chain OI snapshot 9:15-9:30, intraday prices",yes,none (asks viewers to paper trade 10 days),medium
Packet_2026-12-04_02,SoNuHVa7wL4,"How to Backtest Options in Python (Iron Condors, Credit Spreads — Full Code)","R6.1 10 delta 30 DTE iron condor no stop",options,US SPY,positional,"30 DTE; sell 10 delta put and call; buy 1-2 strikes further",none,"50% of credit, else expiry",none,"SPY daily options with delta, bid/ask",yes,"77% win, +$18,186 over 5 yrs; 16 delta ~ -$17k; SL cuts profit 60%",high
Packet_2026-12-04_02,SoNuHVa7wL4,"How to Backtest Options in Python (Iron Condors, Credit Spreads — Full Code)","R6.2 breakeven win-rate formula",other,any,any,required win% = avg_loss / (avg_win + avg_loss),none,none,none,trade log,yes,"$50 win / $200 loss needs 80%",high
Packet_2026-12-04_02,Tb-raMRs6rg,"Calendar Spreads vs Iron Condors - Which One Wins?","R7.1 rolling calendar 60/7 DTE",options,any index,positional,"buy ~60 DTE ATM; sell ~7 DTE same strike; re-sell weekly",number not given,number not given,none,"option chain, 2 expiries",partly,none,medium
Packet_2026-12-04_02,Tb-raMRs6rg,"Calendar Spreads vs Iron Condors - Which One Wins?","R7.2 skewed iron condor 3:1",options,any,positional,"3 put contracts : 1 call contract for bullish tilt",number not given,number not given,none,option chain,partly,none,low
Packet_2026-12-04_02,VcPQafgXnuA,"Smart Adjustments for Nifty Weekly Iron Condors | Advanced Options Strategy","R9.1 20d/8d weekly iron condor",options,Nifty weekly,1 week,"previous expiry day ~3:15PM (heard 5:15, transcript may be wrong); sell ~20 delta CE and PE; buy ~8-9 delta","spot hits preset level ~200-250 pts away","profit >= 1-1.25% on margin early, else expiry",re-map to current Tuesday expiry,"Nifty weekly chain with delta, intraday spot",yes,"weekly ~1%+; monthly 3.5-4%",high
Packet_2026-12-04_02,VcPQafgXnuA,"Smart Adjustments for Nifty Weekly Iron Condors | Advanced Options Strategy","R9.2 1:4 premium-ratio roll",options,Nifty weekly,intraday 30-min checks,"when cheap short : rich short premium <= 1:4, close cheap short and re-sell strike priced ~half of rich leg",stop rolling once iron fly formed,with position,repeat until shorts on same strike,intraday option prices,yes,"kept ~1% profit through big move in example",high
Packet_2026-12-04_02,VcPQafgXnuA,"Smart Adjustments for Nifty Weekly Iron Condors | Advanced Options Strategy","R9.3 iron-fly extra lot",options,Nifty weekly,intraday,"after iron fly forms and more range needed, sell +1 lot one strike further",number not given,exit extra lot on first pullback,margin ~Rs3 lakh vs ~2.5 lakh normal,intraday prices,partly,none,medium
Packet_2026-12-04_02,VcPQafgXnuA,"Smart Adjustments for Nifty Weekly Iron Condors | Advanced Options Strategy","R9.4 pre-expiry profit lock",options,Nifty weekly,day before expiry,"evening before expiry, if in profit: close far wings and buy nearer CE and PE",none,expiry,position must be in profit,option prices,yes,no loss on either side after lock (example),medium
Packet_2026-12-04_02,VprI-nhPx1w,"Option Trading Strategy for Beginners - Iron Condor & It's Adjustment","R10.1 monthly +/-500 pt iron condor",options,BankNifty monthly,positional ~3 weeks,"start of month; shorts +/-500 pts from ATM; wings +300 further; balance short premiums ~equal",number not given,expiry or adjust,none,BankNifty monthly chain,yes,"max profit ~Rs3,375/lot; margin ~Rs55k/lot",high
Packet_2026-12-04_02,VprI-nhPx1w,"Option Trading Strategy for Beginners - Iron Condor & It's Adjustment","R10.2 edge-touch convert to iron fly",options,BankNifty monthly,positional,"when spot touches a short strike, close untested side and re-sell near ATM",number not given,number not given,none,"spot and option chain",yes,none,medium
Packet_2026-12-04_02,VunSjw7JpuM,"Iron Condors: Options Strategy Management","R11.1 tasty IC 1/3 width credit",options,"US equities, indices",positional,"equal-width IC; credit >= 1/3 of width; entry DTE number not given",defined risk (no explicit stop),"50% of max profit; at 21 DTE roll for credit if possible",none,chain with bid/ask,yes,none,high
Packet_2026-12-04_02,VunSjw7JpuM,"Iron Condors: Options Strategy Management","R11.2 roll untested side",options,any,positional,"on big move roll untested spread toward price for extra credit",none,same as R11.1,narrows profit zone,chain,yes,none,medium
Packet_2026-12-04_02,XN8s1SqzxI4,"Weekly options strategy | iron condor asymmetrical | hedged Option Selling | Jeep strategy nifty p1","R12.1 Jeep asymmetric weekly",options,Nifty weekly,1 week,"Fri ~10:15 (Thu ~15:00 if Fri holiday; Mon only if high premium); PE: buy ~3 delta 1 lot, sell 1 lot +150 pts, sell 4 lots +100 further; CE: sell 2 lots ~15 delta, buy +200 pts; buy 5-6 lots far PE at ~Rs10 (or Rs5)","spot reaches sold-put area OR 2H RSI < 50","1-2% on margin; trail; up to ~2.5% at expiry","RSI daily/2H > 50 and 2H RSI <= 70","Nifty weekly chain with delta, 2H/daily RSI, intraday",partly,"deployable ~70% of time; 1-2% weekly",medium
Packet_2026-12-04_02,XN8s1SqzxI4,"Weekly options strategy | iron condor asymmetrical | hedged Option Selling | Jeep strategy nifty p1","R12.2 2H RSI regime gate",options,Nifty,2-hour,"allow bullish-skewed option selling only if 50 < RSI(2H) <= 70",RSI(2H) < 50 exit,with position,none,2H Nifty OHLC,yes,none,high
Packet_2026-12-04_02,XN8s1SqzxI4,"Weekly options strategy | iron condor asymmetrical | hedged Option Selling | Jeep strategy nifty p1","R12.3 profit trail 1.7% to 1.2%",options,Nifty,intraday,position open,"once profit >= 1.7% on margin, exit if it falls below 1.2%",trail,none,intraday MTM,yes,none,high
Packet_2026-12-04_02,YnESQ9tWUuI,"Iron Condor Strategy Explained! | What Is Iron Condor Strategy In Options Trading?","R13.1 basic +/-200 pt IC",options,Nifty,positional,"shorts +/-200 pts from spot; wings +100 pts",number not given,expiry,range view,option chain,yes,none,high
Packet_2026-12-04_02,ZK38ElI5Kms,(untitled),"R14.1 bear put spread + extra put + weekly tail hedge",options,Nifty monthly + weekly,positional ~1 month,"buy PE ~ATM-200, sell PE 200 lower, sell extra far PE ~900 pts OTM; buy nearest-weekly PE just above lower breakeven (~Rs3)",number not given (adjust at lower breakeven),"book 1 lot at a time as profit builds (2%+); expiry","~Rs5 lakh capital, 3 lots; low VIX limits credit","Nifty monthly and weekly chains",partly,"~90% win; 1.2%/month target",medium
Packet_2026-12-04_02,ZW2flJn5Zg4,"EXCLUSIVE | IRON CONDOR | NO ADJUSTMENT REQUIRED | ADJUSTMENT FREE OPTION SELLING","R15.1 delta x width credit filter",options,Nifty,positional,"take a credit spread only if credit >= short delta x width - 7 pts (e.g. 0.41 x 200 = 82)",number not given,number not given,apply per side,chain with delta and bid/ask,yes,none,high
Packet_2026-12-04_02,aaIWncLNImw,"Nifty Iron Condor Strategy for Passive Income | Hedged Option Selling","R16.1 next-month 30d/15d IC",options,Nifty monthly,positional 3-5 weeks,"next monthly expiry; sell 25-35 delta CE and PE; buy 15-17 delta","total loss = credit (1x), or per-leg 2.2-2.3x premium","60-70% of credit, or ~9-10 days before expiry",none,Nifty monthly chain with delta,yes,~7% on margin per cycle,high
Packet_2026-12-04_02,aaIWncLNImw,"Nifty Iron Condor Strategy for Passive Income | Hedged Option Selling","R16.2 trend-filter leg removal",options,Nifty,daily,"on clear triple-MA bear signal close put spread, keep call spread (mirror for bull)",number not given,same as R16.1,MA lengths number not given,daily OHLC,partly,"+Rs19k on Rs64k margin in example",medium
Packet_2026-12-04_02,bh-QJayhADM,"Daily Income from Trading Iron Condor | Neutral Option Trading Strategy","R17.1 intraday IC with % capital SL",options,BankNifty weekly (discontinued; retest Nifty),intraday,"morning; sell ~500 pts OTM CE and PE (~25 delta); buy ~17 delta",1-1.5% of capital,"trailing profit (number not given), else EOD",none,intraday option prices,yes,"2-yr backtest Rs40k profit, Rs32k DD, win streak 9, loss streak 11 (no trail)",medium
Packet_2026-12-04_02,bh-QJayhADM,"Daily Income from Trading Iron Condor | Neutral Option Trading Strategy","R17.2 25d/17d positional IC",options,"Nifty, BankNifty",positional,"sell ~25 delta, buy ~17 delta",number not given,number not given,none,option chain,partly,none,medium
Packet_2026-12-04_02,cHw-vC1FFok,"Iron Condor v/s Credit Spread कौनसी Strategy Better है? | Option Selling Webinar Part 3 | Raj Sir","R18.1 direction-based structure choice",options,Nifty weekly,positional <=1 week,"after 9:20; directional view = credit spread on that side; neutral = iron condor; buy hedges first",number not given,number not given,view signal not defined,"option chain, view signal",partly,credit spread POP 71% in example,medium
```

ALL VIDEOS DONE: 18
