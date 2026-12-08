# Packet_2026-12-04_05 - Answer

Note: Hindi auto-captions; numbers marked '(transcript may be wrong)' where unclear. 'number not given' = not in transcript.


### Video 1: Mahesh Kaushik's ETF Shop 6 Years Backtesting | Worth doing in 2025? | Investor Uday Academy | MsaYNIA6E0Q
Useful: YES

**A. Key points**

1. Backtest of the 'ETF Shop' (updated version, top 10 ETFs) over 2019 to May 2025.
2. Sizing: daily buy = 2.5% of capital (Rs 2,500/day per Rs 1 lakh; Rs 25,000/day per Rs 10 lakh), i.e. capital split into 40 parts.
3. Exit: sell any ETF lot once it is +6% above its buy price. No stop-loss mentioned.
4. ETF selection criterion for each day's buy: number not given in transcript.
5. Two return measures: on deployed capital vs net on total account capital. Speaker insists net-on-total is the honest one (example: Rs 20k profit on Rs 2 lakh deployed of Rs 6 lakh account = ~3%, not 10%).
6. Returns (deployed / net on total): 2019 36% / 17%; 2020 24% / 16%; 2021 42% / 20%; 2022 19% / 15%; 2023 19% / 10%; 2024 18% / 12%; 2025 to May 4.8% / 4%. Max capital used in 2019 ~Rs 5.8 lakh of Rs 6 lakh.
7. Comparison table (ETF Shop / Nifty / Parag Parikh Flexi Cap): 2019 22/12/14; 2020 16/14/33; 2021 21/24/46; 2022 15/4/-6; 2023 10/20/37; 2024 12/8/24; 2025 YTD 4/5/7 (grouping reconstructed from run-on transcript).
8. Claimed averages: ETF Shop 14.6%/yr (beats Nifty); Parag Parikh MF 22%/yr (beats ETF Shop).
9. Regime switch rule: when Nifty PE reaches ~24, shift from holdings/MF into ETF Shop; as PE falls back to ~20, shift back to holdings.
10. Claim: ETF Shop outperforms in years like 2022 (flat/weak market).

**B. Rules**

| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1.1 | ETF Shop core: buy 1/40 of capital every trading day in one ETF from a top-10 list; sell each lot at +6% | positional | NSE ETFs | Daily | Every trading day buy 2.5% of capital (Rs 2,500 per Rs 1 lakh); which of the 10 ETFs to buy: number not given | None stated | Sell that lot when price >= buy price x 1.06 | Top-10 ETF universe ('updated version'), list not given; no new buys when cash exhausted (implied) | Daily closes of NSE ETFs 2019-2025, ETF list, brokerage/tax | partly | Net return on total capital 2019 17% (table says 22%), 2020 16%, 2021 20%, 2022 15%, 2023 10%, 2024 12%, 2025 to May 4%; avg 14.6%/yr | medium |
| 1.2 | Report strategy returns on total account capital, not on deployed capital | other | Any | Annual | n/a | n/a | n/a | Use max capital ever needed as denominator | Account equity curve | yes | Deployed-capital returns overstate (e.g. 36% vs 17% in 2019) | high |
| 1.3 | Valuation switch: Nifty PE >= 24 -> move from buy-and-hold/MF to ETF Shop; Nifty PE back to ~20 -> move back to buy-and-hold | macro | Nifty 50 / Indian MFs / ETFs | Daily PE, multi-month holds | Nifty 50 PE touches 24 | n/a | Nifty 50 PE falls to ~20 | Switch gradually as PE falls (pace not given) | NSE Nifty 50 daily PE history (NSE moved PE to consolidated earnings in 2021, series break), MF NAVs | yes | Claim: switching this way would outperform in 2022 | medium |

**C. Forecasts to track**

- None given.

**D. Comment**

Useful as an honest backtest: net-on-total-capital returns (~10-20%) are far below the deployed-capital numbers usually advertised, and a plain flexi-cap MF beat it on average (22% vs 14.6%). Weaknesses: ETF selection rule not stated, no tax/brokerage, 2019 shown as both 17% and 22%; recomputed average of the table is ~14.3% (transcript may be wrong). PE switch thresholds 24/20 are one-period fits and the NSE PE series changed basis in 2021.


### Video 2: Best banknifty strategy NR7 big move by @GhanshyamTech sir | Trading with Chaudhary | OT-IzN-6rj0
Useful: YES

**A. Key points**

1. NR7 (narrow range 7) forming at a top after a strong up-move: claim 80% (8 of 10) it breaks down; ignore the 20% upside case.
2. Entry: short only when NR7 low breaks; do not trade upside break.
3. Targets: T1 = 1x range; T2 = 2x range (example range 1,400-1,500 pts -> target 2,800-3,000 pts BankNifty).
4. Positional stop: high of the last day before the breakdown day; typically 200, 300 or 400 pts.
5. Intraday stop: previous day close + 100 pts (example close 40,000 -> SL 40,100). If price does not touch today's open in the first 15 min, SL moves to today's open (sentence truncated).
6. Buy-side and sell-side conditions are said to differ (buy-side conditions not given).
7. Judge a setup only after 100 trades.

**B. Rules**

| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2.1 | NR7 at top: short BankNifty on break below NR7 low after a strong up-move | swing | BankNifty futures/options | Daily | Sell when price breaks below low of NR7 day (NR7 = smallest daily high-low of last 7 days; standard definition, not stated in video) | Positional: high of the last day before breakdown day (200-400 pts) | T1 = 1x range from breakdown; T2 = 2x range (range 1,400-1,500 -> 2,800-3,000 pts) | Strong prior trend into the NR7; trade only downside break | BankNifty daily OHLC | yes | 80% (8/10) of NR7 at top break downward | medium |
| 2.2 | NR7 breakdown intraday stop: SL = previous day close + 100 pts; if open not touched in first 15 min, SL = today's open | intraday | BankNifty | Intraday | Same as NR7 breakdown short | Prev close + 100 pts, or today's open if open not retested in first 15 min | Not given | Intraday version of the NR7 trade | BankNifty 1/5-min data | yes | None | medium |
| 2.3 | Evaluate any setup only after at least 100 trades | other | Any | n/a | n/a | n/a | n/a | Sample-size rule | Own trade log | yes | Setup fails 1-2 times in a row by nature | high |

**C. Forecasts to track**

- None given.

**D. Comment**

Clear, mechanical and easy to backtest on daily BankNifty. Logic gap: 'trend up' then '80% down' is really an exhaustion claim, but 'top' is not defined. 'Range' is ambiguous: 1,500 pts sounds like a multi-day box, not one NR7 candle, so target size must be tested both ways.


### Video 3: How to Use AI for Backtesting in TradingView and Claude | Trading with Groww | ObayG7OcW2Q
Useful: YES

**A. Key points**

1. Opening Range Breakout (ORB) on Nifty: opening range = first candle (5, 10 or 15 min; variable).
2. Buy when first-candle high breaks; sell when low breaks. Stop = opposite side of the first candle.
3. Target = 2x opening range. If neither SL nor target hit, exit at 3:15 PM (also mentions 3:30).
4. Only one trade per day. Entries allowed until 3:15 PM (heard as 'sava 5', transcript may be wrong).
5. Position size = fixed Rupee risk / range (Rs 10,000 / 20 pts = 500 qty; Rs 10,000 / 50 pts = 200 qty). Pine script used Rs 1,000 risk per trade.
6. Example first-candle range 114 pts (5-min).
7. Data: Nifty 5-min OHLC, 1 Jan 2025 to 15 Jul 2026 (~1.5 years). 379 trades on 5-min.
8. Results quoted: Reliance 5-min positive; Reliance 1-min Rs 53,000 profit. Nifty net result: number not given.

