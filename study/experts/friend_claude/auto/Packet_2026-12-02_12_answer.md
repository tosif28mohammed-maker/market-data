# Packet_2026-12-02_12 — Analysis (14 videos)

Notes on method: all 14 inputs are FILTERED TRANSCRIPTS (no Gemini notes). Hindi auto-captions are often garbled (e.g. "218 / 210 / 2018 मूविंग एवरेज" = 200 MA). Where a number looks mis-heard it is written as heard + "(transcript may be wrong)". "number not given" = speaker gave no number in the kept text.

---

### Video 1: The Ultimate 200 EMA Strategy for Day Traders and Swing Traders | sixlots | 9BCYTJA4mK0
Useful: PARTLY (generic concepts, almost no numbers)

**A. Key points**
1. 200 EMA = EMA of last 200 candles of the chart's timeframe; weights recent candles more than SMA.
2. Daily/4H 200 EMA = long-term trend; 5m/15m 200 EMA = dynamic support/resistance.
3. Trend filter: price above 200 EMA → look only for buys; below → only sells.
4. Uptrend: 200 EMA acts as dynamic support; downtrend: dynamic resistance. Price "taps" it and rejects or breaks.
5. Confluence: horizontal S/R + 200 EMA at same zone; or bullish order block + higher low + 200 EMA = "high probability" setup.
6. Golden cross = 50 EMA crosses above 200 EMA; death cross = 50 EMA crosses below 200 EMA.
7. Mean reversion: price far from 200 EMA ("overextended") tends to come back via pullback or consolidation — distance: number not given.
8. Confirmation: rising volume as price approaches the 200 EMA; RSI/MACD momentum confirmation (levels: number not given).
9. Scalpers use 200 EMA on 1–15 min charts; daily 200 EMA is the one institutions watch.

**B. Rules**
- **R1.1** Trend filter: long-only when close > 200 EMA, short-only when close < 200 EMA | Type: other (filter, any style) | Market: any | TF: any (daily/4H for trend) | Entry: filter only | Stop: n/a | Exit: n/a | Conditions: none | Data: OHLC, 200 EMA | Testable: yes (as filter on any base strategy) | Claim: keeps you with broader trend | Clarity: high
- **R1.2** 200 EMA bounce: in uptrend (price above rising 200 EMA) buy when price touches 200 EMA and rejects (bullish rejection candle); mirror for shorts | Type: intraday/swing | Market: any | TF: 5m–daily | Entry: rejection candle at 200 EMA | Stop: number not given (logically beyond the rejection wick) | Exit: number not given | Conditions: best with confluence (horizontal S/R, order block, higher low), rising volume into EMA, RSI/MACD confirmation | Data: OHLCV, 200 EMA, RSI/MACD | Testable: partly ("rejection", "confluence" need definitions) | Claim: high-probability setup | Clarity: medium
- **R1.3** Golden/death cross: 50 EMA crosses above 200 EMA = bullish; below = bearish | Type: swing/positional | Market: any | TF: number not given (classically daily) | Entry: on cross | Stop: number not given | Exit: opposite cross (implied) | Conditions: none | Data: 50/200 EMA | Testable: yes | Claim: none quantified | Clarity: high
- **R1.4** Reversion to 200 EMA after overextension | Type: swing/other | Market: any | TF: any | Entry: when "far" from 200 EMA — distance number not given | Stop: number not given | Exit: at 200 EMA (implied) | Conditions: none | Data: price, 200 EMA | Testable: partly (needs a distance threshold — see Video 4 for ±15%/±8%) | Claim: price tends to snap back | Clarity: low

**C. Forecasts to track:** none.

**D. Comment:** Pure textbook; nothing new. R1.2 and R1.4 contradict each other in practice (is a stretched move a trend or a reversion?) without a distance threshold. Use only as a filter (R1.1) tested on top of other rules.

---

### Video 2: HOW TO USE 50-DMA/ 200-DMA INDICATOR FOR UR PORTFOLIO HOLDINGS? | Trader Tejas | AY1Ibdyt3ZA
Useful: PARTLY (very little kept text, heavily garbled)

**A. Key points**
1. A stock (name unclear) rose to ~1800, then fell; now around "14 साल" (likely ~1400 level — transcript may be wrong) where the 50-DMA and 200-DMA are "merging into each other again".
2. Speaker sees a cup-and-handle ("पैन का ढक्कन" — transcript may be wrong) pattern and expects a sharp up move.
3. Claims "guarantee" of very good return in next 6–8 months based on this chart pattern (stock possibly gas-related, "लेंथ और गैस" — transcript may be wrong).
4. JB Chemicals is the next example (details cut off).

**B. Rules**
- **R2.1** 50-DMA / 200-DMA convergence ("merge") + cup-and-handle base → buy for 6–8 month hold | Type: positional | Market: Indian stocks | TF: daily | Entry: number not given (presumably handle breakout) | Stop: number not given | Exit: hold 6–8 months | Conditions: 50 & 200 DMA within a small gap (gap % number not given) after a long decline | Data: daily OHLC, 50/200 SMA | Testable: partly (define "merge" e.g. |50DMA−200DMA|/200DMA < 2%) | Claim: "guaranteed" good return in 6–8 months — treat as unsupported CLAIM | Clarity: low

**C. Forecasts to track:** Unnamed stock (~1400 level, possibly gas sector) — "very good return" within 6–8 months of video date (video date not given; transcript may be wrong).

**D. Comment:** The "guarantee" wording is a red flag — no chart pattern guarantees returns. The MA-convergence idea (low volatility squeeze after a long base) is testable but needs exact thresholds.

---

### Video 3: Moving Average Trading Strategy That Works on Real Indian Market Charts | Bharat Jhunjhunwala | I8lW2bNqM1E
Useful: PARTLY

**A. Key points**
1. Two-MA approach to "enter late but catch the good trend".
2. MA type (SMA/EMA/Hull/WMA) doesn't matter much — "don't waste brain on it".
3. MA slope tells trend strength → decides: go long, go aggressively long, or wait (slope thresholds: number not given).
4. Look-back periods by holding style: 10/20 = short swing (hold ≤5–7 days, max ~2 weeks); 50 = positional/intermediate (hold 1–2 months up to 1–2 quarters; target moves of 30–35%, sometimes 50–60%); 100 = between medium and long, filters noise; 200 = bull/bear "Lakshman rekha".
5. 200 DMA rule: price above = bull market, below = bear market. Prop desks: long only above 200 DMA, short only below.
6. Mutual-fund SIP method: when price starts going below 200 DMA, step up SIP (buy additional units); as price moves away from 200 DMA, reduce the step-up; normal SIP continues.
7. Stock universe filter: only trade longs in stocks above 200 DMA; shorts only in stocks below 200 DMA.
8. Framework: 3 uses × 7 techniques — trend identification (3 techniques: price vs MA, MA slope, small vs large MA), trend reversal (2 techniques), MA as support/resistance (remaining 2 — implied). Details cut off.

