# Packet_2026-12-03_01 — Answer (17 videos)

Notes on conventions: "₹ cr" = crore rupees traded value; "TV" = TradingView; "(transcript may be wrong)" marks numbers that look garbled in auto-captions. All speaker statistics are CLAIMS to test, not facts.

---

### Video 1: Volume Breakout Strategy Explained | Entry, Stop Loss, Target & All Doubts Cleared | vijay peswani | 87muCJXHE60
Useful: YES

A. Key points
1. Uses his "My Volume Breakout" scanner (dashboard scanner, Chartink-style). Can be restricted to F&O stocks by switching the segment to "futures".
2. Filter out small stocks: add `close > 30` (list dropped to 58 stocks in example). Market-cap filter adjustable — number not given.
3. No trading in the first 30 min (9:15–9:30). Let the first 15-min candle form.
4. Free scanner has a delay; refresh every 5 min (9:20, 9:25, 9:30).
5. Sort scanner results by % change, look at the top names; then open the DAILY chart and check for nearby old resistance / room to all-time high. Skip if resistance is just overhead.
6. Volume filter: first 15-min candle (or first 30 min combined) should show big traded value — ~₹20 cr cited as "good"; ₹40 cr example "good"; ₹2–3 cr = not interested. Volume should also be high vs previous candles/days. One example "60–70 crore, not interested" contradicts this (transcript may be wrong; possibly 6–7 cr).
7. Entry pattern (15-min): after the opening move, wait for a RED (pullback) candle; when price goes above the red candle's high and sustains ~1 minute → enter long. Stop below the red candle low.
8. Do not trade if price is trading below the first half-hour range (Zydus example).
9. Targets: book at 1:3 / 1:4 (sometimes 1:2 or 1:1 happen). Do not convert to swing — book and look for a new stock next day. Example room "1:17" (transcript may be wrong).
10. Risk small: e.g. risk ₹200 instead of ₹500 per trade while learning.
11. Personal rule: after breaking one rule, stop trading for that day.
12. Claim: ~50% accuracy with 1:3–1:5 reward is profitable (e.g. 10 winning days of 20).
13. Backtest method: on daily chart note dates with big candle + big volume, then go to 15-min on that date and record whether the red-candle pattern worked.

B. Rules
- **R1.1 15-min red-candle high break on volume stock** — Type: intraday / Market: NSE cash & F&O stocks (close > 30) / TF: 15-min (+daily check) / Entry: after 9:30, price crosses high of first red pullback candle and holds ~1 min / Stop: below red candle low / Exit: 1:3–1:4 R:R, same day / Conditions: stock in scanner top % gainers; first 15–30 min traded value ≥ ~₹20 cr and above prior candles; no daily resistance close overhead; price not below first-30-min range / Data needed: 15-min OHLCV, daily OHLC, traded value / Testable: yes / Claim: 50% win at 1:3–1:5 is profitable; SL "rarely" hit with correct selection / Clarity: medium
- **R1.2 No trades 9:15–9:30** — Type: intraday / Market: NSE / TF: intraday / Entry: none before 9:30 / Stop: – / Exit: – / Conditions: always / Data: intraday trade logs / Testable: yes (compare entries before vs after 9:30) / Claim: most mistakes happen 9:15–9:30 / Clarity: high
- **R1.3 Skip if below opening 30-min range** — Type: intraday / Market: NSE stocks / TF: 15-min / Entry: no long while price < first-30-min low (or range) / Stop: – / Exit: – / Conditions: – / Data: intraday OHLC / Testable: yes / Claim: none / Clarity: medium
- **R1.4 Stop for day after one rule break** — Type: other (risk) / Market: any / TF: daily / Entry: – / Stop: – / Exit: stop trading for day / Conditions: any rule violation / Data: trade journal / Testable: partly / Claim: – / Clarity: high

C. Forecasts: none.

D. Comment: Concrete red-candle pullback trigger + ₹20 cr opening value filter is testable. Weak: "good volume" threshold is inconsistent (₹20 cr good, ₹60–70 cr "not interested"), and the scanner logic itself is not disclosed.

---

### Video 2: EMA 20-50-200 Stock Selection Method for Swing Trading | Marathi | Dhan Marathi | 8CLCm0mesCc
Useful: YES

A. Key points
1. Swing setup: price above 200 EMA AND a fresh 20 EMA crossing above 50 EMA (crossover happened in the last day).
2. 50/200 = golden/death cross; this uses 20/50 for earlier signals.
3. Scan stocks, sort by volume highest → lowest, check charts.
4. Stop-loss on chart can be 2%, 5%, 10%, 20% depending on stock; size quantity so that total loss ≤ 1% (or 0.5%) of portfolio.
5. Target — number not given.

B. Rules
- **R2.1 Fresh 20/50 EMA bull cross above 200 EMA** — Type: swing / Market: NSE stocks / TF: daily / Entry: buy after 20 EMA crosses above 50 EMA (fresh, ≤1 day old) while close > 200 EMA / Stop: chart-based, number not given (2–20% range mentioned) / Exit: number not given / Conditions: prefer high volume stocks / Data: daily OHLCV, EMA 20/50/200 / Testable: yes / Claim: none / Clarity: medium
- **R2.2 Position size by portfolio risk** — Type: other (risk) / Market: any / TF: – / Entry: qty = (0.5–1% of portfolio) ÷ (entry − SL) / Stop: per trade SL / Exit: – / Conditions: – / Data: capital, SL distance / Testable: yes / Claim: – / Clarity: high

C. Forecasts: none.

D. Comment: Standard but cleanly testable crossover screen. No exit rule, so backtest needs an assumed exit (e.g. 20 EMA crossing back below 50 EMA).

---

### Video 3: The Secret Indicator to Enter Breakout Stocks Early | Stockeens | 8NvqHKmJ1h0
Useful: YES

