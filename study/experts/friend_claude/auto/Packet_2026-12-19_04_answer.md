# Packet_2026-12-19_04 — Answer

Note: items 22-33 are articles, not videos; their "video_id" below is the article id from the URL.

### Video 1: PSX Dividend Jackpot! Accumulate These 10 Stocks Before Board Meetings! | Farsan PSX | -uBUkGPzKhk
Useful: PARTLY (Pakistan PSX market; idea of pre-dividend run-up can be tested on NSE too)
A. Key points
1. Market is Pakistan Stock Exchange (PSX), not India.
2. Idea: low-volume dividend stocks run up when dividend news/board meeting approaches; accumulate before, sell into the run-up.
3. SEPL: last year paid Rs 8 or 9 dividend; price ran to 220+; dividend date was ~1.5 months later but price ran "non-stop" in the last week before the announcement.
4. Pattern claimed: some companies pay a small dividend first, then a big one next quarter; after the small dividend the price drifts to lower lows -> accumulate ("truck bhar lo") there, before the big-dividend quarter.
5. Levels heard: Syya Supreme dividend up to Rs 5-6, price 70-74 range, expected to run to 80 on dividend news; Best Way Cement 28-30 range (transcript may be wrong — Bestway price looks wrong); BWHL dividend Rs 8-10; OGDC 4.5/6/8; PPL max ~2.5; UBL Rs 8 per quarter (shows 16 / 160% because of split); Meezan Bank ~7 (transcript cut); MCB Rs 9 and price spikes on announcement.
6. Sugar stocks: volume disappears until dividend; can be held as side items; illiquid (example 2,000 qty/day but still sells).
B. Rules
- R1: Buy low-volume dividend payers 4-6 weeks before expected board meeting/dividend announcement; sell into the pre-announcement run-up (last week before) / Type: swing / Market: PSX (test on NSE) / Timeframe: daily / Entry: number not given (weeks before board meeting) / Stop: number not given / Exit: during run-up just before or at announcement / Conditions: history of regular dividends, low volume / Data needed: corporate action dates (board meeting, record date), daily OHLCV / Testable: partly / Claim: SEPL ran to 220+ before dividend / Clarity: low
- R2: After a "small" dividend quarter, buy the post-dividend dip (lower lows) and hold into the next "big" dividend quarter / Type: swing-positional / Market: PSX / Timeframe: daily / Entry: after small dividend, on lower low / Stop: number not given / Exit: next quarter's big dividend run-up / Conditions: company with alternating small-big dividend pattern / Data needed: dividend history per quarter, daily prices / Testable: partly / Claim: none numeric / Clarity: low
C. Forecasts: Syya Supreme 70-74 -> 80 on dividend news (no date); BWHL dividend Rs 8-10 expected (no date).
D. Comment: Pre-dividend run-up is a known event-drift idea; worth a robot test on NSE (board-meeting date to record date). Weakness: names/prices are garbled, PSX only, survivorship of anecdotes.

### Video 2: How to Trade Index Options Using 1 Signal Per Day Ft. 5 star Indicator | Trading Charts | 0KNVAmPV3No
Useful: PARTLY
A. Key points
1. Nifty spot chart, 3-minute timeframe.
2. Indicator components: EMA 21, VWMA 20 (volume-weighted MA), VWAP, Supertrend (Supertrend settings number not given).
3. Signal window: no signal before 9:31 (9:15-9:30 skipped), signals can come until 3:00 PM; all positions closed by 3:25 PM.
4. One signal per day per index.
5. Strong sell: price below all four lines (all four above price) and sustains after 9:31; stop = Supertrend zone; target ≈ same distance as stop (1:1). Example stop ≈120 points, target ≈120 points. Opposite for strong buy.
6. Options: trade ATM or ITM, not OTM; use pullback in option to enter (details "next video").
7. Claim: case where neither target nor SL is hit by 3:25 is "less than 1-2%".
8. Speaker mentions risk-reward 1:1 or 1:2.
B. Rules
- R1: Nifty 3-min four-line filter: after 9:31, long when price closes above EMA21, VWMA20, VWAP and Supertrend; short when below all four; first signal only, one per day / Type: intraday / Market: Nifty (also BankNifty, Midcap) / Timeframe: 3-min / Entry: first 3-min close beyond all 4 lines between 9:31 and 15:00 / Stop: Supertrend line (≈120 pts example) / Exit: target = stop distance (1:1) or 15:25 time exit / Conditions: price sustains beyond lines; ATM/ITM option for execution / Data needed: Nifty 3-min OHLCV (spot + futures volume for VWAP/VWMA) / Testable: yes (test Supertrend 7-14 period, 2-3 multiplier grid) / Claim: <1-2% days neither target nor SL hit / Clarity: medium
C. Forecasts: none.
D. Comment: Clear time window (9:31-15:00, exit 15:25) and 1:1 rule — easy to backtest. Weakness: Supertrend settings not given; VWAP/VWMA need volume (spot index has none — use futures volume).

### Video 3: Meb Faber: America Was a Startup and Your Index Fund Is a Trend Follower | The World According To Boyar | 0xE9bN_-998
Useful: PARTLY
A. Key points
1. Trend rule: is the market above or below its 200-day moving average — invested above, out below.
2. Claim: such trend following has less than 50% winning trades but gives roughly the same return as buy-and-hold with lower volatility and drawdown (avoids 50-80% falls).
3. Managed futures = trend following applied to 50-150 markets; best diversifier for buy-and-hold ("crisis alpha": 2008, Covid, dot-com).
4. Bessembinder study claim: random stocks — about two-thirds underperform the index, about half never make money over their life, about one-third go to zero. Philip Morris (Altria) ~265 million % return.
5. Behaviour: investors tolerate 10% drawdown; 20% is the turning point; 30% is "10x worse" than 20%, 40% 10x worse than 30%.
6. Market-cap index is itself a trend follower (winners grow weight).
7. Global default ~two-thirds US / one-third rest; example 60% US, 30% developed ex-US, 10% emerging.
8. US market dividend yield ~1.04%; buybacks replaced dividends for 30 years.
9. Berkshire would still beat S&P since inception even after a 99% fall (claim); 1987 one-day fall 20%.
B. Rules
- R1: Hold the index when daily close > 200-DMA, move to cash/liquid fund when close < 200-DMA / Type: positional / Market: Nifty, Sensex, Midcap, Smallcap indices / Timeframe: daily (check monthly-close variant too) / Entry: close above 200-DMA / Stop: close below 200-DMA / Exit: close below 200-DMA / Conditions: none / Data needed: index daily close, liquid-fund/T-bill return / Testable: yes / Claim: <50% winners, similar CAGR to buy-hold, lower drawdown / Clarity: high
- R2: Stock-picking base-rate check: measure share of NSE stocks that underperform Nifty over their listed life and that lose money / Type: investing (research) / Market: NSE all stocks / Timeframe: lifetime / Entry: n/a / Stop: n/a / Exit: n/a / Conditions: include delisted stocks / Data needed: survivorship-free NSE price history / Testable: partly / Claim: ~2/3 underperform, ~1/2 lose, ~1/3 go to zero (US) / Clarity: medium
C. Forecasts: none.
D. Comment: 200-DMA regime is known; still useful as baseline/regime filter for our other rules. Bessembinder base-rates on India would be a new check.

### Video 4: LIVE: First Trade Strategy | Nifty & Bank Nifty | Anuj Singhal | Brent Crude | 14th December 2026 | CNBC Awaaz | 2aypaYcqEm0
Useful: YES
A. Key points
1. Texture: buy on dips while indices stay above rising 10-DMA and 20-DMA.
2. First test of 20-DMA in a rising market is almost always defended; later (2nd, 3rd) tests need caution.
3. Nifty trading zone 25,600-26,050: buy near support, book profit/sell at 26,000-26,050.
4. Nifty above 26,050 decisively, sustained 2-3 hours plus daily close -> sharp rally to 27,000-28,000.
5. Brent falling toward $70-80 = tailwind for India.
6. FII net cash buying should be adjusted for large block deals (GQG selling JSW Energy / Adani) to see true flow.
7. Bank Nifty near ATH: buy 64,000-64,400, SL 63,800, target 67,000+ (Gemini also wrote 70,000).
8. Stock calls: Ashok Leyland, Bharat Forge, Bank of Maharashtra, Pidilite, HPCL (volume 2x 5-day avg), Gokaldas Exports, HCL Tech (after 2-day correction in uptrend).
9. News: Sun Pharma completed Organon deal (150 countries); Divi's Kakinada peptide capacity doubling, $1.5-2B revenue over 5 years; draft ABS mandate for two-wheelers >50cc from 1 Apr 2028, ~Rs 3,000/bike cost (negative Hero, TVS; positive ABS makers); India-Canada deal removes tariffs on >97% of Indian goods (textile, gems, footwear); cybersecurity spend 13% CAGR 2020-25 to $218B (Wipro, HCL Tech).
B. Rules
- R1: First pullback to a rising 20-DMA is bought; 2nd/3rd touches are not (or smaller size) / Type: swing / Market: Nifty, BankNifty, all stocks / Timeframe: daily / Entry: first touch of 20-DMA after a fresh up-cross while 20-DMA slope > 0 / Stop: number not given (test close below 20-DMA by x%) / Exit: number not given (test 5/10/20 days or new high) / Conditions: 10-DMA and 20-DMA rising / Data needed: daily OHLC / Testable: yes / Claim: first test "almost always" holds / Clarity: medium
- R2: Nifty range 25,600-26,050: buy 25,600-25,650 (or dip 25,800-25,850), SL 25,450 (25,750 for shallow dip), target 26,000-26,050 / Type: swing-intraday / Market: Nifty / Timeframe: daily-intraday / Entry: 25,600-25,650 / Stop: 25,450 / Exit: 26,000-26,050 / Conditions: range intact / Data needed: Nifty 15-min/daily / Testable: yes (as a level forecast) / Claim: none / Clarity: high
- R3: Nifty sell at 26,000-26,050 on rejection, SL 26,100, target 25,800 / Type: swing / Market: Nifty / Timeframe: intraday-daily / Entry: rejection at 26,000-26,050 / Stop: 26,100 / Exit: 25,800 / Conditions: rejection candle / Data needed: Nifty intraday / Testable: yes / Claim: none / Clarity: medium (SL 26,100 may be Gemini-added)
- R4: Breakout confirmation: Nifty above 26,050 sustained 2-3 hours and daily close above -> long for 27,000-28,000 / Type: positional / Market: Nifty / Timeframe: hourly+daily / Entry: daily close >26,050 after 2-3 hours above / Stop: number not given / Exit: 27,000-28,000 / Conditions: time-sustain filter / Data needed: Nifty hourly / Testable: yes (generic: N-hour sustain + close filter on breakouts) / Claim: sharp rally / Clarity: medium
- R5: Bank Nifty buy 64,000-64,400, SL 63,800, target 67,000+ / Type: swing / Market: BankNifty / Timeframe: daily / Entry: 64,000-64,400 / Stop: 63,800 / Exit: 67,000 (70,000 extended) / Conditions: near ATH / Data needed: BankNifty daily / Testable: yes / Claim: none / Clarity: high
- R6: HPCL breakout on volume 2x the 5-day average, SL 388, targets 404 / 410 / Type: swing / Market: HPCL (generalise: any stock) / Timeframe: daily / Entry: CMP on 2x 5-day avg volume day / Stop: 388 / Exit: 404, 410 / Conditions: volume >= 2x 5-day avg / Data needed: daily OHLCV / Testable: yes (generic volume-expansion breakout) / Claim: none / Clarity: high
- R7: Buy a stock in uptrend after 2 consecutive down days, SL = that day's low, target near prior high (HCL Tech: SL 1526, target 1606-1607) / Type: swing / Market: stocks / Timeframe: daily / Entry: close after 2 down days in uptrend / Stop: day low (1526) / Exit: 1606-1607 / Conditions: uptrend (define: above 50-DMA) / Data needed: daily OHLC / Testable: yes / Claim: none / Clarity: medium
- R8: Bharat Forge buy above 1910 sustained, SL 1898, targets 1930/1950/1960-1980 / Type: intraday-swing / Market: Bharat Forge / Timeframe: intraday / Entry: >1910 / Stop: 1898 / Exit: 1930, 1950, 1980 / Conditions: sustain above / Data needed: intraday / Testable: yes / Claim: none / Clarity: high
- R9: Bank of Maharashtra buy ~107 after holding 10-DMA in higher-high/higher-low structure, SL 105, target 112 / Type: swing / Market: stock / Timeframe: daily / Entry: ~107 / Stop: 105 / Exit: 112 / Conditions: HH-HL, 10-DMA support / Data needed: daily / Testable: yes / Claim: none / Clarity: high
- R10: Pidilite falling-channel breakout ~1645, SL 1620, target 1680-1700 / Type: swing / Market: stock / Timeframe: daily / Entry: 1645 / Stop: 1620 / Exit: 1680-1700 / Conditions: channel breakout / Data needed: daily / Testable: yes / Claim: none / Clarity: high
- R11: Ashok Leyland buy ~153 or dip to 148, SL 148, target 163-165 / Type: swing / Market: stock / Timeframe: daily / Entry: 153 or 148 / Stop: 148 / Exit: 163-165 / Conditions: trend reversal / Data needed: daily / Testable: yes / Claim: none / Clarity: low (entry on dip = stop 148 is illogical; transcript/Gemini may be wrong)
- R12: Gokaldas Exports long ~888 as trade-deal (apparel) proxy, SL 805, target 1085 / Type: positional / Market: stock / Timeframe: daily / Entry: ~888 / Stop: 805 / Exit: 1085 / Conditions: India-Canada/US trade deal news / Data needed: daily / Testable: yes / Claim: none / Clarity: high
- R13: Short Hero MotoCorp/TVS on ABS-mandate news (Apr 2028, ~Rs 3,000/bike) on morning weakness / Type: intraday-swing / Market: stocks/futures / Timeframe: daily / Entry: support break after news / Stop: above swing high (number not given) / Exit: lower support (number not given) / Conditions: regulatory cost news / Data needed: news dates + prices / Testable: partly / Claim: none / Clarity: low
- R14: Adjust FII net cash flow for large block deals before using it as signal / Type: macro / Market: Nifty / Timeframe: daily / Entry: n/a / Stop: n/a / Exit: n/a / Conditions: block-deal days / Data needed: FII/DII daily flow + NSE block/bulk deal data / Testable: partly / Claim: none / Clarity: medium
C. Forecasts to track: (14 Dec 2026) Nifty range 25,600-26,050; above 26,050 sustained -> 27,000-28,000. BankNifty 67,000+. HPCL 404/410; Bharat Forge 1930-1980; Bank of Maharashtra 112; Pidilite 1680-1700; Gokaldas 1085; HCL Tech 1606-1607; Ashok Leyland 163-165. ABS mandate effective 1 Apr 2028.
D. Comment: New testable idea: "first touch of rising 20-DMA holds, later touches weaker" and "2-3 hour sustain + daily close" breakout filter. PSU-bank short on court verdict (Gemini note) has no numbers. Ashok Leyland stop=entry looks garbled.