**B. Rules**
- **R3.1** Holding-period → MA mapping: hold ≤2 weeks use 10/20 MA; 1–2 months/quarters use 50 MA; regime by 200 DMA | Type: swing/positional | Market: Indian stocks/indices | TF: daily | Entry: number not given (price vs chosen MA) | Stop: number not given (implied close below chosen MA) | Exit: close below chosen MA (implied) | Conditions: trade with 200 DMA side | Data: daily OHLC, 10/20/50/100/200 MA | Testable: partly | Claim: 50-MA trend rides catch 30–35% (sometimes 50–60%) moves | Clarity: medium
- **R3.2** 200 DMA long/short universe filter: longs only in stocks with close > 200 DMA, shorts only < 200 DMA | Type: other (filter) | Market: Indian stocks | TF: daily | Entry/Stop/Exit: n/a | Conditions: none | Data: daily close, 200 SMA | Testable: yes | Claim: prop desks use it | Clarity: high
- **R3.3** SIP step-up below 200 DMA: when index/fund NAV closes below its 200 DMA, increase monthly SIP; reduce step-up as price gets further from 200 DMA; base SIP always runs | Type: investing | Market: Indian MF/index (Nifty) | TF: daily/monthly | Entry: monthly SIP date | Stop: none | Exit: none (long-term) | Conditions: step-up size number not given; "away from 200 DMA" distance number not given | Data: index/NAV daily, 200 SMA | Testable: yes (backtest XIRR vs plain SIP, e.g. +50% SIP when below 200 DMA) | Claim: buys more units in bear phases | Clarity: medium
- **R3.4** MA slope strength gauge: rising-steep slope → aggressive long, mild slope → long, flat → wait | Type: swing/positional | Market: any | TF: daily | Entry: slope-based | Stop/Exit: number not given | Conditions: slope thresholds number not given | Data: MA values | Testable: partly (define slope e.g. % change of 50 MA over 10 days) | Claim: slope shows trend strength | Clarity: low

**C. Forecasts to track:** none.

**D. Comment:** Useful mapping of MA length to holding period and the SIP step-up idea (R3.3) is a clean, testable investing rule. Note the transcript wording on "away from 200 DMA" is ambiguous (above or below) — test both versions. The 7 techniques were cut off.

---

### Video 4: Distance From Moving Average Explained | Mean Reversion Indicator | Dhan ⚡ | KeQcLaWe_8g
Useful: YES

**A. Key points**
1. DISMA (Distance from MA) = % distance of price from a moving average; used for mean reversion.
2. Uses 200-period EMA.
3. "Our research": when price goes >15% away from its 200 EMA it comes back (example instrument not named; timeframe not given — likely daily).
4. Mark −15% too; 2022 bottom (transcript "202" — may be wrong) reached almost −14%.
5. 15% is only a placeholder — differs per product.
6. Smaller timeframe: use ~±7–8% bands; example with ±8% showed corrections (incl. during "war" period).
7. Exact level doesn't matter (8% or 10%) — it marks a stretched zone, not a precise turning point.

**B. Rules**
- **R4.1** DISMA ±15% mean reversion: DISMA = (Close − EMA200)/EMA200 × 100. If DISMA > +15% → expect pullback (exit longs / avoid new longs / short); if DISMA < −15% → expect bounce (buy) | Type: swing/positional | Market: indices/stocks (instrument not named) | TF: daily (implied — number not given) | Entry: DISMA crosses beyond ±15% (or turns back inside) | Stop: number not given | Exit: return toward 200 EMA (implied) | Conditions: threshold must be calibrated per instrument | Data: daily close, EMA200 | Testable: yes | Claim: prices beyond 15% "come back" (their research) | Clarity: medium
- **R4.2** DISMA ±8% on smaller timeframe (±7% also mentioned) | Type: swing/intraday | Market: same | TF: "smaller timeframe" (exact not given) | Entry: beyond ±8% | Stop: number not given | Exit: toward EMA200 | Conditions: calibrate | Data: price, EMA200 | Testable: yes | Claim: corrections followed +8% | Clarity: medium
- **R4.3** Calibration rule: set the band per instrument from history (e.g. 90th/10th percentile of DISMA) rather than a fixed 15% | Type: other | Market: any | TF: any | Entry/Stop/Exit: n/a | Conditions: — | Data: long DISMA history | Testable: yes | Claim: thresholds differ by product | Clarity: medium

**C. Forecasts to track:** none.

**D. Comment:** Good, quantified mean-reversion filter. Weakness: no stop, no entry trigger (price can stay >15% for months in strong trends), and "our research" is not shown — test percentile-based bands and require a reversal trigger. Platform promo ignored.

---

### Video 5: How to Identify an Oversold Market Using the 200 DMA | Vijay Thakkar | MqjjKbmUgb4
Useful: YES

**A. Key points**
1. Market breadth = % of index constituents with close above their 200-day SMA (data from 1 Jan 2019, video made 29 Sep 2026).
2. Reference lines at 25 / 50 / 75.
3. Nifty 50 breadth below 25 → oversold zone starts; history shows it tends to bottom near ~20 (March–April 2026 breadth reached 20, then market rose).
4. Extreme example: ~90% of Nifty 50 stocks below 200 DMA = oversold; >90% above = overbought.
5. Don't buy blindly on breadth: if oversold, keep strict SL on shorts; take buy entry only from Nifty 50 candlestick/price action ("breadth gives the signal, candle gives the entry").
6. March 2026 example: buy trigger was Nifty above 22941.30; market did go up after that.
7. As of 29 Sep 2026: Nifty 50 breadth = 26% (not yet "attractive" oversold); Nifty 500 breadth = 40.80% → broader market less panicky than Nifty 50.
8. Nifty ~8–9% down from high of 24774 (transcript context unclear).
9. Macro pressure: US 10Y yield ~5.23%, highest since ~2007 (5.10 then); downtrend since 1981 may be reversing upward. Brent crude also shown as pressure (level not given).

**B. Rules**
- **R5.1** Nifty 50 breadth oversold: when % of Nifty 50 stocks above 200 SMA < 25 → oversold zone; prepare to buy Nifty; actual entry only on price trigger (bullish candle / break above a defined level) | Type: swing/positional | Market: Nifty 50 (index/futures/ETF) | TF: daily | Entry: breadth <25 (ideal ~20) AND Nifty price trigger (e.g. close above recent swing high / pre-defined level like 22941.30 in Mar 2026) | Stop: number not given (below trigger candle low implied) | Exit: number not given (test breadth back to 50/75) | Conditions: don't buy on breadth alone | Data: daily closes of all Nifty 50 constituents, 200 SMA, Nifty OHLC | Testable: yes | Claim: breadth ~20 has marked bottoms "every time in history" (since 2019) | Clarity: high
- **R5.2** Short-protection: when breadth < 25, tighten stops on existing shorts | Type: other (risk) | Market: Nifty | TF: daily | Entry: n/a | Stop: "strict" — number not given | Exit: — | Conditions: breadth <25 | Data: breadth | Testable: partly | Claim: — | Clarity: medium
- **R5.3** Overbought breadth: >75 (and especially >90) % of Nifty 50 above 200 SMA = overbought, avoid fresh longs/book profit | Type: swing/positional | Market: Nifty 50 | TF: daily | Entry: — | Stop: — | Exit: breadth >75/90 | Conditions: — | Data: breadth | Testable: yes | Claim: implied symmetric | Clarity: medium
- **R5.4** Divergence read: if Nifty 500 breadth ≫ Nifty 50 breadth (e.g. 41 vs 26), weakness is concentrated in large caps, broad market not panicking | Type: macro/other | Market: Indian equities | TF: daily | Entry/Stop/Exit: n/a | Conditions: — | Data: breadth of both indices | Testable: partly | Claim: — | Clarity: medium
- **R5.5** Macro filter: US 10Y yield above ~5% (highest since 2007) = pressure on Indian equities | Type: macro | Market: Nifty | TF: weekly/monthly | Entry/Stop/Exit: n/a | Conditions: — | Data: US10Y | Testable: partly | Claim: rising yields pressure markets | Clarity: low

