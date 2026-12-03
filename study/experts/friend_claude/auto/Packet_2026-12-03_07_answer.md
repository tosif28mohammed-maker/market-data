# Packet_2026-12-03_07 — Answer

General notes for this packet:
- Indian expiry calendar has changed since several of these videos were recorded. Nifty weekly expiry moved to **Tuesday** (from Sept 2025); Sensex weekly is Thursday; BankNifty/FinNifty weekly expiries were discontinued (Nov 2024). Any "Thursday Nifty expiry" or "FinNifty Tuesday expiry" rule must be re-mapped to the current expiry day before testing.
- Rule field format below: **Rule / Type / Market / Timeframe / Entry / Stop / Exit / Conditions / Data needed / Testable / Claim / Clarity**.

---

### Video 1: BTST Option Trading Strategy in Stock Market Trading | Neeraj joshi | IKuQYg0jcO0
Useful: PARTLY

**A. Key points**
1. BTST = buy between 3:00 and 3:30 PM, sell next morning at/near open.
2. Reason given: intraday traders square off 3:00–3:15 PM, so late-day prices are "cheap"; biggest moves happen at the open (gap).
3. Directional BTST: if you expect gap-up buy a call at 3:00–3:30; expected next-day gain 30–40%; risk of 40–50% loss if wrong.
4. Claim: next-day open is usually a big gap, 200–300 points up or down (BankNifty/Nifty); flat 10–20 pt opens are rare.
5. Non-directional BTST: buy call AND put with roughly equal rupee amounts (example ₹5,000 each; ₹4,900 vs ₹5,000 acceptable) at 3:00–3:30 PM; sell both next morning.
6. Worked example: gap-up → call 5,000→8,000 (+3,000), put 5,000→3,500 (−1,500), net +1,500. Mirror for gap-down. Example with 500-pt BankNifty gap: call 5,000→12,000.
7. Loss case: flat open → both legs lose to theta.
8. Claim: winning leg rises more than losing leg falls "because of Greeks".
9. Must be done repeatedly over many days, not one day (expectancy idea).
10. Stock BTST: pick 5–7 stocks with high momentum (wide price swings, not stuck in range) and high volume; buy equal rupee amount in each daily at 3:00–3:30 PM, sell next morning. Filter: volume and price both rising into the close.
11. Many rupee figures in transcript are garbled (e.g., "₹5000000", "00") — transcript may be wrong; ₹5,000 per leg is the consistent reading.

**B. Rules**
- **V1-R1 Close-to-open long strangle/straddle** / options / BankNifty or Nifty / overnight (3:00 PM → next open) / buy ATM (strike number not given) call + put, equal rupee amount (~₹5,000 each), between 3:00 and 3:30 PM / no stop (number not given) / sell both legs shortly after next open (exact time number not given) / expect large gap (claim 200–300 pts) / 1-min option prices at 15:00–15:30 and 9:15–9:30, spot gaps / yes / CLAIM: profit on big gap either way, loss only on flat open / medium
- **V1-R2 Directional BTST option** / options / index / overnight / buy call (gap-up view) or put (gap-down view) 3:00–3:30 PM / number not given / sell at open when up 30–40% / view on gap direction (method not given) / option prices, gaps / partly / CLAIM: +30–40% if right, −40–50% if wrong / low
- **V1-R3 Stock BTST basket** / swing (overnight) / NSE cash stocks / daily, overnight / buy 5–7 high-momentum high-volume stocks, equal rupee amount each, 3:00–3:30 PM / number not given / sell next morning / volume and price rising into close / intraday stock bars, volume / yes / CLAIM: higher next-day gain probability when late volume+price rise / medium
- **V1-R4 Gap-size base-rate claim** / other / BankNifty, Nifty / daily / — / — / — / — / daily open vs prior close / yes / CLAIM: most days gap 200–300 pts; 10–20 pt gaps rare / high (as a claim)

**C. Forecasts to track:** none.

**D. Comment:** Testable claim (gap distribution) is the useful part — for Nifty a 200–300 pt gap is far from typical, so the long-straddle edge is doubtful. Buying both legs at 3 PM pays elevated IV and overnight theta + IV crush at open; "equal rupees" ≠ delta-neutral. Stock basket filter is vague (no volume threshold).

---

### Video 2: Biggest Breakout on Expiry | Nifty Expiry | Options Strategy | Gomathi Shankar (CPR BY KGS) | IbQrxkF0ftg
Useful: YES

**A. Key points**
1. Speaker: pure option seller on Nifty expiry day (said Thursday — now Tuesday), pure option buyer on the next day (Friday in his era) because "Nifty trends on Fridays" (claim).
2. Prefers 0-DTE selling over 1-DTE because most premium decay happens on expiry day (especially Sensex).
3. No trades in first hour on expiry day — wait till 10:30 or 11:00 (morning spikes).
4. At ~11:00, determine price vs CPR (Central Pivot Range) and vs 200 SMA on 5-min chart.
5. Price below CPR and below 200 SMA → sell calls only. Price above CPR and above 200 SMA → sell puts (near CPR).
6. Wide CPR day with price above CPR but 200 SMA above price → sell calls (price unlikely to clear R1/PDH and 200 SMA).
7. Directional: sell one side only, never both.
8. Strike: 1 OTM, or 2 OTM if premium good; 50-pt strikes on expiry; premium target ₹20–25 or ₹20–30.
9. Claim: price between R1 and CPR → low chance of breaking PDH/R1 or CPR (range day).
10. Narrow CPR + break of R1 and previous-day high → trending day.
11. Exit by 3:00 PM usually; if held after 3:00, only options priced below ₹10, stop ~₹15–20.
12. Target per day: 0.5%–1% of capital by 2:30–3:00 PM.
13. Non-expiry days: intraday directional selling (e.g., sell call when below CPR), exit when spot reaches S1 or S2 (less decay, so take targets quickly).
14. Experienced traders use CPR on expiry to judge range vs trend; neutral straddles on range days.