A. Key points
1. RVol = today's cumulative volume as % of 50-day average daily volume (example: 4M vs 891K avg = 577%... transcript says "500%/577%").
2. Set volume MA length 50 and RVol length 50 (TradingView "Relative Volume"; plus "Intra-hour volume" by DSS Rajput for intraday backtest).
3. Use it only on stocks already "ready" to break out (near breakout zone / base).
4. Key signal: in first 5–15 min, RVol ≥ 10–20% of the 50-day average daily volume → strength coming, pre-breakout signal.
5. Claim: backtested winners typically had at least 10–15% RVol within first 5–15 min.
6. Entry: on 5-min chart, when price goes above the high of the first 5-min candle → buy (early entry before daily breakout close).
7. Examples: 16.2% RVol in first 5 min → 182% RVol by ~10:00 (≈45 min); Gabriel: 15% in first 5 min with near gap-up; Avanti Feeds example.
8. Benefit: earlier entry, smaller stop vs waiting for daily close above breakout. Stop — number not given (implied below first 5-min candle low).

B. Rules
- **R3.1 Early-session RVol pre-breakout entry** — Type: swing (intraday entry) / Market: NSE stocks near breakout zone / TF: 5-min entry, daily setup / Entry: RVol (vs 50D avg daily vol) ≥ 10% in first 5 min (or ≥10–20% within first 15 min) AND price > first 5-min candle high / Stop: number not given (assume first 5-min low) / Exit: number not given / Conditions: stock near breakout resistance on daily; gap-up acceptable / Data: 1-min/5-min volume, 50D avg volume, daily OHLC / Testable: yes / Claim: winners show ≥10–15% RVol in first 5–15 min; such days end at 100–150%+ RVol / Clarity: medium-high

C. Forecasts: none.

D. Comment: Good, quantifiable volume-pace filter (opening volume as % of daily average). Weakness: "stock ready to break out" is subjective; claim is based on looking at winners only (selection bias) — must test on all near-breakout stocks.

---

### Video 4: Top 3 Breakout Stocks List - Part 01 | The BullRun Stocks - Shubham Agrawal | BB4j-oBo_CI
Useful: PARTLY

A. Key points
1. Looks for multi-year breakouts: stock breaking a Nov-2021 high after ~5 years ("5-year breakout ready").
2. "IPO-based breakout": breaking above the post-IPO high.
3. Needs a WEEKLY close above resistance — no single weekly close yet = not confirmed.
4. Fundamental check: revenue growth >20% (Sep-25 → Sep-26), margins 7% → 10%, profit ~10x.
5. Old rejection level (Dec high) expected to act as support.
6. Ignore breakouts at levels already tried with multiple price-action zones; wants "pause then close".
7. Box pattern breakout watch.
8. Upcoming September-quarter results can make a stock breakout candidate next week.
9. Exit level example: if falls to 680–700, exit (stock name not given).
10. 50% return in 8 years = weak stock.
11. Part 2: 11-year breakouts.

B. Rules
- **R4.1 Multi-year (≥5y) high breakout with weekly close** — Type: positional / Market: NSE stocks / TF: weekly / Entry: weekly close above multi-year (≥5 yr) high or IPO high / Stop: below prior rejection/support zone, number not given / Exit: number not given / Conditions: revenue growth >20% YoY, margin expansion (e.g. 7%→10%), profit growth; level not already tested many times / Data: weekly OHLC, quarterly results / Testable: yes / Claim: none / Clarity: medium
- **R4.2 Results-triggered breakout candidate** — Type: positional / Market: NSE / TF: weekly / Entry: watch stock near multi-year high before quarterly result; enter on breakout after good result / Stop: number not given / Exit: number not given / Conditions: good result / Data: result dates, weekly OHLC / Testable: partly / Claim: – / Clarity: low

C. Forecasts: unnamed stock(s) may become breakout candidates "next week" (after early Dec-2026 results) — stock names not in transcript; untrackable.

D. Comment: Weekly-close confirmation + fundamental growth filter is sensible. Stock names missing from transcript, so forecasts cannot be tracked.

---

### Video 5: 99.99% Winning Rate Swing Strategy - Vivek Singhal | Trading With Vivek | Cfwz2FO0Nlg
Useful: PARTLY

A. Key points
1. Universe: a fixed list of ~40 quality companies (list source unclear; "40 / 4080" garbled — transcript may be wrong).
2. Buy when a stock in the list is at its 52-week low (examples: HDFC Life, Sanofi, Bayer CropScience, a pharma name).
3. Sell when stock reaches its all-time (lifetime) high (example target 4,975).
4. Max 4% of capital per stock.
5. No stop-loss mentioned.

B. Rules
- **R5.1 Quality-list 52-week-low buy, sell at ATH** — Type: positional/investing / Market: NSE large/quality stocks (≈40-stock list) / TF: daily / Entry: buy at 52-week low / Stop: none given / Exit: sell at all-time high / Conditions: stock in approved list; max 4% capital per stock / Data: daily prices, 52w low, ATH, list constituents / Testable: yes (needs list) / Claim: 99.99% win rate / Clarity: medium

C. Forecasts: HDFC Life, Sanofi India, Bayer CropScience to eventually reach their ATH from 52w-low (no date given).

D. Comment: The win-rate claim is illogical as stated — with no stop and an exit only at ATH, losers are simply held (unrealised), so "win rate" ignores holding time, capital lock-up and stocks that never recover. Test with time-to-exit and CAGR, not win rate.

---

### Video 6: 1 Click में Breakout ढूंढो | Neeraj joshi | D1E9BlXsR-M
Useful: YES

A. Key points
1. Indicator: "Range Detector" by LuxAlgo (TradingView).
2. Settings: Minimum range length 25 (default 20; max 30, beyond misses breakouts); Width 1.1 (default 1; reduces fakeouts); ATR length 300 (default 500).
3. Box turns green = bullish breakout, red = bearish breakdown.
4. Add Volume indicator. Valid breakout conditions: (a) normal/low volume during range; (b) volume rises at breakout; (c) breakout candle much bigger than range candles; (d) wait for breakout candle to close.
5. If breakout candle is very big → wait for retest of the breakout level, enter near it. If small → enter on next candle.
6. Stop: short = above recent swing high; long = below breakout candle or (safer) below swing low.
7. Target: nearest recent swing low/high, then earlier swings; or trail. Example R:R ~1:2, >1:3 to prior high.
8. Timeframe — number not given.