### Video 5: IT in Bear Phase, But Smallcap Remain Bullish, Know Why? | Ft. Abhay Agarwal | Moneynaama Ep: 06 | Sumit Mehrotra | 5H4RplBrUoE
Useful: YES
A. Key points
1. Do not pay more than PEG 2x.
2. "Dream company": capex cycle finished, no balance-sheet leverage, capacity doubled/tripled, EBITDA margin 15-20%, working capital < 60 days, no promoter dilution.
3. Turnaround on valuation alone (e.g. fair 20x, buy at 10x) is not enough — need growth.
4. IT services (time & material, labour arbitrage) under AI pressure; avoid those with 2-3% constant-currency growth + margin pressure until they move to products/AI layer.
5. Themes: consumer discretionary, premiumisation, urban consumption, high-end electronics, autos with ADAS.
6. Micro/small early-stage: start with 1-2% allocation, scale quarter by quarter on data.
7. Raise cash when small/mid valuations stretched (Gemini example: portfolio +40% in 6 months — likely an example, verify).
8. Avoid B2G/heavily regulated (AlcoBev) and penny stocks.
B. Rules
- R1: Exclude stocks with PEG > 2.0 / Type: investing / Market: NSE stocks / Timeframe: annual-quarterly / Entry: PEG < 2 with 15-20% earnings growth / Stop: number not given / Exit: PEG > 2 or growth slows / Conditions: positive EPS growth / Data needed: PE, 3-yr EPS growth / Testable: yes / Claim: none / Clarity: high
- R2: "Dream company" screen: capex done + D/E ≈ 0 + capacity 2-3x + EBITDA margin 15-20% + working-capital days < 60 + no equity dilution / Type: investing / Market: small-mid caps / Timeframe: annual / Entry: when new capacity utilisation rises / Stop: number not given / Exit: number not given / Conditions: all filters / Data needed: fundamentals (capex, gross block, D/E, EBITDA margin, WC days, share count) / Testable: yes / Claim: none / Clarity: medium
- R3: Avoid IT services with constant-currency growth guidance 2-3% and falling margins / Type: investing / Market: Nifty IT stocks / Timeframe: quarterly / Entry: n/a / Stop: n/a / Exit: when guidance 2-3% CC / Conditions: no AI product pivot / Data needed: guidance, margins / Testable: partly / Claim: none / Clarity: medium
- R4: Raise cash / cut small-mid caps after a very sharp portfolio gain (example +40% in 6 months) with stretched valuations / Type: investing / Market: small-mid cap index / Timeframe: monthly / Entry: n/a / Stop: n/a / Exit: after +40% 6-month return / Conditions: valuation stretched / Data needed: Smallcap/Midcap index monthly, PE / Testable: partly (test: index 6-month return >40% -> forward returns) / Claim: none / Clarity: low
- R5: Microcap/SME position size 1-2% initial, add on quarterly delivery / Type: investing / Market: SME/microcap / Timeframe: quarterly / Entry: 1-2% after customer validation / Stop: number not given / Exit: data deteriorates / Conditions: none / Data needed: quarterly results / Testable: no / Claim: none / Clarity: medium
- R6: Avoid pure-valuation turnarounds, B2G/heavily regulated sectors, penny stocks / Type: investing / Market: NSE / Timeframe: n/a / Entry: n/a / Stop: n/a / Exit: n/a / Conditions: no growth, regulation / Data needed: sector tags, price < Rs 10 / Testable: partly / Claim: none / Clarity: low
C. Forecasts: IT services stay in bear phase; small caps remain bullish (no date).
D. Comment: Working capital < 60 days and EBITDA 15-20% are specific numeric screen items — good for fundamental screen. "+40% in 6 months" is probably an example, not a rule.

### Video 6: THE SILVER SUPPLY JUST COLLAPSED | HERE IS WHAT HAPPENS NEXT | Grade Standard | 70gJNgxbhVM
Useful: PARTLY
A. Key points
1. 6 years of structural silver deficit; cumulative shortfall 746-762 million oz ≈ one year of mine output.
2. >70% of silver is by-product of copper/lead/zinc; supply inelastic; new primary mine takes ~10 years.
3. Industrial demand (solar, EV, AI data centres, grid) ≈ 75% of mine output (~640 million oz).
4. Paper vs physical: many paper claims per physical ounce in London/COMEX; in squeeze, lease rates rise and physical premium decouples.
5. Gold/silver ratio (GSR): in 2nd half of precious-metal bull, money rotates to silver; GSR from 100+ compresses to ~55.
6. Accumulate in quiet, boring consolidation when retail demand is at multi-year lows; not in parabolic spikes.
B. Rules
- R1: Buy silver (vs gold) when GSR > 80 (or > 100) and turns down; exit at GSR 50-55 / Type: positional / Market: MCX silver/gold, silver ETF / Timeframe: daily-weekly / Entry: GSR > 80 and reversal / Stop: GSR new high (number not given) / Exit: GSR 50-55 / Conditions: gold already rallied / Data needed: gold & silver daily prices (MCX or spot) / Testable: yes / Claim: violent silver outperformance / Clarity: medium
- R2: Accumulate silver only in narrow-range consolidation with low retail interest; partial profit in euphoria / Type: investing / Market: silver / Timeframe: weekly / Entry: low-volatility range after correction / Stop: number not given / Exit: euphoria/high premiums / Conditions: sentiment low / Data needed: silver prices, ETF volumes/flows / Testable: partly / Claim: none / Clarity: low
- R3: Prefer allocated physical over paper when LBMA vault stocks fall and lease rates spike / Type: other / Market: silver / Timeframe: n/a / Entry: lease-rate spike / Stop: n/a / Exit: normalisation / Conditions: none / Data needed: LBMA vault data, lease rates / Testable: no / Claim: none / Clarity: low
C. Forecasts: GSR to compress toward 55 in this cycle (no date).
D. Comment: Directly contradicts Video 7/30 (silver -64% in 2026, surplus forecast 2027) — treat supply story as narrative. GSR mean-reversion is testable on MCX history.

### Video 7: Silver Price Prediction 2027: 10 Forecasts You Need to Know | Priced In | 9D_CDNEj6V8
Useful: YES
A. Key points
1. Silver peak $121.65 on 29 Jan 2026, ~ $43 by mid-Dec 2026 (~64% fall).
2. GSR from mid-40s (Jan) to 86, touching 89.7 late Nov; ~90 is historic bear-market resistance.
3. Support $39-40; break below $39 opens $31-33.80; resistance $47.
4. Institutions: 9 of 10 see 2027 end above $43.40; Capital Economics $33.80 (bear); ANZ $65.75 (bull); average $53.78; median $54.00.
5. Recovery triggers: US 10Y yield below 4.9%, DXY below 106, Fed-cut pricing, gold stabilising.
6. Headwind: solar makers substitute copper for silver, solar silver demand down ~20%, total market to small surplus in 2027 after 6 deficit years; industrial demand down ~3%.
B. Rules
- R1: GSR turn from ~90: long silver / short gold-silver spread when GSR turns down from 89.7-90 and keeps falling; exit if GSR returns toward 90 / Type: positional / Market: silver vs gold (MCX, ETFs) / Timeframe: daily-weekly / Entry: GSR down-turn from ~90 / Stop: GSR > 90 new high / Exit: GSR back up toward 90 / Conditions: after big silver fall / Data needed: gold & silver daily / Testable: yes / Claim: falling GSR = silver outperforming / Clarity: medium
- R2: Silver levels: short on daily close below $39 (target $31-33.80); long on daily close above $47 (target $52-54) / Type: swing / Market: spot silver / MCX equivalent / Timeframe: daily / Entry: close < $39 or > $47 / Stop: number not given by speaker (Gemini wrote $40.50 / $45 — unverified) / Exit: $33.80 / $52-54 / Conditions: daily close / Data needed: silver daily / Testable: yes / Claim: none / Clarity: medium
- R3: Macro trigger for silver long: US10Y < 4.9% and DXY < 106 and gold stable / Type: macro / Market: silver / Timeframe: daily / Entry: all three true / Stop: daily close < $39 (Gemini) / Exit: DXY > 106 or yields up sharply / Conditions: Fed-cut pricing / Data needed: US10Y, DXY, gold, silver daily / Testable: yes / Claim: none / Clarity: medium
- R4: Avoid multi-year silver longs when solar substitution cuts demand ~20% and market turns surplus / Type: investing / Market: silver / Timeframe: annual / Entry: n/a / Stop: n/a / Exit: n/a / Conditions: annual supply-demand balance / Data needed: Silver Institute balance data / Testable: partly / Claim: industrial demand -3% / Clarity: medium
C. Forecasts to track: silver end-2027 consensus avg $53.78, median $54.00, range $33.80 (Capital Economics) to $65.75 (ANZ); 9/10 above $43.40. Levels $39-40 support, $47 resistance (as of mid-Dec 2026).
D. Comment: Useful dated consensus to track at end-2027. Gemini's stop levels look invented — not from speaker.

### Video 8: Central Banks Are Buying Gold & Silver — Should You Follow? Insights from Ronnie Stoeferle | Sprott Money | 9pgpcg_tK9g
Useful: PARTLY
A. Key points
1. Gold no longer follows real-rate / Western ETF flows; EM central-bank buying + EM private demand are now marginal drivers.
2. Sequence in bull market: gold first, then silver (higher beta), then broad commodities.
3. Miners do not outperform metal until mega-caps (Newmont, Barrick) confirm technical reversal (generalists buy only liquid large caps).
4. When miners' AISC inflation is contained at 4-6% and gold stays high, margins/FCF hit records.
5. 60/40 fails in debt/inflation regimes (2022: 10-yr Treasuries -15%); gold replaces bonds as hedge.
6. Western commodity sentiment worst since 2017 (multi-year low).
B. Rules
- R1: Rotation gold -> silver -> commodities: when gold consolidates near ATH, add silver and commodity exposure / Type: positional / Market: gold, silver, commodity index / Timeframe: weekly / Entry: gold near ATH consolidating + commodity sentiment at multi-year low / Stop: multi-year low break (number not given) / Exit: silver above nominal ATH + mania / Conditions: bull market / Data needed: gold, silver, CRB/BCOM weekly / Testable: partly (lead-lag test gold vs silver vs commodities) / Claim: silver and commodities lag gold / Clarity: medium
- R2: Buy gold miners only after Newmont and Barrick show weekly reversal / Type: positional / Market: GDX / Indian proxy none / Timeframe: weekly / Entry: mega-cap weekly base breakout / Stop: mega-cap swing low weekly close / Exit: momentum break / Conditions: none / Data needed: NEM, GOLD, GDX weekly / Testable: yes / Claim: none / Clarity: medium
- R3: Replace bond sleeve with gold in high-deficit, rising-yield regimes / Type: investing / Market: portfolio / Timeframe: annual / Entry: debt growth > $1 trillion per quarter + bonds failing hedge / Stop: gold below 200-DMA (Gemini-added) / Exit: positive real yields + bond uptrend / Conditions: inflation regime / Data needed: gold, bond index, CPI, yields / Testable: partly / Claim: 2022 treasuries -15% / Clarity: low
C. Forecasts: none dated.
D. Comment: Lead-lag gold->silver->commodities is testable on MCX. Rest is narrative; contradicts 2026 crash.

### Video 9: Angel one intraday me stop loss kaise lagaye | Our Own Technology | BWvA2m3WVPE
Useful: NO — app tutorial for placing SL / SL-limit order in Angel One (trigger slightly above limit, e.g. Rs 1-2 gap; intraday positions auto square-off before market close); no trading rule.

### Video 10: 1 Minute Scalping Strategy for Beginners | Live Trading Explained in Hindi | SMC Trading Academy | CtHsaQAB0go
Useful: YES
A. Key points
1. US stocks/indices at New York open; traded about 90 minutes daily, closed before 8:30 PM (speaker's local time). NY open heard as 5:30, volume higher after 7:00, session close 6:30 AM (transcript may be wrong / speaker's time zone).
2. Step 1: mark high and low of the first 5-minute candle (opening range). Variants: 1-min, 5-min, 15-min OR; slow market -> 15-min, fast market -> 5 or 1-min; speaker currently uses 5-min.
3. Step 2: wait for price to break above the 5-min high (or below the 5-min low). No bias.
4. Step 3 ("one candle rule"): inside the range, for an upside break mark the highest down-close (red) candle; for downside, the lowest up-close (green) candle. Box its high/low — liquidity zone.
5. Entry on 1-min chart: after breakout, price retests 5-min high / the one-candle box and a 1-min candle closes back above (wick into box, close above) -> enter.
6. Stop: below the one-candle box (break of the candle rule). Target: 2R (risk $100 -> target $200). Example reached only 1.85R at high of day.
7. Examples: retest of 315.46 (previous-day pivot + 5-min high), target 37.50 move (transcript may be wrong); short example 5-min low/LOD break, retest 33.50 area, 302.50 puts, target 31 / move to 300.50 (numbers may be garbled).
B. Rules
- R1: 5-min opening-range break + retest of the "one candle" zone, 1-min entry, stop below zone, target 2R / Type: intraday / Market: US stocks (test on Nifty, BankNifty, F&O stocks from 9:15) / Timeframe: 5-min OR, 1-min entry / Entry: after break of first 5-min high (low), first 1-min close back above (below) after retest of OR level / highest red (lowest green) candle inside range / Stop: beyond the one-candle box / Exit: 2R or session time stop (~90 min after open) / Conditions: confluence with previous-day level preferred; choose 15-min OR in slow markets / Data needed: 1-min OHLC / Testable: yes / Claim: consistent results over one month (no %) / Clarity: medium
- R2: Opening-range length by market speed: slow -> 15-min, fast -> 5/1-min / Type: intraday / Market: any / Timeframe: 1/5/15-min / Entry: as R1 / Stop: as R1 / Exit: as R1 / Conditions: define speed by first-15-min range vs ATR / Data needed: 1-min data / Testable: yes / Claim: none / Clarity: low
C. Forecasts: none.
D. Comment: Precise ORB-retest rule with "highest down-close candle" stop — new detail vs plain ORB. Time zones in transcript are inconsistent.