**B. Rules**

| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 3.1 | Nifty ORB: break of first-candle high = long, low = short; SL opposite side; target 2x range; exit 3:15 PM; 1 trade/day | intraday | Nifty (also Reliance) | 5-min (test 1/10/15-min) | Buy on break of first candle high / sell on break of low (touch vs close: not specified) | Opposite side of first candle | Target = entry +/- 2x opening range; else time exit 3:15 PM | Max 1 trade/day; no entries after 3:15 PM | Nifty and Reliance 1/5/10/15-min OHLC from 2025-01-01 | yes | 379 trades on 5-min over ~1.5 yr; Reliance 1-min Rs 53,000 profit; Nifty net number not given | high |
| 3.2 | Size by fixed Rupee risk: qty = risk Rs / opening range points | other | Any intraday | Per trade | n/a | n/a | n/a | Risk Rs 1,000 (script) or Rs 10,000 (example) per trade | Opening range per day | yes | None | high |

**C. Forecasts to track**

- None given.

**D. Comment**

Most complete, fully coded rule set in the packet. Gaps: no brokerage/slippage, entry trigger (touch vs candle close) unspecified, and results are shown for Reliance while the Nifty bottom line is not given. 379 trades in ~380 sessions means almost every day trades, so cost drag matters.


### Video 4: Rare Earth Stocks: The Value Chain Behind the Hype | Investing with FYERS | Ofex597onUI
Useful: PARTLY

**A. Key points**

1. India imports ~93% of its rare earth magnet needs from China.
2. China controls ~60% of global rare earth production and ~90% of refining.
3. A company (name not in transcript) appointed lead consortium partner by Kerala Minerals and Metals for a rare earth pilot plant; also holds exploration licences in Sri Lanka.
4. GMDC and NMDC signed an MoU in March 2026 on exploration, mining, beneficiation and downstream processing of Gujarat's Ambadungar rare earth deposit.
5. A large diversified miner (name not given): rare earth is only a small optionality slice. L&T / Coal India have capital and engineering but no proven magnet-making expertise.
6. Permanent magnets used in EV motors, wind turbines, electronics, defence.
7. Scheme bidding: 20 technical bids for 5 slots (scheme name not given).
8. Recycler (name not given): lead, aluminium, plastic recycling; ~11 facilities, ~3 lakh tonnes annual capacity.
9. Key triggers: scheme awards and China's export policy.

**B. Rules**

| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4.1 | Rare earth theme: prefer firms with proven refining/magnet capability; treat diversified giants (L&T, Coal India, big miners) as small optionality | investing | Indian equities | Multi-year | Number not given | Not given | Not given | Discount companies where rare earth is a small revenue slice | Segment revenue, capacity, award lists | partly | India ~93% magnet import dependence on China | medium |
| 4.2 | Event trigger: watch stocks of bidders when the magnet scheme announces winners (5 slots from 20 bids) and on China export-control news | investing | Indian equities | Event window (days-weeks) | On award / policy announcement date (exact rule not given) | Not given | Not given | Only shortlisted/awarded bidders | Award dates, bidder list, daily prices | partly | None | low |

**C. Forecasts to track**

- Award of 5 rare-earth magnet scheme slots from 20 technical bids (date not given).
- GMDC-NMDC Ambadungar progress after March 2026 MoU (no date given).

**D. Comment**

Good map of the value chain and a useful warning that most 'rare earth stocks' are optionality, not pure plays. No trading rules or valuation numbers; company names were mostly lost in the transcript.


### Video 5: Inside the AI Cooling Bottleneck: 2 Indian Stocks hidden in the Value Chain | Yadnya Investment Academy | OzZdVI-eQFU
Useful: PARTLY

**A. Key points**

1. Data centres used air cooling for ~60 years; next-gen AI racks release 200+ kW heat, pushing liquid/immersion cooling.
2. Navin Fluorine manufactures a cooling fluid 'Opteon 2P50' for a global data-centre thermal-management leader (partner name garbled).
3. Navin capex for the project: Rs 120 crore, Navin funding 65%.
4. A segment (heard as 'SFS kids', transcript may be wrong) was only 5% of total revenue in FY26; company target 20-22% in FY27.
5. Second stock: one of India's biggest fluorochemical companies and a major Navin competitor (name not given).
6. Rationale: fluorine-carbon bonds are extremely strong, suiting dielectric coolants.

**B. Rules**

| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 5.1 | AI cooling theme: own fluorochemical makers supplying data-centre coolants (Navin Fluorine; one large peer) | investing | Indian equities | Multi-year | Number not given | Not given | Not given | Track segment share rising from 5% (FY26) toward 20-22% (FY27 target); Rs 120 cr capex, 65% Navin-funded | Segment revenue disclosures, capex progress | partly | Segment share target 20-22% of revenue in FY27 | medium |

**C. Forecasts to track**

- Navin Fluorine segment share 5% (FY26) -> 20-22% of revenue in FY27 (company target).

**D. Comment**

Specific, checkable catalyst (segment mix target). Weakness: a Rs 120 cr project is small versus Navin's size, so the stock impact may be modest; the second company is a guessing game.


### Video 6: Bank Nifty Rocket move Strategy - Ghanshyam tech | Ghanshyam Tech Analysis | P-SF1SevmQ4
Useful: YES

**A. Key points**

1. Big option writers (FII/DII) sit at 500 and 1,000 round strikes, not 100-pt strikes. Claim: writing at 1,000 levels is at least 3-4x that at 500 levels (Rs 10 lakh vs Rs 40-50 lakh example).
2. Chart: 5-min BankNifty.
3. Setup: price consolidates 20-25 min in the 100-pt zone just below a 500/1,000 level (e.g. 39,400-39,500).
4. Entry: buy (CE) as soon as price breaks the consolidation top (e.g. 39,480); do not wait for 500/510/520 confirmation.
5. Expected move: at least 150 pts; momentum usually runs 200-250 pts before stopping.
6. Must be a fresh / first-time cross of that level; skip if price has been closing either side of it for the last 2-3 days.
7. Also valid: price ran to 550 and fell back to consolidate in 400-500; or opened, fell and returned into 400-500.
8. Best days: Wednesday, Thursday, Friday (old Thursday weekly expiry). On expiry day it can be applied multiple times; other days need fresh momentum.
9. Stop: low of the consolidation range (sell-side sentence truncated).
10. Claims: of 10 setups at least 5 times premium doubles/triples; in 7 days, 3-4 days capital doubles. He tests a setup 150-200 days / 200 trades before using it.

**B. Rules**

| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 6.1 | Round-figure squeeze: buy BankNifty CE when price, after 20-25 min consolidation in the 100 pts below a 500/1000 level, breaks the consolidation high | options | BankNifty options | 5-min | Buy CE on break of consolidation high (e.g. 39,480 under 39,500); strike/expiry not given | Low of consolidation range | Hold for >=150 pts; typical 200-250 pts; exact exit not given | Fresh first cross of that level in 2-3 days; best Wed/Thu/Fri; on non-expiry days need fresh momentum | BankNifty 5-min spot, option premiums, strike-wise OI at 500/1000 strikes | partly | >=5 of 10 setups double/triple premium; 3-4 of 7 days capital doubles | medium |
| 6.2 | Mirror short: consolidation just above a 500/1000 level then break of its low -> buy PE | options | BankNifty options | 5-min | Buy PE on break of consolidation low (details truncated) | Range high (transcript says range low, truncated) | Not given | Same freshness condition | Same as above | partly | Sell side '8 of 10 times' (meaning truncated) | low |