**C. Forecasts to track**
- 29 Sep 2026: Nifty 50 breadth (26%) "may go down to 20" — some selling still left in Nifty 50. Track breadth through Oct–Nov 2026.
- 29 Sep 2026: broader market (Nifty 500 breadth 40.80%) less weak than Nifty 50.
- US 10Y yield ~5.23% starting a multi-decade uptrend (long-term, no date given).

**D. Comment:** Best quantified market-timing rule in the packet; breadth thresholds 25/20 are testable from 2019 data. Weakness: sample since 2019 has only a few oversold episodes; "every time in history" is a small-sample claim. Requires survivorship-correct constituent lists.

---

### Video 6: 33 % XIRR Consistently! This ONE Indicator Changed My Life – RSI + DMA Strategy Revealed! | Financially Free™ | Pubiu9OChT4
Useful: PARTLY (mostly life story/portfolio, which is excluded; some rules)

**A. Key points**
1. Exit rule from mentor: when stock breaks 200 DMA → exit; "every stock has an exit point; if you don't exit, it exits you".
2. Re-entry: only when price cuts back above 200 DMA with a strong green candle and high volume (example entry at 2400; stock not named).
3. Stop loss: below candle, roughly 7% or 12%.
4. Market breadth regime (% of stocks trading below 40-week EMA ≈ 200 DMA, universe ~4000 Indian stocks): 60–80%+ below = bear market; 40–60% = dull market; below 30% = bull market (he first said 40, corrected to 30). 30–40% band not defined.
5. In bull market ~8 of 10 sectors are up ("80% hit rate").
6. "Overall RSI" (of the breadth/market gauge — exact series unclear): RSI > 50 → take new trades; RSI coming near 50 → close trades and wait; RSI near 20–25 → bottoms: top-up existing or start new positions. Trade only above 50. Also drives position sizing.
7. Portfolio split: 60% long-term, 40% trading (in sideways market currently 40% in trades; bear market different — number not given).
8. Bull-market confirmation: index breaks previous high + earnings season supports + bullish management commentary.
9. Monthly RSI breakout: on monthly chart, entry when RSI crosses 70 (example 67 → 73, stock at 125, sector leading, KUSUM orders — likely Shakti Pumps; "शक्ति पंत" transcript may be wrong); RSI ran from 70 to max 94; stock became multibagger.
10. Always 2–3 sectors doing well even in bad markets (e.g. precious metals recently) — trade the strength.
11. Catalysts: capex, debt reduction, exports data.
12. Special situation: SEBI rule on holding-company merger gave ~20% arbitrage (Equitas) — one-off.
13. Last bull run start: bottom March 2023 (SVB collapse), bull run from April 2023.

**B. Rules**
- **R6.1** 200 DMA exit / re-entry: exit on daily close below 200 DMA; re-enter on close back above 200 DMA with strong green candle and volume above average | Type: swing/positional | Market: Indian stocks (small caps) | TF: daily | Entry: close > 200 DMA + big green candle + high volume (volume multiple number not given) | Stop: below candle, ~7%–12% | Exit: close below 200 DMA | Conditions: — | Data: daily OHLCV, 200 SMA | Testable: yes | Claim: avoids big drawdowns | Clarity: high
- **R6.2** Breadth regime (% of stocks below 40-week EMA): ≥60% below = bear; 40–60% = dull; <30% = bull | Type: macro/other | Market: Indian equities (~4000 stocks) | TF: weekly | Entry: use as regime filter | Stop/Exit: n/a | Conditions: 30–40% undefined | Data: weekly closes all stocks, 40W EMA | Testable: yes | Claim: bear market has ~60% stocks below 200 EMA | Clarity: medium
- **R6.3** Breadth-RSI trade gate: new trades only when the market-breadth RSI > 50; close trades as it approaches 50; add/top-up when it falls to 20–25 | Type: swing/positional | Market: Indian equities | TF: number not given (likely daily/weekly) | Entry: RSI > 50 (trade) or 20–25 (accumulate) | Stop: n/a | Exit: RSI near 50 from above | Conditions: RSI period number not given; underlying series unclear | Data: breadth series, RSI | Testable: partly | Claim: decides sizing and timing | Clarity: low
- **R6.4** Monthly RSI 70 breakout: buy when monthly RSI(14) crosses above 70 in a stock from a leading sector with order/news catalyst; hold while RSI stays high (ran to 94) | Type: positional/investing | Market: Indian stocks | TF: monthly | Entry: monthly RSI cross >70 | Stop: number not given | Exit: number not given | Conditions: sector leadership, catalyst | Data: monthly OHLC, RSI | Testable: yes | Claim: produced a multibagger (single example) | Clarity: medium
- **R6.5** Portfolio split 60% long-term / 40% trading, reduce trading share in weak markets | Type: investing | Market: — | TF: — | Entry/Stop/Exit: n/a | Conditions: bear-market allocation number not given | Data: — | Testable: partly | Claim: — | Clarity: medium
- **R6.6** Bull-market start confirmation: index breaks previous high + earnings beat + bullish management guidance → raise exposure | Type: macro | Market: Indian indices | TF: weekly | Entry: on confirmation | Stop/Exit: number not given | Conditions: subjective commentary | Data: index, earnings | Testable: partly | Claim: — | Clarity: low

**C. Forecasts to track:** none dated.

**D. Comment:** Monthly RSI >70 entry (R6.4) is unusual (momentum, not overbought) and testable on a broad universe — but one example is survivorship bias. The 33% XIRR title claim is personal portfolio and unverified. Breadth regime numbers overlap Video 5 — useful to cross-check.

---

### Video 7: How to Use 200 Moving Averages for Trading | Importance of 200 MA | Vijay Thakkar | QGPBpvXc2DI
Useful: PARTLY (badly garbled captions; "218/210/2018/2017/2030 मूविंग" = 200 MA — transcript may be wrong)

**A. Key points**
1. Price above 200 DMA (≈ 1-year average) = bullish, buyers in control; below = bearish; oscillating around it = sideways.
2. Breakout above resistance while above 200 DMA has higher probability; breakdown while below 200 DMA has higher probability.
3. Do NOT short just because Nifty breaks below 200 DMA (it often comes back).
4. Traffic-light logic: price breaks below 200 DMA = "orange signal" → no fresh buying; red signal = break of an important horizontal support after the 200 DMA break → short.
5. Mirror: price crossing above 200 DMA alone is not a buy; wait for break of a major resistance above it.
6. If short and price comes back above 200 DMA → cover.
7. Strong stocks often take support at 200 DMA (example ~173 — transcript may be wrong).
8. Apollo Tyres: 245 = old, important weekly resistance; breakout above 245 would give big targets (target number not given). Tata Motors example (details lost).
9. Nifty example short near "1000 60" (transcript may be wrong — possibly 16,060).

**B. Rules**
- **R7.1** Two-step breakdown short: (1) daily close below 200 DMA = no longs; (2) short only when a pre-identified horizontal support below is broken on closing basis | Type: swing/positional | Market: Nifty/stocks/futures | TF: daily | Entry: close below support after 200 DMA break | Stop: close back above 200 DMA | Exit: number not given | Conditions: support must be "important" (definition not given) | Data: daily OHLC, 200 SMA, swing lows | Testable: yes (support = e.g. 20/50-day low) | Claim: avoids false 200 DMA breaks | Clarity: medium
- **R7.2** Two-step breakout long: close above 200 DMA, then buy only on close above major resistance | Type: swing/positional | Market: same | TF: daily | Entry: close > resistance while above 200 DMA | Stop: close back below 200 DMA (mirror, implied) | Exit: number not given | Conditions: — | Data: same | Testable: yes | Claim: higher probability | Clarity: medium
- **R7.3** Strong stock 200 DMA support buy | Type: swing | Market: stocks | TF: daily | Entry: price near rising 200 DMA in strong stock | Stop: number not given | Exit: number not given | Conditions: "strong" not defined | Data: daily | Testable: partly | Claim: acts as strong support | Clarity: low