### Video 11: Shark In The Tank! Ritesh Agarwal Faces The IPO Grilling | moneycontrol | D7zsuj_aKRo
Useful: PARTLY (fundamental data only)
A. Key points
1. Oyo/Prism house-of-brands model.
2. Group unit economics: gross margin ~18% of booking value; personnel+G&A ~4.5-5%; marketing ~4.5-5%; EBITDA ~8%.
3. India company-operated hotel: ~30 keys, ~Rs 10 lakh monthly bookings (~Rs 1.2 crore/yr); owner 30-35%, operations 30-35%, direct costs 7-8%, gross margin 18-20%.
4. Self-operated properties: 33% higher repeat customers.
5. F&B only 7% of revenue; weddings brand >20,000 weddings/yr.
6. IPO fresh issue ~Rs 2,500 crore mainly for debt; gross debt ~Rs 8,400 crore, net ~Rs 7,500 crore; target debt/EBITDA ≤ 1.5x; refinancing may save ~Rs 300 crore.
B. Rules
- R1: Prefer IPOs where proceeds cut high-cost debt and debt/EBITDA path to ≤1.5x is stated / Type: investing / Market: IPOs / Timeframe: 1-3 yrs / Entry: IPO / Stop: number not given / Exit: number not given / Conditions: positive cash flow, ~18% gross margin / Data needed: IPO RHP objects, post-listing returns / Testable: partly (test IPOs with >50% proceeds to debt repayment vs others) / Claim: none / Clarity: low
C. Forecasts to track: Prism debt/EBITDA ≤ 1.5x "over time"; ~Rs 300 crore finance-cost saving.
D. Comment: Company pitch; only the "IPO proceeds for debt repayment" category is testable. Management's own numbers, not independent.

### Video 12: Ep. 156: Patrick Boyle Interview with Michael Covel | Trend Following | DPhdDVMdiJg
Useful: PARTLY
A. Key points
1. Boyle's research: best signals had holding periods from half a day to 3-4 days.
2. Accounting check used with Niederhoffer: reported earnings vs cash taxes paid to detect fake accounting.
B. Rules
- R1: Red-flag stocks where reported profit grows but cash taxes paid do not / Type: investing / Market: NSE stocks / Timeframe: annual / Entry: n/a (exclusion) / Stop: n/a / Exit: exclude / Conditions: PBT vs cash tax paid divergence / Data needed: cash-flow statement (taxes paid), P&L / Testable: partly / Claim: none / Clarity: low
- R2: When testing short-term signals, check holding periods 0.5 to 4 days first / Type: other (research) / Market: any / Timeframe: intraday-4 days / Entry: n/a / Stop: n/a / Exit: n/a / Conditions: none / Data needed: daily/intraday / Testable: partly / Claim: best signals in 0.5-4 day horizon / Clarity: low
C. Forecasts: none.
D. Comment: Cash-tax vs earnings check is a cheap new quality filter. Rest is biography.

### Video 13: 60% of Indian Stocks Are Expensive. Here's What to Buy Instead! | Kushal Lodha #357 | DngyZvqrd_g
Useful: YES
A. Key points
1. Promoter buying is contrarian; peaks in Oct 2008 and Mar 2020.
2. Study claim: buying stocks where promoters raise stake and holding 3 years gives 10-35% return ~70% of the time, beating index.
3. Promoter selling is concentrated in high-PE (>40-50x) momentum sectors (railways, defence, capital goods, real estate); don't short on promoter selling alone, but avoid such stocks.
4. Demergers: MFs sell spun-off small units within 6-12 months (benchmark/size <1-2% AUM); early underperformance, then strong 3-5 year outperformance.
5. High PE risk: >40-50x PE with >20% growth crashes if growth falls to single digit. Break-even took: Infosys/Wipro from 2000 at 150 PE — 14 years; L&T/DLF 2007 — 12 years; Reliance 1992 — 9 years (to 2001); Arvind Mills 1994 — 20 years.
6. Gold finance TAM = household gold ~25,000+ tonnes, not annual jewellery demand 600-700 tonnes; organised players gain share from pawn shops.
7. Time arbitrage: low PE 15-20x turnaround portfolio may fall 10-30% short term (Unifi fund -30% in 2018-19) but give 5-10x in 3-5 years after turnaround (claim).
8. SEBI 2018 recategorisation forced MFs to hold 80% large caps in large-cap funds — artificial divergence.
B. Rules
- R1: Buy when promoters increase stake (open-market/preferential), hold 36 months / Type: investing / Market: NSE stocks / Timeframe: 3 years / Entry: after promoter stake-increase disclosure (SAST/insider trading) / Stop: number not given / Exit: after 36 months / Conditions: open-market buys preferred / Data needed: SAST/PIT insider data, shareholding pattern quarterly, prices / Testable: yes / Claim: 10-35% return ~70% of time / Clarity: high
- R2: Buy spun-off (demerged) entity 6-12 months after listing, hold 3-5 years / Type: investing / Market: NSE demergers / Timeframe: 3-5 yrs / Entry: 6-12 months after listing / Stop: number not given / Exit: 3-5 years / Conditions: small unit vs parent, MF selling / Data needed: demerger list + listing dates + prices / Testable: yes / Claim: strong outperformance in 3-5 yrs / Clarity: medium
- R3: Avoid/exit stocks with PE > 40-50x when quarterly earnings growth first decelerates / Type: investing / Market: NSE / Timeframe: quarterly / Entry: avoid when PE > 40-50 / Stop: n/a / Exit: first deceleration of EPS growth / Conditions: momentum sectors / Data needed: quarterly EPS, PE history / Testable: yes / Claim: 9-20 years to break even / Clarity: medium
- R4: Promoter selling in high-PE momentum stocks = avoid (not short) / Type: investing / Market: NSE / Timeframe: quarterly / Entry: n/a / Stop: n/a / Exit: avoid / Conditions: PE > 40-50 + promoter stake falling / Data needed: shareholding, PE / Testable: yes / Claim: none / Clarity: medium
- R5: Time arbitrage: buy PE 15-20x companies with temporary 6-7% growth and expected turnaround; hold 3-5 yrs; exit when growth >20% and PE re-rates / Type: investing / Market: NSE / Timeframe: 3-5 yrs / Entry: PE 15-20, growth 6-7% / Stop: number not given (accept 10-30% drawdown) / Exit: growth > 20% CAGR + re-rating / Conditions: turnaround / Data needed: fundamentals history / Testable: partly / Claim: 5-10x in 3-5 yrs / Clarity: medium
- R6: Gold-finance thesis on household gold stock (25,000 t) not jewellery demand / Type: investing / Market: Muthoot, Manappuram etc. / Timeframe: years / Entry: reasonable valuation / Stop: n/a / Exit: share shift done / Conditions: none / Data needed: n/a / Testable: no / Claim: none / Clarity: low
C. Forecasts: none dated.
D. Comment: Promoter-buying 3-year rule has a concrete claim (70% hit, 10-35%) — strong robot test. Demerger 6-12 month delay rule is new and specific.

### Video 14: Monday Market Prediction 21 Dec | Nifty, Bank Nifty | EU FTA & US-India Deal Impact | Silver & Gold | StockBox | Fcl6GMmxO2g
Useful: YES (dated levels)
A. Key points
1. Nifty resistance 26,152 (from 30 Nov); support 25,457 (RBI repo-day low). High-volume break above 26,152 -> 26,500 then 27,000; high-volume break below 25,457 -> 25,000. Intraday resistance 25,800 -> 26,000.
2. Bank Nifty support 62,000, resistance 65,200; below 62,000 -> 60,000; above 65,200 -> 67,000.
3. US-India deal: positive meat processing, textile, pharma; EU FTA: imported wines, luxury cars, consumer imports.
4. Lupin buy 2,270-2,280, T1 2,490, T2 2,800, no stop loss ("short term").
5. Medanta (Global Health) buy on daily/hourly close above 1,620, T1 1,699, T2 1,799, SL 1,539.
6. MCX crude sell near 7,379, T1 7,251, T2 7,201, SL number not given.
7. MCX gold sell below 1,24,999, T1 1,22,000, T2 1,17,000, SL 1,27,000 (transcript numbers).
B. Rules
- R1: Nifty high-volume close above 26,152 -> long, T1 26,500, T2 27,000 / Type: positional / Market: Nifty / Timeframe: daily / Entry: close > 26,152 with high volume / Stop: number not given / Exit: 26,500, 27,000 / Conditions: high volume, sustain / Data needed: Nifty daily + futures volume / Testable: yes / Claim: none / Clarity: high
- R2: Nifty high-volume close below 25,457 -> short, target 25,000 / Type: positional / Market: Nifty / Timeframe: daily / Entry: close < 25,457 / Stop: number not given / Exit: 25,000 / Conditions: high volume / Data needed: Nifty daily / Testable: yes / Claim: none / Clarity: high
- R3: BankNifty long above 65,200 (T 67,000); short below 62,000 (T 60,000) / Type: positional / Market: BankNifty / Timeframe: daily / Entry: 65,200 break / 62,000 break / Stop: number not given / Exit: 67,000 / 60,000 / Conditions: high volume / Data needed: BankNifty daily / Testable: yes / Claim: none / Clarity: high
- R4: Medanta close above 1,620 -> buy, SL 1,539, T 1,699 / 1,799 / Type: swing / Market: stock / Timeframe: hourly/daily / Entry: close > 1,620 / Stop: 1,539 / Exit: 1,699, 1,799 / Conditions: candle close / Data needed: daily/hourly / Testable: yes / Claim: none / Clarity: high
- R5: Lupin buy 2,270-2,280, T 2,490 / 2,800, no SL / Type: swing / Market: stock / Timeframe: daily / Entry: 2,270-2,280 / Stop: number not given (none) / Exit: 2,490, 2,800 / Conditions: none / Data needed: daily / Testable: partly / Claim: none / Clarity: medium
- R6: MCX crude sell near 7,379, T 7,251 / 7,201 / Type: intraday-swing / Market: MCX crude / Timeframe: daily / Entry: ~7,379 / Stop: number not given / Exit: 7,251, 7,201 / Conditions: none / Data needed: MCX crude / Testable: partly / Claim: none / Clarity: medium
- R7: MCX gold sell below 1,24,999, SL 1,27,000, T 1,22,000 / 1,17,000 / Type: swing / Market: MCX gold / Timeframe: daily / Entry: < 1,24,999 / Stop: 1,27,000 / Exit: 1,22,000, 1,17,000 / Conditions: none / Data needed: MCX gold daily / Testable: yes / Claim: none / Clarity: medium (transcript numbers)
- R8: Trade-deal beneficiaries (meat processing, textile, pharma) long on deal progress / Type: investing / Market: sector stocks / Timeframe: months / Entry: deal news / Stop: number not given / Exit: number not given / Conditions: none / Data needed: news dates, sector index / Testable: no / Claim: none / Clarity: low
C. Forecasts to track (week of 21 Dec 2026): Nifty 26,152 / 25,457 levels, targets 26,500-27,000 or 25,000; BankNifty 65,200/62,000 -> 67,000/60,000; Lupin 2,490/2,800; Medanta 1,699/1,799; MCX crude 7,251/7,201; MCX gold 1,22,000/1,17,000.
D. Comment: Pure level calls; useful only as dated forecasts for scoring the channel. "High volume" not quantified.

### Video 15: GOLD SILVER MARKET ALERT — MG Rao Analysis (Telugu) | 99TV Telugu | G09aX7_ATQA
Useful: PARTLY
A. Key points
1. Central banks hiking: US inflation 3.7% vs 2% target; Fed rate may go from 4.25% to 4.60%+; India CPI 6.09% vs RBI 4% target and 6% upper limit -> pressure to hike repo.
2. Oil stays high (Russia-Ukraine, Bab-el-Mandeb, Hormuz, Iran, El Nino); hike cycle may extend into 2027.
3. Claim: gold/silver will see only minor corrections, not crash, despite hikes.
4. Central bank buying: China ~500 tonnes, Poland 135 tonnes, ~50 central banks incl. India, Czech, Africa.
5. Tech/data-centre firms stock silver on dips.
B. Rules
- R1: During synchronized rate hikes, do not short gold/silver while central banks buy; buy minor dips for long term / Type: investing / Market: gold, silver / Timeframe: weekly / Entry: shallow dips after hike announcements / Stop: number not given / Exit: end of central-bank diversification cycle / Conditions: CB gold buying high / Data needed: WGC CB purchases, gold prices, policy dates / Testable: partly / Claim: only minor dips / Clarity: low
- R2: When India CPI > 6% (above RBI band) with high oil, avoid debt-heavy/rate-sensitive stocks / Type: macro / Market: NSE rate-sensitive sectors / Timeframe: monthly / Entry: CPI print > 6.0% / Stop: n/a / Exit: CPI back below 4% (India) / Conditions: Brent elevated / Data needed: CPI monthly, sector indices (realty, auto, banks), D/E / Testable: yes / Claim: none / Clarity: medium
C. Forecasts: Fed to 4.60%+; hike cycle into 2027; gold/silver only minor correction (no date).
D. Comment: "Only minor correction" is contradicted by Video 30 (gold -31%, silver -64% in 2026). CPI>6% sector-rotation rule is testable on Indian data.