**B. Rules**
- **V2-R1 Expiry-day directional call selling** / options / Nifty (also Sensex) / 0-DTE intraday, 5-min / at ~11:00 sell 1–2 OTM call (premium ₹20–30) if spot < CPR and spot < 5-min 200 SMA / number not given for pre-3 PM (if held after 3 PM: SL ₹15–20 on option <₹10) / exit by 3:00 PM or target S1/S2 / no trade before 10:30–11:00; one side only / 5-min spot OHLC, daily pivots/CPR, option chain prices / yes / CLAIM: 0.5–1% of capital per day / high
- **V2-R2 Expiry-day directional put selling** / options / Nifty, Sensex / 0-DTE, 5-min / at ~11:00 sell 1–2 OTM put near CPR if spot > CPR and > 5-min 200 SMA / as R1 / exit by 3:00 PM / same / same / yes / CLAIM: as R1 / high
- **V2-R3 Wide-CPR conflict rule** / options / Nifty / 0-DTE / price > CPR but 200 SMA above price → sell calls / number not given / exit by 3 PM / wide CPR (width threshold number not given) / CPR width, 200 SMA / partly / CLAIM: price unlikely to cross R1, PDH or 200 SMA / medium
- **V2-R4 Range claim R1–CPR** / other / Nifty / intraday / — / — / — / price between CPR and R1 at 11:00 / daily pivots, intraday bars / yes / CLAIM: low probability of breaking PDH/R1 or CPR that day / medium
- **V2-R5 Narrow CPR trend day** / intraday / Nifty / intraday / narrow CPR + price breaks R1 and PDH → trending (trade direction of break) / number not given / number not given / narrow-CPR threshold number not given / CPR width, PDH / partly / CLAIM: trending day / low
- **V2-R6 Day-after-expiry trend claim** / options / Nifty / intraday / buy options on day after weekly expiry (was Friday) / number not given / number not given / — / daily ranges by weekday relative to expiry / yes / CLAIM: Nifty trends on the day after expiry / medium
- **V2-R7 Non-expiry directional selling** / options / Nifty / intraday / sell call when spot below CPR (put when above, implied) / number not given / exit when spot hits S1 or S2 (R1/R2 for puts) / — / pivots, spot / yes / CLAIM: works but less decay than expiry / medium

**C. Forecasts to track:** none.

**D. Comment:** Clean, fully mechanical filter set (time ≥11:00, CPR side, 5-min 200 SMA side, 1–2 OTM, ₹20–30 premium, exit 3 PM) — very backtestable. Weakness: no pre-3 PM stop-loss defined for a short option; Thursday expiry must be re-mapped to Tuesday.

---

### Video 3: RSI Indicator Trading Strategy (Advanced) | LuxAlgo | JWcX8YA0G3A
Useful: PARTLY

**A. Key points**
1. Classic: RSI >70 overbought, <30 oversold (speaker says this is not the best use).
2. Most important level is 50: clean break above 50 = bullish, below 50 = bearish; retests around 50 act as support/resistance.
3. Bearish divergence: price higher highs, RSI lower highs (bullish mirror implied).
4. Divergences most significant when they form above 70 or below 30.
5. Only consider divergences whose two pivots are ≤14 bars apart (= RSI length); increase length to allow wider divergences.
6. Moving average on RSI: RSI crossing above its MA = buy signal; RSI-MA crossing 50 is more significant than raw RSI crossing 50.

**B. Rules**
- **V3-R1 RSI 50 trend regime** / other (any) / any / any / long bias when RSI(14) cleanly crosses above 50 / number not given / exit on cross below 50 (implied) / "clean" break not defined / OHLC / yes / CLAIM: 50 cross defines trend / medium
- **V3-R2 Filtered RSI divergence** / swing/intraday / any / any / take bearish divergence only if RSI pivot >70 and pivots ≤14 bars apart (bullish: <30, ≤14 bars) / number not given / number not given / — / OHLC, pivot detection / yes / CLAIM: these divergences are most significant / medium
- **V3-R3 RSI-MA cross of 50** / other / any / any / trend signal when MA of RSI crosses 50; buy when RSI crosses above its MA / number not given / number not given / MA length number not given / OHLC / partly / CLAIM: more significant than RSI 50 cross / medium

**C. Forecasts:** none.

**D. Comment:** 14-bar divergence window is a useful testable filter, but tying it to "RSI length" is arbitrary (length is a lookback, not a divergence window). No stops/targets given.

---

### Video 4: (no title) | (no channel) | JunoingZzRw
Useful: YES

**A. Key points**
1. Monthly-expiry positional option structure on Nifty, entered ~9:30 AM; monthly chosen to have time for adjustments.
2. Spot 24,550. Put side: buy 1 put 24,300, sell 2 puts 24,100 (200 pts lower). Call side: buy 1 call 24,900, sell 2 calls 25,100 (200 pts higher). = two 1×2 ratio spreads (credit).
3. Breakevens ≈ 23,838 and 25,362 (later 23,849 / 25,351); transcript says "7800 points below" — actually ~700–712 pts (transcript may be wrong).
4. Margin 2.58 lakh, net credit ≈ ₹4,000 initially.
5. Requirement: the flat ("horizontal line") profit at expiry should be > 1% of margin.
6. Margin reduction: buy 1 far-OTM weekly put (23,600 at ₹9) and 1 far-OTM weekly call (25,600 at ₹2.4) of the nearest weekly (not the one expiring next day) → margin falls to ~1.7 lakh; credit ≈ 2% of margin.
7. Roll the weekly hedges at end of day before their expiry (e.g., 10 Aug EOD for 11 Aug weekly → 18 Aug, then 25 Aug); this reduces net credit slightly. Alternate strikes 23,500/25,500 to keep cost low.
8. Profit target: conservative 1.5–2% of margin → lock or book. Interim P&L: ₹1,490 (<1%), ₹2,388 (1.5%), ₹3,772 (~2%), ₹5,000 (>3%).
9. Adjustments: close the call side when trend leaves it; roll the long put closer "for 1–2 rupees" if needed.
10. Trades in 1 lot; scalable to 4–5 lots.
11. Second demo: auto-rolling short strangle: spot 22,400, sell 22,700 CE + 22,300 PE; broker rule — if spot >22,600 or <22,300, shift whole strangle by 200 pts in that direction; otherwise no action.

**B. Rules**
- **V4-R1 Double 1×2 ratio spread (monthly)** / options / Nifty / positional, monthly expiry / at 9:30 AM: buy 1 put ~250 pts OTM, sell 2 puts 200 pts further; buy 1 call ~350 pts OTM, sell 2 calls 200 pts further (strikes relative to spot 24,550) / number not given (breakevens ~±700–800 pts) / book at 1.5–2% of margin profit / flat-at-expiry profit must be >1% of margin / monthly+weekly option chain, margin calc / yes / CLAIM: ~2% of margin per cycle / high
- **V4-R2 Weekly far-OTM wings for margin** / options / Nifty / weekly roll / buy 1 weekly put ~950 pts OTM and 1 weekly call ~1,050 pts OTM (premium ≤ ~₹9) / — / roll to next weekly at EOD the day before weekly expiry / — / weekly chain, margin / yes / CLAIM: margin 2.58L→1.7L / high
- **V4-R3 Auto-shift strangle** / options / Nifty / positional / sell call +300 and put −100 from spot (example 22,700/22,300 at 22,400) / number not given / shift both legs by 200 pts when spot > 22,600 or < 22,300 / — / spot ticks, option prices / yes / CLAIM: number not given / medium

