# Packet_2026-12-05_08 — Answer (14 videos)

Notes on method
- All 14 inputs are FILTERED TRANSCRIPTS (no Gemini notes in this packet). Auto-caption errors are flagged as "(transcript may be wrong)".
- "number not given" = the speaker gave no number. Where I suggest a test parameter, it is marked **[test suggestion]** and is NOT the speaker's number.
- Rule IDs (V3-R1 etc.) match the CSV at the end.

---

### Video 1: Free Share Market Course (Hindi) – Learn Stock Market from Scratch | True Investing Academy | W3HQanGbPfE
Useful: PARTLY (beginner theory; only a few numbers worth keeping)

A. Key points
1. Money history (barter → medium of exchange → coins → paper → digital); no trading content.
2. Claim: >80% of new businesses fail; after own business, investing is the "2nd best" wealth route.
3. Claim: India's average inflation over the last ~60 years ≈ 7.5% per year → money must grow at >7.5%/yr just to keep value; "wealth creation" = returns above 7.5%.
4. Example: mustard oil price doubled in 5 years (= 100% rise); ₹800 must become ₹1,600 to keep purchasing power.
5. Return definition: ₹10,000 → ₹12,000 in 1 year = 20% return.
6. Ways to invest in stocks: direct, mutual funds, ETFs.
7. Bond example: ₹100 cr issue, 5-year maturity, 10% annual coupon → ₹1 lakh invested earns ₹10,000/yr, principal back at maturity. Main Indian bond types: government and corporate.
8. Real estate: "location, location, location"; buy where future demand is likely to rise.

B. Rules
- V1-R1 | Real-return hurdle: only count an investment as wealth-creating if its expected/actual CAGR > India CPI (claimed ~7.5%/yr long-run average) | Type: investing | Market: India, all assets | Timeframe: multi-year | Entry: number not given | Stop: number not given | Exit: number not given | Conditions: compare asset CAGR vs CPI over same period | Data needed: India CPI series 1960–2026, asset returns | Testable: partly (the 7.5% figure is checkable) | Claim: avg Indian inflation ≈7.5% over 60 yrs | Clarity: medium

C. Forecasts to track: none.

D. Comment: Nothing new for a trader. The 7.5% inflation claim is checkable (India CPI averaged roughly 7%+ since 1960, much lower in the 2014–2025 period), so using 7.5% as today's hurdle may be too high. "80% of businesses fail" is unsourced.

---

### Video 2: Volume Analysis: The Complete Guide for Indian Traders | Bharat Jhunjhunwala | X14YiZVnmvc
Useful: PARTLY (good logic, almost no numbers)

A. Key points
1. Price moving with volume = real participation (smart money / fund houses committed).
2. Volume confirms price-action signals (is a big candle real buying? is a small candle real distribution?).
3. In an uptrend: volume should shrink in consolidation and expand in expansion legs.
4. "Effort vs result": volume = effort, candle size = result.
   - Big candle + heavy volume = healthy / genuine move.
   - Big candle + low volume = effort–result mismatch → suspect manipulation.
5. Strong bearish candle with strong volume near a top, or strong green candle with big volume at the bottom of a downtrend = genuine reversal participation.
6. Case 2 "Absorption": very high (above-average) volume but small candle → something is wrong; market often corrects soon after (traps buyers).
7. In a downtrend, each new fall on shrinking volume = sellers losing interest → time to book shorts.
8. "Stopping volume": after a fall, the last 2–3 candles show weak downside with falling volume → sellers' pressure winding up; price consolidated then broke out upward in the example.
9. Change in the frequency of green vs red candles signals a trend change.
10. Mentions proprietary "Machine Gun breakout" signal (rules not given).

B. Rules
- V2-R1 | Effort–result confirmation: take breakout/trend candles only if candle range is large AND volume is above average | Type: swing/intraday | Market: Indian stocks/indices | Timeframe: any (number not given) | Entry: number not given | Stop: number not given | Exit: number not given | Conditions: "big candle" and "above-average volume" not quantified. [test suggestion: range > 1.5× ATR(14) and volume > 1.5× 20-bar avg] | Data needed: OHLCV | Testable: yes (after defining thresholds) | Claim: high-vol big candles = genuine moves | Clarity: medium
- V2-R2 | Absorption warning: above-average volume + small candle body after an up move → expect quick correction / do not buy | Type: swing | Market: stocks | Timeframe: number not given | Entry: avoid longs (or short, not stated) | Stop: number not given | Exit: number not given | Conditions: vol > avg, small range | Data needed: OHLCV | Testable: yes | Claim: "market corrects immediately" after such candles | Clarity: medium
- V2-R3 | Short-covering on volume exhaustion: in a downtrend, if each new low comes with lower volume than the previous fall → book shorts | Type: swing | Market: stocks/indices | Timeframe: number not given | Entry: n/a (exit rule) | Stop: n/a | Exit: close shorts when volume on successive down legs declines (count not given) | Conditions: downtrend | Data needed: OHLCV, swing detection | Testable: yes | Claim: falling volume on falls = sellers exhausted | Clarity: medium
- V2-R4 | Stopping volume → long setup: after a fall, last 2–3 candles show smaller downside + lower volume, then consolidation; buy upside breakout of consolidation | Type: swing | Market: stocks | Timeframe: number not given | Entry: breakout of post-stopping-volume range | Stop: number not given (logical: below range low) | Exit: number not given | Conditions: 2–3 weakening candles | Data needed: OHLCV | Testable: partly | Claim: none quantified | Clarity: low
- V2-R5 | Uptrend health filter: hold/add longs only while consolidation volume < expansion-leg volume | Type: swing/positional | Market: stocks | Timeframe: number not given | Entry: n/a | Stop: n/a | Exit: number not given | Conditions: compare avg vol of pullbacks vs up-legs | Data needed: OHLCV | Testable: yes | Claim: none | Clarity: medium

C. Forecasts to track: none.

D. Comment: Classic Wyckoff/VSA ideas (effort vs result, absorption, stopping volume), explained clearly but no thresholds. Note: in the "stopping volume" part the description (volume falling on the last candle) is closer to "no supply" than classic stopping volume (which is a high-volume climax) – inconsistent definition.

---

### Video 3: 5 EMA + 200 EMA SUPER STRATEGY | Intraday, Scalping & Swing Trading Precision Setup | Bharat Jhunjhunwala | YTFukZELnh0
Useful: YES

A. Key points
1. Indicators: 5-period EMA (entries/exits) + 200-period EMA (trend). Works "on 5-min to monthly charts" (multi-timeframe). Speaker says "200-day", but on intraday charts it is 200 bars.
2. 200 EMA is a trend-determination tool, NOT a trading tool (buy above / sell below 200 is not practical).
3. Long only when 5 EMA > 200 EMA; short only when 5 EMA < 200 EMA.
4. First entry: 5 EMA crosses 200 EMA with a strong candle; enter near the close of that candle.
5. Additional entries: price pulls back below 5 EMA, then closes back above 5 EMA → add (missed one? take the next).
6. Stops: crossover entry → stop beyond the 200 EMA (below for long, above for short); add-on entries → stop at latest swing low/high; trail stop with each new entry.
7. Filter 1 (RSI): longs only when RSI pulls back to 40–50 zone and turns up; shorts only when RSI pulls back to 50–60 zone and turns down (also "as soon as RSI crosses below 50"). Claim: cuts number of signals and gives bigger moves.
8. Filter 2: compute 5 EMA on HIGH for short signals and 5 EMA on LOW for long signals (instead of close).
9. "Max stop-loss should be 3.22%" – context unclear (transcript may be wrong).
10. Avoids entries when trend is already very extended (RSI keeps entries at "optimum" spots).
11. Examples on 5-min and 15-min charts.