### Video 16: 10 साल में 100 गुना रिटर्न! ये Multibagger Stocks कैसे बने? | paise ki pathshala | HnMWM5hHXr4
Useful: PARTLY
A. Key points
1. 100x in 10 years needs ~60-61% CAGR (speaker). Correct maths: 100^(1/10) = 1.585 -> ~58.5% CAGR.
2. 100x stocks all started as micro/small caps (Nibe, Frontier Springs, Tanfac, Dynacons, Waaree Renewable, PTC Industries).
3. Headroom: Rs 100 crore mcap can become Rs 10,000 crore; Rs 15 lakh crore company cannot become Rs 1,500 lakh crore.
4. Price CAGR comes from profit compounding ~60% with reinvestment.
5. Authum Investment ~120% CAGR via distressed assets bought cheap.
6. Law of large numbers: past 100-baggers unlikely to repeat.
B. Rules
- R1: Multibagger screen: micro-cap (~Rs 100 crore mcap) with profit/sales CAGR ≥ 58-60% and reinvestment / Type: investing / Market: NSE/BSE microcaps / Timeframe: 10 yrs / Entry: mcap small + growth ≥ 60% / Stop: number not given / Exit: growth falls well below 60% / Conditions: large addressable market / Data needed: mcap, 3-5 yr profit CAGR history / Testable: yes (test what share of past 100x stocks had this profile at start) / Claim: 100x needs 60%+ CAGR / Clarity: medium
- R2: Do not buy past 100-baggers expecting a repeat / Type: investing / Market: NSE / Timeframe: 10 yrs / Entry: n/a / Stop: n/a / Exit: book profit as growth slows / Conditions: mcap now large / Data needed: 10-yr return history / Testable: partly (test forward 5-yr returns of prior 10-yr top performers) / Claim: low repeat probability / Clarity: medium
C. Forecasts: none.
D. Comment: Mostly known; 60% figure slightly overstated (58.5%). Testable as "past winners' next-decade returns".

### Video 17: India's Next Big Investment Boom? Top Fund Managers Decode Markets, SIPs & $1 Trillion Opportunity | NDTV Profit | TEc-DwZE1KI
Useful: PARTLY
A. Key points
1. AMCs expected to grow from 58 to 100 by 2030 (financialisation).
2. Elimination investing: reject bad management, governance, accounting, poor EBITDA-to-cash conversion.
3. Small cap = rank beyond top 250; segment grows with listings.
4. Low D/E filter (example ~0.27).
5. Claim: 10-year SIP returns rarely below 10% even in worst case.
6. Claim: 101 instances of 5%+ moves in 25 years.
7. 3-4 MF schemes enough; max 10 line items. Nifty 80k-100k long-term view.
B. Rules
- R1: Exclude stocks with low operating-cash-flow / EBITDA conversion (governance proxy) / Type: investing / Market: NSE / Timeframe: annual / Entry: after filter / Stop: n/a / Exit: governance deteriorates / Conditions: OCF/EBITDA threshold number not given (test 50-80%) / Data needed: cash-flow statements / Testable: yes / Claim: none / Clarity: medium
- R2: Verify claim: 10-year rolling Nifty/large-cap SIP XIRR rarely < 10% / Type: investing (research) / Market: Nifty 50 TRI, MF NAVs / Timeframe: monthly SIP, 10-yr windows / Entry: monthly SIP / Stop: n/a / Exit: 10 yrs / Conditions: worst-case windows / Data needed: Nifty TRI monthly since 1999 / Testable: yes / Claim: rarely below 10% / Clarity: high
- R3: Verify claim: 101 moves of 5%+ in 25 years / Type: other / Market: Nifty / Timeframe: daily? (period not clear) / Entry: n/a / Stop: n/a / Exit: n/a / Conditions: unclear if daily or episode / Data needed: Nifty daily / Testable: partly / Claim: 101 instances / Clarity: low
C. Forecasts: AMCs 58 -> 100 by 2030; Nifty 80k-100k long term (no date).
D. Comment: SIP 10% floor claim and OCF/EBITDA filter are checkable. Rest generic.

### Video 18: 7 Best Algo Trading Strategies (Backtests & Rules Included) | Quantified Strategies | Xmk3vLHwbEU
Useful: YES
A. Key points
1. S1: 200-DMA regime + 5-day RSI < 35 buy, exit RSI > 50; 200-DMA filter cuts max drawdown from 31% to 14% (claim).
2. S2: Golden cross 50/200 buy, death cross sell.
3. S3: Each January rebalance 33% TQQQ / 67% BTAL.
4. S4: Month-end: if 12-month return of GLD > 0 and IEF > 0, hold gold; else cash.
5. S5A: 2-day RSI < 10 buy, exit 2-day RSI > 80. S5B: same entry, exit when close > yesterday's high (QS exit).
6. S6: Choppiness Index < 50 and 2-day RSI < 20 -> buy at close; exit close > yesterday's close or after 5 days.
7. S7 Turnaround Tuesday: Monday close < Friday low -> buy Monday close; exit close > previous high or after 4 days.
B. Rules
- R1: Close > 200-DMA and RSI(5) < 35 -> buy close; exit RSI(5) > 50 / Type: swing / Market: S&P 500 (test Nifty, BankNifty, stocks) / Timeframe: daily / Entry: close > 200-DMA & RSI5 < 35 / Stop: number not given / Exit: RSI5 > 50 / Conditions: regime filter / Data needed: daily close / Testable: yes / Claim: DD 31% -> 14% with filter / Clarity: high
- R2: Golden cross 50/200 long; death cross exit / Type: positional / Market: index / Timeframe: daily / Entry: SMA50 crosses above SMA200 / Stop: death cross / Exit: SMA50 below SMA200 / Conditions: none / Data needed: daily / Testable: yes / Claim: none / Clarity: high
- R3: January rebalance 33% TQQQ / 67% BTAL / Type: investing / Market: US ETFs (India proxy: leveraged not available) / Timeframe: annual / Entry: January / Stop: n/a / Exit: next January rebalance / Conditions: none / Data needed: TQQQ, BTAL / Testable: yes (US data only) / Claim: none / Clarity: high
- R4: Month-end: hold gold if 12-month return of gold > 0 and 10-yr bond > 0, else cash / Type: positional / Market: GLD/IEF (India: Gold BeES + G-sec index) / Timeframe: monthly / Entry: both 12m returns > 0 / Stop: n/a / Exit: either ≤ 0 at month-end / Conditions: none / Data needed: monthly gold & bond index / Testable: yes / Claim: none / Clarity: high
- R5: RSI(2) < 10 buy close; exit RSI(2) > 80 (5A) / Type: swing / Market: index / Timeframe: daily / Entry: RSI2 < 10 / Stop: number not given / Exit: RSI2 > 80 / Conditions: none / Data needed: daily / Testable: yes / Claim: none / Clarity: high
- R6: RSI(2) < 10 buy close; exit when close > previous day high (5B, QS exit) / Type: swing / Market: index / Timeframe: daily / Entry: RSI2 < 10 / Stop: number not given / Exit: close > prior high / Conditions: none / Data needed: daily OHLC / Testable: yes / Claim: none / Clarity: high
- R7: Choppiness(14?) < 50 and RSI(2) < 20 -> buy close; exit close > prior close or 5 days / Type: swing / Market: index / Timeframe: daily / Entry: CHOP < 50 & RSI2 < 20 / Stop: 5-day time stop / Exit: close > prior close / Conditions: CHOP period number not given / Data needed: daily OHLC / Testable: yes / Claim: none / Clarity: high
- R8: Turnaround Tuesday: Monday close < Friday low -> buy Monday close; exit close > previous high or after 4 days / Type: swing / Market: S&P 500 (test Nifty, BankNifty) / Timeframe: daily / Entry: Mon close < Fri low / Stop: 4-day time stop / Exit: close > prior high / Conditions: Monday only / Data needed: daily OHLC with weekday / Testable: yes / Claim: none / Clarity: high
C. Forecasts: none.
D. Comment: Fully specified, ready for robot. RSI/QS-exit rules may already be in our list — still run on Indian indices and each stock. CHOP period not stated.

### Video 19: RR #149 - Professor Robert Novy-Marx: The Other Side of Value | The Rational Reminder Podcast | YsWgWrpzdAM
Useful: YES
A. Key points
1. Gross profitability = (Revenue - COGS) / Total assets predicts returns better than net income.
2. Combine value and profitability jointly; in large caps they are negatively correlated; holding profitability removes value traps.
3. Small + unprofitable + expensive growth = worst segment; excluding it adds alpha.
4. Low-vol anomaly is mainly high-volatility drag from small unprofitable expensive stocks (Gemini wrote "top ~1-1.2% market cap" — probably "bottom", note may be wrong).
5. Betting-against-beta relies on micro/nano-caps (bottom 1% of mcap); per $1 traded, $1.05 in nano-caps; disappears after costs.
6. Price momentum is driven by earnings momentum; price-up-without-earnings underperforms; earnings-up-without-price outperforms.
7. Academic momentum ~700% annual turnover halves returns after costs; spring 2009 momentum lost 50% in 3 months.
8. Multi-signal z-score composites overfit; each signal must work alone.
9. Factor timing impossible: 100 years US, 6% equity premium has 95% CI 1.5%-10.5%.
B. Rules
- R1: Value + gross profitability joint screen: rank by GP/Assets and by cheapness (P/B or EV/EBIT), buy top combined, rebalance annually / Type: investing / Market: NSE 500 / Timeframe: annual / Entry: top quintile combined rank / Stop: number not given / Exit: annual rebalance / Conditions: exclude financials / Data needed: revenue, COGS, total assets, prices / Testable: yes / Claim: removes value traps, higher expected return / Clarity: high
- R2: Exclude small-cap, loss-making, high-valuation stocks from any long portfolio / Type: investing / Market: NSE small caps / Timeframe: annual / Entry: n/a (filter) / Stop: n/a / Exit: n/a / Conditions: small + operating loss + high P/B / Data needed: fundamentals, mcap / Testable: yes / Claim: worst-performing segment / Clarity: high
- R3: Earnings momentum: buy top-decile YoY quarterly earnings growth stocks whose price has not yet run up; rebalance quarterly / Type: positional / Market: NSE 500 / Timeframe: quarterly / Entry: after results, top decile EPS growth, price momentum not top / Stop: number not given / Exit: quarterly rebalance / Conditions: none / Data needed: quarterly EPS, prices / Testable: yes / Claim: outperforms price momentum / Clarity: medium
- R4: Reject composite strategies unless each component has stand-alone edge / Type: other (research) / Market: all / Timeframe: n/a / Entry: n/a / Stop: n/a / Exit: n/a / Conditions: none / Data needed: backtests / Testable: yes / Claim: none / Clarity: high
- R5: Do not time factors using spreads / Type: other / Market: all / Timeframe: n/a / Entry: n/a / Stop: n/a / Exit: n/a / Conditions: none / Data needed: n/a / Testable: no / Claim: 6% premium CI 1.5-10.5% / Clarity: medium
C. Forecasts: none.
D. Comment: GP/Assets and "earnings momentum without price momentum" are concrete, new for our screens. Research rule R4 fits our own method (test each signal alone).

### Video 20: Charts Of The Week | Swing Trading | Sunil Gurjar | Finance With Sunil | ZDDt-jMLZrA
Useful: YES
A. Key points
1. Tightness at 52-week high/ATH: ~2 weeks in ultra-tight range (~3.5%) with dried-up volume -> first to break out when market recovers.
2. Multi-year breakout: resistance 4-8 years old, rising swing lows, lifetime-highest volume (example 186 million vs normal 4-6 million = ~31-46x; Gemini wrote 10-30x — corrected). Entry above breakout-candle high or on retest; stop at swing low.
3. HAL: 2-year resistance, 2-3 weeks tightness, ascending triangle; breakout above 5689.
4. Aegis Vopak (name may be wrong): above 20 EMA, V-recovery, tested resistance 4-5 times; breakout above 312.
5. Aurobindo Pharma: mini flag, breakout above 1945; pharma sector near ATH.
6. Nitin Spinners: 2 weeks in 3.5% range, dry volume; breakout above 755.
7. Metropolis (name/level may be wrong): 4-year setup, 4-5 months tight; breakout 635.
8. Unnamed 8-year breakout (resistance since 2018), 186 million volume; entry above 385 breakout candle high or retest.
B. Rules
- R1: VCP tightness: within 5% of 52-week high, last 10 sessions range < 3.5%, volume below 50-day average -> buy daily close above range high; stop range low / Type: swing / Market: NSE stocks / Timeframe: daily / Entry: close > 10-day range high / Stop: range low / Exit: trailing swing low (number not given) / Conditions: range < 3.5%, volume dry-up / Data needed: daily OHLCV / Testable: yes / Claim: first to break out / Clarity: high
- R2: Multi-year (4-8 yr) resistance with higher lows + record (lifetime high) volume day -> buy above breakout-candle high or on retest; stop prior swing low / Type: positional / Market: NSE stocks / Timeframe: daily-weekly / Entry: > breakout candle high / Stop: pre-breakout swing low / Exit: next major resistance / trailing / Conditions: volume = lifetime max (~30x normal) / Data needed: 10+ yr daily OHLCV / Testable: yes / Claim: institutional accumulation / Clarity: high
- R3: HAL breakout above 5689 (ascending triangle, 2-yr resistance) / Type: swing / Market: HAL / Timeframe: daily / Entry: > 5689 / Stop: number not given / Exit: number not given / Conditions: tightness 2-3 weeks / Data needed: daily / Testable: yes / Claim: none / Clarity: medium
- R4: Nitin Spinners breakout above 755 / Type: swing / Market: stock / Timeframe: daily / Entry: > 755 / Stop: consolidation low (~728-730, approximate, may be Gemini) / Exit: number not given / Conditions: 3.5% range 2 weeks / Data needed: daily / Testable: yes / Claim: none / Clarity: medium
- R5: Aurobindo Pharma flag breakout above 1945 / Type: swing / Market: stock / Timeframe: daily / Entry: > 1945 / Stop: flag swing low (number not given) / Exit: number not given / Conditions: pharma sector strength / Data needed: daily / Testable: yes / Claim: none / Clarity: medium
- R6: Aegis Vopak breakout above 312 after V-recovery above 20 EMA / Type: swing / Market: stock / Timeframe: daily / Entry: > 312 / Stop: swing low (number not given) / Exit: number not given / Conditions: above 20 EMA, 4-5 resistance tests / Data needed: daily / Testable: yes / Claim: none / Clarity: low (name may be wrong)
- R7: Metropolis breakout above 635 after 4-5 months tight base / Type: swing / Market: stock / Timeframe: daily / Entry: > 635 / Stop: number not given / Exit: number not given / Conditions: 4-yr setup / Data needed: daily / Testable: yes / Claim: none / Clarity: low (name/level may be wrong)
C. Forecasts to track (week of ~19 Dec 2026): breakouts HAL > 5689, Nitin Spinners > 755, Aurobindo > 1945, Aegis Vopak > 312, Metropolis > 635, unnamed 8-yr stock > 385.
D. Comment: "Lifetime-highest volume at multi-year resistance with higher lows" is a sharp, testable filter. 3.5%/2-week tightness gives exact VCP numbers.