**C. Forecasts:** none.

**D. Comment:** Unusual: naked 1×2 ratio spreads hedged only with cheap rolling weekly wings — tail risk beyond breakevens is large between hedge rolls; test drawdown on gap days. Strike-distance rules must be normalised (% of spot) to backtest.

---

### Video 5: 1 Rs Option went to 100 Rs, 1 lakh turned to 1 Cr, how to catch such moves | Pivot Call | L-EKsiFs_IQ
Useful: YES

**A. Key points**
1. Zero-to-hero on expiry day: low win rate by design (lottery-like); speaker says so explicitly.
2. Time: late afternoon — after 2:00 PM (2:00–2:30 PM best); 1:30–1:45 mentioned as borderline; midafternoon signals (e.g., 12:30) are traps — skip.
3. Strike: ATM or slightly OTM only, never ITM; premium should be single-digit (<₹10).
4. Down-trending day (price below 20 MA, MA acting as resistance): after 2 PM a candle closes above 20 MA → buy call.
5. Up-trending day (price above 20 MA): after 2 PM a full-body bearish candle closes below 20 MA → buy put.
6. No stop loss — max loss = premium paid.
7. Target: 5×, 10×, 20× (50×–100× possible on OTM with massive move); example holds to 3:30 PM.
8. Examples: 16 May Nifty expiry ~2:15–2:20 PM breakout, Nifty ~300-pt rally, 22,100 CE ₹25–26 → ₹320 (closed ₹304); 30 Apr FinNifty expiry ~2:30 PM put ₹15–16 → ₹158.
9. ATM: higher win rate but 5–20×; OTM: lower win rate but 50–100× possible ("gamma blast").
10. Speaker says it applies on trending day or sideways days (transcript).

**B. Rules**
- **V5-R1 Expiry late-day 20-MA reversal (call)** / options / Nifty (also other index expiries) / expiry day, chart timeframe number not given (likely 5-min) / after 2:00 PM on a down-trending day, first candle closing above 20 MA → buy ATM/slightly OTM call, premium <₹10 / none (premium is max loss) / 5×/10×/20× or hold to 3:30 PM / skip signals before ~2:00 PM / spot intraday bars, 20 MA, option 1-min prices / yes / CLAIM: low win rate, occasional 10–100× / high
- **V5-R2 Expiry late-day 20-MA reversal (put)** / options / Nifty / expiry day / after 2:00 PM on an up-trending day, full-body bearish candle closing below 20 MA → buy ATM/slightly OTM put <₹10 / none / 5×–20× or 3:30 PM / — / same / yes / CLAIM: same / high
- **V5-R3 Strike-choice claim** / options / index / expiry / — / — / — / ATM vs OTM / historical option data / yes / CLAIM: ATM higher win rate 5–20×; OTM lower win rate up to 50–100× / medium

**C. Forecasts:** none.

**D. Comment:** Fully mechanical and cheap to backtest; the right metric is expectancy, not win rate. Contradiction: rule says premium <₹10 but both examples entered at ₹15–26. "Trending day" not defined numerically; FinNifty weekly no longer exists.

---

### Video 6: How to Find the Strongest Stocks Using a Breakout Trading Strategy | Dhan | Lb4my07g0Wc
Useful: PARTLY

**A. Key points**
1. Find sideways consolidation (no higher highs or lower lows) with clear resistance and support; any timeframe (daily, 4-hour, 15-min mentioned).
2. Consolidation examples: 1 month; several months within 10–15% range; another 7–8% range.
3. Valid shapes: rectangle, ascending triangle (flat top, higher lows), pennant, flag → accumulation.
4. Not only 52-week-high stocks: setups can be ~20% above 52-week low, mid-range, or near highs.
5. Volume dries up in consolidation and rises on breakout.
6. Entry: after the close of the first strong momentum candle (long green) that breaks resistance; alternative: wait for pullback retest of old resistance.
7. Stop: just below resistance or below latest swing low.
8. Three outcomes after breakout: continuation, pullback-retest (re-entry), false breakout back into range.
9. Examples: 660–720 range → breakout above 720 → 1,400 (~100%); 1,150–1,280 range → breakdown below 1,150 → 650.
10. Same concept usable for F&O and breakdowns (short).

**B. Rules**
- **V6-R1 Consolidation breakout (long)** / swing/positional / NSE stocks / daily (also 4H, 15m) / buy after close of first strong green candle closing above resistance of a range of 7–15% width / just below resistance or latest swing low / number not given / volume dry-up in base, volume rise on breakout; pattern = rectangle/asc. triangle/flag/pennant / daily OHLCV / partly (needs objective "strong candle" & range rules) / CLAIM: explosive moves, e.g. 100% / medium
- **V6-R2 Breakout pullback entry** / swing / stocks / daily / buy on retest of broken resistance / below resistance or swing low / number not given / prior valid breakout / OHLCV / partly / CLAIM: re-entry opportunity / medium
- **V6-R3 Range breakdown (short)** / swing/futures / stocks / daily / short after close below range support / above support (implied) / number not given / mirror of R1 / OHLCV / partly / CLAIM: example 1,150→650 / medium

**C. Forecasts:** none.

**D. Comment:** Standard base-breakout; useful filters are range width 7–15% and volume dry-up, but no numbers for volume ratio, candle size, or target. Examples are cherry-picked winners.

---

### Video 7: Stop Losing in Intraday Trading | Try this Secret Setup #OptionBuying | AbhishekXTrades | MEO2rZQkczM
Useful: YES

**A. Key points**
1. Claim (attributed to SEBI): 88 of 100 individuals lose in F&O option buying.
2. Timeframe 5-min (1-min too fast, 15-min too late); apply indicators to the index/spot chart, not the option premium chart.
3. Three indicators: Supertrend (trend), RSI (momentum), ADX (strength). Settings for Supertrend/RSI/ADX lengths: number not given.
4. Bullish: price above Supertrend (green) + RSI crosses above 50 from below + ADX > 20.
5. Bearish: price below Supertrend (red) + RSI crosses below 50 + ADX > 20.
6. ADX < 20 = sideways → no trade (rejected examples at ADX 17 or 19; accepted at 23).
7. Trigger candle = candle where all three align; long entry on break of its high (put entry on break of its low).
8. Stop = other end of trigger candle; target 1:2; at 1:1 move stop to breakeven (exit if it returns to BE).
9. Only call trades on a bullish day, only puts on a bearish day.
10. Example stops: 33 pts; warning not to let 18-pt stop become 180-pt.
11. RSI already above 70 at signal noted as a caution (rule unclear).

