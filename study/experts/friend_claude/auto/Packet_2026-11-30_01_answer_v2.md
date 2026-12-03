# Packet_2026-11-30_01 - Answer

Source: 29 videos, all GEMINI NOTES (no filtered transcripts in this packet). 'Gemini' below = the earlier AI summary; items it added that the notes do not support are flagged. 'number not given' = speaker gave no number.

### Video 1: The 'Breakfast' Trading Strategy | Ft. Amarlal Bhatia | Upsurge Club | -7ty8RhYIWc
Useful: YES

**A. Key points**
1. Intraday sector-momentum setup on the 5-min chart; stock selection 9:15-9:20 AM from NSE/broker sector heatmap.
2. Long: top gaining sector -> its top gaining stock. Short: top losing sector -> its top losing stock.
3. Entry 9:21 AM (start of 2nd 5-min candle), market order, no indicator (no RSI/MA).
4. Over-extension filter: if the stock is already up >5% in the first 5 min (9:15-9:20), skip it and take the sector's 2nd or 3rd gainer.
5. Long targets: Nifty positive -> target 1%, SL 1%. Nifty negative but going long -> target cut to 0.5% (notes do NOT say SL is also cut; Gemini's 0.5% SL is an assumption).
6. Short top loser when Nifty is negative: target 1%, SL 1%.
7. Round-number buffer: do not place target/SL exactly at round levels (e.g. 4600, 4700); place it Rs 1-2 before the round number.
8. Options variant: analysis and signal on the cash chart; buy current monthly-expiry ATM Call (long) / ATM Put (short); exit option when the cash-chart target or SL hits.
9. Up to 5x intraday margin used; execution window 9:21 AM to about 9:30-9:45 AM (this is when trades usually complete, not clearly a forced time exit).

**B. Rules**
- **R1.1 Breakfast long: top gainer stock of top gainer sector at 9:21**
  - Type: intraday | Market: NSE cash stocks | Timeframe: 5 min
  - Entry: 9:21 AM market buy of the top % gainer (9:15-9:20) inside the top gaining sector
  - Stop: 1% below entry when Nifty positive; when Nifty negative SL number not given (Gemini wrote 0.5% - unverified; test both 0.5% and 1%)
  - Exit: +1% if Nifty positive at 9:20; +0.5% if Nifty negative; if neither hit, time exit number not given (test 9:45 AM and 3:15 PM)
  - Conditions: Stock gain 9:15-9:20 must be <=5%, else use sector's 2nd/3rd gainer; Nifty sign = 9:20 price vs previous close; sector = NSE sectoral index (heatmap source not fixed)
  - Data needed: 1-min/5-min OHLC of all NSE F&O/cash stocks, sector index membership, Nifty previous close
  - Testable: yes | Claim: none given | Clarity: medium
- **R1.2 Breakfast short: top loser stock of top loser sector at 9:21 (Nifty negative)**
  - Type: intraday | Market: NSE cash stocks (MIS short) | Timeframe: 5 min
  - Entry: 9:21 AM market short of the top % loser inside the top losing sector, only when Nifty is negative
  - Stop: 1% above entry
  - Exit: -1% target (place Rs 1-2 before round number); time exit number not given
  - Conditions: Nifty negative at 9:20; a mirror -5% over-extension filter for shorts number not given (test it)
  - Data needed: Same as long rule
  - Testable: yes | Claim: none given | Clarity: medium
- **R1.3 Breakfast options variant: ATM monthly CE/PE driven by cash-chart signal**
  - Type: options | Market: NSE stock options | Timeframe: 5 min
  - Entry: When cash signal triggers at 9:21: buy current monthly-expiry ATM CE (long) or ATM PE (short)
  - Stop: Exit option when cash-chart SL level is hit
  - Exit: Exit option when cash-chart target (1% or 0.5%) is hit
  - Conditions: Same selection rules as cash; lot size and option liquidity must allow fill
  - Data needed: Intraday stock option prices (1-min), cash 1-min data
  - Testable: yes | Claim: none given | Clarity: high
- **R1.4 Round-number buffer for targets/stops**
  - Type: other | Market: Any (NSE stocks) | Timeframe: any
  - Entry: n/a
  - Stop: Place SL Rs 1-2 beyond/before round level (same logic)
  - Exit: Place target limit Rs 1-2 before nearest round number (e.g. 4598 instead of 4600)
  - Conditions: Only when target falls near a round integer (multiples of 100 in example); Rs value fixed regardless of price - better test as % of price
  - Data needed: Tick data or 1-min high/low
  - Testable: partly | Claim: none | Clarity: medium

**C. Forecasts to track**
- None.

**D. Comment**
New: fully mechanical 9:20 sector-momentum pick with a Nifty-sign target switch - cheap to backtest with 5-min data. Weakness: 'sector' definition (broker heatmap vs NSE indices) changes results; 1% SL on fresh opening movers is often hit by noise. Gemini's 0.5% SL and 9:30-9:45 exit are not clearly from the speaker.

---

### Video 2: (title not given) | (channel not given) | -EcsEA0GevM
Useful: PARTLY

**A. Key points**
1. Check 3 blocks: financials (revenue, net profit, operating cost), ratios (D/E, ROE, ROCE, EPS, P/E, P/B), shareholding (promoter, MF, FII).
2. Efficiency test: over 4-5 years net profit growing faster than revenue = cost control (example Cipla 2017-2021, profit about doubled).
3. Red flag: profit up only via cost cuts while revenue is flat vs peers = market-share loss (Asian Paints vs Berger example).
4. D/E < 1, the lower the better, falling year on year (Cipla 0.29 in 2017 -> 0.08 in 2021); falling total liabilities = green flag.
5. ROE must be clearly above bank FD rate (~6%); avoid ROE near 4%; compare ROE only within the same sector.
6. EPS trend over 4-5 years; EPS doubling = strong business.
7. Judge P/E and P/B vs sector P/E and P/B, not share price (IEX P/E ~90 = expensive vs Cipla P/E ~33).
8. Promoter holding stable/rising; continuous fall = red flag. FII and MF holding stable/rising = validation.
9. Techno-funda: fundamentals to select, 200 DMA on daily chart for low-risk entry.
10. Universe limited to Nifty 50, Nifty 100 or at most Midcap 50 to avoid micro-cap fraud and illiquidity.

**B. Rules**
- **R2.1 Techno-funda 200 DMA pullback entry**
  - Type: positional | Market: NSE Nifty 100 + Midcap 50 | Timeframe: daily
  - Entry: Buy fundamentally screened stock when price comes 'near' the 200 DMA (distance number not given; test touch and within 2%)
  - Stop: number not given
  - Exit: number not given
  - Conditions: Stock passes D/E<1, ROE>FD rate, EPS growth, promoter-stake screens below; universe Nifty 100 / Midcap 50
  - Data needed: Daily prices, annual/quarterly fundamentals (point-in-time), index membership history
  - Testable: partly | Claim: none | Clarity: medium
- **R2.2 Profit-faster-than-revenue efficiency screen**
  - Type: investing | Market: NSE large/mid caps | Timeframe: annual (4-5 yr)
  - Entry: Net profit growth over 4-5 yrs >=100% (doubled) AND net profit growth > revenue growth
  - Stop: number not given
  - Exit: number not given
  - Conditions: Same-sector comparison; revenue must still grow (see market-share flag)
  - Data needed: Annual P&L 5 yrs
  - Testable: partly | Claim: none | Clarity: medium
- **R2.3 D/E below 1 and falling**
  - Type: investing | Market: NSE stocks | Timeframe: annual
  - Entry: D/E < 1 and D/E lower than prior year (falling trend); total liabilities falling YoY
  - Stop: number not given
  - Exit: Exit trigger number not given
  - Conditions: Lower is better (example 0.29 -> 0.08)
  - Data needed: Balance sheets 4-5 yrs
  - Testable: yes | Claim: none | Clarity: high
- **R2.4 ROE above FD-rate floor, compared within sector**
  - Type: investing | Market: NSE stocks | Timeframe: annual
  - Entry: ROE clearly above bank FD rate ~6% and above sector peers; exact threshold number not given (Gemini's >10-15% is not from speaker)
  - Stop: number not given
  - Exit: number not given
  - Conditions: Avoid ROE ~4% or below FD rate
  - Data needed: Annual ROE, sector classification, FD rate
  - Testable: partly | Claim: none | Clarity: medium
- **R2.5 EPS doubled in 4-5 years**
  - Type: investing | Market: NSE stocks | Timeframe: annual
  - Entry: EPS(t) >= 2 x EPS(t-4 or t-5)
  - Stop: number not given
  - Exit: number not given
  - Conditions: Valuation reasonable vs sector P/E (threshold number not given)
  - Data needed: Annual EPS 5 yrs
  - Testable: yes | Claim: none | Clarity: high
- **R2.6 Valuation vs sector P/E and P/B**
  - Type: investing | Market: NSE stocks | Timeframe: quarterly
  - Entry: Prefer P/E and P/B at or below sector P/E and P/B (exact discount number not given)
  - Stop: number not given
  - Exit: number not given
  - Conditions: Example IEX P/E ~90 vs Cipla ~33
  - Data needed: Stock and sector P/E, P/B history
  - Testable: partly | Claim: none | Clarity: medium
- **R2.7 Promoter stake not falling; FII+MF stable or rising**
  - Type: investing | Market: NSE stocks | Timeframe: quarterly
  - Entry: Promoter holding not in continuous decline AND FII+MF holding stable/rising QoQ
  - Stop: number not given
  - Exit: Exit/avoid on continuous promoter decline (number of quarters number not given; test 3 consecutive declines)
  - Conditions: none
  - Data needed: Quarterly shareholding pattern history
  - Testable: yes | Claim: none | Clarity: medium
- **R2.8 Market-share loss warning**
  - Type: investing | Market: NSE stocks | Timeframe: annual
  - Entry: Avoid if profit rising but revenue flat while sector peers' revenue grows
  - Stop: number not given
  - Exit: Exit if revenue stays flat while peers grow (years number not given)
  - Conditions: Needs peer group definition
  - Data needed: Revenue of company and peers
  - Testable: partly | Claim: none | Clarity: low

**C. Forecasts to track**
- None.

**D. Comment**
New-ish: combining a simple quality screen with a 200 DMA pullback entry restricted to Nifty 100 / Midcap 50. Weakness: 'near 200 DMA', exit and stop are undefined; Gemini added an ROE >10-15% threshold the speaker never gave; Cipla/IEX are single examples, not rules.

---

### Video 3: Fundamental Analysis Kaise Kare | Fundamental Analysis Of Stocks | Share Market Baiscs For Beginners | Akash Prasad 03 | -QUfvtpgn18
Useful: PARTLY

**A. Key points**
1. Market cap = total shares x current price.
2. Buckets: Large > Rs 20,000 Cr; Mid Rs 5,000-20,000 Cr; Small Rs 1,000-5,000 Cr; Micro/penny < Rs 500 Cr (Rs 500-1,000 Cr not covered).
3. Risk/return rises from large -> mid -> small; micro cap = extreme risk of loss.
4. P/E = price / EPS, judge vs industry P/E (example stock 20 vs industry 10 = expensive unless growth justifies).
5. PEG <= 1.0 undervalued; PEG 2.0-3.0 overvalued.
6. Book value = total assets - total liabilities; P/B = price / book value per share; lower (near 1.0) preferred.
7. ROE and ROCE above 15-20% = healthy.
8. EPS = net profit / shares. Higher OPM better.
9. D/E <= 1.0 acceptable; 2, 3, 4+ = high risk.
10. High combined promoter+FII+DII holding = positive; high promoter pledge = major negative.
11. Liabilities rising every year while net profit falling = avoid/exit.

**B. Rules**
- **R3.1 Market-cap bucket classification**
  - Type: investing | Market: NSE/BSE stocks | Timeframe: n/a
  - Entry: Large > Rs 20,000 Cr, Mid 5,000-20,000 Cr, Small 1,000-5,000 Cr; avoid < Rs 500 Cr
  - Stop: number not given
  - Exit: number not given
  - Conditions: Speaker's cut-offs differ from SEBI/AMFI rank-based classes
  - Data needed: Market cap data
  - Testable: yes | Claim: risk/return rises down the cap scale | Clarity: medium
- **R3.2 PEG buy <=1, avoid >=2**
  - Type: investing | Market: NSE stocks | Timeframe: annual
  - Entry: PEG <= 1.0
  - Stop: number not given
  - Exit: PEG >= 2.0 (to 3.0)
  - Conditions: Growth rate basis (trailing vs forward) number not given
  - Data needed: P/E, EPS growth
  - Testable: yes | Claim: none | Clarity: high
- **R3.3 P/E not above industry P/E**
  - Type: investing | Market: NSE stocks | Timeframe: quarterly
  - Entry: Company P/E <= industry average P/E
  - Stop: number not given
  - Exit: Company P/E significantly above industry (example 20 vs 10; 'significant' number not given)
  - Conditions: Exception if superior future growth
  - Data needed: P/E, industry P/E
  - Testable: yes | Claim: none | Clarity: medium
- **R3.4 P/B close to 1**
  - Type: investing | Market: NSE stocks | Timeframe: quarterly
  - Entry: P/B near 1.0 (band number not given)
  - Stop: number not given
  - Exit: number not given
  - Conditions: none
  - Data needed: Book value per share, price
  - Testable: partly | Claim: none | Clarity: medium
- **R3.5 ROE and ROCE above 15-20%**
  - Type: investing | Market: NSE stocks | Timeframe: annual
  - Entry: ROE > 15% AND ROCE > 15% (stricter 20%)
  - Stop: number not given
  - Exit: ROE or ROCE drops below 15% (Gemini's exit, not stated by speaker)
  - Conditions: none
  - Data needed: Annual ROE, ROCE
  - Testable: yes | Claim: none | Clarity: high
- **R3.6 D/E at most 1**
  - Type: investing | Market: NSE stocks | Timeframe: annual
  - Entry: D/E <= 1.0
  - Stop: number not given
  - Exit: D/E > 1.0
  - Conditions: Exclude banks/NBFCs (D/E not meaningful)
  - Data needed: Balance sheet
  - Testable: yes | Claim: none | Clarity: high
- **R3.7 Promoter pledge avoidance**
  - Type: investing | Market: NSE stocks | Timeframe: quarterly
  - Entry: Promoter pledged shares = 0% or low (cut-off number not given)
  - Stop: number not given
  - Exit: Pledge rises significantly (number not given)
  - Conditions: none
  - Data needed: Quarterly pledge data
  - Testable: yes | Claim: none | Clarity: medium
- **R3.8 Liabilities up + profit down = exit**
  - Type: investing | Market: NSE stocks | Timeframe: annual
  - Entry: Do not enter
  - Stop: number not given
  - Exit: Exit when total liabilities rise YoY while net profit falls YoY (years number not given; test 2 consecutive)
  - Conditions: none
  - Data needed: Annual balance sheet and P&L
  - Testable: yes | Claim: none | Clarity: medium
- **R3.9 High combined promoter+FII+DII holding**
  - Type: investing | Market: NSE stocks | Timeframe: quarterly
  - Entry: Combined promoter+FII+DII holding 'high' (number not given)
  - Stop: number not given
  - Exit: Exit if it falls significantly (number not given)
  - Conditions: none
  - Data needed: Shareholding pattern
  - Testable: partly | Claim: none | Clarity: low

**C. Forecasts to track**
- None.

**D. Comment**
Textbook checklist, nothing unusual. Weakness: cap cut-offs do not match SEBI/AMFI rank method (top 100 large, 101-250 mid) and leave Rs 500-1,000 Cr unclassified; P/B near 1 with ROE >15-20% rarely co-exists (quality stocks trade at high P/B).

---

### Video 4: Rakesh Jhunjhunwala On Trader Vs Investor | NDTV Profit | -TNZcXjzPyg
Useful: PARTLY

**A. Key points**
1. Trading and investing are separate activities with different thinking and holding time.
2. Trading: follow broad market direction (do not try to predict every 5% move), know risk before entry, book loss when wrong.
3. Investing: conviction + patience, but exit once the thesis is clearly wrong; 'markets are always right'.
4. Return benchmark: safe assets 6-7% (money doubles in ~12 yrs); realistic equity target 18-21% CAGR (doubles in 3.5-4 yrs); getting 18-21% is 'super success'.

**B. Rules**
- **R4.1 Equity portfolio CAGR benchmark 18-21%**
  - Type: investing | Market: Indian equity | Timeframe: multi-year
  - Entry: Use 18-21% CAGR as the success bar for any equity strategy (vs 6-7% safe assets)
  - Stop: n/a
  - Exit: n/a
  - Conditions: Benchmark only
  - Data needed: Strategy equity curve
  - Testable: yes | Claim: 18-21% CAGR is realistic top-end | Clarity: high
- **R4.2 Trade with broad trend, risk fixed before entry**
  - Type: swing | Market: Indian equity | Timeframe: number not given
  - Entry: Enter only in direction of broad market trend (trend definition number not given)
  - Stop: Pre-defined affordable loss (number not given)
  - Exit: When trend reverses / invalidated (number not given)
  - Conditions: Do not target precise % moves
  - Data needed: Index prices
  - Testable: partly | Claim: none | Clarity: low

**C. Forecasts to track**
- None.

**D. Comment**
Math check: 18% doubles in ~4.2 yrs, 21% in ~3.6 yrs; 6% doubles in ~11.9 yrs, 7% in ~10.2 yrs - roughly right. Mostly philosophy; the useful item is the 18-21% CAGR bar to judge strategies. Borrowed-money advice skipped (generic).

---

### Video 5: Share Market का तूफ़ान | Rakesh Jhunjhunwala | Tycoons Of India | Dr Vivek Bindra | Dr. Vivek Bindra: Motivational Speaker | -VFjQijIMww
Useful: PARTLY

**A. Key points**
1. CLAIM: Rs 55,000 in 1985 -> Rs 45,000 Cr in 37 years at 62% CAGR (math inconsistent, see comment).
2. 1) Growth at least 2x market: Nifty/Sensex ~12% CAGR -> stock >24% CAGR, surviving 11-year cycles (Blue Star 27%, TVS Motor 25%, Pidilite 22%).
3. 2) Bet on leadership (MD/CEO), e.g. Lupin Rs 500 Cr -> Rs 44,000 Cr market cap.
4. 3) Market share >=50% (UB 55% beer, Asian Paints 59%, IndiGo 62%).
5. 4) Right price: buy low P/E (~1-10) during temporary strike/loss while top-line grows (Titan 2003 at Rs 3, P/E 1 - doubtful, notes may be wrong).
6. 5) Captive/regulated customers (Crisil: SEBI bond-rating mandate, 68% share).
7. 6) Promoter integrity check (DHFL, Satyam, Nirav Modi as failures).
8. 7) Strong free cash flow and cash reserves (Orient Cement, Nazara, IOC, ITC).
9. 8) 'Trimmurti' screen: promoter holding >=51%, consistent YoY revenue growth, ROCE >20%.
10. 9) Retail holding <10%, HNI/FII/DII/promoter dominant (>80-90%).
11. 10) Large order book vs revenue (BEL Rs 75,000 Cr, Ircon Rs 27,000 Cr, Tata Motors Rs 50,000 Cr).

