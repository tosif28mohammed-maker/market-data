# Packet_2026-12-14_03 — Answer

---

### Video 1: 133: Building Mean Reversion trading strategies with Cesar Alvarez – Part 3 [AUDIO ONLY] | Better System Trader | eToQHnmJ8HU
Useful: YES

A. Key points
1. Best-working mean-reversion (MR) entries he has seen: very low 2-period RSI, "very low" = usually RSI(2) < 1.
2. Another good entry: ConnorsRSI < 5.
3. If RSI(2) < 1 gives too few trades, relax to RSI(2) < 1.5 or < 2.
4. He does not use support/resistance, pivots (floor trader, Camarilla) or market profile, because they are hard to measure precisely.
5. Limit-entry testing: example with max 10 positions; if 3 slots are empty, fill them with ranked limit orders placed 5% below the previous close.
6. Watch out: entry rules can spend all cash on one day, which concentrates risk and blocks good trades on the next few days.
7. Sector cap: tested removing biotech or capping biotech at ≤ 20% of account. Over-weight works in your favour ~90% of the time, but ~10% of the time it causes extra pain. Rule: never more than 20% or 25% in any one thing.
8. Observation (quoted from another researcher): once the market has stayed below or above the 5-day MA for 6 or 7 days, it tends to keep going until day 15, 16 or 17; trading with that move was the most profitable trade.
9. He avoids some of that risk with an N-bar exit (N not given).
10. Entry/exit on close vs next open: over roughly the last 10 years, exiting on the close was better on average, but not every year. He does not trade the close himself (needs data ~15 min before close, scans, and orders in the last 5 minutes; internet failures etc.).
11. He enters with a TWAP order within the first 30 minutes after the open (Interactive Brokers).
12. A rule excluding stocks after a big daily gap-down (earnings warnings, CEO resignation) had very little effect on results in his tests (tested for other, non-MR strategies).
13. Volume has not meaningfully improved returns or cut drawdowns in any of his MR, breakout or trend-following strategies. He doesn't use VWAP.
14. Combining entries: fine if both are MR and strict, e.g. RSI(2) < 5 (or < 1) AND close is a 20-day low. Example from a questioner: RSI(2) < 10 OR 7-day lowest close.
15. If different entries need different exits, split them into separate strategies.
16. MR trades still work when the market is below its 200-day MA.
17. MR exits he still uses: RSI(2) > 50 or > 70, or close crossing back above the 5-period MA.
18. Large losses (−50%) in MR trades happened overnight (gap), never intraday. Sizing test: "If this stock opens −50% tomorrow, can I keep trading?" Outside S&P 100 (e.g. Russell 3000 small caps) this will happen soon.
19. He mostly doesn't short: shorts in small stocks can gap up 100%+ overnight.
20. Short MR: you can't just mirror long rules; make them more extreme. Long RSI(2) < 10 → short RSI(2) > 99 AND above it for ≥ 3 days. Long "5% below 5-period MA" → short "10% above 5-period MA for 3–4 days".
21. Intraday profit targets worked well on his short strategies (number not given).
22. Expectations: CAGR over the last 10 years ≥ 15–18% for ETFs / S&P 100/500 stocks; 25–30% for low-volume stocks. Drawdown: he does not like to see a backtest DD below 15% (looks too good) and not above 35% (transcript cut off here).

B. Rules
| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1.1 | RSI(2) extreme-oversold long | swing | US stocks/ETFs (test on Nifty 200 stocks) | daily | Buy when RSI(2) < 1 (relax to < 1.5 or < 2 if too few trades) | none stated (sizing for −50% gap) | RSI(2) > 50 or > 70, OR close > 5-period MA, OR N-bar exit (N not given) | works even below 200-DMA | daily OHLC | yes | among the best MR entries he has seen | high |
| 1.2 | ConnorsRSI long | swing | US stocks | daily | Buy when ConnorsRSI < 5 | none stated | same exits as 1.1 | – | daily OHLC, ConnorsRSI(3,2,100) | yes | "another good indicator" | high |
| 1.3 | Double-strict MR | swing | US stocks | daily | RSI(2) < 5 (or < 1) AND close = 20-day lowest close | none stated | same exits as 1.1 | both conditions strict | daily OHLC | yes | – | high |
| 1.4 | Limit entry below close with slot ranking | swing | US stocks | daily | Place buy limit at prior close × 0.95 for setups, ranked, only for empty slots (max 10 positions) | none stated | as per strategy | avoid spending all cash in one day | daily OHLC, ranking metric (not given) | yes | – | medium |
| 1.5 | Sector/single-name cap | other (risk) | any | – | – | – | – | max 20–25% of account in one sector/item (e.g. biotech) | sector tags | yes | overweight helps 90% of the time, hurts 10% | high |
| 1.6 | 5-day-MA streak continuation | swing | US index | daily | After 6–7 consecutive closes below (or above) 5-day MA, trade in direction of the streak | not given | around day 15–17 of streak | – | daily close, 5-DMA | yes | most profitable trade in that study (quoted researcher) | medium |
| 1.7 | Short MR, exaggerated | swing | US stocks | daily | Short when RSI(2) > 99 for ≥ 3 days, OR close ≥ 10% above 5-MA for 3–4 days | not given (beware 100% gaps) | intraday profit target (size not given) | avoid small caps | daily OHLC | yes | intraday targets worked well | medium |
| 1.8 | Execution: TWAP first 30 min | other | US stocks | intraday execution | Enter via TWAP over first 30 minutes after open | – | – | vs. close entry: close better on avg over 10 yrs, not every year | intraday data | partly | close-exit better on average (10 yrs) | medium |
| 1.9 | Gap-down / volume filters add little | other | US stocks | daily | – | – | – | excluding big gap-downs and adding volume had little effect | daily OHLCV | yes | CLAIM: little impact | medium |

C. Forecasts to track: none.

D. Comment: Very concrete thresholds (RSI2 < 1, ConnorsRSI < 5, 5% limit, 99/3-day short) — rare quality. Weakness: no stop-loss in MR (risk handled only by sizing); "6–7 days beyond 5-DMA → continues to day 15–17" is a second-hand claim with no stats. For India, check on Nifty 200 with STT/slippage, since RSI(2) < 1 gives few trades.

---

### Video 2: How Trading Like an Idiot Makes Me Daily Consistent Returns (15 Minutes a Day) | Upsurge Club | fiHr0iZUuo4
Useful: YES

A. Key points
1. Intraday, 5-minute chart; works for stocks, Nifty, BankNifty.
2. Mark high/low of the FIRST 5-min candle (9:15–9:20).
3. Candles 2 and 3 (5-min each) must have their BODIES close inside candle 1's high–low; wicks may poke outside.
4. That gives the "first 15-minute range" = high and low of the first 3 candles.
5. Over the next 45–60 minutes, price should consolidate inside the range (best if it consolidates around the middle, not hugging one side).
6. Trade the FAKEOUT, not the breakout: a candle must wick outside the range and CLOSE back inside (stop-hunt/liquidity grab).
7. Short side (fake above high): entry below that candle's low; SL above the same candle's high; T1 = range low.
8. Long side (fake below low): entry above that candle's high; SL below that candle's low; T1 = range high.
9. At T1 book 50% and move the rest to cost (breakeven); hold remainder to day end, square off ~3:00 PM.
10. Before entry, measure RR to T1; need minimum 1:2, otherwise skip (happens when fakeout candle is huge or range is tiny).
11. If the trigger comes from a later candle (not the fakeout candle itself), put SL below the swing low (not the trigger candle), because 5-min stops get hit easily.
12. Invalidation: if a candle closes outside the range BEFORE entry (and then a hammer closes back inside), ignore — no trade.
13. Once in, manage only by SL and target; later candles closing against you don't matter until SL hits.
14. Max 3 trades per day; max 2% total risk per day.
15. Stock selection: at 10:00 AM scan Nifty 200 for stocks where the first 3 candles formed this range → usually 15–20 stocks; watch them each 5 min.
16. A+ filter: strong rejection candle (pin bar / hammer / shooting star with long wick), longer consolidation; weak-wick candles = average trades, skip if trading only A+.
17. Claimed RR: 1:5, 1:6; good days 1:10–1:12; 2–3 such trades a month "is enough".

B. Rules
| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2.1 | First-15-min range fakeout (short) | intraday | NSE stocks (Nifty 200), Nifty, BankNifty | 5-min | Range = H/L of candles 1–3 (9:15–9:30) where candles 2–3 bodies close inside candle 1 H/L; after ≥ 45–60 min consolidation, a candle wicks above range high and closes inside → sell-stop below that candle's low | above fakeout candle high | 50% at range low; rest SL to cost, exit ~15:00 | RR to T1 ≥ 1:2; no prior candle close outside range; max 3 trades/day, 2% daily risk | 5-min OHLC | yes | RR 1:5–1:12 on good days | high |
| 2.2 | First-15-min range fakeout (long) | intraday | same | 5-min | Mirror: wick below range low, close inside → buy-stop above that candle's high | below fakeout candle low (or swing low if trigger is a later candle) | 50% at range high; rest SL to cost, exit ~15:00 | same as 2.1 | 5-min OHLC | yes | same | high |
| 2.3 | A+ filter | intraday | same | 5-min | Only take fakeouts with long-wick rejection (hammer/pin bar) and range centred consolidation | – | – | wick size threshold not given | 5-min OHLC | partly | strong candle = better trade | medium |
| 2.4 | 10:00 AM scan | intraday | Nifty 200 | 5-min | At 10:00 list stocks with valid 15-min range (expect 15–20) | – | – | liquidity via Nifty 200 | 5-min OHLC universe | yes | – | high |

C. Forecasts to track: none.

D. Comment: Fully mechanical and easy to code — the best-defined rule in the packet. Weakness: "consolidate 45–60 min" and "strong candle" need exact definitions (e.g. wick ≥ 50% of candle range); stats are claimed, not shown.

---

### Video 3: Session 10 (of 42): Temporal Price Patterns | Aswath Damodaran | fqu_xw-ZuoM
Useful: PARTLY

A. Key points (Gemini notes, checked)
1. January effect: January average ~3% vs ~1% in other months (US). Gemini omitted that it is concentrated in small caps and in the first days of January, and is usually linked to year-end tax-loss selling.
2. Weekend effect: Monday returns worst, Friday best; seen across many markets.
3. Midday swoon: some evidence of a price dip in the middle of the day, then recovery.

B. Rules (rewritten into testable form; Gemini versions were vague)
| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 3.1 | January effect | positional | US small caps (for India test both Jan and April, since Indian FY ends 31 Mar) | daily | Buy at close of last trading day of December (or ~5 days before) | number not given | close of ~5th trading day of January (or end-Jan) | small caps strongest | daily index/small-cap returns | yes | Jan ~3% vs ~1% other months | medium |
| 3.2 | Weekend (Monday) effect | swing | US/many markets | daily | Avoid buying Friday close; test: buy Monday close, sell Friday close | – | Friday close | – | daily close | yes | Monday worst, Friday best | medium |
| 3.3 | Midday swoon | intraday | US equities | intraday | Buy near midday low (exact hour not given) | – | close | – | intraday bars | partly | dip midday then recovery | low |

Gemini errors: "buy on Monday if undervalued" mixes valuation with a calendar effect — not testable; "buy in afternoon to avoid dip" is the wrong way round — if a midday dip exists you buy at the dip, not after it.

C. Forecasts to track: none.

D. Comment: Classic academic anomalies; Damodaran himself usually stresses they are small and shrink after costs/publication. Treat as filters, not stand-alone systems.

---

### Video 4: Top 3 Dividend Strategy to Earn upto Rs.4,80,000 as Dividend | Boost your Dividend Yield upto 48% | Harsh Vira | fyUK60Xor6k
Useful: PARTLY

A. Key points
1. The "40–50% dividend yield" is yield on COST (annual dividend ÷ your purchase price), not the current market yield.
2. Strategy 1 — buy dividend payers after crashes: example stock at ₹200 with ₹16 dividend (8%); if price crashes 50% to ₹100 and dividend stays ₹16 → 16% yield; 60% crash → 20%; 75% crash → 32%. (Video examples: buyers at ₹100 got 17.5%, 23.25%, 24.5%, 26.25% yields later.)
3. Current-price yield 6–7% vs. ~4× higher yield on cost if bought at the right time (claim).
4. Crash history: Sensex lifetime high "21,26…" (likely 21,206; transcript may be wrong) then ~62% fall in 2008; 2020 ~40% crash, 8 months later Sensex 45,000 and new high (claim; verify — Mar-2020 low to Dec-2020 was ~9 months).
5. Strategy 2 — dividend growth: 8% starting yield; price and dividend both grow 12%/yr → yield on cost 8.96% (yr 1), 10.04% (yr 2), 17.69% (yr 7), 24.85% (yr 10), 43.87% (yr 15), 77.53% (yr 20). Example: ₹1 lakh, 500 shares at ₹200; after 7 yrs price ≈ ₹442 (transcript says "₹42", may be wrong), dividend ₹35.38/share → ₹17,688/yr. Maths checks out (8% × 1.12^n).
6. 12% growth assumption based on Nifty ~12.92% CAGR over last 20 years; 12% ≈ doubling in ~6 years. Also mentioned 15.9% CAGR till 2020 and 14.2% CAGR (index not clear).
7. Strategy 3 — bonds (generally 9–12% fixed interest) and highway InvITs (toll income, from ₹100). Partly promotional.

B. Rules
| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4.1 | Buy high-dividend stocks after ≥ 50% index/stock crash | investing | NSE dividend stocks | yearly | Buy when price ≥ 50% below high and trailing dividend unchanged | none | hold for dividend | dividend must NOT be cut | price + dividend history | yes | yield on cost 16–32% | medium |
| 4.2 | Dividend-growth compounding | investing | NSE dividend growers | yearly | Buy stock with ~8% yield and ~12% dividend/profit growth | none | hold 7–20 yrs | sales/profit growth 12–15%/yr, stable payout | dividends, EPS growth | yes | YoC 17.7% in 7 yrs, 77.5% in 20 yrs | high |

C. Forecasts to track: none (assumption: Nifty ~12% CAGR long term).

D. Comment: Yield on cost is a useful framing, but the crash strategy assumes the dividend survives the crash — dividends are often cut exactly then. Stocks yielding 8% with 12% growth are very rare in India; such high yields are often value traps.

---

### Video 5: Lunch Effect in U.S. Stock Indices - Quantpedia Explains (Trading Strategies) | Quantpedia | i2HcxV92Bv8
Useful: YES

A. Key points
1. Seasonal strategies ≈ 10% of Quantpedia's database.
2. Overnight anomaly: since mid-1990s most US equity premium came overnight (close→open); from ~2010–2021 it nearly disappeared — daytime and overnight returns became close. Very sensitive to time window (e.g. 2017–2020).
3. Data: SPY from 6 May 2010 (Flash Crash) to May 2024 = 14 years.
4. Lunch effect: intraday price rise concentrated in a midday window (transcript: "... p.m. until 2 p.m."), and after ~2 PM no price appreciation.
5. Simple strategy: SPY (or ES futures) long from 11:00 AM ET (as heard) through the lunch window; exact exit time cut out of transcript (likely ~2:00 PM — number not fully given); a short leg in another window (timing not given).
6. Results: long leg ≈ +4%/yr, short leg adds ≈ +1% → ≈ 5%/yr total; Sharpe 0.6–0.7; max drawdown −10% to −15%.

B. Rules
| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 5.1 | Lunch-effect long | intraday | SPY/ES (test Nifty 12:00–14:00 IST equivalent) | intraday (hourly) | Buy 11:00 AM ET (as heard) | none | ~2:00 PM ET (exact time partly cut) | – | intraday 1-min/hourly SPY | yes | long ≈ +4%/yr | medium |
| 5.2 | Lunch-effect long/short | intraday | SPY | intraday | long midday window + short in other window (time not given) | none | – | – | intraday | partly | total ≈ 5%/yr, Sharpe 0.6–0.7, MDD −10 to −15% | low |

C. Forecasts to track: none.

D. Comment: Small edge (~5%/yr) — costs will matter a lot; on Nifty futures, brokerage+STT on daily round trips may eat it. Worth a quick hour-of-day return study on Nifty first.

---

### Video 6: Bitcoin 65% Crash | Biggest Crash Coming | My Loss Recovery Strategy | SAGAR SINHA | Sagar Sinha
Video ID: i_hNW_jpTdY
Useful: PARTLY

A. Key points
1. BTC all-time high $126,000; low made $41,666 (≈ 65%+ fall, actually ≈ 67%); one day −15–16%.
2. ~$3.8 billion of leveraged positions liquidated.
3. Fed rate decision: 10 December, 1:00 AM IST (rate-hike fear).
4. Supports: $42,000 (broken), $38,000–40,000, major $30,000.
5. Past BTC crashes 77%–87%; previous one 77%. 77% from $126k → ≈ $29,000. Combined major support zone $29,000–30,000; his "safest worst case" $25,000.
6. Personal futures position (not included per rules), liquidation price ~$32,700.
7. Scale-in plan: add ~25% of total position at $40,000; another 25% at $35,000–36,000; keep adding 25–30% every $3,000–5,000 down.
8. Uses low leverage, not 4x–5x (exact leverage not given), to avoid liquidation.
9. Uses futures instead of spot to avoid India's 30% tax on crypto profits; mentions funding fees over 2-year hold. ⚠ Questionable/risky tax logic — do not rely on it; check with a tax advisor.