**C. Forecasts to track:** (old, ~2022 recording) If Nifty broke its support, Nifty could fall to ~14,000 — did not happen per speaker; expired. Apollo Tyres breakout above 245 (date unknown; likely expired).

**D. Comment:** The "200 DMA break + horizontal support break" two-step filter is a useful refinement versus a plain cross, and directly testable. Captions are too damaged for exact levels; verify any number before use.

---

### Video 8: 20 & 50 EMA Strategy || Positional Strategy || English Subtitle | TradBuilder | YYbcB4x0qeU
Useful: YES

**A. Key points**
1. Signal: 20 EMA crosses above 50 EMA → higher probability market goes up; below → down.
2. Chart: candle "9:45" closing at 10:00 → 15-minute candles (implied); entry taken only after candle close.
3. Bearish expression options: buy put, sell call, or short futures; he uses a bear call credit spread.
4. Bullish: sell ATM put, buy put 3 strikes OTM (bull put spread).
5. Instrument: Sensex options ("ससेक्स" — transcript may be wrong), current weekly expiry.
6. No management: hold to expiry regardless of moves; close at expiry.
7. If signal comes on expiry day → use next expiry.
8. Examples: signal 12 Nov 11:00 → closed 14 Nov expiry; signal 2 Nov 12:00 (expiry 2 Nov → next expiry).

**B. Rules**
- **R8.1** 20/50 EMA cross → credit spread held to expiry. Bullish cross (20 EMA crosses above 50 EMA on 15m close): sell ATM put + buy put 3 strikes OTM, current weekly expiry. Bearish cross: sell ATM call + buy call 3 strikes OTM (strike distance for calls assumed symmetric — not stated) | Type: options | Market: Sensex weekly options (Nifty applicable) | TF: 15m (implied) | Entry: at close of crossover candle | Stop: none (max loss = spread width − credit) | Exit: at expiry | Conditions: signal on expiry day → next weekly expiry | Data: 15m OHLC, option chain/historical option prices | Testable: yes | Claim: higher probability of direction | Clarity: high
- **R8.2** Directional alternative: same cross → buy put / short futures (bearish) or buy call / long futures (bullish) | Type: options/futures | Market: Sensex | TF: 15m | Entry: cross candle close | Stop: number not given | Exit: number not given | Conditions: — | Data: 15m OHLC | Testable: partly | Claim: — | Clarity: medium

**C. Forecasts to track:** none.

**D. Comment:** Fully mechanical, defined-risk, easy to backtest — rare in YouTube content. Weakness: a 15m signal held 2–3 days to expiry mismatches timeframe; whipsaw crosses in ranges will repeatedly hit max loss. Check strike gap (Sensex 100-pt strikes → 300 pts width).

---

### Video 9: Best Time Frame for 200 EMA Strategy | Complete Beginner Guide | Stock Burner | Zf7feCjYLdo
Useful: YES

**A. Key points**
1. Setup: candle close above 200 EMA → long; close below → short; also entry on test of 200 EMA.
2. Stop: swing low (long) / swing high (short).
3. Exit: candle close back across 200 EMA.
4. 5-min: too many whipsaws (4–5 confusions in 2 trades) → do not use 200 EMA on 5m at all.
5. 15-min: much clearer; good for 2–3 trades/day (he uses for crypto, evening peak hours).
6. 30-min: best — 1 trade/day, fewest confusions; drawback fewer trades and a trailing exit only on close back above/below 200 EMA.
7. 1-hour: least confusion, good for swing; trades may need 1–3 days hold; fewer trades.
8. Chart R:R seen 1:4, 1:5–1:6, 1:8–1:9 (30m), 1:5.7 (1H; "1:57" in transcript — may be wrong), but realistically you capture ~50% → plan for 1:2.
9. Ranking: 30m > 15m > 1H > 5m (1H "best for swing").
10. 24 one-hour candles mentioned (crypto 24h day).

**B. Rules**
- **R9.1** 200 EMA close-cross on 30m: long on 30m close above 200 EMA (short on close below); stop at recent swing low/high; exit on 30m close back through 200 EMA; max 1 trade/day | Type: intraday/swing | Market: Indian stocks/indices; crypto | TF: 30m | Entry: candle close across 200 EMA (or retest) | Stop: swing low/high | Exit: opposite close across 200 EMA (or 1:2 fixed) | Conditions: avoid 5m | Data: 30m OHLC, EMA200 | Testable: yes | Claim: 30m gives best clarity; R:R up to 1:8–1:9 | Clarity: high
- **R9.2** Same on 15m for 2–3 trades/day | Type: intraday | Market: crypto (evening session), Indian | TF: 15m | Entry/Stop/Exit: as R9.1 | Conditions: — | Data: 15m OHLC | Testable: yes | Claim: fewer whipsaws than 5m | Clarity: high
- **R9.3** Realistic target = 50% of chart-visible R:R (→ fixed 1:2 target) | Type: other (exit) | Market: any | TF: any | Entry: — | Stop: — | Exit: 1:2 | Conditions: — | Data: — | Testable: yes (compare fixed 1:2 vs EMA-close exit) | Claim: traders capture ~50% of moves | Clarity: high
- **R9.4** Do not trade 200 EMA on 5-min | Type: intraday | Market: any | TF: 5m | Entry/Stop/Exit: n/a | Conditions: — | Data: 5m | Testable: yes (compare whipsaw rate across TFs) | Claim: too many false signals | Clarity: high

**C. Forecasts to track:** none.

**D. Comment:** Timeframe comparison is eyeballed on one chart, not a backtest — but it is precisely the kind of thing a backtest can settle (same rule, 5/15/30/60m). Honest note that realised R:R ≈ 50% of visible is useful. Contradicts Video 12, which uses 5m/15m for the 200 EMA.

---

### Video 10: With Moving Average EXPLAINED | DAY TRADER తెలుగు 2.0 | jZ4edvsiPx0
Useful: NO — transcript is unreadable (Telugu audio auto-captioned as nonsense Hindi); only generic MA definitions (SMA/EMA, closing price, timeframes) are recognisable, no usable numbers.

---

### Video 11: DEMA Indicator Explained: Double Exponential Moving Average (DEMA) Explained | Dhan ⚡ | nzPdxHzc-po
Useful: PARTLY

**A. Key points**
1. Lag order: SMA slowest → EMA → WMA/DEMA faster; DEMA lets a 21-period MA signal earlier than a normal 21 MA.
2. Speaker's definition: DEMA = "EMA of EMA / square of EMA" — WRONG/imprecise; correct formula DEMA = 2×EMA(n) − EMA(EMA(n)).
3. 50 EMA vs 50 SMA: SMA gives later signals.
4. Example: Nifty 24000 put, 5-min chart, MA pair 5 & 50; then 15 & 50 in "Moving Average Double" indicator; WMA got entry right at start of trend out of sideways.
5. Different setups need different MA types (e.g. crude oil setup) — no specific settings.
6. Platform feature: crossover of one symbol (TCS) shown under another chart (Nifty) — promotion, ignored.

