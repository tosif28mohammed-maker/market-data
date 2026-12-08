# Packet_2026-12-03_17: Answer

General notes for the whole packet:
- 9 of 11 videos are about option chain / Open Interest (OI). Many use old market structure. As of late 2026: Nifty weekly expiry is on **Tuesday** (not Thursday), BankNifty has **no weekly** contracts (monthly only), and the Nifty lot size has changed several times. Any rule with an absolute OI number (for example "2 lakh") or an expiry weekday has to be adjusted to the current contract specs before backtesting.
- NSE shows OI in **contracts**. Many brokers show it in **quantity (shares)**. Several speakers mix up the two, and some call OI "people". Normalise the units before testing.
- Test the OI rules on historical end-of-day and intraday option chain snapshots (NSE bhavcopy for EOD OI, plus a paid intraday OI source for 9:30 snapshots).

---

### Video 1: Perfect Entry, Target and Stoploss MASTERCLASS in Trading | Neeraj joshi | 118vzo8kijs
Useful: YES

A. Key points
1. Two-timeframe system: 4H chart sets the bias, 15m chart gives the entry.
2. 4H downtrend: shorts only. 4H uptrend: longs only. If 4H and 15m conflict, wait or skip.
3. Entry needs BOTH a liquidity sweep AND a Fair Value Gap (FVG) on 15m. Either one missing = no trade.
4. Short stop: a few ticks above the most recent swing high. If there's no clear swing high, slightly above the top of the FVG. "Few ticks": number not given.
5. Short target: the most recent swing low. Conservative version: a little before (above) that low for a higher hit rate.
6. Minimum R:R is 1.5:1 (2:1 or 3:1 preferred). Lower R:R = skip.
7. Gemini's notes cover the short side only. The long side is the mirror image (implied, not detailed).

B. Rules
| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 4H trend filter | intraday | Any liquid (index/stock/futures) | 4H bias, 15m execution | Trade only in 4H trend direction | n/a | n/a | 4H trend = HH/HL (up) or LH/LL (down); exact definition not given | OHLC 4H + 15m | yes (once trend defined) | none | medium |
| 2 | Sweep + FVG entry (short) | intraday | Same | 15m | Price takes out a recent 15m swing high (buy-side liquidity), then a bearish FVG forms on the move down; enter short when price retraces into the FVG (Gemini says "at top of FVG") | Rule 3 | Rule 4 | Rule 1 bearish; both sweep and FVG required | 15m OHLC | yes | none | medium |
| 3 | Stop placement | intraday | Same | 15m | n/a | A few ticks above latest swing high; else above FVG top (ticks: number not given) | n/a | Swing-high definition not given (suggest 2-bar fractal) | 15m OHLC | yes | none | medium |
| 4 | Target | intraday | Same | 15m | n/a | n/a | Latest 15m swing low; conservative = slightly above it (offset: number not given) | n/a | 15m OHLC | yes | none | medium |
| 5 | Minimum R:R filter | intraday | Same | 15m | Take only if (target-entry)/(stop-entry) ≥ 1.5 | n/a | n/a | Prefer ≥2 | Computed from rules 3-4 | yes | none | high |

