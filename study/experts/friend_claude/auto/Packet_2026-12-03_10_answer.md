# Packet_2026-12-03_10 — Answer (15 videos)

Notes on method: numbers are copied as given. "(transcript may be wrong)" = auto-caption number that looks off. "number not given" = speaker did not state it. Anything I derived (not stated by the speaker) is marked **[derived]**.

---

### Video 1: Gold Price Forecast 2027: What the Big Banks Got Wrong About 2026 | Chart Origins | -kN5MSVBEso
Useful: PARTLY

**A. Key points**
1. Bank year-end gold targets cited: J.P. Morgan 6300, UBS 5500, Goldman Sachs 4150; current price ~3900 (USD/oz implied; date of "current" not given).
2. Claim: banks consistently over-estimate year-end gold.
3. Revisions: Goldman cut 3 times, UBS cut once, JPM raised once. Gemini notes say "in 2023" — this looks wrong, context is the 2026 forecasts (likely 2026; flag).
4. Mechanism: gold pays no yield, so higher rates hurt gold; 2026 forecasts assumed rate cuts that did not come.
5. Recovery time after major gold crashes: 2008 ~1.5 yr, 2011 ~9 yr, 1980 ~28 yr.
6. Forecast checklist: (1) when made, (2) rate scenario assumed, (3) how many times revised.

**B. Rules**
| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R1 | Gold falls when real/nominal rates rise | macro | Gold (USD) | monthly/quarterly | number not given | number not given | number not given | Rising policy rate or real yield | Gold spot, Fed funds, US 10y TIPS real yield | yes | Higher rates → lower gold | medium |
| R2 | Discount any bank gold target by checking date made, rate assumption, number of revisions | other | Gold | n/a | n/a | n/a | n/a | Qualitative | Archive of bank forecasts + revision dates | no | Bank targets are biased high | medium |
| R3 | Post-crash gold recovery is faster when rates are cut to near zero | macro | Gold | multi-year | n/a | n/a | n/a | Rate path after crash | Gold peaks/troughs since 1970, Fed funds | partly | 2008 ~1.5y, 2011 ~9y, 1980 ~28y | low |

**C. Forecasts to track**
- JPM 6300 / UBS 5500 / GS 4150 year-end target (year not stated clearly; likely end-2026 or 2027) vs ~3900 at video date.

**D. Comment**
Useful as a forecast-hygiene checklist, not a trading rule. Logic weakness: 2011–2020 recovery took ~9 years even though Fed rates sat near zero for most of it, so "near-zero rates = fast recovery" is contradicted by its own example; the real driver is real yields + USD, not nominal rates. The "2023" revision date in the notes is likely an AI error.

---

### Video 2: The Option Selling Strategy That Needs 0 Adjustments | ft. Kundan Prajapati | Breakout with Motilal Oswal | -tUu7LK3wkc
Useful: YES

**A. Key points**
1. Strategy name: "HNI strategy". Positional, weekly cadence, zero adjustments, no chart or data analysis.
2. Entry: every Monday at 9:45 AM, regardless of trend/breakout/gap.
3. Expiry: not the current week; the following week's Tuesday expiry = 8 DTE ("bi-weekly"). 1 DTE premiums too low.
4. Strikes (calls only), relative to spot at 9:45 (example spot 24,000): BUY 1 lot spot+200 (24,200 CE), SELL 3 lots spot+400 (24,400 CE), BUY 2 lots spot+600 (24,600 CE). Ratio 1:3:2, fully hedged (3 long, 3 short).
5. No put side. Reasons: (a) gap-down probability higher than gap-up, (b) IV spikes on downside; position is short vega so IV drop on rallies helps.
6. Target +1% of deployed capital; stop -1% of deployed capital; nothing in between. Max hold 5 days, then exit regardless.
7. "Max credit 0.6%" — stated as a rule line but its meaning was cut from transcript (likely max net credit received = 0.6% of capital; number given, meaning not given).
8. After exit (even day 1 or 2), no new trade until next Monday. ~4 trades/month.
9. Claims: profit usually comes in 2–3 days; return goal 20–25%/yr (24% cited); builder has 20+ zero-adjustment systems; option selling since 2019.
10. Iron condor comparison (claim): max loss ~25–30% if weekly, 15–20% if monthly.
11. Ideal strategy checklist: low black-swan exposure (5–10% circuit gaps), low IV-spike exposure, no fat downside risk, high probability of profit.
12. Event examples: "7 April 2024" Nifty fell 200 points in 1 minute, ₹2 options went to ₹200–500, algos lost 12–18% (date may be wrong — transcript may be wrong; the big tariff crash was 7 April 2025).

**B. Rules**
| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R1 | Monday 9:45 call ratio 1:3:2 at spot+200/+400/+600, 8-DTE Tuesday expiry | options | Nifty weekly options | positional, max 5 days | Mon 9:45: buy 1×(spot+200)CE, sell 3×(spot+400)CE, buy 2×(spot+600)CE | −1% of deployed capital | +1% of deployed capital, or day-5 time exit | Calls only; no chart filter; max credit 0.6% (meaning not given); skip rest of week after exit | Nifty 1-min option prices for 8-DTE expiry, spot at 9:45 | yes | Profit in 2–3 days most cases; 20–25%/yr | high |
| R2 | Never sell naked/fat-risk put side in positional selling | options | Nifty | positional | n/a | n/a | n/a | Gap-down prob > gap-up; IV rises on falls | Nifty gap stats, India VIX vs returns | yes | Gap down more likely than gap up | medium |
| R3 | One trade per week; after exit wait until next Monday | options | Nifty | weekly | n/a | n/a | n/a | — | Trade log | yes | Fewer orders = less cost | high |

**C. Forecasts to track**
- None (no market forecast).

**D. Comment**
Concrete and fully backtestable. Payoff [derived]: beyond spot+600 the structure loses a fixed 200 points × lot minus net credit, so the "1% SL" sits inside a capped loss; zero-cost/credit at entry depends on IV. Weakness: Monday-only entry and 5-day exit make results very sensitive to the 2026 Tuesday-expiry calendar and to lot-size changes; no stated win rate or drawdown.

---

### Video 3: The Most Powerful NIFTY Intraday Trading Strategy | The Trading School | -w0LCfL5Eqs
Useful: YES