**C. Forecasts to track**

- None given.

**D. Comment**

Concrete price-only version is testable (20-25 min box under round number, break, 150 pt follow-through). The OI/'writer panic' story is untested and the Wed-Fri edge is tied to the old Thursday BankNifty weekly expiry, which NSE discontinued in Nov 2024, so retest on the current monthly expiry calendar. Return claims are anecdotal.


### Video 7: Missed big move || nifty option buying || price action trading || Live Scalping | The Trade Square | TGo_6WH2nJA
Useful: PARTLY

**A. Key points**

1. Live trade: Nifty option buy, 500 qty, entry 9:40, exit 9:55 (held 15 min, three 5-min candles).
2. Entry after a strong green candle closing at its high; waited for confirmation and entered on break of previous candle high (planned 3rd candle, entered 4th).
3. Stop: low of previous candle (~25 pts). Expect at least 1:1.
4. Trail: exit when a candle breaks the previous candle's low; never book at the high, decide on candle close.
5. Never enter on a red (pullback) candle.
6. Premium example 80 -> 170. Captured ~40 pts Nifty; claim 40 pts Nifty ~ 100 pts BankNifty.
7. Context: daily chart rejection near an EMA (period not given) and previous day high; 24,750 = prior-day support level.
8. Observation: strong moves in the morning session for the last 3 days.

**B. Rules**

| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 7.1 | 5-min momentum scalp: after a strong green candle closing near its high, buy option on break of previous candle high; SL previous candle low; trail by previous-candle low | intraday | Nifty options | 5-min | Buy CE/PE (direction by spot) on break of prior candle high; strike not given | Low of previous candle (~25 pts) | Min 1:1; then exit on close/break below previous candle low | No entry on red pullback candle; morning session preferred | Nifty 5-min spot + option premiums | yes | ~40 pts Nifty in 15 min; 40 Nifty pts ~ 100 BankNifty pts | medium |
| 7.2 | Daily context filter: rejection near daily EMA and previous day high -> bias toward that candle's low | swing | Nifty | Daily | Not given | Not given | Previous daily candle low | EMA period not given; level 24,750 | Nifty daily OHLC | partly | None | low |

**C. Forecasts to track**

- None given.

**D. Comment**

A single live trade, so no statistics. The trailing rule (exit on break of previous 5-min low) is mechanical and worth a quick test. 'Strong candle' has no size threshold.


### Video 8: How to Trade In Multi-bagger Stocks | Simple Strategy | Ft Davinder Khurana | Vijay Thakkar | UrZznZdAOsc
Useful: PARTLY

**A. Key points**

1. Read institutional 'footprints': price, volume and 'urgency' of buying (urgency not defined in transcript). Method: base + reversal breakouts.
2. Institutions buy for 3x-10x, not 20-40%; when funds compete for a stock it becomes a super-performer.
3. Think in risk, not reward: fix max Rs loss per trade (example Rs 5,000; also '0.5 or 1%', transcript unclear).
4. Keep total open risk <= 5-6% of portfolio. Claim: normal 2% gap-down -> portfolio down ~5-6%; 10% gap-down -> up to 15% (transcript may be wrong; arithmetic unclear).
5. Start at 5% risk on capital (meaning unclear, transcript may be wrong).
6. Win rate claim over his ~5.5-year career: 65-68% in bull markets, 35-40% in bear markets.
7. Know four exits: initial stop, trailing stop, sell into strength, sell into weakness.
8. Have a plan for: 5 stop-losses hit in one day (high-volatility regime), normal uptrend, bear and bull markets.
9. Earlier did fundamental work: 100 concalls per quarter.

**B. Rules**

| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 8.1 | Open-risk cap: total open risk across positions <= 5-6% of portfolio; fixed Rs risk per trade | swing | Indian stocks | Daily | n/a | Per-trade fixed Rs stop (e.g. Rs 5,000) | n/a | Sum of (entry - stop) x qty across open positions <= 5-6% of capital | Position log | yes | 2% gap-down -> ~5-6% portfolio hit; 10% gap -> ~15% (unclear) | medium |
| 8.2 | Regime alarm: if 5 stop-losses hit in one day, treat as high-volatility period (action not given) | swing | Indian stocks | Daily | n/a | n/a | n/a | Count of stops hit per day | Trade log | partly | None | low |
| 8.3 | Win-rate regime check: expect 65-68% wins in bull, 35-40% in bear; size/aggression accordingly | other | Indian stocks | Multi-year | n/a | n/a | n/a | Bull/bear definition not given | Trade log + index regime | yes | 65-68% bull, 35-40% bear win rate | medium |
| 8.4 | Buy base reversals showing institutional 'urgency' in price-volume | swing | Indian stocks | Daily/weekly | Not defined | Not given | Trailing (rule not given) | Urgency definition not given | Daily OHLCV, delivery % | no | Super-performers 3x-10x | low |

**C. Forecasts to track**

- None given.

**D. Comment**

Value is in the risk framework (open-risk cap, regime-dependent win rates), not in the entry method, which stays undefined. The bull/bear win-rate split is a useful expectation benchmark if you log your own trades.


### Video 9: HOW TO IDENTIFY BIG MOVE | BREAKOUT TRADING STRATEGY | Equity2Commodity | W7ZKKA9RMls
Useful: YES

**A. Key points**

1. Setup 1: big green candle breaking out of a range-bound consolidation (example 3-4 days on daily). Do not chase; mark the big candle's low.
2. Buy when price comes back near the big candle's low (double test); stop below the consolidation range; target near the big candle's high.
3. Without prior consolidation the stop is too wide, so skip.
4. Example: entry ~4,632, target ~4,900 = ~5.8% (speaker says '10%+', transcript may be wrong); claims minimum 5% expected.
5. Mirror: big red candle -> sell near its high, stop above the range.
6. Mainly daily/swing; works intraday with lower accuracy.
7. Setup 2: big candle followed by multiple inside bars (start tracking after 4-5; example 7). Buy above mother-candle high, sell below its low. Safer: let breakout candle close, enter on next candle.
8. Claimed accuracy 65-70% (about 7 of 10 trades winners). Example Divi's Labs daily, level 3,556.

**B. Rules**

| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 9.1 | Big-candle retest: after 3-4 day consolidation and a big green breakout candle, buy when price returns near that candle's low | swing | Indian stocks/indices | Daily | Buy near low of big breakout candle (approx.) | Below consolidation range low | Near high of big candle | Prior consolidation required; 'big' size threshold not given | Daily OHLC | yes | Typical 5-10%; example 4,632 -> 4,900 | medium |
| 9.2 | Mirror: big red candle after consolidation -> sell near its high | swing | Indian stocks/F&O | Daily | Sell near high of big red candle | Above consolidation range high | Near low of big red candle | Prior consolidation required | Daily OHLC | yes | None | medium |
| 9.3 | Inside-bar cluster: big candle followed by >=4-5 inside bars; trade break of mother-candle high/low | swing | Indian stocks/indices | Daily (also intraday) | Long above mother high / short below mother low; safer: enter on candle after breakout candle closes | Not given (opposite side of mother candle is the logical choice) | Not given | Count inside bars >= 4-5 (example 7) | Daily OHLC | yes | 65-70% accuracy, ~7/10 winners | medium |

**C. Forecasts to track**

- None given.

**D. Comment**

Two mechanical, daily-chart patterns that are easy to scan for. Weak points: 'big candle' and 'near the low' are undefined, the example percentage is overstated, and inside-bar setup has no stop/target.