**B. Rules**
- **R5.1 2x market growth compounder screen**
  - Type: investing | Market: NSE stocks | Timeframe: 11+ yrs
  - Entry: Stock (or EPS) CAGR >= 24% (2x Nifty ~12%) over >=11 yrs
  - Stop: number not given
  - Exit: number not given
  - Conditions: Must have lived through full market cycles
  - Data needed: Long price/EPS history
  - Testable: yes | Claim: 2x-market growers keep compounding | Clarity: medium
- **R5.2 Market share >=50% monopoly screen**
  - Type: investing | Market: Indian listed cos | Timeframe: annual
  - Entry: Market share >= 50% in core product
  - Stop: number not given
  - Exit: number not given
  - Conditions: none
  - Data needed: Industry market-share data (not in standard screeners)
  - Testable: partly | Claim: monopolies have higher margins | Clarity: medium
- **R5.3 Temporary-disruption low P/E buy**
  - Type: investing | Market: NSE stocks | Timeframe: event
  - Entry: Buy when P/E <= 10 due to temporary strike/loss while revenue still grows YoY
  - Stop: number not given
  - Exit: When P/E re-rates to industry average (Gemini's exit, not speaker's)
  - Conditions: Disruption must be temporary (judgement)
  - Data needed: P/E history, revenue, news of strikes
  - Testable: partly | Claim: Titan example 1000x (CLAIM, doubtful) | Clarity: low
- **R5.4 Trimmurti 3-factor screen**
  - Type: investing | Market: NSE stocks | Timeframe: annual
  - Entry: Promoter holding >= 51% AND revenue up every year (years number not given; test 5) AND ROCE > 20%
  - Stop: number not given
  - Exit: number not given
  - Conditions: none
  - Data needed: Shareholding, revenue history, ROCE
  - Testable: yes | Claim: RJ-style stock filter | Clarity: high
- **R5.5 Low retail, high institutional ownership**
  - Type: investing | Market: NSE stocks | Timeframe: quarterly
  - Entry: Retail (public individual) holding < 10% AND promoter+FII+DII+HNI > 80-90%
  - Stop: number not given
  - Exit: number not given
  - Conditions: Leaves few stocks; combine carefully
  - Data needed: Detailed shareholding pattern
  - Testable: yes | Claim: stable, upward price pressure | Clarity: medium
- **R5.6 High order book visibility**
  - Type: investing | Market: NSE capital goods/PSU/defence | Timeframe: quarterly
  - Entry: Order book / annual revenue 'large' (ratio number not given; test >= 3x)
  - Stop: number not given
  - Exit: number not given
  - Conditions: Execution capacity must exist
  - Data needed: Order book from results/presentations
  - Testable: partly | Claim: multi-year earnings visibility | Clarity: medium
- **R5.7 Free cash flow and cash reserves filter**
  - Type: investing | Market: NSE stocks | Timeframe: annual
  - Entry: Positive FCF with cash reserves (level number not given)
  - Stop: number not given
  - Exit: number not given
  - Conditions: none
  - Data needed: Cash-flow statements
  - Testable: partly | Claim: safer in downturns | Clarity: medium
- **R5.8 Promoter integrity / leadership filter**
  - Type: investing | Market: NSE stocks | Timeframe: event
  - Entry: Enter only with clean promoter record and strong MD/CEO
  - Stop: number not given
  - Exit: Exit on fraud/governance red flag
  - Conditions: Qualitative
  - Data needed: News, auditor remarks, SEBI orders
  - Testable: no | Claim: none | Clarity: low

**C. Forecasts to track**
- None.

**D. Comment**
Trimmurti (promoter >=51%, ROCE >20%, revenue growth every year) is the most testable piece. Weakness: CLAIM inconsistent - Rs 55,000 -> Rs 45,000 Cr in 37 yrs is ~54% CAGR (62% would give ~Rs 3 lakh Cr); Titan 'P/E 1 at Rs 3' looks wrong; examples are hindsight-picked winners.

---

### Video 6: Warren Buffett: All Great Stocks Have These Traits | The Long-Term Investor | -vq4NOCrskE
Useful: PARTLY

**A. Key points**
1. Moats built fast in booming industries (operating-system software) can be lost just as fast.
2. Habit-based consumer moats (See's, Coca-Cola, Snickers, Wrigley's) take decades to build and are hard to displace over 10-30 yrs.
3. A stock = fractional business ownership, not a chart or split/dividend rumour.
4. Temperament and circle of competence matter more than IQ; inversion (study how smart people fail) to avoid traps.

**B. Rules**
- **R6.1 Prefer slow-built habit moats over fast tech moats**
  - Type: investing | Market: Global/India equity | Timeframe: 10+ yrs
  - Entry: Prefer category leaders in daily-habit consumer products
  - Stop: number not given
  - Exit: Exit when habits change / moat breaks (number not given)
  - Conditions: Qualitative
  - Data needed: Sector classification; long-run returns (proxy: FMCG leaders vs IT leaders)
  - Testable: no | Claim: habit moats last 10-30 yrs | Clarity: low
- **R6.2 Inversion checklist**
  - Type: investing | Market: Any | Timeframe: n/a
  - Entry: List failure causes (leverage, crowd-following, outside competence) and reject ideas that hit them
  - Stop: n/a
  - Exit: n/a
  - Conditions: Qualitative
  - Data needed: none
  - Testable: no | Claim: none | Clarity: low

**C. Forecasts to track**
- None.

**D. Comment**
Only qualitative principles, no numbers. The 'fast moat = fragile moat' idea is useful as a portfolio filter but cannot be backtested directly.

---

### Video 7: How to Find a Multibagger Stock? | Invest Mindset | 01cBibuJijo
Useful: PARTLY

**A. Key points**
1. When large caps are overvalued after a recovery, search small/mid caps not covered by analysts.
2. Example candidate: 8 years continuous sales growth (~40% YoY), sales held up in 2008 crash, available at P/E 8.
3. Flat net profit is OK if operating profit is steady and profits are reinvested in fixed assets (plant & machinery) = future capacity.
4. Margin protection via fixed-price/futures contracts for raw materials; plants in cheap raw-material hubs (Vietnam coffee) = scale moat.
5. Exit (Peter Lynch): when the stock appears in mainstream media as a 'hot stock to buy now'; example P/E re-rating 8x -> 26x.

**B. Rules**
- **R7.1 Long sales-growth record + single-digit P/E**
  - Type: investing | Market: NSE small/mid caps | Timeframe: annual
  - Entry: Sales up every year for 8 yrs (5-8 acceptable) AND P/E < 10 (example 8)
  - Stop: number not given
  - Exit: When P/E re-rates (example 8x -> 26x; trigger number not given) or growth stops
  - Conditions: Sales must not fall in crash years (e.g. 2008); growth rate threshold number not given (example 40%)
  - Data needed: 10 yrs annual sales, P/E history
  - Testable: yes | Claim: multibagger candidates | Clarity: medium
- **R7.2 Operating profit growth + fixed asset build-up**
  - Type: investing | Market: NSE stocks | Timeframe: annual
  - Entry: Operating profit growing AND gross fixed assets rising YoY
  - Stop: number not given
  - Exit: number not given
  - Conditions: Net profit may be flat
  - Data needed: P&L, balance sheet
  - Testable: yes | Claim: capacity drives future revenue | Clarity: medium
- **R7.3 Media-hype exit**
  - Type: investing | Market: Any | Timeframe: event
  - Entry: n/a
  - Stop: n/a
  - Exit: Sell when stock is promoted in mainstream media as a hot buy after a multi-fold rise
  - Conditions: Proxy: news count / Google Trends spike
  - Data needed: News archive
  - Testable: partly | Claim: valuation peaks at popularity | Clarity: low
- **R7.4 Raw-material hedging / sourcing moat preference**
  - Type: investing | Market: Manufacturers | Timeframe: n/a
  - Entry: Prefer firms with fixed raw-material contracts and plants near cheap raw material
  - Stop: number not given
  - Exit: number not given
  - Conditions: Qualitative
  - Data needed: Annual reports
  - Testable: no | Claim: none | Clarity: low

**C. Forecasts to track**
- None.

**D. Comment**
Useful combo: long unbroken sales record + P/E <10 + capex build-up. Weakness: one hindsight example; growth threshold not given (Gemini wrote 15-40%); media-hype exit hard to define.

---

### Video 8: Warren Buffett’s Essential Advice for Stock Investors (3 Key Principles) | Michael Jay - Value Investing | 0afw5cyv3Dc
Useful: PARTLY

**A. Key points**
1. Buffett (1995 AGM): book value / P/B matters little for great businesses; best = high return on capital employed with little capital needed.
2. Graham net-net: (cash + receivables due within 1 yr + discounted inventory) - total liabilities; price below this = deep-value 'cigar butt' (works best with small capital).
3. Mr. Market (Intelligent Investor ch. 8): over 5 years a +50% rise from low and a -33% fall from high are normal; do not sell from fear.
4. Margin of safety (ch. 20): buy well below estimated intrinsic value.
5. Business risk = 3 questions: debt/capital structure, management alignment, durable moat.