B. Rules
- V3-R1 | 5/200 EMA crossover long: 5 EMA crosses above 200 EMA with strong bullish candle → buy at that candle's close; short = mirror | Type: intraday/swing | Market: Nifty/BankNifty/stocks | Timeframe: 5m, 15m, daily (any) | Entry: close of crossover candle | Stop: below 200 EMA (long) / above 200 EMA (short) | Exit: stop hit / opposite cross (target number not given) | Conditions: "strong candle" not quantified | Data needed: OHLC | Testable: yes | Claim: high-accuracy timing | Clarity: high
- V3-R2 | Pullback add-on: while 5 EMA > 200 EMA, when price closes below 5 EMA and then closes back above 5 EMA → add long; mirror for shorts | Type: intraday/swing | Market: same | Timeframe: 5m/15m/daily | Entry: close back above 5 EMA | Stop: latest swing low (short: swing high) | Exit: trail stop to each new add-on's swing low | Conditions: trend filter 5>200 | Data needed: OHLC, swing points | Testable: yes | Claim: none | Clarity: high
- V3-R3 | RSI pullback filter: take V3-R2 longs only if RSI(14?) dipped into 40–50 and turned up; shorts only if RSI rose into 50–60 and turned down / crossed below 50 | Type: intraday/swing | Market: same | Timeframe: same | Entry: as V3-R2 + RSI condition | Stop: swing | Exit: trailing | Conditions: RSI period number not given (default 14 assumed) | Data needed: OHLC, RSI | Testable: yes | Claim: fewer false signals, bigger moves | Clarity: high
- V3-R4 | High/low-based 5 EMA: longs use 5 EMA of LOWS, shorts use 5 EMA of HIGHS for the cross-back trigger | Type: intraday/swing | Market: same | Timeframe: same | Entry: close crosses the high/low EMA | Stop: swing | Exit: trailing | Conditions: as V3-R2 | Data needed: OHLC | Testable: yes | Claim: fewer signals in same trend | Clarity: medium
- V3-R5 | Max stop size 3.22% (transcript may be wrong; context unclear) – skip trade if stop distance > 3.22% | Type: swing | Market: stocks | Timeframe: daily? | Entry: n/a | Stop: ≤3.22% | Exit: n/a | Conditions: unclear | Data needed: OHLC | Testable: yes | Claim: none | Clarity: low

C. Forecasts to track: none.

D. Comment: Fully mechanical and testable — the best-defined system in this packet. Weak points: no profit target, and the initial stop beyond the 200 EMA can be very wide right after a cross (the two EMAs are close at the cross, but price may be far away). The 5 EMA gives many whipsaw adds on 5–15 min; the RSI filter is the important part to test.

---

### Video 4: BANK NIFTY OPTION TRADE LOGIC EXPLAINED. 08AUG 2022. BIG MOVE CATCH | Free Tips Trading | bQj6UK7qle0
Useful: PARTLY (discretionary stop-hunt logic; transcript is very garbled)

A. Key points
1. Previous day (Mon) closed after a strong up-move; longs had booked profit → "no buyers' stop-losses below", but sellers' stop-losses sit above.
2. Gap-down open (8 Aug 2022), 2–3 red candles: longs exiting + new shorts on pattern break; speaker expected limited downside because no stops below → bought calls.
3. Call bought at ₹310 (also "378" heard; transcript may be wrong), ~09:10–09:31 entry; ~61 level (Fib?) mentioned (transcript may be wrong).
4. Stop-loss 40 points on the option (also heard "740 points" – transcript may be wrong); target achieved 70–75 points.
5. Second trade: BankNifty 38,000 = psychological level. Rule: if price crosses above 38,000, retraces to it and holds → buy calls, stop at 38,000, target 150–200 points (≈38,150–38,200; transcript says "38 हजार 208 3150" – may be wrong).
6. Logic: longs above 38,000 trail stops to 38,000, so at most price returns to 38,000 before bouncing.
7. Bias stated as 70% up / 30% down.

B. Rules
- V4-R1 | Gap-down after strong up-close → buy ATM/near calls on first stall (no stop-losses below) | Type: options intraday | Market: BankNifty | Timeframe: 1–5 min, 09:15–09:31 | Entry: call buy after 2–3 red candles stop making new lows (exact trigger number not given) | Stop: 40 option points | Exit: target 70–75 option points | Conditions: previous day closed strong up; gap-down open | Data needed: BankNifty 1-min, option prices | Testable: partly (gap-down after strong up day → intraday reversal rate is testable) | Claim: no stops below → limited downside | Clarity: low
- V4-R2 | Round-number retest: after BankNifty breaks above a 1,000-point round level (e.g., 38,000) and retraces to it, buy calls | Type: options intraday | Market: BankNifty | Timeframe: 5 min | Entry: bounce from round level after breakout | Stop: index back below round level (38,000) | Exit: +150 to +200 index points | Conditions: prior breakout above the level | Data needed: BankNifty intraday | Testable: yes | Claim: trailing stops of longs make the level hold | Clarity: medium

C. Forecasts to track: none (2022 trade review).

D. Comment: The "where are the stop-losses" idea is interesting but not measurable as stated. The round-number breakout–retest rule (V4-R2) is the only clean, testable part. Results shown afterwards (hindsight review), so possible cherry-picking.

---

### Video 5: 5 Niche Stocks with High Growth Potential! | Angel One for Investors (English) | c7-dJg119ZI
Useful: YES (stock-selection data; company names partly missing in transcript)