**B. Rules**
- **V7-R1 Supertrend+RSI50+ADX20 long** / intraday options / Nifty/BankNifty (spot chart) / 5-min / when close > Supertrend, RSI crosses above 50, ADX > 20 on same candle → buy ATM call (strike number not given) on break of trigger candle high / trigger candle low (spot) / target 2R; stop to BE at 1R / ADX ≥ 20; indicator settings number not given / 5-min spot OHLC, option prices / yes / CLAIM: avoids sideways losses / high
- **V7-R2 Supertrend+RSI50+ADX20 short** / intraday options / index / 5-min / close < Supertrend, RSI crosses below 50, ADX > 20 → buy put on break of trigger candle low / trigger candle high / 2R; BE at 1R / same / same / yes / CLAIM: same / high
- **V7-R3 ADX<20 no-trade filter** / intraday / index / 5-min / skip all buying signals when ADX < 20 / — / — / — / ADX / yes / CLAIM: most buyer losses come in sideways markets / high

**C. Forecasts:** none.

**D. Comment:** Fully mechanical; strong candidate for a backtest. Weakness: Supertrend/ADX/RSI parameters not stated (assume 10,3 / 14 / 14 and test sensitivity); spot-based R:R ≠ option R:R after theta.

---

### Video 8: Short Strangle Strategy in Hindi | Option Selling Rules + Adjustment | Nifty | Theta Gainers | NqlaqMvPjO8
Useful: YES

**A. Key points**
1. Monthly Nifty short strangle; entry window 45–50 DTE (examples at 35 DTE and 43 DTE).
2. Strike selection: sell call and put each at ~₹100 premium (alternative: 16–20 delta).
3. Credit ≈ ₹200 × lot ≈ ₹12,000–13,000; ≈ 7–8% of margin (10% sometimes; 18–20% when IV high).
4. Margin per lot ≈ ₹1.6–2.2 lakh; POP shown 71–80%.
5. Profit target = full credit (~₹13,000); loss limit = same amount (~₹13,000) (1:1).
6. Adjustment trigger: when the position is down 10% of credit (≈ ₹1,300–1,500); rule-wise adjust only after 10–15% loss.
7. Adjustment: book the profitable leg and re-sell it at premium equal to the threatened leg (e.g., ₹166/167). Can move at most until it becomes a straddle (call strike cannot cross put strike). Check "3×" premium imbalance (exact rule unclear).
8. Do not adjust at 3:00 PM — wait to next day; give 5–30 min for decisions.
9. Straddle comparison: book straddles at 50% of credit.
10. Example: SL hit at ~₹14,000 loss and closed; continuing would have hurt more.
11. Capital: deploy only ~35% of capital as margin (1 lot ≈ ₹5 lakh capital); return ≈ 2–4% monthly; don't aim higher.
12. VaR: worst-day loss should be 10–15% of capital, never above 15% (one lot on 1.7L could lose ~30–40% on a very bad day).
13. Expected result example: ₹13,000 on ~₹4 lakh ≈ 3.5%.

**B. Rules**
- **V8-R1 Monthly ₹100/₹100 strangle** / options / Nifty / positional, 35–50 DTE / sell monthly call and put each ~₹100 premium (or 16–20 delta) / total loss = credit received (~₹13,000) / take profit at full credit (expiry) / margin ≤35% of capital / monthly option chain EOD/intraday, IV / yes / CLAIM: POP 71–80%, 2–4% monthly on capital / high
- **V8-R2 10% adjustment** / options / Nifty / positional / when MTM loss ≥10–15% of initial credit, close the profitable leg and re-sell at premium equal to the losing leg / limit: legs may converge to straddle, not invert / continue to R1 exit / not at 3 PM; next day / intraday chain / yes / CLAIM: keeps strangle balanced / medium
- **V8-R3 Capital/VaR sizing** / options / any short-option / — / size so margin ≈35% of capital and worst-day loss ≤15% (target 10–15%) of capital / — / — / — / historical worst-day moves / yes / CLAIM: survives bad days / high

**C. Forecasts:** none.

**D. Comment:** Concrete numbers throughout (DTE, ₹100 premium, 10% trigger, 1× credit stop, 35% deployment, 15% VaR). Weakness: a 1:1 stop with ~70% POP still needs a test; frequent 10% adjustments on ₹13k credit means many whipsaws.

---

### Video 9: He CRACKED Option Buying | Ft. DD Nifty | Upsurge Club | NzqslNnAGiw
Useful: YES

**A. Key points**
1. Claims (attributed to SEBI): 93% of F&O traders are option buyers; 90% lose.
2. Retail mistakes: buying against trend (calls in downtrend), entering after market already moved 1%, selling at RSI>70.
3. Four conditions for call buy: Supertrend green (trend), RSI > 70 (momentum — buy strength, not fade), candle close above R1 (structure), candle close above upper Bollinger Band (entry "super candle"; 2 SD — only ~5% of candles qualify).
4. Exit: Supertrend flips (green→red) — acts as trailing stop.
5. Timeframe: 5-min; also works on 3-min, 15, 30, 60-min.
6. Strike: option with premium ≈ ₹250 (≈1% of underlying), not ATM.
7. Position size: ₹50,000 per lot (₹1 lakh → 2 lots); same capital reused for puts because calls and puts won't trigger together. (Elsewhere "one lot ≈ ₹80,000" — inconsistent.)
8. Claims: win rate 40–45%; profitable days 40–45%; started with ₹10 lakh; "74%" figure (context unclear).
9. Retail exits too early (400 → 440 while move went to 1,000).
10. Put side: mirror implied (below Supertrend, below S1/lower BB, RSI threshold number not given).
11. Mentions Supertrend-only system = 75 candles/day on 5-min, 18,750/year (impractical manually).