### Video 10: BIG MOVE & HIGH VOLATILITY | SL Hunting Setup Explained | BankNifty Trading | Hunting Trader 2.0 | YBoY8gfgecU
Useful: PARTLY

**A. Key points**

1. Weekly recap: near all-time high, volatility rises because there are no levels above; stops cluster and get hunted both ways.
2. Contrarian day-to-day bias: after a positive-sentiment day (buyers dominant) look for downside setups next day; after negative-to-neutral sentiment look for buying setups.
3. Pattern: support -> W pattern -> range breakout; example 120 pts move. Retest around 9:32 invited buyers before the down move (Monday, 9th).
4. Gap resistance then momentum; retest then continuation.
5. Moves cited: ~400 pts in big candles.
6. Sentiment measure (heard as 'S&P MS') not defined.

**B. Rules**

| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 10.1 | Contrarian next-day bias: after a buyer-dominated day trade downside setups; after negative/neutral day trade buying setups | intraday | BankNifty | Intraday | Not given | Not given | Not given | Sentiment measure not defined | BankNifty daily/5-min data, sentiment proxy | partly | None | low |
| 10.2 | W-pattern at support -> buy range breakout | intraday | BankNifty | 5-min | Break of W neckline/range high | Not given | Not given | None given | BankNifty 5-min | partly | Example 120 pts | low |

**C. Forecasts to track**

- None given.

**D. Comment**

Mostly narration; no defined entries or stops. The contrarian next-day sentiment idea is testable if you define sentiment (e.g. prior day close vs open/range).


### Video 11: The HNI Strategy to Find Multibagger Stocks in 2026 | ft. Gurmeet Chadha | Moneytalks by Groww | YqqzlI7olu4
Useful: PARTLY

**A. Key points**

1. Filter: Return on Capital >= 15% (from Bharat Shah). Of ~7,000 companies, ~4,500 mentioned (whether pass or fail unclear, transcript may be wrong; context implies most fail).
2. Check margins are rising and that cash flow backs book profit (Zee example: good book profit, growing bad debts).
3. Red flags: promoter lending company money, a slice of turnover going to donations, no shareholder returns in 20 years. Most Indian companies are non-investable.
4. Read the 'management speak' section of annual reports.
5. Expect 30-50% drawdowns in multibaggers. Claim: Nvidia fell 50% five times and Apple 50% ten times in 5 years (looks wrong, verify).
6. Holds fewer chemical stocks.
7. IndiGo: 65% market share, foreign routes, cost efficiency.
8. M&M: SUV share 27%, tractors 44%, LCV (<10 t) 50%. India sells ~40 lakh cars/yr vs China ~2 crore; India bikes 3-4x cars.
9. Manufacturing 14% of GDP vs govt target 25%. Economy ~$4.25T -> $10T in 5-7 years (2.5x). Market cap/GDP ~100-110%.
10. Defence: from 90% importer to talk of Rs 1 lakh crore exports this year; world 80% simulator training vs India 80% physical; surveillance cost ~Rs 2-3 crore/km; Myanmar border 1,400 km (actual ~1,643 km); US asking Europe for 5% of GDP on defence. Rare earth allocation Rs 7,700 crore.
11. Quick commerce: Blinkit 16-17 lakh orders/day, AOV ~Rs 200 -> ~Rs 600 (transcript may be wrong), market share 46%; ~60% share tends to winner-take-all.
12. Themes: manufacturing, defence tech, semiconductors, pharma outsourcing, health tech, quick commerce, financialisation (1 crore demat adds per quarter), Jio Financial as new-age.

**B. Rules**

| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 11.1 | Quality screen: ROCE >= 15% | investing | Indian equities | Annual | Pass screen | n/a | Drop if ROCE < 15% | Combine with rising margins and positive CFO | ROCE history (Screener etc.) | yes | Majority of ~7,000 listed firms fail (exact count unclear) | high |
| 11.2 | Earnings quality: require rising operating margins and operating cash flow backing reported profit | investing | Indian equities | Annual | Pass both checks | n/a | Exit if CFO diverges from PAT (threshold not given) | Threshold not given | Margins, CFO, PAT, receivables | yes | Zee example | medium |
| 11.3 | Governance exclusion: skip promoters who lend company money to related parties, donate a notable share of turnover, or have 20 years of no shareholder returns | investing | Indian equities | Annual | n/a | n/a | Exclude | Related-party loans, donations as % of turnover | Annual reports, RPT disclosures | partly | None | medium |
| 11.4 | Size positions assuming 30-50% drawdowns even in true multibaggers | other | Equities | Multi-year | n/a | n/a | Hold through drawdown | None | Price history | yes | Nvidia -50% x5, Apple -50% x10 in 5 yrs (verify) | medium |
| 11.5 | Dominance: favour firms with >=60% market share (winner-take-all) | investing | Indian equities | Multi-year | Market share >= ~60% | n/a | n/a | Sector-specific | Market share data | partly | IndiGo 65%, Blinkit 46% | medium |

**C. Forecasts to track**

- India economy ~$4.25T -> $10T in 5-7 years (from late 2025/2026).
- Manufacturing share of GDP 14% -> 25% (govt target, no date given).
- Defence exports ~Rs 1 lakh crore 'this year' (year not specified).
- Defence spending rising globally (US pushing Europe to 5% of GDP).

**D. Comment**

Screens are standard but numeric (ROCE 15%, CFO vs profit) and the governance red flags are practical. Several stats look off (Apple drawdowns, Myanmar border) so treat macro numbers as unverified. Theme list is broad rather than actionable.


### Video 12: "Best" Option Strategy naam ki koi cheez nahi hoti! | Ganesh Sharma | Z0PegKu7ceY
Useful: YES

**A. Key points**

1. Strategy choice is step 15 of a sequence; pick the strategy that fits current conditions, not a favourite.
2. Step 1 direction: higher high + higher low = bullish.
3. Step 2 volatility: cheap vs expensive premium via India VIX, IV rank, IV percentile, term structure. Buy options at low IV; never buy at high IV.
4. Step 3 expected move; Step 4 theta to the same horizon. Example (Rs 100 premium): expected move 250 pts vs theta 300 -> net -50, skip; theta 100 -> net +150.
5. Match horizons: expiry-level expected move vs theta to expiry; intraday move vs intraday theta. Example 5-7 days to expiry.
6. Step 5 risk per lot: e.g. Rs 500 or Rs 1,000, or % of capital (Rs 5,000 = 1% example).
7. If expected range is symmetric (+250/-250) do not buy a call.
8. Bullish menu: long call (large move, low IV, accept theta); bull call spread (moderate bullish, limited target, moderate IV, less theta); short put (bullish + high IV; low-IV short put can lose badly if IV rises).
9. Bearish menu: long put (low IV, large move > theta); bear put spread (moderate, limited target); short call (high IV).
10. Risks of long call: loss up to premium, IV crush.

**B. Rules**

| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 12.1 | Long call only if ALL: bullish HH-HL, low IV, expected move to horizon > theta decay to horizon, fixed risk per lot | options | Nifty/BankNifty options | Matched to expiry or intraday | Buy CE when all 4 conditions hold; strike not given | Fixed Rs risk per lot (e.g. Rs 500/1,000 or ~1% capital) | Not given | Low IV threshold not given (VIX / IV rank / IV percentile) | Option chain, IV history, theta, VIX | partly | Expected 250 vs theta 300 -> -50; vs theta 100 -> +150 | medium |
| 12.2 | Bull call spread when moderately bullish, limited target, IV moderate | options | Index options | To expiry | Buy CE + sell higher CE (strikes not given) | Max loss = net debit | Target = short strike | IV mid-range (threshold not given) | Option chain, IV rank | partly | None | medium |
| 12.3 | Short put when bullish and IV high; avoid in low IV | options | Index options | To expiry | Sell PE (strike not given) | Not given | Theta/vega decay | IV high (threshold not given) | Option chain, IV rank | partly | None | medium |
| 12.4 | Long put only if bearish, low IV and expected move > theta | options | Index options | Matched horizon | Buy PE when conditions hold | Fixed Rs risk per lot | Not given | Low IV; move > theta | Option chain, IV, theta | partly | None | medium |
| 12.5 | Bear put spread when moderately bearish, limited target, moderate IV | options | Index options | To expiry | Buy PE + sell lower PE | Net debit | Short strike | Moderate IV | Option chain | partly | None | medium |
| 12.6 | Short call when bearish and IV high | options | Index options | To expiry | Sell CE | Not given | Decay | IV high | Option chain, IV rank | partly | None | medium |
| 12.7 | No long call if expected range is symmetric (e.g. +/-250 pts) | options | Index options | Any | Skip | n/a | n/a | Range from expected move calc | Expected move (straddle price / IV) | yes | None | high |

**C. Forecasts to track**

- None given.

**D. Comment**

Best structured framework in the packet: the expected-move vs theta test is a concrete, quantifiable filter for option buying. Weakness: no IV thresholds (e.g. IV rank < 30) and no exit rules, so you must define those yourself before testing.


### Video 13: Best Option Selling Strategy | Low Risk High Reward | Stock Force | _xCBmGoH_9g
Useful: YES

**A. Key points**

1. Bullish view -> sell put instead of buying call; bearish -> sell call instead of buying put.
2. Plot both OTM CE and PE (~Rs 50 premiums) on 1-hour: both usually trend down due to decay; OTM premiums are pulled to zero.
3. Look for a premium that has spiked up (e.g. ~50% up-move, or 30-40% pullback after a fall) as a selling opportunity.
4. On 5-min: green candle, red pullback, small green, then break of that pullback low (M-pattern / lower high) = sell signal.
5. Example: entry 47-49, SL 54 (high of signal candle), ~6 pts risk with ~49 pts of premium below; expects 20 pts easily.
6. Targets 1:5, 1:6, up to 1:10 with trailing.
7. Example: OTM, Tuesday expiry, 2 days left. Nifty around 24,200; 24,400 CE / 24,300 PE charts.
8. Claim: option sellers win ~66%. Seller loses only if market moves sharply against them in little time.

**B. Rules**

| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 13.1 | Sell OTM (~Rs 50) premium after a spike: on 5-min, sell on break of the pullback low after green-red-green (M/lower high) | options | Nifty weekly options | 5-min (context 15-min/1-hr) | Sell CE or PE on break of pullback low (example 47-49) | High of signal candle (example 54, ~6 pts) | Target 1:5-1:6; trail to 1:10 | Premium spiked ~50% (or 30-40% bounce) beforehand; OTM; ~2 days to expiry | Option premium 5-min/15-min/1-hr OHLC, expiry calendar | yes | Option sellers win ~66%; 1:5 to 1:10 R:R | medium |
| 13.2 | Express directional view by selling the opposite option (bullish -> short PE, bearish -> short CE) | options | Index options | Intraday-weekly | On directional signal | Not given | Decay | None | Option chain | partly | Higher win rate than buying | medium |

**C. Forecasts to track**

- None given.

**D. Comment**

The premium-chart M-pattern entry with a tight candle-high stop is mechanical and testable on option OHLC. Weakness: a 6-pt stop on a Rs 50 OTM option is easily whipsawed; gap and tail risk of naked selling is not addressed; 66% win rate is a generic claim.


### Video 14: How to Identify MULTIBAGGER STOCKS in 2025 | Shankar Nath | Dhan | Investing with Dhan | bWlpCKr0CyI
Useful: YES

**A. Key points**

1. Growth: both revenue (top line) and profit (bottom line) must grow; capacity additions are catalysts.
2. Valuation: use PEG rather than PE alone (threshold not given).
3. Margin of safety: value at a lower PE (e.g. 30 while market pays 40) or lower growth (30% vs expected 40%). If the stock re-rates to your assumed PE, it is fairly valued.
4. Screener idea: OPM doubled vs last year -> check whether cyclical or structural, then read the transcript.
5. Check dilution: warrants and QIP.
6. Order book check: closing FY24 order book ~ FY25 sales if execution takes ~12 months. Example: order book 80 vs sales guidance 100 = mismatch.
7. Guidance credibility: a steel-linked company guided 2,500 for FY26 since 2022, now ~1,700 after steel prices fell.
8. Probabilities: 70% confidence = good, 80% = great, >80% impossible. If margins delivered as promised for 7-10 years, assume ~70% chance they repeat. Paper industry margins stable 12-15 quarters (example).
9. Goal: 10 stocks that 10x in 10 years = 25.9% CAGR. Holds 23-24 stocks. Reviews every 6 months (some every 3).
10. Prefer concall transcripts over annual reports; read chairman's letter (TCS AR ~360 pages).
11. Typical promoter stake 55-70%.
12. Context at recording: Nifty down ~16-17%, midcap ~21%, smallcap ~25-26% from highs (date not given).

**B. Rules**

| # | Rule | Type | Market | Timeframe | Entry | Stop | Exit | Conditions | Data needed | Testable | Claim | Clarity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 14.1 | Growth + valuation screen: revenue and profit both growing, stable/good margins, low PEG | investing | Indian equities | Annual/half-yearly | Pass screen (PEG threshold not given) | n/a | Review every 6 months | Revenue and PAT growth both positive | Financials, consensus growth | partly | None | medium |
| 14.2 | Margin of safety: value using a haircut PE (e.g. 30 vs market 40) or haircut growth (30% vs 40%) | investing | Indian equities | Multi-year | Buy if price < value at haircut assumptions | n/a | Fairly valued when PE reaches assumed PE | Haircut size ~25% in examples | EPS forecasts, PE history | yes | None | high |
| 14.3 | Screener trigger: OPM doubled vs last year -> investigate cyclical vs structural | investing | Indian equities | Annual/quarterly | Add to research list | n/a | n/a | Read concall to classify | OPM history (Screener) | yes | None | high |
| 14.4 | Order book vs sales sanity check: closing order book(FY n) should roughly cover sales guidance(FY n+1) when execution cycle ~12 months | investing | Indian capital goods/order-book cos | Annual | Pass if order book >= guided sales | n/a | Red flag if guidance > order book (e.g. 100 vs 80) | Execution cycle length | Order book, guidance, sales | yes | None | high |
| 14.5 | Guidance credibility: track multi-year guidance vs delivery; downgrade management that misses (e.g. 2,500 guided, ~1,700 delivered) | investing | Indian equities | Multi-year | n/a | n/a | Exit/avoid on repeated misses | None | Concall transcripts archive | partly | None | medium |
| 14.6 | Dilution check: penalise companies with outstanding warrants or recent QIPs | investing | Indian equities | Event | n/a | n/a | n/a | Warrant exercise price vs market price | Shareholding, filings | yes | None | medium |
| 14.7 | Portfolio target: 10x in 10 years (25.9% CAGR); review holdings every 6 months | investing | Indian equities | 10 years | n/a | n/a | Review cadence 6 months | ~20-24 stocks | Portfolio returns | yes | 10x/10yr = 25.9% CAGR (arithmetic correct) | high |

**C. Forecasts to track**

- None given.

**D. Comment**

Most practical fundamental checklist here: order book vs sales and OPM-doubling screens are quick and quantifiable. Probability figures (70/80%) are rules of thumb, not data. No explicit entry/exit pricing beyond the margin-of-safety idea.