### Video 21: 20 EMA High Low Strategy: 3 Rules Se -₹24K → +₹46K (1 Saal Ka Test) | Market Gurukul By Varun | a2zcKWS1A3I
Useful: YES
A. Key points
1. 5-min chart, two EMAs length 20: one on High (green), one on Low (red).
2. Basic: buy on close above High-EMA, sell on close below Low-EMA; SL at opposite line; exit long on close below Low-EMA.
3. Rule 1: wait for confirmation — next candle must be same colour and close beyond the line.
4. Rule 2: confirmation candle body ≥ 50% of its high-low range.
5. Rule 3: no fixed target; hold until close beyond opposite EMA.
6. Nifty only; BankNifty negative in 2024 backtest. Avoid futures (charges) and unfiltered option buying.
7. Touch-only entries ~coin-flip.
8. Title claim: 1-year test improved from -₹24K to +₹46K with the 3 rules.
B. Rules
- R1: Nifty 5-min EMA20(High)/EMA20(Low) band: long when candle closes above EMA20-High and next candle is green, closes above it with body ≥ 50% of range; exit/stop on close below EMA20-Low (mirror for short) / Type: intraday / Market: Nifty (BankNifty failed 2024) / Timeframe: 5-min / Entry: close of confirmation candle / Stop: opposite EMA line / Exit: close beyond opposite EMA, no fixed target (add EOD square-off) / Conditions: body ≥ 50% / Data needed: Nifty 5-min OHLC / Testable: yes / Claim: -₹24K -> +₹46K in 1 year / Clarity: high
C. Forecasts: none.
D. Comment: Fully defined; claim is small and single-year — test 2015-2026 and other EMA lengths (15-30). Exit for intraday at EOD not stated.

### Video 22: Directions under Section 35A — Valsad Mahila Nagrik Sahakari Bank | RBI press releases (article) | rbi-prid-64211
Useful: NO — RBI extends directions on a cooperative bank to 18 Mar 2027; no market rule.

### Video 23: US Market Today: Micron shares crash 6% post Q1 results | LiveMint markets (article) | livemint-11797668605959
Useful: NO — daily news: Micron fell up to 6.2% intraday on weak next-quarter guidance despite strong Q1; Dow +600, Nasdaq ~+2%, Nvidia +2.5%. No rule.

### Video 24: Guidelines in pursuance of amendment to SEBI KYC (KRA) Regulations, 2011 | BSE notices (article) | bse-20261217-38
Useful: PARTLY (admin, not trading)
A. Key points
1. Clients/PANs with KRA status such as "UNDER_PROCESS / Incomplete / Existing / Old KYC" (CVL MF KYC etc.) will not be permitted to trade after 29 Jan 2027 unless KYC is updated (condition cut in text).
B. Rules: none (action item: check own KYC status at KRA before 29 Jan 2027).
C. Forecasts/dates: 29 Jan 2027 KYC deadline.
D. Comment: Not a strategy, but a practical deadline for the trader's own account.

### Video 25: European shares gain as investors digest ECB rate decision | ET Markets (article) | et-136868506
Useful: NO — daily recap: ECB +25 bps, STOXX 600 +1.1% to 643.73, banks +1.3%; no rule.

### Video 26: Nifty stuck in 700-point range for 17 sessions: Breakout or breakdown next? Sudeep Shah | LiveMint markets (article) | livemint-11797684736967
Useful: PARTLY
A. Key points
1. Nifty in ~700-point range for 17 sessions.
2. 13- and 20-day EMA flattening; 34- and 50-day EMA slope slowing.
3. Daily ADX fell from 47 peak to 29.79 — trend strength fading.
4. Resistance 26,100-26,150; support 25,400-25,450.
5. Outperformers: Pharma, Healthcare, Capital Market, Defence, Private Bank, Auto; underperformers: Metal, Commodities, Oil & Gas, Media.
B. Rules
- R1: After ≥ 17-session consolidation (~700 pts, ~2.7%) with ADX falling, trade the daily close outside the range (long > 26,150, short < 25,400) / Type: swing / Market: Nifty (generalise to any index/stock) / Timeframe: daily / Entry: daily close outside N-day range / Stop: opposite boundary or range mid (number not given) / Exit: number not given (test measured move = range height) / Conditions: ADX falling from > 40 to < 30 / Data needed: Nifty daily OHLC, ADX / Testable: yes / Claim: none / Clarity: medium
- R2: During index consolidation, overweight relatively strong sectors, avoid relatively weak ones / Type: positional / Market: NSE sector indices / Timeframe: daily-weekly / Entry: sector RS vs Nifty rising / Stop: number not given / Exit: number not given / Conditions: Nifty in range / Data needed: sector index daily / Testable: yes / Claim: none / Clarity: medium
C. Forecasts to track (~19 Dec 2026): Nifty 26,100-26,150 resistance, 25,400-25,450 support.
D. Comment: ADX fall from 47 to ~30 within a range gives a quantifiable squeeze condition. Levels match Videos 14 and 28.

### Video 27: Weight loss drug boom sends these 5 pharma stocks surging up to 145% in 2026 | ET Markets (article) | et-136873033
Useful: PARTLY
A. Key points
1. Nifty Pharma +39% in 2026 vs Nifty 50 -2% (as per article); 5 stocks up to 145% (names not in notes).
2. Driver: GLP-1 (semaglutide) patent expiries, generic opportunity.
3. Kotak IE: India GLP-1 market ₹15,700 crore by FY32 (4% of pharma market); generics ₹9.9 crore as noted (likely ₹9,900 crore — note may be wrong); users 2.7 lakh -> 66 lakh.
4. CRISIL: FY27 pharma revenue growth 11-13%; margins may fall 150-200 bps on input/energy/freight costs.
B. Rules
- R1: Long generic pharma with GLP-1 pipeline around semaglutide patent expiry / Type: investing / Market: NSE pharma / Timeframe: 1-3 yrs / Entry: around patent expiry/launch dates / Stop: number not given / Exit: number not given / Conditions: GLP-1 exposure / Data needed: patent expiry dates, launch news, prices / Testable: partly / Claim: none / Clarity: low
C. Forecasts: GLP-1 India market ₹15,700 crore by FY32; users 66 lakh; FY27 pharma revenue +11-13%, margins -150-200 bps.
D. Comment: Theme already priced (+39%). Margin squeeze forecast is a counterpoint to track.

### Video 28: Nifty stuck in 25,000-26,100 range; consolidation may likely continue | ET Markets (article) | et-136873341
Useful: PARTLY
A. Key points
1. Range 25,000-26,100; resistance 26,000-26,100; support 25,450-25,500 and 25,000.
2. Horizontal trendline from Sept 2024 highs repeatedly tested.
3. Weekly RSI 63.25, weekly MACD above signal, index above all major weekly MAs.
4. RRG vs Nifty 500: Leading — Financial Services, IT, PSU Bank, Services, Bank Nifty; Lagging — Midcap 100, PSE, Energy; Auto improving sharply; FMCG and Infrastructure improving.
B. Rules
- R1: No directional positional bets inside 25,000-26,100; long only on decisive close above 26,100 / Type: positional / Market: Nifty / Timeframe: daily-weekly / Entry: close > 26,100 / Stop: 25,450-25,500 / Exit: trailing higher-timeframe swing lows or back into range / Conditions: decisive close / Data needed: Nifty daily/weekly / Testable: yes / Claim: none / Clarity: high
- R2: RRG sector rotation: hold sectors in Leading quadrant (RS-Ratio > 100 and RS-Momentum > 100 vs Nifty 500, weekly), avoid Lagging; exit when moving to Weakening / Type: positional / Market: NSE sector indices / Timeframe: weekly / Entry: enters Leading / Stop: RS swing support (number not given) / Exit: enters Weakening / Conditions: weekly RRG / Data needed: weekly sector indices + Nifty 500 / Testable: yes / Claim: none / Clarity: medium (RRG thresholds are the standard definition, not from article)
C. Forecasts to track (~19 Dec 2026): range 25,000-26,100 continues; breakout above 26,100 needed.
D. Comment: RRG rotation is mechanically testable with standard JdK formula. Note sector lists differ from Video 26 (IT leading here vs not mentioned there).

### Video 29: Gold set for second weekly fall as hawkish Fed keeps investors wary | ET Markets (article) | et-136868443
Useful: PARTLY
A. Key points
1. Spot gold -1%+ to $3,657.16/oz; Feb futures -1.5% to $3,677.90 (strong USD, rising US10Y).
2. CME FedWatch: 85% probability of a January rate hike.
3. Higher rates make non-yielding gold/silver less attractive; Asian physical demand weak (holidays).
B. Rules
- R1: Avoid/trim gold-silver longs when FedWatch hike probability > 80% with rising US10Y and stronger DXY; re-evaluate on Fed pause/pivot / Type: macro / Market: gold, silver (MCX/ETF) / Timeframe: daily-weekly / Entry: n/a (avoid) / Stop: n/a / Exit: Fed pause / Conditions: FedWatch > 80% + US10Y up + DXY up / Data needed: FedWatch history (hard), US10Y, DXY, gold / Testable: partly (use 2Y yield change as proxy) / Claim: none / Clarity: medium
C. Forecasts: Fed January 2027 hike probability 85% (as of ~19 Dec 2026) — track.
D. Comment: Gold $3,657 vs Video 30 ATH ~$5,595 (-31% ≈ $3,860) roughly consistent. Known macro relationship.

### Video 30: Gold and Silver in 2026: From record highs to sharp corrections, what lies ahead in 2027? | ET Markets (article) | et-136870358
Useful: PARTLY
A. Key points
1. Spot gold ATH ~$5,595/oz; MCX gold ₹1,82,130/10g -> ₹1,25,713 (~-31%).
2. Silver ~$121.65/oz; MCX ₹4,26,992/kg -> ₹1,51,815 (~-64%).
3. Early rally drivers: Middle East tension, trade uncertainty, EM central-bank diversification, bar/coin investment +42% YoY in Q1.
4. Demand destruction at peak: jewellery purchases postponed.
5. Trigger: Fed +25 bps in December with more tightening guided for 2027.
6. Silver fell ~2x gold: smaller market, speculative unwind, solar PV thrifting.
7. Outlook: near term range-bound, mild negative; 3-5 years structurally bullish.
B. Rules
- R1: In tightening + silver-thrifting phase, underweight silver vs gold (silver drawdown ≈ 2x gold) / Type: positional / Market: MCX silver/gold / Timeframe: weekly / Entry: Fed hike guidance + solar substitution news / Stop: number not given / Exit: stabilisation (3-5 yr) / Conditions: after parabolic rally / Data needed: MCX gold & silver history, Fed dates / Testable: partly (test silver/gold drawdown ratio in past hike cycles) / Claim: silver can fall ~2x gold (~60%+) / Clarity: medium
- R2: Stop fresh buying/book profit in bullion when jewellery demand collapses at record prices; re-accumulate after 30%+ correction with demand stabilising / Type: positional / Market: gold/silver / Timeframe: monthly / Entry: after ≥ 30% fall / Stop: number not given / Exit: demand destruction at highs / Conditions: jewellery demand data / Data needed: WGC demand quarterly, prices / Testable: partly (test buying gold after 30% drawdown) / Claim: none / Clarity: medium
- R3: Avoid bullion longs during Fed hike cycles with rising yields and strong USD / Type: macro / Market: gold/silver / Timeframe: monthly / Entry: n/a / Stop: n/a / Exit: number not given / Conditions: hike cycle / Data needed: Fed funds history, gold / Testable: yes / Claim: none / Clarity: medium
C. Forecasts: 2027 near-term range-bound, mild negative; 3-5 years bullish (from Dec 2026).
D. Comment: Good dated reference numbers (peaks/troughs). "Buy after 30% fall" is testable on 50 years of gold.

### Video 31: Wall Street Week Ahead: Inflation data headlines holiday-shortened week as investors hope for Santa rally | ET Markets (article) | et-136868072
Useful: YES
A. Key points
1. Santa Claus Rally window = last 5 trading days of the year + first 2 trading days of new year (7 sessions).
2. Stock Trader's Almanac: since 1950 S&P 500 averaged +1.2% in this window.
3. Hirsch: if the window is negative, bear market or much lower buying prices likely in the new year.
4. Holiday weeks: thin volume, bigger swings from single orders.
5. Fed target 2%, Core PCE 3.3%; S&P fell >4% in Q4 of a midterm year (seasonal patterns can fail).
B. Rules
- R1: Buy at close of the 6th-last trading day of December (so holding the last 5 days), exit at close of 2nd trading day of January / Type: swing (seasonal) / Market: S&P 500; test Nifty, Sensex, BankNifty, Midcap, Smallcap and each stock / Timeframe: daily / Entry: close before last 5 sessions / Stop: number not given / Exit: close of 2nd January session / Conditions: none / Data needed: index daily since 1990s / Testable: yes / Claim: avg +1.2% since 1950 (US) / Clarity: high
- R2: If the 7-session Santa window return is negative, cut equity exposure for the new year / Type: positional / Market: index / Timeframe: annual / Entry: check on 2nd January close / Stop: n/a / Exit: number not given / Conditions: window return < 0 / Data needed: daily index, next-12-month returns / Testable: yes / Claim: bear market or lower prices follow / Clarity: high
- R3: Reduce size / avoid breakout trades in holiday-shortened thin-volume weeks / Type: intraday / Market: index / Timeframe: intraday / Entry: n/a / Stop: n/a / Exit: n/a / Conditions: volume well below average / Data needed: intraday volume by date / Testable: partly / Claim: higher false swings / Clarity: medium
C. Forecasts to track: Santa window 2026-27 = last 5 trading days of Dec 2026 + first 2 of Jan 2027 — record Nifty and S&P return; if negative, Hirsch warning for 2027.
D. Comment: Exactly timed (window starts this week). Test on Nifty now; note Indian market may differ (FII holiday flows).