B. Rules
| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 6.1 | Crash-depth support from history | macro/positional | BTC | weekly | Expect bottom zone at past max drawdown: ATH × (1 − 0.77) ≈ $29k | – | – | previous crashes 77–87% | BTC history | yes | $29–30k major support | medium |
| 6.2 | Laddered averaging-down | positional | BTC futures | daily | Add 25% of position at $40k, 25% at $35–36k, then 25–30% each $3–5k lower | liquidation level (not a planned stop) | 2-year horizon | leverage < 4–5x | BTC price, funding rates | partly | – | medium |

C. Forecasts to track: BTC could fall to $29,000–30,000 (worst case $25,000) — horizon ~2 years, from video date (date not given; video made just before 10 Dec Fed meeting, likely Dec 2026).

D. Comment: Support levels are reasonable references, but averaging down a leveraged futures loser with no stop is high-risk. The tax-avoidance logic via futures is doubtful and should be ignored.

---

### Video 7: BEST Trading Podcast: From Losing To Consistent Profitable Trader Managing $50 Million | Words of Rizdom | j2KsCD2tlcE
Useful: NO — mostly life story, sponsor ads (prop firms, journal app) and P&L talk; only lesson: a 3x inverse-VIX product went to zero on a day VIX jumped 30%+ (Feb 2018) and a prop firm lost 72% — avoid short-volatility leverage.

---

### Video 8: Ruchir Sharma: Why the World Is Betting on America | Podcast | In Good Company | Norges Bank Investment Management | k8XXlLFrpeg
Useful: NO — Gemini found no rules; only macro claim: ~80% of global investment flows went into the US stock market in the past year (claim, no time frame or rule).

---

### Video 9: One Up On Wall Street Peter Lynch Summary | Peter Lynch Investing Principles | Linus Lim | lISSoq7CDcU
Useful: PARTLY