---

## 1. Top 10 most promising rules

1. V3 Nifty ORB (2x target, 3:15 exit, 1 trade/day): fully specified and already coded; data easy to get.
2. V2 NR7 breakdown at top (T1 1x, T2 2x range): mechanical daily rule with a bold 80% claim that is cheap to verify.
3. V12 Long-call filter (expected move > theta, low IV): turns option buying into a pass/fail test that should cut losing trades.
4. V1 Nifty PE switch (>=24 into ETF Shop, ~20 back to holdings): simple macro regime rule, long PE history available.
5. V9 Inside-bar cluster (>=4-5 inside bars, break of mother candle): easy to scan across many stocks; 65-70% claim testable.
6. V9 Big-candle retest after consolidation: defined stop below range, target at candle high, good R:R if 'big' is defined.
7. V1 ETF Shop core (2.5%/day buy, +6% exit): low-risk mechanical baseline, but compare against a flexi-cap MF.
8. V6 Round-figure 20-25 min squeeze below 500/1000 levels: price part is testable intraday; follow-through >=150 pts is measurable.
9. V13 OTM premium M-pattern sell with candle-high stop: mechanical on option OHLC; check whipsaw rate of tiny stops.
10. V14 Order book vs sales guidance check: quick fundamental red-flag filter with a clear numeric test.

## 2. CSV