B. Rules
- **R6.1 Range Detector breakout (long/short)** — Type: intraday/swing / Market: any (stocks, index, crypto) / TF: number not given / Entry: after candle closes outside LuxAlgo range (len 25, width 1.1, ATR 300); small candle → enter next candle; big candle → wait retest of breakout level / Stop: long: below breakout candle low or swing low; short: above recent swing high / Exit: nearest swing high/low, then prior swings, or trail / Conditions: range volume normal/low; breakout volume above average; breakout candle bigger than range candles / Data: OHLCV, LuxAlgo indicator values / Testable: yes (big/small candle threshold needs definition, e.g. >2× avg range body) / Claim: about 1:2 to 1:3 R:R / Clarity: medium

C. Forecasts: none.

D. Comment: Useful specific indicator settings. "Big candle" vs "small candle" is undefined — define with ATR multiple before testing. Crypto leverage promo ignored.

---

### Video 7: Stop Chasing Breakouts - Low Risk High Reward Swing Trading Strategy | Breakout with Motilal Oswal | Ede_9y6H-So
Useful: YES

A. Key points
1. "Momentum thrust setup with cheat entry": stock has a strong momentum run (example 24% above moving average), then pulls back/consolidates at the 20-day MA (sometimes 50-day).
2. Buy while price "hugs" the 20-day MA (before re-breakout) = cheat entry, earlier than breakout or breakout-retest buyers.
3. Better odds: 5–6 days consolidation around 10/20 MA (EMA), volumes contracting/tight.
4. Stop: 4–5% below entry (5% buffer); below 20DMA = setup invalid.
5. Target: 1:2 → ~10% (7.5–10%). Max risk 5%, max gain 10%.
6. Buying at the top typically means ~10% drawdown on the pullback.
7. Position size: max 10% of trading portfolio in one stock.
8. Prefer good fundamentals / good sector. Examples: HFCL (optical fibre theme, ATH breakout), Kirloskar Pneumatic (example where 5% SL hit exactly then reversed).

B. Rules
- **R7.1 20-DMA cheat entry in momentum stock** — Type: swing / Market: NSE stocks / TF: daily / Entry: after strong run (e.g. ≥20% above 20DMA at peak), buy when price pulls back and holds the 20-day MA for 5–6 days with contracting volume / Stop: 5% below entry (or close below 20DMA) / Exit: +10% target (1:2) / Conditions: volume dry-up during consolidation; good sector/fundamentals; max 10% of portfolio per stock / Data: daily OHLCV, 20/50 DMA / Testable: yes / Claim: low risk, high reward vs chasing breakout / Clarity: high

C. Forecasts: none dated (HFCL implied bullish continuation).

D. Comment: Clear numbers (5% stop, 10% target, 5–6 day consolidation, 10% size). Weak point: "strong momentum" threshold not fixed — 24% above MA is only an example.

---

### Video 8: VOLUME Analysis TRADING STRATEGY | Neeraj joshi | IRBrPbPrKME
Useful: PARTLY

A. Key points
1. Volume counts each share once (buy = sell); green/red volume bars do not mean more buyers or sellers.
2. Add volume MA on the volume indicator (length not given; TV default 20).
3. Price up + volume above avg = strong bullish; price down + volume above avg = strong bearish; price up + volume ≤ avg = weak bullish; price down + volume ≤ avg = weak bearish (possible reversal).
4. Bullish pattern (hammer) with rising volume after decline → buy.

B. Rules
- **R8.1 Hammer + above-average volume after decline** — Type: swing / Market: stocks / TF: number not given / Entry: buy after hammer with volume > volume MA following a downtrend / Stop: number not given / Exit: number not given / Conditions: decline on below-average volume (weak trend) before hammer / Data: OHLCV, volume MA / Testable: yes / Claim: – / Clarity: low
- **R8.2 Low-volume decline = weak, reversal-prone** — Type: swing / Market: stocks / TF: any / Entry: look for long reversal signal when down-move volume < MA / Stop: not given / Exit: not given / Conditions: – / Data: OHLCV / Testable: partly / Claim: – / Clarity: low

C. Forecasts: none.

D. Comment: Mostly textbook volume-price theory. Only testable idea is "low-volume selloff + hammer with volume spike"; needs defined stop/target.

---

### Video 9: Stock Trading: Moving Averages | Charles Schwab | IvvUbh-cnX4
Useful: NO — generic definitions of 20/50/200-day SMAs as trend tools and support; no specific entry/exit rule or statistic.

---

### Video 10: How to Find Stocks Before the BIG MOVE – Volume Breakout Intraday Strategy | Rathod Darshan | OLWwatH32M0
Useful: YES

A. Key points
1. Timeframe 5-min. No indicators, no MAs.
2. Rule 1: look at the previous 3 days' 5-min volume bars; today's FIRST 5-min candle volume must be bigger than the biggest 5-min volume bar of those 3 days.
3. Let the first 5-min candle close; trade in its direction (break of high for long / low for short — the exact trigger is implied, not explicit).
4. Exit all positions around 3:15 PM.
5. Trail stop; move to breakeven once in profit (trigger number not given).
6. Caution: if the biggest bar of previous days is the last (3:15–3:30) candle, compare carefully (closing-auction volume distorts).
7. Claim: finds 4–5% movers / top gainers-losers in the first 5 min.
8. Second part (seasonality/short holding): TVS Motor "closed positive 16 times in a year" (unclear base — transcript may be wrong); a tool showing Nifty 500 best/worst seasonal stocks; example Anand Rathi +6% then +29%; hold 1 week / 1 month from 19 Sep.

B. Rules
- **R10.1 First 5-min volume > 3-day max 5-min volume** — Type: intraday / Market: NSE stocks (Nifty 500 / F&O) / TF: 5-min / Entry: after first 5-min candle closes, enter in candle direction on break of its high (long) or low (short) / Stop: opposite end of first 5-min candle (implied; number not given) / Exit: 3:15 PM, or trailing stop moved to breakeven / Conditions: first-candle volume > largest 5-min volume bar of previous 3 sessions (exclude last candle) / Data: 5-min OHLCV, 4 days / Testable: yes / Claim: catches 4–5% movers / Clarity: medium-high
- **R10.2 Monthly seasonality pick** — Type: swing / Market: Nifty 500 / TF: 1 week–1 month / Entry: buy stocks with best historical performance for the coming month / Stop: number not given / Exit: after 1 week or 1 month / Conditions: number of positive years in that month (threshold not given) / Data: ≥10 years of monthly returns / Testable: yes / Claim: TVS Motor positive 16 times (base unclear) / Clarity: low