### Video 32: Stocks jump more than 1%; yen briefly strengthens after BOJ hike | ET Markets (article) | et-136868463
Useful: PARTLY
A. Key points
1. Late-December positive seasonality as institutional selling wanes.
2. BOJ hike -> sharp initial yen strength.
3. Semiconductors rebound after multi-month sell-offs once selling volume dries up.
4. Tanker attacks in Middle East add risk premium to Brent.
B. Rules
- R1: Long broad index in late December, exit first sessions of January (see Video 31 for exact window) / Type: swing (seasonal) / Market: S&P 500, Nasdaq (test Nifty) / Timeframe: daily / Entry: late December / Stop: number not given / Exit: early January / Conditions: selling pressure waning / Data needed: daily index / Testable: yes / Claim: none / Clarity: medium
- R2: Long JPY on BOJ hike announcement / Type: macro / Market: USD/JPY / Timeframe: intraday-daily / Entry: on announcement / Stop: number not given / Exit: number not given ("briefly" strengthens — may fade) / Conditions: hike / Data needed: USDJPY + BOJ dates / Testable: yes / Claim: initial yen strength / Clarity: low
C. Forecasts: none.
D. Comment: Article says yen strengthened only briefly — rule may be a fade, not follow-through. Low relevance for Indian trader.

### Video 33: Concurrent Gainers: 9 stocks gained for 5 days in a row | ET Markets (article) | et-136871497
Useful: NO — list of BSE 500 stocks up 5 sessions (11-18 Dec; Sensex +0.08% to 83,654; Poly Medicure +18.28%, Rubicon Research +10.71%, NSE +9.63%, Biocon +7.05%, CESC +6.57%, Leela +5.82%, Max Healthcare +5.81%, L&T +3.84%, Apollo +2.68%); streak trading already on FAIL list.

---

## Top 10 most promising rules
1. V18 R6 — RSI(2) < 10 buy, exit close > previous high: fully mechanical, quick trades, test on Nifty/BankNifty and every stock.
2. V18 R1 — 200-DMA filter + RSI(5) < 35, exit RSI(5) > 50: claimed drawdown cut 31% -> 14%; regime filter we can reuse.
3. V31 R1/R2 — Santa Claus window (last 5 + first 2 sessions) and its failure signal: exact dates, window starts now, easy Indian test.
4. V21 R1 — Nifty 5-min EMA20 High/Low band with confirmation + 50% body: all parameters given, claimed 1-year turnaround.
5. V13 R1 — Promoter stake increase, hold 3 years: specific claim (10-35% return ~70% of the time) on data we can get (shareholding pattern).
6. V2 R1 — Nifty 3-min EMA21/VWMA20/VWAP/Supertrend, first signal after 9:31, 1:1 target, 15:25 exit: clear time rules.
7. V10 R1 — 5-min opening range break + retest of highest red candle zone, 2R: precise stop placement, adapt to 9:15 Nifty.
8. V20 R2 — Multi-year resistance + higher lows + lifetime-highest volume breakout: rare, strong institutional footprint.
9. V4 R1 — First touch of rising 20-DMA is bought, later touches not: simple, untested idea with clear counting.
10. V13 R2 — Buy demerged entity 6-12 months after listing, hold 3-5 years: specific delay window exploits forced MF selling.

