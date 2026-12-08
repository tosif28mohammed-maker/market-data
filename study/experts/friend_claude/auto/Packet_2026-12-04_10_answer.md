# Packet_2026-12-04_10: Analysis (11 videos)

Notes: All 11 inputs are FILTERED TRANSCRIPTS. Hindi auto-captions often garble numbers, and every suspect number is flagged "(transcript may be wrong)". Lot sizes and margins are as quoted in each video and may be outdated.

---

### Video 1: Weekly Option Selling Strategy | Best Strategy | Type 2 Iron Condor | Adv Adjustment | borntrader | qQpBgkIIAmM
Useful: YES

A. Key points
1. Entry time is around 10:00 AM.
2. Base position: a short strangle 100 points OTM from ATM on each side, on weekly expiry. The index is not named (probably Nifty, number not given).
3. Hedges are bought around the 10-delta strikes, which makes it an iron condor.
4. Adjustment trigger: when either side's breakeven is 3% or less away from spot.
5. Adjustment step 1: shift the tested side's short leg 50–100 points inward "toward the first leg". The direction is ambiguous in the transcript.
6. Adjustment step 2: on the opposite (untested) side, create a credit spread with the short at 0.35 delta and the hedge near 10 delta.
7. Roll rule: when the 0.35-delta short's premium halves (example 72 → about 36), exit it and re-sell at the new 0.35-delta strike. Repeat to keep collecting.
8. You don't need to hold to expiry. When profit is good, exit everything and re-create a fresh iron condor. The profit-target number is not given.
9. Claim: in low-premium months the risk:reward is "much better".
10. Breakeven readings of "22%" and "1%" were heard. 22% is almost certainly 2.2% or 2% (transcript may be wrong).

B. Rules
- R1. Rule: At ~10:00 on a weekly-expiry cycle, sell an OTM call and an OTM put 100 pts from ATM, and buy ~10-delta wings. / Type: options / Market: Nifty (probably; index not named) / Timeframe: weekly expiry, intraday entry / Entry: 10:00 AM, short strikes ATM±100, long wings ~10 delta / Stop: number not given (managed by adjustment) / Exit: exit early on "good profit" (number not given) / Conditions: entry day relative to expiry not given / Data needed: intraday option chain with greeks, 10:00 snapshot / Testable: yes / Claim: low-premium months give better RR / Clarity: medium
- R2. Rule: Start adjusting when either breakeven is ≤3% from spot. Move the tested short 50–100 pts inward, and add a 0.35-delta credit spread (hedge ~10 delta) on the other side. / Type: options / Market: Nifty (probably) / Timeframe: weekly / Entry: breakeven distance ≤3% / Stop: number not given / Exit: number not given / Conditions: breakeven computed from the strategy builder / Data needed: option chain with delta, payoff breakevens / Testable: partly / Claim: none / Clarity: low (3% is very wide for a 100-pt-OTM weekly strangle; see comment)
- R3. Rule: When the 0.35-delta short premium falls 50%, close it and re-sell at the fresh 0.35-delta strike. / Type: options / Market: Nifty (probably) / Timeframe: weekly / Entry: premium ≤50% of entry / Stop: number not given / Exit: roll / Conditions: after an adjustment spread exists / Data needed: intraday option premiums with delta / Testable: yes / Claim: increases profit / Clarity: high
- R4. Rule: Don't hold to expiry. Close the whole position on a satisfactory profit and re-create a new iron condor. / Type: options / Market: Nifty (probably) / Timeframe: weekly / Entry: n/a / Stop: n/a / Exit: profit target number not given / Conditions: none / Data needed: P&L series / Testable: partly / Claim: none / Clarity: low

C. Forecasts to track: none.

D. Comment: The mechanical 0.35-delta roll at 50% premium decay is the most usable piece. Weakness: a 100-pt-OTM weekly Nifty strangle has breakevens about 1% from spot, so a "≤3% breakeven" trigger would fire at entry. Either the % is measured differently (for example, buffer as % of something else) or the numbers were misheard. Verify before backtesting.

---

### Video 2: Credit Spreads vs Broken Wing Butterfly: Which Options Strategy Is Better? | Optionsmith | r8tB1mPs19s
Useful: PARTLY

