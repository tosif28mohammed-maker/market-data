# Packet_2026-12-06_06 — Analysis (24 videos)

Notes on reading: all inputs are filtered auto-transcripts (no Gemini notes in this packet). Hindi/Kannada lines were translated. Where a number looks garbled it is written as heard + "(transcript may be wrong)". "NG" = number not given.

---

### Video 1: This Nifty & Bank Nifty Intraday Strategy Will Change Your Trading | Trading Strategies for 2026 | Dhan ⚡ | 9PZ80V3L59I
Useful: YES

**A. Key points**
1. Timeframe fixed at 5-minute only (not 1, 10 or 15 min).
2. Indicators: 10 MA, 20 MA (EMA type) and a DEMA used as a trend filter (also says "TEMA double exponential", so the exact indicator is unclear; DEMA period: number not given).
3. Long stack: price > 10 MA > 20 MA (DEMA side for longs not spoken but implied: 20 MA > DEMA).
4. Short stack: price < 10 MA < 20 MA < DEMA.
5. Entry: price pulls back to the MA, then a bullish trigger (W pattern, bullish engulfing, morning star); buy on that candle's close. Shorts: M pattern / break of the low.
6. Stop: Nifty 10–15 points; BankNifty 35–50 points. Rupee SL "1000 to ₹100" (transcript may be wrong).
7. Target: 20–25 points with a 10–12 point SL (about 1:2); also "1:12 or day low" (likely 1:2, transcript may be wrong).
8. Time-zone sizing: Golden zone = full size (e.g. 10 lots; zone start/end times NG except it ends before the second zone); Silver zone = up to 2:00 PM, 7 lots (−30%); Bronze (after 2:00 PM) = 50% size or skip. Speaker personally stops at 2:00 PM.
9. Expects only 12–13 trade days per month with this filter (cuts overtrading).
10. CLAIM: 50–60% accuracy; DEMA filter adds at least +20% accuracy.

**B. Rules**
| # | Rule | Type | Market | TF | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R1 | MA-stack pullback long | intraday | Nifty, BankNifty | 5m | Price pulls to 10/20 MA, bullish engulfing/morning star/W; buy at candle close | Nifty 10–15 pts; BN 35–50 pts | 20–25 pts Nifty (~1:2) or day high | Price>10MA>20MA>DEMA (DEMA period NG) | 5m OHLC, MA/DEMA | yes | 50–60% acc; filter +20% | medium |
| R2 | MA-stack short | intraday | Nifty, BankNifty | 5m | Price<10MA<20MA<DEMA; M pattern / break of low | Above pattern high; 10–15 / 35–50 pts | 1:2 or day low | Same filter inverted | 5m OHLC | yes | same | medium |
| R3 | Time-of-day size scaling | intraday | Nifty, BankNifty | 5m | Golden zone full size; to 2:00 PM 70% size; after 2:00 PM 50% or no trade | n/a | n/a | Zone start times NG | Trade log by time | partly | Afternoon trades lose more | medium |

**C. Forecasts:** none.

**D. Comment:** The time-zone lot scaling is the only unusual part; the MA stack is standard. Confusion between DEMA/TEMA and no period given means you must pick parameters yourself. Fixed point SL ignores volatility (VIX/ATR).

---

### Video 2: How I Pick Stocks | Investing for Beginners in Share Market | Pushkar Raj Thakur | AkBa-zgKHrI
Useful: PARTLY

**A. Key points**
1. CLAIM: strategy cumulative return 956% vs Nifty 138% (period NG, probably ~2019–2026).
2. CLAIM year by year (strategy vs Nifty): 2019 12.2% vs 11.7%; 2020 42.6% vs 15%; then pairs 59% vs 23%, 34% vs 4%, 92% vs 20%, ~50% vs 9%; current year 6.8% vs Nifty 9.8% (years for middle pairs NG).
3. Losses were cut at −3% and −16% on individual stocks.
4. Exit mentioned after +49% return; other trades made 13–16%; individual winners 58%, 39%, 31%, 23%.
5. A stock trading near its 52-week low is referenced; comparison with Nifty Smallcap 100 (5-year return 1900% for one stock).
6. The actual selection criteria are not in the transcript.

**B. Rules**
| # | Rule | Type | Market | TF | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R1 | Undisclosed stock-pick strategy with cut-loss | investing | NSE stocks | years | NG | Cut at −3% to −16% (rule NG) | Some exits ~+49% | NG | Price history | no | 956% vs Nifty 138% | low |

**C. Forecasts:** none.

**D. Comment:** All numbers are performance claims with no rules, so nothing to backtest. Lagged Nifty in the latest year. Treat as marketing.

---

### Video 3: One Up On Wall Street (by Peter Lynch) | Best Investing Books | The Better Investor | BiVsw-pX3Tc
Useful: PARTLY

**A. Key points**
1. CLAIM: Lynch's Magellan fund 29.2% p.a., 1977–1990 (13 years).
2. CLAIM: 57% of mutual funds failed to beat the index in 2020.
3. Knowing the business = "90%" of stock picking.
4. Stalwarts: large companies growing profit 10–12%; sell after 30–50% gain in 1–2 years and rotate into a cheaper stalwart.
5. Fast growers: small aggressive firms growing 20–25%/yr (some >30%); land of 10-baggers, but extinction risk from competition.
6. Cyclicals: can lose >50% fast if bought in the wrong part of the cycle.
7. Red flag: company selling 80% of its product to one big customer.
8. Example: HUL gained 5% during the Covid crash, then gave little return after (defensive stalwart).
9. Size limit logic: a company growing revenue >25% p.a. for long eventually exceeds GDP of countries (growth must slow).

**B. Rules**
| # | Rule | Type | Market | TF | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R1 | Stalwart rotation | investing | Large caps | 1–2 yrs | Buy stalwart (profit growth 10–12%) at fair/cheap PE | NG | Sell at +30–50%, rotate to cheaper stalwart | Large cap, steady growth | EPS growth, PE | yes | 30–50% in 1–2 yrs | medium |
| R2 | Fast grower screen | investing | Small/mid caps | years | Profit growth >20% (20–25%) | NG | Sell when growth slows | Watch competition | EPS growth | partly | 10-bagger source | medium |
| R3 | Customer concentration filter | investing | All | n/a | Avoid if one customer ≥80% of sales | n/a | n/a | | Segment/customer disclosure | yes | | high |

**C. Forecasts:** none.

**D. Comment:** Stalwart +30–50% rotation rule is concrete and testable on Nifty 100 names. 2020 MF stat is US data, not Indian.

---

### Video 4: Peter Lynch | One Up On Wall Street | Complete Course | Market Debunk | BtVd1iS-RrA
Useful: PARTLY