## CSV
```csv
packet,video_id,title,rule,type,market,timeframe,entry,stop,exit,conditions,data_needed,testable,claim,clarity
Packet_2026-12-19_04,-uBUkGPzKhk,"PSX Dividend Jackpot! Accumulate These 10 Stocks Before Board Meetings","Buy regular low-volume dividend payers weeks before board meeting and sell into pre-announcement run-up",swing,"PSX (test NSE)",daily,"weeks before board meeting (number not given)",number not given,"during last week run-up before announcement","regular dividend history, low volume","corporate action dates, daily OHLCV",partly,"SEPL ran to 220+ before Rs 8-9 dividend",low
Packet_2026-12-19_04,-uBUkGPzKhk,"PSX Dividend Jackpot! Accumulate These 10 Stocks Before Board Meetings","After small-dividend quarter buy post-dividend dip and hold into next big-dividend quarter",swing,PSX,daily,"lower low after small dividend",number not given,"next quarter big dividend run-up","alternating small-big dividend pattern","quarterly dividend history, daily prices",partly,none,low
Packet_2026-12-19_04,0KNVAmPV3No,"How to Trade Index Options Using 1 Signal Per Day Ft. 5 star Indicator","Nifty 3-min: first close beyond EMA21 VWMA20 VWAP and Supertrend after 9:31; one signal per day; 1:1 target",intraday,"Nifty, BankNifty",3-min,"first 3-min close beyond all 4 lines between 9:31 and 15:00","Supertrend line (~120 pts example)","target = stop distance or 15:25 exit","ATM/ITM options only; Supertrend settings not given","Nifty 3-min OHLCV (futures volume)",yes,"<1-2% days neither target nor SL hit",medium
Packet_2026-12-19_04,0xE9bN_-998,"Meb Faber: America Was a Startup and Your Index Fund Is a Trend Follower","Hold index when close > 200-DMA; cash when close < 200-DMA",positional,"Nifty, Sensex, Midcap, Smallcap",daily,close > 200-DMA,close < 200-DMA,close < 200-DMA,none,"index daily, liquid fund return",yes,"<50% winners, similar return to buy-hold with lower drawdown",high
Packet_2026-12-19_04,0xE9bN_-998,"Meb Faber: America Was a Startup and Your Index Fund Is a Trend Follower","Base-rate check: share of NSE stocks underperforming Nifty / losing money / going to zero over life",investing,NSE all stocks,lifetime,n/a,n/a,n/a,include delisted stocks,survivorship-free NSE history,partly,"US: ~2/3 underperform, ~1/2 lose, ~1/3 go to zero",medium
Packet_2026-12-19_04,2aypaYcqEm0,"LIVE: First Trade Strategy | Nifty & Bank Nifty | Anuj Singhal | 14th December 2026","First pullback to rising 20-DMA is bought; 2nd/3rd touches avoided",swing,"Nifty, BankNifty, stocks",daily,"first touch of 20-DMA after fresh up-cross, 10/20-DMA rising","number not given (test close below 20-DMA)","number not given (test 5/10/20 days)",10-DMA and 20-DMA rising,daily OHLC,yes,"first test almost always defended",medium
Packet_2026-12-19_04,2aypaYcqEm0,"LIVE: First Trade Strategy | Nifty & Bank Nifty | Anuj Singhal | 14th December 2026","Nifty buy 25600-25650 support, SL 25450, target 26000-26050",swing,Nifty,daily,25600-25650 (or dip 25800-25850),"25450 (25750 shallow dip)",26000-26050,range intact,Nifty daily/15-min,yes,none,high
Packet_2026-12-19_04,2aypaYcqEm0,"LIVE: First Trade Strategy | Nifty & Bank Nifty | Anuj Singhal | 14th December 2026","Nifty sell rejection at 26000-26050, SL 26100, target 25800",swing,Nifty,intraday-daily,rejection at 26000-26050,26100,25800,rejection candle,Nifty intraday,yes,none,medium
Packet_2026-12-19_04,2aypaYcqEm0,"LIVE: First Trade Strategy | Nifty & Bank Nifty | Anuj Singhal | 14th December 2026","Breakout valid only if Nifty sustains above 26050 for 2-3 hours and closes above; target 27000-28000",positional,Nifty,hourly+daily,"daily close > 26050 after 2-3 hours above",number not given,27000-28000,time-sustain filter,Nifty hourly,yes,sharp rally,medium
Packet_2026-12-19_04,2aypaYcqEm0,"LIVE: First Trade Strategy | Nifty & Bank Nifty | Anuj Singhal | 14th December 2026","BankNifty buy 64000-64400, SL 63800, target 67000+",swing,BankNifty,daily,64000-64400,63800,"67000 (70000 extended)",near ATH,BankNifty daily,yes,none,high
Packet_2026-12-19_04,2aypaYcqEm0,"LIVE: First Trade Strategy | Nifty & Bank Nifty | Anuj Singhal | 14th December 2026","Volume-expansion breakout: buy on volume >= 2x 5-day average (HPCL SL 388, T 404/410)",swing,"HPCL, any stock",daily,CMP on 2x 5-day avg volume day,388,"404, 410",volume >= 2x 5-day avg,daily OHLCV,yes,none,high
Packet_2026-12-19_04,2aypaYcqEm0,"LIVE: First Trade Strategy | Nifty & Bank Nifty | Anuj Singhal | 14th December 2026","Buy uptrend stock after 2 consecutive down days, SL day low (HCL Tech SL 1526, T 1606-1607)",swing,stocks,daily,close after 2 down days in uptrend,day low (1526),1606-1607,uptrend (e.g. above 50-DMA),daily OHLC,yes,none,medium
Packet_2026-12-19_04,2aypaYcqEm0,"LIVE: First Trade Strategy | Nifty & Bank Nifty | Anuj Singhal | 14th December 2026","Bharat Forge buy above 1910, SL 1898, targets 1930/1950/1960-1980",intraday,Bharat Forge,intraday,> 1910 sustained,1898,"1930, 1950, 1980",sustain above,intraday OHLC,yes,none,high
Packet_2026-12-19_04,2aypaYcqEm0,"LIVE: First Trade Strategy | Nifty & Bank Nifty | Anuj Singhal | 14th December 2026","Bank of Maharashtra buy ~107 on 10-DMA hold in HH-HL structure, SL 105, target 112",swing,Bank of Maharashtra,daily,~107,105,112,"HH-HL, 10-DMA support",daily OHLC,yes,none,high
Packet_2026-12-19_04,2aypaYcqEm0,"LIVE: First Trade Strategy | Nifty & Bank Nifty | Anuj Singhal | 14th December 2026","Pidilite falling-channel breakout ~1645, SL 1620, target 1680-1700",swing,Pidilite,daily,1645,1620,1680-1700,channel breakout,daily OHLC,yes,none,high
Packet_2026-12-19_04,2aypaYcqEm0,"LIVE: First Trade Strategy | Nifty & Bank Nifty | Anuj Singhal | 14th December 2026","Ashok Leyland buy ~153 or dip 148, SL 148, target 163-165",swing,Ashok Leyland,daily,153 or 148,148 (illogical = entry; may be wrong),163-165,trend reversal,daily OHLC,yes,none,low
Packet_2026-12-19_04,2aypaYcqEm0,"LIVE: First Trade Strategy | Nifty & Bank Nifty | Anuj Singhal | 14th December 2026","Gokaldas Exports long ~888 as trade-deal apparel proxy, SL 805, target 1085",positional,Gokaldas Exports,daily,~888,805,1085,trade deal news,daily OHLC,yes,none,high
Packet_2026-12-19_04,2aypaYcqEm0,"LIVE: First Trade Strategy | Nifty & Bank Nifty | Anuj Singhal | 14th December 2026","Short Hero MotoCorp/TVS on ABS mandate news (Apr 2028, ~Rs 3000/bike) on support break",swing,"Hero MotoCorp, TVS Motor",daily,support break after news,above swing high (number not given),lower support (number not given),regulatory cost news,"news dates, prices",partly,none,low
Packet_2026-12-19_04,2aypaYcqEm0,"LIVE: First Trade Strategy | Nifty & Bank Nifty | Anuj Singhal | 14th December 2026","Adjust FII net cash flow for large block deals before using it as a signal",macro,Nifty,daily,n/a,n/a,n/a,block-deal days,"FII/DII flows, NSE block/bulk deals",partly,none,medium
Packet_2026-12-19_04,5H4RplBrUoE,"IT in Bear Phase, But Smallcap Remain Bullish | Ft. Abhay Agarwal | Moneynaama Ep 06","Exclude stocks with PEG > 2.0",investing,NSE stocks,annual,PEG < 2 with 15-20% EPS growth,number not given,PEG > 2 or growth slows,positive EPS growth,"PE, 3-yr EPS growth",yes,none,high
Packet_2026-12-19_04,5H4RplBrUoE,"IT in Bear Phase, But Smallcap Remain Bullish | Ft. Abhay Agarwal | Moneynaama Ep 06","Dream-company screen: capex done, D/E ~0, capacity 2-3x, EBITDA margin 15-20%, WC days < 60, no dilution",investing,small-mid caps,annual,when new capacity utilisation rises,number not given,number not given,all filters,"capex, gross block, D/E, EBITDA margin, WC days, share count",yes,none,medium
Packet_2026-12-19_04,5H4RplBrUoE,"IT in Bear Phase, But Smallcap Remain Bullish | Ft. Abhay Agarwal | Moneynaama Ep 06","Avoid IT services with 2-3% constant-currency growth and margin pressure",investing,Nifty IT stocks,quarterly,n/a,n/a,exit on 2-3% CC guidance,no AI product pivot,"guidance, margins",partly,none,medium
Packet_2026-12-19_04,5H4RplBrUoE,"IT in Bear Phase, But Smallcap Remain Bullish | Ft. Abhay Agarwal | Moneynaama Ep 06","Raise cash / cut small-mid caps after very sharp gain (example +40% in 6 months) with stretched valuation",investing,"Smallcap, Midcap index",monthly,n/a,n/a,after +40% 6-month return,valuation stretched,"index monthly, PE",partly,none,low
Packet_2026-12-19_04,5H4RplBrUoE,"IT in Bear Phase, But Smallcap Remain Bullish | Ft. Abhay Agarwal | Moneynaama Ep 06","Microcap/SME initial position 1-2%, scale quarterly on delivery",investing,SME/microcap,quarterly,1-2% after customer validation,number not given,data deteriorates,none,quarterly results,no,none,medium
Packet_2026-12-19_04,5H4RplBrUoE,"IT in Bear Phase, But Smallcap Remain Bullish | Ft. Abhay Agarwal | Moneynaama Ep 06","Avoid pure-valuation turnarounds, B2G/heavily regulated sectors and penny stocks",investing,NSE,n/a,n/a,n/a,n/a,"no growth, regulation","sector tags, price",partly,none,low
Packet_2026-12-19_04,70gJNgxbhVM,"THE SILVER SUPPLY JUST COLLAPSED | HERE IS WHAT HAPPENS NEXT","Rotate to silver when gold/silver ratio > 80 (or > 100) turns down; exit at GSR 50-55",positional,"MCX silver/gold, silver ETF",daily-weekly,GSR > 80 and reversal,GSR new high (number not given),GSR 50-55,gold already rallied,gold and silver daily,yes,violent silver outperformance,medium
Packet_2026-12-19_04,70gJNgxbhVM,"THE SILVER SUPPLY JUST COLLAPSED | HERE IS WHAT HAPPENS NEXT","Accumulate silver only in quiet narrow-range consolidation with low retail interest",investing,silver,weekly,low-volatility range after correction,number not given,partial profit in euphoria,sentiment low,"silver prices, ETF volumes",partly,none,low
Packet_2026-12-19_04,70gJNgxbhVM,"THE SILVER SUPPLY JUST COLLAPSED | HERE IS WHAT HAPPENS NEXT","Prefer allocated physical silver when LBMA vault stocks fall and lease rates spike",other,silver,n/a,lease-rate spike,n/a,normalisation,none,"LBMA vault data, lease rates",no,none,low
Packet_2026-12-19_04,9D_CDNEj6V8,"Silver Price Prediction 2027: 10 Forecasts You Need to Know","Long silver vs gold when GSR turns down from ~89.7-90; exit if GSR back toward 90",positional,silver vs gold,daily-weekly,GSR down-turn from ~90,GSR > 90 new high,GSR back toward 90,after big silver fall,gold and silver daily,yes,falling GSR = silver outperforming,medium
Packet_2026-12-19_04,9D_CDNEj6V8,"Silver Price Prediction 2027: 10 Forecasts You Need to Know","Short silver on daily close < $39 (target $31-33.80); long on close > $47 (target $52-54)",swing,spot silver / MCX,daily,close < $39 or > $47,"number not given (Gemini $40.50/$45 unverified)","$33.80 / $52-54",daily close,silver daily,yes,none,medium
Packet_2026-12-19_04,9D_CDNEj6V8,"Silver Price Prediction 2027: 10 Forecasts You Need to Know","Silver long when US10Y < 4.9% and DXY < 106 and gold stable",macro,silver,daily,all three true,daily close < $39 (Gemini),DXY > 106 or yields up sharply,Fed-cut pricing,"US10Y, DXY, gold, silver daily",yes,none,medium
Packet_2026-12-19_04,9D_CDNEj6V8,"Silver Price Prediction 2027: 10 Forecasts You Need to Know","Avoid multi-year silver longs when solar substitution cuts demand ~20% and market turns surplus",investing,silver,annual,n/a,n/a,n/a,annual supply-demand balance,Silver Institute data,partly,industrial demand -3%,medium
Packet_2026-12-19_04,9pgpcg_tK9g,"Central Banks Are Buying Gold & Silver - Insights from Ronnie Stoeferle","Lead-lag rotation gold -> silver -> commodities when gold consolidates near ATH",positional,"gold, silver, commodity index",weekly,gold near ATH + commodity sentiment multi-year low,multi-year low break (number not given),silver above nominal ATH + mania,bull market,"gold, silver, CRB/BCOM weekly",partly,silver and commodities lag gold,medium
Packet_2026-12-19_04,9pgpcg_tK9g,"Central Banks Are Buying Gold & Silver - Insights from Ronnie Stoeferle","Buy gold miners only after Newmont and Barrick weekly reversal",positional,GDX,weekly,mega-cap weekly base breakout,mega-cap swing low weekly close,momentum break,none,"NEM, GOLD, GDX weekly",yes,none,medium
Packet_2026-12-19_04,9pgpcg_tK9g,"Central Banks Are Buying Gold & Silver - Insights from Ronnie Stoeferle","Replace bond sleeve with gold in high-deficit rising-yield regime",investing,portfolio,annual,"debt growth > $1 trillion/quarter, bonds failing hedge",gold below 200-DMA (Gemini-added),positive real yields + bond uptrend,inflation regime,"gold, bond index, CPI, yields",partly,2022 10-yr Treasuries -15%,low
Packet_2026-12-19_04,CtHsaQAB0go,"1 Minute Scalping Strategy for Beginners | Live Trading Explained in Hindi","5-min opening range break, retest of highest red (lowest green) candle zone, 1-min entry, stop beyond zone, target 2R",intraday,"US stocks (test Nifty, BankNifty, F&O stocks)","5-min OR, 1-min entry","first 1-min close back beyond OR level after retest",beyond one-candle box,"2R or ~90-min time stop","prior-day level confluence preferred",1-min OHLC,yes,"consistent results over one month (no %)",medium
Packet_2026-12-19_04,CtHsaQAB0go,"1 Minute Scalping Strategy for Beginners | Live Trading Explained in Hindi","Choose opening-range length by speed: slow 15-min, fast 5/1-min",intraday,any,1/5/15-min,as ORB retest rule,as ORB retest rule,as ORB retest rule,"speed = first-15-min range vs ATR",1-min data,yes,none,low
Packet_2026-12-19_04,D7zsuj_aKRo,"Shark In The Tank! Ritesh Agarwal Faces The IPO Grilling","Prefer IPOs using proceeds to cut high-cost debt toward debt/EBITDA <= 1.5x",investing,IPOs,1-3 yrs,IPO,number not given,number not given,"positive cash flow, ~18% gross margin","RHP objects of issue, post-listing returns",partly,none,low
Packet_2026-12-19_04,DPhdDVMdiJg,"Ep. 156: Patrick Boyle Interview with Michael Covel","Red-flag stocks where reported profit rises but cash taxes paid do not",investing,NSE stocks,annual,n/a (exclusion),n/a,exclude,PBT vs cash tax divergence,"cash-flow statement, P&L",partly,none,low
Packet_2026-12-19_04,DPhdDVMdiJg,"Ep. 156: Patrick Boyle Interview with Michael Covel","Test short-term signals with 0.5 to 4 day holding periods first",other,any,intraday-4 days,n/a,n/a,n/a,none,daily/intraday,partly,best signals in 0.5-4 day horizon,low
Packet_2026-12-19_04,DngyZvqrd_g,"60% of Indian Stocks Are Expensive. Here's What to Buy Instead! | Kushal Lodha #357","Buy after promoter stake increase, hold 36 months",investing,NSE stocks,3 years,after promoter stake-increase disclosure,number not given,after 36 months,open-market buys preferred,"SAST/PIT insider data, shareholding pattern, prices",yes,"10-35% return ~70% of time",high
Packet_2026-12-19_04,DngyZvqrd_g,"60% of Indian Stocks Are Expensive. Here's What to Buy Instead! | Kushal Lodha #357","Buy demerged entity 6-12 months after listing, hold 3-5 years",investing,NSE demergers,3-5 yrs,6-12 months after listing,number not given,3-5 years,"small unit, MF forced selling","demerger list, listing dates, prices",yes,strong 3-5 yr outperformance,medium
Packet_2026-12-19_04,DngyZvqrd_g,"60% of Indian Stocks Are Expensive. Here's What to Buy Instead! | Kushal Lodha #357","Avoid PE > 40-50x; exit at first quarterly earnings deceleration",investing,NSE,quarterly,avoid when PE > 40-50,n/a,first EPS growth deceleration,momentum sectors,"quarterly EPS, PE history",yes,"9-20 years to break even (Infosys 14, L&T/DLF 12, Reliance 9, Arvind 20)",medium
Packet_2026-12-19_04,DngyZvqrd_g,"60% of Indian Stocks Are Expensive. Here's What to Buy Instead! | Kushal Lodha #357","Avoid (not short) high-PE momentum stocks with heavy promoter selling",investing,NSE,quarterly,n/a,n/a,avoid,PE > 40-50 + promoter stake falling,"shareholding, PE",yes,none,medium
Packet_2026-12-19_04,DngyZvqrd_g,"60% of Indian Stocks Are Expensive. Here's What to Buy Instead! | Kushal Lodha #357","Time arbitrage: buy PE 15-20x with temporary 6-7% growth, hold 3-5 yrs, exit when growth > 20% and re-rated",investing,NSE,3-5 yrs,"PE 15-20, growth 6-7%","number not given (accept 10-30% drawdown)",growth > 20% CAGR + re-rating,turnaround expected,fundamentals history,partly,5-10x in 3-5 yrs,medium
Packet_2026-12-19_04,DngyZvqrd_g,"60% of Indian Stocks Are Expensive. Here's What to Buy Instead! | Kushal Lodha #357","Gold-finance thesis based on household gold (25000 t) share shift, not jewellery demand",investing,gold finance stocks,years,reasonable valuation,n/a,share shift complete,none,n/a,no,none,low
Packet_2026-12-19_04,Fcl6GMmxO2g,"Monday Market Prediction 21 Dec | Nifty, Bank Nifty | EU FTA & US-India Deal Impact","Nifty high-volume close > 26152 -> long, T1 26500, T2 27000",positional,Nifty,daily,close > 26152 with high volume,number not given,"26500, 27000","high volume, sustain","Nifty daily, futures volume",yes,none,high
Packet_2026-12-19_04,Fcl6GMmxO2g,"Monday Market Prediction 21 Dec | Nifty, Bank Nifty | EU FTA & US-India Deal Impact","Nifty high-volume close < 25457 -> short, target 25000",positional,Nifty,daily,close < 25457,number not given,25000,high volume,Nifty daily,yes,none,high
Packet_2026-12-19_04,Fcl6GMmxO2g,"Monday Market Prediction 21 Dec | Nifty, Bank Nifty | EU FTA & US-India Deal Impact","BankNifty long above 65200 (T 67000), short below 62000 (T 60000)",positional,BankNifty,daily,65200 break / 62000 break,number not given,67000 / 60000,high volume,BankNifty daily,yes,none,high
Packet_2026-12-19_04,Fcl6GMmxO2g,"Monday Market Prediction 21 Dec | Nifty, Bank Nifty | EU FTA & US-India Deal Impact","Medanta close > 1620 buy, SL 1539, T 1699/1799",swing,Global Health (Medanta),hourly/daily,close > 1620,1539,"1699, 1799",candle close,daily/hourly,yes,none,high
Packet_2026-12-19_04,Fcl6GMmxO2g,"Monday Market Prediction 21 Dec | Nifty, Bank Nifty | EU FTA & US-India Deal Impact","Lupin buy 2270-2280, T 2490/2800, no SL",swing,Lupin,daily,2270-2280,number not given (none),"2490, 2800",none,daily,partly,none,medium
Packet_2026-12-19_04,Fcl6GMmxO2g,"Monday Market Prediction 21 Dec | Nifty, Bank Nifty | EU FTA & US-India Deal Impact","MCX crude sell near 7379, T 7251/7201",swing,MCX crude,daily,~7379,number not given,"7251, 7201",none,MCX crude daily,partly,none,medium
Packet_2026-12-19_04,Fcl6GMmxO2g,"Monday Market Prediction 21 Dec | Nifty, Bank Nifty | EU FTA & US-India Deal Impact","MCX gold sell below 124999, SL 127000, T 122000/117000 (transcript numbers)",swing,MCX gold,daily,< 124999,127000,"122000, 117000",none,MCX gold daily,yes,none,medium
Packet_2026-12-19_04,Fcl6GMmxO2g,"Monday Market Prediction 21 Dec | Nifty, Bank Nifty | EU FTA & US-India Deal Impact","Long meat processing, textile, pharma on US-India trade deal progress",investing,sector stocks,months,deal news,number not given,number not given,none,"news dates, sector index",no,none,low
Packet_2026-12-19_04,G09aX7_ATQA,"GOLD SILVER MARKET ALERT - MG Rao Analysis (Telugu)","Do not short gold/silver in hike cycle while central banks buy; buy minor dips long term",investing,"gold, silver",weekly,shallow dips after hike announcements,number not given,end of CB diversification cycle,CB gold buying high,"WGC CB purchases, gold prices, policy dates",partly,only minor corrections,low
Packet_2026-12-19_04,G09aX7_ATQA,"GOLD SILVER MARKET ALERT - MG Rao Analysis (Telugu)","When India CPI > 6% with high oil, avoid debt-heavy rate-sensitive stocks",macro,NSE rate-sensitive sectors,monthly,CPI print > 6.0%,n/a,CPI back below 4%,Brent elevated,"CPI monthly, sector indices, D/E",yes,none,medium
Packet_2026-12-19_04,HnMWM5hHXr4,"10 saal me 100 guna return! Ye Multibagger Stocks kaise bane?","Microcap (~Rs 100 cr mcap) with profit/sales CAGR >= 58-60% and reinvestment",investing,NSE/BSE microcaps,10 yrs,small mcap + growth >= 60%,number not given,growth falls well below 60%,large addressable market,"mcap, 3-5 yr profit CAGR",yes,"100x needs 60%+ CAGR (actual maths 58.5%)",medium
Packet_2026-12-19_04,HnMWM5hHXr4,"10 saal me 100 guna return! Ye Multibagger Stocks kaise bane?","Do not buy past 100-baggers expecting repeat",investing,NSE,10 yrs,n/a,n/a,book profit as growth slows,mcap now large,10-yr return history,partly,low repeat probability,medium
Packet_2026-12-19_04,TEc-DwZE1KI,"India's Next Big Investment Boom? Top Fund Managers Decode Markets, SIPs","Exclude stocks with low operating cash flow to EBITDA conversion",investing,NSE,annual,after filter,n/a,governance deteriorates,threshold number not given (test 50-80%),cash-flow statements,yes,none,medium
Packet_2026-12-19_04,TEc-DwZE1KI,"India's Next Big Investment Boom? Top Fund Managers Decode Markets, SIPs","Verify: 10-year rolling SIP XIRR rarely below 10%",investing,Nifty 50 TRI / MF NAVs,monthly SIP 10-yr windows,monthly SIP,n/a,10 yrs,worst-case windows,Nifty TRI monthly,yes,rarely below 10%,high
Packet_2026-12-19_04,TEc-DwZE1KI,"India's Next Big Investment Boom? Top Fund Managers Decode Markets, SIPs","Verify: 101 instances of 5%+ moves in 25 years",other,Nifty,unclear,n/a,n/a,n/a,daily vs episode unclear,Nifty daily,partly,101 instances,low
Packet_2026-12-19_04,Xmk3vLHwbEU,"7 Best Algo Trading Strategies (Backtests & Rules Included)","Close > 200-DMA and RSI(5) < 35 buy; exit RSI(5) > 50",swing,"S&P 500 (test Nifty, BankNifty, stocks)",daily,close > 200-DMA & RSI5 < 35,number not given,RSI5 > 50,regime filter,daily close,yes,"max DD 31% -> 14% with filter",high
Packet_2026-12-19_04,Xmk3vLHwbEU,"7 Best Algo Trading Strategies (Backtests & Rules Included)","Golden cross 50/200 long, death cross exit",positional,index,daily,SMA50 crosses above SMA200,death cross,SMA50 below SMA200,none,daily,yes,none,high
Packet_2026-12-19_04,Xmk3vLHwbEU,"7 Best Algo Trading Strategies (Backtests & Rules Included)","January rebalance 33% TQQQ / 67% BTAL",investing,US ETFs,annual,January,n/a,next January,none,"TQQQ, BTAL",yes,none,high
Packet_2026-12-19_04,Xmk3vLHwbEU,"7 Best Algo Trading Strategies (Backtests & Rules Included)","Month-end: hold gold if 12-month return of gold > 0 and 10-yr bond > 0, else cash",positional,"GLD/IEF (India: Gold BeES + G-sec index)",monthly,both 12m returns > 0,n/a,either <= 0 at month-end,none,monthly gold and bond index,yes,none,high
Packet_2026-12-19_04,Xmk3vLHwbEU,"7 Best Algo Trading Strategies (Backtests & Rules Included)","RSI(2) < 10 buy close; exit RSI(2) > 80",swing,index,daily,RSI2 < 10,number not given,RSI2 > 80,none,daily,yes,none,high
Packet_2026-12-19_04,Xmk3vLHwbEU,"7 Best Algo Trading Strategies (Backtests & Rules Included)","RSI(2) < 10 buy close; exit when close > previous day high (QS exit)",swing,index,daily,RSI2 < 10,number not given,close > prior high,none,daily OHLC,yes,none,high
Packet_2026-12-19_04,Xmk3vLHwbEU,"7 Best Algo Trading Strategies (Backtests & Rules Included)","Choppiness < 50 and RSI(2) < 20 buy close; exit close > prior close or after 5 days",swing,index,daily,CHOP < 50 & RSI2 < 20,5-day time stop,close > prior close,CHOP period not given,daily OHLC,yes,none,high
Packet_2026-12-19_04,Xmk3vLHwbEU,"7 Best Algo Trading Strategies (Backtests & Rules Included)","Turnaround Tuesday: Monday close < Friday low buy Monday close; exit close > prior high or after 4 days",swing,"S&P 500 (test Nifty, BankNifty)",daily,Mon close < Fri low,4-day time stop,close > prior high,Monday only,daily OHLC with weekday,yes,none,high
Packet_2026-12-19_04,YsWgWrpzdAM,"RR #149 - Professor Robert Novy-Marx: The Other Side of Value","Joint value + gross profitability (GP/Assets) rank, buy top combined, annual rebalance",investing,NSE 500,annual,top quintile combined rank,number not given,annual rebalance,exclude financials,"revenue, COGS, total assets, prices",yes,"removes value traps, higher return",high
Packet_2026-12-19_04,YsWgWrpzdAM,"RR #149 - Professor Robert Novy-Marx: The Other Side of Value","Exclude small-cap loss-making high-valuation stocks",investing,NSE small caps,annual,n/a (filter),n/a,n/a,small + operating loss + high P/B,"fundamentals, mcap",yes,worst-performing segment,high
Packet_2026-12-19_04,YsWgWrpzdAM,"RR #149 - Professor Robert Novy-Marx: The Other Side of Value","Earnings momentum: top-decile YoY quarterly EPS growth without price run-up, quarterly rebalance",positional,NSE 500,quarterly,"after results, top decile EPS growth, price momentum not top",number not given,quarterly rebalance,none,"quarterly EPS, prices",yes,outperforms price momentum,medium
Packet_2026-12-19_04,YsWgWrpzdAM,"RR #149 - Professor Robert Novy-Marx: The Other Side of Value","Reject composite models unless each signal has stand-alone edge",other,all,n/a,n/a,n/a,n/a,none,backtests,yes,none,high
Packet_2026-12-19_04,YsWgWrpzdAM,"RR #149 - Professor Robert Novy-Marx: The Other Side of Value","Do not time factor premiums using spreads",other,all,n/a,n/a,n/a,n/a,none,n/a,no,"6% premium 95% CI 1.5-10.5% over 100 yrs",medium
Packet_2026-12-19_04,ZDDt-jMLZrA,"Charts Of The Week | Swing Trading | Sunil Gurjar","VCP: near 52-week high, 10-session range < 3.5%, volume dry-up; buy close above range high, stop range low",swing,NSE stocks,daily,close > 10-day range high,range low,trailing swing low,"range < 3.5%, volume below 50-day avg",daily OHLCV,yes,first to break out on recovery,high
Packet_2026-12-19_04,ZDDt-jMLZrA,"Charts Of The Week | Swing Trading | Sunil Gurjar","Multi-year (4-8 yr) resistance + higher lows + lifetime-highest volume: buy above breakout candle high or retest",positional,NSE stocks,daily-weekly,> breakout candle high or retest,pre-breakout swing low,next major resistance / trailing,"volume = lifetime max (~30x normal, 186M vs 4-6M)",10+ yr daily OHLCV,yes,institutional accumulation,high
Packet_2026-12-19_04,ZDDt-jMLZrA,"Charts Of The Week | Swing Trading | Sunil Gurjar","HAL breakout above 5689 (ascending triangle, 2-yr resistance)",swing,HAL,daily,> 5689,number not given,number not given,2-3 weeks tightness,daily,yes,none,medium
Packet_2026-12-19_04,ZDDt-jMLZrA,"Charts Of The Week | Swing Trading | Sunil Gurjar","Nitin Spinners breakout above 755 after 2-week 3.5% range",swing,Nitin Spinners,daily,> 755,"consolidation low (~728-730, approximate)",number not given,3.5% range 2 weeks,daily,yes,none,medium
Packet_2026-12-19_04,ZDDt-jMLZrA,"Charts Of The Week | Swing Trading | Sunil Gurjar","Aurobindo Pharma flag breakout above 1945",swing,Aurobindo Pharma,daily,> 1945,flag swing low (number not given),number not given,pharma sector strength,daily,yes,none,medium
Packet_2026-12-19_04,ZDDt-jMLZrA,"Charts Of The Week | Swing Trading | Sunil Gurjar","Aegis Vopak breakout above 312 after V-recovery above 20 EMA",swing,Aegis Vopak (name may be wrong),daily,> 312,swing low (number not given),number not given,"above 20 EMA, 4-5 resistance tests",daily,yes,none,low
Packet_2026-12-19_04,ZDDt-jMLZrA,"Charts Of The Week | Swing Trading | Sunil Gurjar","Metropolis breakout above 635 after 4-5 month tight base",swing,Metropolis (name/level may be wrong),daily,> 635,number not given,number not given,4-yr setup,daily,yes,none,low
Packet_2026-12-19_04,a2zcKWS1A3I,"20 EMA High Low Strategy: 3 Rules Se -24K to +46K (1 Saal Ka Test)","Nifty 5-min EMA20(High)/EMA20(Low) band breakout with next-candle confirmation, body >= 50%, exit on close beyond opposite EMA",intraday,Nifty (BankNifty failed 2024),5-min,close of confirmation candle beyond band,opposite EMA line,"close beyond opposite EMA, no fixed target",body >= 50% of range,Nifty 5-min OHLC,yes,"-Rs 24K -> +Rs 46K in 1 year",high
Packet_2026-12-19_04,livemint-11797684736967,"Nifty stuck in 700-point range for 17 sessions: Breakout or breakdown next?","After >= 17-session ~700-pt range with ADX falling (47 -> ~30), trade daily close outside range",swing,"Nifty, any index/stock",daily,"close > 26150 long / < 25400 short",opposite boundary (number not given),number not given (test measured move),ADX falling from > 40 to < 30,"Nifty daily OHLC, ADX",yes,none,medium
Packet_2026-12-19_04,livemint-11797684736967,"Nifty stuck in 700-point range for 17 sessions: Breakout or breakdown next?","During index consolidation overweight relatively strong sectors, avoid weak",positional,NSE sector indices,daily-weekly,sector RS vs Nifty rising,number not given,number not given,Nifty in range,sector index daily,yes,none,medium
Packet_2026-12-19_04,et-136873033,"Weight loss drug boom sends these 5 pharma stocks surging up to 145% in 2026","Long generic pharma with GLP-1 exposure around semaglutide patent expiry",investing,NSE pharma,1-3 yrs,around patent expiry/launch,number not given,number not given,GLP-1 exposure,"patent dates, launch news, prices",partly,none,low
Packet_2026-12-19_04,et-136873341,"Nifty stuck in 25,000-26,100 range; consolidation may likely continue","No directional bets inside 25000-26100; long only on decisive close > 26100",positional,Nifty,daily-weekly,close > 26100,25450-25500,trailing swing lows or back into range,decisive close,Nifty daily/weekly,yes,none,high
Packet_2026-12-19_04,et-136873341,"Nifty stuck in 25,000-26,100 range; consolidation may likely continue","RRG rotation: hold sectors in Leading quadrant vs Nifty 500 (weekly), exit when Weakening",positional,NSE sector indices,weekly,enters Leading (RS-Ratio > 100 & RS-Momentum > 100),RS swing support (number not given),enters Weakening,standard RRG definition,weekly sector indices + Nifty 500,yes,none,medium
Packet_2026-12-19_04,et-136868443,"Gold set for second weekly fall as hawkish Fed keeps investors wary","Avoid/trim gold-silver longs when FedWatch hike probability > 80% with rising US10Y and DXY",macro,"gold, silver",daily-weekly,n/a (avoid),n/a,Fed pause/pivot,FedWatch > 80% + US10Y up + DXY up,"FedWatch history, US10Y, DXY, gold",partly,none,medium
Packet_2026-12-19_04,et-136870358,"Gold and Silver in 2026: From record highs to sharp corrections, what lies ahead in 2027?","Underweight silver vs gold in tightening + solar-thrifting phase (silver drawdown ~2x gold)",positional,MCX silver/gold,weekly,Fed hike guidance + substitution news,number not given,stabilisation (3-5 yr),after parabolic rally,"MCX gold/silver history, Fed dates",partly,"silver -64% vs gold -31% in 2026",medium
Packet_2026-12-19_04,et-136870358,"Gold and Silver in 2026: From record highs to sharp corrections, what lies ahead in 2027?","Stop bullion buying when jewellery demand collapses at highs; re-accumulate after >= 30% fall",positional,"gold, silver",monthly,after >= 30% fall,number not given,demand destruction at highs,jewellery demand data,"WGC demand, prices",partly,none,medium
Packet_2026-12-19_04,et-136870358,"Gold and Silver in 2026: From record highs to sharp corrections, what lies ahead in 2027?","Avoid bullion longs during Fed hike cycles with rising yields and strong USD",macro,"gold, silver",monthly,n/a,n/a,number not given,hike cycle,"Fed funds history, gold",yes,none,medium
Packet_2026-12-19_04,et-136868072,"Wall Street Week Ahead: Inflation data headlines holiday-shortened week as investors hope for Santa rally","Santa window: hold index for last 5 trading days of December + first 2 of January",swing,"S&P 500; test Nifty, Sensex, BankNifty, Midcap, Smallcap, stocks",daily,close before last 5 sessions of year,number not given,close of 2nd January session,none,index daily,yes,"avg +1.2% since 1950 (US)",high
Packet_2026-12-19_04,et-136868072,"Wall Street Week Ahead: Inflation data headlines holiday-shortened week as investors hope for Santa rally","If 7-session Santa window return is negative, reduce equity exposure for the new year",positional,index,annual,check at 2nd January close,n/a,number not given,window return < 0,"daily index, next-12-month returns",yes,bear market or lower prices follow,high
Packet_2026-12-19_04,et-136868072,"Wall Street Week Ahead: Inflation data headlines holiday-shortened week as investors hope for Santa rally","Reduce size / avoid breakouts in thin-volume holiday weeks",intraday,index,intraday,n/a,n/a,n/a,volume well below average,intraday volume by date,partly,higher false swings,medium
Packet_2026-12-19_04,et-136868463,"Stocks jump more than 1%; yen briefly strengthens after BOJ hike","Long broad index late December, exit early January",swing,"S&P 500, Nasdaq (test Nifty)",daily,late December,number not given,early January,selling pressure waning,daily index,yes,none,medium
Packet_2026-12-19_04,et-136868463,"Stocks jump more than 1%; yen briefly strengthens after BOJ hike","Long JPY on BOJ hike announcement",macro,USD/JPY,intraday-daily,on announcement,number not given,number not given (move may fade),hike,"USDJPY, BOJ dates",yes,initial yen strength,low
```

ALL VIDEOS DONE: 33