**A. Key points**
1. Chart: Nifty, 1-hour timeframe. First candle 9:15–10:15 (any colour, any gap type). Mark its high and low.
2. Wait for a "liquidity sweep" candle (can be 2nd, 3rd, 4th, 5th… any later 1H candle): wick goes beyond first-candle high (or low) and closes back inside the range.
3. Entry only after the sweep candle closes.
4. High sweep → short; SL = sweep candle high. Low sweep → long; SL = sweep candle low.
5. Target = whichever is nearer: 1:2 R:R, or the opposite side of the first candle (low for shorts, high for longs).
6. SL is close-based: only exit if a candle closes beyond SL.
7. Max SL size: 0.50% of index (24,000 → 1% = 240 pts → 0.5% = 120 pts). Skip trade if SL > 0.50%.
8. Intraday only; exit before 3:30 if neither target nor SL hit; don't carry gap risk.
9. Ignore gap, volatility, range-bound status.
10. Examples: 15 May SL 0.40%, got ~1:1.17 via candle-low target; 19 May sweep in 2nd candle; one trade SL 0.189%; a day with both-side sweeps and both targets (~1.66R); 5th-candle sweep; trades with 0.16–0.17% SL that got stopped. Accuracy % not disclosed.
11. Once price closes beyond a first-candle extreme (true breakout), that side's sweep setup becomes invalid (27 May example).

**B. Rules**
| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R1 | First-hour range liquidity sweep reversal | intraday | Nifty index/futures | 1H | Close of a later 1H candle that wicks beyond first-hour H (short) or L (long) and closes inside | Sweep candle high (short) / low (long), on candle close | Nearer of 1:2 R or opposite first-hour extreme; else exit by 15:30 | SL ≤ 0.50% of index; side invalid after a close beyond extreme | Nifty 1H OHLC (ideally 1-min to check intrabar order) | yes | Not given; "no strategy is 100%" | high |
| R2 | Max SL cap 0.50% of index level | intraday | Nifty | any | n/a | n/a | n/a | SL distance / index ≤ 0.5% | OHLC | yes | Risk control | high |

**C. Forecasts to track**
- None.

**D. Comment**
Clean, mechanical, easy to backtest on 1H Nifty data. Weakness: taking the nearer target means average R is often below 1:2 while the close-based SL can overshoot the 0.5% cap, so expectancy hinges on win rate the speaker refuses to give. Platform promotion removed.

---

### Video 4: Advanced 09:45 Strategy for Nifty & Bank Nifty | 15-Min Option Trading Setup | Trade With Dr Devendra | 0pWbe-Z-5Lg
Useful: PARTLY

**A. Key points**
1. 15-min chart, Nifty and Bank Nifty. The 2nd 15-min candle (9:30–9:45) is the "target candle"; mark its high and low after 9:45.
2. Breakout above high → long; breakdown below low → short. No trade if neither.
3. Execution can drop to 5-min, 3-min (his preference) or 2-min chart: enter on candle close beyond the level.
4. SL = low of the breakout candle; if the breakout candle is small, SL at the previous candle's low (mirror for shorts).
5. Filter: 20-period moving average (type not given). Price sustaining above MA → breakout more likely; below → breakdown more likely. (He first says it backwards, then corrects.)
6. Broken range edge becomes psychological support/resistance.
7. Pre-open 9:08–9:11 shows where market opens (gap context).
8. Target: number not given. Claim: ">80% success rate" (hook claim, unverified). Can be converted to positional (no rules given).

**B. Rules**
| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R1 | 9:30–9:45 candle range breakout | intraday | Nifty, Bank Nifty (options/futures) | 15-min range, 3-min execution | 3-min candle close above 9:45 candle high (long) / below low (short) | Low of breakout candle (or previous candle low if small) | number not given | Trade with 20-MA side: long only if price above 20-MA, short only if below | 3-min and 15-min OHLC, 20-MA | partly (no exit) | >80% success rate | medium |

**C. Forecasts to track**
- None.

**D. Comment**
Standard opening-range breakout but using the 2nd candle instead of the 1st, which is the only unusual bit. No target or time exit, so a backtest must add one (e.g. 1:2 or 15:15). Success claim is a like-bait number with no data.

---

### Video 5: NIFTY 50 BIG MOVE Coming? 🔥 இந்த LEVEL-ல் என்ன நடக்கப்போகுது? | Best Trade Setup | Next Generation Traders | 2Y_GrlDjsmA
Useful: PARTLY