**A. Key points**
1. Six categories: slow grower, stalwart, fast grower, cyclical, turnaround, asset play; classify before buying.
2. Fast growers 20–25%/yr = 10 to 100-bagger land, high risk.
3. PE as payback years: PE 40 = 40 years to earn back price; avoid excessively high PE. PE low for slow growers, high for fast growers, cyclicals in between.
4. Market-wide inflated PEs preceded the 1973–74 and 1987 drops.
5. Favourable attributes: no-growth industry (e.g. funerals); insiders buying; company buying back shares (massive buybacks after Oct 1987).
6. Avoid "diworsification" (profitable firms blowing money on acquisitions).
7. Balance sheet check: cash rising vs long-term debt falling = improving (Ford 1987 vs 1986).
8. Funded debt (bonds, 15–30 yr maturity) is safer than bank debt (callable).
9. Book value trap: 400m assets − 300m debt = 100m book; asset values may be overstated.
10. Use free cash flow (after normal capex), not plain cash flow.
11. Turnaround check: action taken (GM closed 5 plants, cut labour cost 20%).
12. Don't put money needed in a few years (e.g. college fees) into stocks.
13. ADP (9m paychecks/week, 180,000 clients, earnings up every year since 1961 IPO) as "user of tech benefits from falling tech costs".

**B. Rules**
| # | Rule | Type | Market | TF | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R1 | Balance sheet improvement | investing | All | annual | Buy when cash up YoY and long-term debt down YoY | NG | Story breaks | | Balance sheets | yes | | high |
| R2 | Insider buying + buyback | investing | All | months | Promoter/insider buying and/or buyback announced | NG | NG | | Insider trades, buybacks | yes | | medium |
| R3 | Avoid excessive PE | investing | All | n/a | Exclude very high PE (threshold NG; 40 cited as long payback) | n/a | n/a | | PE | partly | | medium |
| R4 | Free cash flow filter | investing | All | annual | Prefer positive FCF after normal capex | n/a | n/a | | Cash flow statement | yes | | high |

**C. Forecasts:** none.

**D. Comment:** Good qualitative checklist, all screenable on Screener.in. No numeric PE cut-off, so you must set one (e.g. PEG, see Video 13).

---

### Video 5: How To Select Stocks For Intraday Trading | Sagar Sinha | CtXMNGn6-vE
Useful: YES

**A. Key points**
1. "Vande Bharat" setup: skip first 3 five-minute candles (9:15–9:30) because of opening volatility.
2. Long only above PDH: need a 5-min candle CLOSE above previous day high.
3. Then a RED candle fully inside the previous candle (inside bar, high not broken).
4. Red inside candle volume must be lower than the breakout candle volume (e.g. 5,000 vs smaller).
5. Buy on break of the red candle's high; SL = red candle low.
6. Short mirror: below PDL, green inside bar with lower volume, sell on break of its low, SL its high (implied).
7. Setup can form anywhere above PDH, not only on the first breakout candle.
8. Risk: RPD (risk per day) = 1% of capital; RPT (risk per trade) fixed (example "₹1 lakh", transcript may be wrong); number of trades per day fixed in advance.
9. Process: Selection (valid reason) → Setup → Action with risk management.
10. Target: number not given.

**B. Rules**
| # | Rule | Type | Market | TF | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R1 | PDH breakout + red inside bar (Vande Bharat) | intraday | NSE stocks | 5m | 5m close > PDH; next red candle fully inside, volume lower; buy above red candle high | Red candle low | NG | Ignore 9:15–9:30 candles | 5m OHLCV, PDH | yes | | high |
| R2 | PDL breakdown + green inside bar | intraday | NSE stocks | 5m | 5m close < PDL; green inside bar, lower volume; sell below its low | Inside bar high | NG | Ignore first 3 candles | 5m OHLCV, PDL | yes | | medium |
| R3 | Daily loss cap | intraday | All | day | n/a | Stop trading at −1% of capital in a day | n/a | Trades per day fixed beforehand | P&L | yes | | high |

**C. Forecasts:** none.

**D. Comment:** Very codeable: breakout + low-volume inside bar is a clean pullback filter. Missing target, so test fixed R multiples (1R/2R/EOD exit).

---

### Video 6: Silver Super Cycle! | Andy Schectman | Smart Silver Trends | DGtt91MwBR8
Useful: NO — only macro narrative (China "Project Ensemble" tokenized 400 oz gold bars as collateral; idea of backing debt with gold), no testable numbers or rules.

---

### Video 7: Intraday Trading | How To Choose Right Stock For Trading | Sagar Sinha | DYXUb6S2rz0
Useful: PARTLY

**A. Key points**
1. No trade before 9:20 AM (speaker himself trades at 9:17–9:18 and 9:27 — contradiction).
2. Most losses happen between 9:15 and 9:45; phone silent in that window.
3. Myth busted: you don't need to wait till 10:30 (heard "103", transcript may be wrong) to trade.
4. Watchlist: after market at 3:30 PM spend 2 minutes; list from previous day "5% movers" (heard "25", transcript may be wrong).
5. At 9:15 open, pick stocks up more than 2% (via market-stats screener buckets: <2%, <3%, >5%, >10%).
6. Uses TV recommendations as an idea source (method NG).
7. Trades only 12–15 sessions a month.
8. CLAIM: SEBI data 90% of traders lose.

**B. Rules**
| # | Rule | Type | Market | TF | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R1 | Opening gainer selection | intraday | NSE F&O stocks | 1–5m | Stocks >+2% at 9:15, prior-day >5% movers; no entry before 9:20 | NG | NG | | Pre-open/opening % change | partly | | low |
| R2 | Avoid 9:15–9:45 | intraday | All | n/a | No new trades 9:15–9:45 (or before 9:20) | n/a | n/a | | Trade log by time | yes | Most losses in this window | medium |

**C. Forecasts:** none.

**D. Comment:** Selection idea only, no setup/stop/target. Speaker breaks his own 9:20 rule. Test R2 on your own trade log first.

---

### Video 8: The Silver Crash Explained Why It Falls Harder Than Gold | The Long Game Finance Decoded | DbYRoomPu5o
Useful: PARTLY

**A. Key points**
1. BlackRock (Nov): silver ~−50% from January peak; gold ~−23%; S&P 500 +12% same dates.
2. Silver Institute 2026: industrial use ~58% of silver demand in 2025 (higher beta to economy).
3. CME raised standard silver futures margin 11% → 15% (notice Jan 30, 2026, effective after close Feb 2, 2026).
4. Example: 40% decline on $1,000 position = $400 loss.

**B. Rules**
| # | Rule | Type | Market | TF | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R1 | Margin-hike risk-off signal | futures | Silver (COMEX/MCX) | days–weeks | Reduce/avoid longs when exchange raises margin ≥4 pct points | NG | NG | Silver near highs | CME/MCX margin history | yes | Margin hikes force liquidation | medium |

**C. Forecasts:** none.

**D. Comment:** Useful event study: test silver returns 5/10/20 days after each CME/MCX margin hike. Silver ~2x gold drawdown is consistent with its industrial share.

---

### Video 9: 7+ Years Backtested Data || Nifty Intraday Algo Strategy | TradBuilder | H6snDCl6iR0
Useful: YES