Exact FVG definition for testing (standard; the video's exact wording is not in the notes): bearish FVG = candle1 low > candle3 high, and the gap is the zone between them.

C. Forecasts: none.

D. Comment: Standard ICT/SMC setup. What's useful is the strict AND-gate (sweep + FVG + HTF bias + RR ≥1.5). Weakness: "trend", "swing" and "liquidity zone" are never defined, so results depend on how you code them. Gemini's "price sweeps the liquidity zone above the gap" is ambiguous; the sweep should come before the FVG.

---

### Video 2: Every Breakout is not the same! | Breakout Trading Strategy | Bharat Jhunjhunwala | 12Gaj0uExjg
Useful: PARTLY

A. Key points
1. Uses horizontal support/resistance zones, not MA-based levels.
2. Breakout types: normal, trap/failure, extreme-level, momentum build-up, exhaustion, noisy. (Gemini says "five" but lists six.)
3. Wait for a retest of the broken level before entering.
4. Stop beyond the breakout candle; target at least 2:1.
5. Keep failed breakouts on a watchlist for a reverse trade.
6. Avoid breakouts after noisy/high-volatility periods and at extreme levels.
7. Prefer breakouts after momentum build-up (rising volume, higher highs).
8. "Hidden order-block" zones = stronger levels.

IMPORTANT: Gemini added numbers that are almost certainly **not from the video**: VIX > 20, >2% swing in 30 min, within 1% of the 52-week high/low, volume >1.5x, 3 consecutive higher highs, 0.2-0.5% stop buffer, 0.1% above the spike. Below they're marked "number not given (Gemini suggestion)". Use them only as test parameters, not as the speaker's rules.
Gemini errors: the retest rule says both "closes back inside the breakout zone" and "closes above it" (contradictory; the second is correct for longs). "Do not exit immediately" on a failed breakout is illogical: you exit the failed trade, then look for the reverse.

B. Rules
| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Retest entry | swing/intraday | Stocks/index | Timeframe not given | Long: after breakout above resistance, price pulls back to the level and a candle closes above it; short is the mirror | Beyond breakout candle (low for long) | 2:1 or reversal back through level | Horizontal zone | OHLC | yes | none | medium |
| 2 | Failed-breakout reversal | swing/intraday | Same | not given | Price closes back through the breakout level within 1-2 candles (Gemini suggestion) → trade the opposite way | Beyond reversal extreme (buffer: number not given) | ≥2:1 | Keep symbol on watchlist | OHLC | yes | none | medium |
| 3 | Breakout stop + 2:1 | swing/intraday | Same | not given | per rule 1 | Beyond breakout candle | Target = 2x risk | generic | OHLC | yes | none | high |
| 4 | Skip noisy breakouts | filter | Same | not given | Skip if the prior period was high-volatility/choppy | n/a | n/a | Threshold: number not given (Gemini: VIX>20 or >2% in 30m) | OHLC, VIX | partly | none | low |
| 5 | Extreme-level breakout caution | filter | Same | not given | Skip breakouts at extreme levels unless momentum confirms | std | 2:1 | "Extreme" not defined (Gemini: within 1% of 52w H/L, vol >1.5x) | OHLC, volume | partly | none | low |
| 6 | Momentum build-up | swing/intraday | Same | not given | Enter a breakout that's preceded by rising volume and higher highs | std | 2:1 | Count/threshold not given (Gemini: 3 HH) | OHLC, volume | partly | none | medium |
| 7 | Exhaustion = trap, fade it | swing/intraday | Same | not given | Sharp spike through resistance, then a bearish candle closes back below → short | Above spike high | 2:1 | Spike size not given | OHLC | yes | none | medium |
| 8 | Order-block breakouts | swing | Same | not given | Prefer breakouts through order-block zones | std | 2:1 | "Hidden orders" can't be seen; use a price-based OB proxy | OHLC | partly | Claim: more reliable | low |

C. Forecasts: none.

D. Comment: The useful idea is classifying breakouts and trading failures/exhaustion in reverse. The notes give no real thresholds, so every filter has to be parameterised and optimised (risk of curve fitting). "Hidden order blocks" aren't observable from public data.

---

### Video 3: Option Chain Analysis Free Course | Pushkar Raj Thakur | 1jxh5AbIm6U
Useful: PARTLY (mostly basics; transcript heavily garbled and cut off)

A. Key points
1. Use the NSE website option chain (Nifty, BankNifty). Weekly expiries are 7 days apart (BankNifty weeklies no longer exist).
2. Nifty strikes every 50 points. Example spot "1628" = 16,350 (transcript may be wrong; context says ~16,350).
3. Yellow = ITM, white = OTM on NSE.
4. Premium = intrinsic value + time value. Call intrinsic = spot - strike. Example: Nifty 16,350, 16,000 call → intrinsic 350.
5. OTM premium is pure time value; it decays (theta) and goes to zero at expiry if spot doesn't cross the strike.
6. European options (India) are exercised only at expiry; the speaker says the seller has the advantage.
7. For OI levels, look at 100-point (round) strikes, not 50-point ones, because OI concentrates there. Example: 16,350 OI ~3,500 vs 16,400 ~30,000 lots (transcript may be wrong).
8. Selling options needs much more capital (margin) than buying.

B. Rules
| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Use round-100 strikes for OI levels | options | Nifty | intraday/expiry | Mark S/R only from strikes divisible by 100 | n/a | n/a | Ignore the 50s for OI | Option chain OI | yes | Claim: OI concentrates at 100s | medium |
| 2 | OTM buy = pure time value | options | Nifty | expiry | Buy OTM only expecting a move beyond the strike before expiry | number not given | number not given | premium = intrinsic + time | Option prices | partly | none | medium |

C. Forecasts: none.

D. Comment: Almost all textbook basics. The one practical point is the round-strike OI concentration, which is easy to verify. Transcript quality is poor, so treat the numbers with caution.

---

### Video 4: Option Chain Strategy 2025 | No Charts, Only Market Logic | Mahatmaji Technical | 2-eymRCtKXU
Useful: PARTLY

A. Key points
1. Don't look at charts at 9:15. Open the NSE option chain at **9:30 am** (NSE is the most transparent; brokers pull data from it).
2. Ignore volume and IV; use **OI only**.
3. Call-side OI = resistance, put-side OI = support.
4. **Ignore the ATM strike.** Look only at the **5 OTM strikes on each side** beyond ATM. Strikes outside those 5 are ignored, even if their OI is higher.
5. Example: Nifty 24,853 → highest call OI in the 5 = 25,000 (resistance). Support at 24,800 and 24,700. OI figures in the transcript are garbled ("15,000 / 24,000 / 67 / 16 / 41 / 55"), so transcript may be wrong.
6. The speaker does NOT buy at support and sell at resistance. He uses the levels plus "pattern behaviour" to judge direction. The pattern method is cut off (not given). Claim: these patterns form at least once a week.
7. Intraday hedging of a falling portfolio: the transcript says "buy call or sell put" when the market falls, which is reversed from logic (should be buy put / sell call). Transcript may be wrong.
8. Levels change during the day. He mentioned rebuilding them after ~3 pm (transcript unclear).

B. Rules
| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 9:30 OI levels from 5 OTM strikes | options/intraday | Nifty | Intraday | At 9:30, skip ATM; among 5 OTM call strikes, max OI = resistance; among 5 OTM put strikes, max OI = support | n/a | n/a | Use NSE chain, current weekly expiry | 9:30 option chain snapshot | yes | none | high |
| 2 | Don't fade levels; use pattern behaviour | options/intraday | Nifty | Intraday | Direction from "pattern behaviour" of OI (method not given) | not given | not given | n/a | Intraday OI snapshots | no | Claim: patterns appear ≥1x/week | low |
| 3 | Intraday hedge of a portfolio | other | Portfolio + Nifty options | Intraday | Falling portfolio → hedge with options (correct direction: buy put / sell call) | not given | not given | Size not given | Portfolio beta | partly | none | low |

C. Forecasts: 25,000 as resistance on the recording day (date not given). Can't track.

D. Comment: Rule 1 is clean and directly testable (does the day's high stay below the 9:30 max-OI call strike?). The actual edge ("pattern behaviour") is withheld, and the hedging direction in the transcript is backwards.

---

### Video 5: Option Chain Explained | Open Interest में सब कुछ छिपा है | Sagar Sinha | BNcILy7FvAo
Useful: YES

A. Key points
1. Claim: SEBI says ~90% of option buyers lose. Target: join the 10% and be profitable 60-70% of the time (claim).
2. Estimate the daily range from the **last 2 months** of data. For Nifty it's ~**200 points/day**.
3. 200 points = **5 strikes** (50-pt spacing). Analyse ONLY those 5 strikes around the current/close level (example: 20,700 to 20,900).
4. Use only two columns: OI and change in OI.
5. **Sum call OI and sum put OI** across those 5 strikes. Don't use the whole-chain total (a mistake he says experienced traders make).
6. Trade only if the difference is big: **≥30%** (50% or 100% is better).
7. Trade opposite to the heavier side: call OI much larger → **buy put**; put OI much larger → **buy call**. (This is the same as following the writers.)
8. Example: calls 235,000 vs puts 131,000 (~1.8x) → expect Nifty to fall next day ("6 December", Nifty ~20,850; year not given, levels match Dec 2023).
9. Single-strike call OIs in the window: 47,000 / 25,000 / 94,000 / 68,000 / 109,000. Big put OI at 20,800 (162,000) and 20,700 (150,000) → market can bounce from there.
10. Change in OI is "a boon for intraday traders" (method not given in transcript).
11. Data viewed after the close may not represent the day well (last-minute positions).
12. Premium selection: "three types of premium" (cut off; not given).

B. Rules
| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Range window = avg daily range | options | Nifty | Daily | Window = ATM ± (avg daily range of last 2 months / 2); ~200 pts = 5 strikes | n/a | n/a | Recompute periodically | Daily OHLC, chain | yes | Claim: Nifty moves within ~200 pts/day | high |
| 2 | Windowed OI imbalance ≥30% | options | Nifty | Next day / intraday | Sum OI over 5 strikes; call sum ≥1.3x put sum → buy put; put sum ≥1.3x call sum → buy call | number not given | number not given | Diff ≥30% (50-100% stronger) | EOD + intraday chain | yes | Claim: 60-70% win rate | high |
| 3 | Max single-strike OI in window = limit | options | Nifty | Intraday | Max call OI strike = upper limit, max put OI strike = lower limit | n/a | n/a | Within 5-strike window | Chain | yes | none | medium |
| 4 | Ignore whole-chain totals | options | Nifty | n/a | Use window sums, not full-chain PCR | n/a | n/a | n/a | Chain | yes | Claim: full-chain totals mislead | medium |
| 5 | Use change in OI intraday | options | Nifty | Intraday | Method not given | n/a | n/a | n/a | Intraday chain | no | none | low |

C. Forecasts to track
- Nifty to fall on "6 December" from ~20,850 (year not given; levels match 6 Dec 2023). Historical: check it.

D. Comment: The most concrete rule in the packet: a defined window, a defined threshold (30%) and a defined action. Weaknesses: no stop, target or strike choice in the transcript, and the 60-70% claim is unverified. "Opposite to the bigger side" is just the standard writer-view, reworded.

---

### Video 6: The only 'OPTION CHAIN Analysis' video you will ever need | Fortune Talks | EIBOUGXLbE8
Useful: PARTLY

A. Key points
1. Only Nifty and BankNifty indices have ample liquidity (at the time).
2. Monthly contracts: near, next, far month; expiry "last Thursday" (outdated; NSE expiry days have changed since).
3. Moneyness definitions (ITM/ATM/OTM/deep); deep ITM/OTM strikes are illiquid.
4. OI counting example: A buys 1 (OI 1), B buys 6 (7), C sells 3 (10), A exits (9), C exits (6).
5. **Support** = the put strike with the highest OI AND a positive change in OI (writers adding).
6. **Resistance** = the call strike with the highest OI AND a positive change in OI.
7. **Negative change in OI** at that strike = writers covering → the level is likely to be broken.
8. Assumption: institutions are the sellers and "most often right".

B. Rules
| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Support = max put OI + rising OI | options | Nifty/stocks | Expiry/intraday | Mark the level | n/a | n/a | ΔOI > 0 | Chain with ΔOI | yes | Claim: high probability level holds | high |
| 2 | Resistance = max call OI + rising OI | options | Nifty/stocks | Expiry/intraday | Mark the level | n/a | n/a | ΔOI > 0 | Chain with ΔOI | yes | same | high |
| 3 | Falling OI at max strike = breakout warning | options | Nifty/stocks | Intraday | Expect a break toward/through that strike | n/a | n/a | ΔOI < 0 at max-OI strike | Intraday ΔOI | yes | none | medium |

C. Forecasts: none.

D. Comment: The standard writer-view, but rule 3 (unwinding at the max strike) is a useful break signal and testable. Expiry info is outdated. "Institutions are usually right" is an assumption, not proven.

---

### Video 7: Option Chain सही है, आपका दिन गलत है | The 2 Lakh OI Rule | CA Sumeet Mongia | FbFa9RBnP7M
Useful: YES

A. Key points
1. Nifty example, 2 days before expiry ("22 September"; year not given):
   - 23,500: call OI 1,41,000 (transcript also says 14,41,000 and 1.5 lakh; transcript may be wrong) vs put 37,000.
   - 23,400: call 1,35,000 (transcript "13,35,000"; transcript may be wrong) vs put 73,000.
   - 23,300: call 1,14,000 vs put 1,95,000.
2. Logic: the market "pays nobody". It settles where both call and put holders lose → close just above 23,300 (max-pain-style pin).
3. OI is thin right after expiry. Most OI builds up toward and on expiry day. Don't decide on the day after expiry (Wednesday in his example, with Tuesday expiry).
4. **2 lakh OI rule:** OI ≥ 2 lakh at a strike = important. On the call side it's a strong signal = resistance and that call likely expires at zero. Put side ≥ ~2.5 lakh = good support.
5. Claim: typical max money on one strike is 25-40 lakh rupees; lower side 2-? lakh (number garbled).
6. Validate over the next 4-6 expiries.
7. He calls OI "people who want the market up/down". That's wrong: OI = open contracts with a buyer and seller each.

B. Rules
| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 2-lakh call OI = resistance / call → 0 | options | Nifty weekly | Expiry week | Treat a strike with call OI ≥2 lakh as a ceiling into expiry (e.g. sell that call or buy put) | not given | Expiry | Put side: ≥2.5 lakh = support; threshold must scale with lot size | EOD chain each day of the week | yes | Claim: call expiring to zero is "certain" | medium |
| 2 | Expiry pin at minimum-payout strike | options | Nifty weekly | Expiry day | Expect close near the strike minimising total payout to call + put holders (max pain) | not given | Expiry close | 1-2 days before expiry | Full chain OI | yes | Claim: market avoids paying either side | medium |
| 3 | Don't read OI right after expiry | options | Nifty weekly | Weekly | Wait until OI has built up (closer to expiry) before acting | n/a | n/a | Day after expiry = unreliable | Daily chain | yes | Claim: max OI forms on expiry day | high |
| 4 | Confirm over 4-6 expiries | other | Nifty | Weekly | Forward-test before trading | n/a | n/a | n/a | n/a | yes | none | high |

C. Forecasts to track
- Nifty to close just above 23,300 at the "22 September" expiry (year not given; at Nifty ~23,400 it's likely 2024; the date/weekday doesn't match current expiry days, transcript may be wrong). Historical: check.

D. Comment: The absolute threshold (2 lakh) is the unusual piece, but it only means something relative to the lot size and the total OI that week. Normalise (e.g. strike OI / total window OI) before testing. The max-pain pin is a known, testable effect.

---

### Video 8: How to Use Options Chain, Open Interest & PCR to Trade Options | Bharat Jhunjhunwala | KpxKAQiVZMQ
Useful: PARTLY (PCR part is not in the transcript)

A. Key points
1. OI = open contracts (each one has a buyer and a seller). Example: 18,000 call OI 47,000.
2. Buyer max loss = premium paid. Seller risk is unlimited without a stop.
3. Margin example: sell 1 Nifty call (qty 50) ≈ ₹96,000 margin vs buy a 237 put × 50 = ₹11,850 (transcript says 8,850; transcript may be wrong). "7-8x difference."
4. Logic: large OI is created by institutions, who mainly sell options (time decay + capital). So read OI as written positions.
5. Claim: institutions target ~3% per month and consider that a lot. Anyone promising more is misleading.
6. Example chain: 17,900 call 239, 17,900 put 190.
7. PCR: promised in the title, not in the transcript.

B. Rules
| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Read OI as institutional writing | options | Nifty | Any | Interpret large OI as sold options (call OI = ceiling, put OI = floor) | n/a | n/a | n/a | Chain | partly | Claim: institutions are the sellers | medium |
| 2 | Small capital: express a view by buying | options | Nifty | Any | Bearish → buy put rather than sell call (≈7-8x less capital) | Premium paid | not given | Small account | Margin calculator | partly | none | medium |
| 3 | Return benchmark ~3%/month | other | Any | Monthly | n/a | n/a | n/a | Benchmark for realistic targets | Own P&L | partly | Claim: institutions aim ~3%/month | medium |

C. Forecasts: none.

D. Comment: A good explanation of why OI is read from the seller's side. There's a slight contradiction: he says institutions sell for the edge, but then tells retail to buy. The PCR rules were cut off, so nothing to test there.

---

### Video 9: Option Chain Analysis Explained | OI, Change in OI & Market Sentiment | Ganesh Sharma | NYY5VOkBreg
Useful: PARTLY (mostly definitions)

A. Key points
1. Claim: a trade's base odds are 50/50. With option chain analysis, 70-80% and "even 90%+" accuracy is possible (unverified claim).
2. Claim: 90-95% of retail traders don't use the option chain or use it wrong.
3. Crowd logic: if ~90% of participants expect one direction, the probability of that direction rises. This **contradicts** the contrarian/writer logic in Videos 5 and 7.
4. Example (Nifty 25,910): 25,900 call OI 90 lakh, +51% change; 25,900 put OI 63 lakh; 26,200 put 3 lakh; 25,600 OI 11 lakh with ~0% change. "Lakh" here is probably quantity (shares), not contracts.
5. ΔOI = today's OI - yesterday's OI. Positive = new positions; ~0 = no new interest; negative = positions closed.

B. Rules
| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | ΔOI reading | options | Nifty | Daily | Rising ΔOI = fresh positions; ~0% = ignore; falling = unwinding | n/a | n/a | n/a | Daily chain | yes | none | high |
| 2 | Follow crowd majority | options | Nifty | not given | Trade with the majority expectation | not given | not given | Majority threshold ~90% (example only) | Not observable directly | no | Claim: 70-90% accuracy possible | low |

C. Forecasts: none.

D. Comment: Definitions only. The accuracy claims have no backing, and the crowd-follow idea conflicts with every other OI video here.

---

### Video 10: Option Chain Analysis Free Course | Chart Padhna Sikho | NsqfbZtx9b0
Useful: PARTLY

A. Key points
1. Recommends the Sensibull option chain (free with a Gmail login) over NSE for a cleaner view.
2. Nifty strike gap 50, BankNifty 100. Example spot 25,694.
3. Advice: **never buy OTM options**; prefer ITM ("safe"). Weakness: ITM isn't safe, it just has higher delta and a higher premium.
4. Margin example: buy 1 lot ≈ ₹7,000 vs sell 1 lot ≈ ₹1,88,950. Seller with premium 100 × lot 70 (lot size as said; transcript may be wrong) = ₹7,000 max profit.
5. Claim: the market is range-bound ~90% of the time, so premium decays and sellers win.
6. A promised "daily checklist" and IV/PCR sections aren't in the transcript.

B. Rules
| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Buy ITM, never OTM | options | Nifty | Intraday | Choose an ITM strike when buying | not given | not given | n/a | Option prices | yes (compare ITM vs OTM returns on same signals) | none | medium |
| 2 | Range-bound bias favours sellers | options | Nifty | Weekly | Prefer selling premium | not given | Expiry | n/a | Daily OHLC | yes | Claim: range-bound 90% of the time | medium |

C. Forecasts: none.

D. Comment: The "90% range-bound" claim is easy to test (define range = close within X% of open/prior range). Calling ITM "safe" is misleading. Most of the video is promotion and basics.

---

### Video 11: 05 - The SECRET to Mastering PCR Ratio in Option Chain Analysis! | HOLD with Priyank | RVMsYVamHv0
Useful: PARTLY (the PCR part is not in the transcript)

A. Key points
1. NSE option chain; you can pick any index or stock (e.g. Dixon), and the expiry (example: 9 Jan nearest, 16 Jan next).
2. Volume = contracts traded today. OI = positions still open (can be from earlier days), so OI can exceed volume.
3. Always read OI from the seller's view (they put up more margin). Example: 24,000 call LTP 147.
4. **Window: ATM ± 5 strikes (6 max)** for Nifty. Example ATM 24,000 → about 23,750-24,250. The transcript says "7500", "24,300" and "24,700", so transcript may be wrong.
5. Example OIs: calls 70,000 / 27,000 / 72,000 / 98,000 / >1 lakh. Put 24,700 ≈ 80,000 (put writers are bullish → support).
6. The PCR formula and its thresholds are not in the transcript.

B. Rules
| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Analyse ATM ±5 strikes only | options | Nifty | Intraday/expiry | Limit OI analysis to 5 (max 6) strikes each side of ATM | n/a | n/a | n/a | Chain | yes | none | high |
| 2 | Max put OI = support, max call OI = resistance (seller view) | options | Nifty | Intraday/expiry | Mark the levels | n/a | n/a | Within the window | Chain | yes | none | high |

C. Forecasts: none.

D. Comment: Same window idea as Videos 4 and 5 (5 strikes), which makes it a consistent parameter worth testing. The title promises PCR, but the transcript doesn't contain it.

---

## 1. Top 10 most promising rules
1. **V5 windowed OI imbalance ≥30% (BNcILy7FvAo R2)**: fully defined window, threshold and direction. Easiest to backtest.
2. **V4 9:30 max-OI levels from 5 OTM strikes, ATM ignored (2-eymRCtKXU R1)**: precise time and filter; test whether the high/low hold.
3. **V6 falling ΔOI at the max-OI strike = break warning (EIBOUGXLbE8 R3)**: a dynamic signal, not just static levels.
4. **V7 expiry pin at minimum-payout strike (FbFa9RBnP7M R2)**: max-pain effect, measurable on every weekly expiry.
5. **V7 2-lakh OI threshold, normalised (FbFa9RBnP7M R1)**: an unusual absolute filter; test as a share of window OI.
6. **V6 max OI + positive ΔOI levels (EIBOUGXLbE8 R1/R2)**: adds a ΔOI condition to plain max-OI levels.
7. **V1 sweep + FVG + 4H bias + RR ≥1.5 (118vzo8kijs R1-R5)**: a complete price-action system once the definitions are coded.
8. **V2 failed-breakout reversal (12Gaj0uExjg R2)**: trapped-trader logic; easy to code on any market.
9. **V7 don't read OI right after expiry (FbFa9RBnP7M R3)**: a timing filter that may raise the accuracy of every OI rule above.
10. **V5 range window from the 2-month average daily range (BNcILy7FvAo R1)**: an adaptive window size, better than a fixed 5 strikes.

## 2. CSV
```csv
packet,video_id,title,rule,type,market,timeframe,entry,stop,exit,conditions,data_needed,testable,claim,clarity
"Packet_2026-12-03_17","118vzo8kijs","Perfect Entry, Target and Stoploss MASTERCLASS in Trading","4H trend filter: trade only in 4H trend direction; skip if 4H and 15m conflict","intraday","Any liquid","4H bias / 15m entry","Only longs in 4H uptrend, only shorts in 4H downtrend","n/a","n/a","Trend definition not given (HH/HL)","OHLC 4H and 15m","yes","none","medium"
"Packet_2026-12-03_17","118vzo8kijs","Perfect Entry, Target and Stoploss MASTERCLASS in Trading","Liquidity sweep plus FVG entry; both required","intraday","Any liquid","15m","After sweep of recent swing high, bearish FVG forms; short on retrace into FVG (mirror for long)","Above swing high or FVG top","Recent swing low","4H bias aligned","15m OHLC","yes","none","medium"
"Packet_2026-12-03_17","118vzo8kijs","Perfect Entry, Target and Stoploss MASTERCLASS in Trading","Stop a few ticks above latest swing high else above FVG top","intraday","Any liquid","15m","n/a","Ticks: number not given","n/a","Swing definition not given","15m OHLC","yes","none","medium"
"Packet_2026-12-03_17","118vzo8kijs","Perfect Entry, Target and Stoploss MASTERCLASS in Trading","Target at latest swing low or slightly before it","intraday","Any liquid","15m","n/a","n/a","Swing low (offset number not given)","n/a","15m OHLC","yes","none","medium"
"Packet_2026-12-03_17","118vzo8kijs","Perfect Entry, Target and Stoploss MASTERCLASS in Trading","Minimum risk-reward 1.5:1 (prefer 2-3:1)","intraday","Any liquid","15m","Only if RR >= 1.5","n/a","n/a","n/a","Computed","yes","none","high"
"Packet_2026-12-03_17","12Gaj0uExjg","Every Breakout is not the same! | Breakout Trading Strategy","Retest entry after horizontal breakout","swing","Stocks/index","not given","Retest of broken level and candle close beyond it","Beyond breakout candle","2:1 or reversal through level","Horizontal zone","OHLC","yes","none","medium"
"Packet_2026-12-03_17","12Gaj0uExjg","Every Breakout is not the same! | Breakout Trading Strategy","Failed breakout reversal trade","swing","Stocks/index","not given","Price closes back through level (Gemini: within 1-2 candles); trade opposite","Beyond reversal extreme (number not given)",">= 2:1","Watchlist failed breakouts","OHLC","yes","none","medium"
"Packet_2026-12-03_17","12Gaj0uExjg","Every Breakout is not the same! | Breakout Trading Strategy","Stop beyond breakout candle with 2:1 target","swing","Stocks/index","not given","Per retest rule","Beyond breakout candle","2x risk","generic","OHLC","yes","none","high"
"Packet_2026-12-03_17","12Gaj0uExjg","Every Breakout is not the same! | Breakout Trading Strategy","Skip breakouts after noisy high-volatility period","other","Stocks/index","not given","Skip","n/a","n/a","Threshold number not given (Gemini VIX>20 not from video)","OHLC, VIX","partly","none","low"
"Packet_2026-12-03_17","12Gaj0uExjg","Every Breakout is not the same! | Breakout Trading Strategy","Avoid extreme-level breakouts unless momentum confirms","other","Stocks/index","not given","Only with momentum","standard","2:1","Extreme not defined (Gemini 1% of 52w H/L not from video)","OHLC, volume","partly","none","low"
"Packet_2026-12-03_17","12Gaj0uExjg","Every Breakout is not the same! | Breakout Trading Strategy","Momentum build-up before breakout","swing","Stocks/index","not given","Rising volume and higher highs then break","standard","2:1","Count not given","OHLC, volume","partly","none","medium"
"Packet_2026-12-03_17","12Gaj0uExjg","Every Breakout is not the same! | Breakout Trading Strategy","Exhaustion breakout is a trap; fade it","swing","Stocks/index","not given","Spike above resistance then bearish close back below; short","Above spike high","2:1","Spike size not given","OHLC","yes","none","medium"
"Packet_2026-12-03_17","12Gaj0uExjg","Every Breakout is not the same! | Breakout Trading Strategy","Prefer breakouts through order-block zones","swing","Stocks/index","not given","Breakout from OB zone","standard","2:1","Hidden orders not observable; use price proxy","OHLC","partly","More reliable","low"
"Packet_2026-12-03_17","1jxh5AbIm6U","Option Chain Analysis Free Course | Option Trading in Stock Market","Use round-100 strikes for OI levels","options","Nifty","expiry","Mark S/R only at strikes divisible by 100","n/a","n/a","Ignore 50s","Option chain OI","yes","OI concentrates at 100s","medium"
"Packet_2026-12-03_17","1jxh5AbIm6U","Option Chain Analysis Free Course | Option Trading in Stock Market","OTM premium is pure time value and decays to zero without a move","options","Nifty","expiry","Buy OTM only expecting move beyond strike","number not given","number not given","premium = intrinsic + time","Option prices","partly","none","medium"
"Packet_2026-12-03_17","2-eymRCtKXU","Option Chain Strategy 2025 | No Charts, Only Market Logic","9:30 levels: ignore ATM; max OI among 5 OTM calls = resistance, among 5 OTM puts = support","options","Nifty","intraday","Snapshot at 9:30 am","n/a","n/a","NSE chain current weekly","9:30 chain snapshot","yes","none","high"
"Packet_2026-12-03_17","2-eymRCtKXU","Option Chain Strategy 2025 | No Charts, Only Market Logic","Do not fade OI levels; use pattern behaviour for direction","options","Nifty","intraday","Method not given","not given","not given","n/a","Intraday OI","no","Patterns form at least once a week","low"
"Packet_2026-12-03_17","2-eymRCtKXU","Option Chain Strategy 2025 | No Charts, Only Market Logic","Intraday hedge of falling portfolio with options","other","Portfolio, Nifty options","intraday","Buy put or sell call (transcript says reverse; may be wrong)","not given","not given","Size not given","Portfolio beta","partly","none","low"
"Packet_2026-12-03_17","BNcILy7FvAo","Option Chain Explained | Open Interest में सब कुछ छिपा है","Window = average daily range of last 2 months (~200 pts Nifty = 5 strikes)","options","Nifty","daily","Define window around open/close","n/a","n/a","Recompute periodically","Daily OHLC, chain","yes","Nifty moves ~200 pts/day","high"
"Packet_2026-12-03_17","BNcILy7FvAo","Option Chain Explained | Open Interest में सब कुछ छिपा है","Sum OI over 5 strikes; if one side >= 30% larger buy opposite option (call-heavy buy put, put-heavy buy call)","options","Nifty","next day/intraday","Buy put or call per imbalance","number not given","number not given","Diff >= 30% (50-100% stronger)","EOD and intraday chain","yes","60-70% win rate","high"
"Packet_2026-12-03_17","BNcILy7FvAo","Option Chain Explained | Open Interest में सब कुछ छिपा है","Max single-strike call/put OI in window = upper/lower limit","options","Nifty","intraday","Mark limits","n/a","n/a","Within window","Chain","yes","none","medium"
"Packet_2026-12-03_17","BNcILy7FvAo","Option Chain Explained | Open Interest में सब कुछ छिपा है","Ignore whole-chain OI totals; use window only","options","Nifty","n/a","Use window sums","n/a","n/a","n/a","Chain","yes","Full-chain totals mislead","medium"
"Packet_2026-12-03_17","BNcILy7FvAo","Option Chain Explained | Open Interest में सब कुछ छिपा है","Use change in OI for intraday","options","Nifty","intraday","Method not given","n/a","n/a","n/a","Intraday chain","no","none","low"
"Packet_2026-12-03_17","EIBOUGXLbE8","The only 'OPTION CHAIN Analysis' video you will ever need","Support = highest put OI strike with positive change in OI","options","Nifty/stocks","expiry/intraday","Mark level","n/a","n/a","Delta OI > 0","Chain with change in OI","yes","High probability level holds","high"
"Packet_2026-12-03_17","EIBOUGXLbE8","The only 'OPTION CHAIN Analysis' video you will ever need","Resistance = highest call OI strike with positive change in OI","options","Nifty/stocks","expiry/intraday","Mark level","n/a","n/a","Delta OI > 0","Chain with change in OI","yes","High probability level holds","high"
"Packet_2026-12-03_17","EIBOUGXLbE8","The only 'OPTION CHAIN Analysis' video you will ever need","Negative change in OI at max-OI strike = writers covering; level likely to break","options","Nifty/stocks","intraday","Expect break through strike","n/a","n/a","Delta OI < 0","Intraday change in OI","yes","none","medium"
"Packet_2026-12-03_17","FbFa9RBnP7M","Option Chain सही है, आपका दिन गलत है | The 2 Lakh OI Rule","Call OI >= 2 lakh at strike = strong resistance, call likely to expire zero; put OI >= 2.5 lakh = support","options","Nifty weekly","expiry week","Treat strike as ceiling/floor into expiry","not given","expiry","Threshold must scale with lot size","Daily chain","yes","Call going to zero is certain","medium"
"Packet_2026-12-03_17","FbFa9RBnP7M","Option Chain सही है, आपका दिन गलत है | The 2 Lakh OI Rule","Expiry pin near strike minimising payout to call and put holders (example 23,300)","options","Nifty weekly","expiry day","Expect close near max-pain strike","not given","expiry close","1-2 days before expiry","Full chain OI","yes","Market avoids paying either side","medium"
"Packet_2026-12-03_17","FbFa9RBnP7M","Option Chain सही है, आपका दिन गलत है | The 2 Lakh OI Rule","Do not decide on OI the day after expiry; wait for OI build-up","options","Nifty weekly","weekly","Act closer to expiry","n/a","n/a","Day after expiry unreliable","Daily chain","yes","Max OI forms on expiry day","high"
"Packet_2026-12-03_17","FbFa9RBnP7M","Option Chain सही है, आपका दिन गलत है | The 2 Lakh OI Rule","Validate OI rule over next 4-6 expiries before trading","other","Nifty","weekly","Forward test","n/a","n/a","n/a","n/a","yes","none","high"
"Packet_2026-12-03_17","KpxKAQiVZMQ","How to Use Options Chain, Open Interest & PCR to Trade Options","Read large OI as institutional option writing","options","Nifty","any","Call OI = ceiling, put OI = floor","n/a","n/a","n/a","Chain","partly","Institutions are the sellers","medium"
"Packet_2026-12-03_17","KpxKAQiVZMQ","How to Use Options Chain, Open Interest & PCR to Trade Options","Small capital: buy put instead of selling call (7-8x less capital)","options","Nifty","any","Buy option in view direction","Premium paid","not given","Margin ~96,000 vs ~11,850 (transcript 8,850 may be wrong)","Margin data","partly","none","medium"
"Packet_2026-12-03_17","KpxKAQiVZMQ","How to Use Options Chain, Open Interest & PCR to Trade Options","Realistic return benchmark ~3% per month","other","Any","monthly","n/a","n/a","n/a","Benchmark","Own P&L","partly","Institutions target ~3%/month","medium"
"Packet_2026-12-03_17","NYY5VOkBreg","Option Chain Analysis Explained | OI, Change in OI & Market Sentiment","Change in OI reading: rising = new positions, ~0 = no interest, falling = unwinding","options","Nifty","daily","n/a","n/a","n/a","n/a","Daily chain","yes","none","high"
"Packet_2026-12-03_17","NYY5VOkBreg","Option Chain Analysis Explained | OI, Change in OI & Market Sentiment","Follow crowd majority direction","options","Nifty","not given","With majority","not given","not given","Majority ~90% (example)","Not observable","no","70-90% accuracy possible","low"
"Packet_2026-12-03_17","NsqfbZtx9b0","Option Chain Analysis Free Course | Option Trading for Beginners","Buy ITM, never OTM","options","Nifty","intraday","ITM strike when buying","not given","not given","n/a","Option prices","yes","none","medium"
"Packet_2026-12-03_17","NsqfbZtx9b0","Option Chain Analysis Free Course | Option Trading for Beginners","Market range-bound ~90% of time so sellers win","options","Nifty","weekly","Prefer selling premium","not given","expiry","n/a","Daily OHLC","yes","Range-bound 90% of time","medium"
"Packet_2026-12-03_17","RVMsYVamHv0","The SECRET to Mastering PCR Ratio in Option Chain Analysis","Analyse only ATM +/- 5 strikes (max 6)","options","Nifty","intraday/expiry","Limit window","n/a","n/a","n/a","Chain","yes","none","high"
"Packet_2026-12-03_17","RVMsYVamHv0","The SECRET to Mastering PCR Ratio in Option Chain Analysis","Max put OI in window = support, max call OI = resistance (seller view)","options","Nifty","intraday/expiry","Mark levels","n/a","n/a","Within window","Chain","yes","none","high"
```

ALL VIDEOS DONE: 11
