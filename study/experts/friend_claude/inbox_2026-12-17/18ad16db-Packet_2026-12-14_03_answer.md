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