```csv
packet,video_id,title,rule,type,market,timeframe,entry,stop,exit,conditions,data_needed,testable,claim,clarity
Packet_2026-12-04_05,MsaYNIA6E0Q,Mahesh Kaushik's ETF Shop 6 Years Backtesting | Worth doing in 2025?,ETF Shop core: buy 1/40 of capital every trading day in one ETF from a top-10 list; sell each lot at +6%,positional,NSE ETFs,Daily,"Every trading day buy 2.5% of capital (Rs 2,500 per Rs 1 lakh); which of the 10 ETFs to buy: number not given",None stated,Sell that lot when price >= buy price x 1.06,"Top-10 ETF universe ('updated version'), list not given; no new buys when cash exhausted (implied)","Daily closes of NSE ETFs 2019-2025, ETF list, brokerage/tax",partly,"Net return on total capital 2019 17% (table says 22%), 2020 16%, 2021 20%, 2022 15%, 2023 10%, 2024 12%, 2025 to May 4%; avg 14.6%/yr",medium
Packet_2026-12-04_05,MsaYNIA6E0Q,Mahesh Kaushik's ETF Shop 6 Years Backtesting | Worth doing in 2025?,"Report strategy returns on total account capital, not on deployed capital",other,Any,Annual,n/a,n/a,n/a,Use max capital ever needed as denominator,Account equity curve,yes,Deployed-capital returns overstate (e.g. 36% vs 17% in 2019),high
Packet_2026-12-04_05,MsaYNIA6E0Q,Mahesh Kaushik's ETF Shop 6 Years Backtesting | Worth doing in 2025?,Valuation switch: Nifty PE >= 24 -> move from buy-and-hold/MF to ETF Shop; Nifty PE back to ~20 -> move back to buy-and-hold,macro,Nifty 50 / Indian MFs / ETFs,"Daily PE, multi-month holds",Nifty 50 PE touches 24,n/a,Nifty 50 PE falls to ~20,Switch gradually as PE falls (pace not given),"NSE Nifty 50 daily PE history (NSE moved PE to consolidated earnings in 2021, series break), MF NAVs",yes,Claim: switching this way would outperform in 2022,medium
Packet_2026-12-04_05,OT-IzN-6rj0,Best banknifty strategy NR7 big move by @GhanshyamTech sir,NR7 at top: short BankNifty on break below NR7 low after a strong up-move,swing,BankNifty futures/options,Daily,"Sell when price breaks below low of NR7 day (NR7 = smallest daily high-low of last 7 days; standard definition, not stated in video)",Positional: high of the last day before breakdown day (200-400 pts),"T1 = 1x range from breakdown; T2 = 2x range (range 1,400-1,500 -> 2,800-3,000 pts)",Strong prior trend into the NR7; trade only downside break,BankNifty daily OHLC,yes,80% (8/10) of NR7 at top break downward,medium
Packet_2026-12-04_05,OT-IzN-6rj0,Best banknifty strategy NR7 big move by @GhanshyamTech sir,"NR7 breakdown intraday stop: SL = previous day close + 100 pts; if open not touched in first 15 min, SL = today's open",intraday,BankNifty,Intraday,Same as NR7 breakdown short,"Prev close + 100 pts, or today's open if open not retested in first 15 min",Not given,Intraday version of the NR7 trade,BankNifty 1/5-min data,yes,None,medium
Packet_2026-12-04_05,OT-IzN-6rj0,Best banknifty strategy NR7 big move by @GhanshyamTech sir,Evaluate any setup only after at least 100 trades,other,Any,n/a,n/a,n/a,n/a,Sample-size rule,Own trade log,yes,Setup fails 1-2 times in a row by nature,high
Packet_2026-12-04_05,ObayG7OcW2Q,How to Use AI for Backtesting in TradingView and Claude,"Nifty ORB: break of first-candle high = long, low = short; SL opposite side; target 2x range; exit 3:15 PM; 1 trade/day",intraday,Nifty (also Reliance),5-min (test 1/10/15-min),Buy on break of first candle high / sell on break of low (touch vs close: not specified),Opposite side of first candle,Target = entry +/- 2x opening range; else time exit 3:15 PM,Max 1 trade/day; no entries after 3:15 PM,Nifty and Reliance 1/5/10/15-min OHLC from 2025-01-01,yes,"379 trades on 5-min over ~1.5 yr; Reliance 1-min Rs 53,000 profit; Nifty net number not given",high
Packet_2026-12-04_05,ObayG7OcW2Q,How to Use AI for Backtesting in TradingView and Claude,Size by fixed Rupee risk: qty = risk Rs / opening range points,other,Any intraday,Per trade,n/a,n/a,n/a,"Risk Rs 1,000 (script) or Rs 10,000 (example) per trade",Opening range per day,yes,None,high
Packet_2026-12-04_05,Ofex597onUI,Rare Earth Stocks: The Value Chain Behind the Hype,"Rare earth theme: prefer firms with proven refining/magnet capability; treat diversified giants (L&T, Coal India, big miners) as small optionality",investing,Indian equities,Multi-year,Number not given,Not given,Not given,Discount companies where rare earth is a small revenue slice,"Segment revenue, capacity, award lists",partly,India ~93% magnet import dependence on China,medium
Packet_2026-12-04_05,Ofex597onUI,Rare Earth Stocks: The Value Chain Behind the Hype,Event trigger: watch stocks of bidders when the magnet scheme announces winners (5 slots from 20 bids) and on China export-control news,investing,Indian equities,Event window (days-weeks),On award / policy announcement date (exact rule not given),Not given,Not given,Only shortlisted/awarded bidders,"Award dates, bidder list, daily prices",partly,None,low
Packet_2026-12-04_05,OzZdVI-eQFU,Inside the AI Cooling Bottleneck: 2 Indian Stocks hidden in the Value Chain,AI cooling theme: own fluorochemical makers supplying data-centre coolants (Navin Fluorine; one large peer),investing,Indian equities,Multi-year,Number not given,Not given,Not given,"Track segment share rising from 5% (FY26) toward 20-22% (FY27 target); Rs 120 cr capex, 65% Navin-funded","Segment revenue disclosures, capex progress",partly,Segment share target 20-22% of revenue in FY27,medium
Packet_2026-12-04_05,P-SF1SevmQ4,Bank Nifty Rocket move Strategy - Ghanshyam tech,"Round-figure squeeze: buy BankNifty CE when price, after 20-25 min consolidation in the 100 pts below a 500/1000 level, breaks the consolidation high",options,BankNifty options,5-min,"Buy CE on break of consolidation high (e.g. 39,480 under 39,500); strike/expiry not given",Low of consolidation range,Hold for >=150 pts; typical 200-250 pts; exact exit not given,Fresh first cross of that level in 2-3 days; best Wed/Thu/Fri; on non-expiry days need fresh momentum,"BankNifty 5-min spot, option premiums, strike-wise OI at 500/1000 strikes",partly,>=5 of 10 setups double/triple premium; 3-4 of 7 days capital doubles,medium
Packet_2026-12-04_05,P-SF1SevmQ4,Bank Nifty Rocket move Strategy - Ghanshyam tech,Mirror short: consolidation just above a 500/1000 level then break of its low -> buy PE,options,BankNifty options,5-min,Buy PE on break of consolidation low (details truncated),"Range high (transcript says range low, truncated)",Not given,Same freshness condition,Same as above,partly,Sell side '8 of 10 times' (meaning truncated),low
Packet_2026-12-04_05,TGo_6WH2nJA,Missed big move || nifty option buying || price action trading || Live Scalping,"5-min momentum scalp: after a strong green candle closing near its high, buy option on break of previous candle high; SL previous candle low; trail by previous-candle low",intraday,Nifty options,5-min,Buy CE/PE (direction by spot) on break of prior candle high; strike not given,Low of previous candle (~25 pts),Min 1:1; then exit on close/break below previous candle low,No entry on red pullback candle; morning session preferred,Nifty 5-min spot + option premiums,yes,~40 pts Nifty in 15 min; 40 Nifty pts ~ 100 BankNifty pts,medium
Packet_2026-12-04_05,TGo_6WH2nJA,Missed big move || nifty option buying || price action trading || Live Scalping,Daily context filter: rejection near daily EMA and previous day high -> bias toward that candle's low,swing,Nifty,Daily,Not given,Not given,Previous daily candle low,"EMA period not given; level 24,750",Nifty daily OHLC,partly,None,low
Packet_2026-12-04_05,UrZznZdAOsc,How to Trade In Multi-bagger Stocks | Simple Strategy | Ft Davinder Khurana,Open-risk cap: total open risk across positions <= 5-6% of portfolio; fixed Rs risk per trade,swing,Indian stocks,Daily,n/a,"Per-trade fixed Rs stop (e.g. Rs 5,000)",n/a,Sum of (entry - stop) x qty across open positions <= 5-6% of capital,Position log,yes,2% gap-down -> ~5-6% portfolio hit; 10% gap -> ~15% (unclear),medium
Packet_2026-12-04_05,UrZznZdAOsc,How to Trade In Multi-bagger Stocks | Simple Strategy | Ft Davinder Khurana,"Regime alarm: if 5 stop-losses hit in one day, treat as high-volatility period (action not given)",swing,Indian stocks,Daily,n/a,n/a,n/a,Count of stops hit per day,Trade log,partly,None,low
Packet_2026-12-04_05,UrZznZdAOsc,How to Trade In Multi-bagger Stocks | Simple Strategy | Ft Davinder Khurana,"Win-rate regime check: expect 65-68% wins in bull, 35-40% in bear; size/aggression accordingly",other,Indian stocks,Multi-year,n/a,n/a,n/a,Bull/bear definition not given,Trade log + index regime,yes,"65-68% bull, 35-40% bear win rate",medium
Packet_2026-12-04_05,UrZznZdAOsc,How to Trade In Multi-bagger Stocks | Simple Strategy | Ft Davinder Khurana,Buy base reversals showing institutional 'urgency' in price-volume,swing,Indian stocks,Daily/weekly,Not defined,Not given,Trailing (rule not given),Urgency definition not given,"Daily OHLCV, delivery %",no,Super-performers 3x-10x,low
Packet_2026-12-04_05,W7ZKKA9RMls,HOW TO IDENTIFY BIG MOVE | BREAKOUT TRADING STRATEGY,"Big-candle retest: after 3-4 day consolidation and a big green breakout candle, buy when price returns near that candle's low",swing,Indian stocks/indices,Daily,Buy near low of big breakout candle (approx.),Below consolidation range low,Near high of big candle,Prior consolidation required; 'big' size threshold not given,Daily OHLC,yes,"Typical 5-10%; example 4,632 -> 4,900",medium
Packet_2026-12-04_05,W7ZKKA9RMls,HOW TO IDENTIFY BIG MOVE | BREAKOUT TRADING STRATEGY,Mirror: big red candle after consolidation -> sell near its high,swing,Indian stocks/F&O,Daily,Sell near high of big red candle,Above consolidation range high,Near low of big red candle,Prior consolidation required,Daily OHLC,yes,None,medium
Packet_2026-12-04_05,W7ZKKA9RMls,HOW TO IDENTIFY BIG MOVE | BREAKOUT TRADING STRATEGY,Inside-bar cluster: big candle followed by >=4-5 inside bars; trade break of mother-candle high/low,swing,Indian stocks/indices,Daily (also intraday),Long above mother high / short below mother low; safer: enter on candle after breakout candle closes,Not given (opposite side of mother candle is the logical choice),Not given,Count inside bars >= 4-5 (example 7),Daily OHLC,yes,"65-70% accuracy, ~7/10 winners",medium
Packet_2026-12-04_05,YBoY8gfgecU,BIG MOVE & HIGH VOLATILITY | SL Hunting Setup Explained | BankNifty Trading,Contrarian next-day bias: after a buyer-dominated day trade downside setups; after negative/neutral day trade buying setups,intraday,BankNifty,Intraday,Not given,Not given,Not given,Sentiment measure not defined,"BankNifty daily/5-min data, sentiment proxy",partly,None,low
Packet_2026-12-04_05,YBoY8gfgecU,BIG MOVE & HIGH VOLATILITY | SL Hunting Setup Explained | BankNifty Trading,W-pattern at support -> buy range breakout,intraday,BankNifty,5-min,Break of W neckline/range high,Not given,Not given,None given,BankNifty 5-min,partly,Example 120 pts,low
Packet_2026-12-04_05,YqqzlI7olu4,The HNI Strategy to Find Multibagger Stocks in 2026 | ft. Gurmeet Chadha,Quality screen: ROCE >= 15%,investing,Indian equities,Annual,Pass screen,n/a,Drop if ROCE < 15%,Combine with rising margins and positive CFO,ROCE history (Screener etc.),yes,"Majority of ~7,000 listed firms fail (exact count unclear)",high
Packet_2026-12-04_05,YqqzlI7olu4,The HNI Strategy to Find Multibagger Stocks in 2026 | ft. Gurmeet Chadha,Earnings quality: require rising operating margins and operating cash flow backing reported profit,investing,Indian equities,Annual,Pass both checks,n/a,Exit if CFO diverges from PAT (threshold not given),Threshold not given,"Margins, CFO, PAT, receivables",yes,Zee example,medium
Packet_2026-12-04_05,YqqzlI7olu4,The HNI Strategy to Find Multibagger Stocks in 2026 | ft. Gurmeet Chadha,"Governance exclusion: skip promoters who lend company money to related parties, donate a notable share of turnover, or have 20 years of no shareholder returns",investing,Indian equities,Annual,n/a,n/a,Exclude,"Related-party loans, donations as % of turnover","Annual reports, RPT disclosures",partly,None,medium
Packet_2026-12-04_05,YqqzlI7olu4,The HNI Strategy to Find Multibagger Stocks in 2026 | ft. Gurmeet Chadha,Size positions assuming 30-50% drawdowns even in true multibaggers,other,Equities,Multi-year,n/a,n/a,Hold through drawdown,None,Price history,yes,"Nvidia -50% x5, Apple -50% x10 in 5 yrs (verify)",medium
Packet_2026-12-04_05,YqqzlI7olu4,The HNI Strategy to Find Multibagger Stocks in 2026 | ft. Gurmeet Chadha,Dominance: favour firms with >=60% market share (winner-take-all),investing,Indian equities,Multi-year,Market share >= ~60%,n/a,n/a,Sector-specific,Market share data,partly,"IndiGo 65%, Blinkit 46%",medium
Packet_2026-12-04_05,Z0PegKu7ceY,"""Best"" Option Strategy naam ki koi cheez nahi hoti!","Long call only if ALL: bullish HH-HL, low IV, expected move to horizon > theta decay to horizon, fixed risk per lot",options,Nifty/BankNifty options,Matched to expiry or intraday,Buy CE when all 4 conditions hold; strike not given,"Fixed Rs risk per lot (e.g. Rs 500/1,000 or ~1% capital)",Not given,Low IV threshold not given (VIX / IV rank / IV percentile),"Option chain, IV history, theta, VIX",partly,Expected 250 vs theta 300 -> -50; vs theta 100 -> +150,medium
Packet_2026-12-04_05,Z0PegKu7ceY,"""Best"" Option Strategy naam ki koi cheez nahi hoti!","Bull call spread when moderately bullish, limited target, IV moderate",options,Index options,To expiry,Buy CE + sell higher CE (strikes not given),Max loss = net debit,Target = short strike,IV mid-range (threshold not given),"Option chain, IV rank",partly,None,medium
Packet_2026-12-04_05,Z0PegKu7ceY,"""Best"" Option Strategy naam ki koi cheez nahi hoti!",Short put when bullish and IV high; avoid in low IV,options,Index options,To expiry,Sell PE (strike not given),Not given,Theta/vega decay,IV high (threshold not given),"Option chain, IV rank",partly,None,medium
Packet_2026-12-04_05,Z0PegKu7ceY,"""Best"" Option Strategy naam ki koi cheez nahi hoti!","Long put only if bearish, low IV and expected move > theta",options,Index options,Matched horizon,Buy PE when conditions hold,Fixed Rs risk per lot,Not given,Low IV; move > theta,"Option chain, IV, theta",partly,None,medium
Packet_2026-12-04_05,Z0PegKu7ceY,"""Best"" Option Strategy naam ki koi cheez nahi hoti!","Bear put spread when moderately bearish, limited target, moderate IV",options,Index options,To expiry,Buy PE + sell lower PE,Net debit,Short strike,Moderate IV,Option chain,partly,None,medium
Packet_2026-12-04_05,Z0PegKu7ceY,"""Best"" Option Strategy naam ki koi cheez nahi hoti!",Short call when bearish and IV high,options,Index options,To expiry,Sell CE,Not given,Decay,IV high,"Option chain, IV rank",partly,None,medium
Packet_2026-12-04_05,Z0PegKu7ceY,"""Best"" Option Strategy naam ki koi cheez nahi hoti!",No long call if expected range is symmetric (e.g. +/-250 pts),options,Index options,Any,Skip,n/a,n/a,Range from expected move calc,Expected move (straddle price / IV),yes,None,high
Packet_2026-12-04_05,_xCBmGoH_9g,Best Option Selling Strategy | Low Risk High Reward,"Sell OTM (~Rs 50) premium after a spike: on 5-min, sell on break of the pullback low after green-red-green (M/lower high)",options,Nifty weekly options,5-min (context 15-min/1-hr),Sell CE or PE on break of pullback low (example 47-49),"High of signal candle (example 54, ~6 pts)",Target 1:5-1:6; trail to 1:10,Premium spiked ~50% (or 30-40% bounce) beforehand; OTM; ~2 days to expiry,"Option premium 5-min/15-min/1-hr OHLC, expiry calendar",yes,Option sellers win ~66%; 1:5 to 1:10 R:R,medium
Packet_2026-12-04_05,_xCBmGoH_9g,Best Option Selling Strategy | Low Risk High Reward,"Express directional view by selling the opposite option (bullish -> short PE, bearish -> short CE)",options,Index options,Intraday-weekly,On directional signal,Not given,Decay,None,Option chain,partly,Higher win rate than buying,medium
Packet_2026-12-04_05,bWlpCKr0CyI,How to Identify MULTIBAGGER STOCKS in 2025 | Shankar Nath | Dhan,"Growth + valuation screen: revenue and profit both growing, stable/good margins, low PEG",investing,Indian equities,Annual/half-yearly,Pass screen (PEG threshold not given),n/a,Review every 6 months,Revenue and PAT growth both positive,"Financials, consensus growth",partly,None,medium
Packet_2026-12-04_05,bWlpCKr0CyI,How to Identify MULTIBAGGER STOCKS in 2025 | Shankar Nath | Dhan,Margin of safety: value using a haircut PE (e.g. 30 vs market 40) or haircut growth (30% vs 40%),investing,Indian equities,Multi-year,Buy if price < value at haircut assumptions,n/a,Fairly valued when PE reaches assumed PE,Haircut size ~25% in examples,"EPS forecasts, PE history",yes,None,high
Packet_2026-12-04_05,bWlpCKr0CyI,How to Identify MULTIBAGGER STOCKS in 2025 | Shankar Nath | Dhan,Screener trigger: OPM doubled vs last year -> investigate cyclical vs structural,investing,Indian equities,Annual/quarterly,Add to research list,n/a,n/a,Read concall to classify,OPM history (Screener),yes,None,high
Packet_2026-12-04_05,bWlpCKr0CyI,How to Identify MULTIBAGGER STOCKS in 2025 | Shankar Nath | Dhan,Order book vs sales sanity check: closing order book(FY n) should roughly cover sales guidance(FY n+1) when execution cycle ~12 months,investing,Indian capital goods/order-book cos,Annual,Pass if order book >= guided sales,n/a,Red flag if guidance > order book (e.g. 100 vs 80),Execution cycle length,"Order book, guidance, sales",yes,None,high
Packet_2026-12-04_05,bWlpCKr0CyI,How to Identify MULTIBAGGER STOCKS in 2025 | Shankar Nath | Dhan,"Guidance credibility: track multi-year guidance vs delivery; downgrade management that misses (e.g. 2,500 guided, ~1,700 delivered)",investing,Indian equities,Multi-year,n/a,n/a,Exit/avoid on repeated misses,None,Concall transcripts archive,partly,None,medium
Packet_2026-12-04_05,bWlpCKr0CyI,How to Identify MULTIBAGGER STOCKS in 2025 | Shankar Nath | Dhan,Dilution check: penalise companies with outstanding warrants or recent QIPs,investing,Indian equities,Event,n/a,n/a,n/a,Warrant exercise price vs market price,"Shareholding, filings",yes,None,medium
Packet_2026-12-04_05,bWlpCKr0CyI,How to Identify MULTIBAGGER STOCKS in 2025 | Shankar Nath | Dhan,Portfolio target: 10x in 10 years (25.9% CAGR); review holdings every 6 months,investing,Indian equities,10 years,n/a,n/a,Review cadence 6 months,~20-24 stocks,Portfolio returns,yes,10x/10yr = 25.9% CAGR (arithmetic correct),high
```

ALL VIDEOS DONE: 14