**B. Rules**
- **R11.1** Fast-MA crossover for option buying: on 5m chart of the option (example Nifty 24000 PE), buy when 15-period (or 5-period) WMA/DEMA crosses above 50-period MA; exit on cross down (implied) | Type: options/intraday | Market: Nifty options | TF: 5m | Entry: 15/50 (or 5/50) cross up | Stop: number not given | Exit: opposite cross (implied) | Conditions: compare SMA vs EMA vs WMA vs DEMA | Data: 5m option OHLC | Testable: yes | Claim: WMA/DEMA enter earlier than EMA/SMA | Clarity: medium
- **R11.2** Replace 21 EMA with 21 DEMA in an existing crossover strategy to reduce lag | Type: other | Market: any | TF: any | Entry: same as base strategy | Stop/Exit: same | Conditions: — | Data: OHLC | Testable: yes (compare same strategy with SMA/EMA/WMA/DEMA) | Claim: earlier signals | Clarity: medium

**C. Forecasts to track:** none.

**D. Comment:** Earlier signals also mean more false signals — the video shows only the winning trend. Formula given is wrong. Worth one comparative backtest of MA type; otherwise low value.

---

### Video 12: 200 EMA Trading Strategy for Option Buyers: When to Buy Calls vs Puts | Bharat Jhunjhunwala | w8zSzTqFzdM
Useful: YES

