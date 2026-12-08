# Packet_2026-12-03_18 — Answer

All 7 videos are about one topic: reading the NSE option chain (OI, change in OI, strike PCR) for intraday index trading. They disagree on how to read it. V1, V4 and V7 use the usual reading (put OI = support, call OI = resistance). V2 says price is pulled toward the biggest OI strike. V5 trades against the crowd, and V3 weighs OI by which way the premium moves. That disagreement is the most useful thing to test. One dataset of intraday option-chain snapshots (Nifty/BankNifty, every 3–5 min, with OI, change in OI, LTP and spot) can test almost every rule below.

General data notes:
- NSE moved Nifty weekly and monthly expiry to **Tuesday** (from Sept 2025). V5 confirms this: Nifty on Tuesday, Sensex on Thursday. V3 (2022) says last Thursday, which is now out of date.
- Nifty lot size: V5 says 75 and V6 says 65. Use the lot size in force on each trade date when converting quantity to contracts.
- NSE's option chain shows OI in contracts. Some platforms show quantity (shares). Make the units consistent before comparing.

---

### Video 1: Intraday Trading में Open Interest का Practical Use कैसे करें | Option Chain | SAGAR SINHA | Sagar Sinha | chGE1IpB5pE
Useful: PARTLY

**A. Key points**
1. Call OI build-up at a strike = resistance (higher chance price falls from there). Put OI build-up = support (higher chance price bounces).
2. The highest call-OI strike is the strongest resistance and the highest put-OI strike is the strongest support. **But for intraday**, only look at the strikes within ±2 strikes of the current price.
3. Nifty example: the ±2 strike window ≈ ±100 points (50-pt strikes). The speaker also says "200 points", which is inconsistent. For BankNifty the window is wider (number not given).
4. The default NSE option chain shows weekly-expiry data. An intraday trader should ignore the far strikes, even if they hold the biggest OI.
5. Worked example: CMP "2150" (most likely 21,050, transcript may be wrong). The largest call OI is 149,000 at 21,500 (also said as "199000", transcript may be wrong), but it's outside the intraday window so ignore it. Inside the window, call OI is ~99,000 / 93,000 / 59,000 vs put OI ~16,000 / 16,000 / 4,000 / 10,000. Calls dominate (~5x), so the bias is bearish. Put OI of 11,000 at 21,000 = the nearest support.
6. Size the window with data: look at the last 1 month of daily up/down point moves for the index or stock.
7. Don't pick strikes because the premium (LTP) looks attractive. Far strikes with big premiums don't matter if price can't reach them that day.
8. A negative change in OI at a call strike means the selling pressure there is weakening.
9. Claims (as CLAIM): the option chain is "right 10 out of 10 times" while candles and indicators are right 60–70%. 90% of traders lose, and 90% lose their money within 90 days. Sellers target ~2%/month (~24%/year).

**B. Rules**

| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1.1 | Sum call OI vs put OI over ATM ±2 strikes. If call OI clearly bigger → bearish intraday bias, if put OI bigger → bullish | intraday | Nifty, BankNifty, F&O stocks | intraday | number not given (trade in bias direction) | number not given | nearest OI S/R inside window | weekly expiry chain; dominance threshold not given (example ≈5x) | intraday option-chain snapshots (OI per strike), spot | yes | 10/10 accuracy (doubtful) | medium |
| 1.2 | Intraday resistance = strike with max call OI within ATM ±2; support = max put OI within ATM ±2; ignore larger OI outside the window | intraday | Nifty, BankNifty | intraday | buy near window support / sell near window resistance (not stated explicitly) | number not given | opposite window level | window ±100 pts Nifty (also said ±200) | OI per strike, spot | yes | none | medium |
| 1.3 | Rising OI at a call strike = resistance strengthening; negative change in OI = resistance weakening (mirror for puts) | intraday | index options | intraday | n/a (filter) | n/a | n/a | uses change-in-OI sign | change in OI per strike | yes | none | medium |
| 1.4 | Set how many strikes to watch from last 1 month of daily point moves (avg daily up and down move) | other | any F&O underlying | daily | n/a | n/a | n/a | 1-month lookback | daily OHLC | yes | none | high |

**C. Forecasts to track:** none.

