# Packet_2026-11-29_05 — Analysis (17 videos)

Notes on method: "(transcript may be wrong)" marks numbers that look like auto-caption errors. "number not given" = speaker gave no number. Rule IDs (V#-R#) are reused in the CSV.

---

### Video 1: How To Select Best Stocks For Swing Trading In 5 Mins | The BullRun Stocks - Shubham Agrawal | ezlmVSj1Z2Y
Useful: YES

A. Key points
1. Main method: shortlist stocks at or near their 52-week high. Speaker calls this his most important setup.
2. Tool 1, TradingView stock screener → "New High" filter → "52-week high". It returned 199 stocks on his date. Switching to "All-time high" cut the list to 133. Other options: 6-month, 3-month and 1-month highs.
3. A stock appearing on the list is not a trade. **Tradeable breakout** = the stock pauses near the big resistance (consolidation or correction), then breaks out. **Non-tradeable** = it shoots straight through without pausing. That one only goes on the watchlist, and his "fresh swing" does not activate.
4. Typical swing/momentum target: 10–20% move.
5. Tool 2, for stocks that have not broken out yet: Chartink scan "stocks near 52-week high". Default setting is 75 (within 25% of the high). He changes it to 80, meaning close ≥ 80% of the 52-week high (within 20%). Universe changed from Nifty 500 to the whole cash segment, so ETFs also show up.
6. Examples named: Usha Martin, Dr Agarwal Health Care (both at a 52-week high and an ATH). Premier Explosives (near 52-week high, not ATH). Supreme Petrochem. Hindware Home Innovation. Asha... (Mincam, transcript may be wrong). Arihant Capital. Endurance Technologies (a June 52-week high zone; listed in July; direct move, so watchlist only).
7. Fundamental check before a trade: ROE/ROCE "good" (number not given). PE "reasonable", not 500 or 5000. No debt. P/B checked (number not given). Promoter holding 75% (the maximum allowed) is good. Revenue/profit growth (number not given). A 1% margin drop meant ₹33.55 Cr lower profit in his example.
8. Low public/FII interest and a "not popular" stock (~84–85k shareholders) are treated as a positive (threshold not given).

B. Rules
- **V1-R1 52WH consolidation breakout (swing)** — Type: swing | Market: Indian cash equities | Timeframe: daily | Entry: stock is on the 52-week-high list AND traded sideways or pulled back below the 52-week-high resistance before breaking it. Buy on that breakout (base length and depth: number not given). | Stop: number not given | Exit: target 10–20% | Conditions: skip if the price broke out directly without consolidation (watchlist only). Fundamentals: debt ≈ 0, PE not extreme, promoter holding high (75% preferred). | Data needed: daily OHLC, 52-week high, a consolidation definition (e.g. N-day range < X%), fundamentals | Testable: partly (define base = e.g. ≥10 sessions within 10% range below 52WH) | Claim: swing of 10–20% | Clarity: medium
- **V1-R2 Pre-breakout watchlist scan** — Type: swing | Market: Indian cash | Timeframe: daily | Entry: watchlist only when close ≥ 0.80 × 52-week high; trade only on a later breakout per R1 | Stop: n/a | Exit: n/a | Conditions: Chartink scan, cash segment; remove ETFs/REITs manually | Data needed: daily close, 52-week high | Testable: yes (as a filter: compare forward returns of stocks within 20% of the 52WH vs. the rest) | Claim: none | Clarity: high
- **V1-R3 Straight breakout = no trade** — Type: swing | Market: Indian cash | Timeframe: daily | Entry: no entry when the 52WH/ATH is broken with no pause | Stop: – | Exit: – | Conditions: test against R1 (breakout with base vs. without) | Data needed: daily OHLC | Testable: yes | Claim: implied that direct breakouts are worse for fresh entries | Clarity: medium
- **V1-R4 Fundamental gate for swing picks** — Type: investing/swing filter | Market: Indian cash | Timeframe: annual/quarterly | Entry: debt-free, promoter holding ≈ 75%, PE "not 500+", ROE/ROCE good (number not given), growing sales/profit | Stop: – | Exit: – | Conditions: – | Data needed: fundamentals, shareholding | Testable: partly | Claim: none | Clarity: low

C. Forecasts to track: Endurance Technologies, Premier Explosives, Supreme Petrochem and Arihant Capital "may break out" of their 52WH zone (no time frame; video date ~Sept, year not given).

D. Comment: This is the standard 52-week-high momentum filter, which has academic support (George & Hwang). The useful part is the "must consolidate before breakout" condition, but it is undefined, and no stop is given. Fundamentals are vague and could be skipped in a backtest.

---

### Video 2: How To Find Multibagger Stocks Before Everyone Else | Philip Fisher's Secret Formula PART 2 | Neeraj Bajpai | f47H_mVhi0k
Useful: PARTLY

A. Key points
1. Fisher (1954): avoid crowded stocks. Buy growth companies before the "financial community" notices them; afterwards the re-rating is gone.
2. A high PE can be justified. If a company compounded at 30% CAGR for 10 years and you expect another 10 years at 30%, its PE should be high and can stay high.
3. Asset-light businesses (examples: A.C. Nielsen, NSE) pay high dividends (NSE ~70% payout, per speaker) and so deserve high valuations.
4. Hidden-value event: Motorola, 12→13 March 1974. Stock from $48 to an amount not given; "2025%" (transcript may be wrong; likely ~20–25%) after selling its loss-making TV business to Matsushita; "20%" also mentioned.
5. **Neeraj's own formula**: when a stock moves sharply (~20%, the threshold is unclear in the transcript) in one day on sudden news, assume it will move at least 50% further in the same direction. Example: HUL traded ₹235–250 for 7–8 years, rose 35% in one day on 8:30 am buyback news, and "never looked back". He claims 20 such examples and says "go all in" (flag: reckless sizing).
6. Texas Instruments 1962: management warned of a downturn. The stock fell 80% and sector peers fell 60%. It recovered past the old high in 2–3 years, so buyers near the low made 100–200%+.
7. After every crash or war (1929, 1944, 1950, 1873 as said), the economy and stocks rebound. Buy good stocks at opportunity times, but don't trade in and out repeatedly.
8. Hold a small number of solid growth companies (number not given), not 50–200 stocks.
9. Some good companies currently have dividend yields of 5–6% ("throwaway prices", no names).
10. Qualitative Fisher checks: employee relations, R&D → profit → reinvestment loop, and capital allocation.

B. Rules
- **V2-R1 News-shock continuation** — Type: positional/event | Market: Indian cash | Timeframe: daily | Entry: buy at close (or next open) after a single-day move ≥ ~20% (transcript may be wrong) driven by unexpected corporate news such as a buyback | Stop: number not given | Exit: target ≥ +50% further from the event price | Conditions: news-driven, not illiquid manipulation; also applies to downside shocks (sell/avoid) | Data needed: daily returns, corporate announcements | Testable: yes (event study on NSE ≥20% one-day moves with announcements) | Claim: at least 50% further move; "20 examples found" | Clarity: medium
- **V2-R2 Growth-justified PE** — Type: investing | Market: Indian equities | Timeframe: multi-year | Entry: do not reject a stock for high PE if 10-year profit CAGR ≥ 30% and the outlook is for similar growth | Stop: – | Exit: – | Conditions: growth sustainability judged qualitatively | Data needed: 10y EPS history, PE | Testable: partly | Claim: such stocks keep high PE and keep compounding | Clarity: medium
- **V2-R3 Buy after a guidance-driven crash in quality growth** — Type: investing | Market: equities | Timeframe: 2–3 years | Entry: quality growth stock falls ~60–80% on management warning of a cyclical downturn | Stop: number not given | Exit: prior high (2–3 years) | Conditions: business intact | Data needed: prices, guidance news | Testable: partly | Claim: TI 1962 −80% then new high in 2–3 years | Clarity: low
- **V2-R4 Avoid crowded stocks / buy before institutional discovery** — Type: investing | Market: equities | Timeframe: years | Entry: low institutional/analyst coverage + growth | Stop: – | Exit: – | Conditions: number not given | Data needed: FII/DII holding, analyst count | Testable: partly (low-coverage portfolio vs. high) | Claim: re-rating when discovered | Clarity: low

C. Forecasts to track: none dated.

D. Comment: The "≥50% further after a news shock" rule is the only new testable idea. It is also a classic overfit anecdote (HUL), and "go all in" is dangerous. The Motorola numbers are garbled. The rest is Fisher qualitative philosophy.

---

### Video 3: The Multibagger Investing Strategy Nobody Teaches You | Kushal Lodha #412 | fWPJ6Fnh0mk
Useful: PARTLY

A. Key points
1. Common screener the host proposes: 3-year sales growth > 15%, PE < 30, ROCE (3-year average) > 20%, D/E < 1, market cap > ₹5,000 Cr.
2. Guest: that screen is "most overrated" because every input is backward-looking. It would have rejected Hitachi Energy (average PE > 200), GE Vernova (average PE > 100) and similar AI/power winners.
3. Look for structural change instead. Example: a new segment (aerospace) grew ~100% QoQ for 2 quarters while the core grew 10–12%. Another: a company with revenue ₹876 Cr and order book ₹5,000 Cr. Azad Engineering revenue ~₹600 Cr. A component maker with 6% global market share.
4. Screening framework: **Complexity, Uniqueness, Optionality**. Example: Amara Raja/"Emta"-type firm (transcript unclear) gained nuclear and AI optionality.
5. High PE → cheap capital loop. A ₹2,000 Cr company rises 3× to ₹6,000 Cr in 1–1.5 years. It raises ₹500 Cr via QIP with 8% dilution (at ₹2,000 Cr it would have needed 25%). Capex → earnings show up ~2 years later → growth sustains the high PE.
6. Don't fix PEG < 1 as a hard rule. A bottleneck business growing 25–30% for 10–15 years at PE 100 will never show PEG < 1 or < 2.
7. Theme mapping via government focus: Bharatmala (2017–18) → road EPC; defence import bans + 75% of the capital outlay reserved for Indian companies → BEL, HAL, Data Patterns, Astra Microwave, Apollo Micro all rallied. After Operation Sindoor defence capex rose ~25%. AI bottleneck = power (uninterrupted supply for data centres). China+1 supply-chain diversification. One company had 51% of order flow from a new theme.

B. Rules
- **V3-R1 Baseline quality screen (to test against)** — Type: investing | Market: Indian equities | Timeframe: annual rebalance | Entry: 3y sales CAGR > 15%, PE < 30, 3y avg ROCE > 20%, D/E < 1, mcap > ₹5,000 Cr | Stop: – | Exit: rebalance yearly | Conditions: – | Data needed: fundamentals history | Testable: yes | Claim: guest claims it misses multibaggers (test vs. same screen without the PE cap) | Clarity: high
- **V3-R2 No PE cap for structural-growth names** — Type: investing | Market: Indian equities | Timeframe: multi-year | Entry: same quality filters but no PE limit; require a new segment growing ≥ 100% YoY or an order book/revenue ratio ≥ ~5× (876→5,000 example) | Stop: – | Exit: number not given | Conditions: structural tailwind | Data needed: segment data, order book | Testable: partly | Claim: high-PE stocks stay high-PE while tailwind + growth persist | Clarity: medium
- **V3-R3 Cheap-capital re-rating** — Type: investing | Market: Indian small/mid caps | Timeframe: 2–3 years | Entry: after a ≥3× mcap rise, company raises equity (QIP) with ≤ ~8% dilution for growth capex | Stop: – | Exit: number not given | Conditions: tailwind sector | Data needed: QIP data, dilution %, capex | Testable: partly (event study: returns 2 years after low-dilution QIPs) | Claim: earnings/sales accelerate ~2 years after capex | Clarity: medium
- **V3-R4 Government-capex theme following** — Type: investing/macro | Market: India | Timeframe: years | Entry: buy sector leaders when the govt mandates domestic procurement (e.g. 75% to Indian companies) or capex rises sharply (+25% defence) | Stop: – | Exit: number not given | Conditions: payment certainty | Data needed: budget data, sector index | Testable: partly | Claim: whole sector rallies | Clarity: medium

C. Forecasts to track: defence capex and power (AI data centre bottleneck) beneficiaries keep growing (no date). China+1 flows to India (no date).

D. Comment: A useful critique of static screens, with a concrete QIP-dilution mechanism. The weakness is survivorship bias: the high-PE examples all worked, and many high-PE stocks de-rated. "Optionality" is not quantified.

---

### Video 4: The Indexing Question: Should SpaceX, OpenAI and Anthropic be in the S&P 500? | Aswath Damodaran | fbesNIjd_pY
Useful: PARTLY

A. Key points
1. S&P 500 float-adjusted market cap at the 15 June 2026 close ≈ $63.5 trillion. The S&P 500 is > 80% of total US equity market cap (of 5,000–6,000 US stocks).
2. In the 25 years of this century, in only 3 years did more than 50% of active managers beat the S&P 500.
3. In 2025, 95.5% of active large-cap growth funds underperformed their index. At 10+ years no category has > 50% beating. At 20 years > 90% underperform in nearly every category. Index beats ~60% of funds short term and ~93% long term (as said).
4. Passive is now > 60% of money. His forecast: passive will level off at 60–70%, not 100%.
5. The small-cap premium (20th-century) "seems to have disappeared". Technology disruption makes businesses winner-take-all.
6. Equal-weight S&P 500 may be a better index to use. Backward-looking PE comparisons ("15× is high") are flawed because the index composition changes.
7. S&P 500 eligibility: float > 10%, positive earnings over the 4 quarters before inclusion, large mcap. A week before the SpaceX IPO, S&P said it will not change the rules, so SpaceX will not be considered for at least 12 months.
8. If included, SpaceX weight ≈ 3–4% based on float. He argues the trillion-dollar companies should be included and that the "hidden risk to retirees" argument is weak.

B. Rules
- **V4-R1 Prefer index over active funds** — Type: investing | Market: US (test also on Indian MFs vs Nifty) | Timeframe: 10–20 years | Entry: buy a low-cost index fund instead of an active fund charging 1–2% | Stop: – | Exit: – | Conditions: – | Data needed: SPIVA-type data (SPIVA India for local) | Testable: yes | Claim: > 90% of active funds underperform over 20 years | Clarity: high
- **V4-R2 Equal-weight vs cap-weight** — Type: investing | Market: US/India | Timeframe: long-term | Entry: consider an equal-weight index (e.g. Nifty 50 EW) | Stop: – | Exit: – | Conditions: high concentration in mega caps | Data needed: index returns | Testable: yes | Claim: may better represent the market (no return claim) | Clarity: medium
- **V4-R3 Small-cap premium is gone** — Type: macro/factor | Market: US | Timeframe: decades | Entry: do not overweight small caps expecting a premium | Stop: – | Exit: – | Conditions: – | Data needed: size-factor returns | Testable: yes | Claim: small-cap premium disappeared post-20th century | Clarity: medium

C. Forecasts to track
- Passive share of US assets plateaus at 60–70% (no date; check yearly).
- SpaceX not eligible for the S&P 500 for ≥ 12 months after its IPO (IPO date not given; check by mid-2027).

D. Comment: Mostly facts and market structure, not trading rules. The active-vs-passive stats are worth checking against SPIVA India. The "small-cap premium gone" claim is a strong statement, but no data is shown here.

---

### Video 5: How to Select Penny Stocks [MY STRATEGY] | Neeraj Joshi | fj7g3lup3xY
Useful: YES

A. Key points
1. Definition: US penny stock < $5 (Investopedia). Indian usage < ₹10, but he screens for price < ₹1 (said repeatedly; this may be a mis-hearing of ₹10, so transcript may be wrong).
2. Screener.in query steps and resulting counts:
   - price filter → 180 stocks
   - low debt (D/E threshold number not given) → 130
   - ROE > 15% and ROCE > 15% → 24
   - promoter holding > 30% → 22
   - pledged % < 5 → 21
   - profit growth > 10%
   - average volume 1 year > 2 lakh AND average volume 1 month > 2 lakh
3. Promoter > 50% is the textbook ideal, but few small companies have it, so he uses 30%.
4. Volume reason: low volume → manipulation (pump & dump) and possible inability to exit. The 1-month filter catches a one-off 50-lakh volume spike. For ₹500–1,000 stocks, 50–60k volume would suffice.
5. Industry PE = average PE of the top 3–4 companies in the sector. Compare the company PE to it.

B. Rules
- **V5-R1 Penny-stock quality screen** — Type: investing | Market: Indian cash (small/micro) | Timeframe: annual/quarterly re-screen | Entry: price < ₹1 (or ₹10; transcript may be wrong) AND D/E low (number not given; suggest < 1) AND ROE > 15% AND ROCE > 15% AND promoter holding > 30% AND pledged < 5% AND profit growth > 10% AND avg volume 1Y > 200,000 AND avg volume 1M > 200,000 | Stop: number not given | Exit: number not given | Conditions: – | Data needed: Screener.in fundamentals, volume history, shareholding | Testable: yes | Claim: avoids manipulated/illiquid penny stocks | Clarity: high
- **V5-R2 Liquidity double check** — Type: other (filter) | Market: Indian cash | Timeframe: daily volume | Entry: require both 1Y and 1M average volume > 2 lakh shares for sub-₹10 stocks (≥50–60k for ₹500–1,000 stocks) | Stop: – | Exit: – | Conditions: – | Data needed: volume | Testable: yes | Claim: filters pump-and-dump | Clarity: high
- **V5-R3 PE vs industry PE** — Type: investing | Market: Indian | Timeframe: – | Entry: company PE ≤ average PE of the top 3–4 sector peers | Stop: – | Exit: – | Conditions: – | Data needed: PE of peers | Testable: yes | Claim: cheaper vs peers | Clarity: high

C. Forecasts to track: none.

D. Comment: This is a clean, fully specified screen and easy to backtest. Logic issue: share price alone means nothing (₹1 vs ₹10 is about face value or split history). Liquidity in shares, not ₹ value, is a weak filter at ₹1 (2 lakh shares ≈ ₹2 lakh turnover). Use a turnover (₹) filter instead.

---

### Video 6: (title not given) | (channel not given) | gAhXHNjD0LY
Useful: NO — Gemini notes are correct. The video only defines uptrend (higher highs/higher lows), downtrend and sideways, and says positional longs should be in uptrends. There are no numbers or parameters, so it is generic.

---

### Video 7: ऐसे सीखें Fundamentals Analysis करना किसी भी Stock का | Fundamentals Analysis In Groww App | Demat Manish | gJiHSUKH9Ss
Useful: PARTLY (basic education; one simple rule)

A. Key points
1. ROE = net profit / equity (example output 0.2 = 20%).
2. EPS example: SBI ₹6.05 per share (transcript may be wrong; SBI EPS is far higher).
3. PE example: SBI "0.84" / "10.84" (transcript may be wrong; probably ~10.84). PE 20 = paying ₹20 for ₹1 of earnings.
4. Compare PE only within the sector. Company PE at or below industry PE = good.
5. D/E = total debt / total equity. 10 Cr / 2 Cr = 5 (500%, very leveraged). 2 Cr / 10 Cr = 0.2 (20%).
6. Dividend % is on face value, not price. 100% on FV ₹1 = ₹1/share; 500% = ₹5/share (transcript says "₹5000000", which is wrong).

B. Rules
- **V7-R1 PE ≤ industry PE** — Type: investing | Market: Indian | Timeframe: – | Entry: company PE ≤ sector PE | Stop: – | Exit: – | Conditions: same-sector peers | Data needed: PE, industry PE | Testable: yes | Claim: cheaper stock | Clarity: high
- **V7-R2 Low D/E preference** — Type: investing | Market: Indian | Timeframe: – | Entry: prefer low D/E (threshold number not given; 0.2 shown as healthy, 5 as bad) | Stop: – | Exit: – | Conditions: – | Data needed: balance sheet | Testable: partly | Claim: – | Clarity: medium

C. Forecasts to track: none.

D. Comment: These are textbook definitions. The only useful note is that dividend % is on face value. The PE-vs-industry rule ignores the quality/growth differences that video 3 stresses.

---

### Video 8: How To Do Fundamental Analysis Like a Pro | Markets By Motilal Oswal | gio3DyEf2J8
Useful: NO — It is generic, with no thresholds (mentions PE, ROE, debt, margins, and that management matters). The only claim is that "fundamental analysis removes 90% of low-quality stocks" (untestable as stated). It notes that high ROE is not always strong (implied: debt-inflated).

---

### Video 9: How to Find Multibagger Stocks at an Early Stage? | Investing With Upsurge (ft. Vivek Mashrani) | gmBPO99yq1A
Useful: YES

A. Key points
1. Techno-funda, bottom-up-to-sector. A daily screen flags individual stocks with price-volume action (price spike plus volume spike). When stocks from the same sector keep recurring (defence; power/transformers in 2022), that sector is selected.
2. Sector filter: sector sales growth ≥ 10–12% if targeting ~25% profit growth and 25% compounding. Pick companies growing faster than the sector or gaining share. Examples: defence sector growing 20–22%, BDL 40%; a solar company (2025) with revenue +38% YoY and profit +52% YoY.
3. Portfolio: Core 70% / Satellite 30%. Core = consistent compounders with earnings growth ≥ 15%, ROCE ≥ 15%, a competitive advantage and sector tailwinds.
4. Screen: 3–5-year sales growth ≥ 9–10%. Profit growth 10–15% ideal. Operating margin as a moat proxy. ROE/ROCE ≥ 15%.
5. **Relative-strength filter**: the stock's drawdown from its 52-week high must be smaller than the market's (market −20% → stock less than −20%). In a recovering market the stock must be ≥ 10–20% above its 52-week low, so you don't buy at an extreme low.
6. Technical status colours: Green = breakout, actionable. Blue = initial turnaround that needs confirmation (high risk, overhead supply from trapped holders). Red = exit, even for core holdings. Re-enter when it turns green again (example: Divi's exit on consolidation then re-entry).
7. Price-volume action leads news. Example: reversal began in March, confirmation in June at ₹879, ~20% higher by the ~20 July result.
8. Win rate 50–60% is enough with good reward:risk. Aim to exit fast in big downtrends and ride uptrends. No averaging down.
9. Uses ChatGPT/AI tools to ask for "earnings growth triggers".
10. Framework acronym (letters partly lost): M = Mega trends (AI, power, consumption), plus Price-Volume Action = demand. The rest was not captured.

B. Rules
- **V9-R1 Sector discovery via recurring price-volume breakouts** — Type: positional | Market: Indian cash | Timeframe: daily scan, holding months | Entry: when ≥ N stocks (number not given) from one sector show price spike + volume spike over a series of days, research that sector and buy the leaders on breakout | Stop: technical "red" signal (definition not given) | Exit: red trigger | Conditions: sector growth ≥ 10–12% | Data needed: daily price/volume, sector mapping | Testable: partly (define spike, e.g. volume ≥ 2× 50-day avg + close at a 52WH) | Claim: early identification of sector trends (defence, power 2022) | Clarity: medium
- **V9-R2 Relative-strength drawdown filter** — Type: positional/investing | Market: Indian cash | Timeframe: daily/weekly | Entry: % below 52-week high (stock) < % below 52-week high (Nifty/benchmark) AND stock ≥ 10–20% above 52-week low | Stop: number not given | Exit: number not given | Conditions: combine with fundamentals | Data needed: 52-week high/low for stock and index | Testable: yes | Claim: picks relative-strength leaders | Clarity: high
- **V9-R3 Core quality screen** — Type: investing | Market: Indian | Timeframe: multi-year | Entry: earnings growth ≥ 15%, ROCE ≥ 15%, 3–5y sales growth ≥ 9–10%, profit growth 10–15%+, stable/high operating margin | Stop: technical red exit | Exit: red trigger, re-enter on green | Conditions: 70% of portfolio | Data needed: fundamentals, price | Testable: yes (with a proxy red signal, e.g. close < 200 DMA) | Claim: 25% compounding target | Clarity: medium
- **V9-R4 Company outgrows sector** — Type: investing | Market: Indian | Timeframe: annual | Entry: company sales growth > sector sales growth (sector ≥ 10–12%) | Stop: – | Exit: – | Conditions: – | Data needed: sector aggregate sales | Testable: yes | Claim: higher win probability | Clarity: high
- **V9-R5 Exit-and-re-enter trend overlay on investments** — Type: positional | Market: Indian | Timeframe: weekly | Entry: green (breakout) | Stop: red trigger | Exit: red trigger, even for core | Conditions: definitions not given | Data needed: price | Testable: partly | Claim: protects from big downtrends | Clarity: low

C. Forecasts to track: none dated (themes AI, power, consumption, defence as long-term trends).

D. Comment: The relative-strength-vs-market drawdown filter is concrete and testable. Using cross-stock price-volume clustering to find sectors is a novel and testable idea. The weakness is that the green/blue/red signals are a black box (proprietary), so the exits cannot be replicated.

---

### Video 10: Deconstructing the AI Trade: Market Meltdown, Correction or Clean up? | Aswath Damodaran | gyMFGRFfaKw
Useful: PARTLY

A. Key points
1. On the selloff Thursday (week ending Friday 6 Nov 2026): Nasdaq −6%, S&P 500 −4%. On that one day the AI group (~25–30 companies) lost ~$1.8 trillion of market cap.
2. AI companies: +249% collectively over 4 years. Sub-groups +374% and +364% (from a small base). The "builder" business is still ~+180%.
3. First 9 months of 2026: AI companies +35%. In the 5 weeks from the end of Q3 to 6 Nov, chip companies gave back 22% and electrical 26%. YTD still +16%, above the market.
4. He bought Nvidia when it had fallen ~40–50%, valuing it as undervalued.
5. Big-market delusion: overconfident founders and VCs over-invest in AI, so collective overinvestment and losses are likely.
6. Market timing warning: those who predicted the dot-com correction in 1996 lost more by being out than the crash cost.
7. A company (likely OpenAI, as said) announced an annual revenue run-rate of $80 billion in October.
8. Post-election, data centres look harder to build. He raises his "margin drag" assumption from 5% to 7.5% in valuation.
9. If AI delivers productivity, all groups benefit to differing degrees, so stop treating "the AI trade" as one trade.

B. Rules
- **V10-R1 Buy quality on a 40–50% drawdown if intrinsic value > price** — Type: investing | Market: US/global (applicable to India) | Timeframe: years | Entry: drawdown 40–50% from peak AND own DCF value > price | Stop: – | Exit: when price > value (number not given) | Conditions: well-run company | Data needed: prices, DCF inputs | Testable: partly (drawdown part testable) | Claim: undervalued after fall | Clarity: medium
- **V10-R2 Don't time a bubble call** — Type: macro | Market: any | Timeframe: years | Entry: stay invested rather than exit early on bubble fears | Stop: – | Exit: – | Conditions: – | Data needed: index history | Testable: yes (cost of exiting at different early dates, e.g. 1996 vs 2000) | Claim: being out early cost more than the crash | Clarity: medium

C. Forecasts to track: AI-sector overinvestment leads to losses for many players (no date). Data-centre buildout slows after the Nov 2026 election (track 2027 capex announcements).

D. Comment: The value here is the sub-group performance split (chips vs electrical vs builders) as a monitor. The trading content is thin. The 1996 point is a useful counter to "sell everything" calls.

---

### Video 11: Breaking Down My Investment Portfolio | Ben Felix | h3ajVyC5vJc
Useful: PARTLY

A. Key points
1. Over the full sample, 69.7% of funds trailed a simple S&P 500 ETF.
2. ~1/3 of his portfolio is in Canadian stocks (market weight ~3%), a deliberate home bias.
3. Factor tilts follow Fama-French 2015 (5-factor: size, value, profitability, investment).
4. 100% equity for life. A 2025 paper supports a diversified all-equity portfolio of ~1/3 domestic and 2/3 international for most people across the life cycle.
5. Private equity has returned about the same as public equity after fees since at least 2006 (Phalippou).
6. Happiness research: a 4× income difference has about the same effect as caregiving, about 2× the effect of being married, and less than 1/3 of the weekend or headache effects (as said).

B. Rules
- **V11-R1 All-equity 1/3 domestic, 2/3 international** — Type: investing | Market: global (for India: Nifty/Indian equity 1/3, international 2/3) | Timeframe: lifetime | Entry: hold the allocation, rebalance (frequency not given) | Stop: – | Exit: – | Conditions: long horizon, able to bear volatility | Data needed: index returns | Testable: yes | Claim: supported by a 2025 paper vs stock-bond mixes | Clarity: high
- **V11-R2 Factor tilt (small, value, profitable, conservative-investment)** — Type: investing | Market: global/India | Timeframe: decades | Entry: overweight small value + high profitability + low asset growth | Stop: – | Exit: – | Conditions: – | Data needed: factor data | Testable: yes (Indian factor data, e.g. IIMA) | Claim: higher expected returns | Clarity: medium
- **V11-R3 Skip private equity** — Type: investing | Market: any | Timeframe: – | Entry: no PE fund premium expected | Claim: PE returns ≈ public equity net of fees since 2006 | Testable: yes | Clarity: high | Stop/Exit: –

C. Forecasts to track: none.

D. Comment: The 1/3-2/3 all-equity rule conflicts with Indian investors' tax and currency setup (LRS limits, FX cost), but it is still a testable allocation. It also contradicts Damodaran's "small-cap premium gone" (video 4), which is worth testing which is right in Indian data.

---

### Video 12: How to pick TOP PERFORMING STOCKS?! | Long Term Investing 2023 | warikoo | hAxAQd8oL4Y
Useful: PARTLY

A. Key points
1. Alpha = stock return − index return (index +10%, stock +15% → alpha 5).
2. Beta = sensitivity. Beta 0.7: market +5% → stock +3.5%, and market −5% → stock −3.5%. Negative beta moves opposite to the market.
3. 2×2 matrix: low alpha/low beta = pointless. High alpha/high beta = "dangerous", exciting (crypto-like, 40% daily moves). High alpha/low beta = ideal. Index fund (Nifty 50) = average alpha, beta ~1, for passive investors.
4. Tickertape screener: alpha is calculated from 104 weekly closes (2 years) vs. benchmark. Filters: alpha ≥ 1 (as said); beta low; sort by highest alpha.
5. Examples: Apar Industries 1-month +25%, 1-year +313%, beta 0.68 (heard "68"; transcript may be wrong). Another stock with beta 1.01. Another with beta ~0.5 ("only half falls"). Capri Global was mentioned.

B. Rules
- **V12-R1 High-alpha / low-beta screen** — Type: investing | Market: Indian cash | Timeframe: 2-year lookback (104 weekly bars) | Entry: alpha (2y, weekly) ≥ 1 (sorted descending) AND beta < 1 (exact cut-off number not given; examples 0.5–0.7) | Stop: number not given | Exit: number not given | Conditions: Tickertape-style definitions | Data needed: 104 weekly closes, benchmark | Testable: yes (but alpha is past return = momentum) | Claim: better risk-adjusted returns | Clarity: high

C. Forecasts to track: none.

D. Comment: In practice this is a momentum + low-volatility screen (both documented factors), so it is worth testing. Weakness: 2-year historical alpha is not persistent by default, and the "high alpha" stocks shown had just run +313%, which risks mean reversion.

---

### Video 13: Ultimate Valuation Masterclass By Raamdeo Agrawal | Wise Owl Wealth (WoW) | hfsgVrKedJM
Useful: YES

A. Key points
1. 2000–2018: Infosys profit CAGR 25% but stock return ~8%/yr. Maruti profit CAGR 18% but return ~30%/yr. The starting PE differential (Infosys very high in 2000) decides returns.
2. Historical valuation: in the US, investors once required dividend yield > bond yield (bond 8% → demand 9–10% dividend yield) for 15–20 years. Bond math example: 8% coupon on a ₹1,000 bond priced for a 10% yield = ₹877 (as said).
3. QGLP triangle target: ROE 25%, earnings growth 25%, PE 25 → ~25% return vs index ~15% (≈10% outperformance).
4. Cost of equity ≈ 13–13.5%. Sensex from 1 Jan 1986 ≈ 13.5% CAGR (transcript says "135%", wrong). Alternative: 8% risk-free + 5% ERP = 13%. DCF terminal growth 8%.
5. FCF = earnings − growth capex. Growth capex = ΔPAT / ROE. For 20% earnings growth: ROE 25% needs ₹80 (transcript says "20 bucks", likely wrong) of capital for ₹20 extra profit, ROE 20% needs ₹100, ROE 15% needs ₹133.
6. Example: growth 20% + ROE 25% → steady positive FCF. Growth 30% + ROE 14% → negative FCF accumulates. The high PE is then paying for FCF beyond 10–15 years.
7. **ROE < CoE → growth destroys value.** If ROE = 10% with CoE 13%, zero growth is best: value = 1/0.13 ≈ 7.7× earnings (transcript "770"). ROE = CoE → growth is value-neutral.
8. Companies with 12–13% ROE growing 40–60% "should" trade at PE 7–10 but trade at 40–60, so either ROE rises or the valuation collapses. 60–70% of the market has ROE below CoE.
9. Growth adds value only when ROE > CoE. Above that the PE rises exponentially with growth. Above ~40% ROE, extra ROE adds little because FCF is capped at 100% of profit.
10. Marginal effects:
    - ROE 30→31% adds ~1% value; ROE 16→17% adds ~12%.
    - +1% growth at a high-ROE company growing 10% adds ~7%; at ROE 16% and 20% growth it adds ~3%.
    - So low-ROE companies should raise ROE, and high-ROE companies should raise growth.
11. Persistence: of 136 companies with ROE > 13% in 1998, only 22 sustained it every year (to ~2018). Sustained 25–30% growth for 10–15 years is rarer than the market assumes. Example: DMart ("Dio", transcript may be wrong) built the franchise first, then growth (reported 20% this quarter).

B. Rules
- **V13-R1 ROE must exceed cost of equity** — Type: investing | Market: Indian | Timeframe: annual | Entry: only buy growth companies with sustained ROE > 13% (CoE) | Stop: – | Exit: sell/avoid if ROE < 13% while PE > ~10 | Conditions: – | Data needed: ROE history, PE | Testable: yes | Claim: low-ROE high-growth names will de-rate or fail | Clarity: high
- **V13-R2 QGLP 25/25/25 triangle** — Type: investing | Market: Indian | Timeframe: 3–5 years | Entry: ROE ≥ 25%, expected earnings growth ≥ 25%, PE ≤ 25 | Stop: – | Exit: number not given | Conditions: – | Data needed: ROE, consensus/hist EPS growth, PE | Testable: yes (using trailing growth as a proxy) | Claim: ~25% CAGR, ~10% over index (15%) | Clarity: high
- **V13-R3 Fair-PE ceiling for low-ROE growers** — Type: investing | Market: Indian | Timeframe: multi-year | Entry: avoid if ROE 12–13% and growth 40–60% with PE 40–60 (fair 7–10) | Stop: – | Exit: – | Conditions: – | Data needed: ROE, growth, PE | Testable: yes (forward returns of this bucket) | Claim: valuation collapses unless ROE rises | Clarity: high
- **V13-R4 Starting PE beats earnings growth** — Type: investing | Market: Indian | Timeframe: 10–18 years | Entry: prefer moderate-PE compounders over very-high-PE ones even with higher growth | Stop: – | Exit: – | Conditions: – | Data needed: PE, EPS history | Testable: yes | Claim: Infosys 25% growth → 8% return, Maruti 18% growth → 30% return (2000–18) | Clarity: medium
- **V13-R5 FCF sanity via growth capex** — Type: investing | Market: any | Timeframe: annual | Entry: require (earnings growth / ROE) < 1, i.e. growth capex < earnings, so FCF stays positive | Stop: – | Exit: – | Conditions: – | Data needed: ROE, growth, FCF | Testable: yes | Claim: negative FCF builds when growth >> ROE | Clarity: high

C. Forecasts to track: popular 12–13% ROE companies growing 40–60% at 40–60 PE will de-rate unless ROE improves (no date).

D. Comment: This is the best conceptual content in the packet and directly codable (value = f(ROE, g, CoE)). Weakness: the CoE of 13% is a judgement call (he says it could be 9–12%), and the results are sensitive to it. ROE persistence data is strong support for mean-reversion assumptions.

---

### Video 14: How to Find Multibagger Stocks in 2025 | Here's How The Rich Invest Their Money | Financially Free™ | hiL1mM9o6KU
Useful: YES

A. Key points
1. Strategy: an **earnings breakout / surprise**. Buy when a result shows a multi-quarter high in top line AND operating profit, with margin expansion. Example: margin ~9–10% → ~14% in the Dec 2023 quarter.
2. Entered after the post-result gap-up at ~₹245–246. The stock is now ~₹800 (3–4×). It went nowhere for some months after entry (number of months garbled). The next quarter was even better (revenue ~₹496 → ~₹600, transcript may be wrong) and margins "went through the roof". Theme: solar pumps (Shakti Pumps implied).
3. Check whether growth will sustain for the next 3–4 quarters (PPT, concall). Ask whether the margin level is sustainable for that business.
4. A pre-result rally hints at insider knowledge. A buyer on the gap-up may only be ~5% in profit.
5. If you allocate heavily without knowing the story, you need a price-based exit. Otherwise you may be down 40% before realising the earnings were one-off.
6. Allocation: mid/small-cap portfolio of 30–35 stocks at ~3–3.5% each; ~30 stocks is the "sweet spot". At 10% per stock you need a very high hit rate, because 30–40% falls in a few names hurt badly. He moved from 50 stocks to 25–30.
7. Small/micro caps are VC-like. The hit rate is low, but a few winners can give 20–30% portfolio CAGR (claim).
8. Second example (a "D... tools/space" company, name garbled): margin 14% → 20%, YoY top line 46 → 6x (transcript may be wrong), reasonable valuation, some marquee investors.
9. Trans-steel/Transteel Seating example: PE 12. News came ~1 month ago at ₹65, the stock fell to ₹45, then rose back to ₹75 in 4 days on lifetime-high volume. Daily value traded is only ~₹9–13 Cr, so it is illiquid and can move −40% / +100%. Allocate small and keep an eye on the exit.
10. Marquee-investor names are not a reason to buy. They may put 0.1–0.5% of their capital in while retail puts 5–10%.

B. Rules
- **V14-R1 Earnings breakout entry** — Type: positional | Market: Indian small/mid caps | Timeframe: quarterly results | Entry: buy on the result day (gap-up acceptable) when quarterly revenue AND operating profit are both ≥ the highest of the prior N quarters (N not given; "multi-quarter high") AND operating margin expands (e.g. +4 pts, 10%→14%) | Stop: price-based exit (number not given; implied before −40%) | Exit: if growth not sustained in the next 1–3 quarters, or margin judged unsustainable | Conditions: understand the driver (concall/PPT); position 3–3.5% | Data needed: quarterly results, daily prices | Testable: yes (post-earnings-announcement drift study, e.g. N = 8 quarters) | Claim: multibagger potential (3–4× example) | Clarity: medium
- **V14-R2 Position sizing for small caps** — Type: investing (sizing) | Market: Indian small/mid | Timeframe: – | Entry: 25–35 stocks at ~3–3.5% each | Stop: – | Exit: – | Conditions: lower allocation for illiquid or unclear stories | Data needed: portfolio | Testable: yes (simulation) | Claim: ~30 is the sweet spot; 20–30% CAGR possible with a low hit rate | Clarity: high
- **V14-R3 Hold through a flat quarter if the thesis is intact** — Type: positional | Market: Indian | Timeframe: 1–2 quarters | Entry: – | Stop: – | Exit: do not exit for lack of price movement for one quarter; reassess at the next result | Conditions: story understood | Data needed: results | Testable: partly | Claim: patience paid (stock went flat, then 3×) | Clarity: medium
- **V14-R4 Liquidity caution for micro caps** — Type: other | Market: Indian micro caps | Timeframe: daily | Entry: if daily traded value ≈ ₹10 Cr or less, use small size and plan the exit | Stop: – | Exit: – | Conditions: – | Data needed: traded value | Testable: partly | Claim: such stocks move −40%/+100% | Clarity: medium

C. Forecasts to track: none dated.

D. Comment: This is essentially post-earnings-announcement drift (PEAD), which is well documented and testable on NSE quarterly data. Weakness: no defined stop. The success story is a single selected winner (Shakti-type), so survivorship bias is high.

---

### Video 15: From Eyeballs to ARR: Buzzy Pricing Metrics and the AI Trade! | Aswath Damodaran | hsxo5pi5OTQ
Useful: PARTLY

A. Key points
1. Age and industry group are shortcuts for valuation but limited. Margins should improve as a young business survives.
2. Example of a mature profile: revenue growth 6%/yr with a stable 30% margin.
3. OpenAI's (revenue growth) metric is lower but "still an impressive 120%" (as said).
4. People cite Anthropic as "cheap" because it trades at 3.62× its compute cost commitment. Damodaran rejects such buzzy metrics (eyeballs, ARR, compute multiples).
5. To justify a $1.5–2 trillion value for Anthropic you need high revenue growth AND operating margins rising to 30–40%. Bulls cite gross margin of ~80% and a large TAM.

B. Rules
- **V15-R1 Reject buzzy pricing metrics** — Type: investing | Market: any (Indian new-age IPOs too) | Timeframe: – | Entry: value only on revenue growth + target operating margin + reinvestment, not ARR/user/compute multiples | Stop: – | Exit: – | Conditions: young growth firms | Data needed: financials | Testable: partly (returns of stocks priced on EV/ARR or EV/users) | Claim: metric-based pricing misleads | Clarity: medium

C. Forecasts to track: Anthropic valuation of $1.5–2T needs operating margins of 30–40% (track if/when it lists; no date).

D. Comment: Conceptual and correct. Relevant for Indian new-age/tech IPOs priced on GMV/ARR. No trading rule.

---

### Video 16: SpaceX and OpenAI: The Mega IPO Grift | Ben Felix | iOyFja87uyw
Useful: YES

A. Key points
1. S&P 500 historically requires 12 months of trading before inclusion. Bloomberg reports S&P may consider faster inclusion for mega IPOs. CRSP fast-track adds eligible IPOs in as few as 5 days.
2. SpaceX plans to float < 5% at a $1.75T valuation, so the float is ≈ $88B. Nasdaq had a 10% minimum float and full-cap weighting, and it has now approved rule changes (faster inclusion, no low-float cutoff, float factor). CRSP US Total Market (VTI) keeps a 10% float cutoff for fast-track.
3. SpaceX + OpenAI + Anthropic = 2.9% of the S&P World Index at full market caps. MSCI: at 5% float only 4 of 10 large private companies qualify; at 10% float, 7 of 10. Dollar flows would be huge even if weights are small.
4. IPO returns:
   - One paper: IPO investors averaged 5%/yr vs 12% for similar listed firms, so you needed 44% more money for the same wealth after 5 years.
   - DFA 2019: 6,000+ IPOs from 1991–2018 underperformed the market and the small-cap index by ~2%/yr in the first year. The exception was 1992–2000, +1.1%/yr vs small caps (dot-com).
5. IPOs behave like small, growth, low-profitability, high-investment ("junk") stocks.
6. Low-float evidence (< 5% float, inflation-adjusted TTM sales ≥ $100M, since 1980): 11 cases. 10 of 11 underperformed the market within 3 years, by an average of −50% from the offer price and −60%+ from the first-day close.
7. SpaceX at $1.75T would be > 100× trailing sales. High valuations → low expected returns. Issuers sell high and buy back low, so index funds end up buying high and selling low.
8. SPV pre-IPO access example: 4% upfront fee + 25% of profits.

B. Rules
- **V16-R1 Avoid IPOs in year 1** — Type: investing | Market: US (test on Indian mainboard IPOs) | Timeframe: 12 months post-listing | Entry: don't buy at IPO/listing; wait ≥ 1 year | Stop: – | Exit: – | Conditions: – | Data needed: IPO prices, listing prices, index | Testable: yes | Claim: IPOs underperform by ~2%/yr (year 1); 5% vs 12% annual | Clarity: high
- **V16-R2 Low-float mega-IPO underperformance** — Type: positional (avoid/short bias) | Market: US/India | Timeframe: 3 years | Entry: avoid (or underweight) IPOs with float < 5% and sales ≥ $100M equivalent | Stop: – | Exit: – | Conditions: constrained supply, first-day pop | Data needed: float %, IPO prices | Testable: yes (small sample, n=11) | Claim: 10/11 underperform, −50% from offer, −60% from day-1 close within 3y | Clarity: high
- **V16-R3 Index-inclusion flow anticipation** — Type: positional/event | Market: US/India (Nifty/Sensex inclusion) | Timeframe: days–weeks around inclusion | Entry: number not given (implied: index funds buy high at inclusion) | Stop: – | Exit: – | Conditions: fast-track inclusion | Data needed: index rebalance dates | Testable: yes | Claim: index funds buy high | Clarity: low

C. Forecasts to track: SpaceX (if listed at ~$1.75T with < 5% float) will underperform the market over 3 years from IPO (implied from the low-float study; check 3 years after listing).

D. Comment: Strong evidence base and directly relevant to the Indian IPO frenzy (test on SEBI/NSE IPO data). The low-float sample is tiny (11), so treat it as a hypothesis. Indian IPOs also have mandatory ≥ 10% float rules, which differ.

---

### Video 17: (title not given) | (channel not given) | iPss0F6CLPk
Useful: PARTLY

A. Key points
1. Claim: markets range ~65–70% of the time. Intraday, 6–7 out of 10 days are range days, then a sudden sharp-trend day.
2. ORB (opening range breakout): mark the 9:15–9:45 range on a 5-minute chart. Examples: price stayed inside until ~1:00 pm, then broke out sharply. The lower ORB level acted as resistance 3 times.
3. Range indicator with period 50 shows the "long-term range" and its levels act as S/R. A range indicator turns the chart green on a bullish breakout.
4. Volume indicator compares only the last 5 big-volume bars. A big-volume bar followed by weakness was shown twice.
5. Platform promo (Dhan) excluded.

B. Rules
- **V17-R1 30-minute ORB (Nifty/stocks)** — Type: intraday | Market: Nifty/BankNifty/F&O stocks | Timeframe: 5-min | Entry: long on a 5-min close above the 9:15–9:45 high; short on a close below the low | Stop: number not given (natural: opposite side of the ORB or its midpoint) | Exit: number not given (test: EOD exit at 15:15 or 1× range target) | Conditions: none given; breakout may come late (~13:00) | Data needed: 5-min OHLC | Testable: yes | Claim: range prevails 6–7 of 10 days; ORB levels act as S/R | Clarity: medium
- **V17-R2 Range-day statistic** — Type: intraday (claim) | Market: Nifty | Timeframe: daily | Entry: – | Stop: – | Exit: – | Conditions: define range day (e.g. close within the ORB or daily range < X× ATR) | Data needed: intraday data | Testable: yes | Claim: 60–70% of days are range days; 65–70% of time overall | Clarity: medium
- **V17-R3 50-period range S/R** — Type: swing/intraday | Market: any | Timeframe: number not given | Entry: trade the breakout of the 50-period high/low range (Donchian 50) | Stop: number not given | Exit: number not given | Conditions: – | Data needed: OHLC | Testable: yes | Claim: levels act as S/R | Clarity: medium
- **V17-R4 Big-volume bar then weakness** — Type: intraday | Market: any | Timeframe: number not given | Entry: number not given (implied: after a bar with volume among the top 5 of the recent lookback, expect weakness) | Stop: – | Exit: – | Conditions: – | Data needed: volume | Testable: partly | Claim: weakness follows big-volume bars (2 examples) | Clarity: low

C. Forecasts to track: none.

D. Comment: The ORB with a 30-minute window is standard. The useful part is the claim that 60–70% of days are range days, which argues for mean reversion inside the ORB rather than breakout trading. Test both. No stop or target is given.

---

## 1. Top 10 most promising rules

1. **V13-R1 ROE > CoE (13%) filter.** Strong theory, ROE persistence data, and trivially codable on Indian fundamentals.
2. **V13-R3 Avoid low-ROE (12–13%) high-growth names at PE 40–60.** A precise, falsifiable de-rating prediction.
3. **V14-R1 Earnings breakout (multi-quarter-high revenue + op. profit + margin expansion).** PEAD is well-documented; easy NSE event study.
4. **V1-R1 52-week-high breakout after consolidation.** 52WH momentum has academic support, and the base condition adds a testable twist.
5. **V9-R2 Relative-strength drawdown filter (stock drawdown < index drawdown, ≥ 10–20% off the 52W low).** Concrete and simple.
6. **V16-R1 Skip IPOs for the first year.** Large-sample evidence (6,000+ IPOs). Test on the Indian IPO boom data.
7. **V13-R2 QGLP 25/25/25.** A clear numeric triangle with a stated return claim (25% vs index 15%).
8. **V5-R1 Penny-stock quality + liquidity screen.** Fully specified multi-filter. Upgrade volume to ₹ turnover.
9. **V17-R1 30-min ORB plus the 60–70% range-day claim.** Cheap to test both breakout and fade versions on Nifty 5-min data.
10. **V2-R1 News-shock (≥ ~20% day) continuation of ≥ 50%.** A bold claim and an easy event study, even if likely overstated.

## 2. CSV

```csv
packet,video_id,title,rule,type,market,timeframe,entry,stop,exit,conditions,data_needed,testable,claim,clarity
Packet_2026-11-29_05,ezlmVSj1Z2Y,"How To Select Best Stocks For Swing Trading In 5 Mins","V1-R1 52WH consolidation breakout",swing,Indian cash equities,daily,"Stock on 52-week-high list; after consolidation/correction below 52WH resistance, buy the breakout (base length not given)",number not given,Target 10-20%,"Skip direct breakouts without pause; debt-free, promoter ~75%, PE not extreme","Daily OHLC, 52W high, fundamentals",partly,Swing of 10-20%,medium
Packet_2026-11-29_05,ezlmVSj1Z2Y,"How To Select Best Stocks For Swing Trading In 5 Mins","V1-R2 Pre-breakout watchlist scan",swing,Indian cash equities,daily,"Watchlist when close >= 0.80 x 52-week high (Chartink, cash segment); trade only on later breakout",n/a,n/a,Remove ETFs/REITs,"Daily close, 52W high",yes,none,high
Packet_2026-11-29_05,ezlmVSj1Z2Y,"How To Select Best Stocks For Swing Trading In 5 Mins","V1-R3 Straight breakout = no trade",swing,Indian cash equities,daily,No entry when 52WH/ATH is broken without consolidation,-,-,Compare vs V1-R1,Daily OHLC,yes,Implied direct breakouts worse for fresh entry,medium
Packet_2026-11-29_05,ezlmVSj1Z2Y,"How To Select Best Stocks For Swing Trading In 5 Mins","V1-R4 Fundamental gate for swing picks",investing,Indian cash equities,annual/quarterly,"Debt ~0, promoter ~75%, PE not 500+, ROE/ROCE good (number not given), growth positive",-,-,-,"Fundamentals, shareholding",partly,none,low
Packet_2026-11-29_05,f47H_mVhi0k,"How To Find Multibagger Stocks Before Everyone Else | Philip Fisher PART 2","V2-R1 News-shock continuation",positional,Indian cash equities,daily,"Buy after single-day move >= ~20% (transcript may be wrong) on unexpected corporate news e.g. buyback",number not given,Target >= +50% further,"News-driven, liquid; mirror for downside shocks","Daily returns, corporate announcements",yes,"At least 50% further move; 20 examples (HUL +35% on buyback)",medium
Packet_2026-11-29_05,f47H_mVhi0k,"How To Find Multibagger Stocks Before Everyone Else | Philip Fisher PART 2","V2-R2 Growth-justified PE",investing,Indian equities,multi-year,"Do not reject high PE if 10y profit CAGR >= 30% and similar growth expected",-,-,Growth sustainability judged qualitatively,"10y EPS, PE",partly,High PE persists while growth continues,medium
Packet_2026-11-29_05,f47H_mVhi0k,"How To Find Multibagger Stocks Before Everyone Else | Philip Fisher PART 2","V2-R3 Buy quality growth after guidance crash",investing,equities,2-3 years,"Quality growth stock falls 60-80% on management downturn warning",number not given,Prior high in 2-3 years,Business intact,"Prices, guidance news",partly,"TI 1962 -80%, new high in 2-3 years",low
Packet_2026-11-29_05,f47H_mVhi0k,"How To Find Multibagger Stocks Before Everyone Else | Philip Fisher PART 2","V2-R4 Avoid crowded stocks",investing,equities,years,"Low institutional/analyst coverage + growth (threshold not given)",-,-,-,"FII/DII holding, analyst count",partly,Re-rating when discovered,low
Packet_2026-11-29_05,fWPJ6Fnh0mk,"The Multibagger Investing Strategy Nobody Teaches You | Kushal Lodha #412","V3-R1 Baseline quality screen",investing,Indian equities,annual rebalance,"3y sales CAGR > 15%, PE < 30, 3y avg ROCE > 20%, D/E < 1, mcap > 5000 Cr",-,Rebalance yearly,Test vs same screen without PE cap,Fundamentals history,yes,Guest: screen misses multibaggers (e.g. Hitachi Energy PE>200),high
Packet_2026-11-29_05,fWPJ6Fnh0mk,"The Multibagger Investing Strategy Nobody Teaches You | Kushal Lodha #412","V3-R2 No PE cap for structural-growth names",investing,Indian equities,multi-year,"Quality filters without PE limit; new segment growing >= 100% or order book/revenue >= ~5x",-,number not given,Structural tailwind,"Segment data, order book",partly,High-PE stays high while tailwind + growth persist,medium
Packet_2026-11-29_05,fWPJ6Fnh0mk,"The Multibagger Investing Strategy Nobody Teaches You | Kushal Lodha #412","V3-R3 Cheap-capital re-rating",investing,Indian small/mid caps,2-3 years,"After >= 3x mcap rise, company raises QIP with <= ~8% dilution for growth capex",-,number not given,Tailwind sector,"QIP data, dilution, capex",partly,Earnings accelerate ~2 years after capex,medium
Packet_2026-11-29_05,fWPJ6Fnh0mk,"The Multibagger Investing Strategy Nobody Teaches You | Kushal Lodha #412","V3-R4 Government-capex theme following",macro,India,years,"Buy sector leaders when govt mandates domestic procurement (75%) or capex jumps (+25% defence)",-,number not given,Payment certainty,"Budget data, sector index",partly,Whole sector rallies,medium
Packet_2026-11-29_05,fbesNIjd_pY,"The Indexing Question: Should SpaceX, OpenAI and Anthropic be in the S&P 500?","V4-R1 Prefer index over active funds",investing,US (test India),10-20 years,Buy low-cost index fund instead of 1-2% fee active fund,-,-,-,SPIVA data,yes,">90% active underperform over 20y; 95.5% LC growth underperformed in 2025",high
Packet_2026-11-29_05,fbesNIjd_pY,"The Indexing Question: Should SpaceX, OpenAI and Anthropic be in the S&P 500?","V4-R2 Equal-weight vs cap-weight",investing,US/India,long-term,Consider equal-weight index,-,-,High mega-cap concentration,Index returns,yes,May better represent market,medium
Packet_2026-11-29_05,fbesNIjd_pY,"The Indexing Question: Should SpaceX, OpenAI and Anthropic be in the S&P 500?","V4-R3 Small-cap premium gone",macro,US,decades,Do not overweight small caps for a premium,-,-,-,Size factor returns,yes,Small-cap premium disappeared after 20th century,medium
Packet_2026-11-29_05,fj7g3lup3xY,"How to Select Penny Stocks [MY STRATEGY]","V5-R1 Penny-stock quality screen",investing,Indian small/micro caps,annual/quarterly,"Price < Rs1 (or Rs10; transcript may be wrong), D/E low (number not given), ROE > 15%, ROCE > 15%, promoter > 30%, pledge < 5%, profit growth > 10%, avg vol 1Y > 2 lakh AND 1M > 2 lakh",number not given,number not given,-,"Screener.in fundamentals, volume, shareholding",yes,Avoids manipulated/illiquid pennies,high
Packet_2026-11-29_05,fj7g3lup3xY,"How to Select Penny Stocks [MY STRATEGY]","V5-R2 Liquidity double check",other,Indian cash equities,daily volume,"Both 1Y and 1M avg volume > 2 lakh shares for sub-Rs10 stocks; >= 50-60k for Rs500-1000 stocks",-,-,-,Volume,yes,Filters pump-and-dump,high
Packet_2026-11-29_05,fj7g3lup3xY,"How to Select Penny Stocks [MY STRATEGY]","V5-R3 PE vs industry PE",investing,Indian equities,-,Company PE <= average PE of top 3-4 sector peers,-,-,-,Peer PE,yes,Cheaper vs peers,high
Packet_2026-11-29_05,gJiHSUKH9Ss,"Fundamentals Analysis In Groww App","V7-R1 PE <= industry PE",investing,Indian equities,-,Company PE <= sector PE,-,-,Same-sector peers,"PE, industry PE",yes,Cheaper stock,high
Packet_2026-11-29_05,gJiHSUKH9Ss,"Fundamentals Analysis In Groww App","V7-R2 Low D/E preference",investing,Indian equities,-,"Prefer low D/E (0.2 healthy, 5 bad; threshold not given)",-,-,-,Balance sheet,partly,-,medium
Packet_2026-11-29_05,gmBPO99yq1A,"How to Find Multibagger Stocks at an Early Stage? Ft. Vivek Mashrani","V9-R1 Sector discovery via recurring price-volume breakouts",positional,Indian cash equities,daily scan / months hold,"When several stocks (N not given) from one sector show price + volume spikes over a series of days, buy sector leaders on breakout",Technical red signal (not defined),Red trigger,Sector sales growth >= 10-12%,"Daily price/volume, sector map",partly,Early detection of sector trends (defence; power 2022),medium
Packet_2026-11-29_05,gmBPO99yq1A,"How to Find Multibagger Stocks at an Early Stage? Ft. Vivek Mashrani","V9-R2 Relative-strength drawdown filter",positional,Indian cash equities,daily/weekly,"Stock % below 52W high < index % below 52W high AND stock >= 10-20% above 52W low",number not given,number not given,Combine with fundamentals,"52W high/low stock and index",yes,Picks relative-strength leaders,high
Packet_2026-11-29_05,gmBPO99yq1A,"How to Find Multibagger Stocks at an Early Stage? Ft. Vivek Mashrani","V9-R3 Core quality screen",investing,Indian equities,multi-year,"Earnings growth >= 15%, ROCE >= 15%, 3-5y sales growth >= 9-10%, profit growth 10-15%+, stable op margin",Technical red exit,"Red trigger, re-enter on green",Core = 70% of portfolio,"Fundamentals, price",yes,25% compounding target,medium
Packet_2026-11-29_05,gmBPO99yq1A,"How to Find Multibagger Stocks at an Early Stage? Ft. Vivek Mashrani","V9-R4 Company outgrows sector",investing,Indian equities,annual,Company sales growth > sector sales growth (sector >= 10-12%),-,-,-,Sector aggregate sales,yes,Higher win probability,high
Packet_2026-11-29_05,gmBPO99yq1A,"How to Find Multibagger Stocks at an Early Stage? Ft. Vivek Mashrani","V9-R5 Exit-and-re-enter trend overlay",positional,Indian equities,weekly,Green (breakout),Red trigger,"Red trigger, even for core",Signal definitions not given,Price,partly,Protects from big downtrends,low
Packet_2026-11-29_05,gyMFGRFfaKw,"Deconstructing the AI Trade: Market Meltdown, Correction or Clean up?","V10-R1 Buy quality on 40-50% drawdown if value > price",investing,US/global,years,"Drawdown 40-50% from peak AND own DCF value > price",-,When price > value (number not given),Well-run company,"Prices, DCF inputs",partly,Undervalued after fall (Nvidia example),medium
Packet_2026-11-29_05,gyMFGRFfaKw,"Deconstructing the AI Trade: Market Meltdown, Correction or Clean up?","V10-R2 Don't time a bubble call",macro,any,years,Stay invested rather than exit early on bubble fears,-,-,-,Index history,yes,1996 dot-com callers lost more by being out,medium
Packet_2026-11-29_05,h3ajVyC5vJc,"Breaking Down My Investment Portfolio","V11-R1 All-equity 1/3 domestic 2/3 international",investing,global,lifetime,"Hold 1/3 domestic, 2/3 international equity",-,-,Long horizon,Index returns,yes,Supported by 2025 paper,high
Packet_2026-11-29_05,h3ajVyC5vJc,"Breaking Down My Investment Portfolio","V11-R2 Factor tilt FF5",investing,global/India,decades,"Overweight small, value, high profitability, low asset growth",-,-,-,Factor data,yes,Higher expected returns,medium
Packet_2026-11-29_05,h3ajVyC5vJc,"Breaking Down My Investment Portfolio","V11-R3 Skip private equity",investing,any,-,No PE fund allocation for premium,-,-,-,PE vs public returns,yes,PE ~= public equity after fees since 2006,high
Packet_2026-11-29_05,hAxAQd8oL4Y,"How to pick TOP PERFORMING STOCKS?! | Long Term Investing 2023","V12-R1 High-alpha low-beta screen",investing,Indian cash equities,2y lookback (104 weekly bars),"Alpha (2y weekly vs benchmark) >= 1, sort descending; beta < 1 (cut-off not given; examples 0.5-0.7)",number not given,number not given,Tickertape definitions,"104 weekly closes, benchmark",yes,Better risk-adjusted returns,high
Packet_2026-11-29_05,hfsgVrKedJM,"Ultimate Valuation Masterclass By Raamdeo Agrawal","V13-R1 ROE must exceed cost of equity",investing,Indian equities,annual,Buy growth companies only with sustained ROE > 13%,-,Avoid/sell if ROE < 13% and PE > ~10,-,"ROE history, PE",yes,Low-ROE high-growth names de-rate,high
Packet_2026-11-29_05,hfsgVrKedJM,"Ultimate Valuation Masterclass By Raamdeo Agrawal","V13-R2 QGLP 25/25/25",investing,Indian equities,3-5 years,"ROE >= 25%, earnings growth >= 25%, PE <= 25",-,number not given,-,"ROE, EPS growth, PE",yes,"~25% CAGR vs index 15%",high
Packet_2026-11-29_05,hfsgVrKedJM,"Ultimate Valuation Masterclass By Raamdeo Agrawal","V13-R3 Fair-PE ceiling for low-ROE growers",investing,Indian equities,multi-year,"Avoid ROE 12-13% with growth 40-60% trading at PE 40-60 (fair PE 7-10)",-,-,-,"ROE, growth, PE",yes,Valuation collapses unless ROE rises,high
Packet_2026-11-29_05,hfsgVrKedJM,"Ultimate Valuation Masterclass By Raamdeo Agrawal","V13-R4 Starting PE beats earnings growth",investing,Indian equities,10-18 years,Prefer moderate-PE compounders over very-high-PE faster growers,-,-,-,"PE, EPS history",yes,"Infosys 25% growth -> 8% return; Maruti 18% -> 30% (2000-18)",medium
Packet_2026-11-29_05,hfsgVrKedJM,"Ultimate Valuation Masterclass By Raamdeo Agrawal","V13-R5 FCF sanity via growth capex",investing,any,annual,Require earnings growth / ROE < 1 so FCF stays positive,-,-,-,"ROE, growth, FCF",yes,Negative FCF builds when growth >> ROE,high
Packet_2026-11-29_05,hiL1mM9o6KU,"How to Find Multibagger Stocks in 2025","V14-R1 Earnings breakout entry",positional,Indian small/mid caps,quarterly results,"Buy on result day (gap-up ok) when quarterly revenue AND op profit at multi-quarter high (N not given) AND op margin expands (e.g. 10%->14%)",Price-based exit (number not given; before -40%),"Exit if growth not sustained next 1-3 quarters or margin unsustainable","Understand driver via concall; size 3-3.5%","Quarterly results, daily prices",yes,3-4x example,medium
Packet_2026-11-29_05,hiL1mM9o6KU,"How to Find Multibagger Stocks in 2025","V14-R2 Position sizing for small caps",investing,Indian small/mid caps,-,25-35 stocks at ~3-3.5% each,-,-,Smaller for illiquid/unclear stories,Portfolio,yes,"~30 stocks sweet spot; 20-30% CAGR with low hit rate",high
Packet_2026-11-29_05,hiL1mM9o6KU,"How to Find Multibagger Stocks in 2025","V14-R3 Hold through flat quarter if thesis intact",positional,Indian equities,1-2 quarters,-,-,Don't exit for no price move in one quarter; reassess next result,Story understood,Results,partly,Patience paid (flat then 3x),medium
Packet_2026-11-29_05,hiL1mM9o6KU,"How to Find Multibagger Stocks in 2025","V14-R4 Liquidity caution for micro caps",other,Indian micro caps,daily,"If daily traded value ~Rs10 Cr or less, small size and planned exit",-,-,-,Traded value,partly,Such stocks move -40%/+100%,medium
Packet_2026-11-29_05,hsxo5pi5OTQ,"From Eyeballs to ARR: Buzzy Pricing Metrics and the AI Trade!","V15-R1 Reject buzzy pricing metrics",investing,any,-,"Value on revenue growth + target op margin + reinvestment, not ARR/users/compute multiples",-,-,Young growth firms,Financials,partly,Metric-based pricing misleads,medium
Packet_2026-11-29_05,iOyFja87uyw,"SpaceX and OpenAI: The Mega IPO Grift","V16-R1 Avoid IPOs in year 1",investing,US (test India),12 months post-listing,Do not buy at IPO/listing; wait >= 1 year,-,-,-,"IPO prices, listing prices, index",yes,"IPOs underperform ~2%/yr in year 1; 5% vs 12% annual",high
Packet_2026-11-29_05,iOyFja87uyw,"SpaceX and OpenAI: The Mega IPO Grift","V16-R2 Low-float mega-IPO underperformance",positional,US/India,3 years,Avoid IPOs with float < 5% and sales >= $100M,-,-,"Constrained supply, first-day pop","Float %, IPO prices",yes,"10/11 underperform; -50% from offer, -60% from day-1 close in 3y",high
Packet_2026-11-29_05,iOyFja87uyw,"SpaceX and OpenAI: The Mega IPO Grift","V16-R3 Index-inclusion flow anticipation",positional,US/India,days-weeks,number not given,-,-,Fast-track inclusion,Index rebalance dates,yes,Index funds buy high at inclusion,low
Packet_2026-11-29_05,iPss0F6CLPk,(title not given),"V17-R1 30-minute ORB",intraday,Nifty/BankNifty/F&O stocks,5-min,"Long on 5-min close above 9:15-9:45 high; short on close below low",number not given,number not given,Breakout may come late (~13:00),5-min OHLC,yes,ORB levels act as S/R,medium
Packet_2026-11-29_05,iPss0F6CLPk,(title not given),"V17-R2 Range-day statistic",intraday,Nifty,daily,-,-,-,Define range day,Intraday data,yes,"60-70% of days are range days; 65-70% of time overall",medium
Packet_2026-11-29_05,iPss0F6CLPk,(title not given),"V17-R3 50-period range S/R",swing,any,number not given,Trade breakout of 50-period high/low range,number not given,number not given,-,OHLC,yes,Levels act as S/R,medium
Packet_2026-11-29_05,iPss0F6CLPk,(title not given),"V17-R4 Big-volume bar then weakness",intraday,any,number not given,number not given (after top-5 volume bar expect weakness),-,-,-,Volume,partly,Weakness follows big-volume bars,low
```

ALL VIDEOS DONE: 17