**A. Key points**
1. Day recap: shooting star → sell; 15-min bearish engulfing at "880" (likely 25,880); buy view at "906" (likely 25,906); buy SL hit at 36 premium points (planned 40).
2. Close: 25,893 (date not given). Day low 25,864; other low 25,868 (didn't break low by 4 points).
3. Next-day levels: break below 25,864 → move likely; 26,000–26,020 = major resistance; once below support "goes directly to 751" (likely 25,751); 25,640 = 1H trendline support.
4. Buy only if the first 15-min or 5-min candle sustains above support; if first 15-min gets rejected, sell focus; avoid 5-min entry in that case.
5. Gap-up open: still sell view; "if it pushes to buy side in first 5–15 minutes, leave it".

**B. Rules**
| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R1 | Trade direction decided by first 15-min candle sustaining above/below key support | intraday | Nifty | 15-min / 5-min | Long if first 15-min candle holds above support; short after strong 15-min rejection | number not given | Next level (e.g. 25,751 / 26,000) | Discretionary levels | 15-min OHLC + level list | partly | — | low |
| R2 | Gap-up into major resistance = fade, but stand aside if first 5–15 min push up | intraday | Nifty | 5–15 min | Sell after rejection near 26,000–26,020 | number not given | number not given | Gap-up open | 5-min OHLC, gap size | partly | — | low |

**C. Forecasts to track**
- Video date + 1 day: below 25,864 → 25,751; resistance 26,000–26,020; support 25,640 (1H trendline). Date of video not given.

**D. Comment**
Daily level commentary; stale within a day. Internal contradictions (gap up = sell, but if it pushes up leave it) make it non-mechanical. Only the "first 15-min candle decides" idea is reusable.

---

### Video 6: Nifty Trading Strategy बस 10 Minute लगेंगे | SAGAR SINHA | Sagar Sinha | 4VMQaVoK8Rk
Useful: YES

**A. Key points**
1. Nifty 50 SPOT chart (not futures), DAILY timeframe, Bollinger Bands default 20, 2.
2. Upper band → only plan sells; lower band → only plan buys.
3. Use Heikin-Ashi (HA) candles to find an "alert candle": after HA price touches the band, the first HA candle that closes inside the band AND does not touch the band = alert candle (colour irrelevant).
4. Then switch to normal candles: mark that date's normal candle. Short: sell below the normal candle's low, SL = its high. Long (lower band): buy above its high, SL = its low.
5. If the alert candle's high (for shorts) breaks before the low → setup invalid, no entry.
6. Target 1: opposite band (lower band for shorts). Also exit/flip when opposite signal appears (always-in continuation system).
7. Done after market close, ~5 minutes; order planned for next day.
8. Claims: 2025 full year 6,786 Nifty points (also said 6,700); "max 1520" (unclear — possibly max points in one trade; transcript may be wrong); 10-year backtest claimed but not shown; Feb SL of 190 points.
9. Examples: 7 Feb alert sell; 22 Apr alert invalidated (high broke first). 2026 January start shown.

**B. Rules**
| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R1 | BB(20,2) + Heikin-Ashi alert candle reversal, short side | swing | Nifty spot (trade via futures/options) | daily | Next day(s): sell on break below normal candle low of alert date | Alert-date normal candle high | Lower band (target 1) or opposite signal | Alert = first HA candle closing inside upper band without touching it after a band touch; cancel if high breaks first | Daily OHLC, HA calc, BB(20,2) | yes | 6,786 pts in 2025; 10-yr backtest | high |
| R2 | Same, long side at lower band | swing | Nifty spot | daily | Buy above normal candle high of alert date | Alert-date candle low | Upper band or opposite signal | Mirror of R1 | Same | yes | Same | high |

**C. Forecasts to track**
- None.

**D. Comment**
Good, fully mechanical daily system that needs only EOD data. Unusual twist: HA used only for signal, normal candles for levels. Weakness: point totals with no drawdown, trade count, or position sizing; "max 1520" is unexplained; the system is always-in, so sideways years may chop.

---

### Video 7: The stupid Simple option buying strategy | Catch big moves Easily | Secret Revealed | Trade With Dr Devendra | 4sXunggT5_g
Useful: PARTLY

**A. Key points**
1. 5-min chart (1-min variant mentioned). Ignore the first candle of the day; identify the day's "red bar" (exact definition not given in transcript).
2. Long when price moves above the red bar (breakout); short on breakdown.
3. SL: when price closes beyond 50% of the previous candle (unclear); elsewhere SL = previous candle low.
4. Filter: 30-period SMA. If market above 30 SMA, never short (mirror implied).
5. Option choice: buy ~₹40 premium. Claim: with delta 0.3, max loss ~₹10–12 per unit.
6. Targets: previous day high/low on daily chart = liquidity zones. Example: ₹16 SL vs ₹45 position.
7. Example claims (cherry-picked): 60–70% ROI, 30% ROI, 1:2 RR, 55% (24 pts on ₹43), 500% (₹40 → ₹120 written as 1:5; ₹40→120 is actually 200%, transcript/speaker math wrong), ₹13 option with ₹2 SL.
8. Add-on: "AI Renko" + Supertrend settings 14 and 3 on 1-min chart.

**B. Rules**
| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R1 | Red bar breakout, buy ~₹40 option | options | Nifty weekly options | 5-min | Price crosses above red bar high (CE) / below low (PE) | Previous candle low / close beyond 50% of previous candle (unclear) | Previous day high/low | Ignore first candle; no shorts above 30 SMA | 5-min index OHLC, option chain, 30 SMA, prior-day H/L | partly (red bar undefined) | 30–500% ROI examples | low |
| R2 | 30 SMA trend filter | intraday | Nifty | 5-min / 1-min | n/a | n/a | n/a | Above 30 SMA → longs only | OHLC | yes | — | medium |
| R3 | ₹40 premium selection with delta ~0.3 | options | Nifty | intraday | n/a | n/a | n/a | — | Option chain + greeks | yes | Max loss ₹10–12 | medium |

**C. Forecasts to track**
- None.

**D. Comment**
Core term "red bar" is never defined in what survives, so it can't be tested as-is. Return math is wrong (₹40 → ₹120 is +200%, not 500%). Keep only the 30 SMA filter and prior-day H/L targets.

---

### Video 8: India's ₹20 Trillion Manufacturing Opportunity: 10 Stocks to Watch | Angel One for Investors | 62BKAz8olVE
Useful: PARTLY

**A. Key points (macro)**
1. Nifty India Manufacturing index ~17% return in past 1 year.
2. Manufacturing ~16–17% of India GDP, employs 2.5 Cr+ people.
3. Defence exports grew from 1,000 Cr to 38,000 Cr+ (transcript may be wrong; official FY25 is ~₹23,600 Cr).
4. Electronics production ~7x and exports 11x+ in 10 years; mobile exports 150x+.
5. India supplies ~20% of world generic medicines; 3rd largest pharma producer by volume; pharma turnover FY25 4.7 lakh Cr.
6. Textiles: 2nd largest employer, 4.5 Cr+ people; FY25 exports ~3.6 lakh Cr.
7. Themes: components not just assembly, China+1, solar manufacturing, defence indigenisation, EMS.

**A2. Stocks (company names mostly not in transcript; "possible match" = my identification, unverified)**
| # | Name in transcript | MCap (Cr) | P/E | Key metrics | Guidance / growth | Possible match |
|---|---|---|---|---|---|---|
| S1 | not given | ~8,000 | ~42 | EBITDA 29.6%, ROE 22%, ROCE 28.6%, debt negligible | Q1 FY27 sales +24.5% YoY; FY27 growth 1.5–2x industry's ~22%; "decoplas" biz to double in 3–4 yrs; near-term margin hit 50–60 bps | not identified |
| S2 | not given | ~16,800 | ~43 | 87% revenue value-added, EBITDA ~29%, debt negligible | FY27+ revenue CAGR 15–20%, EBITDA 23–27%; PPF, TPU, architectural films | Garware Hi-Tech Films (likely) |
| S3 | not given | ~11,000 | ~83 | EBITDA 43%, ROCE 31.5%, ROE 25.1%, low debt | Order book ₹1,945 Cr ≈ 2x revenue; FY27 ~20% rev growth; FY28 50% aspiration; Europe acquisitions, Turkey plant | not identified |
| S4 | not given | ~46,000 | ~28 | ROE 42%, ROCE 33% | Q1 FY27 rev +34%, PAT +53%, margins 30%+; order book 15,000 Cr; 10 GW+ integrated solar; BESS/inverter/transformer target ~25% of revenue | an Indian solar module maker (not identified) |
| S5 | not given | ~19,000 | ~75 | ROCE 33.5%, ROE 26%, debt negligible | 18–20% revenue growth; cryogenic equipment; 100+ countries; 42 MFs hold it | INOX India (likely) |
| S6 | not given | ~13,000 | ~71 | ROCE 28%, ROE 25% | Excipients (≈5% of tablet cost, ≈95% of composition); battery material phase 1 25,000 MT, long-term 1 lakh MT+, non-China supplier | not identified |
| S7 | not given | ~7,600 | ~106 | 96% export revenue | 60%+ revenue CAGR 4 yrs; 40+ customers; acquired Hobel Bellows for ₹450 Cr; 51:49 JV in Middle East; 5 plants, 5.6 lakh sq ft, 150+ CNC | Unimech Aerospace (possible) |
| S8 | not given | ~1,00,000 | ~36 | ROCE 36%, ROE 29%, D/E 0.05 | Order book 18,200 Cr+; P75 submarines, next-gen warships | Mazagon Dock (likely) |
| S9 | Indo-MIM | ~43,000 | ~66 | ROCE 25%, ROE 23%, sales growth ~26% | 150+ customers, 80+ alloys, 200 mn+ components/yr; risks: US slowdown, customer concentration, premium valuation | Indo-MIM (named) |
| S10 | not given | ~28,000 | ~76 | Sales growth 53%, D/E "14" (likely 0.14; transcript may be wrong) | 350+ customers, 17 plants, 35+ export markets; China+1, auto electronics | an EMS company (not identified) |
| S11 | "CN DLM" | ~6,500 | ~79 | — | Highest-ever order book ₹2,600 Cr; low-volume high-value EMS | Cyient DLM (likely) |

**B. Rules**
| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R1 | [derived] Manufacturing quality screen: ROE ≥ ~22%, ROCE ≥ ~25%, D/E ≤ ~0.15, order book ≥ 2x revenue where applicable | investing | Indian mid/small caps | multi-year | number not given | number not given | number not given | Theme: manufacturing/defence/EMS/solar/specialty chem | Screener fundamentals, order books | partly | Theme to outperform | medium |
| R2 | High-entry-barrier niches (cryogenics, excipients, defence, mission-critical EMS) support long-term margins | investing | India | multi-year | n/a | n/a | n/a | Qualitative | — | no | — | medium |

**C. Forecasts to track**
- Management guidance: S1 FY27 growth 1.5–2x industry; S2 FY27+ 15–20% CAGR & 23–27% EBITDA; S3 FY27 ~20%, FY28 50%; S5 18–20%; S6 25,000 MT phase 1 → 1 lakh MT; S4 BESS etc. ~25% of revenue (no date).

**D. Comment**
Mostly a broker content piece; useful as a watchlist with fundamentals, but most names were cut from the transcript. Weakness: P/Es of 66–106x on several names leave little margin for guidance misses; no valuation rule given.

---

### Video 9: (title not given) | (channel not given) | 6Dd8zCD5rCg
Useful: YES

**A. Key points**
1. Long-dated short strangle: use ~1-year-out Nifty expiry (30 Dec option chain).
2. Sell the furthest available put (21,000 PE) and furthest available call (28,000 CE).
3. Trade 2 lots each side (not 1) so adjustments are possible later.
4. Margin ~₹3.58 lakh for 2 lots each; max profit ~₹93,000 ≈ 26% if Nifty never touches 21,000 or 28,000 in the year.
5. Entry premiums: put 256, call 370. [derived] (256+370) × 150 units ≈ ₹93,900 → matches 2 lots × 75 lot size.
6. Path: day ~7 (17 Jan) +1.9%; later put 330, call 289 (call +₹12,000, put −₹1,000); then 7.4% of margin; put 350 / call 105; 28 March 10 AM +₹45,000 with no adjustment.
7. Margin falls as VIX falls. Principle: book profit when it comes, don't leave it on the table.
8. Claim: 200/400/500-point gaps are no threat.

**B. Rules**
| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R1 | Sell furthest-OTM put and call on ~1-year Nifty expiry, 2 lots each | options | Nifty long-dated options | ~12 months | Sell lowest listed PE + highest listed CE (e.g. 21,000 PE / 28,000 CE) | number not given (adjust instead) | Book profit early (e.g. ₹45k by late March); hold to expiry if untouched | 2 lots each side; margin ~3.58 L | Long-dated Nifty option history (illiquid), VIX, margin history | partly | ~26%/yr if untouched | medium |

**C. Forecasts to track**
- Implicit: Nifty stays between 21,000 and 28,000 until 30 Dec expiry (year of expiry not stated; trade dated around late Dec, so likely Dec of following year).

**D. Comment**
Unusual: uses the LEAP-like yearly Nifty chain most retail ignores. Weakness: yearly options are very illiquid (wide spreads, hard exits), 26% is on margin that can expand sharply in a crash, and there is no stop — the "adjustment" plan is withheld (course pitch removed).

---

### Video 10: Most Option Sellers Fear Big Market Moves. This NIFTY Strategy Is Built for Them | Equity Income | 7vNq4k76vSk
Useful: PARTLY

**A. Key points**
1. Reverse iron fly: BUY ATM call and ATM put; SELL OTM call and put ~300 points away.
2. Strike example: "24,000 / 25,400 put" (transcript may be wrong).
3. Time exit: never hold more than 50% of time to expiry; exit at the halfway mark.
4. Example exit P&L 4,699.5 (units not given).
5. Claim: 90–95% of F&O traders lose. Mentions ₹2 options going to ₹200 within hours (gap events).

**B. Rules**
| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R1 | Reverse iron fly (long ATM straddle, short ±300 OTM wings), exit at 50% of time to expiry | options | Nifty | expiry cycle (days not given) | Buy ATM CE+PE, sell CE/PE ±300 pts | number not given | At 50% of DTE elapsed | Benefits from big moves | Nifty option chain history | yes | Loss < 50% because of time exit | medium |

**C. Forecasts to track**
- None.

**D. Comment**
Good testable idea (long-vol with capped upside and a hard time stop). Missing: which expiry/DTE at entry, and what triggers entry (IV level?). Long-vol structures bleed in quiet markets; the 50% time rule limits theta bleed.

---

### Video 11: How Pro Option Buyers Catch Big Nifty Gaps Without Guessing Direction | Trading Edge by PhonePe Invest | 9IADhg-bMSg
Useful: YES

**A. Key points**
1. Nifty, weekly expiry, option buying, fully rule-based (algo-able).
2. Logic claim: most Nifty gains come overnight (close→next open), intraday (open→close) contribution is negative ("of ~20,000 points, intraday −19,000"; transcript may be wrong).
3. At 9:20, mark one CE and one PE whose price is nearest ₹62.5; must be within ₹50–75, else no trade on that side.
4. Buy only when the marked option rises 50% from its 9:20 price (e.g. 50 → 75). Whichever side triggers first.
5. SL = 50% below entry price.
6. Target = +75 points (70–75) on the option premium.
7. If target not hit, hold overnight and exit next day at 9:25 regardless.
8. If both sides hit SL in one day, stop for the day.
9. 1 lot; margin ~₹3,800 (₹3,000–4,000).
10. Backtest 2019–2026, includes ₹20 brokerage, taxes, 0.5% slippage on entry and exit.
11. Claimed yearly returns on ₹3,000 base: 2019 ~₹34,000 (890%; [derived] 3,000→34,000 is ~1,000%, so numbers don't match — transcript may be wrong), 2020 1,800%, 2021 "200600%" (transcript may be wrong), then 1,800%, 400%, 2024 800–900%, last year 1,600%, current year 120% with 2 months left. One month made ₹28,000.

**B. Rules**
| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R1 | 9:20 ₹62.5 option +50% momentum buy | options | Nifty weekly options | intraday + overnight | Buy CE or PE (marked at 9:20, nearest ₹62.5, range 50–75) when it rises 50% from 9:20 price | 50% below entry | +75 premium points, else next day 9:25 | 1 lot; stop for day after both sides SL; skip side if no option in 50–75 | 1-min Nifty weekly option prices 2019–2026 | yes | 400–1,800%/yr on ₹3,000 base | high |
| R2 | Nifty overnight returns > intraday returns | macro | Nifty | daily | Buy 15:29, sell next 9:15 | n/a | n/a | — | Daily open/close | yes | Intraday contribution ≈ negative | high |

**C. Forecasts to track**
- None (strategy current-year result 120% with 2 months left — track year-end).

**D. Comment**
Best-specified rule in the packet. Weakness: percent returns on a ₹3,000 "margin" are meaningless (option buying needs full premium, ~₹75×lot ≈ ₹5k+ per trade, plus drawdown buffer); judge it by points/expectancy and max drawdown instead. Weekly expiry day changed (Thu → Tue) during the test window, which changes what "₹62.5 at 9:20" means by day of week.

---

### Video 12: Peter Lynch: The 5 Secrets to Outperforming the Market | Investor Center | AtNovSuU_MU
Useful: PARTLY

**A. Key points**
1. Lynch's Magellan fund: 29.2% annualised return (claim).
2. Be able to explain why you own a stock to a 10-year-old in 2 minutes or less; if not, don't own it.
3. Avoid fad/hot stocks priced on far-future growth projections.
4. Don't predict the economy: "13 minutes a year on economics, 10 wasted"; focus on company micro, not macro/rates.
5. Avoid "diworsification": holding 20–30% in stocks you don't understand drags returns.
6. Hold winners for 10-baggers; don't sell after 10–30% gains.

**B. Rules**
| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R1 | Only own stocks you can explain in ≤2 minutes | investing | any equity | long term | n/a | n/a | n/a | Qualitative | — | no | — | medium |
| R2 | Don't sell winners after 10–30% gain; let them run toward 10x | investing | equity | multi-year | n/a | n/a | Hold while thesis intact | — | Return distribution of winners | partly | 10-baggers drive returns | medium |
| R3 | Avoid hype stocks priced on far-future growth | investing | equity | long term | n/a | n/a | n/a | High P/E + hype (thresholds not given) | Valuation + sentiment data | partly | Fads underperform | low |

**C. Forecasts to track**
- None.

**D. Comment**
Classic Lynch, mostly generic. The "don't sell at +10–30%" is the only testable bit (compare profit-cap vs no-cap exits on a quality universe). Contrasts directly with Video 9's "book profits early" principle.

---

### Video 13: 9:15 Nifty Strategy | Earn Money in Morning Momentum | Bank nifty Daily Strategy | Fin Tricks | Av74JhFObSQ
Useful: PARTLY

**A. Key points**
1. At 9:15 open, immediately buy a PUT (PE), no waiting.
2. Hold 10–15 seconds max (exit preferred under 5 seconds if profit appears).
3. Logic: after a big gap-up, BTST holders book profit and trapped shorts exit → index drops right after open. Example drop ~25 index points; another 35 points.
4. Stop: exit if index goes above the opening price.
5. Claim: "99% chance" of the early drop if market is in a bearish trend; adds resistance zone + EMA (period not given) as confirmation.
6. Use very small lot size (1–2 lots); a lot-size increase wiped his profit.
7. Speaker has STOPPED using it due to slow internet and broker execution delays (1–3 seconds kills it).
8. Execution tip: keep exit (market order) ready on PC, enter via phone.

**B. Rules**
| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R1 | 9:15 open PE scalp after gap-up in a downtrend | intraday | Nifty / Bank Nifty options | seconds | Buy PE at 9:15:00 open | Index above day's open price | Within 5–15 seconds | Gap-up open; bearish trend; resistance overhead; EMA (period not given) | Tick-level index and option data at 9:15 | partly (needs tick data) | 99% drop chance in bearish trend | medium |

**C. Forecasts to track**
- None.

**D. Comment**
The gap-up fade effect is real and measurable, but a seconds-long retail scalp is dominated by spread and latency, which the speaker himself admits. Useful only as a data question: what is the median first-60-second move after gap-ups.

---

### Video 14: Master Scalping ||How to capture Big move || ~Mayank Raj | The Trade Room | CeHFDebhZwA
Useful: PARTLY

**A. Key points**
1. Discretionary live scalping, Nifty 50 and Bank Nifty option buying.
2. Size: "10000 quantity" (also "1,00,000"; transcript may be wrong); capital deployed ₹16–17 lakh.
3. Don't enter after 3 consecutive falling candles; wait for 1 pullback candle after a prior-bottom breakdown, then sell (support turned resistance).
4. SL: candle low/high ~10–12 points (option premium). Target ~15 points; initial 176 (1:1) then raised to 180.
5. One trade lost 10 points ≈ ₹99,000 (prior expected profit ~₹5 lakh, risk ~₹1 lakh).
6. No-trade zone when EMA is flat (period not given); set alerts above/below range instead (24,800 breakout level).
7. Rising India VIX favours option buyers.
8. Bank Nifty target zone 53,800–53,900 ("538 or 900", transcript may be wrong) from 53,650.
9. Claim: weekly hold options either go to zero or 2–3x; intraday holding gets you stopped out.

**B. Rules**
| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R1 | Sell (buy PE) on first pullback after prior-bottom breakdown, skip after 3 straight down candles | intraday | Nifty options | 1–5 min (not given) | After 1 pullback candle closes below broken support | Candle high (~10–12 premium pts) | ~1:1–1:1.5 (≈15 pts) | Not after 3 consecutive fall candles | 1-min OHLC | partly | — | medium |
| R2 | No trades while EMA is flat; trade only range breakout | intraday | Nifty, Bank Nifty | intraday | Break of range (alert levels) | number not given | number not given | EMA slope ~0 (period not given) | OHLC + EMA | partly | Flat EMA = overtrading zone | medium |
| R3 | Prefer option buying when India VIX is rising | options | Nifty | intraday | n/a | n/a | n/a | VIX up on day | India VIX intraday | yes | Buyers do better in rising VIX | medium |

**C. Forecasts to track**
- Nifty big move expected on breakout above 24,800 (date not given); Bank Nifty to ~53,900 (session-level).

**D. Comment**
Mostly a P&L show; extract only the "skip after 3 straight candles, wait for 1 pullback" and "flat EMA = no trade" filters. Position sizes are not comparable to retail.

---

### Video 15: The 3 Signals That Reveal the Strongest Sectors (Before They Rally) | (RS+RSI+DMA) | ROI_Engineers | CjADlQYhlgA
Useful: YES

**A. Key points**
1. Three signals per sector index: Relative strength (1-month/1-year returns vs Nifty and vs FD), 50 DMA vs 200 DMA, RSI.
2. 1-year examples: Nifty Metal ~50%, Nifty PSU Bank 32.6% (Union Bank 46%, Canara 43%, AU SFB 58%) — "strong sector lifts almost every stock"; Nifty IT −6.81% (lost to Nifty and FD).
3. Trend: price above 200 DMA = long-term trend intact; 50 DMA above 200 DMA = confirmation.
4. RSI 0–100, 50 midline. Bullish when RSI > 50 AND 50 DMA > 200 DMA.
5. RSI lookback by horizon: 60-day RSI for 1–1.5-year investing; 21-day RSI for 3–6 months; required level 50 or 60+. 14-day RSI (short term): needs 70–75+.
6. 60-day RSI at video time: highest Nifty Energy; lowest Nifty PSU Bank ~40–41.
7. Claim: Nifty 50 gained 50% from April 2023 to October 2024, catchable with 50/200 DMA + RSI.
8. Video recorded in April (year implied 2026 or 2025; not given).

**B. Rules**
| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R1 | Sector rotation filter: invest in sector stocks only if sector index RSI(60) > 50–60 and 50 DMA > 200 DMA and 1-yr return > Nifty | positional / investing | NSE sector indices → constituents | 1–1.5 yr | When all three true | number not given | number not given (implied: when conditions fail) | Outperforming Nifty and FD | Daily sector index closes | yes | Strong sectors make most stocks winners | high |
| R2 | Same with RSI(21) > 50–60 for 3–6 month horizon | positional | NSE sectors | 3–6 months | All conditions true | number not given | number not given | — | Same | yes | — | medium |
| R3 | Short-term: RSI(14) > 70–75 = strength (momentum, not overbought) | swing | NSE sectors | weeks | RSI(14) > 70–75 | number not given | number not given | — | Same | yes | — | medium |

**C. Forecasts to track**
- None explicit; implied bullish on Nifty Energy (highest 60-day RSI at recording), cautious on PSU Bank despite best 1-yr return.

**D. Comment**
Simple, cheap to backtest monthly across ~15 NSE sector indices. Unusual: treats RSI(14) > 70–75 as a buy-side strength signal, opposite of textbook "overbought". Weakness: 1-yr RS and 60-day RSI can disagree (PSU Bank top 1-yr return but lowest RSI), and no exit rule is given.

---

## 1. Top 10 most promising rules

1. **V11-R1 (₹62.5 option +50% trigger, SL 50%, +75 pts or next-day 9:25 exit)** — fully mechanical, cost-inclusive 7-year backtest claimed; easy to verify on 1-min option data.
2. **V3-R1 (first-hour 1H liquidity sweep)** — precise entry/SL/target and a 0.5% SL cap; testable on plain 1H data.
3. **V2-R1 (Monday 9:45 1:3:2 call ratio, ±1%, 5-day exit)** — defined-risk, no discretion, one trade per week.
4. **V6-R1/R2 (BB 20,2 + Heikin-Ashi alert candle, daily)** — EOD-only, mechanical, claimed 6,786 Nifty points in 2025.
5. **V15-R1 (sector RS + 50/200 DMA + RSI60 > 50)** — robust, low-turnover sector rotation that can feed stock selection.
6. **V11-R2 (overnight vs intraday Nifty returns)** — simple structural edge worth confirming; informs every other intraday rule.
7. **V10-R1 (reverse iron fly with 50%-time exit)** — rare long-vol structure with a hard time stop; testable.
8. **V4-R1 (9:30–9:45 candle breakout + 20-MA filter)** — ORB variant; needs an added exit but easy to test.
9. **V9-R1 (yearly far-OTM strangle)** — unusual instrument use; ~26% on margin if untouched, worth a tail-risk study.
10. **V1-R1 (gold vs real yields)** — macro anchor for any gold allocation; easy to test with public data.

## 2. CSV

```csv
packet,video_id,title,rule,type,market,timeframe,entry,stop,exit,conditions,data_needed,testable,claim,clarity
Packet_2026-12-03_10,-kN5MSVBEso,"Gold Price Forecast 2027: What the Big Banks Got Wrong About 2026","V1-R1 Gold falls when interest rates / real yields rise",macro,Gold (USD),monthly/quarterly,number not given,number not given,number not given,Rising policy rate or real yield,"Gold spot, Fed funds, US 10y real yield",yes,Higher rates negative for gold,medium
Packet_2026-12-03_10,-kN5MSVBEso,"Gold Price Forecast 2027: What the Big Banks Got Wrong About 2026","V1-R2 Judge bank gold targets by date made, rate assumption, number of revisions",other,Gold,n/a,n/a,n/a,n/a,Qualitative,Archive of bank forecasts and revisions,no,"Bank targets biased high (JPM 6300, UBS 5500, GS 4150 vs ~3900)",medium
Packet_2026-12-03_10,-kN5MSVBEso,"Gold Price Forecast 2027: What the Big Banks Got Wrong About 2026","V1-R3 Post-crash gold recovery faster when rates cut to near zero",macro,Gold,multi-year,n/a,n/a,n/a,Rate path after crash,"Gold history since 1970, Fed funds",partly,"2008 ~1.5y, 2011 ~9y, 1980 ~28y (2011 case contradicts)",low
Packet_2026-12-03_10,-tUu7LK3wkc,"The Option Selling Strategy That Needs 0 Adjustments | ft. Kundan Prajapati","V2-R1 HNI strategy: Monday 9:45 call ratio 1:3:2 at spot+200/+400/+600, 8 DTE",options,Nifty weekly options,"positional, max 5 days","Mon 9:45: buy 1 lot spot+200 CE, sell 3 lots spot+400 CE, buy 2 lots spot+600 CE; next-week Tuesday expiry (8 DTE)",-1% of deployed capital,"+1% of deployed capital, or exit after 5 days","Calls only; no chart filter; max credit 0.6% (meaning not given); no new trade until next Monday","Nifty 1-min option prices, spot at 9:45",yes,"Profit in 2-3 days most cases; 20-25%/yr target",high
Packet_2026-12-03_10,-tUu7LK3wkc,"The Option Selling Strategy That Needs 0 Adjustments | ft. Kundan Prajapati","V2-R2 Avoid put-side selling in positional option selling",options,Nifty,positional,n/a,n/a,n/a,"Gap-down probability > gap-up; IV spikes on falls","Nifty gap stats, India VIX",yes,Gap down more likely than gap up,medium
Packet_2026-12-03_10,-tUu7LK3wkc,"The Option Selling Strategy That Needs 0 Adjustments | ft. Kundan Prajapati","V2-R3 Max one trade per week; after exit wait for next Monday",options,Nifty,weekly,n/a,n/a,n/a,none,Trade log,yes,"~4 trades/month, lower costs",high
Packet_2026-12-03_10,-w0LCfL5Eqs,"The Most Powerful NIFTY Intraday Trading Strategy","V3-R1 First-hour (9:15-10:15) 1H range liquidity sweep reversal",intraday,Nifty index/futures,1H,"On close of a later 1H candle that wicks beyond first-hour high (short) or low (long) and closes back inside","Sweep candle high (short) / low (long), close-based","Nearer of 1:2 R or opposite first-hour extreme; else exit by 15:30","SL <= 0.50% of index; side invalid after a close beyond extreme; ignore gap/VIX","Nifty 1H OHLC (1-min for intrabar order)",yes,Accuracy not given,high
Packet_2026-12-03_10,-w0LCfL5Eqs,"The Most Powerful NIFTY Intraday Trading Strategy","V3-R2 Skip any trade whose SL exceeds 0.50% of index",intraday,Nifty,any,n/a,n/a,n/a,SL distance / index <= 0.5% (24000 -> 120 pts),OHLC,yes,Risk control,high
Packet_2026-12-03_10,0pWbe-Z-5Lg,"Advanced 09:45 Strategy for Nifty & Bank Nifty | 15-Min Option Trading Setup","V4-R1 Breakout of 9:30-9:45 15-min candle with 20-MA filter",intraday,"Nifty, Bank Nifty",15-min range / 3-min execution,"3-min close above 9:45 candle high (long) or below low (short)","Low of breakout candle, or previous candle low if small",number not given,"Long only above 20-period MA, short only below (MA type not given)","3-min and 15-min OHLC, 20 MA",partly,>80% success rate,medium
Packet_2026-12-03_10,2Y_GrlDjsmA,"NIFTY 50 BIG MOVE Coming? 🔥 இந்த LEVEL-ல் என்ன நடக்கப்போகுது? | Best Trade Setup","V5-R1 Direction set by first 15-min candle holding above/below key support",intraday,Nifty,15-min / 5-min,"Long if first 15-min candle holds support; short after strong 15-min rejection",number not given,"Next level (25751 / 26000-26020)",Discretionary levels; close 25893; break below 25864 triggers move,15-min OHLC + levels,partly,none,low
Packet_2026-12-03_10,2Y_GrlDjsmA,"NIFTY 50 BIG MOVE Coming? 🔥 இந்த LEVEL-ல் என்ன நடக்கப்போகுது? | Best Trade Setup","V5-R2 Fade gap-up into 26000-26020 resistance unless first 5-15 min pushes up",intraday,Nifty,5-15 min,Sell after rejection near 26000-26020,number not given,number not given,Gap-up open,"5-min OHLC, gap size",partly,none,low
Packet_2026-12-03_10,4VMQaVoK8Rk,"Nifty Trading Strategy बस 10 Minute लगेंगे | SAGAR SINHA","V6-R1 BB(20,2) + Heikin-Ashi alert candle at upper band -> short",swing,Nifty spot (trade via F&O),daily,"Sell on break below alert-date normal candle low","Alert-date normal candle high","Lower band (target 1) or opposite signal","Alert = first HA candle closing inside upper band without touching it after a touch; cancel if high breaks first","Daily OHLC, Heikin-Ashi, BB(20,2)",yes,"6786 Nifty pts in 2025; 10-yr backtest; max 1520 (unclear)",high
Packet_2026-12-03_10,4VMQaVoK8Rk,"Nifty Trading Strategy बस 10 Minute लगेंगे | SAGAR SINHA","V6-R2 BB(20,2) + Heikin-Ashi alert candle at lower band -> long",swing,Nifty spot (trade via F&O),daily,"Buy on break above alert-date normal candle high","Alert-date normal candle low","Upper band or opposite signal",Mirror of V6-R1,"Daily OHLC, Heikin-Ashi, BB(20,2)",yes,"6786 Nifty pts in 2025",high
Packet_2026-12-03_10,4sXunggT5_g,"The stupid Simple option buying strategy | Catch big moves Easily | Secret Revealed","V7-R1 Red bar breakout, buy ~Rs40 option",options,Nifty weekly options,5-min,"Price crosses above red bar high (CE) or below low (PE); red bar not defined","Previous candle low / close beyond 50% of previous candle (unclear)",Previous day high/low,"Ignore first candle; no shorts above 30 SMA","5-min OHLC, option chain, 30 SMA, prior-day H/L",partly,"30-500% ROI examples (500% math wrong)",low
Packet_2026-12-03_10,4sXunggT5_g,"The stupid Simple option buying strategy | Catch big moves Easily | Secret Revealed","V7-R2 30 SMA trend filter: above = longs only, below = shorts only",intraday,Nifty,5-min / 1-min,n/a,n/a,n/a,Price vs 30 SMA,OHLC,yes,none,medium
Packet_2026-12-03_10,4sXunggT5_g,"The stupid Simple option buying strategy | Catch big moves Easily | Secret Revealed","V7-R3 Buy ~Rs40 premium (delta ~0.3) for breakouts",options,Nifty,intraday,n/a,n/a,n/a,none,Option chain + greeks,yes,Max loss Rs10-12 per unit,medium
Packet_2026-12-03_10,62BKAz8olVE,"India's ₹20 Trillion Manufacturing Opportunity: 10 Stocks to Watch","V8-R1 [derived] Manufacturing quality screen: ROE >= ~22%, ROCE >= ~25%, D/E <= ~0.15, order book >= 2x revenue",investing,Indian mid/small caps,multi-year,number not given,number not given,number not given,"Themes: manufacturing, defence, EMS, solar, specialty chem; P/E 28-106x","Fundamentals, order books",partly,Theme index ~17% in 1 yr,medium
Packet_2026-12-03_10,62BKAz8olVE,"India's ₹20 Trillion Manufacturing Opportunity: 10 Stocks to Watch","V8-R2 Prefer high-entry-barrier niches (cryogenics, excipients, defence, mission-critical EMS)",investing,India,multi-year,n/a,n/a,n/a,Qualitative,none,no,Barriers protect margins,medium
Packet_2026-12-03_10,6Dd8zCD5rCg,title not given,"V9-R1 Sell furthest-OTM put and call on ~1-year Nifty expiry, 2 lots each",options,Nifty long-dated options,~12 months,"Sell lowest listed PE and highest listed CE (e.g. 21000 PE at 256, 28000 CE at 370)",number not given (adjustments),"Book profits early (Rs45k by 28 Mar), else expiry","2 lots each side; margin ~3.58 lakh","Long-dated option history, VIX, margin history",partly,"~26%/yr (Rs93k on 3.58L) if untouched",medium
Packet_2026-12-03_10,7vNq4k76vSk,"Most Option Sellers Fear Big Market Moves. This NIFTY Strategy Is Built for Them","V10-R1 Reverse iron fly, exit at 50% of time to expiry",options,Nifty,expiry cycle (DTE not given),"Buy ATM CE + PE, sell CE/PE ~300 pts OTM",number not given,At 50% of DTE elapsed,Benefits from big moves,Nifty option chain history,yes,Loss stays below 50% due to time exit,medium
Packet_2026-12-03_10,9IADhg-bMSg,"How Pro Option Buyers Catch Big Nifty Gaps Without Guessing Direction","V11-R1 9:20 Rs62.5 option +50% momentum buy",options,Nifty weekly options,intraday + overnight,"Mark CE and PE nearest Rs62.5 (must be 50-75) at 9:20; buy whichever rises 50% from 9:20 price",50% below entry,"+75 premium points, else sell next day 9:25","1 lot; stop for day if both sides hit SL; skip side outside 50-75","1-min Nifty weekly option prices 2019-2026",yes,"400-1800%/yr on Rs3000 base; costs + 0.5% slippage included",high
Packet_2026-12-03_10,9IADhg-bMSg,"How Pro Option Buyers Catch Big Nifty Gaps Without Guessing Direction","V11-R2 Nifty overnight return exceeds intraday return",macro,Nifty,daily,Buy 15:29,n/a,Sell next day 9:15,none,Daily open/close,yes,Intraday contribution roughly negative,high
Packet_2026-12-03_10,AtNovSuU_MU,"Peter Lynch: The 5 Secrets to Outperforming the Market","V12-R1 Only own stocks you can explain in 2 minutes",investing,Any equity,long term,n/a,n/a,n/a,Qualitative,none,no,Magellan 29.2% annualised,medium
Packet_2026-12-03_10,AtNovSuU_MU,"Peter Lynch: The 5 Secrets to Outperforming the Market","V12-R2 Don't sell winners after 10-30% gain; hold for 10-baggers",investing,Equity,multi-year,n/a,n/a,Hold while thesis intact,none,Return distribution of winners,partly,10-baggers drive returns,medium
Packet_2026-12-03_10,AtNovSuU_MU,"Peter Lynch: The 5 Secrets to Outperforming the Market","V12-R3 Avoid hype stocks priced on far-future growth",investing,Equity,long term,n/a,n/a,n/a,High P/E + hype (thresholds not given),Valuation + sentiment data,partly,Fads underperform,low
Packet_2026-12-03_10,Av74JhFObSQ,"9:15 Nifty Strategy | Earn Money in  Morning Momentum | Bank nifty Daily Strategy","V13-R1 Buy PE at 9:15 open after gap-up in downtrend, hold seconds",intraday,Nifty / Bank Nifty options,seconds,Buy PE at 9:15:00,Index above day's open,Within 5-15 seconds,"Gap-up; bearish trend; resistance; EMA (period not given); 1-2 lots","Tick data index + option at 9:15",partly,99% drop chance in bearish trend (speaker stopped using it),medium
Packet_2026-12-03_10,CeHFDebhZwA,"Master Scalping ||How to capture Big move || ~Mayank Raj","V14-R1 Buy PE on first pullback after prior-bottom breakdown; skip after 3 straight down candles",intraday,Nifty options,1-5 min (not given),After 1 pullback candle below broken support,"Candle high (~10-12 premium pts)","~1:1 to 1:1.5 (~15 pts)",Not after 3 consecutive fall candles,1-min OHLC,partly,none,medium
Packet_2026-12-03_10,CeHFDebhZwA,"Master Scalping ||How to capture Big move || ~Mayank Raj","V14-R2 No trades while EMA is flat; wait for range breakout",intraday,"Nifty, Bank Nifty",intraday,Break of range (e.g. 24800),number not given,number not given,EMA slope ~0 (period not given),OHLC + EMA,partly,Flat EMA zone causes overtrading,medium
Packet_2026-12-03_10,CeHFDebhZwA,"Master Scalping ||How to capture Big move || ~Mayank Raj","V14-R3 Prefer option buying on rising India VIX days",options,Nifty,intraday,n/a,n/a,n/a,VIX rising on day,India VIX intraday,yes,Buyers do better in rising VIX,medium
Packet_2026-12-03_10,CjADlQYhlgA,"The 3 Signals That Reveal the Strongest Sectors (Before They Rally) | (RS+RSI+DMA)","V15-R1 Sector filter: RSI(60) > 50-60 and 50 DMA > 200 DMA and 1-yr return > Nifty",positional,NSE sector indices,1-1.5 yr,When all three conditions true,number not given,number not given (implied: conditions fail),Outperform Nifty and FD,Daily sector index closes,yes,"Strong sectors lift most stocks; Nifty +50% Apr 2023-Oct 2024 catchable",high
Packet_2026-12-03_10,CjADlQYhlgA,"The 3 Signals That Reveal the Strongest Sectors (Before They Rally) | (RS+RSI+DMA)","V15-R2 Same with RSI(21) > 50-60 for 3-6 month horizon",positional,NSE sector indices,3-6 months,When all conditions true,number not given,number not given,none,Daily sector index closes,yes,none,medium
Packet_2026-12-03_10,CjADlQYhlgA,"The 3 Signals That Reveal the Strongest Sectors (Before They Rally) | (RS+RSI+DMA)","V15-R3 Short-term strength: RSI(14) > 70-75",swing,NSE sector indices,weeks,RSI(14) > 70-75,number not given,number not given,none,Daily sector index closes,yes,none,medium
```

ALL VIDEOS DONE: 15