**B. Rules**
- **V9-R1 4-condition momentum call buy** / intraday options / Nifty / 5-min (3–60 min ok) / buy call with ~₹250 premium (≈1% of spot) when candle closes above R1 AND above upper BB(20?,2) AND RSI(14?) > 70 AND Supertrend green / Supertrend flip / Supertrend flip (trailing) / BB length & Supertrend settings number not given / 5-min spot OHLC, daily pivots, option prices / yes / CLAIM: 40–45% win rate, large winners / high
- **V9-R2 Mirror put buy** / intraday options / Nifty / 5-min / close below S1 (implied) AND below lower BB AND RSI < 30 (implied) AND Supertrend red / Supertrend flip / Supertrend flip / mirror thresholds not stated (number not given) / same / partly / CLAIM: same / medium
- **V9-R3 ₹50k per lot sizing** / options / Nifty / — / allocate ₹50,000 capital per lot; shared between call and put signals / — / — / — / — / yes / CLAIM: sustainable sizing / medium

**C. Forecasts:** none.

**D. Comment:** Counter-intuitive "buy RSI>70 + above upper BB" breakout-momentum with trailing Supertrend — fully testable. ₹250 premium ≈ ITM-ish strike, reduces theta pain. Sizing numbers inconsistent (₹50k vs ₹80k).

---

### Video 10: Option Buying Masterclass | How to Capture Large Market Moves | Chart Padhna Sikho | OXil5oj4oBk
Useful: PARTLY