**D. Comment:** The useful new idea is cutting the OI read down to the strikes price can actually reach today (±2 strikes, sized by 1-month daily range). Most OI videos rank the whole chain. The "10/10 accurate" claim is false. OI shows open positions, not where price will go, and both buyers and sellers create it.

---

### Video 2: OPTION CHAIN का पूरा राज़ — "No Chart Strategy" | Mota Bhai Lesson -1 | Bull Prateek Sahni | ep_7CeWNOd8
Useful: PARTLY

**A. Key points**
1. Read the option chain at **9:30 AM** to plan the day. No charts.
2. Look only at the **5 OTM strikes** on each side of ATM (the "white area"). Ignore the ITM shaded area.
3. Treat put = support and call = resistance, **but** the speaker says big put OI does NOT mean the market goes up. He calls the "more put sellers → bullish" reading wrong.
4. Magnet rule: price first moves **toward** the strike with the heaviest OI, because that's where the liquidity is. Example: Nifty spot 24,500 with heavy put OI at 24,000 → Nifty falls to 24,000 first.
5. Condition: the heavy side must have big OI at **at least 2 of the 5** OTM strikes (example puts 3.5L and 4L vs calls 1.5L / 80k / 1L, ATM 50k each side).
6. If the heaviest strike breaks, price goes to the next heaviest-OI strike beyond it.
7. Logic given: big sellers ("operators") only fill ~50% of their orders (e.g., ~1.5–1.75L of 3.5L) and push price toward their strike to fill the rest. This is a CLAIM and untestable.
8. Live example: 8 June (year not given), expiry 9 June. Put OI was larger, but Nifty fell instead. Hedged selling on ₹50,000 capital in 1 lot (CLAIM).

**B. Rules**

| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2.1 | At 9:30, if one side has heavy OI at ≥2 of the 5 OTM strikes and the other side is light → expect price to move first toward the heaviest-OI strike (heavy puts below → expect fall) | intraday / options | Nifty (index options) | intraday | 9:30 AM, position toward heavy strike (hedged selling structure, details not given) | number not given | heaviest OI strike | ≥2 of 5 OTM strikes heavy; "heavy" threshold not given (example ≈3–4x) | 9:30 OI snapshot of 5 OTM strikes each side, intraday spot | yes | "if the usual put-support theory worked I'd put all my money in it" | medium |
| 2.2 | If price breaks the heaviest-OI strike → next target = next heaviest-OI strike in the same direction | intraday | Nifty | intraday | on break of the strike | number not given | next heavy strike | none | OI per strike, spot | yes | none | medium |
| 2.3 | Use only OTM strikes (5 per side) for S/R reading; ignore ITM OI | options | index options | intraday | n/a (filter) | n/a | n/a | none | OI per strike | yes | none | high |

**C. Forecasts to track:** none (8 June example is past, year not given).

**D. Comment:** It directly contradicts V1, V4 and V7, which makes it a great A/B test against the usual reading. The example was the day before expiry, where pinning toward big-OI strikes is a known effect, so test expiry days and non-expiry days separately. The "operator fills 50%" story can't be checked.

---

### Video 3: How to analyze an Option Chain? | Option trading | CA Rachana Ranade | CA Rachana Phadke Ranade | kzwvWcoT1jI
Useful: PARTLY (mostly basics; the S/R part is cut off)

**A. Key points**
1. The option chain gives calls and puts for many strikes "chained" together (example IndusInd strikes 620–1260 in 20-pt steps).
2. Stock options have only monthly expiries, and indices have weekly plus monthly. In 2022 expiry was the last Thursday. That's out of date now, since NSE expiry is Tuesday.
3. Premium vs intrinsic: strike 800, LTP 843 → intrinsic 43, actual premium 59.75 → ~16.75 is time value.
4. OI = contracts created but not yet closed. Rule of thumb: high OI = high liquidity.
5. Method: find the strike with the **highest change in OI** on the call side (example 15,800). Then check the premium. If premium **rose** with OI (e.g., 200 → 216), call buyers are winning, so she treats the level as **support**. If premium **fell**, call sellers are winning, so it's resistance.
6. Put side: highest change in OI at 15,500 (change in OI 1,729, total OI 10,114). The rest is cut off in the transcript, so number not given.

**B. Rules**

| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 3.1 | At the strike with the highest change in OI: if premium up with OI up → buyers dominant (call side → treat as support); if premium down with OI up → sellers dominant (call side → resistance) | options | Nifty, stocks | intraday / daily | number not given | number not given | number not given | uses highest change-in-OI strike only | change in OI, LTP change per strike | yes | none | medium |
| 3.2 | Prefer strikes with high OI (liquidity) | options | any | any | n/a | n/a | n/a | none | OI | partly | none | high |

**C. Forecasts to track:** none.

**D. Comment:** Weighing OI by premium direction (long build-up vs short build-up at each strike) is a real improvement over raw OI. But calling a call-side level "support" because call buyers are winning is muddled. The price must already be above or rising through it. Test it as "breakout confirmation," not as support. Ignore the sponsor segment.

---

### Video 4: Option Chain को देख कर Trading का सटीक तरीक़ा | Kunal Saraogi | lOog-xKlYKQ
Useful: YES

**A. Key points**
1. **Strike PCR** = put OI ÷ call OI at the same strike, calculated per strike (not the overall PCR).
2. Range rule (transcript is garbled but the numbers fit): range low = nearest strike below spot with strike PCR **≥ 10** (put OI ≥ 10× call OI). Range high = nearest strike above spot with strike PCR **≤ 0.1** (call OI ≥ 10× put OI).
3. Nifty, 14 Oct 2021 expiry: 17,500 PCR ≈ 4 (call 21k / put 84k), not enough. 17,400 is the first strike with PCR above 10, so support = 17,400. 17,600 ≈ 2, 17,700 ≈ 0.5, 17,800 ≈ 0.18 (call 130k / put 24k), 17,900 ≈ 0.09 (call 137k / put 12k), so resistance = 17,900.
4. Trade: expect selling near 17,900 and buying near 17,400.
5. BankNifty (spot ~37,500): support ~36,900, resistance ~38,200. Strike values are garbled ("36909", "38236"), transcript may be wrong.
6. The range from the option chain matched the chart S/R in both examples.
7. Nifty options are preferred because they're the most traded, most fairly priced, and have the biggest volume and OI.

**B. Rules**

| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4.1 | Compute strike PCR for every strike. Support = nearest strike below spot with PCR ≥ 10; resistance = nearest strike above spot with PCR ≤ 0.1. Index expected to trade inside this range | intraday / swing (till expiry) | Nifty, BankNifty | until expiry | buy near support, sell near resistance | number not given | opposite end of range | thresholds 10 and 0.1 (transcript may be wrong; fits worked numbers) | per-strike put and call OI, spot | yes | range matches chart S/R | medium |
| 4.2 | Raise confidence when the option-chain range matches chart support/resistance | other | Nifty, BankNifty | daily | n/a | n/a | n/a | chart S/R within ~1 strike | OI + price chart | partly | none | medium |
| 4.3 | Use Nifty options first for option-chain analysis (deepest liquidity) | other | Nifty | any | n/a | n/a | n/a | none | none | no | none | high |

**C. Forecasts to track:** none (2021 examples).

**D. Comment:** This is the most precise rule in the packet: two clear thresholds that turn the chain into a range. Weakness: a strike PCR ≥ 10 can happen just because call OI at a far strike is tiny (dividing by a small number). Add a minimum OI floor when testing (e.g., put OI ≥ X% of max OI).

---

### Video 5: Option Chain Strategy By Expert | Option Chain for beginner | Mahatmaji Technical | lgwU5Q9BcxI
Useful: PARTLY

