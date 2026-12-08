# Packet_2026-12-07_04: Analysis (23 videos)

Notes on method:
- GEMINI NOTES were checked critically. Where Gemini filled in numbers or generic advice that may not be from the video, it is flagged "(Gemini may have added this)".
- FILTERED TRANSCRIPT numbers that look garbled are written as heard + "(transcript may be wrong)".
- "number not given" = the speaker did not give it. Where a tester needs a default to run a backtest, it is marked "TESTER ASSUMPTION", never as the speaker's number.
- Rule IDs (R3.1 etc.) are the same in section B, the Top 10 and the CSV.

---

### Video 1: First Trade 6th October 2026: Zee Business Live | Share Market Live Updates | Stock Market News | Zee Business | 0m9duhjP2FI
Useful: NO. Live news bulletin; levels mentioned (Nifty ~22,650, crude ~9,900, likely MCX ₹, Dow +400) are descriptive only, no entry/exit/stop/filter. Side note: Nifty ~22,650 on 6 Oct 2026 conflicts with ~25,600-26,000 in early Dec videos in this packet (possible transcript or Gemini error).

---

### Video 2: From Pulp to Profits - PAPER SECTOR DEEP DIVE | First Principles Investing | 17fJHFv8e24
Useful: NO. Gemini only processed the intro (speaker intros, sector myths, disclaimer); no stock-selection numbers. Weakness of the input, not necessarily the video: re-run the full transcript if paper-sector criteria are wanted.

---

### Video 3: Price-Volume Breakout Strategy Explained | Zero to Hero REVISION | D K Sinha | D K SINHA | 3Kr9aF66gd0
Useful: YES

