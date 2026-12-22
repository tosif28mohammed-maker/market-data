# Packet_2026-12-22_02 — Answer

Note: video upload dates are not in the packet. "Noted 2026-12-22" = date this packet was processed; check the actual video date before scoring any forecast. Weekday names for expiry (e.g., "Wednesday eve, Thursday expiry") depend on the exchange expiry calendar in force — use actual expiry dates in tests.

---

### Video 1: Option Chain से समझें Market की चाल! | Money Making Trading Courses By Tushar Ghone | -Mm1MkDT-OQ
Useful: PARTLY

A. Key points
1. Start from the ATM strike (example Nifty 24,000).
2. ATM delta ~0.5 (100-point index move ≈ 50-point option move); ITM/deep ITM delta ~0.7-0.8, capturing nearly index-equal points. Correction to Gemini: ITM needs more premium (capital), not "more margin", when buying.
3. OTM options are cheap, high % return potential, but theta decay is fastest.
4. OI shows where contracts are concentrated; highest call OI strike = resistance, highest put OI strike = support (sellers' walls). Volume = daily trades; OI = open contracts.
5. IV as fear gauge: normal ~13-16; 22-23 or above = high volatility / big event likely (these levels match India VIX ranges).
6. Equity options: if bid-ask spread is 1 point or more, avoid (illiquid).
7. If price breaks the max-OI wall and spends time there, the old wall is likely to break and OI shifts to the next strike.
8. Near high-OI resistance/support, book profits: a sudden 30-40 point pullback is common there. Correction to Gemini: 30-40 points is the expected pullback (profit-booking reason), not a stop-loss.
9. Do not decide direction on OI alone — combine with technical analysis.

B. Rules
- R1: Book profit at the max-OI wall — when Nifty long reaches the highest call-OI strike (or short reaches highest put-OI strike), book profit — Type: intraday/options — Market: Nifty — Timeframe: intraday — Entry: technical entry (not specified) — Stop: number not given — Exit: at the wall — Conditions: wall = highest OI strike — Data needed: intraday option-chain OI snapshots + 1-5 min index prices — Testable: yes (measure pullback after first touch of wall) — Claim: 30-40 point pullback from the wall — Clarity: medium
- R2: Wall break + time spent → OI shift → continuation — Type: intraday — Market: Nifty — Timeframe: intraday — Entry: after price holds beyond the wall (hold time not given) — Stop: back inside wall (our proposal) — Exit: next max-OI strike — Conditions: OI migrating to next strike — Data needed: intraday OI by strike — Testable: partly — Claim: old wall then likely broken — Clarity: low
- R3: IV/VIX regime filter — VIX 13-16 normal; >=22-23 high-volatility/event regime — Type: options — Market: Nifty options — Timeframe: daily — Entry: regime switch for buying vs selling (specific use not given) — Stop/Exit: number not given — Conditions: VIX bands 13-16 and >=22 — Data needed: India VIX daily — Testable: partly — Claim: high IV = big event likely — Clarity: medium
- R4: Liquidity filter — avoid stock options with bid-ask spread >= 1 point — Type: options — Market: stock options — Timeframe: any — Entry/Stop/Exit: not applicable — Conditions: spread >= 1 point → skip — Data needed: bid-ask quotes — Testable: no (needs quote history) — Claim: none — Clarity: high

C. Forecasts to track
- None.

D. Comment
The "30-40 point pullback at the wall" is a measurable claim on intraday OI data. Gemini mis-labelled it as a stop. Mostly basics otherwise.

---

### Video 2: Sushil Kedia Stock Picks | इस बाजार में निवेश के लिए Sushil Kedia की क्या है रणनीति? | CNBC Awaaz. | -NBwo4jmqmQ
Useful: PARTLY

A. Key points
1. US interest rates/bond yields: trend is up; outlook "bullish on rates"; US will export inflation; war created scarcity; inflation will drive stock markets.
2. Global indices: extreme overbought on a 3-4 month horizon but keep grinding; new high possible in next 2-5-7 days; a correction possible "in next 101 days" (transcript may be wrong; possibly 10-15 days).
3. Nifty may "catch up": it lagged global markets, so in a global correction Nifty may move out of phase.
4. Breadth method: scan all 50 Nifty stocks — only ~5 look shortable, ~45 look buyable → Nifty downside limited.
5. Targets: Nifty "3000 / 3032000" (transcript may be wrong; likely 30,000-32,000) and Bank Nifty 65,000, "month 20 days back and forth", not in December.
6. Refiners: rising crude raises pure refinery margins; HPCL/BPCL 2-2.5 year correction called out earlier; correction done.
7. IT: setup suggests Infosys to 1800/1700 (wording unclear), TCS 3200, HCL Tech and Tech Mahindra 70-80% move, smaller IT bigger moves.
8. Auto: Hero MotoCorp "sleeping", can break out anytime; Bajaj Auto small correction then 1000-point move; Tata Motors 550; Maruti 19,000; TVS Motor was 500 ~2.5 years ago, now 3000, can rise another 500-700 (~30%).
9. Defence: correction complete. MTAR (bought at 1200) — take-profit (could fall 30-40%). Solar Industries target 22,000-24,000; no new add if only 30-35% left. Other defence stocks look like doubling.
10. FMCG: Asian Paints call of "33200" (transcript may be wrong; probably 3,200) nearing — hold, no new buy. HUL (no return for 7 years) view 3200; broke out of 2400 after consolidation. ITC: "480/340" mentioned (unclear), setup formed, needs a year of patience.

B. Rules
- R1: Nifty-50 constituent breadth regime — count Nifty 50 stocks with bullish vs bearish setup; if ~45 bullish vs ~5 bearish, expect Nifty dips to be limited/bought — Type: positional (index) — Market: Nifty — Timeframe: daily/weekly — Entry: buy Nifty dips when bullish count >= 45 (his numbers; "setup" definition not given — proxy: % above 50/200 DMA) — Stop: number not given — Exit: number not given — Conditions: count threshold 45/50 — Data needed: daily OHLC of 50 constituents — Testable: partly — Claim: Nifty volatility will be bought — Clarity: medium
- R2: Laggard catch-up — when Nifty has lagged global indices, it may outperform during a global correction — Type: macro — Market: Nifty vs MSCI World/S&P 500 — Timeframe: weekly/monthly — Entry: number not given — Stop/Exit: number not given — Conditions: Nifty relative underperformance (lookback not given) — Data needed: Nifty + global index history — Testable: partly — Claim: Nifty moves out of phase — Clarity: low
- R3: Rising crude → pure refiners (HPCL, BPCL) margins up → bullish refiners — Type: macro — Market: OMC/refiner stocks — Timeframe: weekly — Entry: number not given — Stop/Exit: number not given — Conditions: crude rising — Data needed: Brent daily, HPCL/BPCL prices — Testable: partly — Claim: refinery margins rise with crude (contradicts V14 view that falling crude helps OMCs — test both) — Clarity: low

C. Forecasts to track (noted 2026-12-22; video date unknown)
- Bank Nifty 65,000 and Nifty "30,000-32,000" (transcript may be wrong), "±20 days to a month", not in December.
- TVS Motor +500-700 (~30%) from ~3000; Tata Motors 550; Maruti 19,000; Bajaj Auto +1000 points after correction; Hero Moto breakout.
- HCL Tech / Tech Mahindra +70-80%; TCS 3200; Infosys 1700-1800 (unclear).
- Solar Industries 22,000-24,000; MTAR may fall 30-40%; other defence stocks double.
- HUL 3200; Asian Paints ~3,200 (as heard 33200).
- Global: new high in 2-7 days, then correction; US yields up.

D. Comment
Mostly opinion/targets; only the "45 buy vs 5 sell inside Nifty 50" breadth idea is a testable method. Many numbers garbled by captions.

---

### Video 3: Outlook 2027: नए साल में कहां से आएगी तेजी, कौन से Sectors करेंगे कमाल? | Anand Rathi | Anil Singhvi | Zee Business | 0doOXoCKzuY
Useful: PARTLY

A. Key points
1. India has the highest GDP growth among large economies; last two quarters' earnings were good.
2. Expects 14-15% earnings growth for the year; 2027 expected to be a good year.
3. Trade agreements (Australia, UK already) → exports, especially MSME exporters, auto components, defence equipment; forex reserves to rise.
4. Capital-market theme still attractive on a 3-5 year view.
5. When a new bull run starts after crossing the life high, new leaders and new sectors emerge.
6. Sectors for 3-5 years: banking/finance (credit growth ~20%), manufacturing — automobiles and auto components.

B. Rules
- R1: New leaders after life-high breakout — after the index crosses its previous life high following a long consolidation, the sectors/stocks leading in the first months lead the new bull run — Type: positional — Market: Nifty sectors/stocks — Timeframe: monthly — Entry: buy top-RS sectors in first N months after new index ATH (N not given) — Stop/Exit: number not given — Conditions: index new ATH after consolidation — Data needed: index + sector history — Testable: partly — Claim: new leaders emerge in new bull runs — Clarity: low

C. Forecasts to track (noted 2026-12-22)
- India earnings growth 14-15% (for 2027); 2027 positive for markets; bank credit growth ~20%; auto/auto-components, banking/finance, capital-market themes to do well (3-5 years).

D. Comment
Macro/opinion; the life-high "new leadership" claim can be tested on past ATH breakouts (e.g., 2014, 2017, 2020-21). No trading numbers.

---

### Video 4: Bitcoin Weekly Option Selling Strategy | Rolling Credit Spread with Smart Adjustments | Crypto Options Academy | 2ziepXIM-uY
Useful: YES

A. Key points
1. Weekly BTC options, rolling credit-spread structure; claims 5-year back-test with "55 out ..." (rest cut; later "around 55" — transcript incomplete).
2. Example spot 62,500. Legs: sell 2 lots put 4,000 below spot (58,500); buy 2 lots put 5,500 below (57,000); sell 1 lot call 1,500 above (64,000); buy 1 lot call 2,000 above (64,500; transcript also says 65,500 — inconsistent, 62,500+2,000 = 64,500).
3. Trade taken ~7 days before expiry (11 June trade, 19 June expiry). Approx. margin "$20" (transcript may be wrong — looks too small).
4. Profits if BTC rallies or stays in range; wide downside break-even; long put limits a crash.
5. Adjustment: if market turns very bearish/crashes, close all four legs and re-open the same structure at lower strikes around the current price ("only two..." — rest cut).
6. If BTC falls ~12% in a week, next week sell only the call side (no put side); week 3 back to normal structure.
7. Profit lock: if the month is already in profit, may exit everything. If a week is in loss, next week size up 2.5x or 3x (martingale — high risk).
8. Calculations shown per 1 BTC.
9. Strike distances as % of 62,500: short put −6.4%, long put −8.8%, short call +2.4%, long call +3.2% — can be ported to Nifty weekly options for testing.

B. Rules
- R1: Asymmetric weekly condor — sell 2x put at spot−4,000 (−6.4%), buy 2x put at spot−5,500 (−8.8%), sell 1x call at spot+1,500 (+2.4%), buy 1x call at spot+2,000 (+3.2%), ~7 days to expiry — Type: options — Market: BTC weekly options (port to Nifty weekly in %) — Timeframe: weekly — Entry: weekly, ~7 days before expiry — Stop: adjustment rule (R2) — Exit: hold to expiry — Conditions: normal weeks — Data needed: option prices by strike/expiry (BTC: Delta/Deribit; India: NSE option history) — Testable: yes — Claim: 5-year back-test "55 out of ..." (incomplete) — Clarity: high
- R2: Crash roll adjustment — on strong crash, close all four legs and re-open same structure centred on new spot — Type: options — Market: as R1 — Timeframe: weekly — Entry: re-open at new lower strikes — Stop: number not given (crash trigger size not given) — Exit: expiry — Conditions: "very bearish crash" (threshold not given) — Data needed: as R1 — Testable: partly — Claim: limits loss — Clarity: medium
- R3: Post-crash filter — after a weekly fall of ~12%, next week sell call side only; week 3 resume full structure — Type: options — Market: as R1 — Timeframe: weekly — Entry: call spread only — Stop/Exit: expiry — Conditions: prior week return <= −12% — Data needed: weekly prices + options — Testable: yes — Claim: avoids repeat crash losses — Clarity: high
- R4: Size-up after losing week (2.5x-3x) — Type: options — Market: as R1 — Timeframe: weekly — Entry: next week with 2.5x or 3x size — Stop/Exit: as R1 — Conditions: previous week loss — Data needed: as R1 — Testable: yes — Claim: recovers losses — Clarity: high (risk warning: martingale can blow up; test drawdown)

C. Forecasts to track
- None.

D. Comment
Fully specified structure; the % strike distances and the "−12% week → skip put side" filter are portable to Nifty. Weakness: back-test claim truncated; call-leg strike inconsistent; martingale sizing is dangerous.

---

### Video 5: The Most Powerful Moving Average Strategy for Intraday Trading | Dhan ⚡ | FqKZ1-I2__4
Useful: YES

A. Key points
1. 5-minute chart, 200 EMA (EMA, not SMA); 20 EMA used for scanning.
2. Above 200 EMA (and 200 EMA rising/price trend up): only longs. Entry when price pulls back and bounces near the 200 EMA.
3. Stop-loss should be below the 200 EMA ("280R" heard — transcript may be wrong). Example stop 48 points, placed slightly below the 200 EMA.
4. Target 1:2 or 1:3.
5. "Stop-loss hunt" entry: price wicks below the level, then a green bar forms — enter at close of the green bar, stop below it.
6. Short side: after a close below 200 EMA, short on a failed pullback/retest, stop above; or short a break after a pullback if 200 EMA is overall down.
7. No new trades after 2:00 PM.
8. Scanner: 5-min, 200 EMA and 20 EMA; stocks with 20 EMA above 200 EMA (transcript: "200 MA below 20") and 5-min close below 20 EMA → watchlist for pullback longs.

B. Rules
- R1: 5-min 200-EMA pullback long — Type: intraday — Market: Indian stocks/indices — Timeframe: 5-min — Entry: in uptrend (price > 200 EMA, 20 EMA > 200 EMA), price pulls back to 200 EMA zone; buy at close of first green candle after a wick/stop-hunt below the zone — Stop: just below 200 EMA / below the wick (example 48 points) — Exit: target 2R (or 3R); square off by close — Conditions: no new trades after 14:00 — Data needed: 5-min OHLC — Testable: yes — Claim: none — Clarity: high
- R2: 5-min 200-EMA failed-retest short — Type: intraday — Market: as R1 — Timeframe: 5-min — Entry: after a 5-min close below 200 EMA (200 EMA falling), short when pullback to 200 EMA fails — Stop: above the retest high / above 200 EMA — Exit: 2R — Conditions: no trades after 14:00 — Data needed: 5-min OHLC — Testable: yes — Claim: none — Clarity: medium
- R3: Pullback watchlist scanner — 5-min: 20 EMA > 200 EMA and close < 20 EMA → candidates for R1 — Type: intraday — Market: stocks — Timeframe: 5-min — Entry: feeds R1 — Stop/Exit: R1 — Conditions: as stated — Data needed: 5-min OHLC universe — Testable: partly — Claim: none — Clarity: high

C. Forecasts to track
- None.

D. Comment
Clear mechanical intraday rule with a time cut-off (14:00) — easy to test on our 5-min/minute data. Weakness: 200 EMA on 5-min = ~2.5 sessions, so the "zone" width is undefined.

---

### Video 6: Why Is GIFT Nifty Weak Despite Falling Crude? Market Strategy by Anil Singhvi | Zee Business | GBS93ZD704c
Useful: PARTLY

A. Key points
1. Previous day's weekly expiry caused pressure.
2. Big gap-down opening → market changes direction; buying opportunity near support.
3. Opening 150-175 points lower ("150 पौने 200") puts Nifty straight into support 25,675-25,800; entries ~25,800 and ~25,700.
4. Breakout above 26,150 → fresh long.
5. Bank Nifty: support ~64,000; buying comes below 64,000; best entry 63,550-63,700 ("63,000 550" — transcript may be wrong); resistance/profit booking 64,475-64,675.

B. Rules
- R1: Large gap-down into support → buy for intraday reversal — Type: intraday — Market: Nifty, Bank Nifty — Timeframe: daily/intraday — Entry: buy in support zone after gap-down of ~150-175 Nifty points (~0.6-0.7%); scale-in at two levels — Stop: number not given — Exit: profit booking at resistance or close — Conditions: gap size ~150-175 points — Data needed: daily/intraday OHLC — Testable: yes — Claim: big gap-down changes direction — Clarity: medium

C. Forecasts to track (noted 2026-12-22; video date unknown)
- Nifty support 25,675-25,800; breakout above 26,150. Bank Nifty entry 63,550-63,700, resistance 64,475-64,675.

D. Comment
Same gap-down-reversal idea as Packet_01 V13 — two separate calls support testing it with a gap-size sweep. Levels are discretionary.

---

### Video 7: 9:15 AM Par Fast Option Chain Kaise Read Kare? (4-Step Checklist) | Bullish Bharat | GbKTovpiPa4
Useful: YES

A. Key points
1. Before 9:15, mark previous-day high and low (key price-action levels).
2. At open, look at the ATM strike (e.g., 24,000) OI and change in OI on both call and put side; wait 5 minutes after open.
3. If ATM put OI keeps rising and call OI falling → uptrend/support building → only call-side (long) entries today: either on a breakout or at strong support.
4. Support entry only when price is within ~10-20 points of the support strike (e.g., near 24,000, not 24,050/24,075).
5. At resistance (e.g., 24,100 ATM) with call OI 85 thousand vs put OI 60 thousand (example) → call writers in control → do not trust breakouts; on a bearish pattern buy puts.
6. Sideways: when call and put OI at ATM are roughly equal → no direction → do not trade breakouts/support/resistance in that zone (even if market moves 100 points to 23,900 or 24,100).
7. Never trust a single strike; need at least two strikes confirming.
8. Title says 4 steps, speaker says 5 steps; exit details were cut.

B. Rules
- R1: Opening 5-min OI bias — at 9:20, if ATM put OI is rising and call OI falling → long-only bias for the day (reverse → short-only) — Type: intraday/options — Market: Nifty/Bank Nifty — Timeframe: 5-min — Entry: long on breakout or at support after 9:20 — Stop: number not given — Exit: number not given (test: hold till 15:15) — Conditions: OI change direction at ATM in first 5 min — Data needed: option-chain OI snapshots at 9:15/9:20 + 5-min prices — Testable: partly — Claim: avoids getting trapped against the day's direction — Clarity: medium
- R2: Support entry proximity — buy only within 10-20 points of the put-OI support strike — Type: intraday — Market: Nifty — Timeframe: 1-5 min — Entry: price within 10-20 points of strike — Stop: number not given — Exit: number not given — Conditions: put OI building at that strike — Data needed: intraday OI + prices — Testable: partly — Claim: none — Clarity: high
- R3: No-trade zone when ATM call OI ≈ put OI — Type: intraday — Market: Nifty — Timeframe: intraday — Entry: none — Stop/Exit: n/a — Conditions: call/put OI ratio near 1 (band not given; e.g., 0.85-1.15 to test) — Data needed: intraday OI — Testable: partly — Claim: no direction, breakouts fail — Clarity: medium
- R4: Two-strike confirmation — act only when 2+ adjacent strikes show the same OI signal — Type: intraday — Market: Nifty — Timeframe: intraday — Entry/Stop/Exit: number not given — Conditions: as stated — Data needed: intraday OI — Testable: partly — Claim: single-strike OI changes anytime — Clarity: medium

C. Forecasts to track
- None.

D. Comment
The "first 5-minute ATM OI change sets the day's side" rule is concrete and testable if we can get intraday OI snapshots. Exits missing.

---

### Video 8: Operator Candles Strategy | Smart Money Trap Explained | Stock Menthol | J5i5g2nUP_M
Useful: YES

A. Key points
1. Three "operator candle" types: big bar (strong body, little/no wick), trap candle (breaks support/resistance such as previous-day low, then closes back above, long lower wick — hammer/pin bar), inducement candle.
2. Location first: candle only matters at a key zone (PDH/PDL, support/resistance); a hammer mid-trend or at resistance is different.
3. Example: Bank Nifty PDH 52,500 = liquidity zone; price takes liquidity above and closes back below → high-probability sell.
4. Volume: big bullish candle on low volume = not operators. Volume 2-3x average = institutional. Minimum validity: volume ≥ 1.5x average. "Breakout without volume = fake breakout."
5. Wait for the 15-min candle to close (shape can change).
6. Multi-timeframe: after a 15-min operator candle at a key zone, wait for structure change (higher high) on 1-min or 3-min, then enter.
7. Stop below hammer low / beyond trap wick; target previous high or next liquidity zone (example target PDH). Example: hammer at support with volume 2.5x average.
8. First hour after open: most powerful operator candles (highest volume). Avoid trades when the operator candle at a major level coincides with a news event.

B. Rules
- R1: PDL sweep-and-reclaim long — 15-min candle trades below PDL and closes back above with long lower wick, volume ≥ 1.5x average — Type: intraday — Market: Nifty/Bank Nifty/stocks — Timeframe: 15-min + 1/3-min — Entry: after candle close, on first higher high on 1-3 min (simpler test: next 15-min bar breaks candle high) — Stop: below the wick low — Exit: PDH or next liquidity zone — Conditions: volume ≥ 1.5x avg (2-3x stronger; avg length not given); best in first hour; skip news events — Data needed: 1/3/15-min OHLCV — Testable: yes — Claim: high-probability reversal — Clarity: high
- R2: PDH sweep-and-reject short (mirror; Bank Nifty 52,500 example) — Type: intraday — Market: as R1 — Timeframe: 15-min — Entry: after candle trades above PDH and closes back below, on lower-TF lower low — Stop: above wick high — Exit: PDL / next liquidity zone — Conditions: volume ≥ 1.5x — Data needed: as R1 — Testable: yes — Claim: high-probability sell — Clarity: high
- R3: Big-bar breakout valid only with volume ≥ 1.5x average — Type: intraday — Market: stocks/index — Timeframe: 15-min — Entry: close of big-body candle beyond key level with volume ≥ 1.5x avg — Stop: number not given (candle low proposed) — Exit: number not given — Conditions: small/no wick (wick % not given) — Data needed: 15-min OHLCV — Testable: partly — Claim: no-volume breakout = fake — Clarity: medium
- R4: First-hour filter — operator candles in first hour (9:15-10:15) are strongest — Type: intraday — Market: as R1 — Timeframe: 15-min — Entry: apply R1-R3 only in first hour vs later (compare) — Stop/Exit: as R1 — Conditions: none — Data needed: as R1 — Testable: yes — Claim: first hour most powerful — Clarity: high

C. Forecasts to track
- None.

D. Comment
Well-specified liquidity-sweep reversal at PDH/PDL with a 1.5x volume floor — directly codable. Weakness: volume average length and wick size not given; "operator" story is narrative.

---

### Video 9: Outlook 2027: नए साल में कहां बनेगा सबसे ज्यादा पैसा? | Pankaj Tibrewal & Anil Singhvi | Zee Business | NskAF1wjzZg
Useful: YES

A. Key points
1. India among the fastest earnings-growing markets globally; global AI trade unwinding (bubble warned for last 3-5 months) is helping flows to India; liquidity tight.
2. Small-cap universe: profits up 25% this calendar year while PE fell — first time in 4 years earnings grew but PE compressed → valuations moderated in many pockets.
3. Next-leg re-rating expected for sector leaders with good promoters, good balance sheet, good cash flow (first leg was large caps).
4. Avoid companies at 100-150 PE with no cash flow in last 3-5 years, focusing only on growth and diluting business hygiene.
5. New forensic red flags (not debt now): capitalising costs, front-booking revenue to chase market cap. Be careful paying 15-25x revenue with no cash flow.
6. Old franchises are under-owned; people chased "growth at any price" in new-age companies.
7. Cement: crude/energy cited as "80% direct and indirect cost" (transcript may be wrong; energy is usually a much smaller share of cement cost) — margins squeezed this year; if crude normalises, cement margins expand → rally next year.

B. Rules
- R1: Small-cap "earnings up, PE down" quality screen — buy small caps where TTM earnings growth > 0 (universe grew 25%) and PE fell over the year, AND positive operating cash flow for 3-5 years, low debt, sector leader — Type: investing — Market: Indian small caps — Timeframe: yearly rebalance — Entry: annual/quarterly screen — Stop: number not given — Exit: re-rating or quality break (not given) — Conditions: OCF positive 3-5 yrs; good promoter (qualitative) — Data needed: fundamentals (EPS, PE, OCF, debt) — Testable: partly — Claim: next-leg re-rating — Clarity: medium
- R2: Avoid-list — PE 100-150 with no operating cash flow over 3-5 years; EV/Sales 15-25x without cash flow — Type: investing — Market: Indian stocks — Timeframe: yearly — Entry: exclude/short-list to avoid — Stop/Exit: n/a — Conditions: as stated — Data needed: fundamentals — Testable: partly (compare forward returns of flagged vs rest) — Claim: these underperform — Clarity: high
- R3: Forensic red flags — rising capitalised costs and front-booked revenue (proxies: capitalised expenses/CWIP growth > revenue growth, receivables growth > revenue growth, OCF/PAT < 1 persistently) — Type: investing — Market: Indian stocks — Timeframe: yearly — Entry: avoid flagged — Stop/Exit: n/a — Conditions: proxies are our proposal — Data needed: balance sheet + cash flow — Testable: partly — Claim: current-cycle risk — Clarity: medium
- R4: Cement margins vs crude — when crude/energy prices fall or normalise, go long cement stocks — Type: macro — Market: cement stocks — Timeframe: monthly — Entry: crude down X% (not given) — Stop/Exit: number not given — Conditions: as stated — Data needed: Brent, coal/petcoke prices, cement stock prices — Testable: partly — Claim: margins expand, stocks rally next year — Clarity: medium

C. Forecasts to track (noted 2026-12-22)
- Small caps to get re-rating in 2027 (quality leaders); cement rally next year if crude normalises; India continues as fast-earnings-growth market.

D. Comment
Concrete fundamentals screens (PE 100-150 + no OCF 3-5 yrs = avoid; earnings up/PE down = buy). The 80% energy-cost figure looks wrong.

---

### Video 10: Top 20 Stocks Picks LIVE | CNBC Awaaz | Anuj Singhal | CNBC Awaaz. | Uvg_ccTcHW4
Useful: PARTLY

A. Key points
1. Nifty 50 rebalancing effective from that day's close (monthly expiry day): BSE Ltd included — passive inflow ~$600-750 million; Wipro excluded after ~3 decades — outflow ~$200-250 million; adjustments play out towards the close.
2. Expiry day: call writers dominate, put writers weak.
3. Brent "106" (transcript may be wrong; other videos in this packet say crude below 85); silver fell 5% below $61.
4. Coal India: coal stock at thermal plants at 3-year record low.
5. Fans: 48% of rural electricity consumption is fans vs 16% urban (claim as heard); Orient Electric gets 70% of sales from fans; Crompton premium range → margin expansion expected.
6. NCC: ₹177 crore drinking-water order (Andhra Pradesh). Eternal: −3.5% previous day, fresh breakdown, back near 2020 levels (as heard), fragile structure.
7. Block deals: Clean Max — Augment India sold 85 lakh shares; absorbed by Goldman, ICICI Pru Life, HSBC infra fund etc.; stock fell only 1.5% in a bad market → watch. Bliss GVS — Anupam Rasayan bought 22.5 lakh shares at ₹723 (controlling stake), MD resigning.
8. TCI board meet for share buyback.
9. One stock (name not clear): weekly bullish engulfing — buy above 1300, stop 1290.
10. "Confidence rises only if market closes at the day high."

B. Rules
- R1: Nifty 50 inclusion/exclusion flow trade — stock added: buy from announcement, exit at effective-date close; excluded: avoid/short into effective date; test post-effective reversal too — Type: swing/event — Market: Nifty 50 constituents — Timeframe: daily — Entry: announcement date (or N days before effective date) — Stop: number not given — Exit: effective-date close — Conditions: inflow ~$600-750 mn (BSE), outflow ~$200-250 mn (Wipro) — Data needed: index change history with announcement/effective dates, daily prices — Testable: yes — Claim: passive flows move prices into close — Clarity: high
- R2: Block deal absorbed on weak day — large seller block absorbed by institutions with stock down ≤ 1.5% on a falling market → relative strength watch/long — Type: swing — Market: Indian stocks — Timeframe: daily — Entry: next day (trigger not given) — Stop/Exit: number not given — Conditions: market down; stock fall ≤ 1.5% — Data needed: NSE block/bulk deal data, daily prices — Testable: partly — Claim: strength — Clarity: medium
- R3: Weekly bullish engulfing breakout — buy above engulfing high (1300), stop 1290 — Type: swing — Market: stocks — Timeframe: weekly — Entry: buy-stop above weekly engulfing high — Stop: ~0.8% below entry (1290 vs 1300) / below trigger — Exit: number not given — Conditions: bullish engulfing on weekly — Data needed: weekly OHLC — Testable: partly (exit missing) — Claim: none — Clarity: medium
- R4: Controlling-stake acquisition by strategic buyer (bulk buy at fixed price, e.g., 22.5 lakh @ ₹723) → event long — Type: swing/event — Market: stocks — Timeframe: daily — Entry: next day — Stop/Exit: number not given — Conditions: acquirer takes control — Data needed: bulk deal + corporate announcements — Testable: partly — Claim: none — Clarity: low

C. Forecasts to track (noted 2026-12-22; video date unknown)
- BSE Ltd inflow / Wipro outflow at effective-date close of the Nifty 50 change.
- TCI buyback board decision; Coal India focus; Eternal weak.

D. Comment
The index-inclusion flow is a classic but testable event study on our data (we can list past Nifty 50 changes). Most other items are news.

---

### Video 11: Open Interest Trading Strategy by Tushar Ghone | Money Making Trading Courses By Tushar Ghone | XcNyOImBGOg
Useful: YES

A. Key points
1. Volume counts every transaction; OI counts open contracts (example walk-through: OI 1 with volume 2; OI 3 with volume 5). Rising OI = rising interest. All derivatives go to zero at expiry.
2. Option sellers need ~10x margin vs buyers (buy ₹15,000 vs sell ₹1.5 lakh margin) → sellers are the powerful side that can drive the market.
3. Example: big player sells 1 lakh contracts of OTM 25,000 call at ~₹35-50 premium; if expiry at 25,100 the seller loses ~₹65 per unit (100 intrinsic − 35 premium) → seller defends 25,000 (can even sell index/cash to keep it below).
4. If a call strike shows ~20 lakh OI vs ~3 lakh at neighbouring strikes → that strike is resistance till expiry.
5. Repeated attempts at the wall slowly reduce call OI; on breakout, call OI drops and put OI builds at the same strike → it becomes support.
6. Example support: 24,500 with call OI ~1 lakh but large put OI → buying near 24,500 before expiry.
7. In normal conditions OI support/resistance works very well (sometimes better than technicals). In extreme fear/excitement (elections, rate cut, war) OI does not help; even 20-30 lakh OI gets run over.
8. Never ignore technical support/resistance; combine with OI.

B. Rules
- R1: Dominant OI strikes contain expiry — strike with call OI ~6x+ the neighbours (20 lakh vs 3 lakh) = resistance till expiry; dominant put OI strike = support — Type: options — Market: Nifty/Bank Nifty — Timeframe: weekly expiry — Entry: sell call spreads/avoid longs at dominant call strike; buy/sell puts at dominant put strike (direction per wall) — Stop: index close beyond wall — Exit: expiry — Conditions: dominance ratio ~6x (20 vs 3 lakh example); normal (non-event) weeks — Data needed: daily option chain OI by strike, expiry dates — Testable: yes — Claim: OI walls work very well in normal conditions — Clarity: high
- R2: Wall role reversal — after breakout above call wall with call OI unwinding and put OI building at same strike, that strike becomes support; buy dips to it — Type: options/intraday — Market: Nifty — Timeframe: intraday/daily — Entry: dip to old wall after breakout — Stop: close back below (our proposal) — Exit: next call wall — Conditions: call OI falling + put OI rising at the strike — Data needed: intraday/daily OI by strike — Testable: yes — Claim: market takes support at old wall — Clarity: medium
- R3: Event-week filter — do not use OI walls in weeks with major events (election results, RBI/Fed rate decision, war) — Type: options — Market: Nifty — Timeframe: weekly — Entry/Stop/Exit: n/a (filter) — Conditions: event calendar — Data needed: event dates + R1 results — Testable: yes (compare R1 hit-rate event vs non-event weeks) — Claim: OI fails in fear/excitement — Clarity: high

C. Forecasts to track
- None.

D. Comment
Gives a concrete dominance example (20 lakh vs 3 lakh) and an explicit failure condition (event weeks) — both testable. Logic note: sellers "defending" by selling the cash index is narrative, not proven.

---

### Video 12: पूरे YouTube पर ऐसा Option Chain कोई नहीं सिखाएगा! | CA. Sumeet Mongia | CA Sumeet Mongia | iB3eu3JI4tg
Useful: PARTLY

A. Key points
1. Use call/put OI and change in OI to find strong resistance/support; strongest where most capital is at risk for writers.
2. Mark levels on expiry eve; on expiry day check whether OI and change in OI keep increasing at the same strikes (Gemini says Wednesday/Thursday — weekday depends on current expiry calendar).
3. Call OI + change in OI continuously rising → strong resistance; put OI + change rising → strong support.
4. Gemini's two rules are fine in direction but stops are vague; merged and made exact below.

B. Rules
- R1: Expiry-eve OI level persistence — mark max call-OI and max put-OI strikes at expiry-eve close; if on expiry day OI and change in OI keep rising at the same strikes, expect expiry close between them; sell OTM beyond them / book profits at them — Type: options — Market: Nifty — Timeframe: expiry day — Entry: after first 30-60 min confirmation of rising OI at same strikes (time not given) — Stop: index trades beyond the strike by X (not given) — Exit: expiry close — Conditions: OI and change OI both rising at those strikes — Data needed: EOD + intraday option chain on expiry eve and expiry day — Testable: yes — Claim: market unlikely to cross strong walls — Clarity: medium

C. Forecasts to track
- None.

D. Comment
Overlaps V11 R1; adds the "same strikes still building on expiry day" confirmation step. No numbers given.

---

### Video 13: Intraday Trading का Secret! Best Sectorial Strategy for Big Profits | Bazaar Ke Mahir | ibO1Sp1bess
Useful: YES

A. Key points
1. Three steps: stock selection, setup, action with risk management.
2. Sector selection: at 9:25 check NSE advances vs declines; if declines more → choose the weakest sectors (sort sector indices by % change); if advances more → strongest. 11 sector indices used (e.g., financial services, FMCG, private bank, auto, IT, media, energy, realty, pharma ...; ignore GIFT Nifty and Nifty futures rows).
3. Short setup (5-min): "master candle" = first 5-min red candle closing below previous-day low (PDL); "confirmation candle" = next 5-min candle also red (back-to-back red).
4. If the master candle is larger than 3% → ignore, move to next stock.
5. Confirmation candle's high-low range must be ≤ 1% of stock price (e.g., range ₹2 on a ₹200 stock is fine).
6. Short below the confirmation candle low; stop at its high.
7. Exit: immediate target 1:2 — book half; move stop to cost (breakeven) and hold rest till 15:15. Alternative: trail with 10 EMA — exit when a green candle closes above 10 EMA (exit above its high). Speaker prefers 1:2 half (or 30% booked) + rest till 15:15.
8. Long mirror: first 5-min candle closes above PDH (master), next green (confirmation), same 3% and 1% limits, buy above confirmation high, stop its low, same exits.
9. Examples: Saregama master 2.82% but second candle green → skip; 2.40% then green → skip; valid one: master 1.68%, confirmation 0.8% → short.
10. Position size from confirmation-candle range (risk per trade amount not given); avoid random trades in the last 15 minutes.

B. Rules
- R1: PDL two-red-candle short in weakest sector — Type: intraday — Market: NSE F&O/sector stocks — Timeframe: 5-min — Entry: on a declines>advances day (check 9:25), in stocks of the weakest sector: 5-min red candle closes below PDL (master, size ≤ 3%), next candle red (confirmation, range ≤ 1% of price); short below confirmation low — Stop: confirmation high — Exit: half at 2R, rest stop to cost and exit 15:15 — Conditions: as stated — Data needed: 5-min OHLC stocks, sector indices, A/D at 9:25 — Testable: yes — Claim: 1:10 to 1:20 sometimes available by holding till 15:15 — Clarity: high
- R2: PDH two-green-candle long in strongest sector (mirror) — Type: intraday — Market: as R1 — Timeframe: 5-min — Entry: advances>declines; master closes above PDH (≤ 3%), confirmation green (range ≤ 1%); buy above confirmation high — Stop: confirmation low — Exit: half 2R, rest to 15:15 with cost stop — Conditions: as stated — Data needed: as R1 — Testable: yes — Claim: as R1 — Clarity: high
- R3: Exit comparison — (a) half at 2R + rest breakeven stop till 15:15 vs (b) 10-EMA trail (exit when candle closes back across 10 EMA) — Type: intraday — Market: as R1 — Timeframe: 5-min — Entry: R1/R2 — Stop: as R1 — Exit: variants a/b — Conditions: none — Data needed: 5-min OHLC — Testable: yes — Claim: holding till 15:15 gives more — Clarity: high
- R4: Opening breadth + sector momentum alone — at 9:25, the top/bottom sector by % change continues in the same direction till close — Type: intraday — Market: NSE sector indices — Timeframe: 9:25 to close — Entry: 9:25 — Stop: number not given — Exit: 15:15 — Conditions: A/D direction agrees with sector — Data needed: 5-min sector indices + A/D — Testable: yes — Claim: implied by method — Clarity: medium

C. Forecasts to track
- None.

D. Comment
The most complete rule set in this packet (all filters numeric: 3%, 1%, 2R, 15:15, 10 EMA). Weakness: "1:10 / 1:20" is an anecdotal claim; risk per trade not given.

---

### Video 14: Top 20 Stocks Picks LIVE | CNBC Awaaz | CNBC Awaaz. | o1r1F77W5rg
Useful: PARTLY

A. Key points
1. Cues: US futures +0.5% faded; actual session −1% each; Kospi/Japan/Taiwan ~−2%; crude below 85 (83); bond yields and dollar index cooling between 15:30-16:00 previous day; GIFT Nifty soft.
2. IT conditional longs: HCL Tech (critical zone 1535-1540) and Persistent (6406) if Nifty IT holds 33,600-33,700 after open or goes above 34,200.
3. Oracle +10% in US on results → focus on Indian-listed Oracle (OFSS) the next day.
4. One stock (name unclear, "बीएल"): call writers exited all 420-430 calls; closed at the highest cluster of CY26 H2 (since 19 June); six-month range breakout; earlier breakout 27 Nov from a multi-month falling channel.
5. New-age: Eternal and Nykaa "finest structures"; one at 376.80 near post-IPO high ~420 (as heard).
6. Juniper Hotels: Bengaluru property 6.5 acres, 238 rooms, phase 2 adds ~300; promoter holding >75% must meet MPS; board meet on 18th (Friday); already +5%.
7. Apollo Hospitals: inverted head-and-shoulders since 4 Aug; short covering with 2.43% OI shed; rising channel since Sep 2021; above 9600 more aggressive.
8. Coromandel: closed 2109 (+₹60, +5.25%), highest cluster of CY26 H2; after cooling-off, 2050-2060 zone (rest cut).
9. Delhivery: Nov reversal 365 → ~478; rounding bottom, neckline 478-480; OI build-up 0.63%; 480 = breakout.
10. Eicher Motors: 8460 ATH close, OI build-up 1.91%, cup-and-handle breakout; hold above 8460; even 8400 dip buyable.
11. CreditAccess Grameen: AUM jump "185%" YoY (later "18.5%" — transcript may be wrong; likely 18.5%), sequentially flat, early delinquencies rising → kept red/avoid.
12. HPCL: 394; flag; supply 390-395; flag upper edge 396-398; above it next supply ~418. Falling crude favours auto, OMCs, logistics.
13. Info Edge: close ~1300, crossed supply trajectory since 22 Sep, aggressive build-up.

B. Rules
- R1: Futures price-OI classification — price up + OI up (long build-up, e.g., Eicher +1.91%, Delhivery +0.63%) → continuation; price up + OI down (short covering, e.g., Apollo −2.43%) → weaker/short-lived — Type: swing — Market: F&O stocks — Timeframe: daily — Entry: next open after signal day — Stop: number not given — Exit: number not given (test 1/3/5/10 days) — Conditions: OI % change thresholds not given — Data needed: daily futures OI + price — Testable: yes — Claim: build-up supports breakout — Clarity: medium
- R2: Range-high cluster close + call-writer exit → breakout long — close at highest close-cluster of 6-month range while call OI at nearby strikes unwinds — Type: swing — Market: F&O stocks — Timeframe: daily — Entry: next day — Stop: number not given — Exit: number not given — Conditions: 6-month range; call OI exits at strikes just above — Data needed: daily prices + stock option OI — Testable: partly — Claim: breakout on breakout — Clarity: medium
- R3: Falling crude → long OMCs (HPCL/BPCL/IOC), auto, logistics — Type: macro — Market: sector stocks — Timeframe: daily/weekly — Entry: after crude falls (size not given; crude at 83-85 here) — Stop/Exit: number not given — Conditions: crude decline — Data needed: Brent daily + stock prices — Testable: partly — Claim: these benefit (note V2 says rising crude helps pure refiners — test both) — Clarity: medium
- R4: US-peer earnings spillover — when a US company jumps on results (Oracle +10%), trade its Indian-listed subsidiary/peer next day — Type: intraday/swing — Market: Indian stocks with US parents/peers — Timeframe: daily — Entry: next Indian open — Stop/Exit: number not given — Conditions: US move ≥ 10% (his example) — Data needed: US + Indian daily prices, parent-peer map — Testable: partly — Claim: Indian peer re-rates — Clarity: medium

C. Forecasts to track (noted 2026-12-22; video date unknown)
- HCL Tech above 1535-1540 if Nifty IT holds 33,600-33,700 or > 34,200; Persistent from 6406.
- Apollo aggressive above 9600; Delhivery breakout above 480; Eicher hold > 8460 (8400 dip buy); HPCL above 396-398 → ~418; Coromandel 2050-2060 zone after cool-off; Info Edge from ~1300.
- Juniper Hotels MPS board meet on 18th.

D. Comment
Useful as a source of testable F&O OI build-up vs short-covering rule; the rest is discretionary chart talk. Garbled AUM figure (185% vs 18.5%).

---

### Video 15: रात 2 बजे Trade Deal का ऐलान हुआ तो Share Market पर कैसा होगा असर? | Anil Singhvi | Zee Business | rTXvSyWy630
Useful: PARTLY

A. Key points
1. India-US trade deal likely; expected "respectable" for India.
2. That day: Nifty +175 and Sensex ~+125 extra at close after a red day; opened with gap above 26,000.
3. Since the 30 Nov high of 26,150, ~6-7 sessions (including that day) crossed 26,000 intraday but did not close/hold above it.
4. Life highs: 26,275 on "17 Sep 2024" (transcript may be wrong; the Nifty record was around 27 Sep 2024) and ~26,375 on 5 Jan "this year" (as heard).
5. A deal of this size should give at least ~400-500 points; if Nifty goes ~500 points up and sustains above 26,500 → permanent big breakout from a 2 to 2.25-year consolidation; new life highs in coming days.

B. Rules
- R1: Repeated intraday breach without close = supply; trade only on a daily close above the level — Type: swing — Market: Nifty — Timeframe: daily — Entry: first daily close above a level that was breached intraday ≥ 6 sessions without a close above — Stop: number not given — Exit: number not given — Conditions: 6-7 failed sessions — Data needed: daily OHLC — Testable: partly — Claim: none — Clarity: medium
- R2: Multi-year consolidation breakout — index close above prior life high after ≥ 2 years of consolidation → buy, expect sustained trend — Type: positional — Market: Nifty/indices/stocks — Timeframe: daily/weekly — Entry: close above life high (26,500 sustain for current case) — Stop: number not given — Exit: number not given — Conditions: consolidation ≥ 2 years (2-2.25 yrs) — Data needed: long daily/weekly history — Testable: partly — Claim: "permanent big breakout" — Clarity: medium

C. Forecasts to track (noted 2026-12-22; video date unknown)
- If trade deal is signed: Nifty above 26,000 next day; ~500-point rally; new life high in coming days; sustain above 26,500 = 2-year breakout.

D. Comment
Event commentary; the "N failed intraday breaches" and "≥2-year base breakout" are testable patterns across indices and stocks. Life-high date likely mis-heard.

---

### Video 16: Swing Trading की सबसे आसान Strategy! | Daily Chart देखने की जरूरत नहीं | Triple EMA Entry & Exit | HOLD with Priyank Live | tPf6LpcVhno
Useful: YES

A. Key points
1. Works on Nifty 50, Bank Nifty, Sensex, any index, gold/silver, stocks — any candlestick chart; 15-min usable for shorter swings.
2. Three EMAs: 30, 50, 100.
3. Condition 1: trade only near the zone where the three EMAs cross over.
4. Condition 2: after 30 EMA crosses, price retests any EMA, then breaks the retest swing high → entry on the first breakout (wait for two candle closes to avoid fakeout). Once 30 EMA has gone below (for shorts) it must stay below.
5. Condition 3: EMAs stacked in order at entry — long: 30 > 50 > 100; short: reverse. Claim: when you wait for break of structure, ~90% of the time all three are aligned.
6. Stop: retest swing low (long) / last swing high (short).
7. Target 1 = 1.5R. Target 2 = 3R (or own fixed rule 2.5R/3.5R/4R).
8. Trailing: (a) soft — exit fully when price closes beyond the 50 EMA against the trade; (b) hard trailing stop at the 100 EMA.
9. Examples: 4.7R by 50-EMA exit; 7.2R if booked near the low; claim "minimum 4-5R in most cases" with correct trailing (claim).

B. Rules
- R1: Triple-EMA (30/50/100) break-of-structure long — Type: swing — Market: indices, stocks, gold/silver — Timeframe: 15-min / 1-hour / daily (vary) — Entry: near EMA crossover zone, after 30 EMA crosses up, price retests an EMA, then two candle closes above the retest swing high; EMAs aligned 30>50>100 — Stop: retest swing low — Exit: 1.5R partial, 3R second; rest trail (exit on close below 50 EMA or stop at 100 EMA) — Conditions: alignment required — Data needed: OHLC at chosen timeframe — Testable: yes — Claim: 4-5R minimum in most cases; 90% alignment at BOS — Clarity: high
- R2: Triple-EMA short (mirror) — Type: swing — Market: as R1 — Timeframe: as R1 — Entry: 30 EMA crosses down and stays below, retest, two closes below retest swing low; 30<50<100 — Stop: last swing high — Exit: 1.5R / 3R / trail on close above 50 EMA or stop at 100 EMA — Conditions: as stated — Data needed: OHLC — Testable: yes — Claim: as R1 — Clarity: high
- R3: Exit variant comparison — fixed 1.5R+3R vs 50-EMA close exit vs 100-EMA hard trail — Type: swing — Market: as R1 — Timeframe: as R1 — Entry: R1/R2 — Stop: as R1 — Exit: variants — Conditions: none — Data needed: OHLC — Testable: yes — Claim: trailing gives 4.7R-7.2R in examples — Clarity: high

C. Forecasts to track
- None.

D. Comment
Fully mechanical with three exit variants — good for a parameter sweep (EMA sets around 30/50/100, timeframes). Weakness: "4-5R minimum" and "90%" are unproven claims from selected examples.

---

### Video 17: (no title) | (no channel) | wMDiYEU3R3c
Useful: PARTLY

A. Key points
1. Nifty faced repeated resistance at 23,900-23,970; 24,000 = OTM call strike the market could not break; market between 23,950 and 24,000.
2. Data at 24,000 strike (as read): 10:00 — call OI 2.14 cr, change +30 lakh; put OI 1.24 cr, change +49 lakh. 10:45 — call OI 2.16 cr, change +32 lakh; put OI 1.54 cr. 11:00/11:15 (both labels used) — call OI 2.22 cr, change +38 lakh; put OI 1.62 cr, change +88 lakh.
3. Put-side OI at the resistance strike increased many times faster than call-side → resistance likely to break upward (chart then showed the break).
4. If call OI/change had risen faster than put, 24,000 would have held as resistance.

B. Rules
- R1: Resistance-strike OI race — at a resistance strike, if change in put OI rises much faster than change in call OI over ~1 hour (e.g., put change +49 → +88 lakh vs call +30 → +38 lakh, 10:00-11:00), expect breakout above that strike; reverse → resistance holds — Type: intraday/options — Market: Nifty — Timeframe: 15-min snapshots — Entry: on index breakout above the strike (trigger not given) — Stop: number not given — Exit: number not given — Conditions: ratio of put-change growth to call-change growth (threshold not given; here ~39 lakh vs ~8 lakh added) — Data needed: intraday OI snapshots by strike, index 1-5 min — Testable: partly — Claim: resistance breaks when put writing dominates — Clarity: medium

C. Forecasts to track
- None.

D. Comment
Gives real numbers for an "OI race" at one strike — codable if we collect intraday option-chain snapshots. Single example; timestamp labels inconsistent.

---

### Video 18: Rakesh Jhunjhunwala: Forever Here | India's Big Bull Remembered | The BroadView with Nikunj Dalmia | xw-3tMWJVlE
Useful: PARTLY

A. Key points
1. Long-term belief in India growth and equity (30-40 years) — generic.
2. Pick businesses with very large market size, real customer value, growing profits/cash flows, good entrepreneurs, bought cheap — generic quality-value.
3. Trading: go long with momentum, cut losses fast when market falls (Gemini's "add infinitum" is unclear — likely garbled; ignore).
4. Treat crises (COVID-type) as temporary: accumulate good businesses like hotels/aviation in panic — specific valuation anchor mentioned: when valuations match land/construction (replacement) cost.
5. Defence long-term bullish; 2015 view that India becomes a big defence exporter (Gemini says "largest" — likely exaggerated).

B. Rules
- R1: Crisis replacement-cost buy — during a systemic panic, buy leading hotel/travel stocks when market cap ≈ replacement cost of land + construction (EV per room vs build cost per room) — Type: investing — Market: Indian hotel/travel stocks — Timeframe: monthly — Entry: panic + EV/room ≤ replacement cost/room (cost figure not given) — Stop: number not given — Exit: long-term recovery (not given) — Conditions: crisis (e.g., 2020) — Data needed: market cap, debt, room counts, construction cost per room — Testable: partly — Claim: recovery and consumption boom — Clarity: low

C. Forecasts to track
- None (2015 defence-export view is historical).

D. Comment
Only the replacement-cost anchor for crisis buying is specific; momentum and quality points are generic and skipped. Gemini notes, no numbers.

---

## Top 10 most promising rules (Packet_2026-12-22_02)
1. V13-R1/R2 PDL/PDH two-candle sector setup — every filter numeric (3%, 1%, 2R, 15:15), testable on 5-min data across all F&O stocks.
2. V16-R1/R2 Triple EMA 30/50/100 break-of-structure — mechanical entry/stop/three exit variants; sweep EMAs and timeframes.
3. V8-R1/R2 PDH/PDL liquidity sweep with volume ≥ 1.5x — precise reversal rule with first-hour filter.
4. V5-R1 5-min 200-EMA pullback long with 14:00 cut-off — clear, codable, 2R target.
5. V10-R1 Nifty 50 inclusion/exclusion flow event — classic, testable with our index-change list; dollar flows given.
6. V11-R1 + R3 Dominant OI strikes contain expiry, except event weeks — gives a dominance ratio and an explicit failure condition.
7. V6-R1 (+ Packet_01 V13-R1) Large gap-down into support reversal — two independent calls; daily data test.
8. V14-R1 Futures long build-up vs short covering — needs only daily F&O OI; broad cross-sectional test.
9. V9-R1/R2 Small-cap earnings-up/PE-down + OCF screen and the PE 100-150/no-OCF avoid list — fundamentals-based, long horizon.
10. V4-R1/R3 Asymmetric weekly condor with −12% week filter — fully specified; port strikes in % to Nifty weekly options.

## CSV
```csv
packet,video_id,title,rule,type,market,timeframe,entry,stop,exit,conditions,data_needed,testable,claim,clarity
Packet_2026-12-22_02,-Mm1MkDT-OQ,"Option Chain se samjhen Market ki chaal - Tushar Ghone","Book profit at max-OI wall (highest call OI for longs, highest put OI for shorts)",options,Nifty,intraday,"technical entry (not specified)","number not given","at the max-OI strike","wall = highest OI strike","intraday option-chain OI snapshots, 1-5 min index prices",yes,"30-40 point pullback from the wall",medium
Packet_2026-12-22_02,-Mm1MkDT-OQ,"Option Chain se samjhen Market ki chaal - Tushar Ghone","Wall break plus time spent beyond it = OI shifts to next strike = continuation",intraday,Nifty,intraday,"after price holds beyond the wall (hold time not given)","back inside wall (our proposal)","next max-OI strike","OI migrating to next strike","intraday OI by strike",partly,"old wall then likely broken",low
Packet_2026-12-22_02,-Mm1MkDT-OQ,"Option Chain se samjhen Market ki chaal - Tushar Ghone","IV/VIX regime: 13-16 normal; 22-23 or more = high-volatility/event regime",options,"Nifty options",daily,"regime switch (use not specified)","number not given","number not given","VIX bands 13-16 and >=22","India VIX daily",partly,"high IV = big event likely",medium
Packet_2026-12-22_02,-Mm1MkDT-OQ,"Option Chain se samjhen Market ki chaal - Tushar Ghone","Avoid stock options with bid-ask spread of 1 point or more",options,"stock options",any,"not applicable","not applicable","not applicable","spread >= 1 point = skip","bid-ask quotes",no,"none",high
Packet_2026-12-22_02,-NBwo4jmqmQ,"Sushil Kedia Stock Picks - CNBC Awaaz","Nifty-50 constituent breadth: ~45 bullish vs ~5 bearish = Nifty dips limited/bought",positional,Nifty,"daily/weekly","buy Nifty dips when bullish count >= 45 of 50 (setup definition not given; proxy % above 50/200 DMA)","number not given","number not given","count threshold 45/50","daily OHLC of 50 constituents",partly,"Nifty volatility will be bought",medium
Packet_2026-12-22_02,-NBwo4jmqmQ,"Sushil Kedia Stock Picks - CNBC Awaaz","Laggard catch-up: Nifty that lagged global indices outperforms in global correction",macro,"Nifty vs global indices","weekly/monthly","number not given","number not given","number not given","relative underperformance lookback not given","Nifty and global index history",partly,"Nifty moves out of phase",low
Packet_2026-12-22_02,-NBwo4jmqmQ,"Sushil Kedia Stock Picks - CNBC Awaaz","Rising crude = higher pure-refiner margins = bullish HPCL/BPCL",macro,"refiner/OMC stocks",weekly,"number not given","number not given","number not given","crude rising (contradicts falling-crude-helps-OMC view; test both)","Brent daily, HPCL/BPCL prices",partly,"refinery margins rise with crude",low
Packet_2026-12-22_02,0doOXoCKzuY,"Outlook 2027 - Anand Rathi - Anil Singhvi","After index crosses life high post consolidation, early-leading sectors lead the new bull run",positional,"Nifty sectors/stocks",monthly,"buy top relative-strength sectors in first N months after new ATH (N not given)","number not given","number not given","index new ATH after consolidation","index and sector history",partly,"new leaders emerge in new bull runs",low
Packet_2026-12-22_02,2ziepXIM-uY,"Bitcoin Weekly Option Selling Strategy - Rolling Credit Spread","Asymmetric weekly condor: sell 2x put spot-4000 (-6.4%), buy 2x put spot-5500 (-8.8%), sell 1x call spot+1500 (+2.4%), buy 1x call spot+2000 (+3.2%)",options,"BTC weekly options (port to Nifty weekly in %)",weekly,"~7 days before expiry","adjustment rule (crash roll)","hold to expiry","normal weeks","option prices by strike and expiry",yes,"5-year back-test 55 out of ... (incomplete)",high
Packet_2026-12-22_02,2ziepXIM-uY,"Bitcoin Weekly Option Selling Strategy - Rolling Credit Spread","Crash roll: close all four legs and re-open same structure centred on new spot",options,"BTC weekly options",weekly,"re-open at lower strikes","crash trigger size not given","expiry","very bearish crash (threshold not given)","option prices",partly,"limits loss",medium
Packet_2026-12-22_02,2ziepXIM-uY,"Bitcoin Weekly Option Selling Strategy - Rolling Credit Spread","After a ~12% weekly fall, next week sell call side only; week 3 resume full structure",options,"BTC weekly options",weekly,"call spread only in week after -12% week","expiry","expiry","prior week return <= -12%","weekly prices and options",yes,"avoids repeat crash losses",high
Packet_2026-12-22_02,2ziepXIM-uY,"Bitcoin Weekly Option Selling Strategy - Rolling Credit Spread","Size up 2.5x-3x the week after a losing week (martingale; high risk)",options,"BTC weekly options",weekly,"next week with 2.5x or 3x size","as base structure","as base structure","previous week loss","option prices",yes,"recovers losses",high
Packet_2026-12-22_02,FqKZ1-I2__4,"The Most Powerful Moving Average Strategy for Intraday Trading - Dhan","5-min 200-EMA pullback long: buy close of first green candle after stop-hunt wick into 200 EMA zone",intraday,"Indian stocks/indices",5-min,"uptrend (price>200 EMA, 20 EMA>200 EMA), pullback to 200 EMA, green candle close after wick","just below 200 EMA / below wick (example 48 points)","2R (or 3R); square off by close","no new trades after 14:00","5-min OHLC",yes,"none",high
Packet_2026-12-22_02,FqKZ1-I2__4,"The Most Powerful Moving Average Strategy for Intraday Trading - Dhan","5-min 200-EMA failed-retest short after close below 200 EMA",intraday,"Indian stocks/indices",5-min,"short when pullback to 200 EMA fails after close below it","above retest high / above 200 EMA","2R","200 EMA falling; no trades after 14:00","5-min OHLC",yes,"none",medium
Packet_2026-12-22_02,FqKZ1-I2__4,"The Most Powerful Moving Average Strategy for Intraday Trading - Dhan","Scanner: 5-min 20 EMA > 200 EMA and close < 20 EMA = pullback watchlist",intraday,stocks,5-min,"feeds 200-EMA pullback long","as pullback long","as pullback long","as stated","5-min OHLC universe",partly,"none",high
Packet_2026-12-22_02,GBS93ZD704c,"Why Is GIFT Nifty Weak Despite Falling Crude - Anil Singhvi","Large gap-down (~150-175 Nifty points) into support = buy for intraday reversal",intraday,"Nifty, Bank Nifty","daily/intraday","buy in support zone after gap-down; scale in at two levels (25,800 and 25,700 example)","number not given","resistance zone or close","gap ~150-175 points (~0.6-0.7%)","daily/intraday OHLC",yes,"big gap-down changes direction",medium
Packet_2026-12-22_02,GbKTovpiPa4,"9:15 AM Par Fast Option Chain Kaise Read Kare - Bullish Bharat","Opening 5-min ATM OI bias: put OI up and call OI down by 9:20 = long-only day (reverse = short-only)",intraday,"Nifty/Bank Nifty",5-min,"long on breakout or at support after 9:20","number not given","number not given (test hold till 15:15)","OI change direction at ATM in first 5 min","option-chain OI snapshots 9:15/9:20, 5-min prices",partly,"avoids trading against day direction",medium
Packet_2026-12-22_02,GbKTovpiPa4,"9:15 AM Par Fast Option Chain Kaise Read Kare - Bullish Bharat","Support entry only within 10-20 points of the put-OI support strike",intraday,Nifty,1-5 min,"price within 10-20 points of strike","number not given","number not given","put OI building at that strike","intraday OI and prices",partly,"none",high
Packet_2026-12-22_02,GbKTovpiPa4,"9:15 AM Par Fast Option Chain Kaise Read Kare - Bullish Bharat","No-trade zone when ATM call OI roughly equals put OI",intraday,Nifty,intraday,"none","not applicable","not applicable","call/put OI ratio near 1 (band not given)","intraday OI",partly,"no direction; breakouts fail",medium
Packet_2026-12-22_02,GbKTovpiPa4,"9:15 AM Par Fast Option Chain Kaise Read Kare - Bullish Bharat","Two-strike confirmation: act only when 2+ adjacent strikes give same OI signal",intraday,Nifty,intraday,"number not given","number not given","number not given","2+ strikes agree","intraday OI",partly,"single-strike OI can change anytime",medium
Packet_2026-12-22_02,J5i5g2nUP_M,"Operator Candles Strategy - Smart Money Trap","PDL sweep-and-reclaim long: 15-min candle below PDL closes back above with long lower wick and volume >= 1.5x avg",intraday,"Nifty/Bank Nifty/stocks","15-min + 1/3-min","after candle close, on first higher high on 1-3 min (simple test: next bar breaks candle high)","below wick low","PDH or next liquidity zone","volume >= 1.5x average (2-3x stronger); best in first hour; skip news events","1/3/15-min OHLCV",yes,"high-probability reversal",high
Packet_2026-12-22_02,J5i5g2nUP_M,"Operator Candles Strategy - Smart Money Trap","PDH sweep-and-reject short (Bank Nifty PDH 52,500 example)",intraday,"Nifty/Bank Nifty/stocks",15-min,"after candle trades above PDH and closes back below, on lower-TF lower low","above wick high","PDL or next liquidity zone","volume >= 1.5x average","1/3/15-min OHLCV",yes,"high-probability sell",high
Packet_2026-12-22_02,J5i5g2nUP_M,"Operator Candles Strategy - Smart Money Trap","Big-bar breakout valid only with volume >= 1.5x average",intraday,"stocks/index",15-min,"close of big-body candle beyond key level with volume >= 1.5x avg","number not given (candle low proposed)","number not given","small or no wick (size not given)","15-min OHLCV",partly,"breakout without volume = fake",medium
Packet_2026-12-22_02,J5i5g2nUP_M,"Operator Candles Strategy - Smart Money Trap","First-hour filter: operator candles in 9:15-10:15 are strongest",intraday,"Nifty/Bank Nifty/stocks",15-min,"apply sweep/big-bar rules in first hour vs later","as sweep rules","as sweep rules","none","1/3/15-min OHLCV",yes,"first hour most powerful",high
Packet_2026-12-22_02,NskAF1wjzZg,"Outlook 2027 - Pankaj Tibrewal - Anil Singhvi","Small-cap screen: earnings growth > 0 with PE falling, plus positive OCF for 3-5 years, low debt, sector leader",investing,"Indian small caps","yearly/quarterly rebalance","screen-based buy","number not given","re-rating or quality break (not given)","universe profits +25% with PE compression; good promoter (qualitative)","EPS, PE, OCF, debt",partly,"next-leg re-rating",medium
Packet_2026-12-22_02,NskAF1wjzZg,"Outlook 2027 - Pankaj Tibrewal - Anil Singhvi","Avoid list: PE 100-150 with no operating cash flow for 3-5 years; 15-25x revenue without cash flow",investing,"Indian stocks",yearly,"exclude flagged stocks","not applicable","not applicable","as stated","fundamentals",partly,"these underperform",high
Packet_2026-12-22_02,NskAF1wjzZg,"Outlook 2027 - Pankaj Tibrewal - Anil Singhvi","Forensic flags: capitalised costs and front-booked revenue (proxies: capex/CWIP or receivables growing faster than revenue, OCF/PAT persistently < 1)",investing,"Indian stocks",yearly,"avoid flagged stocks","not applicable","not applicable","proxies are our proposal","balance sheet and cash flow data",partly,"current-cycle risk",medium
Packet_2026-12-22_02,NskAF1wjzZg,"Outlook 2027 - Pankaj Tibrewal - Anil Singhvi","Falling/normalising crude and energy = cement margins expand = long cement",macro,"cement stocks",monthly,"after crude/energy decline (size not given)","number not given","number not given","energy share of cost quoted as 80% (transcript may be wrong)","Brent, coal/petcoke, cement stock prices",partly,"cement rally next year",medium
Packet_2026-12-22_02,Uvg_ccTcHW4,"Top 20 Stocks Picks LIVE - CNBC Awaaz (Anuj Singhal)","Nifty 50 inclusion/exclusion flow: buy added stock from announcement to effective-date close; avoid/short excluded",swing,"Nifty 50 constituents",daily,"announcement date (or N days before effective date)","number not given","effective-date close; also test post-effective reversal","inflow ~$600-750 mn (BSE Ltd); outflow ~$200-250 mn (Wipro)","index change history with dates, daily prices",yes,"passive flows move prices into close",high
Packet_2026-12-22_02,Uvg_ccTcHW4,"Top 20 Stocks Picks LIVE - CNBC Awaaz (Anuj Singhal)","Block deal absorbed on weak market day with stock down <= 1.5% = relative strength",swing,"Indian stocks",daily,"next day (trigger not given)","number not given","number not given","market down; stock fall <= 1.5%; institutions bought block","NSE block/bulk deal data, daily prices",partly,"strength",medium
Packet_2026-12-22_02,Uvg_ccTcHW4,"Top 20 Stocks Picks LIVE - CNBC Awaaz (Anuj Singhal)","Weekly bullish engulfing: buy above high (1300), stop 1290",swing,stocks,weekly,"buy-stop above weekly engulfing high","~0.8% below entry (1290 vs 1300)","number not given","bullish engulfing on weekly chart","weekly OHLC",partly,"none",medium
Packet_2026-12-22_02,Uvg_ccTcHW4,"Top 20 Stocks Picks LIVE - CNBC Awaaz (Anuj Singhal)","Controlling-stake acquisition by strategic buyer (bulk buy 22.5 lakh @ Rs 723) = event long",swing,stocks,daily,"next day","number not given","number not given","acquirer takes control","bulk deal and corporate announcements",partly,"none",low
Packet_2026-12-22_02,XcNyOImBGOg,"Open Interest Trading Strategy by Tushar Ghone","Dominant OI strikes contain expiry: call OI ~6x neighbours (20 lakh vs 3 lakh) = resistance; dominant put OI = support",options,"Nifty/Bank Nifty","weekly expiry","sell call spreads / avoid longs at dominant call strike; mirror at dominant put strike","index close beyond wall","expiry","dominance ~6x neighbours; normal non-event weeks","daily option chain OI by strike, expiry dates",yes,"OI walls work very well in normal conditions",high
Packet_2026-12-22_02,XcNyOImBGOg,"Open Interest Trading Strategy by Tushar Ghone","Wall role reversal: after breakout with call OI unwinding and put OI building at same strike, strike becomes support",options,Nifty,"intraday/daily","buy dip to old wall after breakout","close back below (our proposal)","next call wall","call OI falling and put OI rising at the strike","intraday/daily OI by strike",yes,"market takes support at old wall",medium
Packet_2026-12-22_02,XcNyOImBGOg,"Open Interest Trading Strategy by Tushar Ghone","Event-week filter: OI walls fail in election/rate-decision/war weeks",options,Nifty,weekly,"not applicable (filter)","not applicable","not applicable","event calendar","event dates and OI wall results",yes,"OI fails in fear/excitement",high
Packet_2026-12-22_02,iB3eu3JI4tg,"Option Chain - CA Sumeet Mongia","Expiry-eve OI level persistence: if OI and change OI keep rising at expiry-eve max strikes on expiry day, expiry close stays between them",options,Nifty,"expiry day","after first 30-60 min confirmation (time not given); sell OTM beyond walls or book profit at walls","index beyond strike by X (not given)","expiry close","OI and change OI both rising at same strikes","EOD and intraday option chain on expiry eve and expiry day",yes,"market unlikely to cross strong walls",medium
Packet_2026-12-22_02,ibO1Sp1bess,"Intraday Trading Secret - Best Sectorial Strategy - BKM","PDL two-red-candle short in weakest sector",intraday,"NSE F&O/sector stocks",5-min,"declines>advances at 9:25; weakest sector; 5-min red closes below PDL (master <= 3%); next candle red (range <= 1% of price); short below its low","confirmation candle high","half at 2R; rest stop to cost, exit 15:15","master candle <= 3%; confirmation range <= 1%","5-min OHLC stocks, sector indices, A/D at 9:25",yes,"1:10 to 1:20 sometimes by holding till 15:15",high
Packet_2026-12-22_02,ibO1Sp1bess,"Intraday Trading Secret - Best Sectorial Strategy - BKM","PDH two-green-candle long in strongest sector (mirror)",intraday,"NSE F&O/sector stocks",5-min,"advances>declines; master closes above PDH (<= 3%); confirmation green (range <= 1%); buy above its high","confirmation candle low","half at 2R; rest stop to cost, exit 15:15","as short rule","5-min OHLC stocks, sector indices, A/D",yes,"as short rule",high
Packet_2026-12-22_02,ibO1Sp1bess,"Intraday Trading Secret - Best Sectorial Strategy - BKM","Exit comparison: half at 2R + breakeven till 15:15 vs 10-EMA trail exit",intraday,"NSE F&O/sector stocks",5-min,"PDL/PDH two-candle setups","confirmation candle extreme","variant a: 2R half + 15:15; variant b: close across 10 EMA","none","5-min OHLC",yes,"holding till 15:15 gives more",high
Packet_2026-12-22_02,ibO1Sp1bess,"Intraday Trading Secret - Best Sectorial Strategy - BKM","Opening breadth + sector momentum: top/bottom sector at 9:25 continues till close",intraday,"NSE sector indices","9:25 to close","9:25","number not given","15:15","A/D direction agrees with sector","5-min sector indices and A/D",yes,"implied by method",medium
Packet_2026-12-22_02,o1r1F77W5rg,"Top 20 Stocks Picks LIVE - CNBC Awaaz","Futures price-OI: price up + OI up (long build-up) continues; price up + OI down (short covering) weaker",swing,"F&O stocks",daily,"next open after signal day","number not given","number not given (test 1/3/5/10 days)","OI % thresholds not given (examples +1.91%, +0.63%, -2.43%)","daily futures OI and price",yes,"build-up supports breakout",medium
Packet_2026-12-22_02,o1r1F77W5rg,"Top 20 Stocks Picks LIVE - CNBC Awaaz","Close at highest cluster of 6-month range with call writers exiting nearby strikes = breakout long",swing,"F&O stocks",daily,"next day","number not given","number not given","6-month range; call OI unwinding at strikes just above","daily prices, stock option OI",partly,"breakout on breakout",medium
Packet_2026-12-22_02,o1r1F77W5rg,"Top 20 Stocks Picks LIVE - CNBC Awaaz","Falling crude = long OMCs, auto, logistics",macro,"sector stocks","daily/weekly","after crude falls (size not given; crude 83-85 here)","number not given","number not given","crude decline","Brent daily, stock prices",partly,"these sectors benefit",medium
Packet_2026-12-22_02,o1r1F77W5rg,"Top 20 Stocks Picks LIVE - CNBC Awaaz","US-peer earnings spillover: US company +10% on results = trade Indian-listed peer/subsidiary next day",swing,"Indian stocks with US parents/peers",daily,"next Indian open","number not given","number not given","US move >= 10% (example Oracle)","US and Indian daily prices, parent-peer map",partly,"Indian peer re-rates",medium
Packet_2026-12-22_02,rTXvSyWy630,"Trade Deal ka elaan - Anil Singhvi","Repeated intraday breach without close (6-7 sessions) = supply; trade only first daily close above",swing,Nifty,daily,"first daily close above level breached intraday >= 6 sessions without close","number not given","number not given","6-7 failed sessions (26,000 example)","daily OHLC",partly,"none",medium
Packet_2026-12-22_02,rTXvSyWy630,"Trade Deal ka elaan - Anil Singhvi","Multi-year base breakout: close above prior life high after >= 2 years consolidation = sustained trend",positional,"Nifty/indices/stocks","daily/weekly","close above life high (26,500 sustain in current case)","number not given","number not given","consolidation 2-2.25 years","long daily/weekly history",partly,"permanent big breakout; ~500-point rally on deal",medium
Packet_2026-12-22_02,tPf6LpcVhno,"Swing Trading Triple EMA Entry and Exit - HOLD with Priyank","Triple EMA 30/50/100 break-of-structure long",swing,"indices, stocks, gold/silver","15-min/1-hour/daily","near EMA crossover zone: 30 EMA crosses up, retest of an EMA, two closes above retest swing high; 30>50>100","retest swing low","1.5R partial, 3R second; trail: close below 50 EMA or stop at 100 EMA","EMAs aligned at entry","OHLC at chosen timeframe",yes,"4-5R minimum in most cases; 90% aligned at break of structure",high
Packet_2026-12-22_02,tPf6LpcVhno,"Swing Trading Triple EMA Entry and Exit - HOLD with Priyank","Triple EMA 30/50/100 short (mirror)",swing,"indices, stocks, gold/silver","15-min/1-hour/daily","30 EMA crosses down and stays below, retest, two closes below retest swing low; 30<50<100","last swing high","1.5R / 3R; trail: close above 50 EMA or stop at 100 EMA","EMAs aligned at entry","OHLC",yes,"as long rule",high
Packet_2026-12-22_02,tPf6LpcVhno,"Swing Trading Triple EMA Entry and Exit - HOLD with Priyank","Exit variants: fixed 1.5R+3R vs 50-EMA close exit vs 100-EMA hard trail",swing,"indices, stocks, gold/silver","15-min/1-hour/daily","triple EMA entries","retest swing extreme","variants as listed","none","OHLC",yes,"trailing gave 4.7R-7.2R in examples",high
Packet_2026-12-22_02,wMDiYEU3R3c,"(no title) option chain session","Resistance-strike OI race: put change OI growing much faster than call change OI over ~1 hour = breakout above strike",options,Nifty,"15-min snapshots","on index breakout above the strike (trigger not given)","number not given","number not given","example 24,000: 10:00-11:00 put change +49 to +88 lakh vs call +30 to +38 lakh","intraday OI snapshots by strike, 1-5 min index",partly,"resistance breaks when put writing dominates",medium
Packet_2026-12-22_02,xw-3tMWJVlE,"Rakesh Jhunjhunwala Forever Here - The BroadView","Crisis replacement-cost buy: hotel/travel leaders in panic when EV per room <= land+construction cost per room",investing,"Indian hotel/travel stocks",monthly,"panic + valuation at/below replacement cost (cost figure not given)","number not given","long-term recovery (not given)","systemic crisis (e.g. 2020)","market cap, debt, room counts, construction cost per room",partly,"recovery and consumption boom",low
```

ALL VIDEOS DONE: 18