**A. Key points**
1. Timeframes: 5-min and 15-min (15m gives more decision time; experts can use 3m/5m).
2. Chart: 200 EMA (he says "200 day EMA" but means 200-period on intraday chart), 10 & 20 EMA, hand-drawn trendline, clean chart.
3. Step 1 trend filter: price above 200 EMA → only buy calls; below → only buy puts.
4. Price crisscrossing the 200 EMA → no trade (use ADX/RSI to detect range — thresholds not given).
5. Step 2: wait for pullback toward the 200 EMA (doesn't need to touch; may even dip below).
6. Step 3: mark pullback, draw trendline on it; entry on trendline break, candle pattern, or breakout from base/consolidation after pullback.
7. Step 4 strike: ATM or ITM only.
8. Trail with 10/20 EMA.
9. Don't trade counter-moves; only big moves in trend direction.
10. Claim: ~60–70% of the time result is good. Example: put from ~231 to 354.
11. Suzlon Energy example: downtrend, put bought when price broke below consolidation.
12. Proprietary "machine gun breakout"/green background template = course promo (ignored).

**B. Rules**
- **R12.1** 200 EMA pullback option buying: on 5m/15m Nifty/stock chart, if close > 200 EMA buy ATM/ITM call; if close < 200 EMA buy ATM/ITM put; entry only after a pullback toward the 200 EMA and break of the pullback trendline / base | Type: options/intraday | Market: Nifty, BankNifty, F&O stocks | TF: 5m, 15m | Entry: trendline/base breakout in trend direction after pullback | Stop: number not given (logically pullback swing low/high) | Exit: trail with 10 or 20 EMA close | Conditions: skip if price crossed 200 EMA multiple times recently (whipsaw); strike ATM/ITM | Data: 5m/15m OHLC, EMA 10/20/200, option prices | Testable: partly (trendline needs objective proxy, e.g. break of prior N-bar high) | Claim: good result 60–70% of time | Clarity: medium
- **R12.2** No-trade zone: if price crossed 200 EMA ≥ N times in last X bars → stay out (N, X number not given) | Type: other (filter) | Market: same | TF: 5m/15m | Entry/Stop/Exit: n/a | Conditions: ADX/RSI levels number not given | Data: OHLC, EMA200, ADX | Testable: yes once N/X set | Claim: avoids sideways losses | Clarity: medium
- **R12.3** Strike selection for option buying: ATM or ITM only | Type: options | Market: Indian index options | TF: — | Entry/Stop/Exit: n/a | Conditions: — | Data: option chain | Testable: yes (compare ATM/ITM/OTM outcomes on same signals) | Claim: time decay is the biggest enemy of option buyers | Clarity: high

**C. Forecasts to track:** none.

**D. Comment:** Solid structure (filter → pullback → trigger → trail). Logic error in transcript: "below 200 EMA making higher tops higher bottoms → trade downside" should be lower tops/lower bottoms (transcript may be wrong). No stop defined — must add one before testing. 60–70% claim untested.

---

### Video 13: How I Swing Trade These Stocks at All-Time Highs (My 4-Step Strategy) | Shashank Udupa | wZtr0OIHa10
Useful: YES

**A. Key points**
1. Universe: stocks at 52-week high or all-time high (Google "52 week high stocks" / Chartink scanner).
2. ATH = no overhead supply; sellers removed; "new journey".
3. Prefer fundamentally strong, strong sector (hospitals: Fortis, Narayana Hrudayalaya), decadal theme; breakout with strong volume.
4. Entry: breakout day or next day; best entry as close to retest as possible. Claim: ~90% of the time stocks retest the breakout zone.
5. Stop: below swing low / breakout zone, 1–2% (examples 1%, 1.5%, 1.79%, 2%, 2.96%).
6. Position size: 10% of capital per trade (₹1 lakh of ₹10 lakh).
7. Make risk zero fast: in 3–4 days (max ~1 week) it either works or hits SL; once up, move SL to cost.
8. Trailing: at +5% profit → SL at +1 to +2%; at +7% → SL ~+3%; exit full when "overextended" or consolidating (subjective).
9. Examples: Fortis breakout 5 June → +7.6% in 25 days (SL e.g. 737 = 1%); Narayana Hrudayalaya breakout 13 June → +11% in 14 days (SL 1.79–2%); Bharti Airtel breakout 20 June → +5% in 5 trading days, no retest; L&T Finance SL 2.96%; HDFC Bank retesting, 1% SL, hold 1–2 weeks. Year not stated.
10. Risk: macro news/war can push all breakouts back below breakout zone.

**B. Rules**
- **R13.1** ATH/52-week-high breakout swing: buy on day of (or day after) daily close at new ATH/52W high with volume above average, preferring entry near retest of breakout level | Type: swing | Market: Indian stocks (large/mid cap, strong sectors) | TF: daily | Entry: breakout close or retest of breakout zone | Stop: below swing low/breakout zone, 1–2% (max ~3%) | Exit: trail (R13.2) or exit on consolidation/overextension | Conditions: strong fundamentals, sector strength, volume (multiple number not given) | Data: daily OHLCV, ATH/52W high, sector index | Testable: yes | Claim: 90% of breakouts retest; outcome known within 1 week | Clarity: high
- **R13.2** Stepped trailing stop: move SL to entry after gain (threshold number not given); at +5% → SL +1–2%; at +7% → SL +3% | Type: swing (exit) | Market: stocks | TF: daily | Entry: — | Stop: as stated | Exit: SL hit or discretionary | Conditions: — | Data: daily OHLC | Testable: yes | Claim: keeps R:R very favourable | Clarity: high
- **R13.3** Position sizing: 10% of capital per trade with 1–2% SL (≈0.1–0.2% capital risk/trade) | Type: other (sizing) | Market: stocks | TF: — | Entry/Stop/Exit: n/a | Conditions: — | Data: — | Testable: yes | Claim: — | Clarity: high
- **R13.4** Time stop: if trade hasn't moved in favour within ~1 week (3–4 days), it will either hit SL or go; reassess | Type: swing (exit) | Market: stocks | TF: daily | Entry: — | Stop: time-based (5 trading days, implied) | Exit: — | Conditions: — | Data: daily | Testable: yes | Claim: one week resolves the trade | Clarity: medium

**C. Forecasts to track:** HDFC Bank — retesting ATH breakout at time of video; expects upside over 1–2 weeks with 1% SL (video date/year not given).

**D. Comment:** Most complete swing system here (universe, entry, stop, size, trail). Weakness: 1–2% stop on breakout stocks is very tight versus their daily range → likely high stop-out rate; "90% retest" claim conflicts with "Airtel didn't retest". Exit is subjective — test with fixed trail.

---

### Video 14: RSI Moving Average Crossover Strategy | Most accurate moving average strategy | CA Sumeet Mongia | zQJZ_WgDOXs
Useful: YES

**A. Key points**
1. RSI = leading, MA = lagging; combine by plotting an MA on the RSI.
2. Settings: RSI 14 (default); RSI-based MA changed from default 14 to 9.
3. Buy signal: RSI crosses above its 9-MA. Sell signal: RSI crosses below its 9-MA.
4. Signal → setup confirmation: buy confirmed if next candle closes above signal candle's high (e.g. high 1566, next close 1577). Sell confirmed if next candle closes below signal candle's low (low 1643, next close 1638).
5. Stop: signal candle high (for sells); for buys, signal candle low (implied).
6. Example: Bharti Airtel 15-min, buy signal Friday ~9:15 near 1570 → moved ~50 points up.
7. Quick check: if RSI line below its MA = sell bias; above = buy bias (BPCL example).
8. 15-min gives more frequent signals; higher timeframe (1H) gives higher accuracy.
9. Teaser: a "third secret strategy" (hidden RSI signals) — not explained in kept text.

**B. Rules**
- **R14.1** RSI(14) × RSI-MA(9) crossover with next-bar confirmation: Buy when RSI crosses above its 9-period SMA and the next candle closes above the signal candle's high; Short when RSI crosses below its 9-SMA and next candle closes below signal candle's low | Type: intraday/swing | Market: Indian stocks (Bharti Airtel, BPCL), indices | TF: 15m (1H for higher accuracy) | Entry: close of confirmation candle | Stop: signal candle low (long) / high (short) | Exit: number not given (test opposite crossover or fixed R multiple) | Conditions: confirmation within 1 candle | Data: OHLC, RSI14, SMA9 of RSI | Testable: yes | Claim: "most accurate MA strategy", small stops | Clarity: high
- **R14.2** Bias filter: RSI above its 9-MA = only longs; below = only shorts | Type: other (filter) | Market: any | TF: 15m/1H | Entry/Stop/Exit: n/a | Conditions: — | Data: RSI, RSI-MA | Testable: yes | Claim: — | Clarity: high

**C. Forecasts to track:** none.

**D. Comment:** Clean, mechanical, testable; the next-bar-confirmation filter is the useful bit. No target/exit given and RSI-MA crosses are very frequent on 15m — expect many small losses; test 15m vs 1H as speaker suggests.

---

## 1. Top 10 most promising rules

1. **R5.1** (V5) Nifty 50 breadth <25% (ideal ~20%) + price trigger → buy Nifty — quantified, market-level, testable from 2019 data, with a price-confirmation step.
2. **R13.1 + R13.2** (V13) ATH/52W breakout, 1–2% SL, 10% size, stepped trail — complete system with all parameters.
3. **R8.1** (V8) 20/50 EMA cross → bull put / bear call spread held to expiry — fully mechanical, defined risk, easy options backtest.
4. **R14.1** (V14) RSI14 × 9-MA cross + next-close confirmation, SL at signal candle — exact entry and stop.
5. **R12.1** (V12) 200 EMA filter + pullback + ATM/ITM option buy + 10/20 EMA trail — good structure; needs an objective stop.
6. **R4.1** (V4) DISMA ±15% from 200 EMA — simple stretch filter; good as a "don't chase" overlay for other long rules.
7. **R7.1** (V7) 200 DMA break + horizontal support break before shorting — reduces false 200 DMA signals.
8. **R9.1** (V9) 200 EMA close-cross on 30m with swing SL, 1:2 target — lets you test timeframe effect directly (5/15/30/60m).
9. **R3.3** (V3) SIP step-up when Nifty below 200 DMA — practical investing rule, easy XIRR backtest vs plain SIP.
10. **R6.4** (V6) Monthly RSI crossing above 70 in leading-sector stocks — unusual momentum rule; test on full universe to check survivorship.

## 2. CSV

```csv
packet,video_id,title,rule,type,market,timeframe,entry,stop,exit,conditions,data_needed,testable,claim,clarity
Packet_2026-12-02_12,9BCYTJA4mK0,"The Ultimate 200 EMA Strategy for Day Traders and Swing Traders","R1.1 Trend filter: long-only when close above 200 EMA; short-only when below",other,any,"any (daily/4H for trend)",filter only,n/a,n/a,none,"OHLC, 200 EMA",yes,keeps trades with broader trend,high
Packet_2026-12-02_12,9BCYTJA4mK0,"The Ultimate 200 EMA Strategy for Day Traders and Swing Traders","R1.2 200 EMA bounce: in uptrend buy rejection candle at 200 EMA; mirror for shorts","intraday/swing",any,5m-daily,rejection candle at 200 EMA,"number not given (beyond rejection wick implied)",number not given,"confluence with horizontal S/R, order block, higher low; rising volume; RSI/MACD confirm","OHLCV, 200 EMA, RSI, MACD",partly,high-probability setup,medium
Packet_2026-12-02_12,9BCYTJA4mK0,"The Ultimate 200 EMA Strategy for Day Traders and Swing Traders","R1.3 Golden cross (50 EMA above 200 EMA) bullish; death cross bearish","swing/positional",any,number not given (daily classic),on cross,number not given,opposite cross (implied),none,"50 EMA, 200 EMA",yes,none quantified,high
Packet_2026-12-02_12,9BCYTJA4mK0,"The Ultimate 200 EMA Strategy for Day Traders and Swing Traders","R1.4 Reversion to 200 EMA after overextension",swing,any,any,"when far from 200 EMA (distance number not given)",number not given,at 200 EMA (implied),none,"price, 200 EMA",partly,price tends to snap back,low
Packet_2026-12-02_12,AY1Ibdyt3ZA,"HOW TO USE 50-DMA/ 200-DMA INDICATOR FOR UR PORTFOLIO HOLDINGS? | chart analysis with examples |","R2.1 50-DMA and 200-DMA convergence plus cup-and-handle base: buy for 6-8 month hold",positional,Indian stocks,daily,number not given (handle breakout implied),number not given,hold 6-8 months,"50/200 DMA merging after long decline (gap % not given); transcript may be wrong","daily OHLC, 50/200 SMA",partly,"guaranteed good return in 6-8 months (unsupported)",low
Packet_2026-12-02_12,I8lW2bNqM1E,"Moving Average Trading Strategy That Works on Real Indian Market Charts","R3.1 Holding period to MA: <=2 weeks use 10/20 MA; 1-2 months/quarters use 50 MA; regime by 200 DMA","swing/positional","Indian stocks/indices",daily,number not given (price vs chosen MA),number not given (close below MA implied),close below chosen MA (implied),trade only on 200 DMA side,"daily OHLC, 10/20/50/100/200 MA",partly,"50-MA rides catch 30-35% moves, sometimes 50-60%",medium
Packet_2026-12-02_12,I8lW2bNqM1E,"Moving Average Trading Strategy That Works on Real Indian Market Charts","R3.2 Universe filter: longs only in stocks above 200 DMA; shorts only below",other,Indian stocks,daily,n/a,n/a,n/a,none,"daily close, 200 SMA",yes,prop desks use it,high
Packet_2026-12-02_12,I8lW2bNqM1E,"Moving Average Trading Strategy That Works on Real Indian Market Charts","R3.3 SIP step-up when index/NAV below 200 DMA; reduce step-up as price moves away; base SIP continues",investing,"Indian MF/Nifty","daily/monthly",monthly SIP date,none,none (long term),"step-up size and distance number not given","index/NAV daily, 200 SMA",yes,buys more units in bear phases,medium
Packet_2026-12-02_12,I8lW2bNqM1E,"Moving Average Trading Strategy That Works on Real Indian Market Charts","R3.4 MA slope gauge: steep rising = aggressive long; mild = long; flat = wait","swing/positional",any,daily,slope-based,number not given,number not given,slope thresholds number not given,MA values,partly,slope shows trend strength,low
Packet_2026-12-02_12,KeQcLaWe_8g,"Distance From Moving Average Explained | Mean Reversion Indicator","R4.1 DISMA = (Close-EMA200)/EMA200*100; >+15% expect pullback (exit/short); <-15% expect bounce (buy)","swing/positional","indices/stocks (not named)",daily (implied),DISMA beyond +/-15%,number not given,toward 200 EMA (implied),threshold calibrated per instrument,"daily close, EMA200",yes,prices beyond 15% come back (their research),medium
Packet_2026-12-02_12,KeQcLaWe_8g,"Distance From Moving Average Explained | Mean Reversion Indicator","R4.2 DISMA +/-8% (also 7%) bands on smaller timeframe","swing/intraday",same,smaller TF (not given),DISMA beyond +/-8%,number not given,toward EMA200,calibrate,"price, EMA200",yes,corrections followed +8%,medium
Packet_2026-12-02_12,KeQcLaWe_8g,"Distance From Moving Average Explained | Mean Reversion Indicator","R4.3 Calibrate DISMA band per instrument from history (e.g. 90th/10th percentile)",other,any,any,n/a,n/a,n/a,none,long DISMA history,yes,thresholds differ by product,medium
Packet_2026-12-02_12,MqjjKbmUgb4,"How to Identify an Oversold Market Using the 200 DMA | Vijay Thakkar","R5.1 Nifty 50 breadth (% above 200 SMA) <25 (ideal ~20) = oversold; buy Nifty only on price trigger","swing/positional",Nifty 50,daily,"breadth <25 AND price trigger (e.g. close above defined level like 22941.30 in Mar 2026)",number not given (trigger candle low implied),number not given (test breadth back to 50/75),do not buy on breadth alone,"daily closes of Nifty 50 constituents, 200 SMA, Nifty OHLC",yes,"breadth ~20 marked bottoms every time since 2019",high
Packet_2026-12-02_12,MqjjKbmUgb4,"How to Identify an Oversold Market Using the 200 DMA | Vijay Thakkar","R5.2 When breadth <25 tighten stops on existing shorts",other,Nifty,daily,n/a,strict (number not given),n/a,breadth <25,breadth,partly,none,medium
Packet_2026-12-02_12,MqjjKbmUgb4,"How to Identify an Oversold Market Using the 200 DMA | Vijay Thakkar","R5.3 Breadth >75 (esp. >90) = overbought; avoid fresh longs / book profit","swing/positional",Nifty 50,daily,n/a,n/a,breadth >75/90,none,breadth,yes,implied symmetric,medium
Packet_2026-12-02_12,MqjjKbmUgb4,"How to Identify an Oversold Market Using the 200 DMA | Vijay Thakkar","R5.4 Nifty 500 breadth much higher than Nifty 50 breadth (41 vs 26) = weakness concentrated in large caps","macro/other",Indian equities,daily,n/a,n/a,n/a,none,"breadth of Nifty 50 and Nifty 500",partly,broad market not panicking,medium
Packet_2026-12-02_12,MqjjKbmUgb4,"How to Identify an Oversold Market Using the 200 DMA | Vijay Thakkar","R5.5 US 10Y yield above ~5% (5.23%, highest since 2007) = pressure on Indian equities",macro,Nifty,"weekly/monthly",n/a,n/a,n/a,none,US 10Y yield,partly,rising yields pressure markets,low
Packet_2026-12-02_12,Pubiu9OChT4,"33 % XIRR Consistently! This ONE Indicator Changed My Life – RSI + DMA Strategy Revealed!","R6.1 Exit on daily close below 200 DMA; re-enter on close above with strong green candle and high volume","swing/positional","Indian stocks (small caps)",daily,"close >200 DMA + big green candle + high volume (multiple not given)","below candle, ~7%-12%",close below 200 DMA,none,"daily OHLCV, 200 SMA",yes,avoids big drawdowns,high
Packet_2026-12-02_12,Pubiu9OChT4,"33 % XIRR Consistently! This ONE Indicator Changed My Life – RSI + DMA Strategy Revealed!","R6.2 Breadth regime by % of stocks below 40-week EMA: >=60% bear; 40-60% dull; <30% bull","macro/other","Indian equities (~4000 stocks)",weekly,regime filter,n/a,n/a,30-40% undefined,"weekly closes all stocks, 40W EMA",yes,bear market has ~60% stocks below 200 EMA,medium
Packet_2026-12-02_12,Pubiu9OChT4,"33 % XIRR Consistently! This ONE Indicator Changed My Life – RSI + DMA Strategy Revealed!","R6.3 Breadth-RSI gate: new trades only when RSI >50; close near 50; accumulate at 20-25","swing/positional",Indian equities,number not given,"RSI >50 (trade) or 20-25 (accumulate)",n/a,RSI near 50 from above,"RSI period and underlying series not given","breadth series, RSI",partly,decides sizing and timing,low
Packet_2026-12-02_12,Pubiu9OChT4,"33 % XIRR Consistently! This ONE Indicator Changed My Life – RSI + DMA Strategy Revealed!","R6.4 Buy when monthly RSI crosses above 70 in leading-sector stock with catalyst","positional/investing",Indian stocks,monthly,monthly RSI cross >70 (e.g. 67 to 73),number not given,number not given (RSI ran to 94),"sector leadership, order/news catalyst","monthly OHLC, RSI14",yes,produced a multibagger (single example),medium
Packet_2026-12-02_12,Pubiu9OChT4,"33 % XIRR Consistently! This ONE Indicator Changed My Life – RSI + DMA Strategy Revealed!","R6.5 Portfolio split 60% long-term / 40% trading; reduce trading share in weak markets",investing,Indian equities,n/a,n/a,n/a,n/a,bear-market allocation not given,none,partly,none,medium
Packet_2026-12-02_12,Pubiu9OChT4,"33 % XIRR Consistently! This ONE Indicator Changed My Life – RSI + DMA Strategy Revealed!","R6.6 Bull market confirmation: index breaks previous high + earnings support + bullish management guidance",macro,Indian indices,weekly,on confirmation,number not given,number not given,subjective commentary,"index, earnings data",partly,none,low
Packet_2026-12-02_12,QGPBpvXc2DI,"How to Use 200 Moving Averages for Trading | Importance of 200 MA","R7.1 Short only after close below 200 DMA AND close below important horizontal support; cover if back above 200 DMA","swing/positional","Nifty, stocks, futures",daily,close below support after 200 DMA break,close back above 200 DMA,number not given,"support must be important (not defined); 200 DMA break alone = orange signal","daily OHLC, 200 SMA, swing lows",yes,avoids false 200 DMA breaks,medium
Packet_2026-12-02_12,QGPBpvXc2DI,"How to Use 200 Moving Averages for Trading | Importance of 200 MA","R7.2 Long only after close above 200 DMA AND close above major resistance","swing/positional","Nifty, stocks",daily,close above resistance while above 200 DMA,close back below 200 DMA (implied),number not given,none,"daily OHLC, 200 SMA, swing highs",yes,higher probability,medium
Packet_2026-12-02_12,QGPBpvXc2DI,"How to Use 200 Moving Averages for Trading | Importance of 200 MA","R7.3 Buy strong stocks near rising 200 DMA support",swing,stocks,daily,near 200 DMA,number not given,number not given,strong not defined,daily OHLC,partly,acts as strong support,low
Packet_2026-12-02_12,YYbcB4x0qeU,"20 & 50 EMA Strategy || Positional Strategy || English Subtitle","R8.1 20/50 EMA cross on 15m close: bullish = sell ATM put + buy put 3 strikes OTM; bearish = sell ATM call + buy call 3 OTM (assumed); current weekly expiry; hold to expiry",options,"Sensex weekly options (Nifty applicable)",15m (implied),close of crossover candle,"none (max loss = width - credit)",at expiry,"signal on expiry day -> next expiry; call strikes assumed symmetric","15m OHLC, historical option prices",yes,higher probability of direction,high
Packet_2026-12-02_12,YYbcB4x0qeU,"20 & 50 EMA Strategy || Positional Strategy || English Subtitle","R8.2 Same cross: buy call/put or long/short futures","options/futures",Sensex,15m,crossover candle close,number not given,number not given,none,15m OHLC,partly,none,medium
Packet_2026-12-02_12,Zf7feCjYLdo,"Best Time Frame for 200 EMA Strategy | Complete Beginner Guide","R9.1 30m close above 200 EMA = long (below = short); SL swing low/high; exit on close back through 200 EMA; 1 trade/day","intraday/swing","Indian stocks/indices, crypto",30m,candle close across 200 EMA (or retest),swing low/high,"opposite close across 200 EMA or 1:2",avoid 5m,"30m OHLC, EMA200",yes,"30m best clarity; R:R up to 1:8-1:9",high
Packet_2026-12-02_12,Zf7feCjYLdo,"Best Time Frame for 200 EMA Strategy | Complete Beginner Guide","R9.2 Same rule on 15m for 2-3 trades/day",intraday,"crypto (evening), Indian",15m,candle close across 200 EMA,swing low/high,opposite close across 200 EMA,none,"15m OHLC, EMA200",yes,fewer whipsaws than 5m,high
Packet_2026-12-02_12,Zf7feCjYLdo,"Best Time Frame for 200 EMA Strategy | Complete Beginner Guide","R9.3 Realistic target = 50% of visible R:R -> fixed 1:2",other,any,any,n/a,n/a,1:2,none,none,yes,traders capture ~50% of moves,high
Packet_2026-12-02_12,Zf7feCjYLdo,"Best Time Frame for 200 EMA Strategy | Complete Beginner Guide","R9.4 Do not trade 200 EMA on 5m",intraday,any,5m,n/a,n/a,n/a,none,5m OHLC,yes,too many false signals,high
Packet_2026-12-02_12,nzPdxHzc-po,"DEMA Indicator Explained: Double Exponential Moving Average (DEMA) Explained","R11.1 On 5m option chart buy when 15 (or 5) WMA/DEMA crosses above 50 MA","options/intraday",Nifty options,5m,15/50 or 5/50 cross up,number not given,opposite cross (implied),compare SMA/EMA/WMA/DEMA,5m option OHLC,yes,WMA/DEMA enter earlier,medium
Packet_2026-12-02_12,nzPdxHzc-po,"DEMA Indicator Explained: Double Exponential Moving Average (DEMA) Explained","R11.2 Replace 21 EMA with 21 DEMA in existing crossover to cut lag",other,any,any,same as base strategy,same,same,none,OHLC,yes,earlier signals,medium
Packet_2026-12-02_12,w8zSzTqFzdM,"200 EMA Trading Strategy for Option Buyers: When to Buy Calls vs Puts","R12.1 Above 200 EMA buy ATM/ITM calls, below buy puts; enter only after pullback toward 200 EMA and break of pullback trendline/base; trail with 10/20 EMA","options/intraday","Nifty, BankNifty, F&O stocks","5m, 15m",trendline/base breakout after pullback,number not given (pullback swing implied),trail with 10 or 20 EMA,"skip whipsaw zones; strike ATM/ITM","5m/15m OHLC, EMA 10/20/200, option prices",partly,good result 60-70% of time,medium
Packet_2026-12-02_12,w8zSzTqFzdM,"200 EMA Trading Strategy for Option Buyers: When to Buy Calls vs Puts","R12.2 No trade when price repeatedly crosses 200 EMA (use ADX/RSI for range; thresholds not given)",other,same,"5m/15m",n/a,n/a,n/a,"N crosses / X bars not given","OHLC, EMA200, ADX, RSI",yes,avoids sideways losses,medium
Packet_2026-12-02_12,w8zSzTqFzdM,"200 EMA Trading Strategy for Option Buyers: When to Buy Calls vs Puts","R12.3 Option buying strikes: ATM or ITM only",options,Indian index options,n/a,n/a,n/a,n/a,none,option chain,yes,time decay is option buyer's biggest enemy,high
Packet_2026-12-02_12,wZtr0OIHa10,"How I Swing Trade These Stocks at All-Time Highs (My 4-Step Strategy)","R13.1 Buy ATH/52W-high breakout with strong volume on breakout day or next day, ideally at retest",swing,"Indian stocks (strong sectors)",daily,breakout close or retest of breakout zone,"below swing low/breakout zone, 1-2% (max ~3%)",trail (R13.2) or exit on consolidation/overextension,"strong fundamentals, sector strength, volume (multiple not given)","daily OHLCV, ATH/52W high, sector index",yes,"90% retest; trade resolves within 1 week",high
Packet_2026-12-02_12,wZtr0OIHa10,"How I Swing Trade These Stocks at All-Time Highs (My 4-Step Strategy)","R13.2 Stepped trail: SL to cost once in profit; +5% -> SL +1-2%; +7% -> SL +3%","swing (exit)",stocks,daily,n/a,as stated,SL hit or discretionary,breakeven trigger number not given,daily OHLC,yes,keeps R:R favourable,high
Packet_2026-12-02_12,wZtr0OIHa10,"How I Swing Trade These Stocks at All-Time Highs (My 4-Step Strategy)","R13.3 Size 10% of capital per trade with 1-2% SL (~0.1-0.2% capital risk)",other,stocks,n/a,n/a,n/a,n/a,none,none,yes,none,high
Packet_2026-12-02_12,wZtr0OIHa10,"How I Swing Trade These Stocks at All-Time Highs (My 4-Step Strategy)","R13.4 Time stop: reassess if no progress within ~1 week (3-4 days)","swing (exit)",stocks,daily,n/a,time-based ~5 trading days (implied),n/a,none,daily OHLC,yes,one week resolves the trade,medium
Packet_2026-12-02_12,zQJZ_WgDOXs,"RSI Moving Average Crossover Strategy | Most accurate moving average strategy | CA Sumeet Mongia","R14.1 RSI14 crosses above its 9-SMA and next candle closes above signal candle high = buy; mirror below low = short","intraday/swing","Indian stocks, indices","15m (1H more accurate)",confirmation candle close,"signal candle low (long) / high (short)",number not given,confirmation within 1 candle,"OHLC, RSI14, SMA9 of RSI",yes,most accurate MA strategy; small stops,high
Packet_2026-12-02_12,zQJZ_WgDOXs,"RSI Moving Average Crossover Strategy | Most accurate moving average strategy | CA Sumeet Mongia","R14.2 Bias: RSI above its 9-MA = longs only; below = shorts only",other,any,"15m/1H",n/a,n/a,n/a,none,"RSI, RSI-MA",yes,none,high
```

ALL VIDEOS DONE: 14