A. Key points
1. Trade breakouts only from clearly defined support/resistance zones.
2. Quality filter: the zone must have been touched at least 3 times before the breakout.
3. Volume filter: breakout candle volume > average volume of the previous month (look-back period; "month" ≈ 20-22 trading days, exact number not given).
4. Entry with a limit order at the breakout price (above resistance for long, below support for short).
5. Stop: just beyond the breakout level, at the most recent swing low (long) / swing high (short) of the zone.
6. Target fixed before entry, minimum 1:2 risk-reward (no fixed price target given).
7. Position size from risk per trade 1-2% of capital and entry-stop distance (the "e.g. 1-2%" may be Gemini's own example).
8. Trade only in the direction of the prevailing trend (trend definition: number not given).
9. Zones can be drawn on daily/weekly charts and executed on intraday charts.
10. Gemini also lists journal, greed, "print the chart": generic, dropped from rules.

Gemini check: rule 2 ("print the zone") is not a trading rule. Gemini mixes "close above resistance" with "limit order at breakout price": these are two different entries (close-confirmation vs pullback/limit fill). Both are written below as variants. "Touch" tolerance is not defined in the video.

B. Rules
- **R3.1** Rule: Long breakout from a resistance zone with ≥3 prior touches and breakout volume > 1-month average volume | Type: swing | Market: Indian stocks/indices | Timeframe: daily (zones daily/weekly) | Entry: variant A = daily close above resistance; variant B = limit buy at resistance level after the breakout candle | Stop: below most recent swing low of the zone | Exit: target ≥2R fixed before entry | Conditions: ≥3 touches of the same level before breakout (touch tolerance number not given; TESTER ASSUMPTION ±0.5%); breakout-candle volume > 20-day avg volume; prevailing trend up (definition not given; TESTER ASSUMPTION close > 50 DMA) | Data needed: daily OHLCV | Testable: yes | Claim: none | Clarity: medium
- **R3.2** Rule: Short breakdown mirror of R3.1 (support with ≥3 touches, volume > 1-month avg, downtrend) | Type: swing | Market: Indian stocks/F&O | Timeframe: daily | Entry: close below support or limit sell at support level | Stop: above most recent swing high of the zone | Exit: ≥2R | Conditions: as R3.1 mirrored | Data needed: daily OHLCV | Testable: yes | Claim: none | Clarity: medium
- **R3.3** Rule: No-trade filter: skip any breakout whose candle volume is not above the look-back average | Type: swing | Market: any | Timeframe: daily | Entry: none | Stop: n/a | Exit: n/a | Conditions: breakout vol ≤ 20-day avg → skip | Data needed: daily OHLCV | Testable: yes (compare R3.1 with vs without filter) | Claim: none | Clarity: high
- **R3.4** Rule: Position size = (capital × 1-2%) / (entry − stop) | Type: other | Market: any | Timeframe: any | Entry: n/a | Stop: n/a | Exit: n/a | Conditions: 1-2% may be Gemini's example | Data needed: trade list | Testable: yes | Claim: none | Clarity: medium
- **R3.5** Rule: Intraday execution of daily/weekly zones: mark zones on daily/weekly chart, enter on intraday breakout of those zones | Type: intraday | Market: Indian stocks | Timeframe: zones D/W, entry intraday (candle size not given) | Entry: intraday break of HTF zone with volume (intraday volume rule not given) | Stop: swing beyond zone | Exit: ≥2R or square-off (time not given) | Conditions: ≥3 touches on HTF | Data needed: daily + intraday OHLCV | Testable: partly | Claim: none | Clarity: low

C. Forecasts to track: none.

D. Comment: The 3-touch + volume > monthly average filter is concrete and easy to backtest. Weak spots: "touch" tolerance and trend definition are not given, and the 1:2 target is generic. Note: more touches can also mean the level is getting weaker (absorbed supply), so test 3 vs 4+ touches separately.

---

### Video 4: Strait of Hormuz Tension: How Did the US F-16 Go Down? Ajay Bagga on the Market Impact | Zee Business | 3nTt2XcBz5Q
Useful: PARTLY (event calendar only, no trading rules)

A. Key points
1. Fed decision on Wednesday (described as a rate hike) expected to move global markets.
2. US index futures trade ~23 hours; India gets the US trend ~2 hours earlier (as heard; exact meaning unclear).
3. US government budget/funding ends 11 Dec: shutdown or passage.
4. Low volumes and limited institutional activity expected into these events.
5. Strait of Hormuz tension; no stock/index calls.

B. Rules
- **R4.1** Rule: Ahead of major macro events (Fed decision, US funding deadline), expect low volume / range; avoid fresh directional positions until the event passes | Type: macro | Market: Nifty/BankNifty | Timeframe: days before event | Entry: none (post-event only; trigger not given) | Stop: n/a | Exit: n/a | Conditions: event within the week | Data needed: event calendar, daily volume, India VIX | Testable: partly (compare pre-event volume/range to normal) | Claim: volume will be low | Clarity: low

C. Forecasts to track
- Fed decision on the Wednesday after the video (probably 9 Dec 2026): Gemini says "rate hike". Track.
- US government funding deadline 11 Dec 2026: shutdown vs budget passage.

D. Comment: Nothing tradable; only useful as an event calendar. A US Fed "hike" in Dec 2026 is unusual and should be verified against actual outcome.

---

### Video 5: Master Super Trend Indicator Trading Strategy | Perfect Entry & Exit Setup. | Price Lesson हिंदी | 4KP6oxrqpgg
Useful: YES

A. Key points
1. Supertrend: green line below price = uptrend, red line above price = downtrend.
2. Buy signal = red flips to green; sell signal = green flips to red.
3. Many false signals in sideways markets (trend-following tool).
4. Confirmation needed: trendline break, bullish/bearish candle, retest of breakout level, recent swing high/low break.
5. Stop: a few ticks beyond the confirmation candle (low for buys, high for sells).
6. Exit: opposite Supertrend flip.
7. If price action and Supertrend conflict, price action wins.
8. Intended for intraday, 5-15 min candles.
9. Quality over quantity: even 1 trade a month is fine.
10. ATR period and multiplier: number not given.

Gemini check: Gemini split one strategy into 8 rules with repeats (R "stop", R "exit", R "hold" are the same rule). "Price above green line after flip" is redundant (the flip itself means close above). "A few ticks" is not a number. Intraday intent conflicts with "hold until flip" (could carry overnight): square-off time not given.

B. Rules
- **R5.1** Rule: Long when Supertrend flips red→green, confirmed by a bullish candle and a retest of the breakout level | Type: intraday | Market: Indian stocks/indices | Timeframe: 5-15 min | Entry: after flip, on a bullish candle that holds the retest of the breakout level (retest tolerance not given) | Stop: a few ticks below the low of the bullish confirmation candle (ticks: number not given) | Exit: Supertrend flips green→red | Conditions: ATR period/multiplier not given (TESTER ASSUMPTION 10, 3); square-off time not given | Data needed: intraday OHLC | Testable: yes (with assumed params) | Claim: fewer false signals than raw Supertrend | Clarity: medium
- **R5.2** Rule: Short mirror of R5.1 (green→red flip + bearish candle + retest) | Type: intraday | Market: Indian stocks/indices | Timeframe: 5-15 min | Entry: bearish confirmation candle after flip and retest | Stop: few ticks above confirmation candle high | Exit: red→green flip | Conditions: as R5.1 | Data needed: intraday OHLC | Testable: yes | Claim: as R5.1 | Clarity: medium
- **R5.3** Rule: Skip Supertrend signals in sideways markets | Type: intraday | Market: any | Timeframe: 5-15 min | Entry: none when sideways | Stop: n/a | Exit: n/a | Conditions: "sideways" not quantified (TESTER ASSUMPTION: ≥3 flips in last 30 bars = sideways, or ADX<20) | Data needed: intraday OHLC | Testable: partly | Claim: reduces fake signals | Clarity: low
- **R5.4** Rule: Trendline breakout + candle confirmation as the trigger, Supertrend flip as exit | Type: intraday | Market: any | Timeframe: 5-15 min | Entry: break of trendline drawn from recent swing highs/lows + bullish (long) / bearish (short) candle | Stop: beyond breakout candle high/low | Exit: Supertrend flip | Conditions: trendline drawing method not specified | Data needed: intraday OHLC | Testable: partly (trendlines need an algorithm) | Claim: none | Clarity: low

C. Forecasts to track: none.

D. Comment: Standard Supertrend + price-action filter; nothing novel, and no indicator settings given. The "price action wins on conflict" rule is not testable. Worth testing only as a baseline with a clear sideways filter.

---

### Video 6: Top Money Making Stocks | आज Buy या Sell करने से होगा आपको ज्यादा फायदा? | 4 Ka Chauka Picks | CNBC Awaaz. | 4WWOunUyeCQ
Useful: PARTLY (single-stock calls; video date not given)

A. Key points
1. Tech Mahindra 920-strike call: entry when price regains 10-DMA and 20-DMA support holds; stop below ₹22 (premium); target ₹50 (premium). 920 strike looks inconsistent with Tech Mahindra's price level (transcript/Gemini may be wrong). Entry premium: number not given.
2. "Menkind" = Mankind Pharma: consolidation breakout seen on daily, weekly and monthly charts; support 2705; target 2840. (Video 12 has a near-identical Mankind call: target 2850, SL 2715.)
3. "Coheans Life Sciences" = Cohance Lifesciences: technical reversal near ₹520; SL 480-485; target 625-650 (₹100-120 upside) in 1 month.
4. Minda Corp: positional 1.5-2 years; 15-20% upside; auto-ancillary OEM theme. Stop: number not given.
5. Preference for individual stocks over index; themes auto-ancillary, pharma/health.

Gemini check: Gemini's "entry: positive trend in auto-ancillary OEM segment" for Minda Corp is invented filler. "Stop below 2705" for Mankind is Gemini's inference from "support at 2705".

B. Rules
- **R6.1** Rule: Buy stock call option when underlying regains 10-DMA while 20-DMA holds as support (Tech Mahindra 920 CE) | Type: options | Market: Indian stock options | Timeframe: swing (expiry not given) | Entry: underlying close back above 10-DMA, above 20-DMA (premium not given) | Stop: premium below ₹22 | Exit: premium ₹50 | Conditions: strike 920 (may be wrong) | Data needed: daily OHLC, option premiums | Testable: partly (general MA rule yes; this call needs premium data) | Claim: none | Clarity: medium
- **R6.2** Rule: Mankind Pharma multi-timeframe consolidation breakout | Type: swing | Market: NSE stock | Timeframe: daily/weekly/monthly | Entry: above consolidation (level not given; support 2705) | Stop: below 2705 (Gemini inference) | Exit: 2840 | Conditions: breakout visible on D, W and M charts | Data needed: daily OHLC | Testable: yes (track) | Claim: none | Clarity: medium
- **R6.3** Rule: Cohance Lifesciences reversal buy near 520 | Type: swing | Market: NSE stock | Timeframe: 1 month | Entry: ~520 | Stop: 480-485 | Exit: 625-650 | Conditions: technical reversal (pattern not specified) | Data needed: daily OHLC | Testable: yes (track) | Claim: ₹100-120 upside in 1 month | Clarity: medium
- **R6.4** Rule: Minda Corp positional buy | Type: positional | Market: NSE stock | Timeframe: 1.5-2 years | Entry: number not given | Stop: number not given | Exit: +15-20% | Conditions: auto-ancillary OEM growth | Data needed: daily prices | Testable: partly | Claim: 15-20% upside | Clarity: low

C. Forecasts to track (video date not given; use upload date)
- Mankind Pharma 2840 (support 2705).
- Cohance Lifesciences 625-650 within 1 month, SL 480-485.
- Minda Corp +15-20% in 1.5-2 years.
- Tech Mahindra 920 CE premium ₹50 (SL ₹22).

D. Comment: Only R6.1 generalises into a testable pattern (regain 10-DMA with 20-DMA support). The multi-timeframe (D/W/M) consolidation breakout idea is worth turning into a screen. Strike 920 for Tech Mahindra is suspect.

---

### Video 7: Sharp Buying And Selling Zone - Chart Reading | POWER OF STOCKS | 4hi7Tik-oUY
Useful: PARTLY

A. Key points
1. Sharp buy/sell zones = support/resistance where many traders' stops sit.
2. Entry on touch of level; stop just beyond; target next S/R.
3. Level strength rises with repeated touches across timeframes (Gemini says 2-3 touches).
4. Confirm the level on the 1-hour chart before taking a 15-min entry.
5. Keep stop-losses mental (not in the system) "for psychology".
6. Start small, scale up with confidence (generic).

Gemini check: Rule "touch = entry" is a fade/limit entry; it conflicts with breakout logic elsewhere, so test separately. "Stop just beyond" has no number. The mental-stop advice is risky (gap and fast-move risk) and contradicts Video 8 ("keep SL in system").

B. Rules
- **R7.1** Rule: Fade at strong S/R: limit entry when price touches a level touched 2-3+ times on multiple timeframes | Type: intraday | Market: Indian stocks/indices | Timeframe: 15 min entry, 1H level | Entry: limit at level on touch | Stop: just beyond level (distance not given; TESTER ASSUMPTION 0.3% or 0.5×ATR) | Exit: next S/R level | Conditions: level touched ≥2-3 times across TFs | Data needed: 15m and 1H OHLC | Testable: yes (with assumed stop) | Claim: these are sharp reversal zones | Clarity: medium
- **R7.2** Rule: Multi-timeframe confirmation: only take 15-min entries at levels also visible on 1H | Type: intraday | Market: any | Timeframe: 1H + 15m | Entry: 15m signal at 1H level | Stop: beyond level | Exit: next level | Conditions: level confirmed on 1H | Data needed: 15m, 1H OHLC | Testable: yes (compare with/without) | Claim: fewer false signals | Clarity: medium
- **R7.3** Rule: Mental stop-loss instead of system stop | Type: other | Market: any | Timeframe: any | Entry: n/a | Stop: manual | Exit: n/a | Conditions: none | Data needed: n/a | Testable: no | Claim: better psychology | Clarity: low
- **R7.4** Rule: Start with small size, increase gradually | Type: other | Market: any | Timeframe: any | Entry: n/a | Stop: n/a | Exit: n/a | Conditions: increment not given | Data needed: n/a | Testable: no | Claim: none | Clarity: low

C. Forecasts to track: none.

D. Comment: The stop-cluster idea is sensible but the video gives no stop distance, so outcomes will depend entirely on the tester's assumption. Weakness: levels where "many stops sit" often get swept first, so an entry after the sweep and reclaim may beat a plain touch entry; test both.

---

### Video 8: LIVE: First Trade Strategy | Nifty & Bank Nifty | Anuj Singhal | Global Cues | 3rd December 2026 | CNBC Awaaz. | BBJZnDKpRU8
Useful: YES

A. Key points
1. Date: Thursday 3 Dec 2026, Sensex weekly expiry; RBI MPC day 2; policy announcement next day (4 Dec) 10:00 AM.
2. Nifty "26,000 wall": supply near 26,000 for 4-5 days (big red candles); "last mile" 26,000 → 26,200-26,400 (400 points) to all-time high. Nifty only ~300-350 points (<2%) below high.
3. Strategy given: buy dips at support levels using month-end (monthly expiry) calls, stop-loss in the system, don't chase; book profit around 25,950-26,000; intraday shorts there too.
4. RBI: 25 bp rate hike "priced in"; 50 bp is the risk (Aditi Nayar 50 bp; Madan Sabnavis and D K Joshi 25 bp). No negative shock expected even at 50 bp.
5. If RBI does only 25 bp and sounds softer (crude easing, rupee), Bank Nifty may retake leadership after testing the day's high.
6. Bank Nifty stretched: spot ~63,700 vs 10-DMA ~63,200 and 20-DMA ~61,700. Stretch resolves by price falling or by time (MAs catching up).
7. Avoid NBFCs with high credit cost and thin margins (rate-hike nervousness).
8. Themes: IT (Infosys strength; if it crosses previous day high, big positive), realty and auto selectively, jewellery stocks seeing buying at lower levels.
9. "9:15-9:30 the market gives you a theme; focus on that" (no pre-determined buy/sell).
10. Previous day: Gift Nifty showed weak start; gap-down 90-100 points; Nifty breached 10-DEMA, went to put-writers' zone, rested there and recovered.
11. Speaker (Veeru): historically never advises shorting above 10-DEMA; previous day's short at "666" (likely 25,666; transcript may be wrong) was an exception.
12. Global: Nvidia ~-3% on Jensen Huang Senate testimony; Nasdaq ~-0.5%; crude ~95-96 is a "headache"; BofA: crude could rise $10-20 next year (SPR lowest since 1982, refill risk premium); ADP 76,000 vs 80,000 estimate, October revised 67,000; Accenture-Jio 50:50 JV, ~$240M each.

B. Rules
- **R8.1** Rule: Nifty dip-buy with monthly calls: buy monthly-expiry Nifty calls at support (10-DEMA / put-writer zone), stop in system, book profit at 25,950-26,000 | Type: options | Market: Nifty | Timeframe: positional (till monthly expiry) | Entry: dips to support (exact level not given; support examples 10-DEMA, highest put OI strike) | Stop: system SL (number not given) | Exit: 25,950-26,000 | Conditions: market below 26,000 wall; strike choice not given | Data needed: Nifty OHLC, option chain OI, option premiums | Testable: partly | Claim: dips get bought | Clarity: medium
- **R8.2** Rule: Intraday short Nifty near 25,950-26,000 while the 26,000 supply zone holds | Type: intraday | Market: Nifty / Nifty futures | Timeframe: intraday | Entry: near 25,950-26,000 | Stop: number not given (TESTER ASSUMPTION above 26,050 or day high) | Exit: number not given (TESTER ASSUMPTION 10-DEMA or close) | Conditions: 4-5 days of red candles/supply near 26,000 | Data needed: Nifty 5m/15m OHLC | Testable: yes (with assumptions) | Claim: supply at 26,000 | Clarity: medium
- **R8.3** Rule: Never short Nifty while it is above the 10-day EMA | Type: other (filter) | Market: Nifty | Timeframe: daily filter | Entry: shorts only if close < 10-DEMA | Stop: n/a | Exit: n/a | Conditions: none | Data needed: Nifty daily | Testable: yes (short-trade P&L split by above/below 10-DEMA) | Claim: speaker's historical practice | Clarity: high
- **R8.4** Rule: Stretch/mean-reversion: when index is far above 10-DMA and 20-DMA, don't chase; expect "unstretching" by price drop or time | Type: swing | Market: Bank Nifty / Nifty | Timeframe: daily | Entry: no fresh longs while stretched (stretch threshold not given; example: 0.8% above 10-DMA, 3.2% above 20-DMA) | Stop: n/a | Exit: n/a | Conditions: distance from 20-DMA (threshold not given) | Data needed: daily OHLC | Testable: yes (forward returns by % distance from 20-DMA) | Claim: stretched index cools off | Clarity: medium
- **R8.5** Rule: Opening theme: watch 9:15-9:30; trade the sector/stocks that lead in that window, not pre-decided picks | Type: intraday | Market: Indian stocks | Timeframe: 15 min after open | Entry: after 9:30 in top-performing sector's leaders (ranking method not given) | Stop: number not given | Exit: number not given (TESTER ASSUMPTION 15:15 square-off) | Conditions: none | Data needed: 1-min/5-min sector index and stock data | Testable: yes (does 9:15-9:30 sector leader keep outperforming till close?) | Claim: first 15 min sets the day's theme | Clarity: medium
- **R8.6** Rule: After Nifty breaches its 10-DEMA, expect it to fall to the put-writers' zone (largest put OI strike below), where it rests/recovers | Type: intraday | Market: Nifty | Timeframe: intraday/daily | Entry: long near largest put OI strike after 10-DEMA breach (implied) | Stop: number not given | Exit: number not given | Conditions: 10-DEMA breached | Data needed: daily Nifty, option chain OI snapshots | Testable: yes | Claim: put-writer zone acts as support | Clarity: medium
- **R8.7** Rule: Infosys long if it crosses previous day's high | Type: intraday | Market: NSE stock | Timeframe: intraday | Entry: above previous day high | Stop: number not given | Exit: number not given | Conditions: IT showing relative strength | Data needed: daily + intraday OHLC | Testable: yes (general PDH-break rule) | Claim: "big positive" | Clarity: medium
- **R8.8** Rule: In a rate-hike cycle, avoid NBFCs with high credit cost and low margins | Type: investing | Market: NSE NBFCs | Timeframe: positional | Entry: none (avoid) | Stop: n/a | Exit: n/a | Conditions: RBI hiking; credit cost and margin thresholds not given | Data needed: NBFC credit cost, NIM, prices | Testable: partly | Claim: these underperform | Clarity: low

C. Forecasts to track (video date 3 Dec 2026)
- RBI policy 4 Dec 2026: 25 bp hike baseline; 50 bp risk.
- Nifty: needs a trigger (policy) to cross 26,000; then 26,200-26,400 / ATH; 27,000 was the crowd's earlier expectation (not a firm forecast).
- Bank Nifty: if 25 bp only, retakes leadership.
- BofA: crude +$10-20 in 2027.

D. Comment: Most useful items are filters: "no shorts above 10-DEMA", "10-DEMA breach → put-writer zone", and the 9:15-9:30 theme idea; all are testable with daily data plus OI history. Weakness: no stops or targets for the index trades, and the call-buying advice ignores premium decay before a binary RBI event.

---

### Video 9: I Studied World's Battery Energy Storage System and Found this! Complete Breakdown | Indian Stocks | SOIC | BQAPVmZC72o
Useful: PARTLY (investing theme with many numbers; no price rules)

A. Key points
1. Why BESS: solar peaks ~7-8 AM to 4-5 PM, demand peak (as heard) 6 PM-6 AM → grid mismatch.
2. Global: ~75 GWh added in 2024; China ~90% of global ESS capacity, >80% share in US, >75% in Europe; China current BESS capacity 289 GW(h) (as heard).
3. India mandate (as heard "July 2020", transcript may be wrong; verify): all new solar tenders must include ≥2 hours co-located storage = 10% of project's solar capacity.
4. India solar installs ~40-45 GW per year.
5. VGF: 2023 ~₹3,760 cr for 4 GWh; June 2025 additional ₹5,400 cr for 30 GWh standalone BESS.
6. Cell = 50-70% of capex (also said "70% of capex"); Indian firms mostly import cells from China and assemble.
7. China expected to control 70% of global battery manufacturing by 2030; has 60% of lithium processing. Dependency risk; expect Indian tie-ups (tech transfer) with CATL, CALB, BYD.
8. Developers benefit most from VGF: project IRR could reach 14-15% (Oriana Power, Rays Power named).
9. Assembler example: 5 MW(h) container costs ₹3.2-3.5 cr imported; EBITDA guided 5%; ROCE 21-35%; EBITDA ₹150-240 cr depending on assumptions; one data point "7,000 cr revenue → ~350 cr EBITDA, ~24-month payback"; cells imported at 5% duty. Sales figure "3 to 300 crore" (transcript may be wrong).
10. EPC margin 8-12% plus O&M annuity income.
11. Cell manufacturing: asset turn 1-1.2x max, ROCE won't exceed ~15-17% unless subsidy.
12. Anode (HEG, as heard): phase-1 capex 9,900 cr? phase-2 1,000 cr (transcript may be wrong); oversupply risk in anode/LFP/binders.
13. Capacity plans: Reliance 40 GWh giga factory; Exide phase-1 6 GWh; some player targeting 20 GWh.
14. Waaree estimates: India cumulative 236 GWh BESS by 2032; global annual demand 421 GWh: 74% grid, 14% C&I, 12% residential.
15. Customer mapping: Jupiter (C&I, export), GPIL (power developers, EPC), Prostarm (utilities/discoms), PS Digitech? (SECI, NTPC, Adani data centres). ACME Solar/Oriana doing hybrid solar+wind+BESS.

B. Rules
- **R9.1** Rule: In BESS, prefer project developers with VGF-backed projects (IRR 14-15%) over pure cell-import assemblers (EBITDA ~5%) | Type: investing | Market: Indian renewable stocks | Timeframe: multi-year | Entry: number not given | Stop: number not given | Exit: number not given | Conditions: VGF allocation, project IRR ≥14% | Data needed: company project lists, IRR disclosures, financials | Testable: partly | Claim: developers capture the subsidy | Clarity: medium
- **R9.2** Rule: Treat cell manufacturers as low-return (asset turn 1-1.2x, ROCE ≤15-17%) unless subsidised; don't pay growth multiples for them | Type: investing | Market: Indian battery stocks | Timeframe: multi-year | Entry: n/a | Stop: n/a | Exit: n/a | Conditions: ROCE cap 15-17%, asset turn 1-1.2x | Data needed: ROCE, asset turnover, valuation | Testable: partly | Claim: ROCE cap | Clarity: medium
- **R9.3** Rule: Catalyst watch: announcements of tech tie-ups between Indian firms and Chinese cell makers (CATL, CALB, BYD) | Type: investing | Market: Indian renewable/battery stocks | Timeframe: event | Entry: on announcement (rule not given) | Stop: number not given | Exit: number not given | Conditions: tie-up news | Data needed: news dates, prices | Testable: partly (event study) | Claim: tie-ups will happen | Clarity: low

C. Forecasts to track
- China ~70% of global battery manufacturing by 2030.
- India cumulative BESS 236 GWh by 2032 (Waaree estimate).
- Indian home-grown capacities meaningful "after 2-3 years" (from ~late 2026 → 2028-29).
- Oversupply risk in anode/LFP segments.

D. Comment: Strong value-chain economics (cell vs assembly vs developer margins) that can drive stock selection. Several numbers are garbled (mandate year, HEG capex, assembler sales), so verify against filings. No price-based rules.

---

### Video 10: How to find Winning Stocks using Screener?? Complete Guide on Valuations Ratios Watchlist | SOIC | H7Qe-uYsQ6Q
Useful: YES (fundamental screening method)

A. Key points
1. Gross margin = 100% − raw-material cost % of sales (CCL Products example: ~44%, 45%, 41%, 51%, 48% across quarters).
2. EBITDA margin = EBITDA / sales × 100; example Q3 FY23 CCL ≈ 19% (spoken "11 crore / 535" would give ~2%; likely ~101 cr / 535 cr; transcript may be wrong).
3. Always use consolidated, not standalone (CCL standalone sales ~350 cr vs consolidated 535 cr incl. Vietnam subsidiary; Balaji Amines standalone margin ~20% vs consolidated ~28%).
4. Q1 = April-June quarter; TTM = last 4 quarters summed.
5. Dividend payout = dividend / net profit (26 cr profit, ~2.6 cr dividend ≈ 10%).
6. Use 10y / 5y / 3y / TTM growth panel: CCL profit growth 10y 19%, 5y 9%, 3y 3% (as heard), TTM 18%; stock CAGR 16% (period as heard), 3y 34%, 1y ~1%.
7. ROE = net profit / shareholders' equity; look for >15%. CCL ROE 10y 20%, 5y 19%, 3y 18%, last year 17%.
8. Example of a research trigger: profit growth 31% (5y), 32% (3y), 27% (TTM, ~25-27% even earlier) while ratios "not expensive" → started studying the business.
9. Promoter warrants: 18 months to convert; upfront payment spoken as "10 and 15%" (transcript may be wrong; verify SEBI norm). Promoter buying via warrants = promoter confidence (Indo Count example, warrants unlocked "7.25"?, transcript may be wrong).
10. Big special dividend after asset sale (example payout 51%, 2,012 cr sale, PBT 843 cr; company not clearly named) taken as honest-management signal.
11. Stock split FV 10 → 1 shown on corporate actions.

B. Rules
- **R10.1** Rule: Quality screen: ROE >15% consistently across 10y, 5y, 3y and last year (consolidated) | Type: investing | Market: Indian stocks | Timeframe: multi-year | Entry: number not given | Stop: number not given | Exit: number not given | Conditions: ROE >15% on all periods | Data needed: consolidated annual financials | Testable: yes | Claim: winners show this | Clarity: high
- **R10.2** Rule: Growth trigger: profit CAGR ≥~25-30% on 5y, 3y and TTM, with valuation "not expensive" → research candidate | Type: investing | Market: Indian stocks | Timeframe: multi-year | Entry: valuation threshold not given (TESTER ASSUMPTION PE < sector median or PEG < 1) | Stop: number not given | Exit: number not given | Conditions: 5y ≥30%, 3y ≥30%, TTM ≥25% (from example) | Data needed: consolidated financials, PE | Testable: yes | Claim: example stock worked | Clarity: medium
- **R10.3** Rule: Use consolidated numbers for all ratios; standalone can understate sales/margins | Type: investing | Market: Indian stocks | Timeframe: n/a | Entry: n/a | Stop: n/a | Exit: n/a | Conditions: company has subsidiaries | Data needed: both statements | Testable: partly | Claim: standalone misleads | Clarity: high
- **R10.4** Rule: Promoter preferential warrant issue = positive signal (insider confidence) | Type: investing | Market: Indian stocks | Timeframe: 18 months (conversion window) | Entry: on warrant allotment announcement | Stop: number not given | Exit: number not given (TESTER ASSUMPTION 12-18 months) | Conditions: warrants to promoter group | Data needed: BSE/NSE corporate announcements, prices | Testable: yes (event study) | Claim: stock tends to rise after | Clarity: medium
- **R10.5** Rule: Track gross margin (100 − material cost %) trend quarter-by-quarter for input-cost cycles | Type: investing | Market: Indian stocks | Timeframe: quarterly | Entry: number not given (expansion threshold not given) | Stop: n/a | Exit: n/a | Conditions: none | Data needed: quarterly P&L | Testable: partly | Claim: none | Clarity: medium

C. Forecasts to track: none.

D. Comment: Basic but clean, with a hard number (ROE >15% across 4 windows) and a growth-consistency check that's easy to screen. The promoter-warrant signal is the most unusual idea and is worth an event study. Weakness: "not expensive" is never defined.

---

### Video 11: Share Bazaar Today LIVE: Anuj Singhal Decodes Nifty, Sensex & Bank Nifty | Repo Rate Decision | RBI | CNBC Awaaz. | HbLeCtvUey8
Useful: YES

A. Key points
1. Date: Friday, RBI policy day (4 Dec 2026 by context), announcement 10:00 AM. CNBC Awaaz poll: 25 bp hike; Citi, Nomura, SBI: up to 50 bp. Street split between "measured" (25) and "front-loaders" (50).
2. Brent -3% in a day to below $93 (US inventory up 4th week); Comex gold above $3,700; US bond yield ~5.1%.
3. Nifty previous day: opened +150 (+0.5%), hit 25,800 resistance, no follow-through, fell to challenge 25,500, closed ~25,650. Gift Nifty ~-30.
4. Nifty red 3 days; liquidity "dried"; FII sold cash for the first time since last week of October: ₹196 cr (as heard; transcript may be wrong), DII ₹18 cr buy (as heard; may be wrong). FII index futures: sold Nifty ~₹455 cr, Bank Nifty ~₹38 cr; substantial stock-futures buying.
5. FII index futures: ~94,000 contracts (month high); +4,300 longs, +4,000 shorts, 308 longs cut; no call longs; call shorts 17,000; put shorts 34,000 → 25,500 is the key support (between 10-DEMA and 20-DEMA).
6. Call writers at 25,700, 25,800, 26,000. Post-policy, only resistances seen "2640 and 25,978" (likely 26,040; transcript may be wrong); upside target "760820" garbled.
7. Post-policy: market takes 30-45 minutes to settle; act only if Nifty sustains above R1 ("RS1").
8. Repeated violations of 10-DEMA and the put-writer zone weaken those supports; Base 1 critical; Base 2 = 20-day EMA.
9. Bank Nifty: broke 10-DEMA intraday, touched put-writer zone 63,000, closed ~63,275; call writers 63,800 and 64,000: crossing → rally, failing → collapse.
10. Flight to safety previous day: hospitals, pharma, capital markets, defence.
11. Cyber-security warning (NSA + AI companies on encryption) → cyber-security stocks +17-18%, Bitcoin -14% to a 2-year low (levels garbled; transcript may be wrong).
12. Anthropic closed above IPO price (111.5 as heard), +8%; index-related change from 21 Dec (details cut).
13. RBI SFB → universal bank norm: average assets over last 4 quarters "₹00 crore" (number lost in transcript); old promoters must stay.
14. Stock picks (buy-on-dip strategy, decisive day): Uno Minda flag breakout with long build-up; previous close 1440; buy on ~20-point dip at 1420-1430; SL 1400; swing target 1480-1500. Data Patterns: flag breakout ~4 days ago, OI fell (short covering), ready for short-covering rally (levels cut).

B. Rules
- **R11.1** Rule: FII options positioning: when FII put shorts ≫ call shorts (34,000 vs 17,000 = 2:1), treat the main put-OI strike (25,500) as support and favour longs above it | Type: options | Market: Nifty | Timeframe: 1-5 days | Entry: long while Nifty > support strike (entry trigger not given) | Stop: close below support strike (implied) | Exit: call-writer strikes 25,700/25,800/26,000 | Conditions: FII put short / call short ratio ≥2 (example ratio, threshold not given) | Data needed: NSE participant-wise OI (daily), option chain OI | Testable: yes | Claim: put writers defend 25,500 | Clarity: medium
- **R11.2** Rule: Event-day rule: after RBI/major announcement, wait 30-45 min; go long only if Nifty sustains above R1 (pivot) | Type: intraday | Market: Nifty | Timeframe: intraday | Entry: after 10:30-10:45 if price > R1 (pivot formula not given; TESTER ASSUMPTION classic floor pivots) | Stop: number not given (TESTER ASSUMPTION below pivot P) | Exit: call-writer strikes / close | Conditions: scheduled event at 10:00 | Data needed: 5m Nifty, previous day HLC | Testable: yes | Claim: settled reaction is more reliable | Clarity: medium
- **R11.3** Rule: If Nifty repeatedly violates 10-DEMA and the put-writer zone, treat both as broken; next support = 20-day EMA ("Base 2") | Type: swing | Market: Nifty | Timeframe: daily | Entry: long setups shift to 20-DEMA | Stop: number not given | Exit: number not given | Conditions: ≥2 closes/intraday violations of 10-DEMA (count not given) | Data needed: Nifty daily, OI | Testable: yes | Claim: supports weaken with repeated tests | Clarity: medium
- **R11.4** Rule: Bank Nifty call-writer breakout: sustain above main call-OI strikes (63,800/64,000) → rally; failure → sharp fall | Type: options | Market: Bank Nifty | Timeframe: intraday/1-3 days | Entry: long above 64,000 / short on rejection (trigger not given) | Stop: number not given | Exit: number not given | Conditions: event day | Data needed: Bank Nifty 5m, option chain OI | Testable: yes | Claim: binary move around call-writer strike | Clarity: medium
- **R11.5** Rule: Flag breakout + long build-up: buy on ~1.4% dip below previous close (20 pts on 1440), SL ~2.8% below entry (1400), target +4-5% (1480-1500) | Type: swing | Market: NSE F&O stocks | Timeframe: swing (days, exact not given) | Entry: limit 1420-1430 after flag breakout | Stop: 1400 | Exit: 1480-1500 | Conditions: flag breakout previous day; long build-up (price up + OI up) | Data needed: daily OHLC, F&O OI | Testable: yes (generic version) | Claim: none | Clarity: high
- **R11.6** Rule: Flag breakout with falling OI = short covering → buy for short-covering rally (Data Patterns) | Type: swing | Market: NSE F&O stocks | Timeframe: swing | Entry: number not given | Stop: number not given | Exit: number not given | Conditions: flag breakout + OI decline | Data needed: daily OHLC, OI | Testable: yes (generic) | Claim: short-covering rally follows | Clarity: low
- **R11.7** Rule: FII's first cash-market selling day after a multi-week buying streak = liquidity warning (caution on longs) | Type: macro | Market: Nifty | Timeframe: 1-5 days | Entry: n/a (risk filter) | Stop: n/a | Exit: n/a | Conditions: FII net sell after ≥N buying days (N not given; example ~5 weeks) | Data needed: daily FII/DII cash data | Testable: yes | Claim: liquidity drying | Clarity: low

C. Forecasts to track (video date 4 Dec 2026)
- RBI 4 Dec 2026: 25 bp hike (poll) vs 50 bp (Citi, Nomura, SBI).
- Nifty 25,500 support holds; above R1 post-policy → upside to 26,000+ (exact target garbled).
- Bank Nifty: above 64,000 rally, else collapse.
- Uno Minda 1480-1500, SL 1400, entry 1420-1430.
- US jobs report that evening (discussed Monday).

D. Comment: The FII participant-OI reading (put shorts 2× call shorts) and the "wait 30-45 min then R1" event rule are the best testable ideas in the packet. Weakness: several key numbers are garbled (FII cash, post-policy targets), and OI "support" levels move daily, so backtests need end-of-day OI snapshots.

---

### Video 12: डेढ़ साल में पैसा कई गुना? इन 4 Stocks पर Expert की नजर! | Technical Edit | I_MrZjrhvdw
Useful: PARTLY (single-stock calls; date not given)

A. Key points
1. SBI: ~100-110 rupees below all-time high; positional (several weeks) target 1220-1240; SL 1080; may lead Bank Nifty after Kotak.
2. Unnamed stock (~124, up ~4%; "104%" rally mentioned, unclear): low 111 in October, higher low 115 two days ago; if higher highs start → 150; SL below 110 / 109; first target 142 in 3 months.
3. Balrampur Chini: recommended at 635, target 720 reached; hold/buy with SL 660 for target 800. Second expert: buy zone 700-720, near-term SL 650, target 800-825 in 2-3 weeks.
4. Dalmia Bharat Sugar: recommended at 405 and 465, target 520 hit; new target 600, SL/trailing 460 (host briefly mixed this with Balrampur). Second expert: first target 550, above 550 → 700 in 2-3 months; SL 475 closing basis.
5. Unnamed stock: buy for target 40, SL 32, till December (3-4 months).
6. Uttam Sugar: fresh breakout; first targets 430-435, then 438; SL 389.
7. Another sugar stock (likely Avadh Sugar; transcript unclear): SL 915, targets 980-990. Avadh up ~3.75% intraday high.
8. Global sugar price index suggests sharp rise in sugar prices (sector theme).
9. Unnamed stock: recovered ₹70 → ₹90, consolidating near 90; buy on breakout above 90 (or wait for lower levels); SL 83.
10. Mankind Pharma: excellent breakout; target 2850, SL 2715, 3-4 day view.

B. Rules
- **R12.1** Rule: SBI positional buy | Type: positional | Market: NSE stock | Timeframe: several weeks | Entry: current (price not given) | Stop: 1080 | Exit: 1220-1240 | Conditions: near ATH, momentum | Data needed: daily OHLC | Testable: yes (track) | Claim: none | Clarity: high
- **R12.2** Rule: Higher-low confirmation: after a low (111) and a higher low (115), buy when higher highs start; SL just below the first low | Type: swing | Market: Indian stocks | Timeframe: ~3 months | Entry: ~124 / on higher high | Stop: 109-110 | Exit: 142 then 150 | Conditions: higher low formed | Data needed: daily OHLC | Testable: yes (generic swing-structure rule) | Claim: none | Clarity: medium
- **R12.3** Rule: Balrampur Chini buy | Type: swing | Market: NSE stock | Timeframe: 2-3 weeks | Entry: 700-720 | Stop: 650-660 | Exit: 800-825 | Conditions: sugar theme | Data needed: daily OHLC | Testable: yes (track) | Claim: none | Clarity: high
- **R12.4** Rule: Dalmia Bharat Sugar buy | Type: swing | Market: NSE stock | Timeframe: 2-3 months | Entry: current (price not given) | Stop: 460 trailing / 475 closing basis | Exit: 550 → 600 → 700 | Conditions: sugar theme | Data needed: daily OHLC | Testable: yes (track) | Claim: none | Clarity: medium
- **R12.5** Rule: Uttam Sugar breakout buy | Type: swing | Market: NSE stock | Timeframe: number not given | Entry: current breakout (price not given) | Stop: 389 | Exit: 430-435, 438 | Conditions: fresh breakout | Data needed: daily OHLC | Testable: yes (track) | Claim: none | Clarity: high
- **R12.6** Rule: Breakout above consolidation at 90 after 70→90 recovery; SL 83 (~7.8%) | Type: swing | Market: Indian stock (name not given) | Timeframe: number not given | Entry: close above 90 | Stop: 83 | Exit: number not given | Conditions: consolidation at 90 | Data needed: daily OHLC | Testable: yes (generic) | Claim: none | Clarity: medium
- **R12.7** Rule: Mankind Pharma short-term buy | Type: swing | Market: NSE stock | Timeframe: 3-4 days | Entry: current (price not given) | Stop: 2715 | Exit: 2850 | Conditions: breakout | Data needed: daily OHLC | Testable: yes (track) | Claim: none | Clarity: high
- **R12.8** Rule: Sugar sector theme on rising global sugar index | Type: investing | Market: Indian sugar stocks | Timeframe: months | Entry: number not given | Stop: number not given | Exit: number not given | Conditions: global sugar index rising | Data needed: ICE sugar #11 / global index, sugar stock prices | Testable: partly (correlation) | Claim: sugar prices to rise sharply | Clarity: low

C. Forecasts to track (date not given; use upload date)
- SBI 1220-1240 / SL 1080 (weeks); Balrampur 800-825 in 2-3 weeks; Dalmia 700 in 2-3 months; Uttam 438; likely-Avadh 980-990; Mankind 2850 in 3-4 days; unnamed 142/150 in 3 months; unnamed 40 by December.

D. Comment: Mostly tip-style calls; useful only as a tracking dataset for TV-expert hit rates. The sugar-sector clustering (4 sugar names same day) is notable. Several stock names are missing, which limits tracking.

---

### Video 13: Top 20 Stocks Picks LIVE | Stock Market | Top 20 Stocks | Business News | Anuj Singhal | CNBC Awaaz | LlZJgbWJNbQ
Useful: PARTLY

A. Key points
1. Sensex weekly expiry day (Thursday; date not given). Gift Nifty +150 points (~+0.5%).
2. Dollar index at 105; FII inflows keeping rupee stable.
3. InterGlobe Aviation the only stock "in red": ~3% down, ~5470; comfortable even at crude $96-100.
4. ICICI Bank relative outperformer near ATH trajectory.
5. Citi report on defence: HAL target 6175, BEL target 515 vs close 417.50 (~+23%); industry wants ~20% higher defence spend; exports rising.
6. Hospitals: capacity additions; "Vedanta" (likely Medanta/Global Health; transcript may be wrong) to double capacity by FY32; another chain adding 14,000+ beds.
7. Realty: Kozhikode premium project launch adds ~1.8 lakh sq ft saleable area (company name not clear).
8. A stock +20% in last 4 sessions on heavy volume; "Equism Capital" (as heard) bought 4 lakh shares.
9. API makers (Divi's, Laurus) exceptional moves.
10. Block/bulk: 10 lakh shares bought on BSE and 10 lakh on NSE at ₹207.50; stock closed at the same price (name not given).
11. Trent: broke a big falling trendline near ₹3100 (+~4% that day); now set to cross last September's highs.
12. Amrutanjan: long consolidation then +5-5.5% move with more-than-average volume.
13. Promoter selling around avg 395 in some stock (name not clear).
14. A company with 50% market share in phenol & acetone (likely Deepak Nitrite).
15. Cyient: $145M order from a European client. Tega Industries: Kolkata court order.

B. Rules
- **R13.1** Rule: Falling-trendline breakout followed by move toward prior-year (12-month) high → continuation long | Type: swing | Market: Indian stocks | Timeframe: daily/weekly | Entry: close above falling trendline (example Trent ~3100) or above prior-year high | Stop: number not given | Exit: number not given | Conditions: long falling trendline | Data needed: daily OHLC | Testable: partly (trendline algorithm needed) | Claim: none | Clarity: low
- **R13.2** Rule: Long consolidation + breakout day of ≥5% with above-average volume → buy | Type: swing | Market: Indian stocks | Timeframe: daily | Entry: next open after breakout day | Stop: number not given (TESTER ASSUMPTION breakout-day low) | Exit: number not given | Conditions: consolidation length not given (TESTER ASSUMPTION ≥40 days within 15% range); day move ≥5%; volume > 20-day avg | Data needed: daily OHLCV | Testable: yes | Claim: none | Clarity: medium
- **R13.3** Rule: Large block/bulk buys on both exchanges at the closing price = positive signal | Type: swing | Market: Indian stocks | Timeframe: days-weeks | Entry: next day | Stop: number not given | Exit: number not given | Conditions: equal-size buys on BSE+NSE at close price | Data needed: NSE/BSE bulk & block deal files | Testable: yes (event study) | Claim: none | Clarity: low
- **R13.4** Rule: Large export order win (e.g. $145M for Cyient) → gap-up momentum | Type: intraday | Market: Indian stocks | Timeframe: 1 day | Entry: number not given | Stop: number not given | Exit: number not given | Conditions: order size vs revenue (threshold not given) | Data needed: corporate announcements, intraday data | Testable: partly | Claim: none | Clarity: low

C. Forecasts to track (date not given)
- BEL 515 (Citi), HAL 6175 (Citi).
- Trent to cross last September's highs.
- Medanta (as heard "Vedanta") capacity double by FY32.

D. Comment: News-driven list; only R13.2 is mechanically testable. Weakness: no stops/targets for almost any name, and several company names are unclear.

---

### Video 14: NSE पर Option Chain कैसे देखें? कहाँ हो रही है CALL और PUT Buying? | Live OI Analysis | YT TRADERS | MOaOXDHDUjE
Useful: NO. Only website navigation (NSE → Market Data → option chain); explanations of call/put writers deferred to "next video".

---

### Video 15: GOLD AT A 1-YEAR LOW: THE CENTRAL BANK SIGNAL INVESTORS CAN'T IGNORE ! | AG & AU Explained | OKhEkzSKGkI
Useful: PARTLY

A. Key points
1. Central-bank gold buying up 42% YoY, far above the 5-year quarterly average of 227 tons.
2. 12 Nov: gold fell ~3% in one session while oil rose.
3. Opportunity cost: 10y US Treasury ~5% (₹/$1M → $50,000/yr) vs gold yielding zero.
4. Headwinds listed: yields near 5%, strong dollar, inflation triggering rate hikes, forced sellers raising cash after tech sell-off.
5. Poland: target 700 tons and ~30% of reserves (set in January); this is a portfolio-weight target, not a price view (so buying is price-insensitive).
6. Only 120 of 321 tons of Q3 central-bank buying was officially disclosed (≈201 tons unreported).
7. Global bar & coin demand -19%, despite China's record buying.
8. ETF gold is weak hands ("one phone call from the exit").
9. Price ~$3,770, near 1-year low, about one-third below January's record. "675 tons" mentioned (context unclear; transcript may be wrong).
10. Ask: if gold falls another 10%, does your plan change? (allocation discipline).

B. Rules
- **R15.1** Rule: When 10y US yield is near/above 5% and the dollar is strong, expect gold to underperform (high opportunity cost) | Type: macro | Market: gold (Comex/MCX/Gold ETFs) | Timeframe: months | Entry: reduce/avoid gold when 10y ≥5% (threshold from video) | Stop: n/a | Exit: re-enter when yields fall (level not given) | Conditions: DXY strong (level not given) | Data needed: US 10y yield, DXY, gold price | Testable: yes | Claim: yields drive gold weakness now | Clarity: medium
- **R15.2** Rule: Central-bank demand as a floor: when official buying is far above its 5-year quarterly average (e.g. +42% YoY vs 227 t avg) while price falls, treat dips as accumulation zones | Type: investing | Market: gold | Timeframe: 6-24 months | Entry: on dips near 1-year low (size not given) | Stop: number not given | Exit: number not given | Conditions: quarterly CB buying > 227 t | Data needed: WGC quarterly demand data, gold price | Testable: partly (quarterly data, few observations) | Claim: weight-based buying is price-insensitive | Clarity: medium
- **R15.3** Rule: Rebalancing discipline: hold a fixed gold allocation; add on 10% declines instead of exiting | Type: investing | Market: gold | Timeframe: long term | Entry: add after each -10% move (implied) | Stop: none | Exit: rebalance (frequency not given) | Conditions: target weight not given | Data needed: gold price | Testable: yes | Claim: none | Clarity: medium

C. Forecasts to track
- Poland reaching 700 tons / ~30% reserve weight.
- Hidden (unreported) CB buying continuing: watch WGC Q4 2026 report (Jan-Feb 2027).

D. Comment: The "weight-based not price-based" point about central-bank buying is the key insight; plus the reported-vs-unreported gap (120 of 321 t). Weakness: price at a 1-year low suggests CB buying has not been a short-term floor, so R15.2 needs long horizons.

---

### Video 16: Best Diwali Stock Picks: Which Stocks Could Deliver Big Returns? | Muhurat Trading Strategy | CNBC Awaaz. | P_ktbUjn0C0
Useful: YES

A. Key points
1. Hindalco ~957: SL 940, target 1000; "classical reverse % pattern" (likely inverse head & shoulders; transcript may be wrong) from lower levels.
2. Bajaj Auto ~10,900, target 13,000 (long-term): budget-relief consumption theme after a poor-monsoon year; two-wheelers react first. Facts cited: 48% share of two-wheeler exports; Chetak 10 lakh on roads, 23% EV share, double-digit profitability; CNG passenger 3W 90% share, cargo 50%; shift to 125cc+ premium; "Q2 FY37" record quarter (transcript may be wrong, likely FY27).
3. Kalyan Jewellers: OI +~11% with price +5.2% = long build-up; close ~592; buy on a ₹2-5 dip; SL 580; target 620-640.
4. HDFC Life: clear breakout Friday at upper Bollinger Band, multi-week high above last 7-8 weeks' highs, closed at day high, from a beaten-down sector; SL 550; targets 580-600.
5. Tata Steel: bottom formed, higher tops/higher bottoms, last close above 200 MA; buy at current levels with SL 182; targets 194 (spoken "1994"). Option: 185 call closed ₹5.65; SL ₹3; target ₹12.

B. Rules
- **R16.1** Rule: Long build-up buy-on-dip: stock with OI +≥10% and price +≥5% on the day → buy on small dip below close, SL ~2% below close, target +5-8% | Type: swing | Market: NSE F&O stocks | Timeframe: swing (days, exact not given) | Entry: close − ₹2-5 (~0.3-0.8%) | Stop: 580 on 592 close (~2%) | Exit: 620-640 (+5-8%) | Conditions: OI change ≥ ~11%, price ≥ ~5% (from example) | Data needed: daily OHLC, F&O OI | Testable: yes | Claim: none | Clarity: high
- **R16.2** Rule: Close at day high above upper Bollinger Band and above the last 7-8 weeks' highs in a beaten-down sector → buy | Type: swing | Market: Indian stocks | Timeframe: swing | Entry: next day | Stop: 550 (distance % not computable: entry price not given) | Exit: 580-600 | Conditions: BB settings not given (TESTER ASSUMPTION 20,2); 35-40 day high; close ≈ day high; sector 52-week performance negative | Data needed: daily OHLC, sector index | Testable: yes | Claim: none | Clarity: medium
- **R16.3** Rule: Close above 200-DMA + higher highs/higher lows after a bottom → buy, tight SL | Type: swing | Market: Indian stocks | Timeframe: swing | Entry: current after 200-DMA close | Stop: 182 | Exit: 194 | Conditions: HH/HL structure | Data needed: daily OHLC | Testable: yes | Claim: recovery to continue | Clarity: high
- **R16.4** Rule: Option version of a cash call: buy near-ATM call; SL ≈ 50% of premium; target ≈ 2× premium (185 CE: 5.65 → SL 3, target 12) | Type: options | Market: NSE stock options | Timeframe: swing (expiry not given) | Entry: ~5.65 | Stop: 3 | Exit: 12 | Conditions: underlying cash setup valid (R16.3) | Data needed: option premiums history | Testable: yes (premium-based SL/TP) | Claim: none | Clarity: high
- **R16.5** Rule: Hindalco reversal-pattern buy | Type: swing | Market: NSE stock | Timeframe: swing (from Muhurat) | Entry: ~957 | Stop: 940 (~1.8%) | Exit: 1000 (~4.5%) | Conditions: inverse H&S (as interpreted) | Data needed: daily OHLC | Testable: yes (track) | Claim: none | Clarity: high

C. Forecasts to track (around Diwali/Muhurat 2026; exact date not given)
- Hindalco 1000 (SL 940); Bajaj Auto 13,000 (no SL, long-term); Kalyan Jewellers 620-640 (SL 580); HDFC Life 580-600 (SL 550); Tata Steel 194 (SL 182); Tata Steel 185 CE ₹12 (SL ₹3).
- Budget (Feb 2027) consumption relief → two-wheelers react first.

D. Comment: R16.1 (OI + price long build-up with exact thresholds) and R16.4 (premium SL 50% / target 2×) are cleanly testable. Weakness: Muhurat-session picks are event-sentiment trades; check hit rates over 2-4 weeks, not months.

---

### Video 17: Top 20 Stocks Picks LIVE | Stock Market | Top 20 Stocks | Business News | Anuj Singhal | CNBC Awaaz | Pw_GRLoN-EE
Useful: PARTLY

A. Key points
1. Monthly expiry day (date not given). Gift Nifty ~-1%; gap-down of 175-200 points expected; US bond yield 5.11%.
2. PB Fintech (Policybazaar): +4.5% with big breakout the previous day, then fell 4.5% ("today's big accident"); regulatory news on insurance commissions implied.
3. Insurer expense-of-management (commission) cited: one ~18% on first-year retail commissions; another ~25% (said highest in industry).
4. Bancassurance dependence: one insurer's bancassurance income ~79% of PBT in FY26; Bandhan Bank's ~31% of PBT. Bandhan up >10% in 4 days (+4% yesterday) → "off-high" action expected.
5. Exide: subsidiary Exide Energy Solutions' 6 GWh Li-ion cell plant in Bengaluru update (after long capital infusions).
6. Other numbers: SL 1290 (stock not clear); target 825 (stock not clear); earnings CAGR 16-19% expected to FY29; promoters 81% holding.
7. Promoter (Bina Kishore Chhabria) sold 55 lakh shares at 650 to meet minimum public shareholding norms (company not named in transcript).
8. Texmaco Infra: promoter entity Zuari Industries bought 1.28 cr shares; stock +7-8% previous day, mood negative today.

B. Rules
- **R17.1** Rule: Regulatory hit on insurance commissions/bancassurance: short/avoid names with highest bancassurance share of PBT (e.g. 79%, 31%) and highest EOM (~25%) | Type: swing | Market: Indian insurers, banks, insurance distributors | Timeframe: days | Entry: on regulatory news day (trigger not given) | Stop: 1290 mentioned for one name (unclear which) | Exit: number not given | Conditions: bancassurance % of PBT, EOM % | Data needed: company disclosures, prices | Testable: partly (event study) | Claim: these fall most | Clarity: low
- **R17.2** Rule: Promoter stake sale to meet minimum public shareholding = short-term supply overhang (negative) | Type: swing | Market: Indian stocks | Timeframe: days-weeks | Entry: short/avoid after sale (trigger not given) | Stop: number not given | Exit: number not given | Conditions: MPS-driven sale | Data needed: bulk/block deals, announcements | Testable: yes (event study) | Claim: stock fell 2% | Clarity: low
- **R17.3** Rule: Fade after big short-term run (Bandhan +10% in 4 days) on a gap-down day | Type: intraday | Market: NSE F&O stocks | Timeframe: intraday | Entry: short on gap-down open (implied) | Stop: number not given | Exit: number not given | Conditions: ≥10% gain in 4 sessions; market gap-down ≥0.7% | Data needed: daily OHLC, Gift Nifty | Testable: yes | Claim: off-high action | Clarity: low

C. Forecasts to track (date not given)
- Earnings CAGR 16-19% to FY29 for the stock with 81% promoter holding (name not clear).
- Exide Energy 6 GWh plant commissioning (links to Video 9).

D. Comment: The bancassurance-share-of-PBT exposure metric is a neat way to rank regulatory risk. Weakness: the transcript lost most stock names, so stops/targets cannot be tied to stocks.

---

### Video 18: What Happened Wrong with Vishwaguru India? | Stock Market & Economy Crash | Pushkar Raj Thakur: Stock Market Educator | RDDmL1LpZTI
Useful: PARTLY (cost inputs and market-comparison claims only; rest is opinion and exchange promotion, excluded)

A. Key points
1. LTCG on equity now 12.5% (was 10%).
2. STT on equity futures raised from 0.02% to 0.05% (as heard; verify).
3. Nifty ~-9.9% (~-10%) over 1 year (as of video date).
4. Claims of other markets' returns: Pakistan 167%, Israel 639% (2 years, as heard; looks too high, transcript may be wrong), another market 91% in USD since 2024; international ETFs (Mirae NYSE FANG / Motilal Nasdaq Q50 style) +14% on the day (as heard).
5. Suggests international diversification via Nasdaq Q50 ETF (generic).

B. Rules
- **R18.1** Rule: Use updated Indian cost inputs in all backtests: futures STT 0.05% (sell side), LTCG 12.5% for >1-year holdings | Type: other | Market: Indian equities/F&O | Timeframe: n/a | Entry: n/a | Stop: n/a | Exit: n/a | Conditions: verify current rates | Data needed: tax/STT schedule | Testable: yes (as cost model) | Claim: STT 0.02%→0.05% | Clarity: high

C. Forecasts to track: none.

D. Comment: The STT jump to 0.05% materially hurts high-frequency futures strategies, so it matters for every intraday rule in this packet. Return claims for other countries look exaggerated or mis-transcribed.

---

### Video 19: GOLD PRICES FELL, BUT CENTRAL BANKS KEPT BUYING: HERE'S WHAT STANDS OUT | Kevin Warsh Explains | Warsh Metals Insider | S48utHOmnuI
Useful: PARTLY

Credibility note: the channel uses a real public figure's name ("Kevin Warsh") and runs a "50% off, last day" product offer; treat as unverified. The ECB/WGC figures it cites are checkable.

A. Key points
1. April-June 2026: gold's worst quarter since 2013, ~-16%.
2. Central-bank buying 62-74% higher than the same quarter a year earlier (depending on comparison).
3. ECB June 2026 report: gold = 27% of global CB reserves at end-2025 (from 20% a year earlier); US Treasuries 25% → 22%; euro 15% flat; dollar assets overall 42%.
4. CBs hold ~36,000 tons vs ~38,000-ton Bretton Woods-era peak.
5. Poland Q2: +51 tons to 632 tons; target 700 tons.
6. Turkey: +~220 tons since 2022; sold/loaned ~130 tons in early 2026 after the Iran war outbreak; selling slowed by Q2.
7. WGC survey: 89% of CBs expect global official gold holdings to rise over next 12 months; ~3/4 expect lower USD asset holdings in 5 years.
8. Watch list: Poland → 700 t, China's buying streak, Russia's selling pace (fiscal pressure).

B. Rules
- **R19.1** Rule: Track CB gold share of reserves (27% vs 22% UST) as structural de-dollarisation signal; overweight gold when share rising year-on-year | Type: macro | Market: gold | Timeframe: years | Entry: yearly rise in gold share (threshold not given) | Stop: n/a | Exit: n/a | Conditions: ECB/IMF COFER data | Data needed: ECB report, IMF COFER, WGC | Testable: partly (annual data) | Claim: trend continues | Clarity: medium
- **R19.2** Rule: Watch forced sellers (Turkey ~130 t in war, Russia fiscal) as short-term supply that can override CB buying | Type: macro | Market: gold | Timeframe: quarters | Entry: n/a | Stop: n/a | Exit: n/a | Conditions: geopolitical/fiscal stress in holder countries | Data needed: WGC CB data | Testable: partly | Claim: none | Clarity: low

C. Forecasts to track
- 89% of CBs expect official holdings up over next 12 months (from survey date, mid-2026 → mid-2027).
- ~75% of CBs expect lower USD holdings in 5 years (~2031).
- Poland 632 → 700 tons.

D. Comment: Good, specific reserve-composition numbers that complement Video 15 (Poland target, CB demand). Weakness: structural data is annual/quarterly, so it can't time trades; and the -16% quarter shows CB buying didn't stop drawdowns.

---

### Video 20: EMA special Trading Strategy for Beginners | @HOLDwithPriyank | Bazaar Ke Mahir | BKM | SjfS_hQCbgc
Useful: YES

A. Key points
1. Indicator: single 21-period EMA (default 9 replaced by 21) used as dynamic support/resistance.
2. Timeframe: 5-min preferred (1-2 setups/day; 15-min gives 0-1; 1-min 2-3), but said to work on 1m-1D. Market open ~6 hours/day (as stated).
3. Continuation strategy (not reversal).
4. Short setup: a candle closes below the 21 EMA (bearish close) → watch the next 3 candles. One of them must be an opposite (bullish/green) candle whose close stays below the EMA. If it closes back above the EMA, setup cancelled.
5. Entry: sell stop at the low of that green pullback candle; enter immediately when the low breaks (don't wait for candle close).
6. Stop: the high of the setup (highest high among the pullback candles).
7. Target: minimum 1.5R.
8. Long setup is the mirror: bullish close above 21 EMA → within next 3 candles a red candle that closes above the EMA → buy stop at its high; stop at swing low; target ≥1.5R.
9. Looking at a 4th candle is possible but lowers target hit rate (speaker's claim).
10. "Bonus conditions" mentioned but cut from transcript.
11. Note: says SEBI rules stop educators using the latest 3 months of data, so demos use older data.

B. Rules
- **R20.1** Rule: 21-EMA pullback continuation SHORT | Type: intraday | Market: Nifty/stocks/crypto | Timeframe: 5 min | Entry: (1) candle closes below 21 EMA; (2) within next 3 candles a bullish candle closes still below 21 EMA; (3) sell stop at that bullish candle's low, fill intrabar | Stop: highest high of the setup (pullback high) | Exit: target 1.5R (minimum) | Conditions: cancel if any pullback candle closes above EMA; order validity after trigger not given (TESTER ASSUMPTION 3 candles); square-off time not given | Data needed: 5-min OHLC | Testable: yes | Claim: 1-2 setups/day; 4th-candle entries have lower hit rate | Clarity: high
- **R20.2** Rule: 21-EMA pullback continuation LONG (mirror) | Type: intraday | Market: Nifty/stocks/crypto | Timeframe: 5 min | Entry: candle closes above 21 EMA; within next 3 candles a bearish candle closes still above EMA; buy stop at its high | Stop: swing low of setup | Exit: 1.5R minimum | Conditions: cancel if pullback closes below EMA | Data needed: 5-min OHLC | Testable: yes | Claim: as R20.1 | Clarity: high

C. Forecasts to track: none.

D. Comment: The most mechanically complete rule set in the packet, codeable almost as stated. Weakness: no trend or volatility filter (whipsaws around a flat EMA), and the cut "bonus conditions" may matter; test adding an EMA-slope filter and a no-trade window before 9:30.

---

### Video 21: Best Investing Strategy: निवेश की 3 बड़ी रणनीतियों पर महामुकाबला! क्या है 4 दिग्गजों की राय? | CNBC Awaaz. | TbrdzBJwYDI
Useful: PARTLY

A. Key points
1. India acted as an "AI hedge" globally (underweight AI trade).
2. Top-500 companies: 29% PAT growth (latest quarter, as heard).
3. FII inflow ₹1,35,000 cr in 25 days, first time in history, after heavy shorts/negativity; sentiment and flows turned in 40 days.
4. Banks/financials: credit growth jumped from ~10-13% to 19% in the last 6-8 months; $135 bn FCNR inflows (as heard); valuations attractive for 1-1.5 years; large banks ~20-25% of index; outperformance expected to continue.
5. IT services: contrarian pick; markets mean-revert as the global tech trade unwinds.
6. Consumption: weak monsoon is a drag, offset by 8th Pay Commission likely from April 2027.
7. Small caps: last reported quarter profit +34%.
8. Style-agnostic: buy good business at good price regardless of market-cap bucket.
9. Platform companies (Nykaa etc.) taking market cap from conventional players.
10. Water as the next 10-20 year theme (water chemicals, infrastructure, recycling).
11. Europe still 15-20% of world manufacturing.
12. Expect 30-40% of Indian investor corpus to go abroad (no timeframe).

B. Rules
- **R21.1** Rule: Overweight banks when system credit growth accelerates sharply (10-13% → 19%) while valuations are below history | Type: investing | Market: Indian banks / Bank Nifty | Timeframe: 6-18 months | Entry: credit growth acceleration (threshold not given; example +6 pts to 19%) | Stop: number not given | Exit: number not given | Conditions: P/B below historical average (implied) | Data needed: RBI credit growth (fortnightly), bank P/B, Bank Nifty | Testable: yes | Claim: outperformance continues | Clarity: medium
- **R21.2** Rule: Contrarian IT: buy Indian IT services when the global AI/tech trade unwinds (mean reversion) | Type: investing | Market: Nifty IT | Timeframe: months | Entry: Nasdaq/AI basket drawdown (size not given) | Stop: number not given | Exit: number not given | Conditions: IT underowned | Data needed: Nifty IT, Nasdaq | Testable: partly | Claim: mean reversion | Clarity: low
- **R21.3** Rule: Pay Commission consumption trade: position in consumer names ahead of 8th Pay Commission (expected April 2027) | Type: investing | Market: Indian FMCG/discretionary | Timeframe: to April 2027+ | Entry: number not given | Stop: number not given | Exit: number not given | Conditions: implementation date | Data needed: past Pay Commission dates (6th, 7th), consumer index | Testable: partly (2 past events) | Claim: offsets weak monsoon | Clarity: low
- **R21.4** Rule: Water theme (chemicals, infra, recycling) for 10-20 years | Type: investing | Market: global/Indian | Timeframe: 10-20 years | Entry: number not given | Stop: n/a | Exit: n/a | Conditions: none | Data needed: water-company universe | Testable: no (too long) | Claim: next wars over water | Clarity: low

C. Forecasts to track
- 8th Pay Commission from April 2027.
- Bank outperformance continues (from video date, ~late 2026).
- 30-40% of Indian corpus going abroad (no date).
- Water as major theme over next 10-20 years.

D. Comment: Credit-growth-acceleration → bank overweight is a clean macro rule with monthly data. Weakness: debate format, many opinions without entry/exit; FII "₹1.35 lakh cr in 25 days" should be verified.

---

### Video 22: Options Trading | Pro Tips by Experts | Intraday | Stocks to Buy | Anuj Singhal | CNBC Awaaz. | UfBGGrmxZLE
Useful: YES

A. Key points
1. Coforge 2100 call, monthly expiry, ~89.50 (spoken "8950"); SL 75; target 125. Reason: short covering in midcap IT. Nifty IT 32,851, rebuilding after intraday collapse.
2. Aurobindo Pharma 1900 call (strike looks too high vs stock price; transcript may be wrong) at premium 44; SL 36; target 56-60. Stock at day high, good structure.
3. HCL Tech ~1435, at day high, no weakness; buy 1420 ITM call ~50; SL 40; target 70 initially, room to 85.

B. Rules
- **R22.1** Rule: Intraday stock-option buy when stock trades at day high with sector short covering: buy slightly ITM/ATM monthly call; SL ~16-20% of premium; target +40% (extended +70%) | Type: options | Market: NSE stock options | Timeframe: intraday | Entry: stock at/near day high, sector index recovering (trigger time not given) | Stop: premium −16-20% | Exit: premium +27-40% first, up to +70% | Conditions: monthly expiry; strike ≤1 strike ITM | Data needed: intraday stock + option premium data | Testable: yes (needs option tick/minute data) | Claim: none | Clarity: medium
- **R22.2** Rule: Coforge 2100 CE | Type: options | Market: NSE | Timeframe: intraday/short | Entry: ~89.50 | Stop: 75 | Exit: 125 | Conditions: midcap IT short covering | Data needed: option data | Testable: yes (track) | Claim: none | Clarity: high
- **R22.3** Rule: Aurobindo Pharma CE (strike 1900 as heard) | Type: options | Market: NSE | Timeframe: intraday | Entry: 44 | Stop: 36 | Exit: 56-60 | Conditions: day high | Data needed: option data | Testable: partly (strike doubtful) | Claim: none | Clarity: medium
- **R22.4** Rule: HCL Tech 1420 CE | Type: options | Market: NSE | Timeframe: intraday | Entry: ~50 (spot ~1435) | Stop: 40 | Exit: 70, then 85 | Conditions: stock at day high | Data needed: option data | Testable: yes (track) | Claim: none | Clarity: high

C. Forecasts to track (date not given): Coforge 2100 CE 125; Aurobindo CE 56-60; HCL Tech 1420 CE 70/85.

D. Comment: Consistent premium risk template across 3 experts (SL ~16-20%, target ~40%) which can be tested as a generic "day-high momentum option buy". Weakness: entry timing and expiry days-to-go not given; theta and IV crush not addressed.

---

### Video 23: Apollo Hospital, Oswal Pumps me Tezi? | VLA Ambala & Experts Top Picks | Technical Edit | _kfIIQNErxA
Useful: YES

A. Key points
1. Max Healthcare +3.5%, new intraday high: targets 1125, then 1160; SL 1000; buy & hold, fresh buying allowed.
2. Oswal Pumps ~230-231.5 (+6.25-6.5%): SL 218; targets 240-245.
3. Shakti Pumps +12-13% on order update near long-term support: wait for pullback to 375-380 for entry; 1-year target 500.
4. Anthem Biosciences: earlier reco at 830; buy with SL 960; final target 1200.
5. Unnamed stock ~2900-2918 (+9%): fell 49% in 91 days; 10-week MA at 3096; volume +656% (1.9M). Speaker doesn't play bounce trades, but if you do: SL 2850, exit at 3096 (10-week MA). Not a buy recommendation.
6. Prime Focus +3-3.25%.
7. Unnamed stock ~240 (+3.5%): no short-term setup; long-term support 200-210 where a new up-cycle may start after price and time correction.
8. Fineotex Chemical (FCL): SL below previous swing 41; targets 52-55. Anchor noted risk-reward looks poor; expert says the setup's stop is 41.
9. Urban Company: trailing SL 170 for existing holders; no fresh buying.
10. Apollo Hospitals: consolidating despite weak market; after a sharp move, 4-5 days of very shallow-volume consolidation; today breaching last 3 days' high. Heavy put writing at 9200; put spread 9200/9000 (put debit) seen.
11. Apollo 9200 CE: entry 295; SL 235; targets 360 and 410 (460 corrected to 360). Cash (1-day view): SL 9080; targets 9320/9350 (both said) and 9520.
12. Netweb Technologies: falling-channel breakout almost done; 10 & 20 DMA and 10 & 30 week MA all surpassed at 4336; SL 4300 closing basis. Reports with "16-17" targets (unclear).
13. Don't buy every green candle (stops trigger more).
14. Unnamed stock ~100: investor buy, SL 90 (~10%), targets 115-125.

B. Rules
- **R23.1** Rule: Low-volume consolidation breakout: after a sharp move, 4-5 days of shallow-volume consolidation, buy when price breaks the last 3 days' high | Type: swing | Market: Indian stocks | Timeframe: 1 day to positional | Entry: break of 3-day high | Stop: below consolidation low (cash example 9080) | Exit: +~1.4-3.4% (9320/9520 on ~9200) | Conditions: 4-5 day consolidation; volumes below prior average (threshold not given; TESTER ASSUMPTION <70% of 20-day avg); put writing at nearby strike | Data needed: daily OHLCV, option OI | Testable: yes | Claim: none | Clarity: high
- **R23.2** Rule: Option overlay on R23.1: buy ATM call; SL ~20% of premium (295→235); targets +22% and +39% (360, 410) | Type: options | Market: NSE stock options | Timeframe: short-term | Entry: 295 | Stop: 235 | Exit: 360 / 410 | Conditions: R23.1 valid; 9200/9000 put spread visible | Data needed: option premiums | Testable: yes | Claim: none | Clarity: high
- **R23.3** Rule: Dead-cat bounce rule: after ≥49% fall in ~91 days, a +9% day with volume +656%: if trading the bounce, exit at the 10-week MA, SL just below the bounce-day area (~2% below) | Type: swing | Market: Indian stocks | Timeframe: days-weeks | Entry: on spike day (~2900) | Stop: 2850 | Exit: 10-week MA (3096) | Conditions: drawdown ≥49% in ≤91 days; volume ≥6× normal | Data needed: daily + weekly OHLCV | Testable: yes | Claim: speaker avoids these trades | Clarity: high
- **R23.4** Rule: Multi-MA reclaim after falling channel: close above 10-DMA, 20-DMA, 10-week and 30-week MA → long; SL on closing basis just below (4300 vs 4336, ~0.8%) | Type: swing | Market: Indian stocks | Timeframe: daily/weekly | Entry: close above all four MAs and channel | Stop: 4300 closing basis | Exit: number not given | Conditions: falling channel breakout | Data needed: daily OHLC | Testable: yes | Claim: none | Clarity: medium
- **R23.5** Rule: After a news-driven 12-13% spike near long-term support, wait for a pullback (375-380) rather than chasing; 1-year target 500 | Type: positional | Market: Indian stocks | Timeframe: 1 year | Entry: 375-380 | Stop: number not given | Exit: 500 | Conditions: order-news spike | Data needed: daily OHLC | Testable: partly | Claim: pullback will come | Clarity: medium
- **R23.6** Rule: Swing buys: Max Healthcare (SL 1000, T 1125/1160), Oswal Pumps (SL 218, T 240-245), Anthem Biosciences (SL 960, T 1200), Fineotex (SL 41, T 52-55), unnamed ~100 (SL 90, T 115-125); Urban Company hold with trailing SL 170 | Type: swing | Market: NSE stocks | Timeframe: varies (not given) | Entry: current prices | Stop: as listed | Exit: as listed | Conditions: momentum/new highs | Data needed: daily OHLC | Testable: yes (track) | Claim: none | Clarity: high

C. Forecasts to track (date not given; use upload date)
- Apollo Hospitals cash 9320/9350 and 9520 (SL 9080, 1-day view); 9200 CE 360/410 (SL 235, entry 295).
- Max Healthcare 1125/1160 (SL 1000); Oswal Pumps 240-245 (SL 218); Shakti Pumps 500 in 1 year; Anthem Biosciences 1200 (SL 960); Fineotex 52-55 (SL 41); unnamed ~100 → 115-125 (SL 90).

D. Comment: R23.1 (quiet-volume consolidation → 3-day-high break) and R23.3 (bounce exit at 10-week MA after a 49% fall) are specific and codeable. Weakness: Apollo cash targets were stated two ways (9320 and 9350), and Fineotex's risk-reward looks weak as the anchor noted.

---

## 1. Top 10 most promising rules

1. **R20.1/R20.2 (21-EMA pullback continuation, 5 min)**: fully specified entry, stop, 1.5R target and cancel condition; can be coded today.
2. **R11.1 (FII put-short vs call-short ratio → support strike)**: uses public NSE participant OI; a 2:1 ratio with a defined strike gives a testable bias.
3. **R3.1 (3-touch breakout + volume > 1-month average)**: two hard numeric filters on daily data; easy large-sample test.
4. **R16.1 (long build-up: OI ≥~10% and price ≥~5%, buy small dip, ~2% SL, +5-8% target)**: exact numbers from one example; generalises across all F&O stocks.
5. **R23.1 (4-5 day low-volume consolidation → 3-day-high break)**: clean, objective volatility-contraction breakout.
6. **R8.3 + R8.6 (no shorts above 10-DEMA; 10-DEMA breach → put-writer zone)**: simple regime filter plus OI-based support, both testable on Nifty history.
7. **R11.2 (event days: wait 30-45 min, long only above R1)**: clear timing rule for RBI/Fed days; small but useful sample.
8. **R8.5 (9:15-9:30 sector-theme persistence)**: tests whether the first 15 minutes' leading sector keeps leading; strong if true.
9. **R16.4 / R22.1 / R23.2 (premium-based option SL/target templates)**: three experts converge on ~20% premium SL with +40% target (or 50% SL / 2× target); test which template survives theta.
10. **R10.1 + R10.4 (ROE >15% across 10y/5y/3y/1y; promoter warrant event study)**: concrete fundamental screen plus an unusual insider-confidence signal.

## 2. CSV

```csv
packet,video_id,title,rule,type,market,timeframe,entry,stop,exit,conditions,data_needed,testable,claim,clarity
Packet_2026-12-07_04,3Kr9aF66gd0,"Price-Volume Breakout Strategy Explained | Zero to Hero REVISION | D K Sinha","R3.1: Long breakout from resistance with >=3 prior touches and breakout volume > 1-month average",swing,"Indian stocks/indices","daily (zones daily/weekly)","daily close above resistance OR limit buy at resistance after breakout","below most recent swing low of zone","target >=2R set before entry","touch tolerance not given; vol > 20-day avg; uptrend (definition not given)","daily OHLCV",yes,"none",medium
Packet_2026-12-07_04,3Kr9aF66gd0,"Price-Volume Breakout Strategy Explained | Zero to Hero REVISION | D K Sinha","R3.2: Short breakdown from support with >=3 touches and volume > 1-month average",swing,"Indian stocks/F&O",daily,"close below support OR limit sell at support","above most recent swing high of zone",">=2R","mirror of R3.1; downtrend","daily OHLCV",yes,"none",medium
Packet_2026-12-07_04,3Kr9aF66gd0,"Price-Volume Breakout Strategy Explained | Zero to Hero REVISION | D K Sinha","R3.3: Skip breakouts where candle volume is not above look-back average",swing,any,daily,"none","n/a","n/a","breakout vol <= 20-day avg -> no trade","daily OHLCV",yes,"none",high
Packet_2026-12-07_04,3Kr9aF66gd0,"Price-Volume Breakout Strategy Explained | Zero to Hero REVISION | D K Sinha","R3.4: Position size = capital x 1-2% / (entry - stop)",other,any,any,"n/a","n/a","n/a","1-2% may be Gemini's example","trade list",yes,"none",medium
Packet_2026-12-07_04,3Kr9aF66gd0,"Price-Volume Breakout Strategy Explained | Zero to Hero REVISION | D K Sinha","R3.5: Mark zones on daily/weekly chart and execute breakouts intraday",intraday,"Indian stocks","zones D/W; entry intraday (candle size not given)","intraday break of HTF zone","swing beyond zone",">=2R or square-off (time not given)",">=3 touches on HTF","daily + intraday OHLCV",partly,"none",low
Packet_2026-12-07_04,3nTt2XcBz5Q,"Strait of Hormuz Tension: How Did the US F-16 Go Down? Ajay Bagga on the Market Impact","R4.1: Before major macro events (Fed Wed, US funding deadline 11 Dec) expect low volume; avoid fresh directional positions",macro,"Nifty/BankNifty","days before event","none (post-event trigger not given)","n/a","n/a","event within the week","event calendar, daily volume, India VIX",partly,"volume will be low",low
Packet_2026-12-07_04,4KP6oxrqpgg,"Master Super Trend Indicator Trading Strategy | Perfect Entry & Exit Setup.","R5.1: Long on Supertrend red->green flip confirmed by bullish candle and retest of breakout level",intraday,"Indian stocks/indices","5-15 min","bullish candle holding retest after flip","few ticks below confirmation candle low (number not given)","Supertrend flips green->red","ATR period/multiplier not given (assume 10,3); square-off time not given","intraday OHLC",yes,"fewer false signals than raw Supertrend",medium
Packet_2026-12-07_04,4KP6oxrqpgg,"Master Super Trend Indicator Trading Strategy | Perfect Entry & Exit Setup.","R5.2: Short on Supertrend green->red flip confirmed by bearish candle and retest",intraday,"Indian stocks/indices","5-15 min","bearish candle after flip and retest","few ticks above confirmation candle high","Supertrend flips red->green","as R5.1","intraday OHLC",yes,"as R5.1",medium
Packet_2026-12-07_04,4KP6oxrqpgg,"Master Super Trend Indicator Trading Strategy | Perfect Entry & Exit Setup.","R5.3: Skip Supertrend signals in sideways markets",intraday,any,"5-15 min","none when sideways","n/a","n/a","sideways not quantified (assume >=3 flips in 30 bars or ADX<20)","intraday OHLC",partly,"reduces fake signals",low
Packet_2026-12-07_04,4KP6oxrqpgg,"Master Super Trend Indicator Trading Strategy | Perfect Entry & Exit Setup.","R5.4: Trendline break + candle confirmation as trigger; Supertrend flip as exit",intraday,any,"5-15 min","trendline break + bullish/bearish candle","beyond breakout candle high/low","Supertrend flip","trendline method not specified","intraday OHLC",partly,"none",low
Packet_2026-12-07_04,4WWOunUyeCQ,"Top Money Making Stocks | 4 Ka Chauka Picks","R6.1: Buy call when underlying regains 10-DMA with 20-DMA holding (Tech Mahindra 920 CE)",options,"Indian stock options","swing (expiry not given)","close back above 10-DMA and above 20-DMA (premium not given)","premium below 22","premium 50","strike 920 looks wrong (transcript may be wrong)","daily OHLC, option premiums",partly,"none",medium
Packet_2026-12-07_04,4WWOunUyeCQ,"Top Money Making Stocks | 4 Ka Chauka Picks","R6.2: Mankind Pharma consolidation breakout on daily/weekly/monthly charts",swing,"NSE stock","D/W/M","above consolidation (support 2705)","below 2705 (Gemini inference)","2840","breakout on D, W and M","daily OHLC",yes,"none",medium
Packet_2026-12-07_04,4WWOunUyeCQ,"Top Money Making Stocks | 4 Ka Chauka Picks","R6.3: Cohance Lifesciences reversal buy near 520",swing,"NSE stock","1 month","~520","480-485","625-650","reversal pattern not specified","daily OHLC",yes,"100-120 upside in 1 month",medium
Packet_2026-12-07_04,4WWOunUyeCQ,"Top Money Making Stocks | 4 Ka Chauka Picks","R6.4: Minda Corp positional buy",positional,"NSE stock","1.5-2 years","number not given","number not given","+15-20%","auto-ancillary OEM growth","daily prices",partly,"15-20% upside",low
Packet_2026-12-07_04,4hi7Tik-oUY,"Sharp Buying And Selling Zone - Chart Reading","R7.1: Limit entry on touch of S/R touched 2-3+ times across timeframes",intraday,"Indian stocks/indices","15 min entry, 1H level","limit at level on touch","just beyond level (distance not given)","next S/R level","level touched >=2-3 times on multiple TFs","15m and 1H OHLC",yes,"sharp reversal zones",medium
Packet_2026-12-07_04,4hi7Tik-oUY,"Sharp Buying And Selling Zone - Chart Reading","R7.2: Take 15-min entries only at levels confirmed on 1H",intraday,any,"1H + 15m","15m signal at 1H level","beyond level","next level","level confirmed on 1H","15m, 1H OHLC",yes,"fewer false signals",medium
Packet_2026-12-07_04,4hi7Tik-oUY,"Sharp Buying And Selling Zone - Chart Reading","R7.3: Mental stop-loss instead of system stop",other,any,any,"n/a","manual","n/a","none","n/a",no,"better psychology",low
Packet_2026-12-07_04,4hi7Tik-oUY,"Sharp Buying And Selling Zone - Chart Reading","R7.4: Start small and scale up gradually",other,any,any,"n/a","n/a","n/a","increment not given","n/a",no,"none",low
Packet_2026-12-07_04,BBJZnDKpRU8,"LIVE: First Trade Strategy | Nifty & Bank Nifty | Anuj Singhal | Global Cues | 3rd December 2026","R8.1: Buy monthly Nifty calls on dips to support; SL in system; book at 25950-26000",options,Nifty,"till monthly expiry","dips to 10-DEMA / put-writer zone (level not given)","system SL (number not given)","25950-26000","below 26000 wall; strike not given","Nifty OHLC, option chain OI, premiums",partly,"dips get bought",medium
Packet_2026-12-07_04,BBJZnDKpRU8,"LIVE: First Trade Strategy | Nifty & Bank Nifty | Anuj Singhal | Global Cues | 3rd December 2026","R8.2: Intraday short Nifty near 25950-26000 supply zone",intraday,"Nifty/futures",intraday,"25950-26000","number not given","number not given","4-5 days of supply near 26000","Nifty 5m/15m OHLC",yes,"supply at 26000",medium
Packet_2026-12-07_04,BBJZnDKpRU8,"LIVE: First Trade Strategy | Nifty & Bank Nifty | Anuj Singhal | Global Cues | 3rd December 2026","R8.3: Never short Nifty while above 10-day EMA",other,Nifty,"daily filter","shorts only if close < 10-DEMA","n/a","n/a","none","Nifty daily",yes,"speaker's historical practice",high
Packet_2026-12-07_04,BBJZnDKpRU8,"LIVE: First Trade Strategy | Nifty & Bank Nifty | Anuj Singhal | Global Cues | 3rd December 2026","R8.4: Don't chase index stretched above 10/20-DMA; expect unstretching (BankNifty 63700 vs 63200/61700)",swing,"Bank Nifty/Nifty",daily,"no fresh longs while stretched","n/a","n/a","stretch threshold not given (example +0.8% vs 10-DMA, +3.2% vs 20-DMA)","daily OHLC",yes,"stretched index cools off",medium
Packet_2026-12-07_04,BBJZnDKpRU8,"LIVE: First Trade Strategy | Nifty & Bank Nifty | Anuj Singhal | Global Cues | 3rd December 2026","R8.5: Identify leading sector in 9:15-9:30 and trade its stocks",intraday,"Indian stocks","first 15 min","after 9:30 in leading sector (ranking not given)","number not given","number not given (assume 15:15 square-off)","none","1-5 min sector and stock data",yes,"first 15 min sets day's theme",medium
Packet_2026-12-07_04,BBJZnDKpRU8,"LIVE: First Trade Strategy | Nifty & Bank Nifty | Anuj Singhal | Global Cues | 3rd December 2026","R8.6: After 10-DEMA breach expect Nifty to reach put-writer zone and rest there",intraday,Nifty,"intraday/daily","long near largest put OI strike after breach (implied)","number not given","number not given","10-DEMA breached","Nifty daily, option chain OI",yes,"put-writer zone supports",medium
Packet_2026-12-07_04,BBJZnDKpRU8,"LIVE: First Trade Strategy | Nifty & Bank Nifty | Anuj Singhal | Global Cues | 3rd December 2026","R8.7: Infosys long above previous day high",intraday,"NSE stock",intraday,"above previous day high","number not given","number not given","IT relative strength","daily + intraday OHLC",yes,"big positive",medium
Packet_2026-12-07_04,BBJZnDKpRU8,"LIVE: First Trade Strategy | Nifty & Bank Nifty | Anuj Singhal | Global Cues | 3rd December 2026","R8.8: Avoid high-credit-cost low-margin NBFCs in rate-hike cycle",investing,"NSE NBFCs",positional,"none (avoid)","n/a","n/a","RBI hiking; thresholds not given","credit cost, NIM, prices",partly,"these underperform",low
Packet_2026-12-07_04,BQAPVmZC72o,"I Studied World's Battery Energy Storage System and Found this! Complete Breakdown | Indian Stocks","R9.1: Prefer VGF-backed BESS developers (IRR 14-15%) over cell-import assemblers (EBITDA ~5%)",investing,"Indian renewable stocks",multi-year,"number not given","number not given","number not given","VGF allocation; IRR >=14%","project lists, IRR, financials",partly,"developers capture subsidy",medium
Packet_2026-12-07_04,BQAPVmZC72o,"I Studied World's Battery Energy Storage System and Found this! Complete Breakdown | Indian Stocks","R9.2: Treat cell makers as low-return (asset turn 1-1.2x, ROCE <=15-17%) unless subsidised",investing,"Indian battery stocks",multi-year,"n/a","n/a","n/a","ROCE cap 15-17%; asset turn 1-1.2x","ROCE, asset turnover, valuation",partly,"ROCE cap",medium
Packet_2026-12-07_04,BQAPVmZC72o,"I Studied World's Battery Energy Storage System and Found this! Complete Breakdown | Indian Stocks","R9.3: Catalyst = Indian tie-ups with CATL/CALB/BYD",investing,"Indian renewable/battery stocks",event,"on announcement (rule not given)","number not given","number not given","tie-up news","news dates, prices",partly,"tie-ups will happen",low
Packet_2026-12-07_04,H7Qe-uYsQ6Q,"How to find Winning Stocks using Screener?? Complete Guide on Valuations Ratios Watchlist","R10.1: ROE >15% on 10y, 5y, 3y and last year (consolidated)",investing,"Indian stocks",multi-year,"number not given","number not given","number not given","ROE >15% all periods","consolidated annual financials",yes,"winners show this",high
Packet_2026-12-07_04,H7Qe-uYsQ6Q,"How to find Winning Stocks using Screener?? Complete Guide on Valuations Ratios Watchlist","R10.2: Profit CAGR ~25-30%+ on 5y/3y/TTM with non-expensive valuation -> research",investing,"Indian stocks",multi-year,"valuation threshold not given","number not given","number not given","5y >=30%, 3y >=30%, TTM >=25% (from example)","consolidated financials, PE",yes,"example stock worked",medium
Packet_2026-12-07_04,H7Qe-uYsQ6Q,"How to find Winning Stocks using Screener?? Complete Guide on Valuations Ratios Watchlist","R10.3: Use consolidated not standalone numbers",investing,"Indian stocks",n/a,"n/a","n/a","n/a","company has subsidiaries","both statements",partly,"standalone misleads",high
Packet_2026-12-07_04,H7Qe-uYsQ6Q,"How to find Winning Stocks using Screener?? Complete Guide on Valuations Ratios Watchlist","R10.4: Promoter warrant issue = positive signal",investing,"Indian stocks","18 months","on warrant allotment announcement","number not given","number not given (assume 12-18 months)","warrants to promoter group; upfront % as heard 10-15% (verify)","corporate announcements, prices",yes,"stock tends to rise",medium
Packet_2026-12-07_04,H7Qe-uYsQ6Q,"How to find Winning Stocks using Screener?? Complete Guide on Valuations Ratios Watchlist","R10.5: Track gross margin = 100 - material cost % quarterly",investing,"Indian stocks",quarterly,"number not given","n/a","n/a","none","quarterly P&L",partly,"none",medium
Packet_2026-12-07_04,HbLeCtvUey8,"Share Bazaar Today LIVE: Anuj Singhal Decodes Nifty, Sensex & Bank Nifty | Repo Rate Decision | RBI","R11.1: FII put shorts >> call shorts (34000 vs 17000) -> main put-OI strike (25500) is support; favour longs",options,Nifty,"1-5 days","long while Nifty > support strike (trigger not given)","close below support strike (implied)","call-writer strikes 25700/25800/26000","FII put/call short ratio >=2 (example)","NSE participant OI, option chain OI",yes,"put writers defend 25500",medium
Packet_2026-12-07_04,HbLeCtvUey8,"Share Bazaar Today LIVE: Anuj Singhal Decodes Nifty, Sensex & Bank Nifty | Repo Rate Decision | RBI","R11.2: On event day wait 30-45 min after announcement; long only if Nifty sustains above R1",intraday,Nifty,intraday,"after 10:30-10:45 if price > R1 (pivot formula not given)","number not given","call-writer strikes / close","scheduled 10:00 event","5m Nifty, previous day HLC",yes,"settled reaction more reliable",medium
Packet_2026-12-07_04,HbLeCtvUey8,"Share Bazaar Today LIVE: Anuj Singhal Decodes Nifty, Sensex & Bank Nifty | Repo Rate Decision | RBI","R11.3: Repeated violations of 10-DEMA/put-writer zone weaken support; next support 20-DEMA",swing,Nifty,daily,"long setups shift to 20-DEMA","number not given","number not given","violation count not given","Nifty daily, OI",yes,"supports weaken with repeated tests",medium
Packet_2026-12-07_04,HbLeCtvUey8,"Share Bazaar Today LIVE: Anuj Singhal Decodes Nifty, Sensex & Bank Nifty | Repo Rate Decision | RBI","R11.4: Bank Nifty above call-writer strikes 63800/64000 -> rally; failure -> collapse",options,"Bank Nifty","intraday/1-3 days","long above 64000 / short on rejection (trigger not given)","number not given","number not given","event day","BankNifty 5m, option chain OI",yes,"binary move",medium
Packet_2026-12-07_04,HbLeCtvUey8,"Share Bazaar Today LIVE: Anuj Singhal Decodes Nifty, Sensex & Bank Nifty | Repo Rate Decision | RBI","R11.5: Flag breakout + long build-up: buy ~1.4% dip (1420-1430 vs 1440 close), SL 1400, target 1480-1500 (Uno Minda)",swing,"NSE F&O stocks","swing (days)","limit 1420-1430","1400","1480-1500","flag breakout previous day; price up + OI up","daily OHLC, F&O OI",yes,"none",high
Packet_2026-12-07_04,HbLeCtvUey8,"Share Bazaar Today LIVE: Anuj Singhal Decodes Nifty, Sensex & Bank Nifty | Repo Rate Decision | RBI","R11.6: Flag breakout with falling OI (short covering) -> buy (Data Patterns)",swing,"NSE F&O stocks",swing,"number not given","number not given","number not given","flag breakout + OI decline","daily OHLC, OI",yes,"short-covering rally",low
Packet_2026-12-07_04,HbLeCtvUey8,"Share Bazaar Today LIVE: Anuj Singhal Decodes Nifty, Sensex & Bank Nifty | Repo Rate Decision | RBI","R11.7: First FII cash selling day after long buying streak = liquidity warning",macro,Nifty,"1-5 days","n/a (risk filter)","n/a","n/a","FII net sell after N buying days (N not given)","FII/DII daily cash data",yes,"liquidity drying",low
Packet_2026-12-07_04,I_MrZjrhvdw,"डेढ़ साल में पैसा कई गुना? इन 4 Stocks पर Expert की नजर!","R12.1: SBI positional buy",positional,"NSE stock","several weeks","current (price not given)","1080","1220-1240","near ATH, momentum","daily OHLC",yes,"none",high
Packet_2026-12-07_04,I_MrZjrhvdw,"डेढ़ साल में पैसा कई गुना? इन 4 Stocks पर Expert की नजर!","R12.2: Higher low (111 then 115) -> buy on higher highs; SL below first low",swing,"Indian stocks","~3 months","~124 / on higher high","109-110","142 then 150","higher low formed","daily OHLC",yes,"none",medium
Packet_2026-12-07_04,I_MrZjrhvdw,"डेढ़ साल में पैसा कई गुना? इन 4 Stocks पर Expert की नजर!","R12.3: Balrampur Chini buy",swing,"NSE stock","2-3 weeks","700-720","650-660","800-825","sugar theme","daily OHLC",yes,"none",high
Packet_2026-12-07_04,I_MrZjrhvdw,"डेढ़ साल में पैसा कई गुना? इन 4 Stocks पर Expert की नजर!","R12.4: Dalmia Bharat Sugar buy",swing,"NSE stock","2-3 months","current (price not given)","460 trailing / 475 closing basis","550 -> 600 -> 700","sugar theme","daily OHLC",yes,"none",medium
Packet_2026-12-07_04,I_MrZjrhvdw,"डेढ़ साल में पैसा कई गुना? इन 4 Stocks पर Expert की नजर!","R12.5: Uttam Sugar breakout buy",swing,"NSE stock","number not given","current breakout (price not given)","389","430-435, 438","fresh breakout","daily OHLC",yes,"none",high
Packet_2026-12-07_04,I_MrZjrhvdw,"डेढ़ साल में पैसा कई गुना? इन 4 Stocks पर Expert की नजर!","R12.6: Breakout above 90 consolidation after 70->90 recovery; SL 83",swing,"Indian stock (name not given)","number not given","close above 90","83","number not given","consolidation at 90","daily OHLC",yes,"none",medium
Packet_2026-12-07_04,I_MrZjrhvdw,"डेढ़ साल में पैसा कई गुना? इन 4 Stocks पर Expert की नजर!","R12.7: Mankind Pharma short-term buy",swing,"NSE stock","3-4 days","current (price not given)","2715","2850","breakout","daily OHLC",yes,"none",high
Packet_2026-12-07_04,I_MrZjrhvdw,"डेढ़ साल में पैसा कई गुना? इन 4 Stocks पर Expert की नजर!","R12.8: Sugar sector theme on rising global sugar index",investing,"Indian sugar stocks",months,"number not given","number not given","number not given","global sugar index rising","sugar index, stock prices",partly,"sugar prices to rise sharply",low
Packet_2026-12-07_04,LlZJgbWJNbQ,"Top 20 Stocks Picks LIVE | Stock Market | Top 20 Stocks | Business News | Anuj Singhal | CNBC Awaaz","R13.1: Falling trendline breakout then move toward prior-year high -> continuation long (Trent ~3100)",swing,"Indian stocks","daily/weekly","close above falling trendline or prior-year high","number not given","number not given","long falling trendline","daily OHLC",partly,"none",low
Packet_2026-12-07_04,LlZJgbWJNbQ,"Top 20 Stocks Picks LIVE | Stock Market | Top 20 Stocks | Business News | Anuj Singhal | CNBC Awaaz","R13.2: Long consolidation then >=5% breakout day with above-average volume -> buy (Amrutanjan)",swing,"Indian stocks",daily,"next open after breakout day","number not given (assume breakout-day low)","number not given","consolidation length not given; move >=5%; vol > 20-day avg","daily OHLCV",yes,"none",medium
Packet_2026-12-07_04,LlZJgbWJNbQ,"Top 20 Stocks Picks LIVE | Stock Market | Top 20 Stocks | Business News | Anuj Singhal | CNBC Awaaz","R13.3: Equal block buys on BSE+NSE at closing price (10 lakh each at 207.50) = positive",swing,"Indian stocks","days-weeks","next day","number not given","number not given","buys on both exchanges at close price","bulk/block deal files",yes,"none",low
Packet_2026-12-07_04,LlZJgbWJNbQ,"Top 20 Stocks Picks LIVE | Stock Market | Top 20 Stocks | Business News | Anuj Singhal | CNBC Awaaz","R13.4: Large export order (e.g. Cyient $145M) -> gap-up momentum",intraday,"Indian stocks","1 day","number not given","number not given","number not given","order size vs revenue threshold not given","announcements, intraday data",partly,"none",low
Packet_2026-12-07_04,OKhEkzSKGkI,"GOLD AT A 1-YEAR LOW: THE CENTRAL BANK SIGNAL INVESTORS CAN'T IGNORE !","R15.1: 10y US yield ~5% + strong dollar -> gold underperforms",macro,"Gold (Comex/MCX/ETFs)",months,"reduce gold when 10y >=5%","n/a","re-enter when yields fall (level not given)","DXY strong (level not given)","US 10y yield, DXY, gold",yes,"yields drive gold weakness",medium
Packet_2026-12-07_04,OKhEkzSKGkI,"GOLD AT A 1-YEAR LOW: THE CENTRAL BANK SIGNAL INVESTORS CAN'T IGNORE !","R15.2: CB buying far above 5-yr quarterly avg (227 t; +42% YoY) while price falls -> accumulate dips",investing,Gold,"6-24 months","dips near 1-year low (size not given)","number not given","number not given","quarterly CB buying > 227 t","WGC quarterly data, gold price",partly,"weight-based buying is price-insensitive",medium
Packet_2026-12-07_04,OKhEkzSKGkI,"GOLD AT A 1-YEAR LOW: THE CENTRAL BANK SIGNAL INVESTORS CAN'T IGNORE !","R15.3: Fixed gold allocation; add on each 10% decline",investing,Gold,"long term","add after -10% (implied)","none","rebalance (frequency not given)","target weight not given","gold price",yes,"none",medium
Packet_2026-12-07_04,P_ktbUjn0C0,"Best Diwali Stock Picks: Which Stocks Could Deliver Big Returns? | Muhurat Trading Strategy","R16.1: Long build-up (OI ~+11%, price ~+5%) -> buy small dip below close, SL ~2%, target +5-8% (Kalyan Jewellers)",swing,"NSE F&O stocks","swing (days)","close minus 2-5 rupees (592 close)","580","620-640","OI change >=~11%; price >=~5%","daily OHLC, F&O OI",yes,"none",high
Packet_2026-12-07_04,P_ktbUjn0C0,"Best Diwali Stock Picks: Which Stocks Could Deliver Big Returns? | Muhurat Trading Strategy","R16.2: Close at day high above upper Bollinger and 7-8 week high in beaten-down sector -> buy (HDFC Life)",swing,"Indian stocks",swing,"next day","550","580-600","BB settings not given (assume 20,2); 35-40 day high; weak sector","daily OHLC, sector index",yes,"none",medium
Packet_2026-12-07_04,P_ktbUjn0C0,"Best Diwali Stock Picks: Which Stocks Could Deliver Big Returns? | Muhurat Trading Strategy","R16.3: Close above 200-DMA with HH/HL after bottom -> buy (Tata Steel)",swing,"Indian stocks",swing,"current after 200-DMA close","182","194","HH/HL structure","daily OHLC",yes,"recovery continues",high
Packet_2026-12-07_04,P_ktbUjn0C0,"Best Diwali Stock Picks: Which Stocks Could Deliver Big Returns? | Muhurat Trading Strategy","R16.4: Near-ATM call with SL ~50% of premium and target ~2x (Tata Steel 185 CE 5.65/3/12)",options,"NSE stock options","swing (expiry not given)","~5.65","3","12","R16.3 valid","option premium history",yes,"none",high
Packet_2026-12-07_04,P_ktbUjn0C0,"Best Diwali Stock Picks: Which Stocks Could Deliver Big Returns? | Muhurat Trading Strategy","R16.5: Hindalco reversal-pattern buy",swing,"NSE stock",swing,"~957","940","1000","inverse H&S (as interpreted; transcript may be wrong)","daily OHLC",yes,"none",high
Packet_2026-12-07_04,Pw_GRLoN-EE,"Top 20 Stocks Picks LIVE | Stock Market | Top 20 Stocks | Business News | Anuj Singhal | CNBC Awaaz","R17.1: Regulatory hit on commissions: avoid/short names with highest bancassurance share of PBT (79%, 31%) and EOM (~25%)",swing,"Indian insurers/banks/distributors",days,"on regulatory news day (trigger not given)","1290 mentioned for one name (unclear)","number not given","bancassurance % of PBT; EOM %","company disclosures, prices",partly,"these fall most",low
Packet_2026-12-07_04,Pw_GRLoN-EE,"Top 20 Stocks Picks LIVE | Stock Market | Top 20 Stocks | Business News | Anuj Singhal | CNBC Awaaz","R17.2: Promoter sale for minimum public shareholding = short-term negative (55 lakh shares at 650)",swing,"Indian stocks","days-weeks","short/avoid after sale (trigger not given)","number not given","number not given","MPS-driven sale","bulk/block deals, announcements",yes,"stock fell 2%",low
Packet_2026-12-07_04,Pw_GRLoN-EE,"Top 20 Stocks Picks LIVE | Stock Market | Top 20 Stocks | Business News | Anuj Singhal | CNBC Awaaz","R17.3: Fade stock up >=10% in 4 days on a market gap-down day (Bandhan)",intraday,"NSE F&O stocks",intraday,"short on gap-down open (implied)","number not given","number not given",">=10% gain in 4 sessions; market gap-down ~175-200 pts","daily OHLC, Gift Nifty",yes,"off-high action",low
Packet_2026-12-07_04,RDDmL1LpZTI,"What Happened Wrong with Vishwaguru India? | Stock Market & Economy Crash","R18.1: Use updated costs in backtests: futures STT 0.05%, LTCG 12.5%",other,"Indian equities/F&O",n/a,"n/a","n/a","n/a","verify current rates","tax/STT schedule",yes,"STT 0.02% -> 0.05%",high
Packet_2026-12-07_04,S48utHOmnuI,"GOLD PRICES FELL, BUT CENTRAL BANKS KEPT BUYING | Kevin Warsh Explains","R19.1: Overweight gold when CB gold share of reserves rises YoY (27% end-2025 vs 20%; UST 25%->22%)",macro,Gold,years,"yearly rise in gold share (threshold not given)","n/a","n/a","ECB/IMF COFER data","ECB report, IMF COFER, WGC",partly,"trend continues",medium
Packet_2026-12-07_04,S48utHOmnuI,"GOLD PRICES FELL, BUT CENTRAL BANKS KEPT BUYING | Kevin Warsh Explains","R19.2: Forced sellers (Turkey ~130 t, Russia) can override CB buying short term",macro,Gold,quarters,"n/a","n/a","n/a","geopolitical/fiscal stress","WGC CB data",partly,"none",low
Packet_2026-12-07_04,SjfS_hQCbgc,"EMA special Trading Strategy for Beginners | @HOLDwithPriyank | Bazaar Ke Mahir | BKM","R20.1: 21-EMA pullback SHORT: close below EMA; within next 3 candles a green candle closing below EMA; sell stop at its low",intraday,"Nifty/stocks/crypto","5 min","sell stop at pullback candle low (intrabar)","highest high of setup","1.5R minimum","cancel if pullback closes above EMA; order validity not given","5-min OHLC",yes,"1-2 setups/day; 4th candle lower hit rate",high
Packet_2026-12-07_04,SjfS_hQCbgc,"EMA special Trading Strategy for Beginners | @HOLDwithPriyank | Bazaar Ke Mahir | BKM","R20.2: 21-EMA pullback LONG: close above EMA; within next 3 candles a red candle closing above EMA; buy stop at its high",intraday,"Nifty/stocks/crypto","5 min","buy stop at pullback candle high (intrabar)","swing low of setup","1.5R minimum","cancel if pullback closes below EMA","5-min OHLC",yes,"as R20.1",high
Packet_2026-12-07_04,TbrdzBJwYDI,"Best Investing Strategy: निवेश की 3 बड़ी रणनीतियों पर महामुकाबला! क्या है 4 दिग्गजों की राय?","R21.1: Overweight banks when credit growth accelerates (10-13% -> 19%) with below-history valuations",investing,"Indian banks/Bank Nifty","6-18 months","credit growth acceleration (threshold not given)","number not given","number not given","P/B below history (implied)","RBI credit data, bank P/B, Bank Nifty",yes,"outperformance continues",medium
Packet_2026-12-07_04,TbrdzBJwYDI,"Best Investing Strategy: निवेश की 3 बड़ी रणनीतियों पर महामुकाबला! क्या है 4 दिग्गजों की राय?","R21.2: Contrarian IT when global tech/AI trade unwinds",investing,"Nifty IT",months,"Nasdaq/AI drawdown (size not given)","number not given","number not given","IT underowned","Nifty IT, Nasdaq",partly,"mean reversion",low
Packet_2026-12-07_04,TbrdzBJwYDI,"Best Investing Strategy: निवेश की 3 बड़ी रणनीतियों पर महामुकाबला! क्या है 4 दिग्गजों की राय?","R21.3: Consumption trade ahead of 8th Pay Commission (Apr 2027)",investing,"Indian FMCG/discretionary","to Apr 2027+","number not given","number not given","number not given","implementation date","past Pay Commission dates, consumer index",partly,"offsets weak monsoon",low
Packet_2026-12-07_04,TbrdzBJwYDI,"Best Investing Strategy: निवेश की 3 बड़ी रणनीतियों पर महामुकाबला! क्या है 4 दिग्गजों की राय?","R21.4: Water theme (chemicals, infra, recycling)",investing,"global/Indian","10-20 years","number not given","n/a","n/a","none","water-company universe",no,"next wars over water",low
Packet_2026-12-07_04,UfBGGrmxZLE,"Options Trading | Pro Tips by Experts | Intraday | Stocks to Buy | Anuj Singhal","R22.1: Stock at day high + sector short covering -> buy ATM/1-ITM monthly call; SL ~16-20% of premium; target +40% (up to +70%)",options,"NSE stock options",intraday,"stock at/near day high (time not given)","premium -16-20%","premium +27-40%, up to +70%","monthly expiry; <=1 strike ITM","intraday stock + option data",yes,"none",medium
Packet_2026-12-07_04,UfBGGrmxZLE,"Options Trading | Pro Tips by Experts | Intraday | Stocks to Buy | Anuj Singhal","R22.2: Coforge 2100 CE monthly",options,NSE,"intraday/short","~89.50","75","125","midcap IT short covering","option data",yes,"none",high
Packet_2026-12-07_04,UfBGGrmxZLE,"Options Trading | Pro Tips by Experts | Intraday | Stocks to Buy | Anuj Singhal","R22.3: Aurobindo Pharma CE (strike 1900 as heard; may be wrong)",options,NSE,intraday,"44","36","56-60","stock at day high","option data",partly,"none",medium
Packet_2026-12-07_04,UfBGGrmxZLE,"Options Trading | Pro Tips by Experts | Intraday | Stocks to Buy | Anuj Singhal","R22.4: HCL Tech 1420 CE (spot ~1435)",options,NSE,intraday,"~50","40","70 then 85","stock at day high","option data",yes,"none",high
Packet_2026-12-07_04,_kfIIQNErxA,"Apollo Hospital, Oswal Pumps me Tezi? | VLA Ambala & Experts Top Picks","R23.1: 4-5 day low-volume consolidation after sharp move -> buy on break of last 3 days' high (Apollo)",swing,"Indian stocks","1 day to positional","break of 3-day high","below consolidation low (example 9080)","+1.4-3.4% (9320/9350 and 9520)","volume below avg (threshold not given); put writing near strike","daily OHLCV, option OI",yes,"none",high
Packet_2026-12-07_04,_kfIIQNErxA,"Apollo Hospital, Oswal Pumps me Tezi? | VLA Ambala & Experts Top Picks","R23.2: Option overlay: ATM call, SL ~20% of premium, targets +22%/+39% (Apollo 9200 CE 295/235/360/410)",options,"NSE stock options",short-term,"295","235","360 / 410","R23.1 valid; 9200/9000 put spread","option premiums",yes,"none",high
Packet_2026-12-07_04,_kfIIQNErxA,"Apollo Hospital, Oswal Pumps me Tezi? | VLA Ambala & Experts Top Picks","R23.3: After >=49% fall in ~91 days, +9% day on +656% volume: bounce trade exits at 10-week MA",swing,"Indian stocks","days-weeks","on spike day (~2900)","2850","10-week MA (3096)","drawdown >=49% in <=91 days; volume >=6x","daily + weekly OHLCV",yes,"speaker avoids these trades",high
Packet_2026-12-07_04,_kfIIQNErxA,"Apollo Hospital, Oswal Pumps me Tezi? | VLA Ambala & Experts Top Picks","R23.4: Close above 10/20-DMA and 10/30-week MA after falling channel -> long; closing-basis SL just below (Netweb 4336/4300)",swing,"Indian stocks","daily/weekly","close above all four MAs and channel","4300 closing basis","number not given","falling channel breakout","daily OHLC",yes,"none",medium
Packet_2026-12-07_04,_kfIIQNErxA,"Apollo Hospital, Oswal Pumps me Tezi? | VLA Ambala & Experts Top Picks","R23.5: After 12-13% news spike near long-term support, wait for pullback (Shakti Pumps 375-380); 1-year target 500",positional,"Indian stocks","1 year","375-380","number not given","500","order-news spike","daily OHLC",partly,"pullback will come",medium
Packet_2026-12-07_04,_kfIIQNErxA,"Apollo Hospital, Oswal Pumps me Tezi? | VLA Ambala & Experts Top Picks","R23.6: Swing buys: Max Healthcare SL 1000 T 1125/1160; Oswal Pumps SL 218 T 240-245; Anthem SL 960 T 1200; Fineotex SL 41 T 52-55; unnamed ~100 SL 90 T 115-125; Urban Co trail SL 170",swing,"NSE stocks","varies (not given)","current prices","as listed","as listed","momentum/new highs","daily OHLC",yes,"none",high
```

ALL VIDEOS DONE: 23