**A. Key points**
1. Nifty short strangle, entry exactly 9:25 AM, exit 3:25 PM.
2. Sell weekly CE and PE whose premium is closest to ₹30; 5 lots each.
3. SL ₹8 per leg (₹30 → ₹38), each leg independent.
4. Re-entry once "at cost": if stopped leg's premium comes back to ₹30, re-sell same strike.
5. Slippage + taxes modelled at "5%" (likely 0.5%, transcript may be wrong).
6. Margin ~₹1 lakh; pledge liquid/debt fund earning 6–7% yearly for margin.
7. CLAIM (all days, 2019–2026): win rate 66%, avg profit on winning trades "36%" (unit unclear), max DD 6.11%.
8. CLAIM 0DTE only: max DD 3.55%, but 2025 only ~2–2.5% yearly, 2026 negative, max DD 4%, expectancy <0.3 (transcript may be wrong).
9. CLAIM 1DTE: 2026 negative (~−2%), max DD 2.4%, expectancy 0.27.
10. Final tweaked version: win rate 71%, max DD 5% (from 6–6.5%), "202%" return since 2025 (transcript may be wrong).

**B. Rules**
| # | Rule | Type | Market | TF | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R1 | ₹30 premium short strangle with re-entry | options | Nifty weekly | intraday | 9:25 sell CE+PE nearest ₹30, 5 lots | ₹8 per leg (premium 38) | 3:25 PM; one re-entry per leg when premium back to ₹30 | Weekly expiry; also tested 0DTE/1DTE | 1-min option premium data 2019+ | yes | 66–71% win, max DD 5–6.11% | high |

**C. Forecasts:** none.

**D. Comment:** Fully specified and backtestable. Red flag: speaker's own numbers show edge decaying (2025 ~2%, 2026 negative) after SEBI weekly-expiry changes. Test 2024–2026 separately.

---

### Video 10: Why Is Silver Price Dropping During the Biggest Supply Shortage | Noble Gold Investments | HFrZl4oqq48
Useful: PARTLY