A. Key points
1. Bearish credit spread: short call close to the money, long call at the next strike.
2. Example probability of profit (POP) is 51%. The speaker calls it theoretical, a baseline for comparison only.
3. Broken wing butterfly (BWB) "runoff" (profit if price runs through and doesn't come back): 250 (units not given, likely $ per contract).
4. In this setup the credit spread had a slightly better risk:reward than the BWB.
5. A BWB pays the bid-ask spread on 3 strikes, which is a cost disadvantage.
6. He still prefers the BWB: a roughly 50/50 directional trade with a slightly higher POP plus a chance of a large profit (the "tent").

B. Rules
- R1. Rule: For a directional view, a credit spread uses a short strike near the money and a long strike one strike further OTM. Accept ~51% POP. / Type: options / Market: US equities/index (probably) / Timeframe: number not given / Entry: short ATM-ish, long adjacent strike / Stop: number not given / Exit: number not given / Conditions: none / Data needed: option chain, POP model / Testable: yes / Claim: POP 51% / Clarity: medium
- R2. Rule: Prefer a BWB over a credit spread when you want ~50/50 direction plus a tail chance of a high payoff. Accept the 3-strike bid-ask cost. / Type: options / Market: US (probably) / Timeframe: number not given / Entry: BWB strikes/widths number not given / Stop: number not given / Exit: number not given / Conditions: none / Data needed: option chain with bid/ask / Testable: partly / Claim: runoff 250 / Clarity: low

C. Forecasts to track: none.

D. Comment: The honest point is that the credit spread had better RR here, so the BWB preference is about payoff shape, not edge. No BWB strike widths, DTE or management rules were given, so it can't be replicated.

---

### Video 3: How Would Warren Buffett Invest a Small Sum of Money? | The Financial Review | rgyYFQmdRyY
Useful: PARTLY

A. Key points
1. Claim: 29% annual vs 7% for the Dow (Buffett Partnership period, years not stated in the kept lines).
2. Claim: from end-1950 through the next 10 years, returns averaged about 50% a year.
3. Method with small money: pore through manuals of businesses to find one or two "ridiculously cheap" ones and put $10,000–15,000 into each.
4. Edge of small capital: once you deploy millions, you compete with many investors looking at the same large names. Small, obscure names get less competition.
5. Someone forming a "125 5 million" hedge fund is most likely $125 million (transcript may be wrong). That size already loses the small-cap edge.

B. Rules
- R1. Rule: With small capital, concentrate (1–2 positions) in tiny, overlooked, statistically very cheap companies that larger funds can't buy. / Type: investing / Market: any (India: micro/small caps) / Timeframe: multi-year / Entry: "ridiculously cheap" (metric not given; Graham-style, e.g. below net current assets, low P/B, low P/E) / Stop: number not given / Exit: number not given / Conditions: position size $10–15k, illiquid names / Data needed: full universe fundamentals including micro caps, market cap, liquidity / Testable: partly / Claim: 29% vs 7% Dow; ~50%/yr in the 1950s / Clarity: medium

C. Forecasts to track: none.

D. Comment: The capacity argument (small size = access to inefficient micro caps) is a real and testable edge, for example as a smallest-size-decile × cheapest-value-decile backtest. Weakness: "cheap" isn't defined, and 1950s returns don't carry over to today's screened markets.

---

### Video 4: Nifty Futures Trading Strategy 2026 | Low Risk High Reward Futures Trading Strategy | Nifty Learning with Brijesh | rrkphc8xtAw
Useful: YES

A. Key points
1. Chart: Renko ("brick") chart on Nifty, brick size 15 points. A new brick forms only after a full 15-pt move, so time is ignored.
2. Indicator: an EMA with period 5. He says "5 days", but on Renko it is 5 bricks (transcript may be wrong / sloppy wording).
3. Short entry: after a green brick, when 3 consecutive red bricks close (the 3rd closes below the 5 EMA), short on the next (4th) brick.
4. Long entry / short exit: when 3 consecutive green bricks close and the 3rd closes above the 5 EMA, exit the short and go long. It is a stop-and-reverse system.
5. Observation: on a valid signal the 3rd brick is always beyond the EMA. The first 2 often just touch it.
6. He says it is for futures and directional option sellers, not option buyers: in a 15-pt range no new bricks form while theta decays.
7. Hedge (suggested, not part of the test): with long futures buy an ATM put, or sell a far OTM call up to the target zone. No naked positions.
8. Example trade: short at "2474", exit at "24,103", called a "3540 point loss". These numbers are inconsistent: a short from 24,740 to 24,103 is a ~637-pt profit (transcript may be wrong).
9. Renko repaint caveat: a brick in progress can reverse. Only completed 15-pt bricks count.
10. Suited to people who watch price, not MTM P&L.
11. The source data for the Renko comparison was the 1-hour chart. Whether Renko is built on hourly closes or ticks is number not given.

B. Rules
- R1. Rule: Nifty futures, 15-pt Renko, 5 EMA. After 3 consecutive red bricks with the 3rd closing below the 5 EMA, go short on the next brick. / Type: futures / Market: Nifty futures / Timeframe: swing/positional (Renko 15 pts) / Entry: 4th brick after 3 red, 3rd below 5 EMA / Stop: opposite signal (3 green, 3rd above EMA) / Exit: same as stop / Conditions: Renko source (tick vs hourly close) not given / Data needed: Nifty futures tick or 1-min data to build 15-pt Renko, EMA(5) / Testable: yes / Claim: low risk, high reward; time doesn't matter / Clarity: high
- R2. Rule: Mirror for longs. After 3 consecutive green bricks with the 3rd closing above the 5 EMA, exit any short and go long. Hold until the reverse signal. / Type: futures / Market: Nifty futures / Timeframe: swing / Entry: 3 green bricks, 3rd above EMA(5) / Stop: reverse signal / Exit: reverse signal / Conditions: same / Data needed: same / Testable: yes / Claim: same / Clarity: high
- R3. Rule: Hedge each futures trade: long futures + buy ATM put, or long futures + sell far OTM call at the target (mirror for shorts). / Type: futures / Market: Nifty / Timeframe: monthly options / Entry: with futures entry / Stop: n/a / Exit: with futures exit / Conditions: none / Data needed: option chain / Testable: yes / Claim: none / Clarity: medium

C. Forecasts to track: none.

D. Comment: Fully mechanical and cheap to backtest, which makes it one of the best rules in the packet. Weakness: a 15-pt brick on Nifty around 24,000 (~0.06%) is tiny, so expect heavy whipsaw and many costly reversals in chop. The single worked example contradicts itself. Test several brick sizes (15/30/50).

---

### Video 5: Future Hedge trading strategy | Futures Hedging with options | SECRET REVEALED | Akshat Mahajan | sH955ojF8nc
Useful: YES

A. Key points
1. Take your chart signal in the stock future, and hedge it with a deep ITM option of the same expiry: long future + deep ITM put, short future + deep ITM call.
2. Strike rule: choose a put whose premium is ~70–75% intrinsic value (time value only 20–30%). Rule of thumb: 3–4 strikes ITM from the futures price.
3. Calculation: intrinsic = put strike − futures price. Pass if intrinsic ≈ 75% × premium (±1–2 ₹ tolerance).
4. Example (Reliance futures ~2,334, strike gap 20). 2380 put @ ₹71: intrinsic 46 vs 75% = 53, fail. 2400 put @ ₹84.60: intrinsic ~65–66 vs 75% = 63.45, pass.
5. Margin example: ₹1,28,000 for naked futures → ~₹42,000 hedged. Buy the put first, then the future, to get the benefit. He says a ₹50k account suffices.
6. Max loss = time value paid (example ~84.6 − 66 ≈ ₹18.6/share). Intro claim: max loss ₹4,600 vs potential profit ₹95,000 (matches 250 lot × 18.6 ≈ ₹4,650).
7. Deep ITM put behaviour claim: a ₹50 fall in the stock gives a ~₹40–46 put gain.
8. Liquidity filter: tight bid-ask (example 26.75/27.50, 26.15), meaningful open contracts (example "152", transcript may be wrong). Avoid strikes with only 10–15 contracts traded, prefer >10,000.
9. Example dates: entry 12 March, expiry ~30 March (~18 days to expiry). He hints it works best closer to expiry, but the wording is garbled.

B. Rules
- R1. Rule: On a long signal in a stock future, buy the same-expiry put 3–4 strikes ITM such that (strike − futures) ≈ 70–75% of the put premium. Mirror with an ITM call for shorts. / Type: futures / Market: Indian stock futures (example Reliance) / Timeframe: monthly expiry, swing / Entry: your own chart signal + hedge / Stop: implicit: max loss = time value / Exit: number not given (exit on target of the underlying signal) / Conditions: liquid strike / Data needed: stock futures + option chain (EOD at least) / Testable: yes / Claim: max loss ~₹4,600 vs ₹95,000 profit potential; put gains ₹40–46 per ₹50 fall / Clarity: high
- R2. Rule: Only use option strikes with tight bid-ask and high volume. Avoid contracts with ~10–15 traded, prefer >10,000. / Type: options / Market: Indian stock options / Timeframe: any / Entry: filter / Stop: n/a / Exit: n/a / Conditions: none / Data needed: bid/ask, volume, OI / Testable: yes / Claim: none / Clarity: medium
- R3. Rule: Place the hedge option leg before the futures leg to get the hedged margin (~₹1.28L → ~₹42k in the example). / Type: futures / Market: India F&O / Timeframe: n/a / Entry: order sequence / Stop: n/a / Exit: n/a / Conditions: broker margin rules / Data needed: broker margin calculator / Testable: partly / Claim: margin drop ~67% / Clarity: high

C. Forecasts to track: none.

D. Comment: Long future + long put at 2400 is just a synthetic long 2400 call. Max loss is ₹18.6/share, but breakeven is ~2,418.6 (+3.6%), so the "secret" is simply buying an ITM-intrinsic call with better margin treatment. The 75% intrinsic rule is a decent way to cap time-value cost. Backtest it against simply buying the equivalent call.

---

### Video 6: Top Aerospace Stocks in India for 2030 | Aerospace Sector & Value Chain Analysis | 360 Investing | uMdwblETFDQ
Useful: PARTLY

A. Key points
1. Global aerospace industry growing ~7–9% (time frame not given).
2. Global backlog of ~17,000 aircraft awaiting delivery. Airbus + Boeing control ~70–80% of volume.
3. India passenger volume growth accelerated after 2020. India defence exports are above ₹38,000 cr.
4. Value chain share of aircraft value: engine/nacelles ~30–35%, interiors ~10%, avionics ~10–15%. Landing gear, hydraulics and suspension: number not given.
5. Order books: HAL ~₹2.5 lakh cr; Aequs "~$000 million" (transcript may be wrong); MTAR ~₹5,000 cr; Sansera ~₹4,400 cr; Rossell Techsys ~₹800 cr; Unimech Aerospace ~₹280 cr.
6. Fastest order-book compounding: MTAR, PTC Industries, Rossell, Azad.
7. Returns: one stock (name lost) 1Y −3%, 3Y 33%. Sansera 1Y 187% (transcript may be wrong), 3Y 65%. Azad 1Y 73% (listed ~2 years ago). Dynamatic 3Y 42%. PTC 3Y 65%. MTAR 3Y ~44%.
8. Margins: Sansera ~20%, MTAR 23%, PTC 27%. Azad has the highest margin (number not given).
9. Valuations: sector at ~100+ P/E. Rossell P/E 220, EV/EBITDA ~80. Dynamatic 45 (metric unclear). Sansera ~40 (was ~35 last year). Azad P/E 130. Unimech P/E 120. PTC P/E 300.
10. Moat: hard-to-replicate technology (Azad) earns premium valuations. China is scaling up as a global competitor.
11. Principle: richly valued sectors peak at some point (examples like defence/EMS-type trends), so draw an exit framework in advance.

B. Rules
- R1. Rule: Within Indian aerospace, rank companies by order-book-to-revenue growth and EBITDA margin. Prefer hard-to-replicate tech (engines, precision components). / Type: investing / Market: Indian equities (aerospace/defence) / Timeframe: multi-year (to 2030) / Entry: thematic + order book + margin (thresholds not given) / Stop: number not given / Exit: see R2 / Conditions: none / Data needed: order books, revenue, margins, P/E history / Testable: partly / Claim: industry 7–9% growth; 17,000-aircraft backlog / Clarity: low
- R2. Rule: For thematic stocks at 100+ P/E, pre-define an exit framework (valuation or trend based). Thresholds not given. / Type: investing / Market: Indian equities / Timeframe: multi-year / Entry: n/a / Stop: n/a / Exit: number not given / Conditions: P/E ≥100 sector / Data needed: P/E history, sector index / Testable: partly / Claim: expensive themes peak / Clarity: low

C. Forecasts to track
- Indian aerospace stocks positioned for growth to 2030 (title). No price/number targets. Track the order books above vs a Dec 2026 baseline.

D. Comment: Useful as a data snapshot (order books, margins, P/E) of an expensive theme. Weakness: no buy rule or valuation threshold, and several numbers look garbled (Sansera 187% 1Y, Aequs order book). Verify before use.

---

### Video 7: The Truth about Warren Buffett's Wealth | Primed | uc-Steyjvz8
Useful: NO. Biography plus generic "read a lot" advice ("85% Graham", 80% of waking hours reading); no testable rule.

---

### Video 8: Intraday Trading Strategies || Credit Spread Strategy Explained In 30 minutes Video | Mahatmaji Technical | vqyFcC0QTzE
Useful: PARTLY

A. Key points
1. Bias from a higher timeframe: for day trading check the 15-min chart. Example: BankNifty bearish because ~150 pts had broken.
2. Bearish or sideways view → call credit spread (profits from a fall or a range via theta).
3. Construction as stated: sell a call 200 pts from ATM OTM (he says "नीचे"/below, which is wrong for an OTM call; transcript or speaker error), then buy a further OTM call as hedge.
4. Live example: BankNifty spot ~51,373, sell 51,500 CE, buy 51,700 CE (200-pt width). Margin used ~₹19,000 for 1 lot in a ~₹1L account.
5. Claim: about ₹25,000 is enough to sell options this way.
6. Claim: a 200–250 pt stop on BankNifty costs only ~₹500–1,000 (garbled "500 से 000"; transcript may be wrong).
7. Claim: POP of the strategy ~60–70% vs ~30% for option buying (checked on Sensibull).
8. Claim: reward exceeds risk. This is doubtful for an OTM credit spread; see comment.

B. Rules
- R1. Rule: Use the 15-min trend to set bias. If bearish or sideways, sell a call ~100–200 pts OTM and buy a call 200 pts above it (BankNifty). / Type: options / Market: BankNifty / Timeframe: intraday to expiry (number not given) / Entry: 15-min bearish structure; short ~1–2 strikes OTM, long +200 / Stop: width (max loss), or a 200–250 pt underlying move / Exit: number not given / Conditions: bearish/sideways bias / Data needed: BankNifty 15-min OHLC, option chain / Testable: yes / Claim: POP 60–70%; margin ~₹19–25k / Clarity: medium

C. Forecasts to track: none.

D. Comment: This is a standard bear call spread. The useful part is the concrete strike structure (short near ATM+100, width 200). Weakness: the "reward > risk" claim conflicts with a 60–70% POP; the credit is usually well below the width. BankNifty weeklies no longer exist (since Nov 2024), so only monthly expiries can be tested now.

---

### Video 9: Futures Long Trading Strategy | Futures Trading Course Chapter 3 | Stocks Trader by Seiri Investment | wPvoVw6QqcU
Useful: YES

A. Key points
1. Universe: stocks in the F&O segment ("~240"; the actual count varies). Screener filter: market cap > ₹50,000 cr, then drop names not in F&O.
2. Setup: a breakout of the 52-week high or all-time high (resistance zone). A rounding-bottom pattern is a plus (example).
3. Confirmation: wait for a strong green candle closing above the resistance zone (body above it). Daily chart, with weekly for context.
4. Entry: mark that breakout candle's high (including wick). Enter long when the next candle breaks that high.
5. Stop: entry − 1 × ATR measured at the breakout candle. Example: ATR ~₹26–28 (heard as "180R" = "1 ATR"), entry 1,044, stop 1,016. ATR period number not given.
6. Target: default 1:2 RR (example 28 risk → 56 target).
7. Trail: at 1:1 move the stop to cost; book at 1:2.
8. Sizing: a fixed lot (example Motilal Oswal lot 775) gives risk ₹21,700 and reward ₹43,400 per lot. Check affordability first.
9. Claim: win rate above 65–70% (6–7 of 10 trades).
10. Examples: Gland Pharma, Kotak Mahindra, Trent breaking out, plus an older Motilal Oswal chart.

B. Rules
- R1. Rule: Scan F&O stocks with mcap > ₹50,000 cr for daily closes above the 52-week/all-time-high resistance with a strong green body. / Type: swing / Market: Indian stock futures / Timeframe: daily / Entry: see R2 / Stop: see R3 / Exit: see R3 / Conditions: F&O-listed, mcap > ₹50k cr / Data needed: daily OHLC, 52W/ATH levels, mcap, F&O list history / Testable: yes / Claim: none / Clarity: high
- R2. Rule: Enter long when the next candle trades above the high (including wick) of the breakout candle. / Type: swing / Market: Indian stock futures / Timeframe: daily / Entry: break of breakout-candle high / Stop: entry − 1 ATR / Exit: 1:2 RR / Conditions: R1 setup / Data needed: daily OHLC, ATR / Testable: yes / Claim: win rate 65–70% / Clarity: high
- R3. Rule: Stop = entry − 1 × ATR. At +1R move the stop to breakeven, at +2R book the full position. / Type: swing / Market: Indian stock futures / Timeframe: daily / Entry: n/a / Stop: 1 ATR, then breakeven at 1R / Exit: 2R / Conditions: ATR period not given (test 14) / Data needed: daily OHLC / Testable: yes / Claim: same / Clarity: high

C. Forecasts to track: none.

D. Comment: Clean, fully specified breakout system with a stated win-rate claim. Easy to falsify on NSE daily data. Weakness: moving to breakeven at 1R plus a 2R target means many scratched trades. A 65–70% win rate is high for ATH breakouts, so test it with survivorship-free F&O lists.

---

### Video 10: FUTURES HEDGING STRATEGY | BEST ADJUSTMENTS | Option Sailor | wzEXZGSmneQ
Useful: YES

A. Key points
1. Futures have delta 1 (100). P&L equals 100% of the move and no credit is received, so the risk can exceed option selling.
2. Choose the hedge type by volatility regime (VIX). Low VIX → buy options. High VIX → sell options. The VIX threshold number is not given.
3. Low VIX, long futures: buy a put. Ideally 50 delta (ATM); otherwise 25–30 delta. Never ~10 delta.
4. Example: Nifty futures ~25,000 (October expiry); buy 24,900 PE @ ₹276 → max loss ~₹24,000.
5. Low VIX example of why not to sell: 25,500 CE only ₹96, ATM 25,000 CE ₹278. With low premium the downside cushion is too small.
6. High VIX and "over-bullish": sell a 10–15 delta OTM call (synthetic covered call).
7. High VIX and only mildly bullish: sell the ATM call.
8. A sold call doesn't cap the downside. It only lowers the breakeven by the premium received.

B. Rules
- R1. Rule: Low India VIX + long Nifty futures → hedge by buying a 25–30 delta (ideally 50 delta) put of the same expiry. / Type: futures / Market: Nifty futures / Timeframe: monthly expiry / Entry: with the futures entry / Stop: put floor / Exit: number not given / Conditions: VIX "low" (threshold not given) / Data needed: India VIX, Nifty option chain with greeks / Testable: yes / Claim: max loss limited (example ₹24,000) / Clarity: medium
- R2. Rule: High VIX + strongly bullish view → long futures + sell a 10–15 delta OTM call. / Type: futures / Market: Nifty / Timeframe: monthly / Entry: with futures / Stop: number not given / Exit: number not given / Conditions: VIX "high" (threshold not given) / Data needed: VIX, option chain / Testable: yes / Claim: none / Clarity: medium
- R3. Rule: High VIX + mildly bullish view → long futures + sell an ATM call. / Type: futures / Market: Nifty / Timeframe: monthly / Entry: with futures / Stop: number not given / Exit: number not given / Conditions: VIX high / Data needed: same / Testable: yes / Claim: none / Clarity: medium

C. Forecasts to track: none.

D. Comment: The regime switch (buy protection when IV is cheap, sell premium when IV is rich) is logical and testable once a VIX percentile cut-off is chosen (e.g. below/above the 1-year median). Weakness: no VIX numbers, and the sold-call variants leave the downside unlimited.

---

### Video 11: NIFTY Options में Consistent Profit कैसे करें? | Iron Condor Strategy | Complete Trading Strategy | Sagar Kummar | yGRWTMz7ApQ
Useful: PARTLY

A. Key points
1. Non-directional monthly "put condor" (iron-condor payoff built only from puts) on Nifty.
2. Entry: the 1st or 2nd trading day of each month, monthly expiry.
3. Spread distance: "usually keep 200 points; initiate at 200 or 250 points". Exact strike placement is not given.
4. Why puts: put skew gives better risk:reward. He says on ₹1L the call-side version shows risk ~2x vs ~1x on the put side.
5. Risk cap: maximum monthly loss 3% of capital. He says a full year of losses would be only −36%.
6. Profit target is also ~3% per month, and the payoff is capped.
7. Claim: markets stay in a range 70% of the time.
8. Claim: SEBI data shows ~90% of F&O traders lose.
9. Indian index options are European-style. Option sellers trade non-directionally when IV is suitable (condition truncated).

B. Rules
- R1. Rule: On the 1st/2nd trading day of each month, open a Nifty monthly put condor (buy put, sell 2 puts at different strikes, buy put) with ~200–250 pt spacing. / Type: options / Market: Nifty monthly / Timeframe: monthly / Entry: trading day 1–2 of the month / Stop: max loss 3% of capital / Exit: profit ~3% of capital or expiry / Conditions: IV condition not given / Data needed: Nifty monthly option chain EOD, skew / Testable: yes / Claim: 70% of time markets range; ~3%/month / Clarity: medium
- R2. Rule: Cap total monthly loss at 3% of capital for the condor book. / Type: options / Market: Nifty / Timeframe: monthly / Entry: n/a / Stop: 3% of capital / Exit: n/a / Conditions: none / Data needed: daily P&L / Testable: yes / Claim: worst year −36% / Clarity: high

C. Forecasts to track: none.

D. Comment: Concrete calendar entry (day 1–2) and a hard 3%/month risk budget are testable. Weakness: by put-call parity a put condor has nearly the same payoff as an iron condor at the same strikes. The "2x vs 1x risk" gap comes from strike/premium choice, not from the "skew magic". Deep ITM puts also carry wider spreads.

---

## 1. Top 10 most promising rules

1. V4 R1/R2: Nifty futures 15-pt Renko + 5 EMA, 3-brick stop-and-reverse. Fully mechanical, cheap to backtest, and brick size can be optimised.
2. V9 R2/R3: F&O-stock 52W/ATH breakout, enter above the breakout-candle high, 1-ATR stop, breakeven at 1R, 2R target. Complete rule with a falsifiable 65–70% win-rate claim.
3. V5 R1: Long stock future + deep ITM put where intrinsic ≈ 75% of premium. Defined-risk directional trade with a precise strike formula; compare against buying the equivalent call.
4. V10 R1–R3: VIX-regime hedge choice (buy 25–30Δ put in low VIX; sell 10–15Δ or ATM call in high VIX). Logical regime switch; needs only a VIX cut-off.
5. V1 R3: Roll the 0.35-delta short when its premium halves. Precise, mechanical adjustment rule.
6. V11 R1+R2: Monthly put condor on trading day 1–2 with a 3% monthly loss cap. Calendar-based, easy to simulate on EOD chains.
7. V1 R1: 10:00 AM weekly strangle 100 pts OTM with ~10Δ wings. Simple entry; the base for testing the adjustments.
8. V8 R1: 15-min-bias bear call spread (short ~ATM+100, width 200) on BankNifty. Testable; the POP claim can be checked.
9. V3 R1: Concentrated small/micro-cap deep value with small capital. Long-standing size × value edge, testable on the full NSE/BSE universe.
10. V6 R2: Pre-defined exit framework for 100+ P/E thematic sectors (aerospace). Worth testing P/E-band exits on sector baskets.

## 2. CSV

```csv
packet,video_id,title,rule,type,market,timeframe,entry,stop,exit,conditions,data_needed,testable,claim,clarity
Packet_2026-12-04_10,qQpBgkIIAmM,"Weekly Option Selling Strategy | Type 2 Iron Condor","At ~10:00 sell OTM call and put 100 pts from ATM, buy ~10-delta wings (iron condor)",options,"Nifty (probable, not named)","weekly expiry","10:00 AM; shorts ATM±100; longs ~10 delta","number not given (managed via adjustments)","exit early on good profit (number not given)","entry day vs expiry not given","intraday option chain with greeks",yes,"low-premium months give better RR",medium
Packet_2026-12-04_10,qQpBgkIIAmM,"Weekly Option Selling Strategy | Type 2 Iron Condor","When either breakeven is <=3% from spot, shift tested short 50-100 pts inward and add 0.35-delta credit spread (hedge ~10 delta) on opposite side",options,"Nifty (probable)",weekly,"breakeven distance <=3%","number not given","number not given","3% looks inconsistent with 100-pt OTM weekly (transcript may be wrong)","option chain with delta, payoff breakevens",partly,none,low
Packet_2026-12-04_10,qQpBgkIIAmM,"Weekly Option Selling Strategy | Type 2 Iron Condor","When 0.35-delta short premium halves, close it and re-sell at new 0.35-delta strike",options,"Nifty (probable)",weekly,"premium <=50% of entry (e.g. 72->36)","number not given",roll,"after adjustment spread exists","intraday option premiums with delta",yes,"increases profit",high
Packet_2026-12-04_10,qQpBgkIIAmM,"Weekly Option Selling Strategy | Type 2 Iron Condor","Do not hold to expiry; close whole position on satisfactory profit and re-create a new iron condor",options,"Nifty (probable)",weekly,n/a,n/a,"profit target number not given",none,"P&L series",partly,none,low
Packet_2026-12-04_10,r8tB1mPs19s,"Credit Spreads vs Broken Wing Butterfly","Directional credit spread: short strike near the money, long strike adjacent further OTM",options,"US (probable)","number not given","short ~ATM, long next strike","number not given","number not given",none,"option chain, POP model",yes,"POP 51% (theoretical)",medium
Packet_2026-12-04_10,r8tB1mPs19s,"Credit Spreads vs Broken Wing Butterfly","Prefer BWB over credit spread for ~50/50 direction plus tail chance of high profit despite 3-strike bid-ask cost",options,"US (probable)","number not given","BWB widths number not given","number not given","number not given",none,"option chain with bid/ask",partly,"runoff 250; credit spread had slightly better RR",low
Packet_2026-12-04_10,rgyYFQmdRyY,"How Would Warren Buffett Invest a Small Sum of Money?","With small capital concentrate in 1-2 tiny overlooked ridiculously cheap companies ($10-15k each)",investing,"any (India micro/small caps)",multi-year,"'ridiculously cheap' (metric not given)","number not given","number not given","small illiquid names large funds cannot buy","full-universe fundamentals incl. micro caps, liquidity",partly,"29%/yr vs 7% Dow; ~50%/yr 1951-1960",medium
Packet_2026-12-04_10,rrkphc8xtAw,"Nifty Futures Trading Strategy 2026","15-pt Renko + EMA(5): after 3 consecutive red bricks with 3rd closing below EMA, short on next brick",futures,"Nifty futures","swing (Renko 15 pts)","4th brick after 3 red bricks, 3rd below EMA(5)","opposite signal (3 green, 3rd above EMA)","opposite signal","Renko source (tick vs 1h) not given; '5 days' EMA likely 5 bricks","Nifty futures tick/1-min data, EMA(5)",yes,"low risk high reward; time irrelevant",high
Packet_2026-12-04_10,rrkphc8xtAw,"Nifty Futures Trading Strategy 2026","After 3 consecutive green bricks with 3rd closing above EMA(5), exit short and go long (stop and reverse)",futures,"Nifty futures",swing,"3 green bricks, 3rd above EMA(5)","reverse signal","reverse signal",same,same,yes,"example trade numbers inconsistent (transcript may be wrong)",high
Packet_2026-12-04_10,rrkphc8xtAw,"Nifty Futures Trading Strategy 2026","Hedge futures: long + buy ATM put, or long + sell far OTM call at target (mirror for shorts)",futures,Nifty,"monthly options","with futures entry",n/a,"with futures exit",none,"option chain",yes,none,medium
Packet_2026-12-04_10,sH955ojF8nc,"Future Hedge trading strategy | Futures Hedging with options","Long stock future + same-expiry put 3-4 strikes ITM where (strike - futures) ~70-75% of put premium; mirror with ITM call for shorts",futures,"Indian stock futures (e.g. Reliance)","monthly expiry, swing","own chart signal + hedge","max loss = time value paid","number not given","liquid strike; example 2400 PE @84.6 vs fut 2334","stock futures + option chain",yes,"max loss ~4600 vs 95000 profit potential; put gains 40-46 per 50 fall",high
Packet_2026-12-04_10,sH955ojF8nc,"Future Hedge trading strategy | Futures Hedging with options","Only trade option strikes with tight bid-ask and high volume; avoid ~10-15 contracts, prefer >10000",options,"Indian stock options",any,filter,n/a,n/a,none,"bid/ask, volume, OI",yes,none,medium
Packet_2026-12-04_10,sH955ojF8nc,"Future Hedge trading strategy | Futures Hedging with options","Place option hedge leg before futures leg to get hedged margin",futures,"India F&O",n/a,"order sequence",n/a,n/a,"broker margin rules","broker margin calculator",partly,"margin 1,28,000 -> ~42,000",high
Packet_2026-12-04_10,uMdwblETFDQ,"Top Aerospace Stocks in India for 2030","Rank Indian aerospace stocks by order-book growth and EBITDA margin; prefer hard-to-replicate tech",investing,"Indian equities (aerospace/defence)","multi-year to 2030","thematic + order book + margin (thresholds not given)","number not given","see valuation exit rule",none,"order books, revenue, margins, P/E history",partly,"industry 7-9% growth; 17000-aircraft backlog",low
Packet_2026-12-04_10,uMdwblETFDQ,"Top Aerospace Stocks in India for 2030","For thematic stocks at 100+ P/E pre-define an exit framework",investing,"Indian equities","multi-year",n/a,n/a,"number not given","sector P/E >=100","P/E history, sector index",partly,"expensive themes peak",low
Packet_2026-12-04_10,vqyFcC0QTzE,"Intraday Trading Strategies || Credit Spread Strategy","15-min bearish/sideways bias -> bear call spread: sell call ~100-200 pts OTM, buy call 200 pts higher (e.g. spot 51373: sell 51500CE buy 51700CE)",options,BankNifty,"intraday to expiry","15-min bearish structure","max loss = width or 200-250 pt adverse move","number not given","bearish or sideways bias; speaker said OTM call 'below' ATM (error)","BankNifty 15-min OHLC, option chain",yes,"POP 60-70% vs 30% buying; margin ~19-25k; reward > risk (doubtful)",medium
Packet_2026-12-04_10,wPvoVw6QqcU,"Futures Long Trading Strategy | Futures Trading Course Chapter 3","Scan F&O stocks with mcap > 50000 cr for strong green daily close above 52W/ATH resistance",swing,"Indian stock futures",daily,"see breakout-entry rule","see ATR stop rule","see ATR stop rule","F&O listed, mcap > 50000 cr","daily OHLC, 52W/ATH levels, mcap, F&O list history",yes,none,high
Packet_2026-12-04_10,wPvoVw6QqcU,"Futures Long Trading Strategy | Futures Trading Course Chapter 3","Enter long when next candle breaks the high (incl. wick) of the breakout candle",swing,"Indian stock futures",daily,"break of breakout-candle high","entry - 1 ATR","2R target","after strong close above resistance","daily OHLC, ATR",yes,"win rate 65-70%",high
Packet_2026-12-04_10,wPvoVw6QqcU,"Futures Long Trading Strategy | Futures Trading Course Chapter 3","Stop = entry - 1 ATR; at +1R move stop to breakeven; book full at +2R (e.g. entry 1044 stop 1016 target 1100)",swing,"Indian stock futures",daily,n/a,"1 ATR then breakeven at 1R",2R,"ATR period not given","daily OHLC",yes,"risk 21700 / reward 43400 per 775 lot",high
Packet_2026-12-04_10,wzEXZGSmneQ,"FUTURES HEDGING STRATEGY | BEST ADJUSTMENTS","Low VIX + long Nifty futures -> buy 25-30 delta (ideally 50 delta/ATM) put, never ~10 delta",futures,"Nifty futures",monthly,"with futures entry","put floor","number not given","VIX low (threshold not given)","India VIX, option chain with greeks",yes,"max loss limited (example 24900PE @276 -> ~24000)",medium
Packet_2026-12-04_10,wzEXZGSmneQ,"FUTURES HEDGING STRATEGY | BEST ADJUSTMENTS","High VIX + strongly bullish -> long futures + sell 10-15 delta OTM call (synthetic covered call)",futures,"Nifty futures",monthly,"with futures entry","number not given","number not given","VIX high (threshold not given)","India VIX, option chain",yes,none,medium
Packet_2026-12-04_10,wzEXZGSmneQ,"FUTURES HEDGING STRATEGY | BEST ADJUSTMENTS","High VIX + mildly bullish -> long futures + sell ATM call",futures,"Nifty futures",monthly,"with futures entry","number not given","number not given","VIX high","India VIX, option chain",yes,none,medium
Packet_2026-12-04_10,yGRWTMz7ApQ,"NIFTY Options में Consistent Profit कैसे करें? | Iron Condor Strategy","On trading day 1-2 of month open Nifty monthly put condor (all puts) with ~200-250 pt spacing",options,"Nifty monthly",monthly,"trading day 1 or 2 of month","max loss 3% of capital","~3% profit or expiry","IV condition not given; strikes not given","Nifty monthly option chain EOD, skew",yes,"markets range 70% of time; ~3%/month; put side risk 1x vs call 2x",medium
Packet_2026-12-04_10,yGRWTMz7ApQ,"NIFTY Options में Consistent Profit कैसे करें? | Iron Condor Strategy","Cap total monthly condor loss at 3% of capital",options,Nifty,monthly,n/a,"3% of capital",n/a,none,"daily P&L",yes,"worst year -36%",high
```

ALL VIDEOS DONE: 11