**A. Key points**
1. Intraday option **buying** strategy based on **change in OI** (today's new positions), not total OI.
2. Window: ATM ±3 strikes (example ATM 24,800 or 25,000).
3. **Timing: read the data after 11:00 AM.** Change in OI builds up from 9:15–9:30 and is "sizeable" by 10:30–11:00. Retail traders lose by entering at 9:30.
4. Contrarian logic: he treats change in OI as buyers crowding one side. "When the crowd sits on one side, the market goes against it." So if put change in OI dominates → buy calls only, and never take puts.
5. Example: put total 2.6 crore shares vs calls 1.11 crore (≈2.3x). ATM 24,800: call ~15 lakh vs put ~64 lakh shares. NSE: call 21,000 contracts vs put 86,000. He calls ~2–2.5x a clear imbalance.
6. Entry at "fair value", which isn't defined in the kept transcript (number not given). Premium level doesn't matter for direction.
7. Data: NSE option chain (free), broker API into Excel, or paid software. Lot size 75 used to convert contracts to shares.
8. Claims (as CLAIM): no losing month in 17 months; strategy used for 5 years; SEBI data says 90–93% of option buyers lose.

**B. Rules**

| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 5.1 | After 11:00, sum change in OI for ATM ±3 strikes on calls and on puts. If one side ≥ ~2x the other → buy options on the OPPOSITE side (put change in OI heavy → buy calls; call change in OI heavy → buy puts) | intraday / options | Nifty, Sensex | intraday | after 11:00 at "fair value" (not defined) | number not given | number not given | imbalance ≥ ~2x (2–2.5x in example); not before 11:00 | intraday change in OI per strike (ATM ±3), option LTPs | yes | profitable every month for 17 months | medium |
| 5.2 | Single-strike check: at ATM, if put change in OI ≫ call change in OI (example 64L vs 15L) → never buy that put | options | Nifty | intraday | n/a (filter) | n/a | n/a | same as 5.1 | ATM change in OI | yes | none | medium |

**C. Forecasts to track:** none.

**D. Comment:** The "crowd of buyers" explanation is wrong. Change in OI is created by buyer and writer together, and big new OI is usually writing. Still, his action (heavy put change in OI → buy calls) is the same as the usual "put writing = support" reading, so the rule is testable even though the story behind it isn't. The 11:00 timing filter is the useful part.

---

### Video 6: 11 AM Option Chain Analysis: Check These 2 Things Before Trading! | Chart Padhna Sikho | npf_qo2nzJA
Useful: YES

**A. Key points**
1. Session pattern: 9:15–10:30 is active with big moves. 11:00–13:00 is quiet until Europe opens, which favors sellers (theta decay over 2–3 hours).
2. Sellers place their writing between 10:30 and 11:00. Positions placed around 11:00 tend to be held all day and act as **that day's support and resistance**.
3. Check 1: within ATM ±5 strikes, find strikes where **OI % change is rising** during 10:30–11:00. Example: −6% → +5% → +50%, sometimes 1000%+ (101% and 5,150% shown). Heavy call writing = resistance, heavy put writing = support.
4. Example: 25,000 strike with call OI ~1 crore (qty) vs put ~50 lakh → calls are being written more → resistance.
5. Check 2 (trap filter): if Nifty is up ~1% (~250 pts at 25,000) in the first ~105 minutes but the ATM call premium is up only 5–15% and moving in fits and starts → the move isn't supported → possible trap or reversal. The mirror case applies on down moves for puts. Reasoning: ATM delta ≈ 0.5, so 250 pts should move the ATM call roughly 125 pts (theta aside).
6. Check 2 doesn't work on expiry day (theta distortion).
7. Buyers on expiry day must trade fast. Holding 10–20 minutes is fine on normal days. Buyers tend to exit after 3 PM.
8. The option chain is a guide only. Entries come from price action on the premium chart. Some option-chain sites lag 10–20 minutes, and the refresh is ~5 minutes.

**B. Rules**

| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 6.1 | At 11:00, among ATM ±5 strikes, the strike with the strongest OI% increase during 10:30–11:00 on the call side = day's resistance; on the put side = day's support | intraday | Nifty | intraday | trade off these levels using premium-chart price action (details not given) | number not given | number not given | OI% rising across 5-min refreshes; non-expiry day preferred | 5-min option-chain snapshots 10:30–11:00 | yes | levels hold for the day | medium |
| 6.2 | Trap filter: if Nifty moved ≥ ~1% by 11:00 but the same-direction ATM premium gained only ~5–15% (vs expected ~delta 0.5 × move), treat the move as unsupported → avoid chasing / expect reversal | intraday / options | Nifty | intraday | avoid entry in move direction; reversal entry not specified | number not given | number not given | NOT on expiry day | spot, ATM call/put LTP at 9:15 and 11:00, days to expiry | yes | none | high |
| 6.3 | 11:00–13:00 IST low-volatility window → favors option selling (theta); buyers avoid holding | options | Nifty | intraday | number not given | number not given | number not given | until European open | intraday range by time bucket, ATM premium decay | yes | quiet until Europe opens | medium |

**C. Forecasts to track:** none.

**D. Comment:** Rule 6.2 is the most original idea here. It tests whether the premium confirms the spot move, which is easy to measure precisely. Weakness: if IV drops while the market rallies (common), calls lag even in real up moves, so you need to control for the IV change. The 5–15% threshold isn't defined against an expected move. Derive it from delta when testing.

---

### Video 7: Open Interest & Change in Open Interest | Option Chain Analysis in hindi - Sunil Sahu | Sunil Sahu Guide | q7JKIxGPegA
Useful: YES

**A. Key points**
1. Total OI = support/resistance for the week or expiry. Change in OI = support/resistance for **today**.
2. **Trade a level only when OI and change in OI agree.** If they conflict, no trade.
3. Read the chain from the seller's view (sellers are the "smart money" since they need more capital and analysis).
4. BankNifty example, spot "22983" (strikes are around 53,000, so most likely 52,983, transcript may be wrong). At 53,000: call OI 27 lakh, put OI 21 lakh, the highest. Call change in OI is small, so there's no daily resistance. Put change in OI is high ("202%"), so there's daily support. That's a conflict → avoid.
5. Other conflict: call OI 16L / 13L with change in OI +400–450% vs put change in OI +1000% / +1300% → avoid.
6. 52,800: put OI and change in OI both high → strong support. If spot falls to 52,800 → take a bullish trade.
7. Put OI 16L vs call 7L, put change in OI +99% vs call change in OI negative (unwinding) → strong support confirmed.

**B. Rules**

| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 7.1 | A strike is valid S/R only if it is high in BOTH total OI and change in OI on the same side (put → support, call → resistance); if OI and change in OI point opposite ways → no trade at that level | intraday | BankNifty, Nifty | intraday | at the confirmed level | number not given | number not given | agreement of OI and change in OI | per-strike OI and change in OI | yes | works better when both agree | medium |
| 7.2 | When price falls to a confirmed support strike (e.g., 52,800 BankNifty) → take bullish trade | intraday | BankNifty | intraday | touch of confirmed support | number not given | number not given | rule 7.1 satisfied | spot, OI, change in OI | yes | none | medium |
| 7.3 | Put change in OI positive (e.g., +99%) while call change in OI at the same strike is negative (unwinding) → strong support (mirror for resistance) | intraday | BankNifty | intraday | n/a (confirmation) | n/a | n/a | none | change in OI per strike | yes | none | medium |

**C. Forecasts to track:** none.

**D. Comment:** The OI + change-in-OI agreement filter is simple and sensible. It also produces a "no trade" state, which most of these rules don't have. Weakness: "high" isn't defined (no rank or % threshold), and % change in OI blows up on small bases (1000% from a small number). Use absolute change in OI or rank in testing.

---

## 1. Top 10 most promising rules

1. **4.1 Strike-PCR range (≥10 / ≤0.1)**: the clearest thresholds in the packet, and it turns into a mechanical range-trading backtest.
2. **6.2 Premium-confirmation trap filter**: original, can be measured precisely with spot, ATM LTP and delta, and has an expiry-day exclusion built in.
3. **2.1 OI magnet vs 1.2 / 7.1 usual reading**: test them head-to-head. Same data, opposite predictions, so one of them should clearly lose.
4. **7.1 OI and change-in-OI agreement filter**: adds a "no trade" state and should cut false levels.
5. **5.1 After-11:00 change-in-OI imbalance ≥2x on ATM ±3**: clear time filter and threshold. The direction matches the usual reading, so it's a good baseline.
6. **6.1 10:30–11:00 OI-build-up strikes = day's S/R**: tests whether the 11:00 writing levels actually hold until the close.
7. **1.2 Intraday window S/R (ATM ±2)**: tests whether nearby OI beats the biggest OI anywhere on the chain for intraday turns.
8. **3.1 Change in OI + premium direction at the top strike**: separates long build-up from short build-up. Test it as breakout confirmation.
9. **1.4 Size strike window from 1-month daily range**: simple calibration step that every other rule can use.
10. **6.3 11:00–13:00 low-volatility window**: easy to check from intraday bars. It's useful for deciding when to sell premium and when to avoid buying.

## 2. CSV

```csv
packet,video_id,title,rule,type,market,timeframe,entry,stop,exit,conditions,data_needed,testable,claim,clarity
Packet_2026-12-03_18,chGE1IpB5pE,"Intraday Trading में Open Interest का Practical Use कैसे करें | SAGAR SINHA","Sum call OI vs put OI over ATM ±2 strikes; call clearly bigger = bearish intraday bias, put bigger = bullish",intraday,"Nifty, BankNifty, F&O stocks",intraday,"number not given (trade in bias direction)",number not given,"nearest OI S/R inside window","weekly expiry chain; dominance threshold not given (example ~5x)","intraday OI per strike, spot",yes,"option chain right 10/10 vs indicators 60-70% (doubtful)",medium
Packet_2026-12-03_18,chGE1IpB5pE,"Intraday Trading में Open Interest का Practical Use कैसे करें | SAGAR SINHA","Intraday resistance = max call OI strike within ATM ±2; support = max put OI strike within ATM ±2; ignore larger OI outside window",intraday,"Nifty, BankNifty",intraday,"buy near window support / sell near window resistance (implied)",number not given,opposite window level,"window ±100 pts Nifty (also said ±200)","OI per strike, spot",yes,none,medium
Packet_2026-12-03_18,chGE1IpB5pE,"Intraday Trading में Open Interest का Practical Use कैसे करें | SAGAR SINHA","Rising call OI at strike = resistance strengthening; negative change in OI = weakening (mirror for puts)",intraday,index options,intraday,n/a (filter),n/a,n/a,uses change-in-OI sign,change in OI per strike,yes,none,medium
Packet_2026-12-03_18,chGE1IpB5pE,"Intraday Trading में Open Interest का Practical Use कैसे करें | SAGAR SINHA","Set number of strikes to watch from last 1 month of daily up/down point moves",other,any F&O underlying,daily,n/a,n/a,n/a,1-month lookback,daily OHLC,yes,none,high
Packet_2026-12-03_18,ep_7CeWNOd8,"OPTION CHAIN का पूरा राज़ — No Chart Strategy | Mota Bhai Lesson -1","At 9:30 if one side has heavy OI at >=2 of 5 OTM strikes and other side light, price first moves TOWARD heaviest-OI strike",intraday,Nifty,intraday,"9:30 AM, position toward heavy strike (hedged selling, details not given)",number not given,heaviest OI strike,">=2 of 5 OTM strikes heavy; threshold not given (example ~3-4x)","9:30 OI snapshot 5 OTM strikes each side, intraday spot",yes,"usual put-support theory is wrong; Rs50,000 1-lot hedged selling profitable",medium
Packet_2026-12-03_18,ep_7CeWNOd8,"OPTION CHAIN का पूरा राज़ — No Chart Strategy | Mota Bhai Lesson -1","If heaviest-OI strike breaks, next target = next heaviest-OI strike in same direction",intraday,Nifty,intraday,on break of strike,number not given,next heavy strike,none,"OI per strike, spot",yes,none,medium
Packet_2026-12-03_18,ep_7CeWNOd8,"OPTION CHAIN का पूरा राज़ — No Chart Strategy | Mota Bhai Lesson -1","Use only 5 OTM strikes per side for S/R reading; ignore ITM OI",options,index options,intraday,n/a (filter),n/a,n/a,none,OI per strike,yes,none,high
Packet_2026-12-03_18,kzwvWcoT1jI,"How to analyze an Option Chain? | CA Rachana Ranade","At strike with highest change in OI: premium up with OI up = buyers dominant (call side treated as support); premium down = sellers dominant (resistance)",options,"Nifty, stocks",intraday/daily,number not given,number not given,number not given,highest change-in-OI strike only,"change in OI, LTP change per strike",yes,none,medium
Packet_2026-12-03_18,kzwvWcoT1jI,"How to analyze an Option Chain? | CA Rachana Ranade",Prefer high-OI strikes (high OI = high liquidity),options,any,any,n/a,n/a,n/a,none,OI,partly,none,high
Packet_2026-12-03_18,lOog-xKlYKQ,"Option Chain को देख कर Trading का सटीक तरीक़ा","Strike PCR = put OI/call OI per strike; support = nearest strike below spot with PCR >=10; resistance = nearest above with PCR <=0.1; index trades inside range",intraday/swing,"Nifty, BankNifty",until expiry,"buy near support, sell near resistance",number not given,opposite end of range,"thresholds 10 and 0.1 (transcript may be wrong; fit worked numbers)","per-strike put and call OI, spot",yes,range matches chart S/R,medium
Packet_2026-12-03_18,lOog-xKlYKQ,"Option Chain को देख कर Trading का सटीक तरीक़ा",Higher confidence when option-chain range matches chart S/R,other,"Nifty, BankNifty",daily,n/a,n/a,n/a,chart S/R within ~1 strike,"OI, price chart",partly,none,medium
Packet_2026-12-03_18,lOog-xKlYKQ,"Option Chain को देख कर Trading का सटीक तरीक़ा",Use Nifty options first for option-chain analysis (deepest liquidity),other,Nifty,any,n/a,n/a,n/a,none,none,no,none,high
Packet_2026-12-03_18,lgwU5Q9BcxI,"Option Chain Strategy By Expert | Option Chain for beginner","After 11:00 sum change in OI ATM ±3 calls vs puts; if one side >= ~2x, buy options on OPPOSITE side (heavy put change in OI -> buy calls)",intraday/options,"Nifty, Sensex",intraday,"after 11:00 at fair value (not defined)",number not given,number not given,"imbalance >= ~2x (2-2.5x example); not before 11:00","intraday change in OI ATM ±3, option LTPs",yes,"no losing month in 17 months; 90-93% option buyers lose (SEBI)",medium
Packet_2026-12-03_18,lgwU5Q9BcxI,"Option Chain Strategy By Expert | Option Chain for beginner","At ATM, if put change in OI >> call change in OI (64L vs 15L) never buy that put",options,Nifty,intraday,n/a (filter),n/a,n/a,same as previous rule,ATM change in OI,yes,none,medium
Packet_2026-12-03_18,npf_qo2nzJA,"11 AM Option Chain Analysis: Check These 2 Things Before Trading!","At 11:00 among ATM ±5, strike with strongest OI% rise during 10:30-11:00: call side = day resistance, put side = day support",intraday,Nifty,intraday,"trade off levels via premium-chart price action (details not given)",number not given,number not given,"OI% rising across 5-min refreshes; non-expiry day preferred","5-min option-chain snapshots 10:30-11:00",yes,levels hold for the day,medium
Packet_2026-12-03_18,npf_qo2nzJA,"11 AM Option Chain Analysis: Check These 2 Things Before Trading!","If Nifty moved >= ~1% by 11:00 but same-direction ATM premium gained only ~5-15% (vs ~0.5 delta x move), move unsupported -> don't chase / expect trap",intraday/options,Nifty,intraday,"avoid entry in move direction; reversal entry not specified",number not given,number not given,NOT on expiry day,"spot, ATM call/put LTP at 9:15 and 11:00, days to expiry",yes,none,high
Packet_2026-12-03_18,npf_qo2nzJA,"11 AM Option Chain Analysis: Check These 2 Things Before Trading!","11:00-13:00 IST low volatility until European open favors option selling (theta); buyers avoid holding",options,Nifty,intraday,number not given,number not given,number not given,until European open,"intraday range by time bucket, ATM premium decay",yes,market quiet until Europe opens,medium
Packet_2026-12-03_18,q7JKIxGPegA,"Open Interest & Change in Open Interest | Option Chain Analysis in hindi - Sunil Sahu","Strike is valid S/R only if high in BOTH total OI and change in OI on same side; if OI and change in OI conflict -> no trade",intraday,"BankNifty, Nifty",intraday,at confirmed level,number not given,number not given,agreement of OI and change in OI,per-strike OI and change in OI,yes,works better when both agree,medium
Packet_2026-12-03_18,q7JKIxGPegA,"Open Interest & Change in Open Interest | Option Chain Analysis in hindi - Sunil Sahu","When price falls to a confirmed support strike (e.g. 52,800 BankNifty) take bullish trade",intraday,BankNifty,intraday,touch of confirmed support,number not given,number not given,previous rule satisfied,"spot, OI, change in OI",yes,none,medium
Packet_2026-12-03_18,q7JKIxGPegA,"Open Interest & Change in Open Interest | Option Chain Analysis in hindi - Sunil Sahu","Put change in OI positive (+99%) while call change in OI at same strike negative (unwinding) = strong support (mirror for resistance)",intraday,BankNifty,intraday,n/a (confirmation),n/a,n/a,none,change in OI per strike,yes,none,medium
```

ALL VIDEOS DONE: 7