**A. Key points**
1. ~70% of silver supply is a by-product of copper, lead and zinc mining (supply can't react to silver price).
2. Demand drivers: solar, EVs, AI data centres, medical, defence electronics.
3. JP Morgan: physical deficit could widen to ~245 million oz.
4. Frank Holmes: silver miners priced as if silver heads to $122/oz.

**B. Rules**
| # | Rule | Type | Market | TF | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R1 | Miner-implied silver price gap | macro | Silver miners vs silver | months | Compare miner valuation-implied silver price vs spot | NG | NG | | Miner equities, spot | partly | Miners price $122 | low |

**C. Forecasts:** Deficit up to 245 Moz (JPM, date NG); miners pricing silver toward $122 (no date).

**D. Comment:** By-product supply point is valid and explains inelastic supply. Sponsor sells metals, so bias toward bullish narrative.

---

### Video 11: Stock Market Investing for Beginners | Warikoo Hindi | HNPbY6fSeo8
Useful: PARTLY

**A. Key points**
1. 1% per day ≈ 38x a year (CLAIM; correct only for 365 days; ~250 trading days ≈ 12x) — "not possible".
2. Equity allocation = 100 − age (age 25 → 75%; of ₹10,000/month → ₹7,500 into stocks).
3. Rule of 72: 72 / 12% = 6 years to double; ₹1 lakh at 12% for 20 years doubles roughly every 6 years.
4. Equity via index/large/small-cap growth MFs, expected ~12% (garbled).
5. Hold at least 5 years (transcript garbled).

**B. Rules**
| # | Rule | Type | Market | TF | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R1 | 100-minus-age allocation | investing | Equity MF | years | Equity % = 100 − age, rebalance yearly (implied) | n/a | n/a | Horizon ≥5 yrs | Index, debt returns | yes | ~12% equity return | medium |

**C. Forecasts:** none.

**D. Comment:** Generic; included only for the specific numbers. Transcript heavily garbled.

---

### Video 12: Silver Is About to Get WAY WORSE — Peter Schiff's Warning | Global Market Watch | IWedndI9bBE
Useful: PARTLY

**A. Key points**
1. Late Oct: silver −6%+ in one session to ~$49; gold −3.5%; Nasdaq −~3% same day (liquidation).
2. Gold +5% after US midterms, gave it all back in 4 trading days after hot CPI and Fed hinting bigger December hike.
3. AI ETFs −18–25%; CoreWeave −64% from peak.
4. "Gold down about 31% from yearly high near $3,850" (contradicts gold at $4,070; probably 3.1%, transcript may be wrong); silver into mid-$40s.
5. US debt interest ~$1.4T/yr, +$3T debt/yr; refinancing 300–400 bps higher.
6. CPI ~4% first 9 months vs 2.7% prior year.
7. Dow +4,400 then −2,000 points; Nasdaq −4%, yet gold held ~$4,070, silver ~$51.82, miners +~10%.
8. Mortgage 7.5% "historically normal"; housing built on 3–4%.
9. Prediction market: only 7% probability of a 2026 recession; more risk for 2027.
10. A single-day −6% silver move is normal for silver.

**B. Rules**
| # | Rule | Type | Market | TF | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R1 | Liquidation dip buy in metals | swing | Gold, silver | days–weeks | Buy metals after a day where silver ≤−6% and Nasdaq ≤−3% together | NG | NG | Long-term thesis intact | Daily metals + Nasdaq | yes | Liquidity-driven, not thesis break | medium |
| R2 | Gold resilience signal | swing | Gold miners | days | If equities fall ≥4% and gold holds, go long miners | NG | NG | | Daily data | partly | Miners +10% | low |

**C. Forecasts:** US inflation ~5% by end-2026; >7% in 2027 (Schiff). Recession more likely 2027 than 2026 (7% prob for 2026).

**D. Comment:** Cross-asset liquidation dip-buy is testable. Numbers conflict internally (31% vs gold at $4,070); Schiff has a permanent gold bias.

---

### Video 13: One Up On Wall Street Explained | Finance Dose | KfkgG17zcsw
Useful: PARTLY

**A. Key points**
1. Fast growers = 20%+ growth.
2. A hit product that is only 2% of profits won't move the stock; check its share of profits.
3. PE 12 is terrible for a slow grower, cheap for a fast grower.
4. PEG rule: PE = half the growth rate = great; PE = 2x growth rate = red flag.

**B. Rules**
| # | Rule | Type | Market | TF | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R1 | PEG screen | investing | All stocks | years | Buy if PE ≤ 0.5 × EPS growth % | NG | Avoid/sell if PE ≥ 2 × growth | Growth must be sustainable | PE, EPS growth (3–5y) | yes | | high |
| R2 | Product materiality | investing | All | n/a | Only act on product story if it is a meaningful share of profits (>2%) | n/a | n/a | Threshold beyond 2% NG | Segment data | partly | | medium |

**C. Forecasts:** none.

**D. Comment:** PEG ≤0.5 is the most concrete valuation rule in the packet; easy to backtest on NSE 500 with yearly rebalancing.

---

### Video 14: Silver Crash Ek Illusion Tha? 6 Dino Ka Sach Dekho | DHAN MANDI | M3Om6coaY2Q
Useful: PARTLY

**A. Key points**
1. Silver fell 53% from ATH (ATH heard "$18", later "118"; ATH = $118, transcript may be wrong).
2. 40% of the decline happened in 6 trading days (−20% one day, −21% next); the following 6 months added only 13%.
3. $50 was a ceiling for 56 years; silver broke above with decisive close, hit ATH within 3 months.
4. During the 53% crash silver never gave a weekly close below $50 (old resistance = new support).
5. History: one 90% collapse then 22-year bear; one 70% collapse lasting ~10 years.
6. Gold fell ~26% from ATH; slid through 10/15/20% and stopped at the 25% correction level.
7. Invalidation: any weekly close below $50 kills the bullish thesis.

**B. Rules**
| # | Rule | Type | Market | TF | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R1 | Broken multi-decade resistance as support | positional | Silver | weekly | Long while weekly closes stay above $50 | Weekly close < $50 | Target old ATH $118 | Old resistance flipped | Weekly silver prices | yes | Floor holds | high |
| R2 | Capitulation speed test | positional | Silver, gold | daily | If ≥40% of decline happens in ≤6 days and next months add little, selling exhausted → accumulate | NG | NG | | Daily prices | partly | | medium |
| R3 | 25% correction stop zone for gold | positional | Gold | daily | Buy near −25% from ATH | NG | NG | | Daily gold | partly | Gold stopped at 25% | low |

**C. Forecasts:** Silver to break ATH ~$118 "very soon" / asked whether within 12 months (from ~Dec 2026 → by Dec 2027). Thesis invalid on weekly close < $50.

**D. Comment:** Clear invalidation level is a plus. Conflicts with Video 12 (silver "mid-40s" in late Oct) — check actual weekly closes; if any was <$50 the thesis already failed.

---

### Video 15: The Last Time Central Banks Did This, Gold Went Vertical | Peter Schiff | The Wealth Metals | MHpc0N17zow
Useful: PARTLY

**A. Key points**
1. Real-rate logic: bond 4% − inflation 2% = +2% real (gold weak); bond 3% − inflation 4% = negative real (gold strong).
2. Fed funds reached ~20% in 1981; 2022 to mid-2023 Fed went near 0 → above 5%.
3. USD share of global reserves: >70% at 2000 → <60% recently (IMF).
4. US federal debt >$35T; interest cost ≥ defence spending.
5. Suggested gold allocation 5–10% as insurance.
6. Gold fell >40% from 2011 to 2015 (liquidity risk for gold holders).
7. Loss aversion: losses felt ~2x gains.

**B. Rules**
| # | Rule | Type | Market | TF | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R1 | Negative real rate = gold overweight | macro | Gold | monthly | Overweight gold when 10y yield − CPI < 0 | n/a | Underweight when real rate > +2% | | Yields, CPI, gold | yes | | high |
| R2 | Gold insurance sleeve | investing | Gold | years | Keep 5–10% of portfolio in gold | n/a | Rebalance (freq NG) | | Portfolio | yes | | medium |

**C. Forecasts:** none dated.

**D. Comment:** Real-rate rule is classic but testable in India too (G-sec yield − CPI vs MCX gold). Story-heavy video.

---

### Video 16: Fearless Silver Price Predictions: 2026–2032 | iBankerU | MkAY4DlMQB4
Useful: PARTLY

**A. Key points**
1. CLAIM: silver inflation beta 2–3x (inflation +1% → silver +2–3%).
2. Monetary component compounded 7% p.a. (75 × 1.07 = 80.25 yr1; 85.87 yr2).
3. Industrial demand growth 10% p.a. → demand +65–80% over 5–6 years.
4. Industrial uplift: 2027–28 ~20%, 2029–30 ~40%, 2031–32 50–70% (uses 60%).
5. 2027–28: ~$96 × supply multiplier 1.15 → $105–115.
6. 2029–30: monetary $92 + 40% industrial.
7. 2032: monetary $112.5 × 1.6 = $180 × supply multiplier 1.5 → $260–280.
8. Optional +40% adjustment for value lost since Jan 29 ATH.
9. Base case $250–300 silver by ~2032.

**B. Rules**
| # | Rule | Type | Market | TF | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R1 | Silver inflation beta | macro | Silver | yearly | Expect silver Δ ≈ 2–3 × CPI Δ | n/a | n/a | | CPI, silver history | yes | beta 2–3 | medium |

**C. Forecasts:** Silver $105–115 by 2027–28; ~$92 monetary base + 40% by 2029–30; $260–280 (base $250–300) by 2032.

**D. Comment:** Chain of multipliers with no fitted parameters; any error compounds. Inflation-beta claim is easy to falsify with historical data.

---

### Video 17: Class 53 – How to Find Good Stocks | Wealth Shala | Mr1Z1GUYukM
Useful: PARTLY

**A. Key points**
1. Idea source: CNBC Awaaz / Zee Business 8:00–8:30 AM (plan 8–9 AM); replay on YouTube if late.
2. Screen: market cap ₹1,000–10,000 Cr; PE around 15 (exact cut-off NG).
3. Promoter holding drop example 73% → 64% (treated as a check; direction of rule NG).
4. Most companies fail the 1–2 criteria in about 2 minutes.

**B. Rules**
| # | Rule | Type | Market | TF | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R1 | Small/mid cap value screen | investing | NSE/BSE | years | Mcap ₹1,000–10,000 Cr, PE ~≤15 | NG | NG | Promoter holding not falling (implied) | Mcap, PE, shareholding | partly | | low |

**C. Forecasts:** none.

**D. Comment:** Screen is incomplete; PE ≤15 alone ignores growth. Promoter drop 73→64% should be a red flag, but rule not stated.

---

### Video 18: Moving Average Trading Strategy In Kannada | Praveen Rajashekar | Q3I2Bja-Vzc
Useful: PARTLY

**A. Key points**
1. 20-day MA = average of last 20 closes.
2. Example DLF: price 908 vs MA 813, ~100 points gap called "~15%" (actually ~11.7%).
3. Large distance from MA implies stretched price (entry/exit rule NG).

**B. Rules**
| # | Rule | Type | Market | TF | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R1 | Avoid buying when price >~12–15% above 20DMA | swing | NSE stocks | daily | Avoid new longs when stretched (threshold implied) | NG | NG | | Daily OHLC | partly | | low |

**C. Forecasts:** none.

**D. Comment:** Too little in the transcript; percentage given is mathematically off.

---

### Video 19: This "First Candle Rule" Is The Easiest Intraday Trading Strategy | The Trading School | XWxaZBrx3QU
Useful: YES

**A. Key points**
1. Mark the first 1-hour Nifty candle (9:15–10:15).
2. Mark the upper wick and lower wick as zones; if a wick is large vs body, mark a line at that extreme and a zone on the other side.
3. After 10:15 switch to 5-min; only act on "strong" or "normal" candles (not small/neutral).
4. Long: 5-min breakout above the zone with confirming close; or retest of the zone after breakout.
5. Short: breakdown below the zone with confirming close, or rejection candle at the upper zone.
6. SL beyond the signal candle's wick (high for shorts, low for longs).
7. Target minimum 1:2.
8. Inside candle (within prior body) = pause, no trade.
9. Examples Nov 14, 18, 20, 21, 24, 25 (2026 implied): mostly 1:2 hit, one ~1:1.8.
10. Speaker says win rate unknown until 100 trades are tested.

**B. Rules**
| # | Rule | Type | Market | TF | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R1 | First 1h candle range breakout | intraday | Nifty | 1h + 5m | After 10:15, 5m strong candle closes above 1h high zone (long) or below 1h low zone (short) | Beyond signal candle extreme | ≥1:2 | Ignore inside/small candles | 5m + 1h OHLC | yes | Mostly 1:2 in examples | medium |
| R2 | First 1h candle rejection | intraday | Nifty | 5m | Rejection candle at 1h high zone → short; at low zone → long | Beyond rejection wick | ≥1:2 | Strong candle confirmation | 5m OHLC | partly | | medium |
| R3 | Retest entry | intraday | Nifty | 5m | After breakout, buy retest of the zone | Below retest candle low | ≥1:2 | | 5m OHLC | partly | | medium |

**C. Forecasts:** none.

**D. Comment:** Simple and codeable if "strong candle" is defined (e.g. body ≥60% of range). Examples are cherry-picked; honest that 100-trade test is needed.

---

### Video 20: ADX Trading Strategy: Entry, Exit & Stop-Loss | Rajesh Jain | Upsurge Club | b7-oxVP8tBc
Useful: PARTLY

**A. Key points**
1. Intraday: read trend on 15-min down to 1-min, not the daily chart.
2. DI− above DI+ = negative trend; DI+ follows candles, ADX reflects time/strength.
3. First 15-min candle ignores trend: it follows open=low / open=high behaviour.
4. If first 15-min candle is green and its high breaks → bullish for next ~1 hour even in a negative trend.
5. If green but high doesn't break in a negative trend → go short.
6. Red candle low break → bearish for next ~1 hour.
7. "Morning tea": trade the first 15-min candle (9:15–9:30), exit by 9:30; if trend strong (ADX rising), hold up to 1 hour.
8. Example: entry ~860–866, fell to ~830 (30 points) by 9:45, closed ~836 by 10:15.
9. Exit when the ADX/strength curve exits its line (exact rule NG).
10. Swing: use 125-minute chart. ADX period/threshold NG.

**B. Rules**
| # | Rule | Type | Market | TF | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R1 | First 15m candle high/low break | intraday | F&O stocks/index | 15m | Long on break of first 15m candle high if green; short on break of low if red | Opposite end of first candle (implied) | Hold up to 1 hour | Strength 1 hr after break | 15m OHLC | yes | Move lasts ~1 hr | medium |
| R2 | Failed green candle short | intraday | F&O stocks | 15m | Negative trend (DI−>DI+), first candle green, high not broken → short on low break | First candle high | 1 hour / EOD | | 15m OHLC + DMI | partly | | low |
| R3 | ADX trend hold | intraday | F&O stocks | 15m | Hold position while ADX rising with DI alignment | NG | Exit when ADX curve turns/exits | ADX period NG | DMI/ADX | partly | | low |

**C. Forecasts:** none.

**D. Comment:** "Break of first 15-min high/low works for ~1 hour" is a clean testable timing claim. ADX parts are vague and partly wrong (ADX doesn't "represent time").

---

### Video 21: 20/50 EMA Pullback Strategy: 55 Stocks Ka 20 Saal Backtest | Market Gurukul By Varun | dJxyeR4kZ0c
Useful: YES

**A. Key points**
1. Daily chart; trend via 20 & 50 EMA (uptrend implied 20 > 50, price above).
2. Pullback to 20 EMA.
3. Trigger: green candle closing above previous day high → enter next day at open.
4. SL: lowest low of last 5 days.
5. Target: 2R (twice risk).
6. Size: risk 1% of capital per trade (₹1 lakh account → ₹1,000; ₹30 risk → 33 shares).
7. Example Bajaj Finance July 2026: entry ₹1,014, target hit in 6 days, +2R ≈ ₹2,000.
8. Shorts only via futures (cash shorts can't be carried overnight); not for beginners.
9. BACKTEST CLAIM: Reliance 20 yrs, 96 trades, 34% win, −43% total.
10. BACKTEST CLAIM: 55 stocks, 4,800+ trades, 43% win, profitable in 45 of 55 stocks.
11. Sectors: FMCG too slow; metals & pharma drawdowns >50%; avoid low-volume small caps.
12. Filters tested on 22 stocks/20 yrs: Nifty filter, trailing exit, no-chase rule, volume, relative strength; trailing exit cut win rate 44% → 35%.
13. Average trade 24 days; ~5 setups per stock per year.

**B. Rules**
| # | Rule | Type | Market | TF | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R1 | 20/50 EMA pullback long | swing | NSE large caps | daily | Uptrend (20EMA>50EMA), pullback to 20EMA, green close > prior day high → buy next open | Lowest low of last 5 days | Fixed 2R | Avoid FMCG, metals, pharma, illiquid smallcaps; 1% risk | Daily OHLCV 20 yrs | yes | 43% win, profit in 45/55 stocks | high |
| R2 | No trailing stop on this system | swing | NSE | daily | same | same | Fixed 2R beats trailing | | same | yes | Trailing cut win 44→35% | high |

**C. Forecasts:** none.

**D. Comment:** Best-documented rule in the packet, includes a losing example (Reliance −43%) which adds credibility. Sector filter is chosen after seeing results — risk of overfitting; validate out-of-sample.

---

### Video 22: NIFTY 50 Trading | Profit 31,000 | Prajwaltrades01 | ef_Lez5Q2Gg
Useful: PARTLY

**A. Key points**
1. 30-min RSI bearish divergence (price higher high, RSI lower) as context.
2. Fibonacci retracement levels: 0.5 and "0.68" (likely 0.618, transcript may be wrong) as resistance.
3. If market opens at/near fib 0.5–0.618, plan a short for retracement.
4. Trigger: 5-min VWAP breakdown (checked on Nifty futures chart) → buy puts.
5. "100% covering move" / W pattern noted.
6. CLAIM: 50-50 chance at one level, 70% at another.
7. SL and target: number not given.

**B. Rules**
| # | Rule | Type | Market | TF | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R1 | Fib + RSI divergence + VWAP breakdown short | options | Nifty (futures chart, buy PE) | 30m + 5m | 30m bearish RSI divergence; open near fib 0.5–0.618; buy PE on 5m close below VWAP | NG | NG | | 30m/5m OHLCV, VWAP | partly | 70% at key level | low |

**C. Forecasts:** none.

**D. Comment:** Combination is reasonable but SL/target missing and fib anchor points subjective.

---

### Video 23: "0" Adjustment Hedging Strategy! | Pushkar Raj Thakur | gM3x9cqizfI
Useful: YES

**A. Key points**
1. Nifty monthly options, positional, no adjustments; duration 10–20 days (max 20).
2. Entry: last Friday of the month, after 3:00 PM (3:16 PM used), into NEXT month's monthly expiry.
3. Legs: buy 1 lot CE 300 pts OTM; sell 2 lots CE 600 pts OTM (1:2 call ratio); buy 1 lot CE 1,000 pts OTM as hedge.
4. Downside debit/credit must be within ±1% (examples: 0.5% credit, 0.3% credit).
5. Margin example: ₹2.08 lakh → ₹1.33 lakh with hedge (~₹1.5 lakh per set).
6. Target: +2.5% of deployed margin; SL: −3% MTM (hard); time exit: 21st of next month.
7. Breakeven on upside ~3.9–4% Nifty rise; downside risk ≈ small credit/debit.
8. Avoid weekly expiry (gamma spike); skip strikes with poor liquidity (round 50s).
9. CLAIMS: win rate >90%; 2025 backtest 8 months +17%, no losing month; avg profit ₹21,000, max ₹27,000; 2024 ~12%.
10. Paused Nov–Feb after expiry rule change (IV rising, premiums odd); resumed March.
11. Overall target 25–30%/yr: G-sec pledged for 7–8% + option selling ~2%/month.

**B. Rules**
| # | Rule | Type | Market | TF | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R1 | Monthly call ratio with far hedge | options | Nifty monthly | 10–20 days | Last Friday after 3 PM: +1 CE (spot+300), −2 CE (spot+600), +1 CE (spot+1000), next-month expiry | −3% of margin MTM | +2.5% of margin or 21st of next month | Downside debit/credit within ±1%; skip weekly; pause after regime/IV changes | Daily/intraday option chain data | yes | >90% win; 17% in 8 months | high |
| R2 | Pause after expiry-rule changes | options | Nifty | months | Skip new positions for ~3–4 months after major F&O rule change | n/a | n/a | IV rising, odd premiums | IV history | partly | | medium |

**C. Forecasts:** none.

**D. Comment:** Fully specified; downside bounded, risk is a fast >4% Nifty rally. Target 2.5% < SL 3%, so needs >54.5% win rate; >90% claim is from short sample (8 months).

---

### Video 24: One Up On Wall Street Summary (by Peter Lynch) | Wealthy Brain | h1Q6HftKvok
Useful: PARTLY

**A. Key points**
1. Slow growers 2–5% (India: 5–10%).
2. Stalwarts 10–12%.
3. Fast growers: Indian context 15–25%/yr = very good growth.
4. Newcomers buy in bull markets and sell when stocks fall 50–60%.
5. Big funds can't buy small companies (5% of a big fund = ₹1,000 Cr; ownership caps 5–10%) → small caps under-followed.
6. Avoid stocks bought only for fancy names (AI, green energy).
7. Promoter buying = confidence signal.

**B. Rules**
| # | Rule | Type | Market | TF | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R1 | India-adjusted growth buckets | investing | NSE | years | Fast grower = 15–25% EPS growth; stalwart 10–12%; slow 5–10% | n/a | n/a | | EPS growth | yes | | medium |
| R2 | Promoter buying signal | investing | NSE | months | Buy candidates with promoter open-market buying | NG | NG | | SAST/insider filings | yes | | medium |

**C. Forecasts:** none.

**D. Comment:** India-specific growth thresholds are a useful adaptation of Lynch. Rest overlaps Videos 3, 4, 13.

---

## 1. Top 10 most promising rules
1. **V21-R1 20/50 EMA pullback (daily)** — fully specified, 20-year 55-stock backtest with honest losers; easy to replicate.
2. **V9-R1 ₹30 premium Nifty strangle, ₹8 SL, one re-entry** — exact times/strikes/SL; but test 2024–2026 separately for edge decay.
3. **V23-R1 Monthly 1:2 call ratio + far hedge** — exact strikes, entry day/time, 2.5%/3%/21st exits; bounded downside.
4. **V5-R1 PDH breakout + low-volume red inside bar** — precise, codeable intraday pullback entry.
5. **V19-R1 First 1-hour candle breakout on 5m** — simple time-based range rule with 1:2 target.
6. **V13-R1 PEG ≤0.5 buy / ≥2 avoid** — clearest valuation rule, screenable yearly.
7. **V20-R1 First 15-min candle high/low break holds ~1 hour** — concrete timing claim, easy to falsify.
8. **V1-R3 Time-of-day lot scaling (cut after 2 PM)** — checkable on any intraday log; cheap risk reduction.
9. **V8-R1 Exchange margin-hike risk-off for silver** — clean event study on CME/MCX data.
10. **V14-R1 Silver weekly close >$50 floor** — clear invalidation level for positional silver.

## 2. CSV

```csv
packet,video_id,title,rule,type,market,timeframe,entry,stop,exit,conditions,data_needed,testable,claim,clarity
Packet_2026-12-06_06,9PZ80V3L59I,"This Nifty & Bank Nifty Intraday Strategy Will Change Your Trading","MA-stack pullback long",intraday,"Nifty, BankNifty",5m,"Pullback to 10/20 MA then bullish engulfing/morning star/W; buy at candle close","Nifty 10-15 pts; BankNifty 35-50 pts","20-25 pts Nifty (~1:2) or day high","Price>10MA>20MA>DEMA (DEMA period not given)","5m OHLC, EMA, DEMA",yes,"50-60% accuracy; DEMA filter +20%",medium
Packet_2026-12-06_06,9PZ80V3L59I,"This Nifty & Bank Nifty Intraday Strategy Will Change Your Trading","MA-stack short",intraday,"Nifty, BankNifty",5m,"Price<10MA<20MA<DEMA; M pattern or break of low","Above pattern high; 10-15 / 35-50 pts","1:2 or day low","Inverse stack","5m OHLC, EMA, DEMA",yes,"50-60% accuracy",medium
Packet_2026-12-06_06,9PZ80V3L59I,"This Nifty & Bank Nifty Intraday Strategy Will Change Your Trading","Time-of-day lot scaling",intraday,"Nifty, BankNifty",5m,"Full size in golden zone; 70% size until 2:00 PM; 50% or none after 2:00 PM",n/a,n/a,"Golden zone start/end not given","Trade log with timestamps",partly,"Afternoon trades lose more",medium
Packet_2026-12-06_06,AkBa-zgKHrI,"How I Pick Stocks","Undisclosed stock-pick strategy with cut-loss",investing,"NSE stocks",years,"number not given","Cut at -3% to -16%","Some exits near +49%","Rules not given","Price history",no,"956% vs Nifty 138%",low
Packet_2026-12-06_06,BiVsw-pX3Tc,"One Up On Wall Street (Peter Lynch) Book Summary","Stalwart rotation",investing,"Large caps",1-2 yrs,"Buy stalwart with 10-12% profit growth at fair PE","number not given","Sell at +30-50% and rotate to cheaper stalwart","Large cap steady grower","EPS growth, PE",yes,"30-50% in 1-2 years",medium
Packet_2026-12-06_06,BiVsw-pX3Tc,"One Up On Wall Street (Peter Lynch) Book Summary","Fast grower screen",investing,"Small/mid caps",years,"Profit growth >20% (20-25%)","number not given","Sell when growth slows","Watch competition","EPS growth",partly,"10-bagger source",medium
Packet_2026-12-06_06,BiVsw-pX3Tc,"One Up On Wall Street (Peter Lynch) Book Summary","Customer concentration filter",investing,All,n/a,"Avoid if one customer >=80% of sales",n/a,n/a,,"Customer/segment disclosure",yes,,high
Packet_2026-12-06_06,BtVd1iS-RrA,"Peter Lynch One Up On Wall Street Complete Course","Balance sheet improvement",investing,All,annual,"Cash up YoY and long-term debt down YoY","number not given","Story breaks",,"Balance sheets",yes,,high
Packet_2026-12-06_06,BtVd1iS-RrA,"Peter Lynch One Up On Wall Street Complete Course","Insider buying + buyback",investing,All,months,"Promoter/insider buying and/or buyback","number not given","number not given",,"Insider trades, buyback data",yes,,medium
Packet_2026-12-06_06,BtVd1iS-RrA,"Peter Lynch One Up On Wall Street Complete Course","Avoid excessive PE",investing,All,n/a,"Exclude very high PE (threshold not given; PE 40 = 40 yr payback)",n/a,n/a,,PE,partly,,medium
Packet_2026-12-06_06,BtVd1iS-RrA,"Peter Lynch One Up On Wall Street Complete Course","Free cash flow filter",investing,All,annual,"Positive FCF after normal capex",n/a,n/a,,"Cash flow statement",yes,,high
Packet_2026-12-06_06,CtXMNGn6-vE,"How To Select Stocks For Intraday Trading (Sagar Sinha)","PDH breakout + red inside bar",intraday,"NSE stocks",5m,"5m close > PDH; next red candle fully inside with lower volume; buy above its high","Red candle low","number not given","Skip first 3 candles (9:15-9:30)","5m OHLCV, PDH",yes,,high
Packet_2026-12-06_06,CtXMNGn6-vE,"How To Select Stocks For Intraday Trading (Sagar Sinha)","PDL breakdown + green inside bar",intraday,"NSE stocks",5m,"5m close < PDL; green inside bar with lower volume; sell below its low","Inside bar high","number not given","Skip first 3 candles","5m OHLCV, PDL",yes,,medium
Packet_2026-12-06_06,CtXMNGn6-vE,"How To Select Stocks For Intraday Trading (Sagar Sinha)","Daily loss cap 1%",intraday,All,day,n/a,"Stop trading at -1% of capital per day",n/a,"Trades per day fixed in advance","Daily P&L",yes,,high
Packet_2026-12-06_06,DYXUb6S2rz0,"Intraday Trading How To Choose Right Stock (Sagar Sinha)","Opening gainer selection",intraday,"NSE F&O stocks",1-5m,"Stocks >+2% at 9:15 plus prior-day >5% movers; no entry before 9:20","number not given","number not given",,"Opening % change data",partly,,low
Packet_2026-12-06_06,DYXUb6S2rz0,"Intraday Trading How To Choose Right Stock (Sagar Sinha)","Avoid 9:15-9:45 window",intraday,All,n/a,"No new trades 9:15-9:45 (or before 9:20)",n/a,n/a,,"Trade log with timestamps",yes,"Most losses in this window",medium
Packet_2026-12-06_06,DbYRoomPu5o,"The Silver Crash Explained Why It Falls Harder Than Gold","Margin-hike risk-off signal",futures,"Silver COMEX/MCX",days-weeks,"Reduce/avoid longs after exchange margin hike of >=4 pct points","number not given","number not given","Silver near highs","CME/MCX margin history, prices",yes,"Margin hikes force liquidation (11%->15% Feb 2 2026)",medium
Packet_2026-12-06_06,H6snDCl6iR0,"7+ Years Backtested Data Nifty Intraday Algo Strategy","Rs30 premium short strangle with re-entry",options,"Nifty weekly",intraday,"9:25 AM sell CE and PE nearest Rs30 premium, 5 lots each","Rs8 per leg (premium 38)","3:25 PM; one re-entry per leg when premium returns to Rs30","Weekly; 0DTE/1DTE variants","1-min option premium data 2019+",yes,"66-71% win; max DD 5-6.11%; 2025-26 weak",high
Packet_2026-12-06_06,HFrZl4oqq48,"Why Is Silver Price Dropping During the Biggest Supply Shortage","Miner-implied silver price gap",macro,"Silver miners vs silver",months,"Compare miner-implied silver price vs spot","number not given","number not given",,"Miner equities, spot silver",partly,"Miners price silver toward $122",low
Packet_2026-12-06_06,HNPbY6fSeo8,"Stock Market Investing for Beginners (Warikoo)","100-minus-age allocation",investing,"Equity MF",years,"Equity % = 100 - age",n/a,"Rebalance (frequency not given)","Horizon >=5 yrs","Index and debt returns",yes,"~12% equity return",medium
Packet_2026-12-06_06,IWedndI9bBE,"Silver Is About to Get WAY WORSE Peter Schiff","Liquidation dip buy in metals",swing,"Gold, silver",days-weeks,"Buy after day with silver <=-6% and Nasdaq <=-3%","number not given","number not given","Long-term thesis intact","Daily metals and Nasdaq",yes,"Liquidity-driven selloff, not thesis break",medium
Packet_2026-12-06_06,IWedndI9bBE,"Silver Is About to Get WAY WORSE Peter Schiff","Gold resilience -> miners long",swing,"Gold miners",days,"If equities fall >=4% and gold holds, buy miners","number not given","number not given",,"Daily data",partly,"Miners +10%",low
Packet_2026-12-06_06,KfkgG17zcsw,"One Up On Wall Street Explained (Finance Dose)","PEG screen",investing,All,years,"Buy if PE <= 0.5 x EPS growth %","number not given","Avoid/sell if PE >= 2 x growth","Sustainable growth","PE, 3-5y EPS growth",yes,,high
Packet_2026-12-06_06,KfkgG17zcsw,"One Up On Wall Street Explained (Finance Dose)","Product materiality check",investing,All,n/a,"Act on product story only if meaningful share of profits (>2%)",n/a,n/a,"Threshold beyond 2% not given","Segment data",partly,,medium
Packet_2026-12-06_06,M3Om6coaY2Q,"Silver Crash Ek Illusion Tha? 6 Dino Ka Sach Dekho","Silver $50 weekly floor",positional,Silver,weekly,"Long while weekly closes stay above $50","Weekly close < $50","Old ATH ~$118","56-year resistance flipped to support","Weekly silver prices",yes,"Floor holds; ATH break soon",high
Packet_2026-12-06_06,M3Om6coaY2Q,"Silver Crash Ek Illusion Tha? 6 Dino Ka Sach Dekho","Capitulation speed test",positional,"Silver, gold",daily,"If >=40% of decline happens in <=6 days and next months add little, accumulate","number not given","number not given",,"Daily prices",partly,"40% in 6 days then only 13% in 6 months",medium
Packet_2026-12-06_06,M3Om6coaY2Q,"Silver Crash Ek Illusion Tha? 6 Dino Ka Sach Dekho","Gold 25% correction zone",positional,Gold,daily,"Buy near -25% from ATH","number not given","number not given",,"Daily gold",partly,"Gold stopped at 25%",low
Packet_2026-12-06_06,MHpc0N17zow,"The Last Time Central Banks Did This Gold Went Vertical","Negative real rate gold overweight",macro,Gold,monthly,"Overweight gold when 10y yield - CPI < 0",n/a,"Underweight when real rate > +2%",,"Yields, CPI, gold",yes,,high
Packet_2026-12-06_06,MHpc0N17zow,"The Last Time Central Banks Did This Gold Went Vertical","Gold insurance sleeve 5-10%",investing,Gold,years,"Hold 5-10% of portfolio in gold",n/a,"Rebalance (frequency not given)",,Portfolio,yes,,medium
Packet_2026-12-06_06,MkAY4DlMQB4,"Fearless Silver Price Predictions 2026-2032","Silver inflation beta",macro,Silver,yearly,"Expect silver change = 2-3 x CPI change",n/a,n/a,,"CPI, silver history",yes,"Beta 2-3; $250-300 by 2032",medium
Packet_2026-12-06_06,Mr1Z1GUYukM,"Class 53 How to Find Good Stocks (Wealth Shala)","Small/mid cap value screen",investing,"NSE/BSE",years,"Mcap Rs1,000-10,000 Cr and PE ~<=15","number not given","number not given","Promoter holding not falling (implied)","Mcap, PE, shareholding",partly,,low
Packet_2026-12-06_06,Q3I2Bja-Vzc,"Moving Average Trading Strategy In Kannada","Avoid stretched price vs 20DMA",swing,"NSE stocks",daily,"Avoid new longs when price ~12-15% above 20DMA","number not given","number not given",,"Daily OHLC",partly,,low
Packet_2026-12-06_06,XWxaZBrx3QU,"First Candle Rule Intraday Trading Strategy","First 1h candle breakout",intraday,Nifty,"1h + 5m","After 10:15 a strong 5m candle closes above 1h high zone (long) or below low zone (short)","Beyond signal candle extreme","Minimum 1:2","Ignore inside/small candles","5m and 1h OHLC",yes,"Mostly 1:2 in examples",medium
Packet_2026-12-06_06,XWxaZBrx3QU,"First Candle Rule Intraday Trading Strategy","First 1h candle rejection",intraday,Nifty,5m,"Rejection candle at 1h high zone -> short; at low zone -> long","Beyond rejection wick","Minimum 1:2","Strong candle confirmation","5m OHLC",partly,,medium
Packet_2026-12-06_06,XWxaZBrx3QU,"First Candle Rule Intraday Trading Strategy","Zone retest entry",intraday,Nifty,5m,"After breakout buy retest of zone","Below retest candle low","Minimum 1:2",,"5m OHLC",partly,,medium
Packet_2026-12-06_06,b7-oxVP8tBc,"ADX Trading Strategy Entry Exit Stop-Loss (Rajesh Jain)","First 15m candle high/low break",intraday,"F&O stocks, index",15m,"Long on break of first 15m high if green; short on break of low if red","Opposite end of first candle (implied)","Hold up to 1 hour","Strength lasts ~1 hr after break","15m OHLC",yes,"Move lasts ~1 hour",medium
Packet_2026-12-06_06,b7-oxVP8tBc,"ADX Trading Strategy Entry Exit Stop-Loss (Rajesh Jain)","Failed green first candle short",intraday,"F&O stocks",15m,"DI- > DI+, first 15m candle green, high not broken -> short on low break","First candle high","1 hour or EOD",,"15m OHLC, DMI",partly,,low
Packet_2026-12-06_06,b7-oxVP8tBc,"ADX Trading Strategy Entry Exit Stop-Loss (Rajesh Jain)","ADX trend hold",intraday,"F&O stocks",15m,"Hold while ADX rising with DI alignment","number not given","Exit when ADX curve turns","ADX period not given","DMI/ADX",partly,,low
Packet_2026-12-06_06,dJxyeR4kZ0c,"20/50 EMA Pullback Strategy 55 Stocks 20 Year Backtest","20/50 EMA pullback long",swing,"NSE large caps",daily,"20EMA>50EMA, pullback to 20EMA, green close > prior day high; buy next open","Lowest low of last 5 days","Fixed 2R","1% risk; avoid FMCG/metals/pharma/illiquid smallcaps","Daily OHLCV 20 yrs",yes,"43% win; profitable in 45/55 stocks; avg 24 days",high
Packet_2026-12-06_06,dJxyeR4kZ0c,"20/50 EMA Pullback Strategy 55 Stocks 20 Year Backtest","Fixed 2R instead of trailing exit",swing,NSE,daily,"Same as pullback rule","Lowest low of last 5 days","Fixed 2R (no trailing)",,"Daily OHLCV",yes,"Trailing cut win rate 44% -> 35%",high
Packet_2026-12-06_06,ef_Lez5Q2Gg,"NIFTY 50 Trading Profit 31000 Intraday","Fib + RSI divergence + VWAP breakdown put buy",options,"Nifty (futures chart, buy PE)","30m + 5m","30m bearish RSI divergence; open near fib 0.5-0.618; buy PE on 5m close below VWAP","number not given","number not given",,"30m/5m OHLCV, VWAP",partly,"70% at key level",low
Packet_2026-12-06_06,gM3x9cqizfI,"0 Adjustment Hedging Strategy","Monthly call ratio with far hedge",options,"Nifty monthly",10-20 days,"Last Friday of month after 3 PM: +1 CE spot+300, -2 CE spot+600, +1 CE spot+1000, next-month expiry","-3% of margin MTM","+2.5% of margin or 21st of next month","Downside debit/credit within +/-1%; no weekly; pause after rule/IV regime change","Option chain history",yes,">90% win; 17% in 8 months; 2024 ~12%",high
Packet_2026-12-06_06,gM3x9cqizfI,"0 Adjustment Hedging Strategy","Pause after F&O rule change",options,Nifty,months,"Skip new positions ~3-4 months after major expiry rule change",n/a,n/a,"IV rising, abnormal premiums","IV history",partly,,medium
Packet_2026-12-06_06,h1Q6HftKvok,"One Up On Wall Street Summary (Wealthy Brain)","India-adjusted Lynch growth buckets",investing,NSE,years,"Fast grower 15-25% EPS growth; stalwart 10-12%; slow 5-10%",n/a,n/a,,"EPS growth",yes,,medium
Packet_2026-12-06_06,h1Q6HftKvok,"One Up On Wall Street Summary (Wealthy Brain)","Promoter buying signal",investing,NSE,months,"Shortlist stocks with promoter open-market buying","number not given","number not given",,"SAST/insider filings",yes,,medium
```

ALL VIDEOS DONE: 24