**A. Key points**
1. Options are zero-sum (buyer vs seller); straddle = sell same strike CE+PE; strangle = different strikes; "9:20 straddle" common among sellers.
2. Setup is read on the option premium chart, not spot (spot breakout may be tiny).
3. Open ATM call and ATM put premium charts, 5-min.
4. Mark the high of each premium in the first 30 min (speaker says until 10:00 AM).
5. Buy the option whose premium breaks its first-30-min high (sellers' stops trigger → short-covering spike).
6. Best when the high is broken within ~1–1.5 hours of being made; late breaks (after 2:00–2:30 PM or 3–4 hours later) give weak moves due to decay.
7. Target: small, 15–20 premium points; example move 60 points; claim 23% (₹1 lakh → ₹23,000).
8. Example: 23,350 CE (9 June expiry).

**B. Rules**
- **V10-R1 Premium first-30-min high breakout** / intraday options / Nifty / 5-min premium chart / buy ATM CE or PE when its premium breaks its own high made in first 30 min (to ~10:00) / number not given / target 15–20 premium points / break must occur within ~1–1.5 h of the high (by ~11:00–11:30); skip late breaks / 5-min option OHLC for ATM strikes / yes / CLAIM: sellers panic → big move; example 23% / medium

**C. Forecasts:** none.

**D. Comment:** Simple and testable on premium data; the time-to-break filter is the unusual bit. No stop given; "ATM" at 9:15 vs at signal time ambiguous; 9:15+30 min = 9:45, not 10:00.

---

### Video 11: Best option selling strategy for regular income | Covered call strategy | Anant Ladha | Oot759q7d1Q
Useful: PARTLY

**A. Key points**
1. Covered call = own the stock (1 lot) + sell OTM call at your target price, monthly.
2. Use on quality large-caps bought near support.
3. Example SBI: buy ~₹500 (transcript garbled), target ₹550, sell 550 CE for ~₹10; lot size stated 1,500 (transcript first said 5,000 — transcript may be wrong) → ₹15,000/month income.
4. Scenarios: target hit → sell stock, buy back call. Up but below target → hold, call expires, sell next month's call (roll; may raise strike). Flat → roll. Down but above stop → hold and roll; premium lowers cost. Stop hit (e.g., ₹470 or ₹440 — numbers garbled) → exit stock; loss reduced by premium.
5. Speaker claims using this ≥50% of the time.
6. Limitation acknowledged: caps upside if stock jumps quickly.

**B. Rules**
- **V11-R1 Monthly covered call at target** / investing/options / NSE F&O large-cap stocks / monthly / own 1 lot bought near support; sell monthly OTM call at target strike (~10% OTM in example) / stock stop-loss level (number not given precisely) / at target: sell stock + buy call; else roll monthly / quality large-cap at support / monthly chain, stock prices, lot sizes / yes / CLAIM: ~2% monthly premium income (₹10 on ₹500) / medium

**C. Forecasts:** none.

**D. Comment:** Textbook covered call; the only specific element is "strike = your price target". Needs full lot (large capital); transcript numbers heavily garbled.

---

### Video 12: Where Do BIG PLAYERS Enter? | Smart Money Secrets Revealed | Cognitive Trader | RV3xArNxO6M
Useful: PARTLY

**A. Key points**
1. Stops cluster below support and above resistance = liquidity targeted by big players.
2. Bullish trap pattern: price breaks support with big red candle, triggers stops, then reclaims support within minutes/hours/few candles and rallies.
3. Bearish mirror: break above resistance, then failure.
4. Smart-money entry zones: order block, demand zone, reversal area after liquidity grab ("liquidity gap").
5. No numbers given anywhere.

**B. Rules**
- **V12-R1 Liquidity sweep reclaim** / intraday/swing / any / any / buy when price breaks below multi-day support then closes back above it within a few candles / number not given (logical: below sweep low) / number not given / support tested over "several days" / OHLC / partly / CLAIM: big players enter after stops are swept / low

**C. Forecasts:** none.

**D. Comment:** Qualitative SMC narrative; to test, define "reclaim within N bars" and sweep depth. Nothing numeric.

---

### Video 13: Why Option Sellers Still Lose Money (Even With a Good Strategy) | The Trading Scholar | ThPwDqT4cXA
Useful: YES

**A. Key points**
1. Position sizing by max loss: max loss of a structure, if realised, should be <5–6% of the capital allocated (aggressive limit <10%); >10% = gambling.
2. Example Reliance bear call credit spread: sell 1420 CE / buy 1440 CE, monthly (skip expiry with 4 days left). Max profit ~₹3,100–3,150, max loss ~₹6,850, margin ~₹42,000 → max loss 16% (too high). Allocate ₹1 lakh per lot → max loss 6.8%, max profit 3.1%.
3. Portfolio view: ₹20 lakh of ₹50 lakh to this strategy (20 lots); worst case ~₹1.4 lakh = 7% of allocation, <3% of portfolio.
4. Debit spread example: allocate ₹1 lakh per lot → max loss 3.8%, max profit 6.2%; exit if underlying falls ~1% (~15 pts at 1,375) for ~₹5–7k loss; on gap-down adjust (convert to flat structure) to cut ~₹38k worst loss to ₹8–10k (lot count inconsistent — transcript may be wrong).
5. Naked option buying with full capital = risk of 100% loss on a circuit day.
6. Only take as much quantity as needed for monthly target.
7. Second rule: adjustments + hard stop loss (transcript cut off).
8. Claims: 10 years positional selling; max drawdown 6–6.5% (March 2023); VIX ~85 in 2020; "Reliance strategy no loss in 12 months"; lower circuit April 2025 and upper circuit Feb 2026 (April 2025 market-wide lower circuit looks wrong — big fall but no index circuit; Feb 2026 unverified).

**B. Rules**
- **V13-R1 Max-loss sizing rule** / options / any defined-risk structure / positional / choose lots so that structure max loss ≤5–6% of allocated capital (≤10% aggressive) / structure max loss / — / — / payoff calc / yes / CLAIM: keeps drawdown ~6.5% max / high
- **V13-R2 Reliance monthly bear call spread** / options / Reliance stock options / monthly / sell OTM call (1420) buy next strike (1440) for ~₹3,100 credit, ₹1 lakh capital per lot / number not given (adjust/hard SL rule cut off) / expiry / skip expiry with ≤4 days left / stock chain / partly / CLAIM: no loss in 12 months / medium
- **V13-R3 Debit-spread 1% underlying stop** / options / stock options / monthly / bull call debit spread, ₹1 lakh per lot / exit if underlying falls 1% from entry / number not given / — / stock prices, chain / yes / CLAIM: loss ~₹5–7k vs ₹38k worst / medium

**C. Forecasts:** none.

**D. Comment:** Strong, simple risk rule (size by max loss as % of capital). Performance claims unverified; some event claims look wrong (April 2025 lower circuit).

---

## 1. Top 10 most promising rules
1. **V2-R1/R2 Expiry-day directional selling (≥11:00, CPR + 5-min 200 SMA, 1–2 OTM ₹20–30, exit 3 PM)** — fully mechanical, clear filters, matches known 0-DTE decay edge.
2. **V7-R1/R2 Supertrend + RSI-50 cross + ADX>20, 5-min, 2R with BE at 1R** — complete entry/stop/target, easy to code.
3. **V9-R1 4-condition momentum (R1 + upper BB + RSI>70 + Supertrend), ₹250 premium, Supertrend trail** — counter-consensus momentum rule with trailing exit; testable.
4. **V5-R1/R2 Expiry after-2 PM 20-MA reversal zero-hero** — cheap capped-risk lottery; expectancy is directly measurable.
5. **V8-R1 Monthly ₹100/₹100 strangle, 35–50 DTE, stop = 1× credit** — concrete numbers, long history available to test.
6. **V13-R1 Max-loss ≤5–6% of allocated capital sizing** — universal risk rule that applies to every selling structure here.
7. **V10-R1 Premium first-30-min high breakout within 1–1.5 h** — simple, uses premium data, unusual time filter.
8. **V4-R1/R2 Double 1×2 ratio + rolling weekly wings** — novel margin-efficient structure; needs tail-risk test.
9. **V1-R4 Gap-size base rate (200–300 pts claim)** — quick to verify and decides whether V1-R1 has any edge.
10. **V3-R2 Divergence only >70/<30 and pivots ≤14 bars apart** — sharp filter that reduces divergence noise; easy to test.

## 2. CSV

```csv
packet,video_id,title,rule,type,market,timeframe,entry,stop,exit,conditions,data_needed,testable,claim,clarity
Packet_2026-12-03_07,IKuQYg0jcO0,"BTST Option Trading Strategy in Stock Market Trading","V1-R1 Close-to-open long straddle/strangle",options,"BankNifty, Nifty","overnight 15:00 to next open","Buy ATM call + put equal rupee amount (~Rs5000 each) 15:00-15:30","number not given","Sell both shortly after next open (time number not given)","Expect big gap (claim 200-300 pts)","1-min option prices 15:00-15:30 and 9:15-9:30, spot gaps",yes,"Profit on big gap either way; loss only on flat open",medium
Packet_2026-12-03_07,IKuQYg0jcO0,"BTST Option Trading Strategy in Stock Market Trading","V1-R2 Directional BTST option",options,index,overnight,"Buy call (gap-up view) or put (gap-down view) 15:00-15:30","number not given","Sell at open when up 30-40%","Gap-direction method not given","Option prices, gaps",partly,"+30-40% if right, -40-50% if wrong",low
Packet_2026-12-03_07,IKuQYg0jcO0,"BTST Option Trading Strategy in Stock Market Trading","V1-R3 Stock BTST basket",swing,"NSE cash stocks","daily, overnight","Buy 5-7 high-momentum high-volume stocks equal rupee amount 15:00-15:30","number not given","Sell next morning","Volume and price rising into close","Intraday stock bars, volume",yes,"Higher next-day gain odds",medium
Packet_2026-12-03_07,IKuQYg0jcO0,"BTST Option Trading Strategy in Stock Market Trading","V1-R4 Gap-size base rate",other,"BankNifty, Nifty",daily,"n/a","n/a","n/a","n/a","Daily open vs prior close",yes,"Most days gap 200-300 pts; 10-20 pt gaps rare",high
Packet_2026-12-03_07,IbQrxkF0ftg,"Biggest Breakout on Expiry | Nifty Expiry | Options Strategy","V2-R1 Expiry directional call selling",options,"Nifty, Sensex","0-DTE intraday, 5-min","At ~11:00 sell 1-2 OTM call premium Rs20-30 if spot below CPR and below 5-min 200 SMA","number not given before 15:00; after 15:00 only options <Rs10 with SL Rs15-20","Exit by 15:00 or spot at S1/S2","No trades before 10:30-11:00; one side only","5-min spot, daily CPR/pivots, option chain",yes,"0.5-1% of capital per day",high
Packet_2026-12-03_07,IbQrxkF0ftg,"Biggest Breakout on Expiry | Nifty Expiry | Options Strategy","V2-R2 Expiry directional put selling",options,"Nifty, Sensex","0-DTE intraday, 5-min","At ~11:00 sell 1-2 OTM put near CPR if spot above CPR and above 5-min 200 SMA","as V2-R1","Exit by 15:00","No trades before 10:30-11:00","5-min spot, CPR, option chain",yes,"0.5-1% of capital per day",high
Packet_2026-12-03_07,IbQrxkF0ftg,"Biggest Breakout on Expiry | Nifty Expiry | Options Strategy","V2-R3 Wide CPR conflict -> sell calls",options,Nifty,"0-DTE, 5-min","Price above CPR but 200 SMA above price -> sell calls","number not given","Exit by 15:00","Wide CPR (width threshold number not given)","CPR width, 200 SMA",partly,"Price unlikely to cross R1/PDH/200 SMA",medium
Packet_2026-12-03_07,IbQrxkF0ftg,"Biggest Breakout on Expiry | Nifty Expiry | Options Strategy","V2-R4 R1-CPR range claim",other,Nifty,intraday,"n/a","n/a","n/a","Price between CPR and R1 at 11:00","Daily pivots, intraday bars",yes,"Low probability of breaking PDH/R1 or CPR",medium
Packet_2026-12-03_07,IbQrxkF0ftg,"Biggest Breakout on Expiry | Nifty Expiry | Options Strategy","V2-R5 Narrow CPR trend day",intraday,Nifty,intraday,"Narrow CPR + break of R1 and PDH -> trade breakout direction","number not given","number not given","Narrow CPR threshold number not given","CPR width, PDH",partly,"Trending day",low
Packet_2026-12-03_07,IbQrxkF0ftg,"Biggest Breakout on Expiry | Nifty Expiry | Options Strategy","V2-R6 Day-after-expiry buying",options,Nifty,intraday,"Buy options on day after weekly expiry","number not given","number not given","Remap Thursday/Friday to current expiry calendar","Daily ranges by weekday vs expiry",yes,"Nifty trends on day after expiry",medium
Packet_2026-12-03_07,IbQrxkF0ftg,"Biggest Breakout on Expiry | Nifty Expiry | Options Strategy","V2-R7 Non-expiry directional selling",options,Nifty,intraday,"Sell call when spot below CPR (put when above)","number not given","Exit when spot reaches S1 or S2","n/a","Pivots, spot, option prices",yes,"Works but less decay than expiry",medium
Packet_2026-12-03_07,JWcX8YA0G3A,"RSI Indicator Trading Strategy (Advanced)","V3-R1 RSI 50 trend regime",other,any,any,"Long bias on clean RSI(14) cross above 50","number not given","Cross below 50 (implied)","Clean break not defined","OHLC",yes,"50 cross defines trend",medium
Packet_2026-12-03_07,JWcX8YA0G3A,"RSI Indicator Trading Strategy (Advanced)","V3-R2 Filtered RSI divergence",swing,any,any,"Bearish divergence with RSI pivot >70 and pivots <=14 bars apart (bullish <30)","number not given","number not given","n/a","OHLC, pivot detection",yes,"These divergences are most significant",medium
Packet_2026-12-03_07,JWcX8YA0G3A,"RSI Indicator Trading Strategy (Advanced)","V3-R3 RSI-MA cross",other,any,any,"Buy when RSI crosses above its MA; trend when RSI-MA crosses 50","number not given","number not given","MA length number not given","OHLC",partly,"More significant than raw RSI 50 cross",medium
Packet_2026-12-03_07,JunoingZzRw,"(no title)","V4-R1 Double 1x2 ratio spread monthly",options,Nifty,"positional, monthly","9:30 AM spot 24550: buy 1 PE 24300 sell 2 PE 24100; buy 1 CE 24900 sell 2 CE 25100","number not given (breakevens ~23838/25362)","Book at 1.5-2% of margin","Flat-at-expiry profit >1% of margin","Monthly+weekly chain, margin calc",yes,"~2% of margin per cycle",high
Packet_2026-12-03_07,JunoingZzRw,"(no title)","V4-R2 Rolling weekly far-OTM wings",options,Nifty,"weekly roll","Buy 1 weekly PE ~950 pts OTM (23600 at Rs9) and 1 weekly CE ~1050 pts OTM (25600 at Rs2.4)","n/a","Roll to next weekly at EOD day before weekly expiry","n/a","Weekly chain, margin",yes,"Margin 2.58L -> 1.7L",high
Packet_2026-12-03_07,JunoingZzRw,"(no title)","V4-R3 Auto-shift strangle",options,Nifty,positional,"Sell 22700 CE and 22300 PE at spot 22400","number not given","Shift both legs 200 pts when spot >22600 or <22300","n/a","Spot ticks, option prices",yes,"number not given",medium
Packet_2026-12-03_07,L-EKsiFs_IQ,"1 Rs Option went to 100 Rs, 1 lakh turned to 1 Cr","V5-R1 Expiry late-day 20-MA reversal call",options,Nifty,"expiry day, chart timeframe number not given","After 14:00 on down-trend day first candle close above 20 MA -> buy ATM/slightly OTM call premium <Rs10","None (premium = max loss)","5x/10x/20x or hold to 15:30","Skip signals before ~14:00","Spot intraday bars, 20 MA, option prices",yes,"Low win rate, occasional 10-100x",high
Packet_2026-12-03_07,L-EKsiFs_IQ,"1 Rs Option went to 100 Rs, 1 lakh turned to 1 Cr","V5-R2 Expiry late-day 20-MA reversal put",options,Nifty,"expiry day","After 14:00 on up-trend day full-body bearish candle close below 20 MA -> buy ATM/slightly OTM put <Rs10","None","5x-20x or 15:30","Skip signals before ~14:00","Spot bars, 20 MA, option prices",yes,"Low win rate, occasional 10-100x",high
Packet_2026-12-03_07,L-EKsiFs_IQ,"1 Rs Option went to 100 Rs, 1 lakh turned to 1 Cr","V5-R3 ATM vs OTM strike claim",options,index,expiry,"n/a","n/a","n/a","ATM vs OTM","Historical option data",yes,"ATM higher win rate 5-20x; OTM lower win rate up to 50-100x",medium
Packet_2026-12-03_07,Lb4my07g0Wc,"How to Find the Strongest Stocks Using a Breakout Trading Strategy","V6-R1 Consolidation breakout long",swing,"NSE stocks","daily (also 4H, 15m)","Buy after close of first strong green candle above resistance of 7-15% range","Just below resistance or latest swing low","number not given","Volume dry-up in base, rise on breakout; rectangle/asc triangle/flag/pennant","Daily OHLCV",partly,"Explosive moves e.g. 100%",medium
Packet_2026-12-03_07,Lb4my07g0Wc,"How to Find the Strongest Stocks Using a Breakout Trading Strategy","V6-R2 Breakout pullback entry",swing,stocks,daily,"Buy on retest of broken resistance","Below resistance or swing low","number not given","Prior valid breakout","OHLCV",partly,"Re-entry opportunity",medium
Packet_2026-12-03_07,Lb4my07g0Wc,"How to Find the Strongest Stocks Using a Breakout Trading Strategy","V6-R3 Range breakdown short",swing,stocks,daily,"Short after close below range support","Above support (implied)","number not given","Mirror of V6-R1","OHLCV",partly,"Example 1150 -> 650",medium
Packet_2026-12-03_07,MEO2rZQkczM,"Stop Losing in Intraday Trading | Try this Secret Setup","V7-R1 Supertrend+RSI50+ADX20 long",intraday,"Nifty/BankNifty spot chart",5-min,"Close above Supertrend + RSI crosses above 50 + ADX>20 -> buy call on break of trigger candle high","Trigger candle low","Target 2R; move SL to BE at 1R","Indicator settings number not given","5-min spot OHLC, option prices",yes,"Avoids sideways losses",high
Packet_2026-12-03_07,MEO2rZQkczM,"Stop Losing in Intraday Trading | Try this Secret Setup","V7-R2 Supertrend+RSI50+ADX20 short",intraday,"Nifty/BankNifty spot chart",5-min,"Close below Supertrend + RSI crosses below 50 + ADX>20 -> buy put on break of trigger candle low","Trigger candle high","Target 2R; BE at 1R","Indicator settings number not given","5-min spot OHLC, option prices",yes,"Avoids sideways losses",high
Packet_2026-12-03_07,MEO2rZQkczM,"Stop Losing in Intraday Trading | Try this Secret Setup","V7-R3 ADX<20 no-trade filter",intraday,index,5-min,"Skip buying signals when ADX<20","n/a","n/a","n/a","ADX",yes,"Most buyer losses come in sideways markets",high
Packet_2026-12-03_07,NqlaqMvPjO8,"Short Strangle Strategy in Hindi | Option Selling Rules + Adjustment","V8-R1 Monthly Rs100/Rs100 strangle",options,Nifty,"positional 35-50 DTE","Sell monthly call and put each ~Rs100 premium (or 16-20 delta)","Total loss = credit received (~Rs13000)","Take profit at full credit","Margin <=35% of capital","Monthly option chain, IV",yes,"POP 71-80%; 2-4% monthly on capital",high
Packet_2026-12-03_07,NqlaqMvPjO8,"Short Strangle Strategy in Hindi | Option Selling Rules + Adjustment","V8-R2 10% loss adjustment",options,Nifty,positional,"At MTM loss >=10-15% of credit close profitable leg and re-sell at premium equal to losing leg","Legs may converge to straddle not invert","Continue to V8-R1 exit","Do not adjust at 15:00; wait next day","Intraday chain",yes,"Keeps strangle balanced",medium
Packet_2026-12-03_07,NqlaqMvPjO8,"Short Strangle Strategy in Hindi | Option Selling Rules + Adjustment","V8-R3 Capital/VaR sizing",options,"any short option",n/a,"Margin ~35% of capital; worst-day loss <=15% of capital","n/a","n/a","n/a","Historical worst-day moves",yes,"Survives bad days",high
Packet_2026-12-03_07,NzqslNnAGiw,"He CRACKED Option Buying | Ft. DD Nifty","V9-R1 4-condition momentum call buy",intraday,Nifty,"5-min (3-60 min)","Buy call ~Rs250 premium (~1% of spot) when close above R1 and upper BB(2SD) and RSI>70 and Supertrend green","Supertrend flip","Supertrend flip (trailing)","BB length and Supertrend settings number not given","5-min spot, daily pivots, option prices",yes,"40-45% win rate with large winners",high
Packet_2026-12-03_07,NzqslNnAGiw,"He CRACKED Option Buying | Ft. DD Nifty","V9-R2 Mirror put buy",intraday,Nifty,5-min,"Close below S1 and lower BB and RSI<30 (implied) and Supertrend red","Supertrend flip","Supertrend flip","Mirror thresholds not stated","5-min spot, pivots, option prices",partly,"40-45% win rate",medium
Packet_2026-12-03_07,NzqslNnAGiw,"He CRACKED Option Buying | Ft. DD Nifty","V9-R3 Rs50k per lot sizing",options,Nifty,n/a,"Allocate Rs50000 per lot shared by call and put signals","n/a","n/a","n/a","n/a",yes,"Sustainable sizing",medium
Packet_2026-12-03_07,OXil5oj4oBk,"Option Buying Masterclass | How to Capture Large Market Moves","V10-R1 Premium first-30-min high breakout",intraday,Nifty,"5-min premium chart","Buy ATM CE or PE when premium breaks its own first-30-min high (to ~10:00)","number not given","Target 15-20 premium points","Break within ~1-1.5 h of the high; skip late breaks","5-min ATM option OHLC",yes,"Sellers panic -> big move; example 23%",medium
Packet_2026-12-03_07,Oot759q7d1Q,"Best option selling strategy for regular income | Covered call strategy","V11-R1 Monthly covered call at target",investing,"NSE F&O large-cap stocks",monthly,"Own 1 lot bought near support; sell monthly OTM call at target strike (~10% OTM)","Stock stop-loss level (number not given)","At target sell stock + buy back call; else roll monthly","Quality large-cap at support","Monthly chain, stock prices, lot sizes",yes,"~2% monthly premium income",medium
Packet_2026-12-03_07,RV3xArNxO6M,"Where Do BIG PLAYERS Enter? | Smart Money Secrets Revealed","V12-R1 Liquidity sweep reclaim",intraday,any,any,"Buy when price breaks below multi-day support then closes back above within a few candles","number not given","number not given","Support held several days","OHLC",partly,"Big players enter after stops swept",low
Packet_2026-12-03_07,ThPwDqT4cXA,"Why Option Sellers Still Lose Money (Even With a Good Strategy)","V13-R1 Max-loss sizing",options,"any defined-risk structure",positional,"Size lots so structure max loss <=5-6% of allocated capital (<=10% aggressive)","Structure max loss","n/a","n/a","Payoff calc",yes,"Keeps drawdown ~6.5% max",high
Packet_2026-12-03_07,ThPwDqT4cXA,"Why Option Sellers Still Lose Money (Even With a Good Strategy)","V13-R2 Reliance monthly bear call spread",options,"Reliance stock options",monthly,"Sell 1420 CE buy 1440 CE (~Rs3100 credit), Rs1 lakh capital per lot","number not given","Expiry","Skip expiry with <=4 days left","Stock option chain",partly,"No loss in 12 months",medium
Packet_2026-12-03_07,ThPwDqT4cXA,"Why Option Sellers Still Lose Money (Even With a Good Strategy)","V13-R3 Debit spread 1% underlying stop",options,"stock options",monthly,"Bull call debit spread, Rs1 lakh per lot","Exit if underlying falls 1% from entry","number not given","n/a","Stock prices, chain",yes,"Loss ~Rs5-7k vs Rs38k worst",medium
```

ALL VIDEOS DONE: 13