C. Forecasts: none dated.

D. Comment: R10.1 is a very clean, mechanical opening-volume filter — high priority to test. Seasonality section is vague.

---

### Video 11: One Up On Wall Street - Peter Lynch | Great Investopedia | Puf8MSdGWjk
Useful: PARTLY

A. Key points
1. Invest in what you know; 10-baggers often found close to home (malls, your workplace, products you use — L'eggs/Hanes example).
2. Money needed in the next 2–3 years should not be in stocks (transcript partly garbled).
3. Classify every stock: slow grower, stalwart, fast grower (20–25%/yr earnings growth = 10–100-bagger zone, high risk), cyclical, turnaround, asset play.
4. Prefer boring / no-growth industries (funerals) over hot high-growth industries with heavy competition (Xerox example: 20+ competitors).
5. Share buybacks = best reward to shareholders; "diworsification" (bad acquisitions) = negative (Genesco, General Mills went from 11 businesses to 2).
6. P/E ≈ years to earn back price; avoid excessively high P/E. P/E low for slow growers, high for fast growers, cyclicals in between.
7. When most stocks trade at inflated P/Es → market top risk (1973–74, 1987).
8. Two-minute drill per category: stalwart — P/E vs its own range, recent run-up, growth acceleration; fast grower — runway for expansion, debt not excessive; turnaround — has company acted, is plan working; asset play — hidden asset value; insider buying & steady earnings & no debt = positive.
9. Balance sheet: cash + marketable securities vs long-term debt; rising cash and falling debt = prosperity (Ford 1987).
10. Funded long-term debt (bonds, 15–30 yr) safer than bank debt callable on demand.
11. Overvalued assets with high debt → book value can be negative (400 assets/300 debt; if assets fetch 200 → −100).
12. Cash flow matters (example cut off).

B. Rules
- **R11.1 Fast grower screen** — Type: investing / Market: equities / TF: multi-year / Entry: EPS growth 20–25%/yr, P/E not excessive vs growth, debt not excessive, long expansion runway / Stop: thesis break / Exit: growth slows or P/E extreme / Conditions: – / Data: EPS history, P/E, debt/equity / Testable: partly / Claim: 10–100-bagger zone / Clarity: medium
- **R11.2 Stalwart buy at low end of own P/E range** — Type: investing / Market: large caps / TF: 1–3 yr / Entry: P/E near bottom of its own historical range, no recent sharp run-up / Stop: – / Exit: P/E at top of range / Conditions: steady earnings / Data: 10y P/E history / Testable: yes / Claim: – / Clarity: medium
- **R11.3 Balance sheet health: cash up, debt down** — Type: investing / Market: equities / TF: annual / Entry: favour companies where (cash + marketable securities) rising and long-term debt falling YoY / Stop: – / Exit: – / Conditions: – / Data: balance sheets / Testable: yes / Claim: sign of prosperity / Clarity: high
- **R11.4 Buyback + insider buying + no debt** — Type: investing / Market: equities / TF: multi-year / Entry: prefer companies doing buybacks with insider buying and little debt; avoid serial acquirers / Stop: – / Exit: – / Conditions: – / Data: buyback, insider trade, debt data / Testable: yes / Claim: – / Clarity: medium
- **R11.5 Market-wide high P/E warning** — Type: macro / Market: index / TF: years / Entry: reduce risk when most stocks show inflated P/Es / Stop: – / Exit: – / Conditions: – / Data: index/median P/E history / Testable: yes / Claim: preceded 1973–74 and 1987 drops / Clarity: medium

C. Forecasts: none.

D. Comment: Classic, logical principles; the categorisation framework and "P/E within own range" are screenable for Indian stocks. Not new, but more concrete than generic "invest long term".

---

### Video 12: How I Scan 5000 stocks to find the Best Swing Trades | Breakout with Motilal Oswal | RWtgM5hxtJ8
Useful: YES

A. Key points
1. Liquidity filter: daily volume ≥ 50 lakh shares (to exit easily).
2. Market cap ≥ ₹5,000 cr (avoid micro/small caps for swing). These two filters cut ~5,000 stocks to 195.
3. Price within 0–5% below 52-week high (or all-time high). Variants: 0–3% stricter, 0–10% looser.
4. Price above 50-day MA (momentum characteristic).
5. ATH-only version gave ~17 symbols — "even better" stocks.
6. Then check charts manually for breakouts; expect ~2–3 good setups per week.

B. Rules
- **R12.1 Momentum near-high swing scanner** — Type: swing / Market: NSE / TF: daily / Entry: candidates where mcap ≥ ₹5,000 cr, daily volume ≥ 50 lakh shares, close within 5% of 52w high (or ATH), close > 50 DMA; enter on chart breakout (trigger number not given) / Stop: number not given / Exit: number not given / Conditions: – / Data: daily OHLCV, mcap, 52w high, ATH / Testable: yes / Claim: ~2–3 setups per week / Clarity: high (screen), low (trade)

C. Forecasts: none.

D. Comment: Fully specified screen; good universe builder for R7.1 / R17.1. No entry/exit rule — combine with another setup to test.

---

### Video 13: Water treatment stocks in India | Technofunda Sector Analysis | Vivek Mashrani | RpjJJpwIpgE
Useful: PARTLY

A. Key points (theme)
1. Thesis: water scarcity/pollution → water treatment a multi-year megatrend.
2. Stats cited: India has 18% of world population, 4% of water resources; ranked in bottom 5 of 180 countries in water quality index (score 18.9); ~70% water contaminated; ~63% wastewater treatment gap; usable fresh water <3% of world water.
3. Government budget allocation to water sector ₹98,000 cr in FY2024-25, ~20% higher than FY22 (transcript may be wrong).
4. Combined revenue of listed water-related players ~₹32,000 cr/yr.
5. Value chain: EPC/treatment plants, membranes/chemicals (Ion Exchange), equipment/gates/intake, pumps, pipes.
6. Example (name not in transcript, inc. 1973, 6 plants): half-year revenue +73%, profits ~3x; consolidated revenue +61%, PAT +200%; market cap ~₹3,700 cr with large order book.
7. Order-book vs market cap: pipe company mcap ₹17,000 cr, sales ≈ same (P/S ~1), order book ₹8,500 cr; Ion Exchange mcap ₹9,200 cr, order book ₹3,500 cr; VA Tech Wabag mcap ₹10,000 cr, order book ₹14,500 cr; EMS order book "8,73_ cr" (transcript may be wrong).
8. While market fell ~10%, some water stocks near 52w high/ATH — don't sell just because at ATH (relative strength).
9. Check ROE, growth, margins before choosing.

B. Rules
- **R13.1 Order book / market cap screen within theme** — Type: investing / Market: NSE water-sector stocks / TF: 1–3 yr / Entry: prefer high order book ÷ market cap (e.g. Wabag 1.45x), with good ROE, growth, margins / Stop: – / Exit: – / Conditions: theme stocks / Data: order book, mcap, ROE, sales growth / Testable: partly / Claim: water = multi-year mega trend / Clarity: medium
- **R13.2 Relative strength in market fall** — Type: positional / Market: NSE / TF: weekly / Entry: favour stocks at/near 52w high while index is down ~10% / Stop: number not given / Exit: number not given / Conditions: fundamentals good / Data: index drawdown, stock 52w high / Testable: yes / Claim: – / Clarity: medium

C. Forecasts to track: Water treatment theme (VA Tech Wabag, Ion Exchange, EMS, pipe companies) to outperform "for years to come" — from 2026-12-03, no specific horizon.

D. Comment: Order-book-to-market-cap comparison is a useful concrete metric. Sector stats are unsourced; order book ≠ profit (EPC margins/working capital matter).

---

### Video 14: NiftyBees & BankBees | ETF Trading Strategy | Pushkar Raj Thakur | S5wKAioABck
Useful: YES

A. Key points
1. Bank Nifty has 12 banks; Nifty 50 has 50 stocks; can't buy index directly → futures, MF or ETF.
2. Accumulation rule: invest a fixed amount in NiftyBees/BankBees only on days the daily candle is red (or day's % change negative, e.g. −1.43%); skip green days and wait for the next red one.
3. Back-to-back red days lower average cost.
4. Invest larger amount when a big red candle forms and Nifty Supertrend is negative (example: election result day, June 2024). Supertrend settings/timeframe not given ("weekly trend" mentioned).
5. Claim: this beats a fixed monthly SIP.
6. Pledge benefit: NiftyBees haircut ~10% vs ≥20% for most other ETFs/securities; ₹10 lakh NiftyBees → ~₹9 lakh margin (transcript cut); 50% cash component needed for positions; no interest on pledge margin for intraday (broker-specific — verify).
7. ETF vs index low-to-high return showed 176% vs 125% (looks like a data/transcript error — verify).

B. Rules
- **R14.1 Buy index ETF only on red days** — Type: investing / Market: NiftyBees, BankBees / TF: daily / Entry: fixed amount on each day with close < previous close (or red candle); none on green days / Stop: none / Exit: none (accumulation) / Conditions: – / Data: daily ETF/index OHLC / Testable: yes / Claim: beats monthly SIP / Clarity: high
- **R14.2 Extra lump sum on big red day + negative Supertrend** — Type: investing / Market: Nifty ETFs / TF: daily/weekly / Entry: larger allocation when big red candle (size not given) and Nifty Supertrend is bearish / Stop: – / Exit: – / Conditions: – / Data: Supertrend (params not given) / Testable: partly / Claim: – / Clarity: low

C. Forecasts: none.

D. Comment: R14.1 is easy to backtest vs monthly SIP; edge is likely small because daily red/green is near-random. Test with identical total capital deployed and include idle-cash return.

---

### Video 15: Breakout & Breakdown Trading Explained in Share Market | Pushkar Raj Thakur | SoCTj459O6Y
Useful: YES

A. Key points
1. Sideways market = no-trade zone; wait for breakout.
2. Most breakouts fail; confirm with volume — volume was dried up before and rises at breakout.
3. Long: after candle breaks resistance with rising volume → enter; stop = broken resistance (now support); target = next resistance (R1 → R2), using pivot points or drawn S/R.
4. Breakdown: after breakdown candle, enter short when next candle breaks the breakdown candle's low, only if volume rising; stop = broken support (now resistance); target next support/pivot.
5. Trailing: after reaching first level, trail stop to the high of each prior candle (short) candle by candle.
6. Shown on 5-min; claim: higher timeframe (15-min) = higher accuracy.
7. R:R 1:2 / 1:3. Instruments: put buy, call sell, futures.

B. Rules
- **R15.1 Breakdown short on break of breakdown-candle low** — Type: intraday / Market: NSE stocks/index (futures/options) / TF: 5-min (15-min preferred) / Entry: next candle trades below low of the candle that closed below support, volume above prior bars / Stop: above broken support (or breakdown candle high) / Exit: next support/pivot (S1/S2) or trail stop to previous candle high / Conditions: volume dried up in range, expands on breakdown / Data: intraday OHLCV, pivot points / Testable: yes / Claim: most breakouts are false without volume; 15-min more accurate / Clarity: medium-high
- **R15.2 Breakout long with S/R flip stop** — Type: intraday / Market: same / TF: 5/15-min / Entry: candle closes above resistance with rising volume (or next candle breaks its high) / Stop: below broken resistance / Exit: next resistance/pivot; trail under prior candle lows / Conditions: same volume rule / Data: same / Testable: yes / Claim: – / Clarity: medium

C. Forecasts: none.

D. Comment: Clear mechanical trigger (break of breakdown candle's low) and candle-by-candle trail. "Volume rising" needs a numeric definition (e.g. > 20-bar avg).

---

### Video 16: Find BREAKOUT Stocks in 2 Minutes | Neeraj joshi | SvrBBPsmTs0
Useful: PARTLY

A. Key points
1. Uses a candlestick-pattern screener (Investing.com-type) across 6,845 stocks with pattern reliability stars (1 star = low).
2. Filter: 1-day timeframe only, bullish only, high reliability (top star rating), "forming or completed".
3. Result: only 3 of 6,845 stocks (example: Three Outside Up).
4. Three Outside Up = red candle, then green bullish engulfing (opens below red, closes above red), then third candle closes above the green candle's close.
5. Patterns fail without volume; confirm with volume rising above average. Example failed without volume; L&T example rising with some volume.

B. Rules
- **R16.1 Daily Three Outside Up + volume confirmation** — Type: swing / Market: NSE stocks / TF: daily / Entry: buy after Three Outside Up completes with volume > average (MA length not given) / Stop: number not given (logical: below pattern low) / Exit: number not given / Conditions: high-reliability pattern only / Data: daily OHLCV / Testable: yes / Claim: volume increases reliability / Clarity: medium

C. Forecasts: none.

D. Comment: Mostly a screener tour; the testable piece is Three Outside Up with volume filter. Needs stop/exit and trend context.

---

### Video 17: How To Spot Fake Breakouts in Indian Stocks | Breakout Checklist Explained | Breakout with Motilal Oswal | VVyDGCKRMEk
Useful: YES

A. Key points
1. Claim: ~90% of breakouts don't sustain. Breakout + retest entry is "always better".
2. Volume essential; low-volume breakout (one big buyer ₹1–3 cr can push illiquid stock / upper circuit) = weak.
3. Breakouts driven by real fundamental change/earnings > breakouts driven by news/policy/global headlines (news can reverse).
4. Use weekly timeframe: enter only on WEEKLY close above level, not on 1-hr/15-min/daily pokes. Example: intraday 1-hr breakout led to ~5% loss within a few hours.
5. Multiple rejections (e.g. 5 times) at a level → wait.
6. Fake signs: long upper wick on breakout candle; next day big red candle.
7. Overhead supply: old buyers at breakeven sell (Paytm example: 2022 buyers / IPO buyers near ₹2,000). "Open air" above = faster move.
8. Weak market breadth/health → fewer successful breakouts.
9. Follow-through: next week should continue up (green). Growth stocks keep going for weeks; weekly moves of 4, 8, 12, 16 weeks.
10. Checklist: clear resistance break → strength + volume → follow-through.

B. Rules
- **R17.1 Weekly-close breakout with volume & follow-through** — Type: positional / Market: NSE stocks / TF: weekly / Entry: weekly close above resistance with weekly volume above average; preferably buy on retest or after next week confirms / Stop: number not given (below breakout level) / Exit: number not given (hold 4–16 weeks while trend continues) / Conditions: no long upper wick on breakout candle; no big red candle next session; no heavy overhead supply just above; market breadth healthy; earnings-driven not news-driven / Data: weekly OHLCV, breadth (% stocks > 200DMA), earnings / Testable: yes / Claim: 90% of breakouts fail / Clarity: medium
- **R17.2 Avoid intraday/1-hr breakout entries** — Type: swing / Market: NSE / TF: 1-hr/15-min vs weekly / Entry: do not buy intraday breakout poke / Stop: – / Exit: – / Conditions: – / Data: intraday + weekly data / Testable: yes (compare) / Claim: example 5% loss in hours / Clarity: medium

C. Forecasts: none.

D. Comment: Good fake-breakout checklist; parts are quantifiable (wick ratio, next-day red, breadth). The "90% fail" claim is unsupported and contradicts the channel's own breakout scanner video — test it.

---

## 1. Top 10 most promising rules

1. **R10.1** (V10) First 5-min volume > biggest 5-min bar of prior 3 days, trade first-candle break, exit 3:15 — fully mechanical, easy to backtest.
2. **R3.1** (V3) RVol ≥10% of 50-day avg volume in first 5 min + first 5-min high break on near-breakout stock — quantified volume pace, early low-risk entry.
3. **R7.1** (V7) 20-DMA cheat entry after momentum run, 5–6 day tight consolidation, 5% stop / 10% target — all numbers given.
4. **R12.1** (V12) Mcap ≥₹5,000 cr, volume ≥50 lakh, within 5% of 52w high, >50DMA — clean universe filter to pair with R7.1/R17.1.
5. **R1.1** (V1) After 9:30, 15-min red pullback candle high break on stock with ≥₹20 cr opening value, 1:3 target — concrete trigger.
6. **R17.1** (V17) Weekly-close breakout + volume + no long wick + next-week follow-through — strong false-breakout filter.
7. **R2.1** (V2) Fresh 20/50 EMA bull cross above 200 EMA with 1% risk sizing — simple, testable trend-entry screen.
8. **R15.1** (V15) Short on break of breakdown-candle low with volume, stop at flipped support, candle-by-candle trail — mechanical intraday.
9. **R14.1** (V14) Buy NiftyBees/BankBees only on red days vs monthly SIP — trivial to backtest, low risk.
10. **R6.1** (V6) LuxAlgo Range Detector (25 / 1.1 / 300) breakout with volume & retest rule — specific settings, needs "big candle" definition.

## 2. CSV

```csv
packet,video_id,title,rule,type,market,timeframe,entry,stop,exit,conditions,data_needed,testable,claim,clarity
Packet_2026-12-03_01,87muCJXHE60,"Volume Breakout Strategy Explained | Entry, Stop Loss, Target & All Doubts Cleared","R1.1 15-min red-candle high break on volume stock",intraday,"NSE cash & F&O stocks (close>30)","15-min + daily","After 9:30, price crosses high of first red pullback candle and holds ~1 min","Below red candle low","Book at 1:3-1:4 R:R same day","Scanner top % gainer; first 15-30 min traded value >= ~Rs20 cr and above prior candles; no daily resistance overhead; price not below first-30-min range","15-min OHLCV, traded value, daily OHLC",yes,"50% win at 1:3-1:5 is profitable; SL rarely hit with right selection",medium
Packet_2026-12-03_01,87muCJXHE60,"Volume Breakout Strategy Explained | Entry, Stop Loss, Target & All Doubts Cleared","R1.2 No trades 9:15-9:30",intraday,NSE,intraday,"No entry before 9:30",-,-,always,"Intraday trade logs",yes,"Most mistakes happen 9:15-9:30",high
Packet_2026-12-03_01,87muCJXHE60,"Volume Breakout Strategy Explained | Entry, Stop Loss, Target & All Doubts Cleared","R1.3 Skip long if price below opening 30-min range",intraday,"NSE stocks",15-min,"No long while price below first-30-min range",-,-,-,"Intraday OHLC",yes,-,medium
Packet_2026-12-03_01,87muCJXHE60,"Volume Breakout Strategy Explained | Entry, Stop Loss, Target & All Doubts Cleared","R1.4 Stop trading for the day after one rule break",other,any,daily,-,-,"Stop trading for the day","Any rule violation","Trade journal",partly,-,high
Packet_2026-12-03_01,8CLCm0mesCc,"EMA 20-50-200 Stock Selection Method for Swing Trading | Marathi","R2.1 Fresh 20/50 EMA bull cross above 200 EMA",swing,"NSE stocks",daily,"Buy after 20 EMA crosses above 50 EMA (<=1 day old) while close > 200 EMA","Chart-based; number not given (2-20% range mentioned)","number not given","Prefer high-volume stocks","Daily OHLCV, EMA 20/50/200",yes,-,medium
Packet_2026-12-03_01,8CLCm0mesCc,"EMA 20-50-200 Stock Selection Method for Swing Trading | Marathi","R2.2 Size so loss <= 0.5-1% of portfolio",other,any,-,"Qty = (0.5-1% of portfolio) / (entry - SL)","Per-trade SL",-,-,"Capital, SL distance",yes,-,high
Packet_2026-12-03_01,8NvqHKmJ1h0,"The Secret Indicator to Enter Breakout Stocks Early | Enter Stocks before they Breakout.","R3.1 Early-session RVol pre-breakout entry",swing,"NSE stocks near breakout zone","5-min entry, daily setup","RVol vs 50D avg daily volume >= 10% in first 5 min (or 10-20% in first 15 min) and price > first 5-min candle high","number not given (assume first 5-min low)","number not given","Stock near daily breakout resistance; gap-up acceptable","1/5-min volume, 50D avg volume, daily OHLC",yes,"Winners show >=10-15% RVol in first 5-15 min and 100-150%+ by day end",medium
Packet_2026-12-03_01,BB4j-oBo_CI,"Top 3 Breakout Stocks List - Part 01 | Breakout Stocks to Watch Now | Swing Trading | SEBI Reg. RA","R4.1 Multi-year (>=5y) or IPO-high breakout on weekly close",positional,"NSE stocks",weekly,"Weekly close above multi-year high or IPO high","Below prior rejection/support zone; number not given","number not given","Revenue growth >20% YoY; margin expansion (e.g. 7%->10%); profit growth; level not already tested many times","Weekly OHLC, quarterly results",yes,-,medium
Packet_2026-12-03_01,BB4j-oBo_CI,"Top 3 Breakout Stocks List - Part 01 | Breakout Stocks to Watch Now | Swing Trading | SEBI Reg. RA","R4.2 Results-triggered breakout candidate",positional,NSE,weekly,"Enter on breakout after good quarterly result for stock near multi-year high","number not given","number not given","Good result","Result dates, weekly OHLC",partly,-,low
Packet_2026-12-03_01,Cfwz2FO0Nlg,"99.99% Winning Rate Swing Strategy - Vivek Singhal","R5.1 Quality-list 52-week-low buy, sell at ATH",positional,"NSE quality stocks (~40-stock list)",daily,"Buy when stock hits 52-week low","None given","Sell at all-time high","Stock in approved list; max 4% capital per stock","Daily prices, 52w low, ATH, list",yes,"99.99% win rate (ignores holding time and unrealised losses)",medium
Packet_2026-12-03_01,D1E9BlXsR-M,"1 Click में Breakout ढूंढो : Secret Trading Strategy Revealed | Breakout Trading Strategies","R6.1 LuxAlgo Range Detector breakout",swing,"Any (stocks, index, crypto)","number not given","After candle closes outside range (len 25, width 1.1, ATR 300); small candle -> next candle; big candle -> wait retest","Long: below breakout candle low or swing low; Short: above recent swing high","Nearest swing high/low, then prior swings, or trail","Range volume normal/low; breakout volume above average; breakout candle bigger than range candles","OHLCV, LuxAlgo Range Detector",yes,"About 1:2 to 1:3 R:R",medium
Packet_2026-12-03_01,Ede_9y6H-So,"Stop Chasing Breakouts - Use This Low Risk High Reward Swing Trading Strategy Instead","R7.1 20-DMA cheat entry in momentum stock",swing,"NSE stocks",daily,"After strong run (e.g. ~24% above MA), buy while price holds 20 DMA for 5-6 days","5% below entry (or close below 20 DMA)","+10% target (1:2)","Volume contracting during consolidation; good sector/fundamentals; max 10% of portfolio per stock","Daily OHLCV, 20/50 DMA",yes,"Low risk high reward vs chasing breakout",high
Packet_2026-12-03_01,IRBrPbPrKME,"VOLUME Analysis TRADING STRATEGY | Price action Trading for Beginners in Stock Market Intraday","R8.1 Hammer + above-average volume after decline",swing,stocks,"number not given","Buy after hammer with volume > volume MA following downtrend","number not given","number not given","Decline on below-average volume before hammer","OHLCV, volume MA",yes,-,low
Packet_2026-12-03_01,IRBrPbPrKME,"VOLUME Analysis TRADING STRATEGY | Price action Trading for Beginners in Stock Market Intraday","R8.2 Low-volume decline is weak and reversal-prone",swing,stocks,any,"Look for long reversal signal when down-move volume < MA","number not given","number not given",-,OHLCV,partly,-,low
Packet_2026-12-03_01,OLWwatH32M0,"How to Find Stocks Before the BIG MOVE – Volume Breakout Intraday Strategy | Rathod Darshan","R10.1 First 5-min volume > 3-day max 5-min volume",intraday,"NSE stocks",5-min,"After first 5-min candle closes, enter on break of its high (long) or low (short)","Opposite end of first 5-min candle (implied)","Exit 3:15 PM or trailing SL moved to breakeven","First-candle volume > largest 5-min bar of previous 3 sessions (exclude last candle)","5-min OHLCV, 4 days",yes,"Catches 4-5% movers",medium
Packet_2026-12-03_01,OLWwatH32M0,"How to Find Stocks Before the BIG MOVE – Volume Breakout Intraday Strategy | Rathod Darshan","R10.2 Monthly seasonality pick",swing,"Nifty 500","1 week-1 month","Buy stocks with best historical record for the coming month","number not given","After 1 week or 1 month","Count of positive years in that month (threshold not given)",">=10y monthly returns",yes,"TVS Motor positive 16 times (base unclear; transcript may be wrong)",low
Packet_2026-12-03_01,Puf8MSdGWjk,"One Up On Wall Street - Peter Lynch","R11.1 Fast grower screen",investing,equities,multi-year,"EPS growth 20-25%/yr, P/E not excessive vs growth, low debt, long runway","Thesis break","Growth slows or P/E extreme",-,"EPS history, P/E, debt/equity",partly,"10-100 bagger zone",medium
Packet_2026-12-03_01,Puf8MSdGWjk,"One Up On Wall Street - Peter Lynch","R11.2 Stalwart at low end of own P/E range",investing,"large caps","1-3 yr","P/E near bottom of own historical range, no recent sharp run-up",-,"P/E at top of range","Steady earnings","10y P/E history",yes,-,medium
Packet_2026-12-03_01,Puf8MSdGWjk,"One Up On Wall Street - Peter Lynch","R11.3 Cash up, long-term debt down",investing,equities,annual,"Favour companies with rising cash + marketable securities and falling LT debt YoY",-,-,-,"Balance sheets",yes,"Sign of prosperity",high
Packet_2026-12-03_01,Puf8MSdGWjk,"One Up On Wall Street - Peter Lynch","R11.4 Buybacks + insider buying + no debt; avoid serial acquirers",investing,equities,multi-year,"Prefer buyback companies with insider buying and little debt",-,-,-,"Buyback, insider trades, debt",yes,-,medium
Packet_2026-12-03_01,Puf8MSdGWjk,"One Up On Wall Street - Peter Lynch","R11.5 Market-wide high P/E warning",macro,index,years,"Reduce risk when most stocks trade at inflated P/E",-,-,-,"Median/index P/E history",yes,"Preceded 1973-74 and 1987 drops",medium
Packet_2026-12-03_01,RWtgM5hxtJ8,"How I Scan 5000 stocks to find the Best Swing Trades","R12.1 Momentum near-high swing scanner",swing,NSE,daily,"Mcap >= Rs5000 cr, daily volume >= 50 lakh shares, close within 0-5% of 52w high (or ATH), close > 50 DMA; enter on chart breakout","number not given","number not given","Variants 0-3% / 0-10% from high; ATH-only gives ~17 stocks","Daily OHLCV, mcap, 52w high, ATH",yes,"~2-3 good setups per week",high
Packet_2026-12-03_01,RpjJJpwIpgE,"Water treatment stocks in India | Technofunda Sector Analysis","R13.1 Order book / market cap screen in water theme",investing,"NSE water-sector stocks","1-3 yr","Prefer high order book / mcap with good ROE, growth, margins",-,-,"Theme stocks (Wabag, Ion Exchange, EMS, pipes)","Order book, mcap, ROE, sales growth",partly,"Water treatment = multi-year megatrend",medium
Packet_2026-12-03_01,RpjJJpwIpgE,"Water treatment stocks in India | Technofunda Sector Analysis","R13.2 Relative strength at 52w high while index falls ~10%",positional,NSE,weekly,"Favour stocks at/near 52w high while index down ~10%","number not given","number not given","Fundamentals good","Index drawdown, 52w highs",yes,-,medium
Packet_2026-12-03_01,S5wKAioABck,"NiftyBees & BankBees | ETF Trading Strategy #ETF","R14.1 Buy index ETF only on red days",investing,"NiftyBees, BankBees",daily,"Fixed amount on each red/negative-close day; none on green days",none,"none (accumulate)",-,"Daily ETF/index OHLC",yes,"Beats monthly SIP",high
Packet_2026-12-03_01,S5wKAioABck,"NiftyBees & BankBees | ETF Trading Strategy #ETF","R14.2 Extra lump sum on big red day with bearish Supertrend",investing,"Nifty ETFs","daily/weekly","Larger allocation when big red candle and Nifty Supertrend bearish",-,-,"Supertrend params and big-candle size not given","Supertrend, OHLC",partly,-,low
Packet_2026-12-03_01,SoCTj459O6Y,"Breakout & Breakdown Trading Explained in Share Market","R15.1 Breakdown short on break of breakdown-candle low",intraday,"NSE stocks/index (futures, options)","5-min (15-min preferred)","Next candle breaks low of candle that closed below support, with rising volume","Above broken support (or breakdown candle high)","Next support/pivot or trail SL to previous candle high","Volume dried in range and expands on breakdown","Intraday OHLCV, pivot points",yes,"Most breakouts false without volume; 15-min more accurate",medium
Packet_2026-12-03_01,SoCTj459O6Y,"Breakout & Breakdown Trading Explained in Share Market","R15.2 Breakout long with S/R flip stop",intraday,"NSE stocks/index","5/15-min","Candle closes above resistance with rising volume (or next candle breaks its high)","Below broken resistance","Next resistance/pivot; trail under prior candle lows","Volume expansion at breakout","Intraday OHLCV, pivot points",yes,-,medium
Packet_2026-12-03_01,SvrBBPsmTs0,"Find BREAKOUT Stocks in 2 Minutes: Trading For Beginners in Share Market | Stock Market","R16.1 Daily Three Outside Up + volume confirmation",swing,"NSE stocks",daily,"Buy after Three Outside Up completes with volume above average","number not given (logical: below pattern low)","number not given","High-reliability pattern only","Daily OHLCV",yes,"Volume increases pattern reliability",medium
Packet_2026-12-03_01,VVyDGCKRMEk,"How To Spot Fake Breakouts in Indian Stocks | Breakout Checklist Explained","R17.1 Weekly-close breakout with volume and follow-through",positional,"NSE stocks",weekly,"Weekly close above resistance with above-average weekly volume; prefer retest or next-week confirmation","number not given (below breakout level)","number not given (hold 4-16 weeks while trend holds)","No long upper wick; no big red next candle; no heavy overhead supply; healthy breadth; earnings-driven not news-driven","Weekly OHLCV, breadth, earnings",yes,"90% of breakouts fail",medium
Packet_2026-12-03_01,VVyDGCKRMEk,"How To Spot Fake Breakouts in Indian Stocks | Breakout Checklist Explained","R17.2 Avoid intraday/1-hr breakout entries",swing,NSE,"1-hr/15-min vs weekly","Do not buy intraday breakout pokes; wait weekly close",-,-,-,"Intraday + weekly data",yes,"Example ~5% loss within hours",medium
```

ALL VIDEOS DONE: 17