A. Key points
1. Lynch averaged 29.2% annual return as fund manager (Magellan).
2. Market "cocktail party" stages: stage 2 market ~15% above stage 1, few people paying attention; stage 3 ~30% above stage 1.
3. Stock categories: slow growers ~3–5%/yr earnings growth (Lynch's book says 2–4%; transcript may be rounding), recognised by generous regular dividends; stalwarts 10–12%/yr; fast growers 20–25%/yr (small aggressive firms); cyclicals (sales/profits rise and fall regularly); turnarounds.
4. PEG: video says "attractive PEG = 2 or more, unattractive = 0.5 or less". ⚠ This is inverted for normal PEG (P/E ÷ growth, where < 1 is cheap). It matches Lynch's alternative ratio (earnings growth + dividend yield) ÷ P/E, where ≥ 2 is excellent and < 1 is poor (Lynch says < 1, not 0.5). Video mixes the two.
5. Compare profit margins only within the same industry.
6. Allocation: growth stocks max 30–40%, stalwarts 10–20%, cyclicals 10–20%, rest turnarounds.

B. Rules
| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 9.1 | Lynch growth-yield ratio | investing | NSE stocks | yearly | Buy if (EPS growth % + dividend yield %) ÷ P/E ≥ 2; avoid if < 1 | none | ratio falls < 1 (inferred) | – | EPS growth, yield, P/E | yes | ≥ 2 attractive (transcript's 0.5 cut-off may be wrong) | medium |
| 9.2 | Category classification | investing | NSE stocks | yearly | Classify: slow 3–5%, stalwart 10–12%, fast 20–25% EPS growth | – | – | margins compared within industry | EPS history | yes | – | high |
| 9.3 | Category allocation | investing | portfolio | yearly | Growth ≤ 30–40%, stalwarts 10–20%, cyclicals 10–20%, rest turnarounds | – | rebalance (frequency not given) | – | holdings | yes | – | high |

C. Forecasts to track: none.

D. Comment: Good, checkable Lynch framework; main error is the PEG direction — use the (growth + yield)/PE version. Stage % (15%, 30%) are anecdotal markers, not tradable signals.

---

### Video 10: One Up On Wall Street by Peter Lynch | 5-Minute Book Summary | 5-Minute Book Summary | lTh1SZoMO9E
Useful: NO — only generic mention of "ten-baggers" and a balanced portfolio; no numbers or rules.

---

### Video 11: Tom Basso: Trend Following, Risk, and the Long Game | In The Money by Zerodha Podcast 02 | In The Money by Zerodha | lejqGzaqAvI
Useful: PARTLY

A. Key points
1. Trend-following statistics: ~30–33% of trades profitable, ~66–70% losers; of the winners, less than 5% are "humongously" profitable.
2. Started in the 1970s with point-and-figure breakouts: "get in on every breakout, ignore news and analysts".
3. Global equity index correlations rose from ~0.6s (decades ago) to high 0.8s–0.9 now → stock-only diversification no longer works; use futures (grains, meats, metals, currencies, rates, energy).
4. Breakout example: Donchian 21-day highest high / lowest low.
5. Prefers volatility-adaptive indicators (Keltner, Bollinger, Donchian, P&F) over fixed MAs like 50-day or 21-day.
6. Edge decay: he does not see as much as people think.
7. Mean-reversion strategies can fill trend-following drawdown "potholes" (multi-strategy; a researcher trades ~56 strategies).
8. Sizing: use the lowest size from the calculations, then adjust for exchange margin, since high-margin markets (e.g. Eurodollars) carry jump risk.
9. Edge example: make $1.25 per $1 lost over many trades.
10. Slippage example: stop at 4.50, filled at 4.60 → 0.10 slippage; include bid-ask cost.
11. 1973–74 S&P −50% over two years vs COVID −35% compressed into weeks.
12. Drawdown tolerance example: "I'm good down to 10%".
13. Claim: +103% in 2020 just following signals (short in crash, long after vaccines).

B. Rules
| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 11.1 | Donchian 21-day breakout | positional | diversified futures (test MCX + NSE futures) | daily | Buy at new 21-day high; short at new 21-day low | opposite 21-day band (inferred; not stated) | opposite band | diversified portfolio | daily OHLC | yes | 30–33% win rate, < 5% huge winners | medium |
| 11.2 | Volatility-adaptive bands over fixed MAs | positional | futures | daily | Use Keltner/Bollinger/Donchian instead of fixed 50/21-day MA | – | – | – | daily OHLC | yes | more robust over time | medium |
| 11.3 | Sizing = min of methods + margin check | positional | futures | – | size = lowest of risk/volatility/margin-based calculations | – | – | high-margin markets reduce size | ATR, margins | partly | – | medium |
| 11.4 | Add mean reversion to trend following | other | multi | – | run MR alongside TF | – | – | – | – | partly | fills TF drawdowns | low |

C. Forecasts to track: none.

D. Comment: Realistic stats (33% win rate) are useful for setting expectations. Little new rule detail; most value is in the volatility-adaptive and margin-adjusted sizing ideas.

---

### Video 12: 136: Anticipating Market Action and "Pain Points" with John Carter [AUDIO ONLY] | Better System Trader | loOJ6VYl1TA
Useful: YES

A. Key points
1. "Day three margin call": market rallying, then sells off (example: Wednesday); by the third down day trapped longs hope for a rally; if none comes, margin calls force more selling.
2. Philosophy: "someone else's stop loss is my ideal entry".
3. Buying at a level: go in with 1/3 size, expect a further dip (stop run), add the remaining 2/3 on that dip.
4. Anticipation: buy ahead of a demand event (Memorial Day hot-dog analogy: $1 ten days before vs $3 on the day). Ask what will make people like the stock in 4–5 days.
5. TICK: if NYSE TICK stays above +400 in the first 30 minutes and reaches +600, +800, +1000 → strong buying conviction, usually a trend day all day.
6. Volume: if first-30-minute volume is about double normal (e.g. 60,000 vs normal 30,000 contracts) → big move likely.
7. Net % change scan across markets/sectors/asset classes: < 1% = noise; > 1% = conviction. Example: S&P +0.5% but Nasdaq +1.25% → conviction is in Nasdaq; that trend tends to continue.
8. Use 15-minute charts instead of 1-minute scalps.
9. If trading the 5-min chart, also check the 30-min and daily so a 7-point S&P drop on 5-min doesn't panic you.
10. False breakouts/breakdowns: when many longs entered a breakout to new highs, expect a stop run.
11. Biggest profitability fix: halve position size and double the stop.
12. Start with 1 lot; if profitable after 10 trades, go to 2 lots.

B. Rules
| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 12.1 | TICK trend-day filter | intraday | US index futures (India proxy: Nifty 50 adv-dec breadth) | 1–5 min | If TICK > +400 throughout first 30 min and prints +600/+800/+1000 → only buy dips / hold longs to close | not given | close | mirror for < −400 (not stated) | NYSE TICK intraday | yes | usually a trend day | high |
| 12.2 | Opening volume 2× | intraday | ES futures (test Nifty futures) | 30-min | First-30-min volume ≥ 2× average first-30-min volume → expect trend/big range day | – | – | direction from price | intraday volume | yes | big move | high |
| 12.3 | >1% net-change conviction | intraday/swing | indices, sectors, assets | daily | Trade the instrument with net change > 1%; ignore < 1% | – | – | compare peers (S&P vs Nasdaq) | daily % change | yes | trend continues | high |
| 12.4 | 1/3 + 2/3 scale-in at stop-run | swing/intraday | any | any | Buy 1/3 at level; add 2/3 on further dip below level | not given | not given | where many stops sit | price levels | partly | – | medium |
| 12.5 | Day-3 forced selling | swing | US indices | daily | After rally, 3rd consecutive down day with no bounce → expect more selling (short) | not given | not given | strong prior rally | daily OHLC | partly | margin calls drive selling | low |
| 12.6 | Half size, double stop | other (risk) | any | – | – | 2× usual stop | – | size 0.5× | – | yes | biggest profitability boost | high |
| 12.7 | 1 lot → 2 lots after 10 profitable trades | other (sizing) | futures/options | – | – | – | – | net profit after 10 trades | journal | yes | – | high |

C. Forecasts to track: none.

D. Comment: TICK +400 and 2× opening volume are concrete, testable filters; for NSE, a breadth proxy is needed. "Day three margin call" lacks exact definitions (how big a rally, which day counts as day 1).

---

### Video 13: Does It Work? - Dividend Capture Strategy Explained | Michael Jay - Value Investing | mVZY1gKJhks
Useful: NO — Gemini notes are empty (no points, no rules), so there is nothing to check; video needs a fresh transcript.

---

### Video 14: Market Wizard Linda Raschke Speaks @ the SuperTrader Summit | Major League Trading | n-YbzyVgG-w
Useful: PARTLY

A. Key points
1. Tracks market internals by hand for 35 years: 10-day MA of trend, 10-day MA of breadth, daily put/call ratio.
2. Early "magic pattern": divergence within a 10–11 day window, traded with call spreads / put spreads (rationale: lunar cycle 21 days, half = ~10 — weak logic).
3. Lesson: July 1987 soybeans — bought calls/futures ignoring seasonals (harvest season) and lost; check seasonality first.
4. Liquidity lesson: getting out is the problem when you're too big.
5. After a trend day there is usually some overnight follow-through.
6. Measure the day's trend off the Asia open or off 7:00 AM Central Time.
7. Volatility breakout system (published 1991 by "Bob Duran" — name as heard, transcript may be wrong).
8. Initial balance = first 30-minute or first-hour range to structure data.
9. Claim: when buying a volatility breakout high, "66% of the time" price traded above that high the next day.
10. ~90% of mechanical systems depend on catching fat tails (trend-following outliers).
11. Modern breakouts are efficient: few retracement flags; the pullback often comes when 90% of the move is done.
12. "It's not yours until it is locked in" — take profits.

B. Rules
| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 14.1 | Trend-day overnight follow-through | swing (overnight) | index futures | daily | Buy at close of a trend-up day (close near high; definition not given) | not given | next day (time not given) | – | daily OHLC | partly | usually some follow-through | medium |
| 14.2 | Volatility-breakout next-day high | intraday/swing | futures | daily | Buy breakout above prior day high (vol-breakout setup) | not given | next day trades above that high | – | daily OHLC | yes | 66% of time trades above the high next day | medium |
| 14.3 | 10-11 day divergence with option spreads | swing/options | futures/options | daily | Oscillator divergence inside a 10–11 day window → buy call/put spread | spread premium | not given | check seasonals first | daily, oscillator (not named) | partly | "made so much money" | low |
| 14.4 | Internals filter | other | US indices | daily | Use 10-day MA of breadth and of trend; daily put/call | – | – | – | breadth, P/C ratio | partly | – | low |

C. Forecasts to track: none.

D. Comment: Mostly stories; the 66% next-day-above-high and overnight follow-through after trend days are the testable bits. The lunar-cycle reasoning for the 10-day window is not logical.

---

### Video 15: Quant Radio: Calendar Anomalies in Trading | Quantopian | obp1aFGl-Fc
Useful: YES

A. Key points
1. Several calendar strategies on S&P 500 (Quantpedia research). Transcript lines are separated, so the matching of numbers to strategies is partly unclear:
   - One strategy: max drawdown ~12%.
   - Option-expiration strategy: buy S&P 500 on the Friday before (monthly) options expiry and sell soon after → annual return > 2%, max DD just over 7% (number-to-strategy match likely but not certain).
   - Another variant: almost 5% annual but max DD ~20%.
   - Mid-month: investing around the 15th of each month → > 2% annual, max DD ~8%.
2. Composite of calendar strategies without risk management: max DD 24%.
3. Adding trend filter (trade only when SPY > 200-day MA): annual return slightly lower, ~7.5%; max DD drops to just over 10%.
4. Options versions: buy calls + sell puts at the same time (synthetic long) in the calendar windows; selling puts to harvest volatility risk premium (options overestimate future volatility).
5. Stops: based on moneyness (exit if underlying falls below the put strike) or on position delta (threshold not given).
6. Optimised option strategy was in the market only ~40% of the time.
7. Persistence for decades suggests behavioural/structural causes.

B. Rules
| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 15.1 | OpEx-Friday long | swing | S&P 500 (test Nifty monthly expiry week) | daily | Buy on Friday before monthly options expiry (exact day count not given) | none | "soon after" (days not given) | – | daily index | partly | > 2%/yr, MDD ~7% | medium |
| 15.2 | Mid-month (15th) long | swing | S&P 500 | daily | Buy around the 15th (window not given) | none | not given | – | daily index | partly | > 2%/yr, MDD ~8% | medium |
| 15.3 | Calendar composite + 200-DMA filter | positional | SPY | daily | Take calendar signals only when SPY close > 200-DMA | – | per calendar window | – | daily SPY, 200-DMA | yes | ~7.5%/yr, MDD ~10% (vs 24% unfiltered) | high |
| 15.4 | Calendar-window short put / synthetic long | options | SPX/SPY options | daily | In calendar window: sell put (or buy call + sell put) | exit if underlying < put strike, or delta stop (level not given) | expiry or window end | in market ~40% of time | options chain | partly | VRP harvesting | medium |

C. Forecasts to track: none.

D. Comment: The 200-DMA filter cutting MDD from 24% to ~10% for small return loss is the strongest, most portable idea. Exact entry/exit days for each calendar window are missing in the transcript — need the Quantpedia source.

---

### Video 16: This Trader Made +$700K in 6 MONTHS — While Working a Full-Time Job | KINFO | pBS5vrqrUjk
Useful: PARTLY

A. Key points
1. Fully automated systematic strategy trading only TQQQ (3x long Nasdaq-100) and SQQQ (3x short); no individual stocks.
2. Runs only in the last ~10 minutes of the session (starts 15–20 min before close), decides 2 things: target % in TQQQ and target % in SQQQ; rebalances to target (e.g. holding 100% → sells 70% to end at 30%).
3. Slow position trading: holds core for 3 months – 2 years, trims/adds daily.
4. Backtested on 42 years of data (Nasdaq-100 index NDX), stress tested on crashes (2008 etc.).
5. Trend model example: price above 250-day MA = uptrend; also entered 100% TQQQ when Nasdaq crossed above the 50-day MA.
6. Claims: live ~3 years, ~40% annual return; max drawdowns ~30–33%; +$700k in last 6 months; Nasdaq +15–20% in 2–3 months → TQQQ +60%.
7. Says traditional chart/candle patterns have little edge.
8. Data from polygon.io; brokers Fidelity and Alpaca; retry logic for rejected orders.

B. Rules
| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 16.1 | Leveraged-ETF trend filter | positional | TQQQ/NDX (India test: Nifty with 2–3x futures exposure) | daily, executed last 10 min | Go long 3x when NDX close > 250-day MA (or crosses above 50-day MA) | exit when close < MA | close < MA | allocation % from model (rules not given) | daily NDX | yes | ~40%/yr, MDD ~33% | medium |
| 16.2 | End-of-day rebalance to target weight | other (execution) | ETFs | daily | compute target % 15–20 min before close, trade in last 10 min | – | – | – | intraday price | yes | – | high |

C. Forecasts to track: none.

D. Comment: Exact allocation logic is hidden (why 30%?). Weakness: TQQQ exists only since 2010, so a 42-year test uses simulated 3x leverage; volatility decay and a 2000–02-type crash could cause far larger losses than 33%.

---

### Video 17: ORB Trading Strategy Explained Hindi - Breakout & Retest Trading | SMC Trading Academy | rMaija9PiDA
Useful: YES

A. Key points
1. ORB = opening range breakout; range is the first candle of the session (wick high/low).
2. Can use 5-, 15- or 30-min first candle; 30-min ranges wide, 5-min narrow, 15-min is the balance — video uses 15-min.
3. Used mostly in the New York session; first candle after the "7:00 PM" (IST) open. ⚠ NY 9:30 AM ET = 7:00 PM IST only during US daylight time; in US winter (Nov–Mar) it is 8:00 PM IST.
4. After range set, switch to the 1-minute chart.
5. Breakout needs a 1-min candle CLOSE beyond range high/low.
6. Entry option 1: enter right after breakout candle close (risk of premature stop).
7. Entry option 2 (preferred): wait for pullback retest of the range level (old resistance → support) and a confirmation pattern (bullish hammer followed by green candle; for shorts a bearish engulfing).
8. Long: enter on confirmation candle close; SL below retest candle; target ≥ 2× SL.
9. Short: enter on candle close; SL above the opening-range low (the broken level); target ≥ 2× SL.

B. Rules
| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 17.1 | 15-min ORB breakout-retest long | intraday | US index/forex at NY open (test Nifty 9:15–9:30) | 15-min range, 1-min execution | 1-min close above OR high → wait retest of OR high + hammer + green confirmation → buy on confirmation close | below retest candle low | target ≥ 2R | breakout must be a candle close | 1-min OHLC | yes | high probability daily setups (no stats) | high |
| 17.2 | 15-min ORB breakdown-retest short | intraday | same | same | 1-min close below OR low → retest + bearish engulfing → sell on close | above OR low | target ≥ 2R | same | 1-min OHLC | yes | same | high |
| 17.3 | ORB immediate breakout | intraday | same | same | enter on close of breakout candle | not given | ≥ 2R (assumed same) | – | 1-min OHLC | yes | premature-stop risk | medium |

C. Forecasts to track: none.

D. Comment: Clear and codable; useful to compare directly with Video 2's opposite approach (fade the fakeout vs. trade breakout-retest) on the same Nifty data. No win-rate stats; examples are hand-picked.

---

### Video 18: STS 013 – Jack Vogel: Market anomalies and quantitative approach to investing | Jack Lempart | sv90vnuQcRg
Useful: PARTLY

A. Key points
1. Buffett's 90/10: 90% in stock index, 10% (short-term govt bonds) for the average investor.
2. Trend rules: time-series momentum — compare the past 12-month (or 10-month) return to zero or the risk-free rate; if greater stay invested, else go to cash. Alternative: moving-average rule.
3. 60/40 rebalancing when weights drift out of a band (example 10% — he says "just making this up").
4. Cross-sectional momentum: intermediate-term lookback ~6 to 15 months; high-momentum stocks continue up, low-momentum continue down.
5. Trading the S&P index is more scalable/easier than high-momentum stocks.
6. Behavioural trap: investors switch between 10-month and 12-month rules after one fails.
7. Trend following did poorly in equities 2009–2018: buy-and-hold S&P ~13%/yr vs simple trend rule ~8%/yr.

B. Rules
| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 18.1 | Time-series momentum (absolute) | positional | S&P 500 (test Nifty 50 vs T-bill/liquid fund) | monthly | Stay invested if trailing 12-month (or 10-month) return > risk-free rate | – | exit to cash/bonds if ≤ risk-free | check monthly | monthly index + risk-free | yes | lagged buy-hold 2009–18 (8% vs 13%) | high |
| 18.2 | Cross-sectional momentum | positional | stocks | monthly | Buy top momentum stocks on 6–15 month lookback | – | rebalance (frequency not given) | – | monthly returns | yes | momentum continues | medium |
| 18.3 | 90/10 index allocation | investing | index + short bonds | yearly | 90% index, 10% short-term govt bonds | – | – | – | – | yes | Buffett's suggestion | high |
| 18.4 | Band rebalancing 60/40 | investing | stocks/bonds | monthly | Rebalance when weight deviates > band (10% is his example only) | – | – | – | portfolio weights | yes | – | medium |

C. Forecasts to track: momentum premium will "probably" persist (no time frame).

D. Comment: Solid academic basics; the useful number is 2009–18 trend 8% vs buy-hold 13% (trend rules cost return in long bull markets). Pick one rule (10- or 12-month) and stick with it.

---

### Video 19: Global Market में कमजोरी, Indian Economy मजबूत! Vikas Khemani ने बताया किस सेक्टर में बनेगा पैसा! | CNBC Awaaz. | v36cWrjB3gY
Useful: PARTLY

A. Key points
1. India indicators despite global weakness: credit growth 17–18%; auto numbers growing well; insurance premiums growing; strong GST collections → indicative of corporate profit growth ~14–15%.
2. Vintage effect: investments made in "gloom and doom" periods have given ~20–22% returns; current period seen as similar.
3. Recency bias: risk feels high now but is actually lower than in good times.
4. Theme: capital markets sector — opportunity on a 5–10 year view (stock was down from its high; level not given).
5. NBFC history: companies like Bajaj Finance, Chola, Shriram Transport were ₹100–500 crore market cap once; IT also emerged from small caps.

B. Rules
| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 19.1 | Buy during pessimism ("vintage") | investing | Indian equities | yearly | Invest when sentiment is "gloom/doom" but credit growth ≥ 17% and profit growth ~14–15% | – | 5–10 years | macro indicators strong | credit growth, GST, profits, sentiment | partly | such vintages gave 20–22% returns | low |
| 19.2 | Capital-markets theme | investing | NSE capital-market stocks (brokers, AMCs, exchanges) | 5–10 years | buy on dips from highs (level not given) | – | – | – | sector data | partly | long-term opportunity | low |

C. Forecasts to track: Indian corporate profits to grow ~14–15% (horizon not given); capital-markets sector to do well over 5–10 years (from video date, not given).

D. Comment: Macro view, not a trading rule; "gloom" isn't defined. The 20–22% vintage return claim has no period or source.

---

### Video 20: 056: Allocating capital for higher returns with Michael Melissinos [AUDIO ONLY] | Better System Trader | xRuIA4El1OY
Useful: NO — Gemini notes say only general discussion of capital allocation and trend following, no actionable rules or numbers (cannot verify further from notes alone).

---

## Top 10 most promising rules
1. **2.1/2.2 First-15-min range fakeout (Upsurge Club)** — fully mechanical with entry, SL, T1, 50% booking, breakeven, daily risk cap; easy to backtest on Nifty 200 5-min data.
2. **1.1 RSI(2) < 1 mean reversion (Cesar Alvarez)** — precise thresholds and exits (RSI2 > 50/70 or 5-MA cross) from an experienced quant; test on Nifty 200 daily.
3. **12.1 TICK > +400 first 30 min = trend day (John Carter)** — concrete intraday filter; build an NSE breadth equivalent.
4. **15.3 Calendar composite + 200-DMA filter** — claimed MDD drop 24% → ~10% for small return cost; the 200-DMA filter can be added to many strategies.
5. **17.1/17.2 15-min ORB breakout-retest with 2R target** — clear, codable; test head-to-head vs rule 2.1 on the same days.
6. **12.2 Opening 30-min volume ≥ 2× normal** — simple trend-day predictor, easy to test on Nifty futures.
7. **1.3 RSI(2) < 5 + 20-day low** — stricter MR filter, fewer but better-quality trades.
8. **18.1 12-month (or 10-month) time-series momentum** — simple monthly risk-off rule for Nifty; known trade-off (lags in bull markets).
9. **5.1 Lunch effect** — hour-of-day study is cheap to run on Nifty; claimed Sharpe 0.6–0.7 on SPY.
10. **1.6 6–7 days beyond 5-DMA continues to day 15–17** — unusual, specific streak claim worth a quick check.

## CSV

```csv
packet,video_id,title,rule,type,market,timeframe,entry,stop,exit,conditions,data_needed,testable,claim,clarity
Packet_2026-12-14_03,eToQHnmJ8HU,"133: Building Mean Reversion trading strategies with Cesar Alvarez – Part 3","RSI(2) extreme-oversold long",swing,"US stocks/ETFs; test Nifty 200",daily,"RSI(2) < 1 (relax to < 1.5 or < 2 if few trades)","none stated; size for -50% overnight gap","RSI(2) > 50 or > 70 OR close > 5-period MA OR N-bar exit (N not given)","works even below 200-DMA","daily OHLC",yes,"among best MR entries he has seen",high
Packet_2026-12-14_03,eToQHnmJ8HU,"133: Building Mean Reversion trading strategies with Cesar Alvarez – Part 3","ConnorsRSI long",swing,"US stocks",daily,"ConnorsRSI < 5","none stated","same as RSI(2) rule","none","daily OHLC; ConnorsRSI",yes,"another good indicator",high
Packet_2026-12-14_03,eToQHnmJ8HU,"133: Building Mean Reversion trading strategies with Cesar Alvarez – Part 3","Double-strict MR: RSI(2) and 20-day low",swing,"US stocks",daily,"RSI(2) < 5 (or < 1) AND close = 20-day lowest close","none stated","same as RSI(2) rule","both conditions strict","daily OHLC",yes,"none",high
Packet_2026-12-14_03,eToQHnmJ8HU,"133: Building Mean Reversion trading strategies with Cesar Alvarez – Part 3","Limit entry 5% below prior close with slot ranking",swing,"US stocks",daily,"buy limit at prior close x 0.95 for ranked setups filling empty slots of max 10 positions","none stated","per strategy","avoid spending all cash in one day","daily OHLC; ranking metric (not given)",yes,"none",medium
Packet_2026-12-14_03,eToQHnmJ8HU,"133: Building Mean Reversion trading strategies with Cesar Alvarez – Part 3","Sector/single-item cap 20-25%",other,any,"n/a","n/a","n/a","n/a","max 20-25% of account in one sector (e.g. biotech) or item","sector tags",yes,"overweight helps 90% of time; hurts 10%",high
Packet_2026-12-14_03,eToQHnmJ8HU,"133: Building Mean Reversion trading strategies with Cesar Alvarez – Part 3","5-day-MA streak continuation",swing,"US index",daily,"after 6-7 consecutive closes below (or above) 5-day MA trade in streak direction","not given","around day 15-17 of streak","none","daily close; 5-DMA",yes,"most profitable trade in quoted study",medium
Packet_2026-12-14_03,eToQHnmJ8HU,"133: Building Mean Reversion trading strategies with Cesar Alvarez – Part 3","Short MR with exaggerated thresholds",swing,"US stocks",daily,"short when RSI(2) > 99 for >= 3 days OR close >= 10% above 5-MA for 3-4 days","not given; shorts can gap +100%","intraday profit target (size not given)","avoid small caps","daily OHLC",yes,"intraday targets worked well",medium
Packet_2026-12-14_03,eToQHnmJ8HU,"133: Building Mean Reversion trading strategies with Cesar Alvarez – Part 3","TWAP entry in first 30 minutes",other,"US stocks","intraday execution","TWAP over first 30 min after open","n/a","n/a","close-exit better on average over 10 years but not every year","intraday data",partly,"exit on close better on average (10 yrs)",medium
Packet_2026-12-14_03,eToQHnmJ8HU,"133: Building Mean Reversion trading strategies with Cesar Alvarez – Part 3","Gap-down and volume filters add little",other,"US stocks",daily,"n/a","n/a","n/a","excluding big gap-downs and adding volume","daily OHLCV",yes,"little impact on results",medium
Packet_2026-12-14_03,fiHr0iZUuo4,"How Trading Like an Idiot Makes Me Daily Consistent Returns (15 Minutes a Day)","First-15-min range fakeout short",intraday,"NSE Nifty 200 stocks, Nifty, BankNifty",5-min,"range = H/L of first 3 candles (bodies of candles 2-3 inside candle 1 H/L); after 45-60 min consolidation a candle wicks above range high and closes inside; sell-stop below that candle low","above fakeout candle high","50% at range low; rest SL to cost; exit ~15:00","RR to T1 >= 1:2; no candle close outside range before entry; max 3 trades/day; max 2% daily risk","5-min OHLC",yes,"RR 1:5-1:6; 1:10-1:12 on good days",high
Packet_2026-12-14_03,fiHr0iZUuo4,"How Trading Like an Idiot Makes Me Daily Consistent Returns (15 Minutes a Day)","First-15-min range fakeout long",intraday,"NSE Nifty 200 stocks, Nifty, BankNifty",5-min,"mirror: wick below range low and close inside; buy-stop above that candle high","below fakeout candle low (or swing low if trigger is a later candle)","50% at range high; rest SL to cost; exit ~15:00","same as short rule","5-min OHLC",yes,"same as short rule",high
Packet_2026-12-14_03,fiHr0iZUuo4,"How Trading Like an Idiot Makes Me Daily Consistent Returns (15 Minutes a Day)","A+ fakeout candle filter",intraday,"NSE stocks/indices",5-min,"take only long-wick rejection candles (hammer/pin bar) with centred consolidation","n/a","n/a","wick size threshold not given","5-min OHLC",partly,"strong candle = better trade",medium
Packet_2026-12-14_03,fiHr0iZUuo4,"How Trading Like an Idiot Makes Me Daily Consistent Returns (15 Minutes a Day)","10:00 AM Nifty 200 scan",intraday,"Nifty 200",5-min,"at 10:00 list stocks with valid 15-min range (expect 15-20)","n/a","n/a","liquidity via Nifty 200","5-min OHLC universe",yes,"none",high
Packet_2026-12-14_03,fqu_xw-ZuoM,"Session 10 (of 42): Temporal Price Patterns","January effect",positional,"US small caps; India test Jan and April",daily,"buy at close of last trading day of December (or ~5 days before)","number not given","~5th trading day of January or end-January","small caps strongest","daily returns",yes,"January ~3% vs ~1% other months",medium
Packet_2026-12-14_03,fqu_xw-ZuoM,"Session 10 (of 42): Temporal Price Patterns","Weekend/Monday effect",swing,"US and many markets",daily,"avoid buying Friday close; test buy Monday close","n/a","Friday close","none","daily close",yes,"Monday worst; Friday best",medium
Packet_2026-12-14_03,fqu_xw-ZuoM,"Session 10 (of 42): Temporal Price Patterns","Midday swoon",intraday,"US equities",intraday,"buy near midday low (hour not given)","n/a",close,"none","intraday bars",partly,"midday dip then recovery",low
Packet_2026-12-14_03,fyUK60Xor6k,"Top 3 Dividend Strategy to Earn upto Rs.4,80,000 as Dividend | Boost your Dividend Yield upto 48%","Buy dividend payers after >= 50% crash",investing,"NSE dividend stocks",yearly,"buy when price >= 50% below high and trailing dividend unchanged",none,"hold for dividend","dividend must not be cut","price and dividend history",yes,"yield on cost 16-32% (50-75% crash)",medium
Packet_2026-12-14_03,fyUK60Xor6k,"Top 3 Dividend Strategy to Earn upto Rs.4,80,000 as Dividend | Boost your Dividend Yield upto 48%","Dividend-growth compounding",investing,"NSE dividend growers",yearly,"buy ~8% yield stock with ~12% dividend/profit growth",none,"hold 7-20 years","sales/profit growth 12-15%/yr; stable payout","dividends; EPS growth",yes,"YoC 17.69% in 7 yrs; 77.53% in 20 yrs",high
Packet_2026-12-14_03,i2HcxV92Bv8,"Lunch Effect in U.S. Stock Indices - Quantpedia Explains (Trading Strategies)","Lunch-effect long",intraday,"SPY/ES; test Nifty midday",intraday,"buy 11:00 AM ET (as heard)",none,"~2:00 PM ET (exact time partly cut)","none","intraday SPY bars",yes,"long leg ~4%/yr",medium
Packet_2026-12-14_03,i2HcxV92Bv8,"Lunch Effect in U.S. Stock Indices - Quantpedia Explains (Trading Strategies)","Lunch-effect long/short",intraday,SPY,intraday,"long midday + short in other window (time not given)",none,"not given","none","intraday SPY bars",partly,"~5%/yr; Sharpe 0.6-0.7; MDD -10 to -15%",low
Packet_2026-12-14_03,i_hNW_jpTdY,"Bitcoin 65% Crash | Biggest Crash Coming | My Loss Recovery Strategy | SAGAR SINHA","Crash-depth support from past max drawdown",macro,BTC,weekly,"expect bottom near ATH x (1-0.77) = ~$29k","n/a","n/a","past crashes 77-87%","BTC price history",yes,"$29-30k major support; worst $25k",medium
Packet_2026-12-14_03,i_hNW_jpTdY,"Bitcoin 65% Crash | Biggest Crash Coming | My Loss Recovery Strategy | SAGAR SINHA","Laddered averaging-down in BTC futures",positional,"BTC futures",daily,"add 25% of position at $40k; 25% at $35-36k; then 25-30% each $3-5k lower","liquidation level only","2-year horizon","leverage below 4-5x","BTC price; funding rates",partly,"none",medium
Packet_2026-12-14_03,lISSoq7CDcU,"One Up On Wall Street Peter Lynch Summary | Peter Lynch Investing Principles","Lynch (growth + yield)/PE ratio",investing,"NSE stocks",yearly,"buy if (EPS growth% + dividend yield%)/PE >= 2; avoid if < 1",none,"ratio < 1 (inferred)","transcript's PEG direction likely inverted","EPS growth; yield; PE",yes,">= 2 attractive",medium
Packet_2026-12-14_03,lISSoq7CDcU,"One Up On Wall Street Peter Lynch Summary | Peter Lynch Investing Principles","Lynch category classification",investing,"NSE stocks",yearly,"slow 3-5%; stalwart 10-12%; fast grower 20-25% EPS growth","n/a","n/a","compare margins only within industry","EPS history",yes,"none",high
Packet_2026-12-14_03,lISSoq7CDcU,"One Up On Wall Street Peter Lynch Summary | Peter Lynch Investing Principles","Lynch category allocation",investing,portfolio,yearly,"growth <= 30-40%; stalwarts 10-20%; cyclicals 10-20%; rest turnarounds","n/a","rebalance (frequency not given)","none",holdings,yes,"none",high
Packet_2026-12-14_03,lejqGzaqAvI,"Tom Basso: Trend Following, Risk, and the Long Game | In The Money by Zerodha Podcast 02","Donchian 21-day breakout",positional,"diversified futures; test MCX + NSE futures",daily,"buy new 21-day high; short new 21-day low","opposite 21-day band (inferred)","opposite band","diversified portfolio","daily OHLC",yes,"30-33% win rate; < 5% huge winners",medium
Packet_2026-12-14_03,lejqGzaqAvI,"Tom Basso: Trend Following, Risk, and the Long Game | In The Money by Zerodha Podcast 02","Volatility-adaptive bands over fixed MAs",positional,futures,daily,"use Keltner/Bollinger/Donchian instead of fixed 50/21-day MA","n/a","n/a","none","daily OHLC",yes,"more robust over time",medium
Packet_2026-12-14_03,lejqGzaqAvI,"Tom Basso: Trend Following, Risk, and the Long Game | In The Money by Zerodha Podcast 02","Sizing = min of methods with margin check",positional,futures,"n/a","size = lowest of risk/volatility/margin calculations","n/a","n/a","high-margin markets reduce size","ATR; exchange margins",partly,"none",medium
Packet_2026-12-14_03,lejqGzaqAvI,"Tom Basso: Trend Following, Risk, and the Long Game | In The Money by Zerodha Podcast 02","Add mean reversion to trend following",other,multi,"n/a","run MR alongside TF","n/a","n/a","none","n/a",partly,"fills TF drawdowns",low
Packet_2026-12-14_03,loOJ6VYl1TA,"136: Anticipating Market Action and ""Pain Points"" with John Carter [AUDIO ONLY]","TICK trend-day filter",intraday,"US index futures; India breadth proxy",1-5 min,"if TICK > +400 throughout first 30 min and prints +600/+800/+1000 then only buy dips / hold longs","not given",close,"mirror < -400 not stated","NYSE TICK intraday",yes,"usually a trend day",high
Packet_2026-12-14_03,loOJ6VYl1TA,"136: Anticipating Market Action and ""Pain Points"" with John Carter [AUDIO ONLY]","Opening 30-min volume 2x normal",intraday,"ES futures; test Nifty futures",30-min,"first-30-min volume >= 2x average first-30-min volume -> expect big move","n/a","n/a","direction from price","intraday volume",yes,"big move day",high
Packet_2026-12-14_03,loOJ6VYl1TA,"136: Anticipating Market Action and ""Pain Points"" with John Carter [AUDIO ONLY]","Net change > 1% = conviction",intraday,"indices, sectors, asset classes",daily,"trade instrument with net change > 1%; ignore < 1%","n/a","n/a","compare peers e.g. S&P +0.5% vs Nasdaq +1.25%","daily % change",yes,"trend continues",high
Packet_2026-12-14_03,loOJ6VYl1TA,"136: Anticipating Market Action and ""Pain Points"" with John Carter [AUDIO ONLY]","1/3 then 2/3 scale-in on stop run",swing,any,any,"buy 1/3 at level; add 2/3 on further dip below level","not given","not given","level where many stops sit","price levels",partly,"none",medium
Packet_2026-12-14_03,loOJ6VYl1TA,"136: Anticipating Market Action and ""Pain Points"" with John Carter [AUDIO ONLY]","Day-3 margin-call selling",swing,"US indices",daily,"after rally, 3rd down day with no bounce -> short","not given","not given","strong prior rally (size not given)","daily OHLC",partly,"margin calls drive selling",low
Packet_2026-12-14_03,loOJ6VYl1TA,"136: Anticipating Market Action and ""Pain Points"" with John Carter [AUDIO ONLY]","Half size and double stop",other,any,"n/a","n/a","2x usual stop","n/a","size 0.5x","n/a",yes,"biggest profitability boost",high
Packet_2026-12-14_03,loOJ6VYl1TA,"136: Anticipating Market Action and ""Pain Points"" with John Carter [AUDIO ONLY]","1 lot to 2 lots after 10 profitable trades",other,"futures/options","n/a","n/a","n/a","n/a","net profit after 10 trades on 1 lot",journal,yes,"none",high
Packet_2026-12-14_03,n-YbzyVgG-w,"Market Wizard Linda Raschke Speaks @ the SuperTrader Summit","Trend-day overnight follow-through",swing,"index futures",daily,"buy close of trend-up day (definition not given)","not given","next day (time not given)","none","daily OHLC",partly,"usually some overnight follow-through",medium
Packet_2026-12-14_03,n-YbzyVgG-w,"Market Wizard Linda Raschke Speaks @ the SuperTrader Summit","Volatility breakout next-day high",swing,futures,daily,"buy volatility breakout above high","not given","next day trades above that high","none","daily OHLC",yes,"66% of time trades above the high next day",medium
Packet_2026-12-14_03,n-YbzyVgG-w,"Market Wizard Linda Raschke Speaks @ the SuperTrader Summit","10-11 day divergence with option spreads",options,"futures options",daily,"oscillator divergence in 10-11 day window -> buy call/put spread","spread premium","not given","check seasonals first","daily OHLC; oscillator (not named)",partly,"very profitable (anecdote)",low
Packet_2026-12-14_03,n-YbzyVgG-w,"Market Wizard Linda Raschke Speaks @ the SuperTrader Summit","Internals filter",other,"US indices",daily,"use 10-day MA of breadth and trend; daily put/call ratio","n/a","n/a","none","breadth; put/call ratio",partly,"none",low
Packet_2026-12-14_03,obp1aFGl-Fc,"Quant Radio: Calendar Anomalies in Trading","OpEx-Friday long",swing,"S&P 500; test Nifty expiry week",daily,"buy Friday before monthly options expiry (day count not given)",none,"soon after (days not given)","none","daily index",partly,"> 2%/yr; MDD ~7%",medium
Packet_2026-12-14_03,obp1aFGl-Fc,"Quant Radio: Calendar Anomalies in Trading","Mid-month (15th) long",swing,"S&P 500",daily,"buy around 15th of month (window not given)",none,"not given","none","daily index",partly,"> 2%/yr; MDD ~8%",medium
Packet_2026-12-14_03,obp1aFGl-Fc,"Quant Radio: Calendar Anomalies in Trading","Calendar composite with 200-DMA filter",positional,SPY,daily,"take calendar signals only when SPY close > 200-DMA","n/a","per calendar window","none","daily SPY; 200-DMA",yes,"~7.5%/yr; MDD ~10% vs 24% unfiltered",high
Packet_2026-12-14_03,obp1aFGl-Fc,"Quant Radio: Calendar Anomalies in Trading","Calendar-window short put / synthetic long",options,"SPX/SPY options",daily,"in calendar window sell put or buy call + sell put","exit if underlying < put strike or delta stop (level not given)","expiry or window end","in market ~40% of time","options chain",partly,"harvests volatility risk premium",medium
Packet_2026-12-14_03,pBS5vrqrUjk,"This Trader Made +$700K in 6 MONTHS — While Working a Full-Time Job","Leveraged-ETF trend filter",positional,"TQQQ/NDX; India test Nifty 2-3x futures","daily; execute last 10 min","long 3x when NDX close > 250-day MA (or crosses above 50-day MA)","close < MA","close < MA","allocation % from model (rules not given)","daily NDX",yes,"~40%/yr live 3 yrs; MDD ~33%",medium
Packet_2026-12-14_03,pBS5vrqrUjk,"This Trader Made +$700K in 6 MONTHS — While Working a Full-Time Job","End-of-day rebalance to target weight",other,ETFs,daily,"compute target % 15-20 min before close; trade in last 10 min","n/a","n/a","none","intraday price",yes,"none",high
Packet_2026-12-14_03,rMaija9PiDA,"ORB Trading Strategy Explained Hindi - Breakout & Retest Trading","15-min ORB breakout-retest long",intraday,"US index/forex at NY open; test Nifty 9:15-9:30","15-min range; 1-min execution","1-min close above OR high, retest of OR high, hammer + green confirmation; buy on confirmation close","below retest candle low","target >= 2R","breakout must be candle close; NY open = 7 PM IST only in US summer (8 PM in winter)","1-min OHLC",yes,"high-probability daily setups (no stats)",high
Packet_2026-12-14_03,rMaija9PiDA,"ORB Trading Strategy Explained Hindi - Breakout & Retest Trading","15-min ORB breakdown-retest short",intraday,"US index/forex at NY open; test Nifty","15-min range; 1-min execution","1-min close below OR low, retest, bearish engulfing; sell on close","above OR low","target >= 2R","breakout must be candle close","1-min OHLC",yes,"high-probability daily setups (no stats)",high
Packet_2026-12-14_03,rMaija9PiDA,"ORB Trading Strategy Explained Hindi - Breakout & Retest Trading","ORB immediate breakout entry",intraday,"US index/forex; test Nifty","15-min range; 1-min execution","enter on close of breakout candle","not given",">= 2R (assumed same)","none","1-min OHLC",yes,"risk of premature stop",medium
Packet_2026-12-14_03,sv90vnuQcRg,"STS 013 – Jack Vogel: Market anomalies and quantitative approach to investing","Time-series momentum 12/10-month",positional,"S&P 500; test Nifty 50 vs liquid fund",monthly,"stay invested if trailing 12-month (or 10-month) return > risk-free","n/a","to cash/bonds if <= risk-free","check monthly; stick to one rule","monthly index; risk-free rate",yes,"lagged buy-hold 2009-18 (8% vs 13%)",high
Packet_2026-12-14_03,sv90vnuQcRg,"STS 013 – Jack Vogel: Market anomalies and quantitative approach to investing","Cross-sectional momentum 6-15 months",positional,stocks,monthly,"buy top momentum stocks on 6-15 month lookback","n/a","rebalance (frequency not given)","none","monthly returns",yes,"momentum continues",medium
Packet_2026-12-14_03,sv90vnuQcRg,"STS 013 – Jack Vogel: Market anomalies and quantitative approach to investing","Buffett 90/10 allocation",investing,"index + short govt bonds",yearly,"90% index; 10% short-term govt bonds","n/a","n/a","none","n/a",yes,"Buffett suggestion",high
Packet_2026-12-14_03,sv90vnuQcRg,"STS 013 – Jack Vogel: Market anomalies and quantitative approach to investing","Band rebalancing 60/40",investing,"stocks/bonds",monthly,"rebalance when weight deviates beyond band (10% is example only)","n/a","n/a","none","portfolio weights",yes,"none",medium
Packet_2026-12-14_03,v36cWrjB3gY,"Global Market में कमजोरी, Indian Economy मजबूत! Vikas Khemani ने बताया किस सेक्टर में बनेगा पैसा!","Buy during pessimism (vintage effect)",investing,"Indian equities",yearly,"invest in gloom/doom sentiment when credit growth >= 17% and profit growth ~14-15%","n/a","5-10 years","macro indicators strong","credit growth; GST; profits; sentiment",partly,"such vintages gave 20-22% returns",low
Packet_2026-12-14_03,v36cWrjB3gY,"Global Market में कमजोरी, Indian Economy मजबूत! Vikas Khemani ने बताया किस सेक्टर में बनेगा पैसा!","Capital-markets theme",investing,"NSE capital-market stocks","5-10 years","buy on dips from highs (level not given)","n/a","n/a","none","sector data",partly,"long-term opportunity",low
```

ALL VIDEOS DONE: 20


---

# Packet_2026-12-14_04 — Answer

---

### Video 1: Linda Bradford Raschke on Day Type, Taylor Trading, Trade Location, More | futures io | yHJDIWSIKvE
Useful: YES

A. Key points
1. Uses the "3-10 oscillator" (fast and slow line; a 3/10 moving-average oscillator — exact MA lengths of the slow line number not given) only to support what the eye sees on daily/weekly charts.
2. Glances at daily and weekly chart formations for ~1 minute per market; trades about 24 markets.
3. Taylor 2–3 day cycle is the core: look for 2–3 days up or down.
4. "Extended run" = 7 closes on one side of the daily 5-period SMA. Frequency ≈ 9–10 times a year per market.
5. A condition that often precedes extended runs: breakout from daily chart formations (triangles etc.).
6. Swing duration scales with timeframe (5-min swing ~30 min; weekly swing ~5 weeks); the 2–3 day cycle lines up with 120-min or 240-min charts.
7. Homework every night with a bias: will tomorrow be a low-to-high or a high-to-low day? Trend for the day is always measured from the OPENING price (evening Globex open or 7 AM reading — both acceptable).
8. "Scalp-only days": e.g. take a penetration of the previous day's low but exit as price comes back up to that low; be out by the close.
9. Big secret: significant edge in holding overnight — she looks for setups with ≥ 65% chance of overnight follow-through.
10. Volatility breakout: breakout of the first 30-minute bar (rest of sentence cut).
11. Toby-Crabel-style idea (quoted): one trade a day, right 50% of the time, wins bigger than losses.
12. Quantifiable pattern: short the close the day after new momentum lows on the 2-period rate of change (ROC(2)); test: short on close of the first "flip down" in ROC(2), target $100 or ½ ATR next day.
13. In a downtrend, after two low-to-high (up) days → "sell short day" setup (Taylor); mirror in uptrend. Filter: do NOT expect a reversal against an extended run (e.g. two down days in an extended down run doesn't make a buy day). Counter-trend plays only if there is momentum divergence.
14. Key pivots, in order: previous day high/low (most important), then today's open, then Globex high/low.
15. Patterns flagged in scanner: "pinball" buy/sell, "5 SMA" buy/sell, new ROC momentum highs/lows, 3-bar triangle / 3-bar breakout coil.
16. Claim: ~60% of the time the 3-bar coil gives a readable breakout.
17. Condition where slow line, fast line and price all rise together exists ~10% of the time — very strong trend condition.
18. Indicators on chart: ROC(2), 5-period SMA, a "random" 20-period EMA.

B. Rules
| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1.1 | Extended-run definition / trend regime | swing | futures (test Nifty, BankNifty, MCX) | daily | Regime ON when 7 consecutive closes on one side of 5-SMA; trade only with that side | not given | regime ends when close crosses 5-SMA (inferred) | often preceded by chart-pattern breakout | daily OHLC | yes | ~9–10 per year per market | high |
| 1.2 | Taylor sell-short day | swing | futures | daily | In downtrend, after 2 consecutive low-to-high days (close > open), short next day (near prior high / on failure) | not given | next 1–2 days | skip if market in extended up-run; mirror for buy day in uptrend | daily OHLC | yes | – | medium |
| 1.3 | ROC(2) new momentum low → short close next day | swing (overnight) | futures (bonds, S&P) | daily | Day after ROC(2) makes new momentum low, short at close | not given | next day, target $100 or ½ ATR | first "flip down" of ROC(2) | daily OHLC | yes | positive expectancy (claim) | high |
| 1.4 | Overnight follow-through filter | swing (overnight) | futures | daily | Hold overnight only for setups with ≥ 65% historical follow-through | – | next day | trend day measured from open | daily OHLC | yes | edge in holding overnight | medium |
| 1.5 | Day-type bias from open | intraday | futures | intraday | Decide low-to-high or high-to-low day bias; trend for day = price vs opening price | – | close | key pivots: prior day H/L, open, Globex H/L | intraday OHLC | partly | – | medium |
| 1.6 | Scalp-only day at prior low | intraday | futures | intraday | Buy penetration below previous day's low | not given | exit on return to previous day's low; flat by close | scalp-only days (definition not given) | intraday OHLC | partly | – | medium |
| 1.7 | First-30-min bar breakout | intraday | futures | 30-min | Enter on break of first 30-min bar high/low | not given | not given | – | intraday OHLC | partly | – | low |
| 1.8 | 3-bar triangle / coil breakout | swing | futures | daily (or 120/240-min) | Trade breakout of 3-bar contracting range | not given | not given | – | OHLC | yes | readable ~60% of time | medium |
| 1.9 | 3-10 oscillator alignment | swing | futures | daily | Strong trend when price, fast line and slow line all rise together | – | – | occurs ~10% of time | daily close | yes | very strong condition | medium |

C. Forecasts to track: none.

D. Comment: Several precise, codable definitions (7 closes vs 5-SMA, ROC(2) momentum low, ≥ 65% overnight). Weakness: "pinball" and "scalp-only day" are named but not defined in this transcript; stops are never given.

---

### Video 2: MASTER VWAP: INTRADAY OPTION ENTRY – सही ENTRY कैसे लें? | Nitin Murarka | Nifty Ke Nishanebaaz | Nitin Murarka Nifty ke Nishanebaaz | zA1Zms1vwvQ
Useful: YES

A. Key points
1. If trend and data are positive, enter on a pullback, not in a running market (FOMO entries at the top of a big move = "bad entry").
2. Option buyer risk when chasing: if market pauses, premium decays (example bought ₹100 → ₹90 or ₹85); a small pullback crushes expensive premiums (theta + delta loss).
3. "Better entry": wait for pullback toward VWAP, then a price-candle confirmation after the pullback.
4. Market participants: retail (typically 10–15 lots, max ~20 lots per order), FIIs (100/200/500 lots), prop funds (200–500 lots), DIIs (200–500 lots). Strong hands build positions near VWAP.
5. VWAP calc: tick data → tick price × volume; for 5/10/15/30-min candles use typical price = (High + Low + Close) ÷ 3 (open not used). Example: H 101, L 98, C 100.
6. Worked example: bar A TP ₹100 × vol 100; bar B TP ₹102 × vol 300; bar C TP ₹101 × vol 100 → VWAP ₹101.40. (Transcript says total volume 400 — transcript may be wrong; correct total is 500, and 50,700 ÷ 500 = 101.40.)
7. Highest-volume bar (bar B) has the most relevant high/low as support/resistance.
8. Intraday: VWAP anchored from today's open; for carry-forward positions use previous 4–5 days setting.
9. Ignore VWAP for first ~20% of the session (~1–1¼ hours of the 6½-hour session) → rely on it only after 10:15 AM (9:15–10:15 is unreliable).
10. VWAP vs SMA vs EMA: VWAP uses price and volume; SMA = sum of closes ÷ periods; EMA weights the latest prices more.

B. Rules
| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2.1 | VWAP pullback option buy | options (intraday) | Nifty/BankNifty options | 5–15 min | After 10:15 AM, with trend positive (price above VWAP for calls), wait for pullback to VWAP and a bullish confirmation candle; buy ATM/near call (strike number not given) | number not given (below VWAP / pullback low inferred) | number not given | no entry on extended moves; mirror for puts below VWAP | intraday OHLCV, session VWAP | partly | fewer FOMO trades, cheaper premium | medium |
| 2.2 | Ignore early VWAP | intraday | NSE | intraday | Do not use VWAP signals before 10:15 AM (first ~20% of session) | – | – | – | intraday volume | yes | VWAP unreliable before volume builds | high |
| 2.3 | Typical-price VWAP on candles | other (indicator) | any | 5–30 min | Compute VWAP with (H+L+C)/3 × volume for bar data; tick close × volume for tick data | – | – | intraday anchor = today's open; carry-forward = last 4–5 days | OHLCV | yes | more accurate than close-based | high |
| 2.4 | High-volume bar levels | intraday | any | intraday | Treat high/low of the highest-volume bar as key S/R | – | – | – | OHLCV | yes | more relevant S/R | medium |

C. Forecasts to track: none.

D. Comment: Good practical point on avoiding chasing premium and on the 10:15 AM VWAP cut-off. Weakness: no stop, target, strike or trend definition is given, so the core rule is only partly testable; lot-size figures per participant are the speaker's assumptions.

---

### Video 3: How Dividends Work--Dividends Explained | Chris Invests | zd0n2rpt_qM
Useful: NO — basic explainer (NAV = assets − debts; funds give diversification; a dividend isn't always good, e.g. GM borrowed to pay dividends); no numbers or rules.

---

## Top 10 most promising rules
1. **1.1 Extended run (7 closes on one side of 5-SMA)** — precise definition with a stated frequency (~9–10/yr/market); easy regime filter on Nifty.
2. **1.3 Short close after new ROC(2) momentum low** — fully specified next-day trade with target ($100 or ½ ATR).
3. **1.4 ≥ 65% overnight follow-through filter** — gives a measurable benchmark for overnight-holding setups.
4. **2.2 Ignore VWAP before 10:15 AM** — simple, testable NSE-specific timing filter.
5. **1.2 Taylor sell-short day after 2 up days in a downtrend** — classic 3-day cycle, codable from daily bars.
6. **2.1 VWAP pullback option entry after 10:15** — practical for Nifty option buyers once stop/target are fixed.
7. **1.8 3-bar triangle/coil breakout** — claimed ~60% readable; easy to scan.
8. **1.9 3-10 oscillator alignment (~10% of time)** — rare strong-trend state, worth quantifying.
9. **2.4 Highest-volume bar high/low as S/R** — cheap to test intraday.
10. **1.7 First-30-min bar breakout** — classic volatility breakout; compare with ORB rules from Packet 03.

## CSV

```csv
packet,video_id,title,rule,type,market,timeframe,entry,stop,exit,conditions,data_needed,testable,claim,clarity
Packet_2026-12-14_04,yHJDIWSIKvE,"Linda Bradford Raschke on Day Type, Taylor Trading, Trade Location, More","Extended run: 7 closes on one side of 5-SMA",swing,"futures; test Nifty/BankNifty/MCX",daily,"regime ON after 7 consecutive closes on one side of daily 5-SMA; trade only with that side","not given","when close crosses 5-SMA (inferred)","often preceded by chart-pattern breakout","daily OHLC",yes,"~9-10 extended runs per year per market",high
Packet_2026-12-14_04,yHJDIWSIKvE,"Linda Bradford Raschke on Day Type, Taylor Trading, Trade Location, More","Taylor sell-short day after 2 up days",swing,futures,daily,"in downtrend after 2 consecutive low-to-high days short next day","not given","next 1-2 days","skip during extended up-run; mirror buy day in uptrend","daily OHLC",yes,"none",medium
Packet_2026-12-14_04,yHJDIWSIKvE,"Linda Bradford Raschke on Day Type, Taylor Trading, Trade Location, More","Short close day after new ROC(2) momentum low",swing,"futures (bonds, S&P)",daily,"day after ROC(2) new momentum low short at close","not given","next day; target $100 or 1/2 ATR","first flip down of ROC(2)","daily OHLC",yes,"positive expectancy",high
Packet_2026-12-14_04,yHJDIWSIKvE,"Linda Bradford Raschke on Day Type, Taylor Trading, Trade Location, More","Overnight follow-through >= 65%",swing,futures,daily,"hold overnight only for setups with >= 65% historical follow-through","n/a","next day","trend day measured from open","daily OHLC",yes,"significant edge in holding overnight",medium
Packet_2026-12-14_04,yHJDIWSIKvE,"Linda Bradford Raschke on Day Type, Taylor Trading, Trade Location, More","Day-type bias from opening price",intraday,futures,intraday,"bias low-to-high or high-to-low; trend = price vs open","n/a",close,"pivots: prior day H/L then open then Globex H/L","intraday OHLC",partly,"none",medium
Packet_2026-12-14_04,yHJDIWSIKvE,"Linda Bradford Raschke on Day Type, Taylor Trading, Trade Location, More","Scalp-only day at prior day low",intraday,futures,intraday,"buy penetration below previous day low","not given","exit on return to previous day low; flat by close","scalp-only day (definition not given)","intraday OHLC",partly,"none",medium
Packet_2026-12-14_04,yHJDIWSIKvE,"Linda Bradford Raschke on Day Type, Taylor Trading, Trade Location, More","First 30-min bar breakout",intraday,futures,30-min,"enter on break of first 30-min bar high/low","not given","not given","none","intraday OHLC",partly,"none",low
Packet_2026-12-14_04,yHJDIWSIKvE,"Linda Bradford Raschke on Day Type, Taylor Trading, Trade Location, More","3-bar triangle / coil breakout",swing,futures,"daily or 120/240-min","trade breakout of 3-bar contracting range","not given","not given","none",OHLC,yes,"readable breakout ~60% of time",medium
Packet_2026-12-14_04,yHJDIWSIKvE,"Linda Bradford Raschke on Day Type, Taylor Trading, Trade Location, More","3-10 oscillator alignment",swing,futures,daily,"strong trend when price, fast line and slow line all rise together","n/a","n/a","occurs ~10% of time","daily close",yes,"very strong condition",medium
Packet_2026-12-14_04,zA1Zms1vwvQ,"MASTER VWAP: INTRADAY OPTION ENTRY – सही ENTRY कैसे लें? | Nitin Murarka | Nifty Ke Nishanebaaz","VWAP pullback option buy",options,"Nifty/BankNifty options",5-15 min,"after 10:15 with price above VWAP wait pullback to VWAP + bullish confirmation candle; buy call (strike not given)","number not given","number not given","no entry on extended moves; mirror puts below VWAP","intraday OHLCV; session VWAP",partly,"fewer FOMO trades; cheaper premium",medium
Packet_2026-12-14_04,zA1Zms1vwvQ,"MASTER VWAP: INTRADAY OPTION ENTRY – सही ENTRY कैसे लें? | Nitin Murarka | Nifty Ke Nishanebaaz","Ignore VWAP before 10:15 AM",intraday,NSE,intraday,"no VWAP signals before 10:15 (first ~20% of session)","n/a","n/a","none","intraday volume",yes,"VWAP unreliable before volume builds",high
Packet_2026-12-14_04,zA1Zms1vwvQ,"MASTER VWAP: INTRADAY OPTION ENTRY – सही ENTRY कैसे लें? | Nitin Murarka | Nifty Ke Nishanebaaz","Typical-price VWAP on candles",other,any,5-30 min,"VWAP = sum((H+L+C)/3 x volume)/sum(volume); tick data uses tick price","n/a","n/a","intraday anchor = today open; carry-forward = last 4-5 days",OHLCV,yes,"more accurate than close-based",high
Packet_2026-12-14_04,zA1Zms1vwvQ,"MASTER VWAP: INTRADAY OPTION ENTRY – सही ENTRY कैसे लें? | Nitin Murarka | Nifty Ke Nishanebaaz","Highest-volume bar high/low as S/R",intraday,any,intraday,"treat high/low of highest-volume bar as key support/resistance","n/a","n/a","none",OHLCV,yes,"more relevant S/R",medium
```

ALL VIDEOS DONE: 3


---

# Packet_2026-12-14_05 — Answer

Note on dates: most videos/articles give no publish date. Forecasts below use "video date not given (packet date 14 Dec 2026)" unless a date is stated.

---

### Video 1: Gap-Down Opening: What Should You Do? Anil Singhvi on Nifty Support Levels & Triple Top | Zee Business | 0tclBeOCphI
Useful: PARTLY

A. Key points
1. On a gap-down opening, don't panic.
2. After a big one-sided rally, the FIRST big gap-down usually gets bought hard (yesterday's gap-down got a good bounce).
3. Supports: Nifty 25,350–25,500; BankNifty 62,500–62,600 (heard "62,562 600", transcript may be wrong).
4. Triple-top watch on Nifty: 27 Sep 2024 top (heard "2627" — likely 26,277, transcript may be wrong); 5 Jan (this year) lifetime high 26,373; 30 Nov top 26,150; yesterday again near 26,000.
5. 26,000 call strike: very heavy OI — heard "about 2.5 crore shares: 1.64 crore weekly + 50 lakh monthly" and also "more than 1 crore" (numbers don't add up — transcript may be wrong).

B. Rules
| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1.1 | First gap-down after one-sided rally gets bought | intraday/swing | Nifty | daily/intraday | Buy the first big gap-down open after a strong one-sided rally (size of gap and rally: number not given) | number not given | number not given | it must be the FIRST gap-down after the rally | daily OHLC | partly | first gap-down is bought strongly | medium |
| 1.2 | Heavy call OI = resistance | options | Nifty | intraday/weekly | Treat strike with largest weekly + monthly call OI (26,000) as resistance | – | – | combine with triple-top levels | option chain OI | partly | 26,000 is a cap | medium |

C. Forecasts to track: Nifty support 25,350–25,500 and BankNifty 62,500–62,600 should hold; 26,000 (OI) and 26,150–26,373 (triple top) are resistance — date: video date not given (packet 14 Dec 2026).

D. Comment: The "first gap-down after a rally is bought" idea is testable on Nifty history (define rally as e.g. N-day % gain). Triple-top and OI levels are just commentary.

---

### Video 2: 💎 Ola, Inox Wind aur Jubilant Pharmova me Tezi? | VLA Ambala & Experts Top Picks | Technical Edit | 3p3k-ibYjbA
Useful: PARTLY

A. Key points
1. Ola Electric: buy ~₹34.53; SL ₹29 closing basis (≈ 15% risk); T1 ₹40 (≈ 17%). Stock near 20- and 50-day MAs → small risk, 1:2–1:3 possible later. Second expert: trading SL ₹31 closing; above ₹38 targets ₹42, ₹48, ₹60 (within a year). Price history: ₹250 peak → ~₹51 earlier (volatile).
2. Inox Wind: CMP ₹51.28; SL ₹47 (don't hold below); targets ₹55, ₹60; heavy overhead supply.
3. MV Photovoltaic (~₹264): failed breakout at ₹350, fell non-stop to ₹225; heavy overhead supply; 10- and 30-week MA referenced — no buy.
4. Kirloskar Brothers: failed breakout, fell ₹2,175 → ₹1,500; bounce to ₹1,640 (10-week MA) and ₹1,760 (20-week MA) — not a buy.
5. Jubilant Pharmova crossed ₹1,100 (+3%), new intraday high.

B. Rules
| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2.1 | Avoid failed-breakout stocks until they reclaim weekly MAs | positional | NSE stocks | weekly | Do not buy bounces into 10/20/30-week MA after a failed breakout and non-stop fall | – | – | overhead supply | weekly OHLC | partly | bounces get sold | medium |
| 2.2 | Buy near 20/50-DMA with closing SL | swing | NSE stocks | daily | Buy when price is near both 20-DMA and 50-DMA | closing-basis SL below support | T1 then review | – | daily OHLC | partly | small risk, 1:2–1:3 | low |

C. Forecasts to track (video date not given; packet 14 Dec 2026): Ola Electric buy ₹34.53, SL ₹29/31, T ₹40 → ₹42/48/60 (1 year); Inox Wind CMP ₹51.28, SL ₹47, T ₹55/60.

D. Comment: TV stock tips; the only reusable idea is the "failed breakout + overhead supply = avoid" filter. Ola trade's own experts flag poor RR (risk ₹5 for ₹6).

---

### Video 3: 💎 IGL, Prime Focus aur Jubilant Pharmova me Tezi? | VLA Ambala & Experts Top Picks | Technical Edit | 7fehDcltyCI
Useful: PARTLY

A. Key points
1. After a 13–14% move, don't add; trail SL to cost.
2. Prime Focus CMP ₹235: SL ₹215; targets ₹250–270.
3. Narayana Hrudayalaya (~₹2,100, 52-week/all-time high): cup-and-handle breakout → 8-day tight range → follow-through; T1 done, T2 ₹2,159 (high ₹2,134); relative strength → hold with trailing SL.
4. Go Digit (~₹243–244): support ₹223–235; 6–12 month view: hold with strict closing SL ₹220–225.
5. IGL: targets ₹165 then ₹180 (by this financial year); SL ₹140 (one expert first said ₹150).
6. BPCL: SL ₹285, possible ₹350 (not a recommendation).
7. Jubilant Pharmova (~₹1,080): ~1-year (242-day) base, top ~₹1,092; buy on breakout above ₹1,095; targets ₹1,176–1,200.
8. Another stock (name not given): fell 45% in 51 days, low on 30 Oct, sideways since; weekly 10-MA catching down.
9. Expert rule: completely avoid "buying climax" and failed-breakout counters for 2–3 years.
10. Stock (name not given) boxing between 10- and 30-week MAs; weekly close below ₹310 → ₹280–288.
11. Ather: breakout above ₹2,000 this week, consolidating; SL ₹1,980 short-term, below ₹1,900 positional.
12. JK Tyre: close above ₹388 (heard "388 300") → ₹410; weaker than Apollo Tyres and CEAT.

B. Rules
| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 3.1 | Cup-and-handle + 8-day tight range + follow-through at ATH | swing/positional | NSE stocks | daily | Buy follow-through after cup-and-handle breakout and ~8-day tight range at fresh all-time high | trailing SL (level not given) | trail | relative strength vs market | daily OHLC, RS | partly | – | medium |
| 3.2 | ~1-year base breakout | positional | NSE stocks | daily | Buy on close above top of ~242-day base (e.g. > ₹1,095) | not given | measured move (e.g. ₹1,176–1,200) | – | daily OHLC | yes | – | medium |
| 3.3 | Avoid buying-climax / failed-breakout stocks 2–3 yrs | investing | NSE stocks | weekly | exclude from watchlist for 2–3 years | – | – | buying climax definition not given | weekly OHLCV | partly | – | medium |
| 3.4 | Trail SL to cost after ~13–14% move | swing | NSE stocks | daily | – | move SL to entry | – | after big quick move | – | yes | – | high |

C. Forecasts to track (video date not given; packet 14 Dec 2026): Prime Focus ₹235 → ₹250–270, SL ₹215; Narayana T2 ₹2,159; Go Digit SL ₹220–225; IGL ₹165/₹180 by end FY27 (Mar 2027), SL ₹140; Jubilant Pharmova > ₹1,095 → ₹1,176–1,200; Ather SL ₹1,980/₹1,900; JK Tyre > ₹388 → ₹410.

D. Comment: The cup-handle + tight-range + follow-through sequence is a known CANSLIM/Minervini-style setup and codable; "avoid failed breakouts for 2–3 years" is an unusual, strict filter worth testing.

---

### Video 4: PI Industries पर BofA की बड़ी रिपोर्ट! क्यों किया Stock को Downgrade? | Zee Business | 8hCPnqEYiMQ
Useful: PARTLY

A. Key points
1. PI Industries fell 13% in a day after BofA downgrade.
2. Target cut: earlier target heard "350" (likely ₹4,350 — transcript may be wrong) → now ₹1,520 (as heard).
3. Company cut standalone guidance: net sales −12%; operating profit "−132%" (looks wrong — transcript may be wrong); ordinary profit ~−90%.
4. Cause: herbicide pyroxasulfone (Kumiai Chemical, heard "Pyroxsfin/AXW variant") shipments delayed; this molecule is ~40% of revenue.
5. The risk was already visible in fine print of the earlier quarter's guidance.

B. Rules
| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4.1 | Single-product concentration red flag | investing | NSE stocks | quarterly | Avoid/reduce when one product ≥ 40% of revenue AND company cuts guidance | – | exit on guidance cut | read guidance fine print | segment revenue, guidance | partly | big downside on such cuts | medium |

C. Forecasts to track: BofA target ₹1,520 (as heard) — date not given (packet 14 Dec 2026).

D. Comment: Good qualitative principle (product concentration + guidance language). Several numbers in the transcript look garbled; verify from BofA report.

---

### Video 5: एक Indicator बताएगा Entry, SL और Target | Best Intraday Trading Indicator | Works In Every Market | HOLD with Priyank | 8m5LByi6pdI
Useful: YES

A. Key points
1. Strategy base: EMA 21; signals only on closed candles.
2. When a candle closes on the other side of EMA 21 → arrow (green above / red below); then break-and-retest; "Ready" label appears on the retest candle.
3. Long: enter when price breaks the HIGH of the "Ready" candle; SL below that candle's low (stop spans 1, max 2 candles). Short: mirror — enter on break of LOW of Ready candle, SL at its high.
4. T1 = 1.5R; book ~60% at T1; move SL to entry; trail rest until a candle closes back below (for long) EMA 21.
5. Best timeframe for Indian markets: 5-minute (15-min also works).
6. How many candles allowed for the break: in his other video (number not given here).
7. Risk 1–2% per trade (₹1,000–2,000 on ₹1 lakh). Position size = risk ÷ SL. Example: ₹2,000 risk, 50-point SL → 40 qty; Nifty lot 65 → he takes 1 lot when answer is 40, 50 or 70, and 2 lots at 110. ⚠ Taking 1 lot (65) when the formula says 40 exceeds the 2% risk — logic inconsistent.
8. Expectancy example: 100 trades, 50 wins at 1.5R (₹3,000) and 50 losses (₹2,000) → net +₹50,000 before ~₹15,000 costs.
9. Claims: only one SL in all of November; one target 89.3 points; example long at 25,304.
10. Paper-trade 100 signals (~90 days, or ~1 month on 5-min) before going live.
11. SEBI stat quoted: 90% lose (and 90% of them in the first 90 days) — loosely quoted.

B. Rules
| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 5.1 | EMA-21 cross + retest "Ready" candle break | intraday | Nifty, stocks, any | 5-min (also 15-min) | Candle closes across EMA 21 → wait retest candle; buy on break of its high (sell on break of low) | other side of retest candle (1–2 candles) | 60% at 1.5R; rest trail until close back across EMA 21; SL to entry after T1 | signals on candle close only; max candles to trigger: number not given | 5-min OHLC | yes | only 1 SL in November | high |
| 5.2 | Fixed-fraction sizing | other (risk) | F&O | – | qty = (1–2% of capital) ÷ SL points; round to lots | – | – | don't exceed risk when rounding up | lot sizes | yes | 50% win rate at 1.5R is profitable | high |

C. Forecasts to track: none.

D. Comment: Mechanical and codable (EMA21 + retest + 1.5R + trail). Weaknesses: "retest" and "Ready" logic is in a proprietary indicator; lot-rounding example breaks his own risk rule.

---

### Video 6: Perfect Entry & Exit with 5-20 EMA Strategy (Intraday Reversal Mastery) | AbhishekXTrades | AgDZVDuxrec
Useful: YES

A. Key points
1. 5-min chart; EMA 5 and EMA 20.
2. Long setup: after bullish crossover (EMA 5 above EMA 20), wait for a pullback of 1 or max 2 RED candles ("2 = correction, 3 = reversal").
3. Mark the HIGH of the red pullback candle; enter when price breaks it. If not broken, use the next candle's high; the break must happen within the next 3 candles, else setup invalid.
4. If 3 consecutive pullback candles form → no trade.
5. A trigger candle at the crossover itself is also valid.
6. SL: swing low (or just below the trigger structure); target 1:2.
7. Short: mirror — after bearish crossover, 1–2 GREEN candles, mark low, enter on break within 3 candles; SL above; target ≥ 2× SL.
8. Trade mainly in the morning (most volume); after ~11:45 reduce quantity; afternoon/evening lower probability.
9. If SL is too large for 1:2, halve the stop/size (example).
10. Claims: accuracy 50–55% alone; 70–75% with FII/DII data filter (skip bullish entries when data is bearish, wait for bearish crossover); title says 80–90% (claim).

B. Rules
| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 6.1 | 5/20 EMA crossover pullback (long) | intraday | Nifty/BankNifty/stocks | 5-min | After EMA5 > EMA20 crossover, 1–2 red candles → buy-stop above red candle high; must trigger within 3 candles | swing low | 1:2 | no trade if 3+ pullback candles; prefer before 11:45 | 5-min OHLC | yes | 50–55% accuracy | high |
| 6.2 | 5/20 EMA crossover pullback (short) | intraday | same | 5-min | After EMA5 < EMA20, 1–2 green candles → sell-stop below green candle low within 3 candles | swing high | 1:2 | same | 5-min OHLC | yes | same | high |
| 6.3 | FII/DII data filter | intraday | Nifty | daily | Take only trades in direction of FII/DII derivative positioning | – | – | method of "decoding" not given | FII/DII F&O data | partly | raises accuracy to 70–75% | low |

C. Forecasts to track: none.

D. Comment: Cleanly codable rules (1–2 candle pullback, 3-candle trigger window, morning only). Accuracy claims are not backed by stats; the FII/DII filter is undefined.

---

### Video 7: Global Market में हाहाकार, भारतीय बाजार बना चट्टान! AI Funding Crisis का कितना होगा असर? | Zee Business | CnjKpScpVTs
Useful: PARTLY

A. Key points
1. US Fed hiked rates by 25 bps and signalled more hikes in 2027; US annual inflation 3.7%.
2. Korea KOSPI and Taiwan fell > 5%; Nikkei ~4% in a day.
3. From peaks: Korea −44%, Taiwan −26%, Brazil ~−20–21%, Nikkei ~−20%, Nasdaq −16%, Nifty −14% (some figures garbled, e.g. "Nasdaq 167%" — transcript may be wrong).
4. FII stake in India below 15%; FII impact on Indian market falling.
5. Global money went to US/Korea/Taiwan AI build-out (hyperscalers' capex); Korea+Taiwan weight in MSCI EM > 30%; if that falls India gets more. India's MSCI weight now > 12% (no reason to go to 20%, last seen ~2022–23 — garbled).
6. India: investment ≈ 34% of GDP, of which 32% from domestic savings, 2% foreign.
7. Rate history: 10-yr G-sec fell 12% → 5% (2003–04) yet the big 2004–08 bull run came while yields rose 5% → 8%; similar post-2020 (FDs ~4%, liquid funds ~3%, then market doubled as rates rose). In US, rates ~1% in 2021–22, now 4–5%, market still rose.
8. Nasdaq historically falls 30–35% every ~4 years; trailing P/E ~29–30; speaker expects ~10% more fall (heard "101%" — transcript may be wrong).
9. Rupee near 100/USD held artificially by RBI (as stated).
10. High-inflation decades: nominal GDP growth ~14%; 4–6% inflation → 10–12%.
11. India gives "non-binary" outcome: 12–15% returns with patience.

B. Rules
| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 7.1 | Rising yields don't stop Indian bull runs | macro | Nifty | yearly | Don't exit equities just because 10-yr G-sec rises | – | – | – | 10-yr G-sec, Nifty history | yes | 2004–08 rally with yields 5→8% | medium |
| 7.2 | Nasdaq 4-year drawdown cycle | macro | Nasdaq | yearly | Expect 30–35% falls about every 4 years | – | – | trailing P/E ~29–30 | Nasdaq history | yes | historical pattern | medium |

C. Forecasts to track (video date not given; packet 14 Dec 2026): Nasdaq to fall ~10% more (as heard); Indian market 12–15% long-term returns; Fed more hikes in 2027.

D. Comment: Useful macro context; the yields-vs-equity history is an interesting, testable claim. Many numbers are garbled in captions.

---

### Video 8: 💎 Swiggy, Hikal aur Apollo Tyres me Tezi? | VLA Ambala & Experts Top Picks | Technical Edit | DHWnMPS5F_g
Useful: PARTLY

A. Key points
1. Jubilant FoodWorks: breakout, possible long-term bottom; targets ₹230–240 in 1–2 months (15–20%); SL trailed from ₹180–182 to ₹190.
2. Hikal: CMP ₹258 (+10% today); SL ₹240; intraday targets ₹270, ₹277; BTST/swing target ₹350.
3. Advice: use only ~80% of normal exposure; market may dip another 150–200 points.
4. Stock (name not given): trade target ₹4,200 (3–4 weeks), investment target ₹5,000 (~6 months / 2 quarters); SL ₹3,300.
5. Stock (name not given): fell from ₹1,530 (July) to ~₹1,000 (−33%), half of ATH ₹2,200, low ₹964; 10-week MA ₹1,044; above it → ₹1,120–1,122; expert not interested in playing the bounce.
6. Stock (name not given): breakout above ₹438–439; add at ₹440–442; SL ₹428; targets ₹465, ₹470 (later said ₹480 — conflict); 2–3 day view.

B. Rules
| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 8.1 | Reduced exposure in weak market | other (risk) | NSE | – | Use ~80% of normal position size when market expected to dip | – | – | market weak | – | partly | – | medium |
| 8.2 | Don't play bounces into 10-week MA after 33% fall | swing | NSE stocks | weekly | skip bounce until close > 10-week MA | – | – | – | weekly OHLC | partly | – | low |

C. Forecasts to track (video date not given; packet 14 Dec 2026): Jubilant FoodWorks ₹230–240 in ~2 months, SL ₹190; Hikal ₹270/277 intraday, ₹350 swing, SL ₹240; unnamed: ₹4,200 (≤ 1 month) / ₹5,000 (6 months), SL ₹3,300; unnamed: > ₹439 → ₹465/470–480 in 2–3 days, SL ₹428.

D. Comment: Pure tips with levels; several stock names were lost in the filtered transcript, so some forecasts can't be tracked.

---

### Video 9: ETF Trading Strategy | 2X Returns than Nifty | Pushkar Raj Thakur: Stock Market Educator 📈 | EfeUWf8W9No
Useful: YES

A. Key points
1. Trend-following swing/positional system on ETFs using Supertrend on the WEEKLY chart (Supertrend parameters number not given).
2. Entry when weekly Supertrend turns bullish (example start date 22 May 2023).
3. Exit only on a WEEKLY CLOSE below Supertrend — ignore intra-week breaks.
4. Re-enter on the next bullish flip; "accumulate profit".
5. Universe: sector/thematic ETFs (Pharma BeES, midcap ETF, PSU bank etc.); many have data only from ~2022.
6. Example uptrend move: +57% on weekly.
7. Claims: an ETF returned "2,800%+" from the 21 Apr 2003 low vs Nifty much less; another comparison 145% vs Nifty 32% (periods unclear).
8. Claim: "Nifty Next 50 will always beat Nifty" — ⚠ not true every period.
9. Lump-sum vs SIP variant promised for next video.

B. Rules
| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 9.1 | Weekly Supertrend ETF trend-following | positional | NSE ETFs (sector, Next 50, midcap) | weekly | Buy when weekly Supertrend flips bullish | weekly close below Supertrend | weekly close below Supertrend | ignore intra-week breaks; parameters not given (test default 10,3) | weekly OHLC of ETFs/indices | yes | ~2× Nifty returns | high |

C. Forecasts to track: none.

D. Comment: Simple and testable on sector indices back to 2003 (use index data where ETF history is short). Return claims (2,800%, 145% vs 32%) mix periods and pick the best ETF — survivorship/selection bias.

---

### Video 10: Your Profit Is Shrinking. Does Your Rule Say Exit? | Malkansview clips | FOar0njGedk
Useful: PARTLY

A. Key points
1. Exited options when the next day broke the previous day's 15-minute low.
2. Also RSI broke 40 on the 15-min / hourly chart (RSI period not given).
3. Risk logic: an option at ₹100 can go to 200/400 or reverse at 120, but if it goes to 90 you can cut risk — follow the stop process even when profit shrinks.

B. Rules
| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 10.1 | Exit long when 15-min swing low breaks / RSI < 40 | options/swing | Nifty options | 15-min/hourly | – | – | exit on break of prior 15-min low OR RSI < 40 on 15-min/hourly | RSI period not given | 15-min OHLC | yes | protects open profit | medium |

C. Forecasts to track: none.

D. Comment: Short clip; useful as a concrete trailing-exit rule for option longs. Mostly psychology talk otherwise.

---

### Video 11: Awaaz@9 LIVE: दिनभर की हर बड़ी खबर एक जगह, एक नजर! | India Politics, Geopolitics, Market & Crude Oil | CNBC Awaaz. | I95p_aBTh8M
Useful: PARTLY

A. Key points
1. Crude fell ~7%: Brent below $84 (heard "884" — transcript may be wrong), WTI ~$75; unwinding of West Asia-conflict longs; crude still ~+45% this year.
2. Crude range now $85–95; in 2027 range may shift to $75–85.
3. Nifty +0.8%, Sensex up near day high, BankNifty +1%+; Auto +1.6%, PSU Bank/Finance up; IT −0.8%, Metal down.
4. RIL–Govt KG basin gas migration dispute resolved after 13 years.
5. Swiggy +12% today, +20% in 3 days; ~340 corporate-support layoffs → margin improvement expected.
6. India–EU FTA to be signed 16–17 Dec in Brussels (99% goods coverage, as stated).
7. NFO: Abakkus Dynamic Asset Allocation Fund open 8–22 Dec (promo — no rule).

B. Rules: none testable (news bulletin).

C. Forecasts to track: Brent $85–95 range now, $75–85 in 2027 (video date not given; packet 14 Dec 2026); India–EU FTA signing 16–17 Dec 2026.

D. Comment: News only; the crude range forecast is the one item to track.

---

### Video 12: Change in oi Strategy | change open interest देख कर ट्रेडिंग करना सीखो | 5 entry strategy | Trade With Oi DATA | JPs47znwZh8
Useful: PARTLY

A. Key points
1. At 9:30 AM, in the Nifty option chain find: (1) strike with highest volume, (2) highest change in OI, (3) highest total OI.
2. For intraday, change in OI + volume matter more than total OI (big players = volume).
3. Support = put strike where both volume and change in OI are highest (example: 21,900, with ATM 21,950; volume ~1,56,000, change OI ~51,000 as heard).
4. Resistance = call strike with highest change in OI (example 22,000 = strong); next (22,100) = weak resistance.
5. Trade bullish only when support is strong AND resistance is weak (or weakening). If resistance is strong → no trade.
6. Signal of breakout: buyers/positions building at the resistance strike (22,000) at 9:30–9:35 before price reaches it, sellers cutting → breakout later (example at 11:00).
7. Lower supports stacked at 21,850, 21,800, 21,750, 21,700, 21,650 (as heard, "2850/2750/2650" garbled).

B. Rules
| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 12.1 | 9:30 OI support/resistance filter | intraday/options | Nifty options | intraday (9:30 snapshot) | Go long only if put strike with max volume + max ΔOI (support) is near ATM AND call-side ΔOI resistance is weak/being unwound | not given (below support strike inferred) | not given (next resistance strike inferred) | strong resistance = no trade | intraday option-chain snapshots (volume, ΔOI, OI) | partly | predicts breakout direction before price | medium |

C. Forecasts to track: none.

D. Comment: Logic is plausible but "strong/weak" is never quantified, and entry/stop/target are missing. Needs historical intraday option-chain data to test.

---

### Video 13: Traders Hotline | Portfolio Tips: बाजार में कहां लगाएं पैसा? देखिए Experts की राय! | Share Market | CNBC Awaaz. | QFNEiAx42bY
Useful: PARTLY

A. Key points
1. US hiked 25 bps; Sensex weekly expiry day → volatile; IT −1.5%; power, defence (+2.5%, HAL +4% at life high) strong; NSE (unlisted) m-cap > ₹6 lakh crore.
2. Nifty: 25,800 is the pivot — longs keep SL below 25,800; below it → 25,500 target; shorts with day's high as SL.
3. IRCTC (₹441): hold; SL ₹415; support ₹430; resistance ₹460, ₹480 then ₹500–515.
4. Jio Financial: consolidation ₹200–220; SL ₹190 positional; above ₹230 → ₹280; then trail SL to ₹210, targets ₹300–310; buy on dips.
5. NSDL: support ₹760, break → ₹700; target ₹1,000 with 1-year hold.
6. Bajaj Finance: consolidates in 100–150 point ranges; zone ₹1,000–1,050; target ₹1,200.
7. Eicher Motors: weekly breakout at ₹8,000; SL ₹7,800; target ₹10,000 in ~1–1.5 years.
8. Stock (name not given): SL ₹1,580; above ₹1,635–1,650 → SL ₹1,620, next target ₹1,700+.
9. Highway Infra (~₹90; bought ~₹70): rose from ~₹40 to ₹90 into 200-week MA resistance → dip to ₹70–73 possible.
10. Cupid: SL ~₹400; targets ₹450–460. F&O inclusion doesn't guarantee a rally.
11. Fortis +6% in 14 days, ~13.5% in a month (heard "135%" — transcript may be wrong).

B. Rules
| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 13.1 | 200-week MA as resistance after big run | positional | NSE stocks | weekly | Avoid fresh buys when price hits 200-week MA after a 2× run; buy dip lower | – | – | – | weekly OHLC | yes | dip of ~20% likely | low |
| 13.2 | Breakout-level SL then trail | positional | NSE stocks | weekly | Buy weekly breakout (e.g. ₹8,000) | just below breakout (₹7,800 ≈ −2.5%) | target ~+25% (₹10,000) | – | weekly OHLC | partly | – | medium |

C. Forecasts to track (video date not given; packet 14 Dec 2026): Nifty < 25,800 → 25,500; IRCTC SL ₹415, ₹460/480/500–515; Jio Financial > ₹230 → ₹280, then ₹300–310; NSDL ₹1,000 in 1 yr (risk ₹700); Bajaj Finance ₹1,200; Eicher ₹10,000 in 1–1.5 yrs (SL ₹7,800); Highway Infra dip to ₹70–73; Cupid ₹450–460 (SL ₹400).

D. Comment: Caller Q&A tips; no system. 200-week-MA resistance idea is the only general rule.

---

### Video 14: 🔴Top 20 Stocks Picks LIVE | Stock Market | Top 20 Stocks | Business News | Anuj Singhal | CNBC Awaaz | T0_TMW61ewg
Useful: PARTLY

A. Key points
1. Tuesday = Nifty 50 weekly expiry; 4 up days, GIFT Nifty +60 points; Brent down ~3–4%.
2. Recent listings showing big moves (Gaja Alternative +14%, Indo MIM +10%, others 8.5–10%).
3. L&T: management meet — something to double by 2031 (item not clear), ROE traction.
4. Hindustan Copper: earnings growth comfort; tied to copper price.
5. Real estate = high beta: falls more in declines, recovers more in rebounds; Sobha near support.
6. TBO Tek: Jefferies Buy, target ₹1,905 vs ₹1,705 close; AI seen as synergy, not threat.
7. Lumino Industries results: revenue +19%, EBITDA +35%, margin 12% → 14% (+200 bps), profit +32% → positive.
8. Symbiotec Pharmalab: revenue +7%, EBITDA −22%, margin 28.5% → 20% (−800–900 bps), profit ₹30 cr → ₹14 cr → negative.
9. Lenskart: a holder (name unclear) cut stake from ~12% to ~9–10% then to ~5.25% — continued selling → negative.
10. Blue Star ~35% below high; data-centre cooling revenue as catalyst.
11. A company: 2 GW solar module order over 2 years; another: renewable mix ~70% by FY-end; a hotel stock target ₹675.

B. Rules
| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 14.1 | High-beta sector in market rebounds | swing | NSE realty | daily | Buy realty when market turns up after decline | – | – | sector beta > 1 | sector & index returns | yes | outperform in recoveries | medium |
| 14.2 | Results margin filter | swing | NSE stocks | quarterly | Positive if EBITDA growth > revenue growth (margin expansion ≥ 200 bps); avoid if margin contracts ≥ 800 bps | – | – | – | quarterly results | yes | – | medium |
| 14.3 | Promoter/major-holder continuous selling = negative | swing | NSE stocks | quarterly | Avoid while a large holder keeps cutting stake | – | – | – | shareholding data | yes | – | medium |

C. Forecasts to track (video date not given; packet 14 Dec 2026): TBO Tek ₹1,905 (Jefferies); hotel stock ₹675 (name not clear).

D. Comment: Daily news show; the margin-expansion/contraction filter and high-beta sector rule are generic but testable.

---

### Video 15: PRO Trader Shares BackTesting Secrets to Beat ANY Market! | Trading With Sidhant | TImbb3ELs-c
Useful: YES

A. Key points
1. Manual backtesting process (bar replay on BankNifty) with a log sheet: date, setup name, starting capital (₹1 lakh), lots (4 lots × 15 = 60 qty), session, side, entry, SL, exit, P&L.
2. "9:20 setup" (BankNifty, 5-min): uses the 9:15 candle; on a gap-up, needs a RED first candle AND enough gap room to fall; entry on break of that candle's LOW (short).
3. If the first candle is very large (e.g. 101 points; another 180 points), place entry at 50% of the candle; SL = 50% distance (e.g. 90 points); T1 = 1R (90 points), T2 = 2R (180 points); after T1, move SL to cost.
4. No trade if room to travel is too small (example: only 45 points of gap room → skip).
5. Inside-candle setup: big candle followed by small candle; entry on break of the small candle's high/low; skip if target area is too close.
6. Session split: opening session (9:15 start), middle session (skip), closing session 2:30–3:30 PM — most momentum comes in opening and closing sessions.
7. Other setups mentioned for testing: 9/21 EMA crossover.
8. Examples: 7 Sep 2023 entry 44,362, SL 44,409 → loss ₹2,820 (47 points × 60; heard "200820"); 5 Jul 2023 long 45,269, SL 45,182, exited at cost.
9. Write SL before entry in the log.

B. Rules
| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 15.1 | 9:20 gap-up red-candle short | intraday | BankNifty (futures/options) | 5-min | Gap-up + first 5-min candle red → sell on break of its low; if candle very big (≥ ~100 pts) enter at its 50% level | candle high (or 50% distance for big candle) | T1 1R, T2 2R; SL to cost after T1 | enough room to fall (≥ 45 points was NOT enough) | 5-min OHLC | yes | "decently profitable" (small sample) | high |
| 15.2 | Inside-candle breakout | intraday | BankNifty | 5-min | Buy/sell break of inside (small) candle high/low after a big candle | other side of inside candle (inferred) | not given | skip if target too close | 5-min OHLC | yes | – | medium |
| 15.3 | Skip middle session | intraday | NSE indices | intraday | Trade only opening session and 14:30–15:30 | – | – | middle session end time not given | intraday data | yes | momentum in open/close only | medium |

C. Forecasts to track: none.

D. Comment: Good backtesting discipline and a well-defined gap-up red-candle short with a 50%-entry rule for big candles. "Enough gap room" needs a number (only "45 is too little" is given).

---

### Video 16: Trading में रोज़ Loss क्यों होता है? गलत Entry छोड़ना सीखो | Jesse Livermore | AlphaZone Gs22 | ao2ZDOj-oxk
Useful: NO — only generic advice (wait for confirmation, respect S/R, 1% risk on ₹10,000, size by stop, keep a journal); no unusual numbers or setups.

---

### Video 17: Gold rises 2.2%, silver jumps 5.4% on MCX: What's driving the rally | CNBC-TV18 market (article) | cnbctv18-20042870
(video_id = article URL: cnbctv18.com …20042870.htm)
Useful: PARTLY

A. Key points (Gemini notes, checked)
1. 27 Nov: MCX Gold (Dec futures, Gemini writes "December 4") +2.2% at ₹1.24 lakh/10 g; MCX Silver +5.43% to ₹1.53 lakh/kg.
2. International silver rebounded to ~$42/oz after touching its lowest since August 2025.
3. Silver more volatile with stronger near-term momentum than gold; advice: don't chase sharp daily rallies, accumulate in stages.
4. India's jewellery exports to US +14.87% this year; a possible 25% US tariff could reverse this, impact visible in 45–60 days (export orders fixed in advance).
5. Proposed BTA with 17% tariff could restore competitiveness vs Thailand, Vietnam, China.

B. Rules (Gemini rules rewritten)
| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 17.1 | Staggered silver accumulation, no chasing | positional | MCX Silver / silver ETFs | daily | Don't buy on a day with ≥ X% rally (X not given); buy in tranches on dips (tranche size number not given) | not given | not given | high volatility | daily prices | partly | – | low |
| 17.2 | Tariff lag for jewellery exporters | investing/macro | NSE jewellery exporters | 45–60 days | Reduce exposure when 25% US tariff is imposed; expect numbers hit 45–60 days later | – | – | export share to US | tariff news, export data | partly | impact in 45–60 days | medium |

Gemini check: rule 1 marked "new" but it's generic; no numbers to test. Rule 2 is reasonable but "restrict positions" needs a trigger date.

C. Forecasts to track: Jewellery export hit within 45–60 days if 25% US tariff applies (article date ~27 Nov 2026 → check by late Jan 2027).

D. Comment: Price report; the only time-specific item is the 45–60 day tariff lag. Note: same date (27 Nov) as Video 19, which describes silver near a 15-month low — consistent with a sharp rebound day off the low.

---

### Video 18: Stocks to buy in 2027: Nomura bullish on these 10 sectors, lists top picks | ET Markets (article) | et-136554362
(video_id = article ID 136554362)
Useful: PARTLY

A. Key points (Gemini notes, checked)
1. Nomura: Nifty 28,000 by end-2027 (~9% upside → implies Nifty ~25,700 at time of note).
2. Bottom-up; avoid rate-sensitive, government-dependent/regulated, crowded/richly valued segments as cost of capital rises.
3. Banks: prefer large private banks (HDFC Bank, IDFC First) over PSUs; deposit mobilisation key in deficit liquidity; risk: rural stress (drought/El Niño).
4. Telecom: tariff hikes biggest driver; base case 15% hike in December; if delayed beyond March 2027 elections, FY27 EBITDA −2.5–3% (vs estimates); lower capex → faster FCF. Top pick Bharti Airtel.
5. Power: demand growth moderates in 2027 (high 2026 base); transmission structural. Top pick Acme Solar.
6. Internet: profitable growth theme; Swiggy, Paytm.
7. Pharma: domestic formulations growth 10–11%; chronic > acute; CDMO (China+1). Dr Reddy's, Sun Pharma, Alkem.
8. Capital goods/defence: coverage revenue +19% YoY, earnings +21%; HAL, GE Vernova T&D, BEL.
9. IT: FY28 growth > FY27; AI threat overblown, tailwind by FY29; mid-caps > large caps.
10. EMS/auto ancillaries: Dhoot Transmission.
11. Consumer: low-to-mid single digit volume growth FY28; premiumisation, luxury hotels; LG Electronics India, Lenskart.
12. Insurance/AMC: life insurers > health; SBI Life, Niva Bupa.

B. Rules (Gemini's 11 "rules" are really stock picks; condensed)
| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 18.1 | Avoid rate-sensitive / regulated / crowded sectors when cost of capital rises | investing | NSE | 1 year | Underweight such sectors while rates rise | – | – | rising rates | sector returns, rates | partly | – | medium |
| 18.2 | Nomura 2027 sector basket | investing | NSE | to end-2027 | Equal-weight basket of the named top picks | number not given | end-2027 | – | prices | yes (track vs Nifty) | outperform | medium |

Gemini check: "Nifty 28,000" is a forecast, not a rule; Gemini tagged it as Niyam — moved to section C.

C. Forecasts to track: Nifty 28,000 by 31 Dec 2027; telecom tariff hike ~15% (December base case); capital goods coverage revenue +19%, earnings +21% (FY28); pharma domestic formulations 10–11% growth (FY28).

D. Comment: Useful as a benchmark basket to track vs Nifty through 2027. The "March 2027 elections" telecom link is odd — verify in the original note.

---

### Video 19: Gold, silver rates crash: Silver prices dip more than gold | What should investors do amid rebound from 15-month low? | LiveMint markets (article) | mint-11795941232517
(video_id = article ID 11795941232517)
Useful: PARTLY

A. Key points (Gemini notes, checked)
1. MCX Silver fell 64% from its January peak to ₹1,51,503 (27 Nov); MCX Gold −31% from high to ₹1,24,309/10 g. ⚠ A 64% fall implies a peak near ₹4.2 lakh/kg — verify; may be a summary error.
2. On silver's capitulation day, volume 28,810 lots vs 30-session average ~13,000 (> 2×).
3. Gold resistance ₹1,26,300–1,27,000, then ₹1,30,000–1,30,700.
4. Silver support zone ₹1,47,000–1,49,000; treat bounce as reversal only on sustained recovery.

B. Rules
| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 19.1 | Capitulation volume signal | swing | MCX Silver/Gold (test Nifty stocks too) | daily | After a large decline, a down day with volume ≥ 2× 30-session average marks possible bottom; buy on next up-close (inferred) | below capitulation-day low (inferred) | not given | prior fall depth (64% here) | daily OHLCV | yes | capitulation → rebound | medium |
| 19.2 | Gold resistance zones | swing | MCX Gold | daily | – | – | book/avoid longs at ₹1,26,300–1,27,000 and ₹1,30,000–1,30,700 | – | daily prices | yes | resistance | medium |
| 19.3 | Silver support zone | swing | MCX Silver | daily | watch ₹1,47,000–1,49,000; buy only after sustained recovery (days not given) | below ₹1,47,000 (inferred) | – | – | daily prices | partly | support | low |

C. Forecasts to track (from 27 Nov 2026): MCX Gold resistance ₹1,26,300–1,27,000 / ₹1,30,000–1,30,700; MCX Silver support ₹1,47,000–1,49,000.

D. Comment: The 2× volume capitulation rule is the most testable item. The 64% silver drop figure looks suspicious; confirm with MCX data.

---

### Video 20: Stock to buy: Already up 30% in 6 months, why Axis Securities sees more rally in this pharma share | Target, rationale | LiveMint markets (article) | mint-11796117468509
(video_id = article ID 11796117468509)
Useful: PARTLY

A. Key points (Gemini notes, checked)
1. Axis Securities "Pick of the Week": Aarti Drugs Buy, target ₹536, horizon 6–9 months.
2. ₹600 crore capex: Sayakha greenfield speciality chemicals plant, intermediates lines, formulations.
3. Sayakha: ~50% of capacity for in-house Metformin intermediates → 80–90% captive demand, ~100 bps gross margin gain once at 2,200 TPM.
4. Tarapur: new 350–400 TPM plant for salicylate derivatives (Methyl Salicylate) to counter Chinese dumping.
5. Estimates FY27→FY29: sales ₹2,941 cr → ₹3,870 cr (~15% CAGR), EBITDA ₹382 cr → ₹522 cr (~17% CAGR), PAT ₹208 cr → ₹309 cr (~22% CAGR) — CAGRs computed by me.
6. Up 30% in 6 months; 52-week high ₹527.85, low ₹318.60.

B. Rules
| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 20.1 | Backward-integration capex margin play | investing | NSE pharma/chem | 6–9 months | Buy companies whose capex makes 80–90% of a key input captive (margin +~100 bps) | number not given | target ₹536 | PAT CAGR > sales CAGR | capex details, estimates | partly | margin gain ~100 bps | medium |

Gemini check: Gemini's entry "CMP ~₹500" is not in its own points (only 52-week high ₹527.85 is given) — CMP unverified; if CMP ≈ ₹500, upside to ₹536 is only ~7%, small for a 6–9 month call. No stop given.

C. Forecasts to track: Aarti Drugs ₹536 within 6–9 months of article date (article date not given; ~Nov–Dec 2026 → check by Jun–Sep 2027).

D. Comment: Solid fundamental rationale (captive intermediates, anti-dumping derivatives), but the target looks close to the 52-week high, limiting upside.

---

## Top 10 most promising rules
1. **6.1/6.2 5/20 EMA crossover pullback (1–2 candles, trigger within 3 candles, morning only)** — fully specified, easy to code on Nifty 5-min.
2. **5.1 EMA-21 cross + retest candle break, 60% at 1.5R, trail to EMA close** — complete entry/stop/target/trail logic.
3. **15.1 BankNifty 9:20 gap-up red-candle short with 50% entry for big candles** — precise, includes 1R/2R and breakeven rule.
4. **19.1 Capitulation volume ≥ 2× 30-session average** — simple, testable on MCX and NSE stocks.
5. **9.1 Weekly Supertrend on ETFs, exit only on weekly close** — low-effort positional system, testable on sector indices since 2003.
6. **1.1 First gap-down after a one-sided rally gets bought** — clear hypothesis to test on Nifty history.
7. **3.1 Cup-and-handle + 8-day tight range + follow-through at ATH** — known high-quality momentum pattern, codable.
8. **15.3 Trade opening and 14:30–15:30 sessions, skip middle** — easy time filter to add to any intraday system.
9. **12.1 9:30 option-chain support/resistance (volume + ΔOI) filter** — potentially strong for Nifty if "weak resistance" is quantified.
10. **3.3 Avoid buying-climax / failed-breakout stocks for 2–3 years** — unusual strict filter; can be tested as a watchlist exclusion.

## CSV

```csv
packet,video_id,title,rule,type,market,timeframe,entry,stop,exit,conditions,data_needed,testable,claim,clarity
Packet_2026-12-14_05,0tclBeOCphI,"Gap-Down Opening: What Should You Do? Anil Singhvi on Nifty Support Levels & Triple Top","First gap-down after one-sided rally gets bought",intraday,Nifty,"daily/intraday","buy first big gap-down open after strong one-sided rally (sizes not given)","number not given","number not given","must be first gap-down after the rally","daily OHLC",partly,"first gap-down is bought strongly",medium
Packet_2026-12-14_05,0tclBeOCphI,"Gap-Down Opening: What Should You Do? Anil Singhvi on Nifty Support Levels & Triple Top","Heavy call OI strike = resistance",options,Nifty,"intraday/weekly","treat strike with largest weekly+monthly call OI (26,000) as resistance","n/a","n/a","combine with triple-top levels","option chain OI",partly,"26,000 caps rallies",medium
Packet_2026-12-14_05,3p3k-ibYjbA,"💎 Ola, Inox Wind aur Jubilant Pharmova me Tezi? | VLA Ambala & Experts Top Picks","Avoid failed-breakout stocks until weekly MAs reclaimed",positional,"NSE stocks",weekly,"do not buy bounces into 10/20/30-week MA after failed breakout and non-stop fall","n/a","n/a","overhead supply","weekly OHLC",partly,"bounces get sold",medium
Packet_2026-12-14_05,3p3k-ibYjbA,"💎 Ola, Inox Wind aur Jubilant Pharmova me Tezi? | VLA Ambala & Experts Top Picks","Buy near 20/50-DMA with closing SL",swing,"NSE stocks",daily,"buy when price near both 20-DMA and 50-DMA","closing-basis SL below support","T1 then review","none","daily OHLC",partly,"small risk; 1:2-1:3",low
Packet_2026-12-14_05,7fehDcltyCI,"💎 IGL, Prime Focus aur Jubilant Pharmova me Tezi? | VLA Ambala & Experts Top Picks","Cup-and-handle + 8-day tight range + follow-through at ATH",swing,"NSE stocks",daily,"buy follow-through after cup-and-handle breakout and ~8-day tight range at all-time high","trailing SL (level not given)",trail,"relative strength vs market","daily OHLC; RS",partly,"none",medium
Packet_2026-12-14_05,7fehDcltyCI,"💎 IGL, Prime Focus aur Jubilant Pharmova me Tezi? | VLA Ambala & Experts Top Picks","~1-year base breakout",positional,"NSE stocks",daily,"buy close above top of ~242-day base (e.g. > 1,095)","not given","measured move (e.g. 1,176-1,200)","none","daily OHLC",yes,"none",medium
Packet_2026-12-14_05,7fehDcltyCI,"💎 IGL, Prime Focus aur Jubilant Pharmova me Tezi? | VLA Ambala & Experts Top Picks","Avoid buying-climax / failed-breakout stocks for 2-3 years",investing,"NSE stocks",weekly,"exclude from watchlist 2-3 years","n/a","n/a","buying climax definition not given","weekly OHLCV",partly,"none",medium
Packet_2026-12-14_05,7fehDcltyCI,"💎 IGL, Prime Focus aur Jubilant Pharmova me Tezi? | VLA Ambala & Experts Top Picks","Trail SL to cost after ~13-14% move",swing,"NSE stocks",daily,"n/a","move SL to entry","n/a","after big quick move","daily OHLC",yes,"none",high
Packet_2026-12-14_05,8hCPnqEYiMQ,"PI Industries पर BofA की बड़ी रिपोर्ट! क्यों किया Stock को Downgrade?","Single-product concentration red flag",investing,"NSE stocks",quarterly,"avoid/reduce when one product >= 40% of revenue and guidance is cut","n/a","exit on guidance cut","read guidance fine print","segment revenue; guidance",partly,"large downside on such cuts",medium
Packet_2026-12-14_05,8m5LByi6pdI,"एक Indicator बताएगा Entry, SL और Target | Best Intraday Trading Indicator | Works In Every Market","EMA-21 cross + retest candle break",intraday,"Nifty, stocks","5-min (also 15-min)","candle closes across EMA 21; buy on break of retest (Ready) candle high / sell on break of low","other side of retest candle (1-2 candles)","60% at 1.5R; trail rest until close back across EMA 21; SL to entry after T1","signals on candle close only; trigger window not given","5-min OHLC",yes,"only 1 SL in November",high
Packet_2026-12-14_05,8m5LByi6pdI,"एक Indicator बताएगा Entry, SL और Target | Best Intraday Trading Indicator | Works In Every Market","Fixed-fraction position sizing",other,"F&O","n/a","qty = (1-2% of capital)/SL points; round to lots","n/a","n/a","do not exceed risk when rounding up (his example does)","lot sizes",yes,"50% win rate at 1.5R is profitable",high
Packet_2026-12-14_05,AgDZVDuxrec,"Perfect Entry & Exit with 5-20 EMA Strategy (Intraday Reversal Mastery)","5/20 EMA crossover pullback long",intraday,"Nifty/BankNifty/stocks",5-min,"after EMA5 > EMA20, 1-2 red candles; buy-stop above red candle high; must trigger within 3 candles","swing low",1:2,"no trade if 3+ pullback candles; prefer before 11:45","5-min OHLC",yes,"50-55% accuracy",high
Packet_2026-12-14_05,AgDZVDuxrec,"Perfect Entry & Exit with 5-20 EMA Strategy (Intraday Reversal Mastery)","5/20 EMA crossover pullback short",intraday,"Nifty/BankNifty/stocks",5-min,"after EMA5 < EMA20, 1-2 green candles; sell-stop below green candle low within 3 candles","swing high",1:2,"no trade if 3+ pullback candles; prefer morning","5-min OHLC",yes,"50-55% accuracy",high
Packet_2026-12-14_05,AgDZVDuxrec,"Perfect Entry & Exit with 5-20 EMA Strategy (Intraday Reversal Mastery)","FII/DII data direction filter",intraday,Nifty,daily,"take only trades in direction of FII/DII positioning","n/a","n/a","decoding method not given","FII/DII F&O data",partly,"accuracy up to 70-75%",low
Packet_2026-12-14_05,CnjKpScpVTs,"Global Market में हाहाकार, भारतीय बाजार बना चट्टान! AI Funding Crisis का कितना होगा असर?","Rising yields do not stop Indian bull runs",macro,Nifty,yearly,"do not exit equities only because 10-yr G-sec rises","n/a","n/a","none","10-yr G-sec; Nifty history",yes,"2004-08 rally while yields rose 5% to 8%",medium
Packet_2026-12-14_05,CnjKpScpVTs,"Global Market में हाहाकार, भारतीय बाजार बना चट्टान! AI Funding Crisis का कितना होगा असर?","Nasdaq 4-year drawdown cycle",macro,Nasdaq,yearly,"expect 30-35% falls roughly every 4 years","n/a","n/a","trailing PE ~29-30","Nasdaq history",yes,"historical pattern",medium
Packet_2026-12-14_05,DHWnMPS5F_g,"💎 Swiggy, Hikal aur Apollo Tyres me Tezi? | VLA Ambala & Experts Top Picks","Reduced exposure in weak market",other,NSE,"n/a","use ~80% of normal size when market dip expected","n/a","n/a","market weak","n/a",partly,"none",medium
Packet_2026-12-14_05,DHWnMPS5F_g,"💎 Swiggy, Hikal aur Apollo Tyres me Tezi? | VLA Ambala & Experts Top Picks","Skip bounce into 10-week MA after 33% fall",swing,"NSE stocks",weekly,"wait for close above 10-week MA","n/a","n/a","none","weekly OHLC",partly,"none",low
Packet_2026-12-14_05,EfeUWf8W9No,"ETF Trading Strategy | 2X Returns than Nifty","Weekly Supertrend ETF trend-following",positional,"NSE ETFs (sector, Next 50, midcap)",weekly,"buy when weekly Supertrend flips bullish","weekly close below Supertrend","weekly close below Supertrend","ignore intra-week breaks; parameters not given","weekly OHLC of ETFs/indices",yes,"~2x Nifty returns",high
Packet_2026-12-14_05,FOar0njGedk,"Your Profit Is Shrinking. Does Your Rule Say Exit?","Exit on 15-min swing-low break or RSI < 40",options,"Nifty options","15-min/hourly","n/a","n/a","exit on break of prior 15-min low OR RSI < 40 on 15-min/hourly","RSI period not given","15-min OHLC",yes,"protects open profit",medium
Packet_2026-12-14_05,JPs47znwZh8,"Change in oi Strategy | change open interest देख कर ट्रेडिंग करना सीखो | 5 entry strategy","9:30 OI support/resistance filter",options,"Nifty options","intraday (9:30 snapshot)","go long only if put strike with max volume + max change OI is strong support near ATM and call-side resistance is weak/unwinding","not given (below support strike inferred)","not given (next resistance strike inferred)","strong resistance = no trade","intraday option-chain snapshots",partly,"predicts breakout direction",medium
Packet_2026-12-14_05,QFNEiAx42bY,"Traders Hotline | Portfolio Tips: बाजार में कहां लगाएं पैसा? देखिए Experts की राय! | Share Market","200-week MA as resistance after big run",positional,"NSE stocks",weekly,"avoid fresh buys at 200-week MA after ~2x run; buy dip lower","n/a","n/a","none","weekly OHLC",yes,"~20% dip likely",low
Packet_2026-12-14_05,QFNEiAx42bY,"Traders Hotline | Portfolio Tips: बाजार में कहां लगाएं पैसा? देखिए Experts की राय! | Share Market","Weekly breakout with tight SL",positional,"NSE stocks",weekly,"buy weekly breakout (e.g. 8,000)","just below breakout (7,800, ~2.5%)","~+25% target (10,000)","none","weekly OHLC",partly,"none",medium
Packet_2026-12-14_05,T0_TMW61ewg,"🔴Top 20 Stocks Picks LIVE | Stock Market | Top 20 Stocks | Business News | Anuj Singhal | CNBC Awaaz","High-beta realty in rebounds",swing,"NSE realty",daily,"buy realty when market turns up after decline","n/a","n/a","sector beta > 1","sector and index returns",yes,"outperforms in recoveries",medium
Packet_2026-12-14_05,T0_TMW61ewg,"🔴Top 20 Stocks Picks LIVE | Stock Market | Top 20 Stocks | Business News | Anuj Singhal | CNBC Awaaz","Results margin filter",swing,"NSE stocks",quarterly,"positive if margin expands >= 200 bps; avoid if contracts >= 800 bps","n/a","n/a","none","quarterly results",yes,"none",medium
Packet_2026-12-14_05,T0_TMW61ewg,"🔴Top 20 Stocks Picks LIVE | Stock Market | Top 20 Stocks | Business News | Anuj Singhal | CNBC Awaaz","Continuous large-holder selling = negative",swing,"NSE stocks",quarterly,"avoid while a large holder keeps cutting stake","n/a","n/a","none","shareholding data",yes,"none",medium
Packet_2026-12-14_05,TImbb3ELs-c,"PRO Trader Shares BackTesting Secrets to Beat ANY Market!","9:20 gap-up red-candle short",intraday,"BankNifty futures/options",5-min,"gap-up + first 5-min candle red; sell on break of its low; if candle >= ~100 pts enter at its 50% level","candle high (or 50% distance for big candle)","T1 1R; T2 2R; SL to cost after T1","enough room to fall (45 points was not enough)","5-min OHLC",yes,"decently profitable (small sample)",high
Packet_2026-12-14_05,TImbb3ELs-c,"PRO Trader Shares BackTesting Secrets to Beat ANY Market!","Inside-candle breakout",intraday,BankNifty,5-min,"trade break of inside candle high/low after a big candle","other side of inside candle (inferred)","not given","skip if target too close","5-min OHLC",yes,"none",medium
Packet_2026-12-14_05,TImbb3ELs-c,"PRO Trader Shares BackTesting Secrets to Beat ANY Market!","Skip middle session",intraday,"NSE indices",intraday,"trade only opening session and 14:30-15:30","n/a","n/a","middle session end time not given","intraday data",yes,"momentum only at open and close",medium
Packet_2026-12-14_05,cnbctv18-20042870,"Gold rises 2.2%, silver jumps 5.4% on MCX: What's driving the rally","Staggered silver accumulation, no chasing",positional,"MCX Silver / silver ETFs",daily,"avoid buying on sharp rally days (threshold not given); buy in tranches on dips","not given","not given","high volatility","daily prices",partly,"none",low
Packet_2026-12-14_05,cnbctv18-20042870,"Gold rises 2.2%, silver jumps 5.4% on MCX: What's driving the rally","Tariff lag for jewellery exporters",investing,"NSE jewellery exporters","45-60 days","reduce exposure when 25% US tariff is imposed","n/a","n/a","export share to US","tariff news; export data",partly,"impact visible in 45-60 days",medium
Packet_2026-12-14_05,et-136554362,"Stocks to buy in 2027: Nomura bullish on these 10 sectors, lists top picks","Avoid rate-sensitive / regulated / crowded sectors when cost of capital rises",investing,NSE,"1 year","underweight such sectors while rates rise","n/a","n/a","rising rates","sector returns; rates",partly,"none",medium
Packet_2026-12-14_05,et-136554362,"Stocks to buy in 2027: Nomura bullish on these 10 sectors, lists top picks","Nomura 2027 top-pick basket",investing,NSE,"to end-2027","equal-weight basket of named top picks","number not given","end-2027","none",prices,yes,"outperform Nifty; Nifty 28,000 by end-2027",medium
Packet_2026-12-14_05,mint-11795941232517,"Gold, silver rates crash: Silver prices dip more than gold | What should investors do amid rebound from 15-month low?","Capitulation volume >= 2x 30-session average",swing,"MCX Silver/Gold; test NSE stocks",daily,"after large decline, down day with volume >= 2x 30-session average marks possible bottom; buy next up-close (inferred)","below capitulation-day low (inferred)","not given","prior fall depth (64% here)","daily OHLCV",yes,"capitulation then rebound",medium
Packet_2026-12-14_05,mint-11795941232517,"Gold, silver rates crash: Silver prices dip more than gold | What should investors do amid rebound from 15-month low?","MCX Gold resistance zones",swing,"MCX Gold",daily,"n/a","n/a","book/avoid longs at 1,26,300-1,27,000 and 1,30,000-1,30,700","none","daily prices",yes,"resistance",medium
Packet_2026-12-14_05,mint-11795941232517,"Gold, silver rates crash: Silver prices dip more than gold | What should investors do amid rebound from 15-month low?","MCX Silver support zone",swing,"MCX Silver",daily,"watch 1,47,000-1,49,000; buy only after sustained recovery (days not given)","below 1,47,000 (inferred)","n/a","none","daily prices",partly,"support",low
Packet_2026-12-14_05,mint-11796117468509,"Stock to buy: Already up 30% in 6 months, why Axis Securities sees more rally in this pharma share | Target, rationale","Backward-integration capex margin play",investing,"NSE pharma/chem","6-9 months","buy companies whose capex makes 80-90% of key input captive (margin +~100 bps)","number not given","target 536 (Aarti Drugs)","PAT CAGR > sales CAGR","capex details; estimates",partly,"margin gain ~100 bps",medium
```

ALL VIDEOS DONE: 20