**B. Rules**
- **R8.1 Graham net-net screen**
  - Type: investing | Market: NSE/BSE stocks | Timeframe: annual/quarterly
  - Entry: Market cap < current assets - total liabilities (discount size number not given; Graham's classic 2/3 of NCAV is not stated in notes)
  - Stop: Thesis break / fundamentals worsen
  - Exit: Price >= NCAV (exit level number not given in video; Gemini's choice)
  - Conditions: Small capital works best; many value traps
  - Data needed: Balance sheet current assets, total liabilities, market cap
  - Testable: yes | Claim: cigar-butt profits | Clarity: high
- **R8.2 High ROCE, low capital need compounder**
  - Type: investing | Market: Any | Timeframe: annual
  - Entry: Consistently high ROCE with low capital employed (threshold number not given)
  - Stop: number not given
  - Exit: Moat lost / ROCE collapse
  - Conditions: Ignore P/B
  - Data needed: ROCE history, capital employed
  - Testable: partly | Claim: none | Clarity: medium
- **R8.3 Normal drawdown tolerance (+50% / -33% in 5 yrs)**
  - Type: investing | Market: Any | Timeframe: 5 yrs
  - Entry: Buy when price falls below intrinsic value in pessimism
  - Stop: Do not sell on a market-wide fall up to ~33% if thesis intact
  - Exit: Sell only when price far above intrinsic value
  - Conditions: none
  - Data needed: Price history
  - Testable: partly | Claim: 50% up / 33% down within 5 yrs is normal (CLAIM) | Clarity: medium
- **R8.4 Business risk triad**
  - Type: investing | Market: Any | Timeframe: n/a
  - Entry: Low debt, aligned management, durable moat, price below intrinsic value
  - Stop: number not given
  - Exit: Moat lost or heavy debt taken
  - Conditions: Qualitative
  - Data needed: Annual reports
  - Testable: no | Claim: none | Clarity: low

**C. Forecasts to track**
- None.

**D. Comment**
Net-net is the clearly testable item. Weakness: very few Indian net-nets exist and most are illiquid value traps; the 50%/33% figures are Graham's expectations, not a trading rule.

---

### Video 9: How to Find Small Cap Multibagger Stocks in 2026 | Trade X Dhiman | 0r7sQLfOt_U
Useful: YES

**A. Key points**
1. TickerTape free screener for Indian small caps.
2. Filters: market cap < Rs 5,000 Cr; P/E < 50; ROCE > 15%; 5-yr revenue growth > 25%; 5-yr EBITDA growth > 20%; 1-yr price return > 30%.
3. P/E < 50 avoids very expensive names (P/E 100-150).
4. Small caps (< Rs 5,000 Cr) claimed to offer 10x-100x potential with higher volatility.
5. Hold 5-10 years; screen cut ~6,000 stocks to ~63, then do fundamental, technical and business-model review.

**B. Rules**
- **R9.1 TickerTape 6-filter small-cap screen**
  - Type: investing | Market: NSE/BSE small caps | Timeframe: annual rebalance (hold 5-10 yrs)
  - Entry: Mcap < Rs 5,000 Cr AND P/E < 50 AND ROCE > 15% AND 5Y revenue CAGR > 25% AND 5Y EBITDA CAGR > 20% AND 1Y return > 30%; then manual review
  - Stop: number not given
  - Exit: Hold 5-10 yrs; exit rule number not given
  - Conditions: Growth fields = 5-yr CAGR (assumed, TickerTape definition)
  - Data needed: Point-in-time market cap, P/E, ROCE, 5Y revenue/EBITDA, 1Y return
  - Testable: yes | Claim: 10x-100x potential in small caps; ~6,000 -> ~63 stocks | Clarity: high

**C. Forecasts to track**
- None.

**D. Comment**
Fully numeric screen - easy to backtest with point-in-time data (annual rebalance). Weakness: 1-yr return >30% buys after a run-up; no exit/stop; use point-in-time fundamentals to avoid look-ahead bias.

---

### Video 10: Will Solar Industry be the next Sunrise Sector? 🌞🔋 | SOIC | 0vcpmbL_BLs
Useful: YES

**A. Key points**
1. Value chain: polysilicon -> ingot -> wafer -> cell -> module. Module = simple assembly; cell capex ~Rs 900 Cr/GW vs ~Rs 275 Cr/GW for modules.
2. DCR (PM-Kusum, PM Surya Ghar): domestic cells ~16 c/W vs Chinese imports ~4 c/W -> cell makers 40-50% EBITDA margin vs 11-13% for module-only makers (temporary).
3. Protection: BCD 25% on cells, 40% on modules, 10% on solar glass (from Sept); ALMM restricts Chinese supply in govt/utility orders; DCR rising 40% -> 55%.
4. US anti-dumping duty 55% on Chinese cells/modules + Xinjiang import ban -> 50-60 GW/yr export opportunity for top Indian players (Waaree, Premier).
5. Power-heavy manufacturers adding captive solar (GPIL, Neuland, Laurus) see 7-8% QoQ EBITDA margin expansion (unclear if % or percentage points) and sell surplus power on IEX.
6. Technology risk: Mono-PERC -> TOPCon -> HJT -> IBC -> Tandem; laggards face margin collapse.
7. Over-supply: module capacity 100-120 GW by 2028 vs domestic demand ~58-60 GW; strong profits for 12-18 months, glut risk in 2-3 yrs if exports soften.

**B. Rules**
- **R10.1 Prefer cell-integrated solar makers over module-only**
  - Type: investing | Market: NSE solar stocks | Timeframe: quarterly
  - Entry: Buy makers with operating or funded cell (and ingot/wafer) capacity (minimum GW number not given; Gemini's >2 GW not from notes)
  - Stop: number not given
  - Exit: Exit if company stays module-only into a supply glut
  - Conditions: Margin gap 40-50% vs 11-13% depends on DCR
  - Data needed: Capacity data, segment margins
  - Testable: partly | Claim: cells earn 40-50% EBITDA vs 11-13% modules | Clarity: medium
- **R10.2 Policy-protection exit trigger**
  - Type: investing | Market: NSE solar stocks | Timeframe: event
  - Entry: Hold domestic solar leaders while BCD 25/40%, ALMM and DCR 40-55% stay in force
  - Stop: number not given
  - Exit: Exit on cut in BCD, ALMM removal or DCR dilution
  - Conditions: Event study possible on past duty/ALMM changes
  - Data needed: Policy announcement dates, prices
  - Testable: partly | Claim: protection drives margins | Clarity: medium
- **R10.3 Captive solar margin catalyst**
  - Type: investing | Market: NSE power-intensive manufacturers | Timeframe: quarterly
  - Entry: Buy on commissioning of captive solar plant
  - Stop: number not given
  - Exit: Exit if margin expansion missing (time window number not given; Gemini's 2-4 quarters invented)
  - Conditions: Power cost large share of opex
  - Data needed: Project announcements, quarterly EBITDA margin
  - Testable: yes | Claim: 7-8% QoQ EBITDA margin expansion (CLAIM) | Clarity: medium
- **R10.4 Avoid cell-technology laggards**
  - Type: investing | Market: NSE solar cell makers | Timeframe: annual
  - Entry: Prefer makers with capex in TOPCon/HJT; avoid Mono-PERC-only
  - Stop: number not given
  - Exit: Exit if no tech upgrade while peers upgrade
  - Conditions: Qualitative
  - Data needed: Company technology disclosures
  - Testable: no | Claim: laggards face margin collapse | Clarity: low

**C. Forecasts to track**
- Indian module capacity reaches 100-120 GW by 2028 vs domestic demand ~58-60 GW (check 2028).
- Solar manufacturer profitability strong for next 12-18 months from video date (video date not given; check ~mid-2027 if recent).
- Over-supply risk in 2-3 yrs if exports soften (check 2028-2029).
- DCR requirement rises from 40% to 55% (date number not given).
- Indian export opportunity 50-60 GW/yr to US due to 55% anti-dumping duty on China.

**D. Comment**
Good theme work with checkable numbers. Weakness: cell makers' 40-50% margins rest on a policy price gap (16 vs 4 c/W) that can vanish; '7-8% QoQ margin expansion' is ambiguous (% vs percentage points); Gemini added thresholds (>2 GW, 2-4 quarters) not in notes.

---

### Video 11: Swing Trading ADVANCE EMA Indicator Strategy For Regular Income | Share Market strategies | Neeraj joshi | 10SwCXmeTyE
Useful: YES

**A. Key points**
1. Timeframe 4H or 1D; below 4H too many false signals, weekly/monthly too slow.
2. Heikin Ashi candles to cut noise.
3. Filters: 50 EMA, RSI (>50 buy, <50 sell), volume above Volume MA.
4. Long: green HA candle closes above 50 EMA, volume > Volume MA, RSI > 50; enter next candle when price breaks the breakout candle's high/close.
5. Long SL: just below breakout candle low or nearest swing low.
6. Long exit: after entry swap 50 EMA for 20 EMA; full exit on a close below 20 EMA or RSI < 50.
7. Short: mirror (red HA close below 50 EMA, volume > MA, RSI < 50, entry below breakdown candle low; SL above its high/swing high; exit on close above 20 EMA).
8. Skip tiny breakout candles without volume; wait for volume expansion.

**B. Rules**
- **R11.1 HA 50 EMA breakout long + RSI>50 + volume > Volume MA**
  - Type: swing | Market: NSE stocks/indices | Timeframe: 4H or daily
  - Entry: HA green candle closes above 50 EMA, volume > Volume MA, RSI > 50; buy next candle when price trades above breakout candle high
  - Stop: Below breakout candle low or nearest swing low (buffer number not given)
  - Exit: First of: close below 20 EMA, or RSI < 50
  - Conditions: RSI period number not given (default 14); Volume MA period number not given (default 20); use real OHLC for fills
  - Data needed: 4H/daily OHLCV
  - Testable: yes | Claim: regular income (no stats) | Clarity: high
- **R11.2 HA 50 EMA breakdown short + RSI<50 + volume > Volume MA**
  - Type: swing | Market: NSE F&O stocks/indices (futures for shorts) | Timeframe: 4H or daily
  - Entry: HA red candle closes below 50 EMA, volume > Volume MA, RSI < 50; short when price trades below breakdown candle low
  - Stop: Above breakdown candle high or nearest swing high
  - Exit: Close above 20 EMA
  - Conditions: Same as long
  - Data needed: 4H/daily OHLCV
  - Testable: yes | Claim: none | Clarity: high
- **R11.3 Tiny low-volume breakout filter**
  - Type: swing | Market: NSE stocks | Timeframe: 4H or daily
  - Entry: Skip signal if breakout candle is small and volume not expanded ('small' number not given; test body < 0.5 x ATR)
  - Stop: as base
  - Exit: as base
  - Conditions: Add-on filter to the two rules above
  - Data needed: OHLCV
  - Testable: partly | Claim: fewer reversals | Clarity: medium

**C. Forecasts to track**
- None.

**D. Comment**
Clean, mechanical trend-entry with separate exit MA (20 EMA) - easy to code. Weakness: HA prices are synthetic, so entries/stops must be tested on real OHLC; RSI/volume-MA periods and SL buffer not given.

---

### Video 12: How to find a PSX Multibagger in 15 minutes | Youngs Capital | 14Juip7OXFM
Useful: YES

**A. Key points**
1. 14 fundamental rules for Pakistan Stock Exchange (PSX); most apply to any market.
2. Choose sectors in favour with macro/policy (cement, auto, fertilizer in expansion); avoid dying sectors (IPPs with contracts cancelled, Modarabas, insurance).
3. Revenue rising continuously over the last 2-3 annual results.
4. Gross margin > 40% (Buffett) and net margin well above peers (Mari Petroleum net margin 38%).
5. Management track record (Lucky, FGI, Attock, Lexson good; Dewan group weak/manipulated).
6. Free float 20-50% (max 60%) for non-holding companies; avoid float > 90% / promoters < 5-10%; holding cos (Hubco, Engro) exempt.
7. Long-term debt near zero; short-term debt for working capital OK.
8. EPS positive and rising, or a negative-to-positive turnaround.
9. Brands that absorb levies (Haval absorbed 1% environmental levy) last longer.
10. Export/port advantage (south-based cement near sea port).
11. Moat: market share > 80% (Honda Atlas bikes) or monopoly/duopoly (PABC cans, fertilizer oligopoly).
12. High-P/E growers (Ghandhara P/E 73 vs sector 10-12): use PEG = P/E / EPS growth; PEG < 1 = undervalued.
13. FCF turning positive -> debt and finance cost fall -> stock can double (DOL, Thatta Cement).
14. TAM runway: per-capita use far below global (cars 126 vs 350 per 1,000; chicken 6 kg vs 18 kg).
15. Asset-light/opex businesses: look at ROE (example > 100%); asset-heavy capex (textiles): look at book value.

**B. Rules**
- **R12.1 Revenue up each of last 2-3 years**
  - Type: investing | Market: PSX (transferable to NSE) | Timeframe: annual
  - Entry: Revenue higher than prior year for each of last 2-3 yrs
  - Stop: number not given
  - Exit: Exit if revenue flat/negative (Gemini)
  - Conditions: none
  - Data needed: Annual revenue
  - Testable: yes | Claim: none | Clarity: high
- **R12.2 Gross margin > 40% or well above peers**
  - Type: investing | Market: PSX/NSE | Timeframe: annual
  - Entry: Gross margin > 40% OR clearly above sector average
  - Stop: number not given
  - Exit: Gross margin falls below sector average (Gemini)
  - Conditions: none
  - Data needed: Gross margin, peer data
  - Testable: yes | Claim: Buffett-style quality | Clarity: high
- **R12.3 Free float 20-50% (max 60%)**
  - Type: investing | Market: PSX/NSE non-holding cos | Timeframe: quarterly
  - Entry: Free float between 20% and 50% (allow up to 60%); avoid float > 90% / promoter < 5-10%
  - Stop: number not given
  - Exit: number not given
  - Conditions: Holding companies exempt
  - Data needed: Shareholding pattern
  - Testable: yes | Claim: promoter skin in game | Clarity: high
- **R12.4 Long-term debt near zero**
  - Type: investing | Market: PSX/NSE | Timeframe: annual
  - Entry: Long-term debt minimal/zero (ratio number not given; test LT debt/equity < 0.1)
  - Stop: number not given
  - Exit: LT debt rises heavily (number not given)
  - Conditions: Short-term working-capital debt allowed
  - Data needed: Balance sheet debt split
  - Testable: yes | Claim: none | Clarity: medium
- **R12.5 EPS rising or turning positive**
  - Type: investing | Market: PSX/NSE | Timeframe: annual
  - Entry: EPS > 0 and rising YoY, OR EPS turns from negative to positive
  - Stop: number not given
  - Exit: number not given
  - Conditions: none
  - Data needed: EPS history
  - Testable: yes | Claim: none | Clarity: high
- **R12.6 High P/E allowed if PEG < 1**
  - Type: investing | Market: PSX/NSE growth stocks | Timeframe: annual
  - Entry: If P/E > sector average, buy only when PEG = P/E / EPS growth % < 1.0
  - Stop: number not given
  - Exit: PEG > 1 (Gemini's exit)
  - Conditions: Example Ghandhara P/E 73 vs sector 10-12
  - Data needed: P/E, EPS growth
  - Testable: yes | Claim: none | Clarity: high
- **R12.7 FCF turns positive catalyst**
  - Type: investing | Market: PSX/NSE | Timeframe: annual
  - Entry: Buy when free cash flow turns from negative to positive
  - Stop: number not given
  - Exit: FCF goes back negative persistently (Gemini)
  - Conditions: none
  - Data needed: Cash-flow statements
  - Testable: yes | Claim: stock can double as debt falls (DOL, Thatta Cement) | Clarity: high
- **R12.8 Market share > 80% or mono/duopoly**
  - Type: investing | Market: PSX/NSE | Timeframe: annual
  - Entry: Market share > 80% or single/duopoly supplier
  - Stop: number not given
  - Exit: Strong new competitor breaks share
  - Conditions: none
  - Data needed: Industry share data
  - Testable: partly | Claim: multi-year pricing power | Clarity: medium
- **R12.9 Low-penetration TAM runway**
  - Type: investing | Market: PSX/NSE consumer sectors | Timeframe: multi-year
  - Entry: Sector per-capita use well below global (examples ~33-36% of global; Gemini's '<50%' threshold is derived)
  - Stop: number not given
  - Exit: Saturation (number not given)
  - Conditions: Examples cars 126 vs 350 per 1,000; chicken 6 vs 18 kg
  - Data needed: Per-capita consumption data
  - Testable: partly | Claim: none | Clarity: medium
- **R12.10 Asset-light ROE vs asset-heavy book value**
  - Type: investing | Market: PSX/NSE | Timeframe: annual
  - Entry: Asset-light: very high ROE (example > 100%); asset-heavy: price vs book value / asset backing
  - Stop: number not given
  - Exit: ROE collapse / asset quality drop
  - Conditions: Classification asset-light vs heavy needed
  - Data needed: ROE, book value, fixed assets/sales
  - Testable: partly | Claim: none | Clarity: medium
- **R12.11 In-favour sector filter**
  - Type: investing | Market: PSX/NSE | Timeframe: macro
  - Entry: Pick leaders in sectors helped by policy/expansion; avoid policy-hit sectors
  - Stop: number not given
  - Exit: Exit on adverse policy (contract cancellations)
  - Conditions: Qualitative
  - Data needed: Policy news
  - Testable: no | Claim: none | Clarity: low

**C. Forecasts to track**
- None.

**D. Comment**
Rich checklist; 'FCF turning positive' and 'free float 20-50%' are less common, testable filters. Weakness: Pakistan examples only; several exits (PEG >1, float >60%, revenue flat) were added by Gemini, not the speaker.

---

### Video 13: Expert Swing Trading Strategies in Hindi with 90% accuracy 🔥 | CryptoVel | 1YfnWvrPDxg
Useful: YES

**A. Key points**
1. 21 EMA used because a month has ~20-22 trading days -> 21 EMA = monthly average.
2. Money management: divide capital into at least 30 trades; risk 2% to 3.33% per trade (30 straight losses to wipe out).
3. Position size = risk amount / |entry - SL|; use leverage (1x-3x) only if that size exceeds balance (examples: $20 risk on $1,000; Rs 333 on Rs 10,000).
4. Long: close above 21 EMA, then a red pullback candle not closing below 21 EMA; enter when its high breaks within the next 2-3 candles.
5. Short: mirror with a green pullback candle below 21 EMA; enter on break of its low within 2-3 candles.
6. Exits: book 30-50% at 1:1 (T1); rest to 1:2 (T2) or trail on higher-lows/lower-highs.
7. CLAIM (title): 90% accuracy - no test shown.

**B. Rules**
- **R13.1 30-slot risk position sizing**
  - Type: other | Market: Crypto futures / stocks | Timeframe: any
  - Entry: Qty = (capital x risk%) / |entry - SL|, risk% = 2% to 3.33% (capital/30)
  - Stop: Fixed money risk per trade
  - Exit: Per strategy
  - Conditions: Leverage 1x-3x only if computed size > balance
  - Data needed: Account equity, entry/SL
  - Testable: yes | Claim: survive 30 consecutive losses | Clarity: high
- **R13.2 21 EMA pullback long**
  - Type: swing | Market: Crypto / NSE stocks | Timeframe: number not given
  - Entry: After close above 21 EMA, a red pullback candle forms without closing below 21 EMA; buy when its high is broken within next 2-3 candles
  - Stop: Below pullback candle low (alternatives: below 21 EMA / swing low)
  - Exit: 30-50% at 1R, rest at 2R or trail higher-lows
  - Conditions: Signal expires after 3 candles; timeframe number not given
  - Data needed: OHLC
  - Testable: yes | Claim: 90% accuracy (CLAIM) | Clarity: medium
- **R13.3 21 EMA pullback short**
  - Type: swing | Market: Crypto / NSE F&O | Timeframe: number not given
  - Entry: After close below 21 EMA, green pullback candle stays below 21 EMA; short on break of its low within 2-3 candles
  - Stop: Above pullback candle high (or 21 EMA / swing high)
  - Exit: 30-50% at 1R, rest at 2R or trail lower-highs
  - Conditions: Same
  - Data needed: OHLC
  - Testable: yes | Claim: 90% accuracy (CLAIM) | Clarity: medium
- **R13.4 Swing-structure trailing stop after 1R**
  - Type: swing | Market: Any | Timeframe: same as entry TF
  - Entry: Existing trade that has reached 1R
  - Stop: Trail to latest higher-low (long) / lower-high (short)
  - Exit: Exit on candle close beyond the latest swing point
  - Conditions: Swing point definition number not given (test 2-bar fractal)
  - Data needed: OHLC
  - Testable: yes | Claim: none | Clarity: medium

**C. Forecasts to track**
- None.

**D. Comment**
Position-sizing formula and 21 EMA pullback are clear and codeable. Weakness: 2-3.33% risk per trade is aggressive (10 losses = -20% to -30%); '90% accuracy' is unsupported; timeframe and ranges (2-3 candles, 30-50%) must be fixed to single values for testing.

---

### Video 14: One Up on Wall Street | Chapter 1 | The Making of a Stockpicker | Everything Books | 1l3OEha70og
Useful: PARTLY

**A. Key points**
1. Lynch bought Flying Tiger at $7 in college; became his first 5-bagger (CLAIM).
2. Individuals see ground reality (crowded stores, repeat purchases - Dunkin' Donuts, L'eggs, The Limited) before analysts.
3. Avoid businesses depending on a fragile chain of events (Maine Sugar failed when farmers were slow to adopt).
4. Business logic beats academic quant models / efficient-market theory.
5. Prefer simple familiar expanding businesses over trendy complex tech.

**B. Rules**
- **R14.1 Avoid fragile chain-of-events stories**
  - Type: investing | Market: Any | Timeframe: n/a
  - Entry: Reject if success needs several uncertain third-party steps
  - Stop: number not given
  - Exit: Exit if thesis depends on such a chain
  - Conditions: Qualitative
  - Data needed: none
  - Testable: no | Claim: none | Clarity: low
- **R14.2 Simple familiar growers over complex tech**
  - Type: investing | Market: Any | Timeframe: n/a
  - Entry: Buy simple B2C businesses quietly expanding stores/earnings
  - Stop: number not given
  - Exit: number not given
  - Conditions: Qualitative
  - Data needed: Store count, earnings
  - Testable: no | Claim: none | Clarity: low

**C. Forecasts to track**
- None.

**D. Comment**
Book chapter, qualitative only. The 'fragile chain of events' red flag is a useful idea-filter but cannot be backtested.

---

### Video 15: Top 5 Strategies on When to Buy Sell Stocks | CA Rachana Ranade | CA Rachana Phadke Ranade | 1wDAhDZUP3k
Useful: YES

**A. Key points**
1. Morning Star: big red, doji, big green; enter when 3rd candle engulfs/closes above 1st; SL = doji's lowest wick.
2. Evening Star: big green, doji, big red; short (futures) when 3rd engulfs/closes below 1st; SL = doji's highest wick.
3. Head & Shoulders: short on neckline break; target = head-to-neckline height projected down; SL = right-shoulder peak.
4. Inverse H&S: long on neckline break; target = neckline-to-head height projected up; SL = right-shoulder low.
5. Pivot Points Standard, type 'Fibonacci' (TradingView): price respects P, breaks R1 on strong volume -> buy; partial at R2; hold to R3 if volume stays high.
6. RSI levels set 60/40: buy when RSI crosses above 60; exit when RSI reaches 80.
7. Triple confluence: RSI > 60 + volume highest of last 5 sessions + price above P and breaking R1; exit at RSI 80.

**B. Rules**
- **R15.1 Morning Star reversal long**
  - Type: swing | Market: NSE stocks | Timeframe: number not given (daily implied)
  - Entry: After a decline: big red, doji, big green; buy when 3rd candle engulfs or closes above 1st candle
  - Stop: Doji's lowest wick
  - Exit: Next resistance (number not given)
  - Conditions: 'Big' and 'doji' need numeric definition (number not given; test doji body < 10% of range)
  - Data needed: OHLC
  - Testable: yes | Claim: none | Clarity: medium
- **R15.2 Evening Star reversal short**
  - Type: swing | Market: NSE F&O futures | Timeframe: number not given (daily implied)
  - Entry: After an uptrend: big green, doji, big red; short when 3rd engulfs or closes below 1st
  - Stop: Doji's highest wick
  - Exit: number not given
  - Conditions: Same definitions issue
  - Data needed: OHLC
  - Testable: yes | Claim: none | Clarity: medium
- **R15.3 Head & Shoulders neckline breakdown short**
  - Type: swing | Market: NSE F&O futures | Timeframe: number not given
  - Entry: Short on neckline break after LS-H-RS (shoulders roughly equal height)
  - Stop: Right shoulder peak
  - Exit: Target = neckline break price - (head - neckline)
  - Conditions: Pattern detection rules needed
  - Data needed: OHLC
  - Testable: partly | Claim: none | Clarity: medium
- **R15.4 Inverse H&S neckline breakout long**
  - Type: swing | Market: NSE stocks | Timeframe: number not given
  - Entry: Buy on neckline breakout after inverse H&S in downtrend
  - Stop: Right shoulder low
  - Exit: Target = breakout price + (neckline - head low)
  - Conditions: Pattern detection rules needed
  - Data needed: OHLC
  - Testable: partly | Claim: none | Clarity: medium
- **R15.5 Fibonacci pivot R1 breakout**
  - Type: swing | Market: NSE stocks | Timeframe: number not given (pivot period number not given)
  - Entry: Price holds above P then breaks R1 with strong volume (number not given)
  - Stop: Close below P (buffer number not given)
  - Exit: Partial at R2; rest to R3 if volume high at R2
  - Conditions: Fibonacci pivots
  - Data needed: OHLCV
  - Testable: yes | Claim: none | Clarity: medium
- **R15.6 RSI 60 cross momentum, exit at 80**
  - Type: swing | Market: NSE stocks | Timeframe: number not given
  - Entry: Buy when RSI crosses above 60
  - Stop: RSI back below 60 or swing low (number not given)
  - Exit: RSI reaches 80
  - Conditions: RSI period number not given (default 14); add time stop - RSI 80 may never come
  - Data needed: OHLC
  - Testable: yes | Claim: none | Clarity: medium
- **R15.7 Triple confluence: RSI>60 + 5-day volume high + R1 break**
  - Type: swing | Market: NSE stocks | Timeframe: number not given (daily implied)
  - Entry: All on same candle: RSI crosses above 60, volume > highest volume of last 5 sessions, price above P and breaks R1
  - Stop: Close below P
  - Exit: RSI touches 80 (watch R2/R3)
  - Conditions: Fibonacci pivots
  - Data needed: Daily OHLCV
  - Testable: yes | Claim: none | Clarity: high

**C. Forecasts to track**
- None.

**D. Comment**
Confluence rule (RSI 60 + 5-session volume high + R1 break) is well-defined and codeable. Weakness: timeframe not stated; RSI-80 exit can leave trades open forever (add a time/trailing stop); candle-pattern words ('big', 'doji') need numbers.

---

### Video 16: This Swing Trading Strategy was Backtested on 2000 Stocks — Here’s What Happened | Investing with Harsh & Apoorva | 2AG5N6NhSEw
Useful: YES

**A. Key points**
1. Impulse-pullback swing system, backtested 5.5 yrs daily on 1,958 stocks with market cap > Rs 500 Cr.
2. Impulse: within 1-4 daily candles, rise >= 10% from first candle's low to last candle's close.
3. All impulse candles 'clean' (no selling pressure) - judged with their proprietary 'Novawith Indicator 3' (needs a public proxy).
4. Entry: buy-limit at first candle's low + 3% (wait for pullback, never buy the top).
5. SL: first candle's low - 0.5% (risk ~3.5% from entry). Target: high of the last impulse candle (~1:3 R:R).
6. Cancel the order if unfilled in 30-45 days or if SL level breaks before fill.
7. Max 30 slots (1/30 = 3.33% capital each); skip new signals when full.
8. Use only in confirmed bull market with good breadth; pause in sideways/bear phases.
9. CLAIM: win rate 32.7%, avg win +10.8%, avg loss -3.81% (gaps included), CAGR 57.3% vs Nifty Smallcap 100 18.9%, max DD -24.7% vs -33.4%.

**B. Rules**
- **R16.1 Impulse pullback limit-buy**
  - Type: swing | Market: NSE stocks mcap > Rs 500 Cr | Timeframe: daily
  - Entry: After a >=10% move (first candle low -> last candle close) within 1-4 clean candles, place buy limit at first candle low x 1.03
  - Stop: First candle low x 0.995
  - Exit: Target = high of last impulse candle
  - Conditions: Clean = proxy needed (test: every candle close > open and upper wick < 30% of range); cancel if unfilled in 30-45 days (test 30) or SL hit before fill
  - Data needed: Daily OHLC, market cap history (avoid survivorship)
  - Testable: yes | Claim: Win 32.7%, avg +10.8% / -3.81%, CAGR 57.3%, MDD -24.7% (5.5 yrs) | Clarity: high
- **R16.2 30-slot equal-weight sizing**
  - Type: swing | Market: NSE stocks | Timeframe: daily
  - Entry: Deploy 1/30 (3.33%) of portfolio per new trade if a slot is free
  - Stop: n/a
  - Exit: Slot freed at target or SL
  - Conditions: Skip signals when all 30 slots used
  - Data needed: Portfolio simulation
  - Testable: yes | Claim: part of above results | Clarity: high
- **R16.3 Bull-regime filter for impulse system**
  - Type: swing | Market: NSE | Timeframe: daily
  - Entry: Take impulse trades only in confirmed bull market with good breadth (definition number not given; test Smallcap 100 > 200 DMA)
  - Stop: n/a
  - Exit: Pause new trades in sideways/bear regime
  - Conditions: none
  - Data needed: Index prices, breadth data
  - Testable: partly | Claim: system works best in bull phases | Clarity: medium

**C. Forecasts to track**
- None.

**D. Comment**
Best-specified rule in packet, with full stats. Claimed numbers imply expectancy ~+0.97%/trade (0.327x10.8 - 0.673x3.81). Weakness: proprietary 'clean candle' indicator, a likely survivorship bias (current 1,958 stocks), and a fuzzy regime filter - results may shrink.

---

### Video 17: The Heikin Ashi Trading Strategy (Simple & Effective) | TradingLab | 2G78zkuQSc0
Useful: PARTLY

**A. Key points**
1. HA uptrend: green candles, big bodies, no lower wick; HA downtrend: red, big bodies, no upper wick.
2. HA doji (small body, wicks both sides) = trend weakening/reversal.
3. Stochastic: cross in oversold zone = bullish reversal; in overbought = bearish (zone levels not stated in notes; Gemini added 20/80).
4. Long: weak downtrend + stochastic oversold cross + HA doji + then 2 green HA candles with only upper wicks -> enter at close of 2nd.
5. Short: mirror with 2 red HA candles with only lower wicks.
6. Claimed to work well on 1-minute timeframe.

**B. Rules**
- **R17.1 HA doji + stochastic oversold reversal long**
  - Type: intraday | Market: Any (forex/crypto/NSE) | Timeframe: 1 min
  - Entry: Stochastic crosses up in oversold zone (level number not given, standard 20), HA doji, then 2 consecutive green HA candles with zero lower wick; buy at 2nd candle close
  - Stop: number not given
  - Exit: number not given
  - Conditions: Stochastic settings number not given; 'weak downtrend' undefined
  - Data needed: 1-min OHLC
  - Testable: partly | Claim: simple & effective (no stats) | Clarity: medium
- **R17.2 HA doji + stochastic overbought reversal short**
  - Type: intraday | Market: Any | Timeframe: 1 min
  - Entry: Stochastic crosses down in overbought zone (level number not given, standard 80), HA doji, then 2 consecutive red HA candles with zero upper wick; short at 2nd candle close
  - Stop: number not given
  - Exit: number not given
  - Conditions: Same
  - Data needed: 1-min OHLC
  - Testable: partly | Claim: none | Clarity: medium

**C. Forecasts to track**
- None.

**D. Comment**
Entry is clear but stop and target are missing, so it is not a complete system. Weakness: 1-min trading with Indian costs (STT, brokerage, slippage) rarely survives; HA close is not a real price - fill at actual close.

---

### Video 18: Ace investor Rakesh Jhunjhunwala Decodes Market Excitement | Exclusive | India Today Conclave | India Today | 2LCUse19lbk
Useful: PARTLY

**A. Key points**
1. Valuations follow real earnings and cash flows; costly loss-making new-age IPOs ('kagaz ke phool') will correct sharply.
2. Macro thesis: Indian household savings moving from real estate/gold into equities -> multi-decade structural bull market.
3. Promoter integrity and execution are non-negotiable for compounders.

**B. Rules**
- **R18.1 Avoid loss-making hype IPOs**
  - Type: investing | Market: NSE new listings | Timeframe: annual
  - Entry: Avoid IPOs/stocks without earnings and with stretched valuation (cut-off number not given; proxy: negative EPS and P/S > 10)
  - Stop: number not given
  - Exit: Exit at valuation-disconnect peak (number not given)
  - Conditions: none
  - Data needed: IPO list, EPS, P/S
  - Testable: partly | Claim: they will correct sharply | Clarity: medium
- **R18.2 Financialisation macro overweight equity**
  - Type: macro | Market: Indian equity | Timeframe: multi-decade
  - Entry: Raise equity allocation while household savings shift to financial assets
  - Stop: number not given
  - Exit: number not given
  - Conditions: Track SIP flows, demat accounts (proxies)
  - Data needed: RBI household savings, AMFI SIP data
  - Testable: no | Claim: multi-decade bull market | Clarity: low

**C. Forecasts to track**
- Structural Indian equity bull market driven by household savings financialisation - multi-decade (no date given).
- Loss-making new-age IPOs will face sharp valuation correction (time frame number not given).

**D. Comment**
Mostly views. The IPO 'no earnings = avoid' idea is testable as an IPO-cohort study. Leverage/surplus-money advice skipped as generic.

---

### Video 19: Berkshire Hathaway 2022 Annual Shareholder Meeting | Edited to 1 Hour | Clear, Precise, Succinct | Billionaire Philosophy | 2jqAaEqhvuM
Useful: PARTLY

**A. Key points**
1. Keep cash in short-term Treasury bills, not commercial paper or money-market funds, to survive crises like 2008-09 and buy cheap.
2. Buybacks at sensible prices raise ownership without new money (American Express example: ~150M shares held, stake rose to ~20%).
3. Invest in productive assets (farms, apartments, businesses); Bitcoin has no intrinsic value (greater-fool).
4. Prefer businesses so simple and strong that weak management could run them.
5. With ~7%+ inflation the best hedge is your own skill (cannot be inflated or taxed).

**B. Rules**
- **R19.1 Cash reserve only in short-term T-bills**
  - Type: other | Market: India: 91/182-day T-bills; US T-bills | Timeframe: n/a
  - Entry: Park reserve cash in short T-bills; deploy into equities in crashes (crash definition number not given)
  - Stop: n/a
  - Exit: n/a
  - Conditions: No commercial paper / credit-risk funds
  - Data needed: T-bill yields, index drawdowns
  - Testable: partly | Claim: safety in liquidity crises | Clarity: medium
- **R19.2 Buyback compounders**
  - Type: investing | Market: NSE/global | Timeframe: annual
  - Entry: High-earning company steadily reducing share count at fair valuation (rate number not given)
  - Stop: number not given
  - Exit: Buybacks at inflated P/E or earnings fade
  - Conditions: none
  - Data needed: Shares outstanding history, P/E
  - Testable: yes | Claim: ownership rises without new capital | Clarity: medium
- **R19.3 Productive assets only**
  - Type: investing | Market: Any | Timeframe: n/a
  - Entry: Allocate only to cash-generating assets
  - Stop: n/a
  - Exit: Zero allocation to non-productive assets (e.g. crypto)
  - Conditions: none
  - Data needed: none
  - Testable: partly | Claim: crypto = zero intrinsic value (opinion) | Clarity: medium
- **R19.4 Simple durable moat ('idiot-proof')**
  - Type: investing | Market: Any | Timeframe: n/a
  - Entry: Simple business, low tech risk, pricing power
  - Stop: number not given
  - Exit: Exit when business needs genius management
  - Conditions: Qualitative
  - Data needed: none
  - Testable: no | Claim: none | Clarity: low
- **R19.5 High-inflation priority on skills (Gemini rule)**
  - Type: other | Market: macro | Timeframe: n/a
  - Entry: If CPI > 7%, prioritise skill investment over speculative assets
  - Stop: n/a
  - Exit: n/a
  - Conditions: Buffett made a general remark; the 7% trigger is Gemini's framing
  - Data needed: CPI
  - Testable: no | Claim: none | Clarity: low

**C. Forecasts to track**
- None.

**D. Comment**
Buyback and T-bill rules are the usable parts. Weakness: Gemini turned the inflation remark into a 'CPI > 7%' rule - not a real trigger; the rest is philosophy.

---

### Video 20: Only Setup You Need for Swing Trading in 2026 | Ft. Priyank Sharma | Upsurge Club | 3J_MIARu9BE
Useful: YES

**A. Key points**
1. 1-hour chart, EMAs 30 (fast), 50 (medium), 100 (slow) + break of structure (BOS).
2. EMAs first squeeze/cross; long needs 30 > 50 > 100, short needs 30 < 50 < 100.
3. Long: after 30 EMA is on top, price retests EMAs and forms a swing high; enter after 2 candles close above that swing high.
4. Short: mirror below the swing low after retest.
5. Invalidation: if 30 EMA crosses back through the others before the breakout, cancel.
6. SL: swing low (long) / swing high (short) formed during the retest.
7. Target 1.5R first; trail: soft exit on opposite break of 50 EMA, hard trailing stop at 100 EMA.

**B. Rules**
- **R20.1 1H triple EMA 30/50/100 + break of structure**
  - Type: swing | Market: NSE stocks/indices | Timeframe: 1 hour
  - Entry: Long: 30>50>100 EMA, price retests EMAs, then 2 consecutive 1H closes above the retest swing high. Short: 30<50<100, 2 closes below retest swing low
  - Stop: Retest swing low (long) / swing high (short)
  - Exit: 1.5R first target (% of position number not given); rest: exit on close beyond 50 EMA (soft) or 100 EMA (hard)
  - Conditions: Cancel if 30 EMA re-crosses before breakout; 'squeeze' and 'retest' need numeric definitions (number not given)
  - Data needed: 1H OHLC
  - Testable: yes | Claim: only setup you need (no stats) | Clarity: high

**C. Forecasts to track**
- None.

**D. Comment**
Well-structured trend + structure entry with clear invalidation. Weakness: 'squeeze' and 'retest' are not numeric; no partial size at 1.5R; no statistics shown.

---

### Video 21: How To Trade 52 Week High Stocks | 52 Week High Trading Strategy | Dhan | Dhan ⚡ | 3R0CARx0jGA
Useful: YES

**A. Key points**
1. Swing trade momentum stocks near 52-week/all-time high on 2-hour chart.
2. Avoid defensives (FMCG, IT); trade cyclicals/growth (industrials, chemicals, metals, financials).
3. Indicators (2H): 30 MA above 100 MA (bullish crossover) and Supertrend (10, 5) (MA type number not given).
4. Aggressive: buy near 52W high once MA crossover is bullish and price above Supertrend. Conservative: wait for 30-min pullback, buy upturn.
5. Book 70% at +3% to +3.5%; trail 30% until 2H close below Supertrend (10, 5).
6. Prefer breakouts after 9-10 weeks of consolidation over stocks making new highs daily.
7. Re-entry: if first trade stops out at ~2.5-3% loss and stock re-breaks ATH with fresh signal, 2nd attempt has higher win probability (CLAIM).
8. Optional: 2H ADX > 30 for higher win rate.

**B. Rules**
- **R21.1 52-week-high 2H MA + Supertrend swing**
  - Type: swing | Market: NSE non-defensive stocks | Timeframe: 2 hour (30-min for conservative entry)
  - Entry: Near 52W high (distance number not given; Gemini's 0-10% not from notes), 2H 30 MA > 100 MA, price > Supertrend(10,5): buy
  - Stop: 2H close below Supertrend(10,5) (approx 2.5-3% risk)
  - Exit: Sell 70% at +3% to +3.5%; trail 30% until 2H close below Supertrend(10,5)
  - Conditions: Exclude FMCG/IT; Supertrend (10,5) as heard - common setting is (10,3) (transcript may be wrong)
  - Data needed: 2H/30-min OHLC, sector tags, 52W high
  - Testable: yes | Claim: none | Clarity: high
- **R21.2 9-10 week consolidation breakout preference**
  - Type: swing | Market: NSE | Timeframe: daily/weekly
  - Entry: Take signal only if prior 52W high was made >= 9-10 weeks ago
  - Stop: as base
  - Exit: as base
  - Conditions: Add-on filter
  - Data needed: Daily OHLC
  - Testable: yes | Claim: better than daily new-high stocks | Clarity: high
- **R21.3 Second-attempt ATH re-entry**
  - Type: swing | Market: NSE | Timeframe: 2 hour
  - Entry: After a ~2.5-3% stop-out, re-enter when stock re-breaks ATH with fresh 2H MA + Supertrend alignment
  - Stop: as base
  - Exit: as base
  - Conditions: Only one re-entry assumed (number not given)
  - Data needed: 2H OHLC
  - Testable: yes | Claim: 2nd attempt has higher win rate | Clarity: high
- **R21.4 ADX > 30 filter for 52W-high trades**
  - Type: swing | Market: NSE | Timeframe: 2 hour
  - Entry: Base setup plus 2H ADX > 30
  - Stop: as base
  - Exit: as base
  - Conditions: ADX period number not given (default 14)
  - Data needed: 2H OHLC
  - Testable: yes | Claim: raises win rate | Clarity: high

**C. Forecasts to track**
- None.

**D. Comment**
Strong, specific package (70/30 split, 9-10 week base, re-entry, ADX>30) - easy A/B testing of each filter. Weakness: MA type unknown, Supertrend (10,5) unusual, 'near 52W high' undefined; the 2nd-attempt claim needs proof.

---

### Video 22: Swing Trading Strategy + Scanner + Backtested Data | Free.. Free.. Free..🤩 | Pro Trader Aakash | 3ReWTQwp6gI
Useful: YES

**A. Key points**
1. Universe: F&O stocks (~200) for liquidity.
2. Scan weekly every Friday after close (~5-30 min).
3. Condition 1: this week's low is the lowest of last 10 weeks, OR the combined low of last 2 weeks is the lowest of 10 weeks.
4. Condition 2: bullish weekly candle - close very near the high of the week (or combined 2 weeks) ('near' number not given).
5. Entry on daily chart when price crosses the signal week's high within 2 weeks; otherwise cancel.
6. Vanilla: SL 5%, target 15% (1:3). CLAIM: 2,700% return, 30% win rate, avg hold 16.8 days.
7. Optimised: SL = entry - 2 x daily ATR(14) on Friday; trail SL to previous 2 weeks' low (only up); no fixed target. CLAIM (2015-2025): 5,500% return, 45% win, 1:3.2 R:R, avg hold 19 days.

**B. Rules**
- **R22.1 Weekly 10-week-low reversal, 2xATR stop, 2-week-low trail**
  - Type: swing | Market: NSE F&O stocks (cash) | Timeframe: weekly signal, daily entry
  - Entry: Friday: week low (or 2-week low) = lowest of 10 weeks and close near weekly high; buy when price crosses signal-week high within 2 weeks
  - Stop: Entry - 2 x daily ATR(14) from signal Friday
  - Exit: Trail SL to previous 2 weeks' low weekly (up only); no target
  - Conditions: 'Close near high' number not given (test close in top 25% of range); cancel if no trigger in 2 weeks
  - Data needed: Weekly/daily OHLC, historical F&O list
  - Testable: yes | Claim: 5,500% return, 45% win, 1:3.2 R:R, avg hold 19 days (2015-2025) | Clarity: high
- **R22.2 Weekly 10-week-low reversal, fixed 5% SL / 15% target**
  - Type: swing | Market: NSE F&O stocks (cash) | Timeframe: weekly signal, daily entry
  - Entry: Same signal and entry as above
  - Stop: Entry x 0.95
  - Exit: Entry x 1.15
  - Conditions: Same
  - Data needed: Weekly/daily OHLC
  - Testable: yes | Claim: 2,700% return, 30% win, avg hold 16.8 days | Clarity: high
- **R22.3 Swing universe = F&O stocks only**
  - Type: swing | Market: NSE | Timeframe: n/a
  - Entry: Scan only F&O-listed stocks
  - Stop: n/a
  - Exit: n/a
  - Conditions: Use historical F&O list per date
  - Data needed: F&O list history
  - Testable: yes | Claim: lower slippage | Clarity: high

**C. Forecasts to track**
- None.

**D. Comment**
Very codeable weekly mean-reversion-to-trend setup with two variants to compare. Vanilla claim implies expectancy ~+1.0%/trade (0.3x15 - 0.7x5). Weakness: % returns depend on unstated sizing/compounding; 'close near high' undefined; today's F&O list causes survivorship bias.

---

### Video 23: Warren Buffett: Why Investing Should Not Be Mathematical | The Long-Term Investor | 3kuOQxFArvs
Useful: PARTLY

**A. Key points**
1. No need for 3-decimal precision: if value ~$100B and price $35B, buy; exact value (97 or 103) does not matter.
2. Fine analysis only matters when price is close to value (e.g. $90B vs $100B).
3. Reject deals whose success depends on small details (specific leases, labour contracts); need an overriding margin of safety.
4. Buy 'runaway' consumer brand leaders where buyers won't switch for a small price gap (Coca-Cola, See's, Wrigley) at reasonable prices.

**B. Rules**
- **R23.1 Big margin of safety (example price ~35% of value)**
  - Type: investing | Market: Any | Timeframe: n/a
  - Entry: Buy when price is far below intrinsic value - example 35/100; exact cut-off number not given (Gemini's <=40% is from example)
  - Stop: Value erosion
  - Exit: Re-evaluate near value (Gemini's 90% level not from speaker)
  - Conditions: Intrinsic value estimate needed
  - Data needed: Valuation model (e.g. DCF), price
  - Testable: partly | Claim: none | Clarity: medium
- **R23.2 Runaway brand leader at reasonable price**
  - Type: investing | Market: Consumer staples | Timeframe: n/a
  - Entry: Category leader with pricing power at fair/discounted valuation
  - Stop: number not given
  - Exit: Leadership lost or froth valuation
  - Conditions: Qualitative
  - Data needed: Market share, valuation
  - Testable: partly | Claim: steady compounding | Clarity: medium
- **R23.3 Reject micro-detail-dependent deals**
  - Type: investing | Market: Any | Timeframe: n/a
  - Entry: Act only on obvious value gap; skip deals hinging on fine print
  - Stop: n/a
  - Exit: n/a
  - Conditions: Qualitative
  - Data needed: none
  - Testable: no | Claim: none | Clarity: low

**C. Forecasts to track**
- None.

**D. Comment**
Philosophy; the usable idea is 'only act on huge value gaps'. Weakness: intrinsic value itself is an estimate, so the rule is hard to backtest; Gemini made the example into hard % thresholds.

---

### Video 24: Rakesh Jhunjhunwala Story: How He Became So Rich & Successful In Stock Market? | Raj Shamani Clips | Raj Shamani Clips | 417fzjuOI8A
Useful: PARTLY

**A. Key points**
1. Keep trading (make money) and investing (compound wealth) strictly separate; never convert a failed trade into an investment.
2. Trade on price and volume sentiment, not opinion; 'first loss is the best loss'.
3. Avoid intraday and 1-2 day trading; focus on trend/positional trades aligned with growth and earnings.
4. Build Nifty view from constituent earnings; sector weights Financials ~35%, Consumer ~18%; market trades on 1-yr forward P/E (e.g. 18x).
5. Decadal compounders (15-20% CAGR for 10-40 yrs) come 1-2 times in life; don't sell them for small gains.

**B. Rules**
- **R24.1 Nifty forward P/E valuation view**
  - Type: macro | Market: Nifty 50 | Timeframe: monthly
  - Entry: Positional long when 1-yr forward P/E near/below ~18x baseline and earnings growth aligns (band number not given)
  - Stop: Macro view invalid (number not given)
  - Exit: Exit when forward P/E at multi-year extreme or EPS downgrades (number not given)
  - Conditions: Sector weights Financials ~35%, Consumer ~18%
  - Data needed: Nifty forward P/E history (NSE/brokers), EPS estimates
  - Testable: partly | Claim: market trades on forward P/E ~18x | Clarity: medium
- **R24.2 Hold decadal compounders**
  - Type: investing | Market: NSE | Timeframe: 10+ yrs
  - Entry: Stocks with 15-20%+ earnings CAGR sustainable 10+ yrs
  - Stop: Thesis break
  - Exit: Do not sell for short-term gains
  - Conditions: none
  - Data needed: Long EPS history
  - Testable: partly | Claim: such stocks come 1-2 times in life | Clarity: medium
- **R24.3 No intraday / 1-2 day trades**
  - Type: other | Market: Indian equity | Timeframe: n/a
  - Entry: Trade only trend/positional horizons (minimum holding number not given)
  - Stop: n/a
  - Exit: n/a
  - Conditions: Style rule
  - Data needed: none
  - Testable: partly | Claim: short-term trading is a loser's game (opinion) | Clarity: low

**C. Forecasts to track**
- None.

**D. Comment**
Forward P/E ~18x as a Nifty valuation anchor is a concrete, trackable number. Weakness: forward P/E data is hard to get historically; rest is mindset.

---

### Video 25: Nepal Share Market - Fundamentally Share सजिलै कसरि छान्ने ? | How to Select stock for Long term | | Ideapreneur Nepal | 4jXGqWkt-wM
Useful: PARTLY

**A. Key points**
1. Filter NEPSE stocks using SSPro / SystemX Light tools.
2. In each sector (commercial banks, development banks, hydro, microfinance, FMCG) rank by last 3 years' average dividend (cash + bonus %) and pick top 2.
3. Nepal margin lending values shares at 70% of the 120-day average price - used to gauge forced-selling risk.

**B. Rules**
- **R25.1 Top-2 per sector by 3-yr average dividend+bonus**
  - Type: investing | Market: NEPSE (adaptable to NSE dividend yield) | Timeframe: annual
  - Entry: Buy top 2 stocks per sector by 3-yr average (cash dividend % + bonus share %)
  - Stop: number not given
  - Exit: Exit if it drops out of sector top 3 (Gemini's rule)
  - Conditions: Bonus % is not real cash return - test cash dividend yield separately
  - Data needed: Dividend history, sector tags
  - Testable: yes | Claim: none | Clarity: medium
- **R25.2 Margin-lending stress gauge (70% of 120-day average)**
  - Type: other | Market: NEPSE | Timeframe: daily
  - Entry: Use price vs 120-day average to judge margin-call risk (threshold number not given)
  - Stop: n/a
  - Exit: n/a
  - Conditions: Regulatory rule: loan value = 70% of 120-day average price
  - Data needed: Daily prices
  - Testable: partly | Claim: falls below 120-day avg raise margin-call unwinds | Clarity: low

**C. Forecasts to track**
- None.

**D. Comment**
Nepal-specific. Weakness: adding bonus-share % to cash dividend inflates 'yield' (bonus shares dilute price); dividend-only ranking ignores growth.

---

### Video 26: Peter Lynch Proved You Don't Need Wall Street to Get Rich | Insightout | 4jtnT8j5cWM
Useful: PARTLY

**A. Key points**
1. 'Buy what you know': spot rising use of products/apps/services in daily life before Wall Street.
2. Fast growers: small firms able to double/triple earnings in a few years.
3. Check PEG (P/E / expected growth) before buying; PEG < 1 = cheap vs growth, possible 10-bagger.

**B. Rules**
- **R26.1 Lynch PEG < 1 fast grower**
  - Type: investing | Market: Any | Timeframe: annual
  - Entry: PEG < 1.0 with strong customer momentum
  - Stop: number not given
  - Exit: number not given
  - Conditions: Growth basis (trailing/forward) number not given
  - Data needed: P/E, growth estimates
  - Testable: yes | Claim: 10-bagger potential | Clarity: high
- **R26.2 Buy what you know idea source**
  - Type: investing | Market: Any | Timeframe: n/a
  - Entry: Ideas from visible fast adoption in daily life, then PEG < 1 check
  - Stop: number not given
  - Exit: number not given
  - Conditions: Qualitative
  - Data needed: none
  - Testable: no | Claim: none | Clarity: low

**C. Forecasts to track**
- None.

**D. Comment**
Duplicate of Video 27 (Lynch) - nothing new beyond PEG < 1.

---

### Video 27: (title not given) | (channel not given) | 4soyCVZkL3o
Useful: YES

**A. Key points**
1. CLAIM: Lynch ran Magellan 1977-1989; $10,000 -> $240,000 (24-fold).
2. Amateur edge: notice products in malls/work/local stores years before analysts.
3. 6 categories: slow growers 2-4%, stalwarts 10-12%, fast growers 20-25%, cyclicals, turnarounds, asset plays.
4. Avoid hot stocks in hot industries, 'next IBM/Disney' clones, single customer = 25-50% of sales, 'diworsification'.
5. Check PEG, net cash per share (cash - long-term debt), D/E, inventory vs sales growth, insider buying/buybacks.
6. Exit signals (per notes/Gemini): fast grower with 40+ analysts, institutions > 60%, P/E > 30 with 15-20% growth, quarterly sales down 3%; slow grower +30-50% or 2 yrs market-share loss; cyclical inventory > sales growth or capex doubled.
7. Accumulate quality stocks in Oct-Dec tax-loss selling; hold 3-10 stocks, target 12-15% CAGR.

**B. Rules**
- **R27.1 PEG buy <= 0.5, sell >= 2**
  - Type: investing | Market: Any (NSE) | Timeframe: quarterly
  - Entry: Buy when PEG <= 0.5
  - Stop: number not given
  - Exit: Sell when PEG >= 2.0
  - Conditions: PEG 1.0 = fair
  - Data needed: P/E, growth rate
  - Testable: yes | Claim: none | Clarity: high
- **R27.2 Net cash positive (cash > long-term debt)**
  - Type: investing | Market: Any | Timeframe: annual
  - Entry: Cash + marketable securities - long-term debt > 0 (cash/share as % of price 'significant' number not given)
  - Stop: number not given
  - Exit: Exit if LT debt exceeds cash
  - Conditions: none
  - Data needed: Balance sheet
  - Testable: yes | Claim: near-zero bankruptcy risk | Clarity: high
- **R27.3 Fast-grower crowding exit**
  - Type: investing | Market: Any | Timeframe: quarterly
  - Entry: Hold fast growers (20-25% growth)
  - Stop: number not given
  - Exit: Exit if any: 40+ analysts 'buy'; institutional holding > 60%; P/E > 30 with 15-20% growth; quarterly sales down 3%
  - Conditions: none
  - Data needed: Analyst count, FII+DII holding, P/E, quarterly sales
  - Testable: yes | Claim: none | Clarity: high
- **R27.4 Single-customer concentration avoid**
  - Type: investing | Market: Any | Timeframe: annual
  - Entry: Avoid if one customer = 25-50% of sales
  - Stop: number not given
  - Exit: Exit if concentration reaches 25-50%
  - Conditions: none
  - Data needed: Annual report customer disclosure
  - Testable: partly | Claim: none | Clarity: medium
- **R27.5 Slow-grower profit target**
  - Type: investing | Market: Any | Timeframe: annual
  - Entry: Buy for dividend yield (yield level number not given)
  - Stop: number not given
  - Exit: Sell after +30% to +50% price gain OR 2 consecutive years of market-share loss
  - Conditions: none
  - Data needed: Prices, dividends, market share
  - Testable: yes | Claim: none | Clarity: high
- **R27.6 Cyclical exit on inventory or capex surge**
  - Type: investing | Market: Autos/metals/chemicals | Timeframe: quarterly
  - Entry: Buy near end of recession when cycle turns (number not given)
  - Stop: number not given
  - Exit: Sell when inventory grows faster than sales OR capex budget doubles
  - Conditions: none
  - Data needed: Inventory, sales, capex
  - Testable: yes | Claim: none | Clarity: medium
- **R27.7 Turnaround exit on inventory 2x sales growth**
  - Type: investing | Market: Turnarounds | Timeframe: quarterly
  - Entry: number not given
  - Stop: number not given
  - Exit: Exit when inventory growth >= 2 x sales growth or debt jumps (verify - not in point-by-point notes)
  - Conditions: none
  - Data needed: Inventory, sales, debt
  - Testable: yes | Claim: none | Clarity: medium
- **R27.8 Year-end tax-loss buying window**
  - Type: investing | Market: US; India adapt | Timeframe: seasonal
  - Entry: Buy quality stocks during Oct-Dec tax-loss selling (US calendar; India FY ends 31 Mar -> test Feb-Mar)
  - Stop: number not given
  - Exit: number not given
  - Conditions: none
  - Data needed: Daily prices, YTD losers list
  - Testable: yes | Claim: prices artificially depressed | Clarity: medium
- **R27.9 Concentrated 3-10 stock portfolio, 12-15% CAGR target**
  - Type: investing | Market: Any | Timeframe: n/a
  - Entry: Hold 3-10 stocks you have an edge in
  - Stop: number not given
  - Exit: Rotate when fundamentals worsen
  - Conditions: none
  - Data needed: Portfolio data
  - Testable: partly | Claim: 12-15% net CAGR is good | Clarity: medium

**C. Forecasts to track**
- None.

**D. Comment**
Most number-rich investing video - the crowding exit (40+ analysts, >60% institutions, P/E >30 vs 15-20% growth) and slow-grower +30-50% exit are unusual and testable. Weakness: US calendar for tax-loss window (India needs Feb-Mar); some numbers (turnaround 2x inventory) look Gemini-added; Magellan figures are rounded claims.

---

### Video 28: Intraday Strategy with Backtest || 1:3 Risk To Reward || TradBuilder | TradBuilder | 5g3nGHlhpv0
Useful: YES

**A. Key points**
1. Intraday, short-only on Nifty index (or futures), 15-min candles.
2. Two consecutive candles of opposite colours -> mark their combined high and low as range.
3. Short at close of the very next candle if it closes below range low.
4. SL = range high; target = entry - 3 x (SL - entry) (1:3).
5. If neither hit: exit after max 2 candles OR at ~3:15 PM - notes contradict each other.
6. Long setups ignored.
7. CLAIM: 54 days, 399 trades, avg +6.18 pts/trade, total +463 pts (inconsistent, see comment).
8. Logic: real momentum shows within 1-2 candles.

**B. Rules**
- **R28.1 Nifty 15-min opposite-colour range breakdown short**
  - Type: intraday | Market: Nifty futures (index proxy) | Timeframe: 15 min
  - Entry: Two consecutive opposite-colour 15-min candles; if next candle closes below their combined low, short at that close
  - Stop: Combined high of the two-candle range
  - Exit: Target = entry - 3 x risk; time exit after 2 candles (variant A) or at 3:15 PM (variant B)
  - Conditions: Short only; signals all day (time filter number not given); test both time-exit variants and include costs
  - Data needed: 15-min Nifty futures OHLC
  - Testable: yes | Claim: 399 trades/54 days, avg +6.18 pts, total +463 pts (inconsistent) | Clarity: high

**C. Forecasts to track**
- None.

**D. Comment**
Very easy to code; good candidate for a quick test. Weakness: claim is inconsistent - 399 x 6.18 = ~2,466 pts, not 463 (463/399 = ~1.16 pts/trade, which costs would erase) (transcript may be wrong); short-only bias depends on the 54-day trend; 2-candle vs EOD exit conflict.

---

### Video 29: छुपे हुए Multibagger कैसे पहचानें?अगला Multibagger कौन? | Short Book Summary | 5gCh_fAOWYM
Useful: YES

**A. Key points**
1. 4 lifecycle stages: Ignored, Growth, Popularity, Overvaluation; buy in 1-2, sell in 3-4.
2. Quality: ROE > 15%, ROCE > 15%, D/E < 0.5, profit up every year, 5-yr sales CAGR > 15%.
3. Valuation: P/E below industry, PEG < 1.5, P/B near 1.
4. Promoter holding >= 50%; no frequent auditor changes.
5. Growth sectors (renewables, EV, pharma, defence, tech) and scalable model.
6. Practical: avoid stocks below Rs 10; Rs 1,000-5,000 per idea to start; watchlist ~10; review every 6 months; 8-12 stocks total; use >= 3 yrs data.

**B. Rules**
- **R29.1 Multibagger quality+value screen**
  - Type: investing | Market: NSE/BSE small-mid caps | Timeframe: semi-annual review
  - Entry: ROE > 15% AND ROCE > 15% AND D/E < 0.5 AND profit up every year (years number not given; test 5) AND 5Y sales CAGR > 15% AND promoter >= 50% AND P/E < industry P/E AND PEG < 1.5 AND price >= Rs 10
  - Stop: number not given
  - Exit: Review every 6 months; sell in popularity/overvaluation stage (number not given)
  - Conditions: P/B near 1 also listed (rarely compatible with ROE >15%); >= 3 yrs data
  - Data needed: Annual fundamentals, shareholding, industry P/E, prices
  - Testable: yes | Claim: finds hidden multibaggers | Clarity: high
- **R29.2 Portfolio construction rules**
  - Type: investing | Market: NSE | Timeframe: n/a
  - Entry: Rs 1,000-5,000 per new idea; watchlist ~10; 8-12 stocks total
  - Stop: n/a
  - Exit: 6-month review
  - Conditions: none
  - Data needed: Portfolio
  - Testable: partly | Claim: avoids over-diversification | Clarity: medium
- **R29.3 Lifecycle stage entry/exit**
  - Type: investing | Market: Any | Timeframe: n/a
  - Entry: Buy in Ignored/early Growth stage
  - Stop: number not given
  - Exit: Sell when media/FII interest high and valuation stretched
  - Conditions: Stage not defined numerically
  - Data needed: Analyst coverage, FII holding, P/E
  - Testable: no | Claim: none | Clarity: low

**C. Forecasts to track**
- None.

**D. Comment**
Screen is fully numeric and directly codeable (Screener.in query). Weakness: P/B near 1 + ROE >15% implies P/E ~6-7, which almost no growing company has - drop P/B or the screen returns nothing; 'FOI' in notes is likely FII.

---

## 1. Top 10 most promising rules

1. R16.1 Impulse pullback limit-buy (V16) - fully specified entry/SL/target/timeout with claimed 5.5-yr stats (32.7% win, +10.8%/-3.81%), ~+1%/trade expectancy to verify.
2. R22.1 Weekly 10-week-low reversal with 2xATR stop and 2-week-low trail (V22) - simple weekly scan, two variants to compare, strong claimed results.
3. R21.1 + R21.2/R21.4 52-week-high 2H swing with 9-10 week base and ADX>30 (V21) - momentum setup with exact 70/30 exit; filters can be A/B tested.
4. R9.1 TickerTape 6-filter small-cap screen (V9) - all thresholds numeric; perfect for annual-rebalance backtest.
5. R1.1 Breakfast 9:21 sector-momentum long (V1) - mechanical intraday rule with Nifty-sign target switch; 5-min data enough.
6. R20.1 1H triple EMA 30/50/100 + BOS (V20) - clear stack, entry, SL and 1.5R target; good trend system to code.
7. R27.3 Lynch fast-grower crowding exit (V27) - unusual numeric exits (40+ analysts, >60% institutions, P/E>30 vs 15-20% growth).
8. R15.7 Triple confluence RSI>60 + 5-session volume high + R1 break (V15) - fully defined on daily data.
9. R5.4 Trimmurti screen promoter>=51%, revenue up yearly, ROCE>20% (V5) - simple, India-specific quality screen.
10. R28.1 Nifty 15-min opposite-colour breakdown short (V28) - very quick to test; claim inconsistent so verify before trusting.

## 2. CSV (one row per rule, 116 rows)

```csv
packet,video_id,title,rule,type,market,timeframe,entry,stop,exit,conditions,data_needed,testable,claim,clarity
Packet_2026-11-30_01,-7ty8RhYIWc,The 'Breakfast' Trading Strategy | Ft. Amarlal Bhatia,R1.1 Breakfast long: top gainer stock of top gainer sector at 9:21,intraday,NSE cash stocks,5 min,9:21 AM market buy of the top % gainer (9:15-9:20) inside the top gaining sector,1% below entry when Nifty positive; when Nifty negative SL number not given (Gemini wrote 0.5% - unverified; test both 0.5% and 1%),"+1% if Nifty positive at 9:20; +0.5% if Nifty negative; if neither hit, time exit number not given (test 9:45 AM and 3:15 PM)","Stock gain 9:15-9:20 must be <=5%, else use sector's 2nd/3rd gainer; Nifty sign = 9:20 price vs previous close; sector = NSE sectoral index (heatmap source not fixed)","1-min/5-min OHLC of all NSE F&O/cash stocks, sector index membership, Nifty previous close",yes,none given,medium
Packet_2026-11-30_01,-7ty8RhYIWc,The 'Breakfast' Trading Strategy | Ft. Amarlal Bhatia,R1.2 Breakfast short: top loser stock of top loser sector at 9:21 (Nifty negative),intraday,NSE cash stocks (MIS short),5 min,"9:21 AM market short of the top % loser inside the top losing sector, only when Nifty is negative",1% above entry,-1% target (place Rs 1-2 before round number); time exit number not given,Nifty negative at 9:20; a mirror -5% over-extension filter for shorts number not given (test it),Same as long rule,yes,none given,medium
Packet_2026-11-30_01,-7ty8RhYIWc,The 'Breakfast' Trading Strategy | Ft. Amarlal Bhatia,R1.3 Breakfast options variant: ATM monthly CE/PE driven by cash-chart signal,options,NSE stock options,5 min,When cash signal triggers at 9:21: buy current monthly-expiry ATM CE (long) or ATM PE (short),Exit option when cash-chart SL level is hit,Exit option when cash-chart target (1% or 0.5%) is hit,Same selection rules as cash; lot size and option liquidity must allow fill,"Intraday stock option prices (1-min), cash 1-min data",yes,none given,high
Packet_2026-11-30_01,-7ty8RhYIWc,The 'Breakfast' Trading Strategy | Ft. Amarlal Bhatia,R1.4 Round-number buffer for targets/stops,other,Any (NSE stocks),any,n/a,Place SL Rs 1-2 beyond/before round level (same logic),Place target limit Rs 1-2 before nearest round number (e.g. 4598 instead of 4600),Only when target falls near a round integer (multiples of 100 in example); Rs value fixed regardless of price - better test as % of price,Tick data or 1-min high/low,partly,none,medium
Packet_2026-11-30_01,-EcsEA0GevM,(title not given),R2.1 Techno-funda 200 DMA pullback entry,positional,NSE Nifty 100 + Midcap 50,daily,Buy fundamentally screened stock when price comes 'near' the 200 DMA (distance number not given; test touch and within 2%),number not given,number not given,"Stock passes D/E<1, ROE>FD rate, EPS growth, promoter-stake screens below; universe Nifty 100 / Midcap 50","Daily prices, annual/quarterly fundamentals (point-in-time), index membership history",partly,none,medium
Packet_2026-11-30_01,-EcsEA0GevM,(title not given),R2.2 Profit-faster-than-revenue efficiency screen,investing,NSE large/mid caps,annual (4-5 yr),Net profit growth over 4-5 yrs >=100% (doubled) AND net profit growth > revenue growth,number not given,number not given,Same-sector comparison; revenue must still grow (see market-share flag),Annual P&L 5 yrs,partly,none,medium
Packet_2026-11-30_01,-EcsEA0GevM,(title not given),R2.3 D/E below 1 and falling,investing,NSE stocks,annual,D/E < 1 and D/E lower than prior year (falling trend); total liabilities falling YoY,number not given,Exit trigger number not given,Lower is better (example 0.29 -> 0.08),Balance sheets 4-5 yrs,yes,none,high
Packet_2026-11-30_01,-EcsEA0GevM,(title not given),"R2.4 ROE above FD-rate floor, compared within sector",investing,NSE stocks,annual,ROE clearly above bank FD rate ~6% and above sector peers; exact threshold number not given (Gemini's >10-15% is not from speaker),number not given,number not given,Avoid ROE ~4% or below FD rate,"Annual ROE, sector classification, FD rate",partly,none,medium
Packet_2026-11-30_01,-EcsEA0GevM,(title not given),R2.5 EPS doubled in 4-5 years,investing,NSE stocks,annual,EPS(t) >= 2 x EPS(t-4 or t-5),number not given,number not given,Valuation reasonable vs sector P/E (threshold number not given),Annual EPS 5 yrs,yes,none,high
Packet_2026-11-30_01,-EcsEA0GevM,(title not given),R2.6 Valuation vs sector P/E and P/B,investing,NSE stocks,quarterly,Prefer P/E and P/B at or below sector P/E and P/B (exact discount number not given),number not given,number not given,Example IEX P/E ~90 vs Cipla ~33,"Stock and sector P/E, P/B history",partly,none,medium
Packet_2026-11-30_01,-EcsEA0GevM,(title not given),R2.7 Promoter stake not falling; FII+MF stable or rising,investing,NSE stocks,quarterly,Promoter holding not in continuous decline AND FII+MF holding stable/rising QoQ,number not given,Exit/avoid on continuous promoter decline (number of quarters number not given; test 3 consecutive declines),,Quarterly shareholding pattern history,yes,none,medium
Packet_2026-11-30_01,-EcsEA0GevM,(title not given),R2.8 Market-share loss warning,investing,NSE stocks,annual,Avoid if profit rising but revenue flat while sector peers' revenue grows,number not given,Exit if revenue stays flat while peers grow (years number not given),Needs peer group definition,Revenue of company and peers,partly,none,low
Packet_2026-11-30_01,-QUfvtpgn18,Fundamental Analysis Kaise Kare | Fundamental Analysis Of Stocks | Share Market Baiscs For Beginners,R3.1 Market-cap bucket classification,investing,NSE/BSE stocks,n/a,"Large > Rs 20,000 Cr, Mid 5,000-20,000 Cr, Small 1,000-5,000 Cr; avoid < Rs 500 Cr",number not given,number not given,Speaker's cut-offs differ from SEBI/AMFI rank-based classes,Market cap data,yes,risk/return rises down the cap scale,medium
Packet_2026-11-30_01,-QUfvtpgn18,Fundamental Analysis Kaise Kare | Fundamental Analysis Of Stocks | Share Market Baiscs For Beginners,"R3.2 PEG buy <=1, avoid >=2",investing,NSE stocks,annual,PEG <= 1.0,number not given,PEG >= 2.0 (to 3.0),Growth rate basis (trailing vs forward) number not given,"P/E, EPS growth",yes,none,high
Packet_2026-11-30_01,-QUfvtpgn18,Fundamental Analysis Kaise Kare | Fundamental Analysis Of Stocks | Share Market Baiscs For Beginners,R3.3 P/E not above industry P/E,investing,NSE stocks,quarterly,Company P/E <= industry average P/E,number not given,Company P/E significantly above industry (example 20 vs 10; 'significant' number not given),Exception if superior future growth,"P/E, industry P/E",yes,none,medium
Packet_2026-11-30_01,-QUfvtpgn18,Fundamental Analysis Kaise Kare | Fundamental Analysis Of Stocks | Share Market Baiscs For Beginners,R3.4 P/B close to 1,investing,NSE stocks,quarterly,P/B near 1.0 (band number not given),number not given,number not given,,"Book value per share, price",partly,none,medium
Packet_2026-11-30_01,-QUfvtpgn18,Fundamental Analysis Kaise Kare | Fundamental Analysis Of Stocks | Share Market Baiscs For Beginners,R3.5 ROE and ROCE above 15-20%,investing,NSE stocks,annual,ROE > 15% AND ROCE > 15% (stricter 20%),number not given,"ROE or ROCE drops below 15% (Gemini's exit, not stated by speaker)",,"Annual ROE, ROCE",yes,none,high
Packet_2026-11-30_01,-QUfvtpgn18,Fundamental Analysis Kaise Kare | Fundamental Analysis Of Stocks | Share Market Baiscs For Beginners,R3.6 D/E at most 1,investing,NSE stocks,annual,D/E <= 1.0,number not given,D/E > 1.0,Exclude banks/NBFCs (D/E not meaningful),Balance sheet,yes,none,high
Packet_2026-11-30_01,-QUfvtpgn18,Fundamental Analysis Kaise Kare | Fundamental Analysis Of Stocks | Share Market Baiscs For Beginners,R3.7 Promoter pledge avoidance,investing,NSE stocks,quarterly,Promoter pledged shares = 0% or low (cut-off number not given),number not given,Pledge rises significantly (number not given),,Quarterly pledge data,yes,none,medium
Packet_2026-11-30_01,-QUfvtpgn18,Fundamental Analysis Kaise Kare | Fundamental Analysis Of Stocks | Share Market Baiscs For Beginners,R3.8 Liabilities up + profit down = exit,investing,NSE stocks,annual,Do not enter,number not given,Exit when total liabilities rise YoY while net profit falls YoY (years number not given; test 2 consecutive),,Annual balance sheet and P&L,yes,none,medium
Packet_2026-11-30_01,-QUfvtpgn18,Fundamental Analysis Kaise Kare | Fundamental Analysis Of Stocks | Share Market Baiscs For Beginners,R3.9 High combined promoter+FII+DII holding,investing,NSE stocks,quarterly,Combined promoter+FII+DII holding 'high' (number not given),number not given,Exit if it falls significantly (number not given),,Shareholding pattern,partly,none,low
Packet_2026-11-30_01,-TNZcXjzPyg,Rakesh Jhunjhunwala On Trader Vs Investor,R4.1 Equity portfolio CAGR benchmark 18-21%,investing,Indian equity,multi-year,Use 18-21% CAGR as the success bar for any equity strategy (vs 6-7% safe assets),n/a,n/a,Benchmark only,Strategy equity curve,yes,18-21% CAGR is realistic top-end,high
Packet_2026-11-30_01,-TNZcXjzPyg,Rakesh Jhunjhunwala On Trader Vs Investor,"R4.2 Trade with broad trend, risk fixed before entry",swing,Indian equity,number not given,Enter only in direction of broad market trend (trend definition number not given),Pre-defined affordable loss (number not given),When trend reverses / invalidated (number not given),Do not target precise % moves,Index prices,partly,none,low
Packet_2026-11-30_01,-VFjQijIMww,Share Market का तूफ़ान | Rakesh Jhunjhunwala | Tycoons Of India | Dr Vivek Bindra,R5.1 2x market growth compounder screen,investing,NSE stocks,11+ yrs,Stock (or EPS) CAGR >= 24% (2x Nifty ~12%) over >=11 yrs,number not given,number not given,Must have lived through full market cycles,Long price/EPS history,yes,2x-market growers keep compounding,medium
Packet_2026-11-30_01,-VFjQijIMww,Share Market का तूफ़ान | Rakesh Jhunjhunwala | Tycoons Of India | Dr Vivek Bindra,R5.2 Market share >=50% monopoly screen,investing,Indian listed cos,annual,Market share >= 50% in core product,number not given,number not given,,Industry market-share data (not in standard screeners),partly,monopolies have higher margins,medium
Packet_2026-11-30_01,-VFjQijIMww,Share Market का तूफ़ान | Rakesh Jhunjhunwala | Tycoons Of India | Dr Vivek Bindra,R5.3 Temporary-disruption low P/E buy,investing,NSE stocks,event,Buy when P/E <= 10 due to temporary strike/loss while revenue still grows YoY,number not given,"When P/E re-rates to industry average (Gemini's exit, not speaker's)",Disruption must be temporary (judgement),"P/E history, revenue, news of strikes",partly,"Titan example 1000x (CLAIM, doubtful)",low
Packet_2026-11-30_01,-VFjQijIMww,Share Market का तूफ़ान | Rakesh Jhunjhunwala | Tycoons Of India | Dr Vivek Bindra,R5.4 Trimmurti 3-factor screen,investing,NSE stocks,annual,Promoter holding >= 51% AND revenue up every year (years number not given; test 5) AND ROCE > 20%,number not given,number not given,,"Shareholding, revenue history, ROCE",yes,RJ-style stock filter,high
Packet_2026-11-30_01,-VFjQijIMww,Share Market का तूफ़ान | Rakesh Jhunjhunwala | Tycoons Of India | Dr Vivek Bindra,"R5.5 Low retail, high institutional ownership",investing,NSE stocks,quarterly,Retail (public individual) holding < 10% AND promoter+FII+DII+HNI > 80-90%,number not given,number not given,Leaves few stocks; combine carefully,Detailed shareholding pattern,yes,"stable, upward price pressure",medium
Packet_2026-11-30_01,-VFjQijIMww,Share Market का तूफ़ान | Rakesh Jhunjhunwala | Tycoons Of India | Dr Vivek Bindra,R5.6 High order book visibility,investing,NSE capital goods/PSU/defence,quarterly,Order book / annual revenue 'large' (ratio number not given; test >= 3x),number not given,number not given,Execution capacity must exist,Order book from results/presentations,partly,multi-year earnings visibility,medium
Packet_2026-11-30_01,-VFjQijIMww,Share Market का तूफ़ान | Rakesh Jhunjhunwala | Tycoons Of India | Dr Vivek Bindra,R5.7 Free cash flow and cash reserves filter,investing,NSE stocks,annual,Positive FCF with cash reserves (level number not given),number not given,number not given,,Cash-flow statements,partly,safer in downturns,medium
Packet_2026-11-30_01,-VFjQijIMww,Share Market का तूफ़ान | Rakesh Jhunjhunwala | Tycoons Of India | Dr Vivek Bindra,R5.8 Promoter integrity / leadership filter,investing,NSE stocks,event,Enter only with clean promoter record and strong MD/CEO,number not given,Exit on fraud/governance red flag,Qualitative,"News, auditor remarks, SEBI orders",no,none,low
Packet_2026-11-30_01,-vq4NOCrskE,Warren Buffett: All Great Stocks Have These Traits,R6.1 Prefer slow-built habit moats over fast tech moats,investing,Global/India equity,10+ yrs,Prefer category leaders in daily-habit consumer products,number not given,Exit when habits change / moat breaks (number not given),Qualitative,Sector classification; long-run returns (proxy: FMCG leaders vs IT leaders),no,habit moats last 10-30 yrs,low
Packet_2026-11-30_01,-vq4NOCrskE,Warren Buffett: All Great Stocks Have These Traits,R6.2 Inversion checklist,investing,Any,n/a,"List failure causes (leverage, crowd-following, outside competence) and reject ideas that hit them",n/a,n/a,Qualitative,none,no,none,low
Packet_2026-11-30_01,01cBibuJijo,How to Find a Multibagger Stock?,R7.1 Long sales-growth record + single-digit P/E,investing,NSE small/mid caps,annual,Sales up every year for 8 yrs (5-8 acceptable) AND P/E < 10 (example 8),number not given,When P/E re-rates (example 8x -> 26x; trigger number not given) or growth stops,Sales must not fall in crash years (e.g. 2008); growth rate threshold number not given (example 40%),"10 yrs annual sales, P/E history",yes,multibagger candidates,medium
Packet_2026-11-30_01,01cBibuJijo,How to Find a Multibagger Stock?,R7.2 Operating profit growth + fixed asset build-up,investing,NSE stocks,annual,Operating profit growing AND gross fixed assets rising YoY,number not given,number not given,Net profit may be flat,"P&L, balance sheet",yes,capacity drives future revenue,medium
Packet_2026-11-30_01,01cBibuJijo,How to Find a Multibagger Stock?,R7.3 Media-hype exit,investing,Any,event,n/a,n/a,Sell when stock is promoted in mainstream media as a hot buy after a multi-fold rise,Proxy: news count / Google Trends spike,News archive,partly,valuation peaks at popularity,low
Packet_2026-11-30_01,01cBibuJijo,How to Find a Multibagger Stock?,R7.4 Raw-material hedging / sourcing moat preference,investing,Manufacturers,n/a,Prefer firms with fixed raw-material contracts and plants near cheap raw material,number not given,number not given,Qualitative,Annual reports,no,none,low
Packet_2026-11-30_01,0afw5cyv3Dc,Warren Buffett’s Essential Advice for Stock Investors (3 Key Principles),R8.1 Graham net-net screen,investing,NSE/BSE stocks,annual/quarterly,Market cap < current assets - total liabilities (discount size number not given; Graham's classic 2/3 of NCAV is not stated in notes),Thesis break / fundamentals worsen,Price >= NCAV (exit level number not given in video; Gemini's choice),Small capital works best; many value traps,"Balance sheet current assets, total liabilities, market cap",yes,cigar-butt profits,high
Packet_2026-11-30_01,0afw5cyv3Dc,Warren Buffett’s Essential Advice for Stock Investors (3 Key Principles),"R8.2 High ROCE, low capital need compounder",investing,Any,annual,Consistently high ROCE with low capital employed (threshold number not given),number not given,Moat lost / ROCE collapse,Ignore P/B,"ROCE history, capital employed",partly,none,medium
Packet_2026-11-30_01,0afw5cyv3Dc,Warren Buffett’s Essential Advice for Stock Investors (3 Key Principles),R8.3 Normal drawdown tolerance (+50% / -33% in 5 yrs),investing,Any,5 yrs,Buy when price falls below intrinsic value in pessimism,Do not sell on a market-wide fall up to ~33% if thesis intact,Sell only when price far above intrinsic value,,Price history,partly,50% up / 33% down within 5 yrs is normal (CLAIM),medium
Packet_2026-11-30_01,0afw5cyv3Dc,Warren Buffett’s Essential Advice for Stock Investors (3 Key Principles),R8.4 Business risk triad,investing,Any,n/a,"Low debt, aligned management, durable moat, price below intrinsic value",number not given,Moat lost or heavy debt taken,Qualitative,Annual reports,no,none,low
Packet_2026-11-30_01,0r7sQLfOt_U,How to Find Small Cap Multibagger Stocks in 2026,R9.1 TickerTape 6-filter small-cap screen,investing,NSE/BSE small caps,annual rebalance (hold 5-10 yrs),"Mcap < Rs 5,000 Cr AND P/E < 50 AND ROCE > 15% AND 5Y revenue CAGR > 25% AND 5Y EBITDA CAGR > 20% AND 1Y return > 30%; then manual review",number not given,Hold 5-10 yrs; exit rule number not given,"Growth fields = 5-yr CAGR (assumed, TickerTape definition)","Point-in-time market cap, P/E, ROCE, 5Y revenue/EBITDA, 1Y return",yes,"10x-100x potential in small caps; ~6,000 -> ~63 stocks",high
Packet_2026-11-30_01,0vcpmbL_BLs,Will Solar Industry be the next Sunrise Sector? 🌞🔋,R10.1 Prefer cell-integrated solar makers over module-only,investing,NSE solar stocks,quarterly,Buy makers with operating or funded cell (and ingot/wafer) capacity (minimum GW number not given; Gemini's >2 GW not from notes),number not given,Exit if company stays module-only into a supply glut,Margin gap 40-50% vs 11-13% depends on DCR,"Capacity data, segment margins",partly,cells earn 40-50% EBITDA vs 11-13% modules,medium
Packet_2026-11-30_01,0vcpmbL_BLs,Will Solar Industry be the next Sunrise Sector? 🌞🔋,R10.2 Policy-protection exit trigger,investing,NSE solar stocks,event,"Hold domestic solar leaders while BCD 25/40%, ALMM and DCR 40-55% stay in force",number not given,"Exit on cut in BCD, ALMM removal or DCR dilution",Event study possible on past duty/ALMM changes,"Policy announcement dates, prices",partly,protection drives margins,medium
Packet_2026-11-30_01,0vcpmbL_BLs,Will Solar Industry be the next Sunrise Sector? 🌞🔋,R10.3 Captive solar margin catalyst,investing,NSE power-intensive manufacturers,quarterly,Buy on commissioning of captive solar plant,number not given,Exit if margin expansion missing (time window number not given; Gemini's 2-4 quarters invented),Power cost large share of opex,"Project announcements, quarterly EBITDA margin",yes,7-8% QoQ EBITDA margin expansion (CLAIM),medium
Packet_2026-11-30_01,0vcpmbL_BLs,Will Solar Industry be the next Sunrise Sector? 🌞🔋,R10.4 Avoid cell-technology laggards,investing,NSE solar cell makers,annual,Prefer makers with capex in TOPCon/HJT; avoid Mono-PERC-only,number not given,Exit if no tech upgrade while peers upgrade,Qualitative,Company technology disclosures,no,laggards face margin collapse,low
Packet_2026-11-30_01,10SwCXmeTyE,Swing Trading ADVANCE EMA Indicator Strategy For Regular Income | Share Market strategies,R11.1 HA 50 EMA breakout long + RSI>50 + volume > Volume MA,swing,NSE stocks/indices,4H or daily,"HA green candle closes above 50 EMA, volume > Volume MA, RSI > 50; buy next candle when price trades above breakout candle high",Below breakout candle low or nearest swing low (buffer number not given),"First of: close below 20 EMA, or RSI < 50",RSI period number not given (default 14); Volume MA period number not given (default 20); use real OHLC for fills,4H/daily OHLCV,yes,regular income (no stats),high
Packet_2026-11-30_01,10SwCXmeTyE,Swing Trading ADVANCE EMA Indicator Strategy For Regular Income | Share Market strategies,R11.2 HA 50 EMA breakdown short + RSI<50 + volume > Volume MA,swing,NSE F&O stocks/indices (futures for shorts),4H or daily,"HA red candle closes below 50 EMA, volume > Volume MA, RSI < 50; short when price trades below breakdown candle low",Above breakdown candle high or nearest swing high,Close above 20 EMA,Same as long,4H/daily OHLCV,yes,none,high
Packet_2026-11-30_01,10SwCXmeTyE,Swing Trading ADVANCE EMA Indicator Strategy For Regular Income | Share Market strategies,R11.3 Tiny low-volume breakout filter,swing,NSE stocks,4H or daily,Skip signal if breakout candle is small and volume not expanded ('small' number not given; test body < 0.5 x ATR),as base,as base,Add-on filter to the two rules above,OHLCV,partly,fewer reversals,medium
Packet_2026-11-30_01,14Juip7OXFM,How to find a PSX Multibagger in 15 minutes,R12.1 Revenue up each of last 2-3 years,investing,PSX (transferable to NSE),annual,Revenue higher than prior year for each of last 2-3 yrs,number not given,Exit if revenue flat/negative (Gemini),,Annual revenue,yes,none,high
Packet_2026-11-30_01,14Juip7OXFM,How to find a PSX Multibagger in 15 minutes,R12.2 Gross margin > 40% or well above peers,investing,PSX/NSE,annual,Gross margin > 40% OR clearly above sector average,number not given,Gross margin falls below sector average (Gemini),,"Gross margin, peer data",yes,Buffett-style quality,high
Packet_2026-11-30_01,14Juip7OXFM,How to find a PSX Multibagger in 15 minutes,R12.3 Free float 20-50% (max 60%),investing,PSX/NSE non-holding cos,quarterly,Free float between 20% and 50% (allow up to 60%); avoid float > 90% / promoter < 5-10%,number not given,number not given,Holding companies exempt,Shareholding pattern,yes,promoter skin in game,high
Packet_2026-11-30_01,14Juip7OXFM,How to find a PSX Multibagger in 15 minutes,R12.4 Long-term debt near zero,investing,PSX/NSE,annual,Long-term debt minimal/zero (ratio number not given; test LT debt/equity < 0.1),number not given,LT debt rises heavily (number not given),Short-term working-capital debt allowed,Balance sheet debt split,yes,none,medium
Packet_2026-11-30_01,14Juip7OXFM,How to find a PSX Multibagger in 15 minutes,R12.5 EPS rising or turning positive,investing,PSX/NSE,annual,"EPS > 0 and rising YoY, OR EPS turns from negative to positive",number not given,number not given,,EPS history,yes,none,high
Packet_2026-11-30_01,14Juip7OXFM,How to find a PSX Multibagger in 15 minutes,R12.6 High P/E allowed if PEG < 1,investing,PSX/NSE growth stocks,annual,"If P/E > sector average, buy only when PEG = P/E / EPS growth % < 1.0",number not given,PEG > 1 (Gemini's exit),Example Ghandhara P/E 73 vs sector 10-12,"P/E, EPS growth",yes,none,high
Packet_2026-11-30_01,14Juip7OXFM,How to find a PSX Multibagger in 15 minutes,R12.7 FCF turns positive catalyst,investing,PSX/NSE,annual,Buy when free cash flow turns from negative to positive,number not given,FCF goes back negative persistently (Gemini),,Cash-flow statements,yes,"stock can double as debt falls (DOL, Thatta Cement)",high
Packet_2026-11-30_01,14Juip7OXFM,How to find a PSX Multibagger in 15 minutes,R12.8 Market share > 80% or mono/duopoly,investing,PSX/NSE,annual,Market share > 80% or single/duopoly supplier,number not given,Strong new competitor breaks share,,Industry share data,partly,multi-year pricing power,medium
Packet_2026-11-30_01,14Juip7OXFM,How to find a PSX Multibagger in 15 minutes,R12.9 Low-penetration TAM runway,investing,PSX/NSE consumer sectors,multi-year,Sector per-capita use well below global (examples ~33-36% of global; Gemini's '<50%' threshold is derived),number not given,Saturation (number not given),"Examples cars 126 vs 350 per 1,000; chicken 6 vs 18 kg",Per-capita consumption data,partly,none,medium
Packet_2026-11-30_01,14Juip7OXFM,How to find a PSX Multibagger in 15 minutes,R12.10 Asset-light ROE vs asset-heavy book value,investing,PSX/NSE,annual,Asset-light: very high ROE (example > 100%); asset-heavy: price vs book value / asset backing,number not given,ROE collapse / asset quality drop,Classification asset-light vs heavy needed,"ROE, book value, fixed assets/sales",partly,none,medium
Packet_2026-11-30_01,14Juip7OXFM,How to find a PSX Multibagger in 15 minutes,R12.11 In-favour sector filter,investing,PSX/NSE,macro,Pick leaders in sectors helped by policy/expansion; avoid policy-hit sectors,number not given,Exit on adverse policy (contract cancellations),Qualitative,Policy news,no,none,low
Packet_2026-11-30_01,1YfnWvrPDxg,Expert Swing Trading Strategies in Hindi with 90% accuracy 🔥,R13.1 30-slot risk position sizing,other,Crypto futures / stocks,any,"Qty = (capital x risk%) / |entry - SL|, risk% = 2% to 3.33% (capital/30)",Fixed money risk per trade,Per strategy,Leverage 1x-3x only if computed size > balance,"Account equity, entry/SL",yes,survive 30 consecutive losses,high
Packet_2026-11-30_01,1YfnWvrPDxg,Expert Swing Trading Strategies in Hindi with 90% accuracy 🔥,R13.2 21 EMA pullback long,swing,Crypto / NSE stocks,number not given,"After close above 21 EMA, a red pullback candle forms without closing below 21 EMA; buy when its high is broken within next 2-3 candles",Below pullback candle low (alternatives: below 21 EMA / swing low),"30-50% at 1R, rest at 2R or trail higher-lows",Signal expires after 3 candles; timeframe number not given,OHLC,yes,90% accuracy (CLAIM),medium
Packet_2026-11-30_01,1YfnWvrPDxg,Expert Swing Trading Strategies in Hindi with 90% accuracy 🔥,R13.3 21 EMA pullback short,swing,Crypto / NSE F&O,number not given,"After close below 21 EMA, green pullback candle stays below 21 EMA; short on break of its low within 2-3 candles",Above pullback candle high (or 21 EMA / swing high),"30-50% at 1R, rest at 2R or trail lower-highs",Same,OHLC,yes,90% accuracy (CLAIM),medium
Packet_2026-11-30_01,1YfnWvrPDxg,Expert Swing Trading Strategies in Hindi with 90% accuracy 🔥,R13.4 Swing-structure trailing stop after 1R,swing,Any,same as entry TF,Existing trade that has reached 1R,Trail to latest higher-low (long) / lower-high (short),Exit on candle close beyond the latest swing point,Swing point definition number not given (test 2-bar fractal),OHLC,yes,none,medium
Packet_2026-11-30_01,1l3OEha70og,One Up on Wall Street | Chapter 1 | The Making of a Stockpicker,R14.1 Avoid fragile chain-of-events stories,investing,Any,n/a,Reject if success needs several uncertain third-party steps,number not given,Exit if thesis depends on such a chain,Qualitative,none,no,none,low
Packet_2026-11-30_01,1l3OEha70og,One Up on Wall Street | Chapter 1 | The Making of a Stockpicker,R14.2 Simple familiar growers over complex tech,investing,Any,n/a,Buy simple B2C businesses quietly expanding stores/earnings,number not given,number not given,Qualitative,"Store count, earnings",no,none,low
Packet_2026-11-30_01,1wDAhDZUP3k,Top 5 Strategies on When to Buy Sell Stocks | CA Rachana Ranade,R15.1 Morning Star reversal long,swing,NSE stocks,number not given (daily implied),"After a decline: big red, doji, big green; buy when 3rd candle engulfs or closes above 1st candle",Doji's lowest wick,Next resistance (number not given),'Big' and 'doji' need numeric definition (number not given; test doji body < 10% of range),OHLC,yes,none,medium
Packet_2026-11-30_01,1wDAhDZUP3k,Top 5 Strategies on When to Buy Sell Stocks | CA Rachana Ranade,R15.2 Evening Star reversal short,swing,NSE F&O futures,number not given (daily implied),"After an uptrend: big green, doji, big red; short when 3rd engulfs or closes below 1st",Doji's highest wick,number not given,Same definitions issue,OHLC,yes,none,medium
Packet_2026-11-30_01,1wDAhDZUP3k,Top 5 Strategies on When to Buy Sell Stocks | CA Rachana Ranade,R15.3 Head & Shoulders neckline breakdown short,swing,NSE F&O futures,number not given,Short on neckline break after LS-H-RS (shoulders roughly equal height),Right shoulder peak,Target = neckline break price - (head - neckline),Pattern detection rules needed,OHLC,partly,none,medium
Packet_2026-11-30_01,1wDAhDZUP3k,Top 5 Strategies on When to Buy Sell Stocks | CA Rachana Ranade,R15.4 Inverse H&S neckline breakout long,swing,NSE stocks,number not given,Buy on neckline breakout after inverse H&S in downtrend,Right shoulder low,Target = breakout price + (neckline - head low),Pattern detection rules needed,OHLC,partly,none,medium
Packet_2026-11-30_01,1wDAhDZUP3k,Top 5 Strategies on When to Buy Sell Stocks | CA Rachana Ranade,R15.5 Fibonacci pivot R1 breakout,swing,NSE stocks,number not given (pivot period number not given),Price holds above P then breaks R1 with strong volume (number not given),Close below P (buffer number not given),Partial at R2; rest to R3 if volume high at R2,Fibonacci pivots,OHLCV,yes,none,medium
Packet_2026-11-30_01,1wDAhDZUP3k,Top 5 Strategies on When to Buy Sell Stocks | CA Rachana Ranade,"R15.6 RSI 60 cross momentum, exit at 80",swing,NSE stocks,number not given,Buy when RSI crosses above 60,RSI back below 60 or swing low (number not given),RSI reaches 80,RSI period number not given (default 14); add time stop - RSI 80 may never come,OHLC,yes,none,medium
Packet_2026-11-30_01,1wDAhDZUP3k,Top 5 Strategies on When to Buy Sell Stocks | CA Rachana Ranade,R15.7 Triple confluence: RSI>60 + 5-day volume high + R1 break,swing,NSE stocks,number not given (daily implied),"All on same candle: RSI crosses above 60, volume > highest volume of last 5 sessions, price above P and breaks R1",Close below P,RSI touches 80 (watch R2/R3),Fibonacci pivots,Daily OHLCV,yes,none,high
Packet_2026-11-30_01,2AG5N6NhSEw,This Swing Trading Strategy was Backtested on 2000 Stocks — Here’s What Happened,R16.1 Impulse pullback limit-buy,swing,NSE stocks mcap > Rs 500 Cr,daily,"After a >=10% move (first candle low -> last candle close) within 1-4 clean candles, place buy limit at first candle low x 1.03",First candle low x 0.995,Target = high of last impulse candle,Clean = proxy needed (test: every candle close > open and upper wick < 30% of range); cancel if unfilled in 30-45 days (test 30) or SL hit before fill,"Daily OHLC, market cap history (avoid survivorship)",yes,"Win 32.7%, avg +10.8% / -3.81%, CAGR 57.3%, MDD -24.7% (5.5 yrs)",high
Packet_2026-11-30_01,2AG5N6NhSEw,This Swing Trading Strategy was Backtested on 2000 Stocks — Here’s What Happened,R16.2 30-slot equal-weight sizing,swing,NSE stocks,daily,Deploy 1/30 (3.33%) of portfolio per new trade if a slot is free,n/a,Slot freed at target or SL,Skip signals when all 30 slots used,Portfolio simulation,yes,part of above results,high
Packet_2026-11-30_01,2AG5N6NhSEw,This Swing Trading Strategy was Backtested on 2000 Stocks — Here’s What Happened,R16.3 Bull-regime filter for impulse system,swing,NSE,daily,Take impulse trades only in confirmed bull market with good breadth (definition number not given; test Smallcap 100 > 200 DMA),n/a,Pause new trades in sideways/bear regime,,"Index prices, breadth data",partly,system works best in bull phases,medium
Packet_2026-11-30_01,2G78zkuQSc0,The Heikin Ashi Trading Strategy (Simple & Effective),R17.1 HA doji + stochastic oversold reversal long,intraday,Any (forex/crypto/NSE),1 min,"Stochastic crosses up in oversold zone (level number not given, standard 20), HA doji, then 2 consecutive green HA candles with zero lower wick; buy at 2nd candle close",number not given,number not given,Stochastic settings number not given; 'weak downtrend' undefined,1-min OHLC,partly,simple & effective (no stats),medium
Packet_2026-11-30_01,2G78zkuQSc0,The Heikin Ashi Trading Strategy (Simple & Effective),R17.2 HA doji + stochastic overbought reversal short,intraday,Any,1 min,"Stochastic crosses down in overbought zone (level number not given, standard 80), HA doji, then 2 consecutive red HA candles with zero upper wick; short at 2nd candle close",number not given,number not given,Same,1-min OHLC,partly,none,medium
Packet_2026-11-30_01,2LCUse19lbk,Ace investor Rakesh Jhunjhunwala Decodes Market Excitement | Exclusive | India Today Conclave,R18.1 Avoid loss-making hype IPOs,investing,NSE new listings,annual,Avoid IPOs/stocks without earnings and with stretched valuation (cut-off number not given; proxy: negative EPS and P/S > 10),number not given,Exit at valuation-disconnect peak (number not given),,"IPO list, EPS, P/S",partly,they will correct sharply,medium
Packet_2026-11-30_01,2LCUse19lbk,Ace investor Rakesh Jhunjhunwala Decodes Market Excitement | Exclusive | India Today Conclave,R18.2 Financialisation macro overweight equity,macro,Indian equity,multi-decade,Raise equity allocation while household savings shift to financial assets,number not given,number not given,"Track SIP flows, demat accounts (proxies)","RBI household savings, AMFI SIP data",no,multi-decade bull market,low
Packet_2026-11-30_01,2jqAaEqhvuM,"Berkshire Hathaway 2022 Annual Shareholder Meeting | Edited to 1 Hour | Clear, Precise, Succinct",R19.1 Cash reserve only in short-term T-bills,other,India: 91/182-day T-bills; US T-bills,n/a,Park reserve cash in short T-bills; deploy into equities in crashes (crash definition number not given),n/a,n/a,No commercial paper / credit-risk funds,"T-bill yields, index drawdowns",partly,safety in liquidity crises,medium
Packet_2026-11-30_01,2jqAaEqhvuM,"Berkshire Hathaway 2022 Annual Shareholder Meeting | Edited to 1 Hour | Clear, Precise, Succinct",R19.2 Buyback compounders,investing,NSE/global,annual,High-earning company steadily reducing share count at fair valuation (rate number not given),number not given,Buybacks at inflated P/E or earnings fade,,"Shares outstanding history, P/E",yes,ownership rises without new capital,medium
Packet_2026-11-30_01,2jqAaEqhvuM,"Berkshire Hathaway 2022 Annual Shareholder Meeting | Edited to 1 Hour | Clear, Precise, Succinct",R19.3 Productive assets only,investing,Any,n/a,Allocate only to cash-generating assets,n/a,Zero allocation to non-productive assets (e.g. crypto),,none,partly,crypto = zero intrinsic value (opinion),medium
Packet_2026-11-30_01,2jqAaEqhvuM,"Berkshire Hathaway 2022 Annual Shareholder Meeting | Edited to 1 Hour | Clear, Precise, Succinct",R19.4 Simple durable moat ('idiot-proof'),investing,Any,n/a,"Simple business, low tech risk, pricing power",number not given,Exit when business needs genius management,Qualitative,none,no,none,low
Packet_2026-11-30_01,2jqAaEqhvuM,"Berkshire Hathaway 2022 Annual Shareholder Meeting | Edited to 1 Hour | Clear, Precise, Succinct",R19.5 High-inflation priority on skills (Gemini rule),other,macro,n/a,"If CPI > 7%, prioritise skill investment over speculative assets",n/a,n/a,Buffett made a general remark; the 7% trigger is Gemini's framing,CPI,no,none,low
Packet_2026-11-30_01,3J_MIARu9BE,Only Setup You Need for Swing Trading in 2026 | Ft. Priyank Sharma,R20.1 1H triple EMA 30/50/100 + break of structure,swing,NSE stocks/indices,1 hour,"Long: 30>50>100 EMA, price retests EMAs, then 2 consecutive 1H closes above the retest swing high. Short: 30<50<100, 2 closes below retest swing low",Retest swing low (long) / swing high (short),1.5R first target (% of position number not given); rest: exit on close beyond 50 EMA (soft) or 100 EMA (hard),Cancel if 30 EMA re-crosses before breakout; 'squeeze' and 'retest' need numeric definitions (number not given),1H OHLC,yes,only setup you need (no stats),high
Packet_2026-11-30_01,3R0CARx0jGA,How To Trade 52 Week High Stocks | 52 Week High Trading Strategy | Dhan,R21.1 52-week-high 2H MA + Supertrend swing,swing,NSE non-defensive stocks,2 hour (30-min for conservative entry),"Near 52W high (distance number not given; Gemini's 0-10% not from notes), 2H 30 MA > 100 MA, price > Supertrend(10,5): buy","2H close below Supertrend(10,5) (approx 2.5-3% risk)","Sell 70% at +3% to +3.5%; trail 30% until 2H close below Supertrend(10,5)","Exclude FMCG/IT; Supertrend (10,5) as heard - common setting is (10,3) (transcript may be wrong)","2H/30-min OHLC, sector tags, 52W high",yes,none,high
Packet_2026-11-30_01,3R0CARx0jGA,How To Trade 52 Week High Stocks | 52 Week High Trading Strategy | Dhan,R21.2 9-10 week consolidation breakout preference,swing,NSE,daily/weekly,Take signal only if prior 52W high was made >= 9-10 weeks ago,as base,as base,Add-on filter,Daily OHLC,yes,better than daily new-high stocks,high
Packet_2026-11-30_01,3R0CARx0jGA,How To Trade 52 Week High Stocks | 52 Week High Trading Strategy | Dhan,R21.3 Second-attempt ATH re-entry,swing,NSE,2 hour,"After a ~2.5-3% stop-out, re-enter when stock re-breaks ATH with fresh 2H MA + Supertrend alignment",as base,as base,Only one re-entry assumed (number not given),2H OHLC,yes,2nd attempt has higher win rate,high
Packet_2026-11-30_01,3R0CARx0jGA,How To Trade 52 Week High Stocks | 52 Week High Trading Strategy | Dhan,R21.4 ADX > 30 filter for 52W-high trades,swing,NSE,2 hour,Base setup plus 2H ADX > 30,as base,as base,ADX period number not given (default 14),2H OHLC,yes,raises win rate,high
Packet_2026-11-30_01,3ReWTQwp6gI,Swing Trading Strategy + Scanner + Backtested Data | Free.. Free.. Free..🤩,"R22.1 Weekly 10-week-low reversal, 2xATR stop, 2-week-low trail",swing,NSE F&O stocks (cash),"weekly signal, daily entry",Friday: week low (or 2-week low) = lowest of 10 weeks and close near weekly high; buy when price crosses signal-week high within 2 weeks,Entry - 2 x daily ATR(14) from signal Friday,Trail SL to previous 2 weeks' low weekly (up only); no target,'Close near high' number not given (test close in top 25% of range); cancel if no trigger in 2 weeks,"Weekly/daily OHLC, historical F&O list",yes,"5,500% return, 45% win, 1:3.2 R:R, avg hold 19 days (2015-2025)",high
Packet_2026-11-30_01,3ReWTQwp6gI,Swing Trading Strategy + Scanner + Backtested Data | Free.. Free.. Free..🤩,"R22.2 Weekly 10-week-low reversal, fixed 5% SL / 15% target",swing,NSE F&O stocks (cash),"weekly signal, daily entry",Same signal and entry as above,Entry x 0.95,Entry x 1.15,Same,Weekly/daily OHLC,yes,"2,700% return, 30% win, avg hold 16.8 days",high
Packet_2026-11-30_01,3ReWTQwp6gI,Swing Trading Strategy + Scanner + Backtested Data | Free.. Free.. Free..🤩,R22.3 Swing universe = F&O stocks only,swing,NSE,n/a,Scan only F&O-listed stocks,n/a,n/a,Use historical F&O list per date,F&O list history,yes,lower slippage,high
Packet_2026-11-30_01,3kuOQxFArvs,Warren Buffett: Why Investing Should Not Be Mathematical,R23.1 Big margin of safety (example price ~35% of value),investing,Any,n/a,Buy when price is far below intrinsic value - example 35/100; exact cut-off number not given (Gemini's <=40% is from example),Value erosion,Re-evaluate near value (Gemini's 90% level not from speaker),Intrinsic value estimate needed,"Valuation model (e.g. DCF), price",partly,none,medium
Packet_2026-11-30_01,3kuOQxFArvs,Warren Buffett: Why Investing Should Not Be Mathematical,R23.2 Runaway brand leader at reasonable price,investing,Consumer staples,n/a,Category leader with pricing power at fair/discounted valuation,number not given,Leadership lost or froth valuation,Qualitative,"Market share, valuation",partly,steady compounding,medium
Packet_2026-11-30_01,3kuOQxFArvs,Warren Buffett: Why Investing Should Not Be Mathematical,R23.3 Reject micro-detail-dependent deals,investing,Any,n/a,Act only on obvious value gap; skip deals hinging on fine print,n/a,n/a,Qualitative,none,no,none,low
Packet_2026-11-30_01,417fzjuOI8A,Rakesh Jhunjhunwala Story: How He Became So Rich & Successful In Stock Market? | Raj Shamani Clips,R24.1 Nifty forward P/E valuation view,macro,Nifty 50,monthly,Positional long when 1-yr forward P/E near/below ~18x baseline and earnings growth aligns (band number not given),Macro view invalid (number not given),Exit when forward P/E at multi-year extreme or EPS downgrades (number not given),"Sector weights Financials ~35%, Consumer ~18%","Nifty forward P/E history (NSE/brokers), EPS estimates",partly,market trades on forward P/E ~18x,medium
Packet_2026-11-30_01,417fzjuOI8A,Rakesh Jhunjhunwala Story: How He Became So Rich & Successful In Stock Market? | Raj Shamani Clips,R24.2 Hold decadal compounders,investing,NSE,10+ yrs,Stocks with 15-20%+ earnings CAGR sustainable 10+ yrs,Thesis break,Do not sell for short-term gains,,Long EPS history,partly,such stocks come 1-2 times in life,medium
Packet_2026-11-30_01,417fzjuOI8A,Rakesh Jhunjhunwala Story: How He Became So Rich & Successful In Stock Market? | Raj Shamani Clips,R24.3 No intraday / 1-2 day trades,other,Indian equity,n/a,Trade only trend/positional horizons (minimum holding number not given),n/a,n/a,Style rule,none,partly,short-term trading is a loser's game (opinion),low
Packet_2026-11-30_01,4jXGqWkt-wM,Nepal Share Market - Fundamentally Share सजिलै कसरि छान्ने ? | How to Select stock for Long term |,R25.1 Top-2 per sector by 3-yr average dividend+bonus,investing,NEPSE (adaptable to NSE dividend yield),annual,Buy top 2 stocks per sector by 3-yr average (cash dividend % + bonus share %),number not given,Exit if it drops out of sector top 3 (Gemini's rule),Bonus % is not real cash return - test cash dividend yield separately,"Dividend history, sector tags",yes,none,medium
Packet_2026-11-30_01,4jXGqWkt-wM,Nepal Share Market - Fundamentally Share सजिलै कसरि छान्ने ? | How to Select stock for Long term |,R25.2 Margin-lending stress gauge (70% of 120-day average),other,NEPSE,daily,Use price vs 120-day average to judge margin-call risk (threshold number not given),n/a,n/a,Regulatory rule: loan value = 70% of 120-day average price,Daily prices,partly,falls below 120-day avg raise margin-call unwinds,low
Packet_2026-11-30_01,4jtnT8j5cWM,Peter Lynch Proved You Don't Need Wall Street to Get Rich,R26.1 Lynch PEG < 1 fast grower,investing,Any,annual,PEG < 1.0 with strong customer momentum,number not given,number not given,Growth basis (trailing/forward) number not given,"P/E, growth estimates",yes,10-bagger potential,high
Packet_2026-11-30_01,4jtnT8j5cWM,Peter Lynch Proved You Don't Need Wall Street to Get Rich,R26.2 Buy what you know idea source,investing,Any,n/a,"Ideas from visible fast adoption in daily life, then PEG < 1 check",number not given,number not given,Qualitative,none,no,none,low
Packet_2026-11-30_01,4soyCVZkL3o,(title not given),"R27.1 PEG buy <= 0.5, sell >= 2",investing,Any (NSE),quarterly,Buy when PEG <= 0.5,number not given,Sell when PEG >= 2.0,PEG 1.0 = fair,"P/E, growth rate",yes,none,high
Packet_2026-11-30_01,4soyCVZkL3o,(title not given),R27.2 Net cash positive (cash > long-term debt),investing,Any,annual,Cash + marketable securities - long-term debt > 0 (cash/share as % of price 'significant' number not given),number not given,Exit if LT debt exceeds cash,,Balance sheet,yes,near-zero bankruptcy risk,high
Packet_2026-11-30_01,4soyCVZkL3o,(title not given),R27.3 Fast-grower crowding exit,investing,Any,quarterly,Hold fast growers (20-25% growth),number not given,Exit if any: 40+ analysts 'buy'; institutional holding > 60%; P/E > 30 with 15-20% growth; quarterly sales down 3%,,"Analyst count, FII+DII holding, P/E, quarterly sales",yes,none,high
Packet_2026-11-30_01,4soyCVZkL3o,(title not given),R27.4 Single-customer concentration avoid,investing,Any,annual,Avoid if one customer = 25-50% of sales,number not given,Exit if concentration reaches 25-50%,,Annual report customer disclosure,partly,none,medium
Packet_2026-11-30_01,4soyCVZkL3o,(title not given),R27.5 Slow-grower profit target,investing,Any,annual,Buy for dividend yield (yield level number not given),number not given,Sell after +30% to +50% price gain OR 2 consecutive years of market-share loss,,"Prices, dividends, market share",yes,none,high
Packet_2026-11-30_01,4soyCVZkL3o,(title not given),R27.6 Cyclical exit on inventory or capex surge,investing,Autos/metals/chemicals,quarterly,Buy near end of recession when cycle turns (number not given),number not given,Sell when inventory grows faster than sales OR capex budget doubles,,"Inventory, sales, capex",yes,none,medium
Packet_2026-11-30_01,4soyCVZkL3o,(title not given),R27.7 Turnaround exit on inventory 2x sales growth,investing,Turnarounds,quarterly,number not given,number not given,Exit when inventory growth >= 2 x sales growth or debt jumps (verify - not in point-by-point notes),,"Inventory, sales, debt",yes,none,medium
Packet_2026-11-30_01,4soyCVZkL3o,(title not given),R27.8 Year-end tax-loss buying window,investing,US; India adapt,seasonal,Buy quality stocks during Oct-Dec tax-loss selling (US calendar; India FY ends 31 Mar -> test Feb-Mar),number not given,number not given,,"Daily prices, YTD losers list",yes,prices artificially depressed,medium
Packet_2026-11-30_01,4soyCVZkL3o,(title not given),"R27.9 Concentrated 3-10 stock portfolio, 12-15% CAGR target",investing,Any,n/a,Hold 3-10 stocks you have an edge in,number not given,Rotate when fundamentals worsen,,Portfolio data,partly,12-15% net CAGR is good,medium
Packet_2026-11-30_01,5g3nGHlhpv0,Intraday Strategy with Backtest || 1:3 Risk To Reward || TradBuilder,R28.1 Nifty 15-min opposite-colour range breakdown short,intraday,Nifty futures (index proxy),15 min,"Two consecutive opposite-colour 15-min candles; if next candle closes below their combined low, short at that close",Combined high of the two-candle range,Target = entry - 3 x risk; time exit after 2 candles (variant A) or at 3:15 PM (variant B),Short only; signals all day (time filter number not given); test both time-exit variants and include costs,15-min Nifty futures OHLC,yes,"399 trades/54 days, avg +6.18 pts, total +463 pts (inconsistent)",high
Packet_2026-11-30_01,5gCh_fAOWYM,छुपे हुए Multibagger कैसे पहचानें?अगला Multibagger कौन?,R29.1 Multibagger quality+value screen,investing,NSE/BSE small-mid caps,semi-annual review,ROE > 15% AND ROCE > 15% AND D/E < 0.5 AND profit up every year (years number not given; test 5) AND 5Y sales CAGR > 15% AND promoter >= 50% AND P/E < industry P/E AND PEG < 1.5 AND price >= Rs 10,number not given,Review every 6 months; sell in popularity/overvaluation stage (number not given),P/B near 1 also listed (rarely compatible with ROE >15%); >= 3 yrs data,"Annual fundamentals, shareholding, industry P/E, prices",yes,finds hidden multibaggers,high
Packet_2026-11-30_01,5gCh_fAOWYM,छुपे हुए Multibagger कैसे पहचानें?अगला Multibagger कौन?,R29.2 Portfolio construction rules,investing,NSE,n/a,"Rs 1,000-5,000 per new idea; watchlist ~10; 8-12 stocks total",n/a,6-month review,,Portfolio,partly,avoids over-diversification,medium
Packet_2026-11-30_01,5gCh_fAOWYM,छुपे हुए Multibagger कैसे पहचानें?अगला Multibagger कौन?,R29.3 Lifecycle stage entry/exit,investing,Any,n/a,Buy in Ignored/early Growth stage,number not given,Sell when media/FII interest high and valuation stretched,Stage not defined numerically,"Analyst coverage, FII holding, P/E",no,none,low
```

ALL VIDEOS DONE: 29