A. Key points
1. Unnamed company (start of transcript): >54% of products launched in FY18 ("FI8") still in service, generated 5.2× their original revenue (name not given).
2. **Rentomojo** (rental): mcap ~₹6,000 cr, P/E 54, +10% since Sept listing; revenue +51% YoY, normalized profit +72%; ROCE 25%; items ordered +46%; avg revenue/item ~₹1,663 (+6.8%); occupancy 86.8%; 2.8 items per user; repeat rate 50.4%.
3. **"Nefroare"** (dialysis; likely NephroPlus/Nephrocare – verify): 300+ private hospital partners; ~52% clinics on revenue-share (low capex); patients need 3 sessions/week; 95% prefer same clinic (company research); 6 countries; international = 47% of revenue (Q2 FY27); stock +31.6% since Dec 2025 listing; H1 FY27 revenue +23.6%, adj. profit +35%; EBITDA margin 23% vs 24.6%; 3-yr profit CAGR 102%, 5-yr CAGR 162% (looks odd – transcript may be wrong); treatments +12.6%; revenue/treatment +10% to ₹2,785; guidance revenue growth 15–20%.
4. **Pharma distributor** (name not given; likely Entero Healthcare – verify): stock +82% in 1 yr; P/E down from ~123× (2 yrs ago) to 60×; Indian pharma distribution market ~$33 bn growing ~10%/yr; H1 FY27 like-for-like revenue +37% (20% organic + 17% acquisitions); profit +69%; EBITDA margin 5.2%; 3-yr profit CAGR 130%; operating cash flow NEGATIVE in H1 FY27; guidance 50% EBITDA→OCF conversion FY27; target ₹1,000 cr medtech revenue FY27.
5. **Instrument-cluster maker** (name not given; world #2, ~60% India share; likely Pricol – verify): mcap ~₹8,800 cr, P/E 30, +22% in 1 yr; H1 FY27 revenue +30%, profit +33%; EBITDA margin 12% (raw-material pressure); interest coverage 12×; D/E 0.38; ~90% revenue from two-wheelers; imports 40–45% of raw materials (rupee risk).
6. **Deep Industries** (oil & gas services): India imports ~87% crude, ~50% natural gas (theme); mcap ~₹4,000 cr, P/E 10, +36% in 1 yr; 5-yr revenue CAGR 36%, profit CAGR 43%; positive OCF each of last 8 years; covers ~70% of post-exploration value chain; order book ₹3,000 cr ≈ 3× TTM sales; 20 onshore rigs (6 drilling + 14 workover), 80+ gas processing units; H1 FY27 revenue +37%, profit +28%; EBITDA margin 36%; 80% EBITDA→OCF; guidance 30–35% revenue CAGR over FY27–28; target ₹500 cr net profit by FY28.

B. Rules
- V5-R1 | Quality-growth screen (derived from metrics used): revenue growth >20% YoY, profit growth > revenue growth, ROCE ≥25% or interest coverage ≥10, D/E <0.5, positive OCF (ideally EBITDA→OCF ≥50–80%) | Type: investing | Market: Indian small/mid caps | Timeframe: 1–3 yrs | Entry: number not given | Stop: number not given | Exit: number not given | Conditions: thresholds are taken from the examples, not stated as a rule by speaker | Data needed: financials, cash flows | Testable: yes | Claim: none | Clarity: medium
- V5-R2 | P/E de-rating with growth = improving value: prefer stocks whose P/E has fallen (e.g., 123→60) while earnings grew | Type: investing | Market: India | Timeframe: 2 yrs | Entry: number not given | Stop: n/a | Exit: n/a | Conditions: earnings CAGR >0 while P/E falls | Data needed: historical P/E, EPS | Testable: yes | Claim: none | Clarity: medium
- V5-R3 | Red flag: profit growth with negative operating cash flow (acquisition-led distributors) — require OCF to turn positive per guidance | Type: investing | Market: India | Timeframe: FY27 | Entry: n/a | Stop: n/a | Exit: if OCF conversion < guided 50% | Conditions: — | Data needed: cash-flow statements | Testable: yes | Claim: guidance 50% | Clarity: high
- V5-R4 | Order-book cover: prefer service companies with order book ≥3× TTM sales | Type: investing | Market: India capital goods/O&G services | Timeframe: 2 yrs | Entry: n/a | Stop: n/a | Exit: n/a | Conditions: — | Data needed: order book, sales | Testable: yes | Claim: none | Clarity: high
- V5-R5 | Recent-IPO consumer/healthcare platforms with repeat-revenue metrics (repeat rate ~50%, 95% patient stickiness) as moat signal | Type: investing | Market: India | Timeframe: number not given | Entry/Stop/Exit: number not given | Conditions: — | Data needed: operating KPIs | Testable: partly | Claim: 95% stickiness (company data) | Clarity: medium

C. Forecasts to track (from video, packet date ~2026-12)
- Nephrocare: revenue growth 15–20% (period not stated; likely FY27) – check FY27 results (May 2027).
- Pharma distributor: 50% EBITDA→OCF conversion in FY27; ₹1,000 cr medtech revenue in FY27 – check FY27 annual results.
- Deep Industries: revenue CAGR 30–35% over FY27–FY28; ₹500 cr net profit by FY28 – check FY28 results (May 2028).

D. Comment: Useful idea list, but it is an Angel One promotional-style list, not a method. Numbers inconsistency: Deep Industries at mcap ₹4,000 cr and P/E 10 implies ~₹400 cr profit, while order book ₹3,000 cr = 3× sales implies TTM sales ~₹1,000 cr → 40% net margin, above its 36% EBITDA margin — something in the transcript is wrong; verify. 5-yr CAGR 162% > 3-yr CAGR 102% for Nephrocare also looks odd.

---

### Video 6: Golden crossover aur Death crossover kya hai? | Abhishek Kar | exxR8k4IOsM
Useful: PARTLY

A. Key points
1. Golden cross = 50 MA crosses above 200 MA (bullish); death cross = 50 crosses below 200 (bearish).
2. SMA vs EMA: EMA stays closer to price, so more effective (speaker's view).
3. Examples (ITC etc.) show crosses fail: death cross followed by recovery within 3–4 days; so do NOT buy/sell directly at the cross.
4. Confirmation method (long): after golden cross, wait for price to break the recent range, then a pause/inside candle; go long futures for 8–10 days or buy cash, stop ~791 (stock-specific example).
5. Confirmation method (short): after death cross, wait for a retest of the nearest resistance (~650 / 656.17), then short on breakdown below 550 (transcript may be wrong – likely 650-ish).
6. Other pairs (60/180, 70/220) allowed; rule is one short + one long MA; recommended 50/200.
7. Use only liquid stocks: stay inside Nifty 500; outside gives many false signals.
8. Example level: ITC high "387" (transcript may be wrong); death cross near "3005", now "6003" (transcript may be wrong).

B. Rules
- V6-R1 | Golden cross + range-breakout confirmation: after 50 EMA crosses above 200 EMA, buy only when price breaks the post-cross range high; hold 8–10 days | Type: swing (futures/cash) | Market: Nifty 500 stocks | Timeframe: daily | Entry: break of range high after cross | Stop: below range/swing low (example ~791; % number not given) | Exit: 8–10 trading days (time exit) | Conditions: stock in Nifty 500 | Data needed: daily OHLC, index membership | Testable: yes | Claim: raw crosses give false signals | Clarity: medium
- V6-R2 | Death cross + failed retest short: after 50 crosses below 200, wait for rally to nearest resistance, then short on break below the retest low | Type: swing (futures) | Market: Nifty 500 F&O stocks | Timeframe: daily | Entry: breakdown after resistance retest | Stop: above resistance (number not given) | Exit: number not given | Conditions: Nifty 500 | Data needed: daily OHLC | Testable: yes | Claim: none | Clarity: medium
- V6-R3 | Liquidity filter: apply MA-cross signals only to Nifty 500 constituents | Type: other (filter) | Market: India | Timeframe: daily | Entry/Stop/Exit: n/a | Conditions: — | Data needed: constituent history | Testable: yes (compare signal quality inside vs outside Nifty 500) | Claim: outside Nifty 500 = more false signals | Clarity: high

C. Forecasts to track: none.

D. Comment: Honest about crossover lag/false signals; the "wait for confirmation" and Nifty 500 filter are testable additions. Example levels are garbled; "range" and "nearest resistance" need fixed definitions [test suggestion: 10-day high/low].

---

### Video 7: 5 EMA The only Trading Strategy You Need 5 EMA | English Subtitle | POWER OF STOCKS | fBTMspiqjS4
Useful: YES

A. Key points
1. Setup (Subhasish Pani's 5 EMA): add 5 EMA. SELL setups on 5-min chart, BUY setups on 15-min chart.
2. Sell: an "alert candle" closes fully above the 5 EMA (neither body nor wick touches the EMA, i.e., candle low > 5 EMA). If the next candle breaks the alert candle's low → short; stop = alert candle's high. If not broken and price keeps rising, the newest candle that still doesn't touch the EMA becomes the alert candle.
3. Buy: mirror on 15-min (candle high < 5 EMA; buy on break of its high; stop = its low).
4. Stops are small, targets large: minimum 1:3, 1:4 risk-reward; frequent stop-losses accepted.
5. Don't take a 15-min reversal trade against an open 5-min trade (focus on one setup), except under specific conditions.
6. Position sizing: regular trades ~2 lots; high-probability trades full size 5–10 lots; doubtful trades still taken (rule-based) but with reduced quantity.
7. High-probability condition 1: price reaches a gap zone from the daily chart (gaps act as support/resistance; e.g., close 1,000, next open 990) and a 5 EMA signal appears there → trade bigger.
8. High-probability condition 2: breakout of a key level (e.g., 1,000) in the second half of the day, confirmed on the 15-min 5 EMA too → increase quantity.
9. Weak/slow breakout after flat open → still take trade, smaller size.
10. Intraday trades in the gap zone may be converted to positional if price action supports it.
11. Tested variants (4 EMA, 3-min candles) – no improvement; keep rules fixed.

B. Rules
- V7-R1 | 5 EMA short (5-min): alert candle = candle with low > 5 EMA; short when a later candle trades below alert-candle low; stop = alert-candle high; update alert candle if a newer candle also doesn't touch EMA | Type: intraday | Market: Nifty/BankNifty (index, options/futures) | Timeframe: 5 min | Entry: break of alert low | Stop: alert high | Exit: min 1:3 RR (1:3–1:4) or trail (method not given) | Conditions: none | Data needed: 5-min OHLC | Testable: yes | Claim: low win rate, large winners | Clarity: high
- V7-R2 | 5 EMA long (15-min): alert candle with high < 5 EMA; buy on break of its high; stop = its low | Type: intraday | Market: same | Timeframe: 15 min | Entry: break of alert high | Stop: alert low | Exit: min 1:3 RR | Conditions: — | Data needed: 15-min OHLC | Testable: yes | Claim: same | Clarity: high
- V7-R3 | Gap-zone size-up: when a V7-R1/R2 signal occurs inside an unfilled daily gap zone, trade 2.5–5× normal size (2 lots → 5–10 lots) | Type: intraday/positional | Market: same | Timeframe: daily gaps + 5/15 min | Entry: as R1/R2 | Stop: as R1/R2 | Exit: as R1/R2, may hold positional | Conditions: price within prior gap (prev close–next open) | Data needed: daily OHLC, intraday | Testable: yes | Claim: gaps act as S/R → higher win rate | Clarity: high
- V7-R4 | Second-half breakout size-up: breakout of key round/swing level after ~12:30 IST (start of "second half" not defined) with same-direction 15-min 5 EMA signal → increase size | Type: intraday | Market: same | Timeframe: 5/15 min | Entry: as R1/R2 | Stop: as R1/R2 | Exit: as R1/R2 | Conditions: time after midday; 15-min confirmation | Data needed: intraday OHLC | Testable: yes | Claim: higher probability | Clarity: medium
- V7-R5 | Conflict rule: no opposite 15-min trade while a 5-min trade is open | Type: intraday | Market: same | Timeframe: 5/15 | Entry/Stop/Exit: n/a | Conditions: — | Data needed: — | Testable: yes | Claim: avoids wrong trades | Clarity: high

C. Forecasts to track: none.

D. Comment: Fully mechanical core and a clear, testable sizing rule (size up only at confluence) — that sizing rule is the new part. Weak points: exit is "at least 1:3" without a fixed rule; asymmetric (short on 5m, long on 15m) is a choice that should be tested both ways.

---

### Video 8: Share Market | Vijay Kedia कैसे चुनते हैं Multibagger Share? | BIZ Tak | g7CV8vjrZI0
Useful: PARTLY

A. Key points
1. SMILE framework (named; he realised he followed it ~7–10 years ago): Small in size, Medium in experience, Large in aspiration, Extra-large market potential.
2. Management must have big aspiration (e.g., ₹2,000 cr → ₹20,000 cr); "if management doesn't become a billionaire, shareholders won't either".
3. Follows a company for a long time before buying (one example: tracked 5 years), buys in parts, waits like a heron.
4. Avoids companies with "bhangad" (controversy/mess) – "as far as possible, 99%".
5. Success = Knowledge + Courage (buy big quantity, hold through bad times) + Patience; plus reasonable quantity for one's size.
6. His holdings often cross 0.5–1% of a company so they become public (disclosure) – followers copy.
7. Exit triggers: (a) price overshoots his own expectation (valuation overshoot), (b) management changes focus/pattern, (c) unrelated expansion/diversification with sudden excess money.
8. Entry at inflection point: buy when management/company is in crisis and changes for the better (Vibhishan analogy – turnaround).
9. Big crashes like 2008 come once in 50–70 years; after big disasters come big upcycles.
10. Theme: capital goods – expects 2–3 years of uptrend (not a recommendation); downcycle over.
11. Start small and scale (gym analogy: 5 kg → 10 → 20); survive mistakes to repeat them.

B. Rules
- V8-R1 | SMILE screen: small market cap + management with ≥ several years in industry + big stated growth targets + large addressable market | Type: investing | Market: Indian small/micro caps | Timeframe: 3–10 yrs | Entry: after long tracking (e.g., up to 5 yrs), staggered buys | Stop: number not given | Exit: V8-R2 | Conditions: no controversy | Data needed: mcap, management history, guidance, TAM | Testable: partly (qualitative) | Claim: multibagger source | Clarity: medium
- V8-R2 | Exit triggers: sell when (a) valuation overshoots own target, (b) management changes stated strategy, (c) unrelated diversification using excess cash | Type: investing | Market: India | Timeframe: long | Entry: n/a | Stop: n/a | Exit: any trigger | Conditions: — | Data needed: valuation, annual reports, capex announcements | Testable: partly (c is screenable: capex/acquisitions outside core segment) | Claim: none | Clarity: medium
- V8-R3 | Turnaround inflection: buy when a company in crisis shows management change / reset (inflection point) | Type: investing | Market: India | Timeframe: long | Entry: after management change during crisis | Stop: number not given | Exit: V8-R2 | Conditions: — | Data needed: management change events, financials | Testable: partly | Claim: none | Clarity: low

C. Forecasts to track
- Capital goods sector: up-cycle for next 2–3 years (interview date not given — check video upload date; track Nifty/BSE Capital Goods index vs Nifty over 2–3 yrs from upload).

D. Comment: SMILE and the three exit triggers are useful qualitative principles; the "unrelated diversification = exit" rule is practical and screenable. Rest is motivation/poetry. Survivorship bias: a famous investor's picks are known winners.

---

### Video 9: Volume से Operators की चाल को पकड़े – FII DII trading strategy – Volume Analysis | Pkr Trading | gRVxupdkTks
Useful: PARTLY

A. Key points
1. Operators can move price but "cannot manipulate volume" (claim).
2. Four price–volume states: price ↑ + volume ↑ = strong bullish (operators buying); price ↓ + volume ↑ = strong bearish; price ↑ + volume ↓ = buying exhausted, reversal possible; price ↓ + volume ↓ = selling exhausted, reversal possible.
3. Trade rule: at a breakout, breakdown, or reversal from S/R, enter only if the trigger candle's volume is higher than the previous 3–4 candles' volume.
4. Low-volume breakout → no entry (example reversed afterwards).
5. Options: call buy on high-volume breakout or support reversal; put buy on high-volume breakdown or resistance rejection.

B. Rules
- V9-R1 | Volume-confirmed S/R trigger: enter in direction of breakout/breakdown/rejection candle only if its volume > max (or each) of previous 3–4 candles' volume | Type: intraday/options | Market: Nifty/BankNifty/stocks (calls/puts) | Timeframe: number not given (intraday charts shown) | Entry: close of trigger candle | Stop: number not given | Exit: number not given | Conditions: price at marked support/resistance | Data needed: OHLCV, S/R levels | Testable: yes (after defining S/R) | Claim: "works very well" | Clarity: medium
- V9-R2 | Skip low-volume breakouts (volume ≤ previous 3–4 candles) | Type: filter | Market: same | Timeframe: same | Entry: none | Stop: n/a | Exit: n/a | Conditions: — | Data needed: OHLCV | Testable: yes | Claim: low-vol breakouts fail | Clarity: high

C. Forecasts to track: none.

D. Comment: The "vs previous 3–4 candles" volume rule is a concrete, testable number. The "operators can't manipulate volume" claim is false (wash trades/spoofing exist), and index spot has no volume — use futures volume for Nifty/BankNifty. No stop/target given.

---

### Video 10: #1.9 Invest Every Month for 30 Years: Dollar Cost Averaging Explained | Warren Buffett Wisdom | Warren Buffett Motivational Speech | h-ctxjSiAHY
Useful: PARTLY (math is correct; US-centric; generic message)

A. Key points
1. $500/month at an assumed 7%/yr for 30 years → ~$585,000; total contributed $180,000. (I checked: correct with 7% annual compounding.)
2. Lump sum on 1 Jan vs $500/month over year 1: monthly ends ~$6,190; lump sum ends higher (~$6,420) because money is invested longer.
3. Around year 19, cumulative growth exceeds total contributions; stopping contributions at year 20 still gives ~$500,000 by year 30.
4. Year 11: 7% of the balance exceeds the yearly $6,000 contribution.
5. Crash scenario: prices drop by one-third and take 3 years to recover to trend; selling late in the crash costs ~$235,000 vs doing nothing.
6. Net buyers should welcome low prices.
7. Inflation 3%/yr: $585,000 in 30 yrs ≈ $240,000 today. Step-up contributions by 3%/yr → ~$800,000 (~$330,000 real), contributions ~$285,000.
8. Buffett bet: S&P 500 index fund +125.8% over 10 yrs (~8.5%/yr) vs five hedge-fund groups +3% to +88%.
9. Buffett's suggested allocation: 90% low-cost S&P 500 index fund, 10% short-term government bonds.
10. Pay high-interest debt first (Buffett: 18% debt → pay off first); keep emergency cash.
11. Scaling: $100/mo → ~$117k; $250/mo → ~$292k; $1,000/mo → ~$1.17M over 30 yrs.
12. Chasing last year's winners = buy high, sell low.

B. Rules
- V10-R1 | Monthly SIP into a broad low-cost index fund, never stop during crashes | Type: investing | Market: US (S&P 500); India equivalent: Nifty 50 index fund | Timeframe: 30 yrs, monthly | Entry: fixed amount monthly | Stop: none | Exit: none (hold) | Conditions: no high-interest debt, emergency fund in place | Data needed: index total-return series | Testable: yes | Claim: selling late in a 1/3 crash costs ~$235k on the example | Clarity: high
- V10-R2 | 90/10 allocation: 90% low-cost index fund, 10% short-term govt bonds | Type: investing | Market: US / India adaptable | Timeframe: long | Entry: n/a | Stop: none | Exit: none | Conditions: rebalance frequency number not given | Data needed: index + T-bill returns | Testable: yes | Claim: Buffett recommendation | Clarity: high
- V10-R3 | Lump sum beats monthly averaging when returns are positive on average (invest available money at once) | Type: investing | Market: any | Timeframe: 1 yr | Entry: lump sum | Stop: n/a | Exit: n/a | Conditions: behaviour risk if drawdown >20% | Data needed: index returns | Testable: yes | Claim: ~$6,420 vs $6,190 on 7% smooth path | Clarity: high
- V10-R4 | Step-up SIP by inflation (3%/yr) | Type: investing | Market: any | Timeframe: 30 yrs | Entry: raise SIP 3%/yr | Stop/Exit: n/a | Conditions: — | Data needed: — | Testable: yes (math) | Claim: $800k vs $585k | Clarity: high
- V10-R5 | Debt-first rule: repay any debt with interest ≥ ~18% before investing | Type: other | Market: personal finance | Timeframe: — | Entry/Stop/Exit: n/a | Conditions: — | Data needed: — | Testable: no | Claim: Buffett quote | Clarity: high

C. Forecasts to track: none (7% is an assumption, not a forecast).

D. Comment: Arithmetic checks out. For an Indian investor, rerun with INR returns (Nifty 50 TRI ~11–13% long-run nominal, CPI ~5–6%) and Indian T-bill rates. Mostly generic advice; the crash-sell cost and lump-sum-vs-SIP numbers are the useful parts.

---

### Video 11: NIFTY Shop Trading Strategy Backtesting Result | Nifty Ki Dukan Beats 95% Mutual funds | Quant Yogi | hwIMqLq3Srw
Useful: YES

A. Key points
1. Universe: Nifty 50. Daily scan: rank stocks by % distance below their 20-day moving average; take the 5 most below.
2. Buy: from those 5, buy one stock not already in portfolio (if several, the one furthest below 20-DMA). Transcript mentions "from those three pick two" – unclear (transcript may be wrong).
3. Averaging: if all 5 are already held, check holdings that fell >3% below the last entry price; average the worst performer among them.
4. Position size: fixed 4% of current total equity per buy (₹10 lakh start → ₹40,000; at ₹20 lakh → ₹80,000). No cash → skip until positions exit.
5. Exit: +5% target from average buy price per stock. No stop-loss.
6. Backtest 1 Jan 2019 – 19 Dec 2025: CAGR 22.5%, max drawdown 37% (Covid), next largest ~19% (2025), volatility ~18%, avg holding ~70 days, win rate 92%.
7. Yearly vs Nifty: 2019 strategy 26% vs Nifty 11% (+15%); 2020 +13% outperformance; outperformed ~5 years by >10 pts; 2024 roughly equal (~10%); 2025 underperformed Nifty.
8. Optimisation: target 12% instead of 5% → CAGR 25% (speaker says "+5% CAGR" – actually +2.5 pts; transcript/speaker may be wrong).
9. 70% strategy + 30% gold: CAGR ~22% (gold also ~22% recently), max DD reduced from ~38% to ~27% (−11 pts).
10. Speaker notes gold historically ~12%/yr; recent rally ~20%+.

B. Rules
- V11-R1 | Nifty Shop mean reversion: daily, rank Nifty 50 stocks by % below 20-DMA; buy the most-below stock not already held, size 4% of equity; exit at +5% from average price; no stop | Type: swing/positional | Market: Nifty 50 cash stocks | Timeframe: daily (EOD) | Entry: close-based daily scan, top-5 most below 20-DMA | Stop: none | Exit: +5% from avg price | Conditions: only if cash available | Data needed: daily closes Nifty 50 (point-in-time constituents) | Testable: yes | Claim: CAGR 22.5%, MaxDD 37%, win 92%, avg hold 70 days (2019–2025) | Clarity: high
- V11-R2 | Averaging rule: if all top-5 are held, add 4% to the held stock that is >3% below its last entry and is the worst performer | Type: swing | Market: Nifty 50 | Timeframe: daily | Entry: >3% below last buy | Stop: none | Exit: +5% from new average | Conditions: cash available | Data needed: daily closes | Testable: yes | Claim: part of 22.5% CAGR | Clarity: high
- V11-R3 | Target variant: +12% target instead of +5% | Type: swing | Market: Nifty 50 | Timeframe: daily | Entry: as R1 | Stop: none | Exit: +12% | Conditions: — | Data needed: same | Testable: yes | Claim: CAGR 25% | Clarity: high
- V11-R4 | Gold overlay: 70% strategy / 30% gold | Type: positional/allocation | Market: Nifty 50 + gold (ETF) | Timeframe: daily/long | Entry: n/a | Stop: none | Exit: n/a | Conditions: rebalance number not given | Data needed: gold ETF prices | Testable: yes | Claim: CAGR ~22%, MaxDD ~27% vs 38% | Clarity: medium

C. Forecasts to track: none.

D. Comment: Clean, fully testable mean-reversion system with honest drawdown reporting. Weaknesses: no stop-loss + averaging down (a Yes Bank–type collapse inside Nifty 50 would hurt), possible survivorship bias if current Nifty 50 list was used for 2019, 7-year sample in a strong bull market, and gold-overlay result is flattered by gold's unusual 2024–25 rally. Check the 5%→12% "optimisation" for overfitting.

---

### Video 12: BEATING THE STREET SUMMARY (BY PETER LYNCH) | The Swedish Investor | ihsCWCiJozQ
Useful: PARTLY

A. Key points
1. 10% drops from highs occur regularly in bull markets – don't panic.
2. Claim: stocks returned on average 7.1%/yr vs bonds 2.1%/yr after inflation (US, long-run).
3. If total disaster strikes, bank money is just as useless as stocks.
4. Lynch criteria: growing sales and earnings, reasonable price, low debt, share buybacks.
5. Rule of thumb: buy when P/E < annual earnings growth rate (PEG < 1). Example: Google growing 25%/yr → buy when P/E < 25.

B. Rules
- V12-R1 | PEG < 1: buy when P/E below expected/trailing earnings growth rate (%) | Type: investing | Market: any (apply to Indian stocks) | Timeframe: multi-year | Entry: P/E < EPS growth % | Stop: number not given | Exit: number not given (logically when P/E > growth) | Conditions: growing sales & earnings, low debt, buybacks | Data needed: P/E, 3–5 yr EPS CAGR, debt | Testable: yes | Claim: Lynch rule of thumb | Clarity: high
- V12-R2 | Correction behaviour: treat 10% drawdowns in a bull market as normal; do not sell on them | Type: investing | Market: index | Timeframe: long | Entry/Stop/Exit: n/a | Conditions: — | Data needed: index history | Testable: yes (frequency of 10% corrections) | Claim: frequent and recoverable | Clarity: medium

C. Forecasts to track: none.

D. Comment: PEG<1 is well known but easily testable on Indian data. Using one-year growth gives noisy PEGs; use 3–5-year EPS CAGR. "Low debt" and "buybacks" have no thresholds.

---

### Video 13: Nifty Report For Tomorrow and Banknifty News For 4 December Friday Market Analysis | FinoShares - Aarush Analysis | jaGikF3kRW0
Useful: PARTLY (levels only, for 4 Dec 2026)

A. Key points
1. Recorded ~8–10 min before close on Thu 3 Dec 2026; sharp fall after open; all three indices negative.
2. GIFT Nifty: 25,810 old support now resistance (polarity flip).
3. Nifty for Fri 4 Dec: support 25,475 (heard "25000 475"), immediate resistance 25,660 (rejected twice; not revisited in second half).
4. BankNifty: temporary support ~62,950; major support 62,820 ("all fine while above"); immediate resistance 63,395 ("big resistance").
5. Sensex: resistance 83,580; immediate support 83,000.

B. Rules
- V13-R1 | Polarity flip: a broken support (e.g., GIFT Nifty 25,810) becomes resistance next session | Type: intraday | Market: Nifty/GIFT Nifty | Timeframe: daily levels / intraday | Entry: number not given | Stop: number not given | Exit: number not given | Conditions: level broken in current session | Data needed: intraday OHLC | Testable: yes | Claim: none | Clarity: medium
- V13-R2 | Level map for 4 Dec 2026 (forecast; see C) | Type: intraday | Market: Nifty/BankNifty/Sensex | Timeframe: 1 day | Entry/Stop/Exit: not given | Conditions: — | Data needed: 4 Dec 2026 intraday data | Testable: yes (did levels hold?) | Claim: supports/resistances will act | Clarity: high

C. Forecasts to track (date: Fri 2026-12-04)
- Nifty: support 25,475; resistance 25,660.
- BankNifty: support 62,820 (temp 62,950); resistance 63,395.
- Sensex: support 83,000; resistance 83,580.
- GIFT Nifty: resistance 25,810.
- Check: did 4 Dec high/low respect these (touch and reverse within ~0.1%?) [test suggestion].

D. Comment: Pure level-marking, no method for how levels are chosen, so only the forecast hit-rate can be tracked. Includes Telegram promotion (excluded).

---

### Video 14: Volume + Price Action Strategy | Catch Big Moves Before They Happen! | Price Lesson हिंदी | nWyz6w6F8NM
Useful: YES

A. Key points
1. Volume = shares traded (e.g., 1 lakh shares bought/sold in 1 hour = 1 lakh volume).
2. Four volume–trend types: uptrend (HH-HL) with rising volume = strong; downtrend (LL-LH) with rising volume = strong; (other two = divergence: trend with falling volume = weakening).
3. Real breakout: breakout candle volume above its average; enter BUY when the next (confirmation) candle closes above the breakout candle's high. Mirror for breakdown: sell when confirmation candle closes below breakdown candle's low.
4. Higher-accuracy version (retest): high-volume breakout → low-volume retracement candles back to the level → high-volume bullish confirmation candle at the level → buy. Mirror for shorts.
5. Fake breakout: breakout candle volume below average → likely fake.
6. Even high-volume breakouts fail if a significant older resistance lies just above (example: resistance that had caused a big fall earlier, "90% traders ignored it") → always check nearby major S/R before entering.

B. Rules
- V14-R1 | Volume breakout + confirmation close: breakout candle volume > average volume; buy only when next candle closes above breakout candle high (short = mirror) | Type: intraday/swing | Market: stocks/indices (futures volume) | Timeframe: any (number not given) | Entry: close of confirmation candle | Stop: number not given [test suggestion: below breakout candle low] | Exit: number not given | Conditions: break of important S/R; avg period number not given [test suggestion: 20 bars] | Data needed: OHLCV, S/R | Testable: yes | Claim: accuracy improves "to a large extent" | Clarity: high
- V14-R2 | Volume retest entry: high-vol breakout, then retracement candles with low volume, then high-vol confirmation candle at the level → enter | Type: swing/intraday | Market: same | Timeframe: any | Entry: confirmation candle close | Stop: number not given (logical: below retest low) | Exit: number not given | Conditions: retracement candle volumes < average | Data needed: OHLCV | Testable: yes | Claim: higher accuracy than R1 | Clarity: high
- V14-R3 | Overhead-resistance veto: skip breakout if a prior major resistance/supply zone lies close above (distance number not given) | Type: filter | Market: same | Timeframe: higher TF levels | Entry: n/a | Stop: n/a | Exit: n/a | Conditions: [test suggestion: prior swing high within 1× ATR] | Data needed: OHLC history | Testable: partly | Claim: avoids high-volume fakeouts | Clarity: medium
- V14-R4 | Low-volume breakout = fake → avoid (or fade; fade not stated) | Type: filter | Market: same | Timeframe: any | Entry: none | Stop/Exit: n/a | Conditions: breakout vol < average | Data needed: OHLCV | Testable: yes | Claim: likely fake | Clarity: high

C. Forecasts to track: none.

D. Comment: Clear, mechanical breakout–retest–volume sequence; the "confirmation candle close beyond breakout candle extreme" adds a concrete trigger. Missing stops/targets and the moving-average length for "average volume". Combine with V9-R1 (3–4 candle comparison) for a test grid.

---

## 1. Top 10 most promising rules (across all videos)

1. **V11-R1 Nifty Shop (Nifty 50, most below 20-DMA, 4% size, +5% target)** – fully specified, claims backtest (22.5% CAGR, 92% win, MaxDD 37%) that can be reproduced exactly.
2. **V7-R1/R2 Power of Stocks 5 EMA alert-candle** – exact entry and stop, easy to code on 5m/15m Nifty/BankNifty.
3. **V7-R3 Gap-zone size-up** – testable confluence/sizing rule: do 5 EMA signals inside daily gaps have higher expectancy?
4. **V3-R1 + R2 + R3 5/200 EMA trend + 5 EMA pullback + RSI 40–50 / 50–60 filter** – complete mechanical trend-following system with stops and trailing.
5. **V14-R2 Volume breakout–low-vol retest–high-vol confirmation** – precise sequence, combines price and volume.
6. **V11-R2 Averaging >3% below last entry** – isolate the contribution of averaging-down vs pure new-entry version (risk check).
7. **V9-R1 Trigger-candle volume > previous 3–4 candles** – one concrete number, quick to test on breakouts in Nifty futures/stocks.
8. **V12-R1 PEG < 1 (P/E < EPS growth %)** – simple fundamental screen to test on Nifty 500 with 3–5 yr EPS CAGR.
9. **V6-R1 Golden cross + range-breakout confirmation, 8–10 day hold, Nifty 500 only** – tests whether "confirmation" fixes known crossover lag.
10. **V4-R2 BankNifty round-number breakout–retest (stop at level, +150–200 pts)** – simple level rule, testable on intraday history.

## 2. CSV

```csv
packet,video_id,title,rule,type,market,timeframe,entry,stop,exit,conditions,data_needed,testable,claim,clarity
Packet_2026-12-05_08,W3HQanGbPfE,"Free Share Market Course (Hindi) – Learn Stock Market from Scratch","V1-R1 Real-return hurdle: asset CAGR must exceed India CPI (~7.5%/yr claimed)",investing,"India all assets",multi-year,number not given,number not given,number not given,"compare asset CAGR vs CPI same period","India CPI 1960-2026; asset returns",partly,"avg Indian inflation ~7.5% over 60 yrs",medium
Packet_2026-12-05_08,X14YiZVnmvc,"Volume Analysis: The Complete Guide for Indian Traders","V2-R1 Effort-result: trade big candles only with above-average volume",swing,"Indian stocks/indices",number not given,number not given,number not given,number not given,"big candle and above-average volume not quantified","OHLCV",yes,"high-vol big candles = genuine moves",medium
Packet_2026-12-05_08,X14YiZVnmvc,"Volume Analysis: The Complete Guide for Indian Traders","V2-R2 Absorption: above-avg volume + small candle after up move = expect correction; avoid longs",swing,"Indian stocks",number not given,avoid longs,number not given,number not given,"vol > avg; small range","OHLCV",yes,"market corrects quickly after absorption",medium
Packet_2026-12-05_08,X14YiZVnmvc,"Volume Analysis: The Complete Guide for Indian Traders","V2-R3 Book shorts when each new low in downtrend comes on lower volume",swing,"Indian stocks/indices",number not given,n/a,n/a,"cover shorts on declining volume on successive falls","downtrend","OHLCV; swing detection",yes,"falling volume on falls = sellers exhausted",medium
Packet_2026-12-05_08,X14YiZVnmvc,"Volume Analysis: The Complete Guide for Indian Traders","V2-R4 Stopping volume: 2-3 weakening low-vol candles after fall then buy breakout of consolidation",swing,"Indian stocks",number not given,"breakout of post-stopping-volume range","number not given (below range low)",number not given,"2-3 weakening candles","OHLCV",partly,none,low
Packet_2026-12-05_08,X14YiZVnmvc,"Volume Analysis: The Complete Guide for Indian Traders","V2-R5 Uptrend health: hold longs while pullback volume < up-leg volume",positional,"Indian stocks",number not given,n/a,n/a,number not given,"compare avg vol pullbacks vs up-legs","OHLCV",yes,none,medium
Packet_2026-12-05_08,YTFukZELnh0,"5 EMA + 200 EMA SUPER STRATEGY","V3-R1 5 EMA crosses 200 EMA with strong candle: enter at candle close (short = mirror)",intraday,"Nifty/BankNifty/stocks","5m, 15m, daily","close of crossover candle","beyond 200 EMA","stop hit or opposite cross; target number not given","strong candle not quantified","OHLC",yes,"high-accuracy timing",high
Packet_2026-12-05_08,YTFukZELnh0,"5 EMA + 200 EMA SUPER STRATEGY","V3-R2 Add on close back above 5 EMA after pullback below it while 5 EMA > 200 EMA",intraday,"Nifty/BankNifty/stocks","5m, 15m, daily","close back above 5 EMA","latest swing low (short: swing high)","trail stop to each new add-on swing","5 EMA > 200 EMA","OHLC; swing points",yes,none,high
Packet_2026-12-05_08,YTFukZELnh0,"5 EMA + 200 EMA SUPER STRATEGY","V3-R3 RSI filter: longs only after RSI pullback to 40-50 then up; shorts after RSI 50-60 then down / below 50",intraday,"Nifty/BankNifty/stocks","5m, 15m, daily","V3-R2 trigger + RSI condition","swing","trailing","RSI period number not given (14 assumed)","OHLC; RSI",yes,"fewer false signals; bigger moves",high
Packet_2026-12-05_08,YTFukZELnh0,"5 EMA + 200 EMA SUPER STRATEGY","V3-R4 Use 5 EMA of lows for longs and 5 EMA of highs for shorts",intraday,"Nifty/BankNifty/stocks","5m, 15m, daily","close crosses high/low-based 5 EMA","swing","trailing","as V3-R2","OHLC",yes,"fewer signals in same trend",medium
Packet_2026-12-05_08,YTFukZELnh0,"5 EMA + 200 EMA SUPER STRATEGY","V3-R5 Max stop-loss 3.22% (transcript may be wrong)",swing,"stocks",number not given,n/a,"<=3.22%",n/a,"context unclear","OHLC",yes,none,low
Packet_2026-12-05_08,bQj6UK7qle0,"BANK NIFTY OPTION TRADE LOGIC EXPLAINED. 08AUG 2022","V4-R1 Gap-down after strong up-close: buy calls when 2-3 red candles stall (no stops below)",options,"BankNifty","1-5 min, 09:15-09:31","call buy after red candles stall (trigger number not given)","40 option points","70-75 option points","previous day strong up close; gap-down open","BankNifty 1-min; option prices",partly,"no stop-losses below = limited downside",low
Packet_2026-12-05_08,bQj6UK7qle0,"BANK NIFTY OPTION TRADE LOGIC EXPLAINED. 08AUG 2022","V4-R2 Round-level breakout-retest: after break above 1000-pt level (38000) buy calls on retest",options,"BankNifty",5 min,"bounce from round level after breakout","index below round level","+150 to +200 index points","prior breakout above level","BankNifty intraday",yes,"longs' trailing stops make level hold",medium
Packet_2026-12-05_08,c7-dJg119ZI,"5 Niche Stocks with High Growth Potential!","V5-R1 Quality-growth screen: rev growth >20%, profit growth > rev growth, ROCE >=25% or ICR >=10, D/E <0.5, positive OCF",investing,"Indian small/mid caps","1-3 yrs",number not given,number not given,number not given,"thresholds derived from examples, not stated","financials; cash flows",yes,none,medium
Packet_2026-12-05_08,c7-dJg119ZI,"5 Niche Stocks with High Growth Potential!","V5-R2 Prefer stocks whose P/E fell (e.g. 123 to 60) while earnings grew",investing,"India",2 yrs,number not given,n/a,n/a,"EPS growth >0 while P/E falls","historical P/E; EPS",yes,none,medium
Packet_2026-12-05_08,c7-dJg119ZI,"5 Niche Stocks with High Growth Potential!","V5-R3 Red flag: profit growth with negative OCF; exit if OCF conversion < guided 50%",investing,"India",FY27,n/a,n/a,"exit if EBITDA-to-OCF < 50%",none,"cash-flow statements",yes,"guidance 50% conversion FY27",high
Packet_2026-12-05_08,c7-dJg119ZI,"5 Niche Stocks with High Growth Potential!","V5-R4 Prefer service companies with order book >= 3x TTM sales",investing,"India O&G services/capital goods",2 yrs,n/a,n/a,n/a,none,"order book; sales",yes,none,high
Packet_2026-12-05_08,c7-dJg119ZI,"5 Niche Stocks with High Growth Potential!","V5-R5 Repeat-revenue KPIs (repeat rate ~50%, 95% patient stickiness) as moat signal",investing,"India",number not given,number not given,number not given,number not given,none,"operating KPIs",partly,"95% stickiness (company data)",medium
Packet_2026-12-05_08,exxR8k4IOsM,"Golden crossover aur Death crossover kya hai?","V6-R1 Golden cross 50/200 then buy break of post-cross range; hold 8-10 days",swing,"Nifty 500 stocks (futures/cash)",daily,"break of range high after cross","below range/swing low (example ~791)","time exit 8-10 trading days","Nifty 500 only","daily OHLC; index membership",yes,"raw crosses give false signals",medium
Packet_2026-12-05_08,exxR8k4IOsM,"Golden crossover aur Death crossover kya hai?","V6-R2 Death cross then short breakdown after retest of nearest resistance",swing,"Nifty 500 F&O stocks",daily,"breakdown after resistance retest","above resistance (number not given)",number not given,"Nifty 500","daily OHLC",yes,none,medium
Packet_2026-12-05_08,exxR8k4IOsM,"Golden crossover aur Death crossover kya hai?","V6-R3 Apply MA-cross signals only inside Nifty 500",other,"India",daily,n/a,n/a,n/a,none,"constituent history",yes,"outside Nifty 500 more false signals",high
Packet_2026-12-05_08,fBTMspiqjS4,"5 EMA The only Trading Strategy You Need 5 EMA","V7-R1 5-min short: alert candle low > 5 EMA; short on break of its low; stop = its high",intraday,"Nifty/BankNifty",5 min,"break of alert candle low","alert candle high","min 1:3 RR (1:3-1:4)","update alert candle if newer candle also not touching EMA","5-min OHLC",yes,"low win rate, large winners",high
Packet_2026-12-05_08,fBTMspiqjS4,"5 EMA The only Trading Strategy You Need 5 EMA","V7-R2 15-min long: alert candle high < 5 EMA; buy on break of its high; stop = its low",intraday,"Nifty/BankNifty",15 min,"break of alert candle high","alert candle low","min 1:3 RR",none,"15-min OHLC",yes,"low win rate, large winners",high
Packet_2026-12-05_08,fBTMspiqjS4,"5 EMA The only Trading Strategy You Need 5 EMA","V7-R3 Size up 2.5-5x (2 lots to 5-10 lots) when 5 EMA signal occurs inside daily gap zone",intraday,"Nifty/BankNifty","daily gaps + 5/15 min","as V7-R1/R2","as V7-R1/R2","as V7-R1/R2; may hold positional","price inside prior gap","daily OHLC; intraday",yes,"gaps act as S/R",high
Packet_2026-12-05_08,fBTMspiqjS4,"5 EMA The only Trading Strategy You Need 5 EMA","V7-R4 Size up on second-half key-level breakout with 15-min 5 EMA confirmation",intraday,"Nifty/BankNifty","5/15 min","as V7-R1/R2","as V7-R1/R2","as V7-R1/R2","after midday (start time not given)","intraday OHLC",yes,"higher probability",medium
Packet_2026-12-05_08,fBTMspiqjS4,"5 EMA The only Trading Strategy You Need 5 EMA","V7-R5 No opposite 15-min trade while 5-min trade open",intraday,"Nifty/BankNifty","5/15 min",n/a,n/a,n/a,none,none,yes,"avoids wrong trades",high
Packet_2026-12-05_08,g7CV8vjrZI0,"Share Market| Vijay Kedia कैसे चुनते हैं Multibagger Share?","V8-R1 SMILE: small size, medium experience, large aspiration, extra-large market; buy after long tracking",investing,"Indian small/micro caps","3-10 yrs","staggered after long tracking (up to 5 yrs)",number not given,"see V8-R2","no controversy","mcap; management history; guidance; TAM",partly,"multibagger source",medium
Packet_2026-12-05_08,g7CV8vjrZI0,"Share Market| Vijay Kedia कैसे चुनते हैं Multibagger Share?","V8-R2 Exit on valuation overshoot, management strategy change, or unrelated diversification",investing,"India",long,n/a,n/a,"any trigger",none,"valuation; annual reports; capex",partly,none,medium
Packet_2026-12-05_08,g7CV8vjrZI0,"Share Market| Vijay Kedia कैसे चुनते हैं Multibagger Share?","V8-R3 Buy at turnaround inflection (crisis + management change)",investing,"India",long,"after management change in crisis",number not given,"see V8-R2",none,"management change events; financials",partly,none,low
Packet_2026-12-05_08,gRVxupdkTks,"Volume से Operators की चाल को पकड़े – Volume Analysis","V9-R1 Enter breakout/breakdown/S-R rejection only if trigger candle volume > previous 3-4 candles",options,"Nifty/BankNifty/stocks (calls/puts)",number not given,"close of trigger candle",number not given,number not given,"price at marked S/R","OHLCV; S/R levels",yes,"works very well",medium
Packet_2026-12-05_08,gRVxupdkTks,"Volume से Operators की चाल को पकड़े – Volume Analysis","V9-R2 Skip breakouts with volume <= previous 3-4 candles",other,"Nifty/BankNifty/stocks",number not given,none,n/a,n/a,none,"OHLCV",yes,"low-vol breakouts fail",high
Packet_2026-12-05_08,h-ctxjSiAHY,"Invest Every Month for 30 Years: Dollar Cost Averaging Explained","V10-R1 Monthly SIP in broad low-cost index fund; never sell in crashes",investing,"US S&P 500 (India: Nifty 50 index fund)","30 yrs, monthly","fixed monthly amount",none,"hold","no high-interest debt; emergency fund","index total-return series",yes,"selling late in 1/3 crash costs ~$235k in example",high
Packet_2026-12-05_08,h-ctxjSiAHY,"Invest Every Month for 30 Years: Dollar Cost Averaging Explained","V10-R2 90% low-cost index fund / 10% short-term govt bonds",investing,"US / India adaptable",long,n/a,none,none,"rebalance frequency not given","index + T-bill returns",yes,"Buffett recommendation",high
Packet_2026-12-05_08,h-ctxjSiAHY,"Invest Every Month for 30 Years: Dollar Cost Averaging Explained","V10-R3 Lump sum beats monthly averaging on positive-return path",investing,"any",1 yr,"lump sum",n/a,n/a,"behaviour risk if drawdown >20%","index returns",yes,"~$6420 vs $6190 at 7%",high
Packet_2026-12-05_08,h-ctxjSiAHY,"Invest Every Month for 30 Years: Dollar Cost Averaging Explained","V10-R4 Step up SIP 3% per year",investing,"any",30 yrs,"raise SIP 3%/yr",n/a,n/a,none,none,yes,"$800k vs $585k",high
Packet_2026-12-05_08,h-ctxjSiAHY,"Invest Every Month for 30 Years: Dollar Cost Averaging Explained","V10-R5 Repay debt at ~18%+ interest before investing",other,"personal finance",n/a,n/a,n/a,n/a,none,none,no,"Buffett quote",high
Packet_2026-12-05_08,hwIMqLq3Srw,"NIFTY Shop Trading Strategy Backtesting Result","V11-R1 Nifty Shop: buy Nifty 50 stock most below 20-DMA not held; 4% equity; exit +5% from avg; no stop",swing,"Nifty 50 cash",daily EOD,"top-5 most below 20-DMA; buy one not held",none,"+5% from average price","cash available","daily closes; point-in-time Nifty 50 list",yes,"CAGR 22.5%, MaxDD 37%, win 92%, avg hold 70 days (2019-2025)",high
Packet_2026-12-05_08,hwIMqLq3Srw,"NIFTY Shop Trading Strategy Backtesting Result","V11-R2 Average worst held stock >3% below last entry when all top-5 held",swing,"Nifty 50 cash",daily EOD,">3% below last buy; worst performer",none,"+5% from new average","cash available","daily closes",yes,"part of 22.5% CAGR",high
Packet_2026-12-05_08,hwIMqLq3Srw,"NIFTY Shop Trading Strategy Backtesting Result","V11-R3 Target variant +12% instead of +5%",swing,"Nifty 50 cash",daily EOD,"as V11-R1",none,"+12% from average price",none,"daily closes",yes,"CAGR 25%",high
Packet_2026-12-05_08,hwIMqLq3Srw,"NIFTY Shop Trading Strategy Backtesting Result","V11-R4 70% strategy / 30% gold overlay",positional,"Nifty 50 + gold ETF",long,n/a,none,n/a,"rebalance not given","gold ETF prices",yes,"CAGR ~22%, MaxDD ~27% vs 38%",medium
Packet_2026-12-05_08,ihsCWCiJozQ,"BEATING THE STREET SUMMARY (BY PETER LYNCH)","V12-R1 PEG < 1: buy when P/E below EPS growth %",investing,"any (Indian stocks)",multi-year,"P/E < EPS growth %",number not given,"number not given (P/E > growth)","growing sales/earnings; low debt; buybacks","P/E; 3-5 yr EPS CAGR; debt",yes,"Lynch rule of thumb",high
Packet_2026-12-05_08,ihsCWCiJozQ,"BEATING THE STREET SUMMARY (BY PETER LYNCH)","V12-R2 Do not sell on normal 10% bull-market corrections",investing,"index",long,n/a,n/a,n/a,none,"index history",yes,"10% corrections frequent and recoverable",medium
Packet_2026-12-05_08,jaGikF3kRW0,"Nifty Report For Tomorrow and Banknifty News For 4 December Friday","V13-R1 Polarity flip: broken support (GIFT Nifty 25810) becomes resistance",intraday,"Nifty/GIFT Nifty","daily levels/intraday",number not given,number not given,number not given,"level broken current session","intraday OHLC",yes,none,medium
Packet_2026-12-05_08,jaGikF3kRW0,"Nifty Report For Tomorrow and Banknifty News For 4 December Friday","V13-R2 Levels 4 Dec 2026: Nifty S 25475 R 25660; BankNifty S 62820 (temp 62950) R 63395; Sensex S 83000 R 83580",intraday,"Nifty/BankNifty/Sensex",1 day,number not given,number not given,number not given,none,"4 Dec 2026 intraday data",yes,"levels will act as S/R",high
Packet_2026-12-05_08,nWyz6w6F8NM,"Volume + Price Action Strategy | Catch Big Moves Before They Happen!","V14-R1 Breakout candle vol > average; buy when next candle closes above breakout candle high (short mirror)",swing,"stocks/indices (futures volume)",number not given,"close of confirmation candle","number not given (test: below breakout candle low)",number not given,"break of important S/R; avg period not given","OHLCV; S/R",yes,"accuracy improves substantially",high
Packet_2026-12-05_08,nWyz6w6F8NM,"Volume + Price Action Strategy | Catch Big Moves Before They Happen!","V14-R2 High-vol breakout, low-vol retest candles, high-vol confirmation candle at level then enter",swing,"stocks/indices",number not given,"confirmation candle close","number not given (below retest low)",number not given,"retracement volume < average","OHLCV",yes,"higher accuracy than V14-R1",high
Packet_2026-12-05_08,nWyz6w6F8NM,"Volume + Price Action Strategy | Catch Big Moves Before They Happen!","V14-R3 Skip breakout if major prior resistance lies close above",other,"stocks/indices","higher TF levels",n/a,n/a,n/a,"distance not given (test: within 1 ATR)","OHLC history",partly,"avoids high-volume fakeouts",medium
Packet_2026-12-05_08,nWyz6w6F8NM,"Volume + Price Action Strategy | Catch Big Moves Before They Happen!","V14-R4 Breakout with volume below average = likely fake; avoid",other,"stocks/indices",number not given,none,n/a,n/a,"breakout vol < average","OHLCV",yes,"likely fake",high
```

## 3. Self-check
- Videos covered: 1–14, all present.
- Rules with numbers: 3.22% (V3), 40/50/60 RSI (V3), 40 pts/70–75 pts/150–200 pts/38,000 (V4), all V5 financial metrics, 50/200 + 8–10 days + Nifty 500 (V6), 2 vs 5–10 lots + 1:3/1:4 (V7), 0.5–1% holding + 2–3 yrs capital goods (V8), 3–4 candles (V9), all V10 figures, 20-DMA/5 stocks/3%/4%/5%/12%/70-30 (V11), 7.1%/2.1%/10%/PEG (V12), all V13 levels — included.

ALL VIDEOS DONE: 14
