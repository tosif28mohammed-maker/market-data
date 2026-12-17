# Packet_2026-12-16_03 — Answer

Notes on this packet:
- Most items (V7–V45) are news articles, not videos. Their levels are the analysts' views as of the article date (around 1–16 Dec 2026). They are research inputs to test, not recommendations.
- The Gemini notes for V1, V2 and V3 are empty, so those videos need to be summarised again from their transcripts.
- Where I add a "test definition" (a proxy that makes a vague rule testable), it is marked **[test def]**. It is my suggestion, not the speaker's.
- Rule IDs (R<video>.<n>) match the CSV at the end.

---

### Video 1: I Backtested Power of Stocks' 5 EMA Strategy | Trading With Sidhant | 3803TX2tPoE
Useful: NO. The Gemini notes are empty (no points and no rules). Summarise this one again from the transcript; it should hold a backtest with numbers.

### Video 2: Dividend Growth Investing vs High Dividend Yield The 20-Year Math | Finance Simplified | 5X77Il-NkQQ
Useful: NO. The Gemini notes are empty. Summarise again from the transcript.

### Video 3: Indian Warship Industry Analysis | 30 Listed Companies Covered | SOIC Clips | AlWchU8AeEw
Useful: NO. The Gemini notes are empty, and none of the 30 companies are named. Summarise again; the company list is the useful part.

---

### Video 4: Why I Trust the 20 Period MA | Oliver Velez Trading | GwfotgT2NTc
Useful: PARTLY

A. Key points
1. The slope of the 20-period MA is the trend filter.
2. When the 20 MA is rising, buy pullbacks to the 20 MA and take profits when price stretches away from it.
3. When the 20 MA is falling, sell short (the mirror rule: sell rallies into the MA).
4. No timeframe, instrument, stop or profit distance is given (number not given).

B. Rules
- **R4.1** Buy pullbacks to a rising 20 MA. Type: swing/intraday (any TF) · Market: any (test on Nifty, BankNifty, F&O stocks) · TF: number not given · Entry: 20 MA rising and price pulls back to the 20 MA, then resumes (touch distance not given). **[test def]** MA20[t] > MA20[t-5]; low ≤ MA20 × 1.005; buy on close > prior high · Stop: number not given. **[test def]** close below MA20 · Exit: "away from the MA" (distance not given). **[test def]** close ≥ MA20 + 2×ATR(14) · Conditions: rising MA · Data: OHLC · Testable: partly · Claim: none · Clarity: medium
- **R4.2** Short rallies into a falling 20 MA (the mirror of R4.1). Gemini's short rule had no entry trigger, so I completed it by symmetry · Testable: partly · Clarity: medium

C. Forecasts: none.

D. Comment: This is the classic 20-MA pullback rule; nothing new here. "Take profits away from the MA" needs a distance (ATR multiple or % gap) to be testable. Try several timeframes, since the speaker did not fix one.

---

### Video 5: The Art & Science of True Backtesting - Rob Carver - 058 | The Algorithmic Advantage | WvGy-u9QsUE
Useful: NO. It is a conceptual talk on backtesting with no rules. (Carver not using stop-losses is his own practice, not a rule.)

---

### Video 6: I Tested Larry Connors' RSI(2) Over 14 Years (70% Win Rate) | Honest Tape | XjTAti2RsJU
Useful: YES

A. Key points
1. A 2-period RSI mean-reversion system on index futures.
2. Long setup: index close > 200-day SMA and RSI(2) < 10. Buy at the next day's open.
3. Exit: the first close above the 5-day SMA.
4. Short setup: index < 200-day SMA and RSI(2) > 90. Sell at the next day's open.
5. No stop-loss.
6. CLAIM: about 70% win rate over 14 years (from the title).
7. CLAIM: most of the profit comes from market beta (uptrend tailwind). The signal's excess return was not statistically significant (t-statistic).
8. Method: daily signal, executed on 1-minute bars the next session to avoid look-ahead bias.

B. Rules
- **R6.1** RSI(2) long. Type: swing · Market: index futures (test on Nifty and BankNifty futures) · TF: daily, held a few days · Entry: next open after a close with RSI(2) < 10 and close > SMA200 · Stop: none (speaker). **[test def]** test also with a 3×ATR stop or a 10-day time stop · Exit: close > SMA5 · Conditions: close > SMA200 · Data: daily OHLC · Testable: yes · Claim: ~70% win rate over 14 years · Clarity: high
- **R6.2** RSI(2) short. Entry: next open after RSI(2) > 90 and close < SMA200 · Stop: none · Exit: not given. **[test def]** close < SMA5 (mirror of R6.1) · Testable: yes · Claim: none separate · Clarity: medium (exit missing)
- **R6.3** Beta check for any strategy. Type: other (evaluation) · Compare strategy returns with buy-and-hold over the same exposure days, regress on index returns, and report the alpha t-stat · Testable: yes · Claim: RSI(2) alpha is not significant · Clarity: high

C. Forecasts: none.

D. Comment: The honest finding is the valuable part: the "edge" is mostly beta, so in India compare it against simply holding Nifty during the same days. With no stop there is tail risk in gap-down crashes. Short signals below the 200 SMA have historically been weaker in uptrending markets.

---

### Video 7: Market sell-off continues: Sensex falls 852 points, IT stocks lead losses | BusinessLine | bl-71768795
Useful: NO. It is a news recap with no rules.

---

### Video 8: Afcons Infrastructure share price jumps 13%, gains 10% in a month: Key levels to watch | LiveMint | livemint-11796100516414
Useful: PARTLY

A. Key points
1. Range breakout from the lows on the daily chart; price reclaimed the 20-day and 50-day EMA.
2. Resistance at ₹250, then ₹280.
3. A sustained move above ₹250 is needed to confirm a trend reversal.
4. The weekly chart is still in a downtrend, below the key short-term and long-term MAs.
5. ₹247–250 equals the 20-week EMA, which is major resistance.
6. The bearish bias stays while price is below ₹247–250.
7. MACD is below zero and weekly RSI is below 40, which shows bearish momentum underneath.

B. Rules
- **R8.1** Afcons breakout. Type: swing · Market: NSE stock · TF: daily/weekly · Entry: sustained close above ₹250 ("sustained" not defined). **[test def]** 2 consecutive daily closes > 250 · Stop: number not given · Exit: ₹280 · Conditions: price > 20 and 50 DEMA · Data: OHLC · Testable: yes · Claim: none · Clarity: medium
- **R8.2** Multi-timeframe filter (generalised). Type: swing · Do not take a daily breakout long while price is below the 20-week EMA, weekly RSI < 40 and weekly MACD < 0. Go long only after a weekly close above the 20-week EMA · Testable: yes (compare breakout trades with and without the filter) · Claim: none · Clarity: high

C. Forecast: Afcons to ₹280 if ₹250 is sustained (article around 1 Dec 2026; no time frame).

D. Comment: The useful idea is the conflict between a bullish daily chart and a bearish weekly chart (the 20-week EMA cap). R8.2 is worth testing as a general filter on daily breakout systems.

---

### Video 9: Nifty set for positive start; GDP data and RBI policy in focus | BusinessLine | bl-71759596
Useful: PARTLY

A. Key points
1. GIFT Nifty indicated an opening gain of at least 120 points; the market remains in consolidation.
2. Triggers: Q2 GDP data and the RBI policy decision; markets expect a rate hike.
3. Rate-sensitive sectors (banking, realty, consumer) face pressure from higher rates.
4. FII inflows drove buying in financials (private and PSU banks), telecom, FMCG, IT and consumer services.
5. Watch crude oil, West Asia, US tariffs and US non-farm payrolls.

B. Rules
- **R9.1** Pre-RBI-hike underweight. Type: macro · Market: Nifty Bank, Realty and Consumer Durables indices vs Nifty 50 · TF: N days before the policy (number not given) · Entry: underweight rate-sensitive indices vs Nifty when a hike is the consensus expectation · Stop/Exit: number not given. **[test def]** hold from T-10 to T+5 around the policy date · Data: RBI policy dates, poll expectations, sector indices · Testable: partly · Claim: none · Clarity: medium. Gemini wrote "25 bps", but its own points give no size, so that number is unsupported.
- **R9.2** Follow FII sector flows. Type: macro/positional · Entry: long the sectors with the highest FPI net buying in the latest NSDL fortnightly sector data · Exit: next fortnight's rebalance · Data: NSDL fortnightly FPI sector flows · Testable: yes · Claim: none · Clarity: medium

C. Forecasts: none dated.

D. Comment: Gemini's two rules contradict each other: avoid banks because of hikes, yet buy banks because of FII flows. Test them separately. The FII-sector rotation (R9.2) has free public data.

---

### Video 10: Market Pulse: Key triggers to watch before the December 1 trading session | CNBC-TV18 | cnbctv18-20044759
Useful: PARTLY

A. Key points
1. India Q2 FY27 (Jul–Sep) GDP was 7.9%, above estimates and RBI projections.
2. October 2026 IIP was 13.2% (manufacturing, electricity and gas).
3. The Tata Sons board approved a listing plan (RBI upper-layer NBFC rule).
4. RBI cut the minimum daily CRR maintenance from 99% to 90% from 1 Dec 2026. This gives liquidity flexibility; it is not a CRR rate cut.
5. Zee buyback: up to ₹600 crore at ₹91 per share, opening 1 Dec 2026.

B. Rules
- **R10.1** Buyback tender arbitrage. Type: positional/event · Market: NSE stock · TF: from record date to buyback close · Entry: buy only if market price < ₹91 by more than the expected loss on unaccepted shares · Stop: number not given · Exit: tender, then sell the unaccepted shares · Conditions: entitlement/acceptance ratio (not given), price gap to the offer · Data: buyback offer documents, historical acceptance ratios · Testable: yes (study past tender buybacks) · Claim: none · Clarity: medium. Gemini's "buy near ₹91" ignores the acceptance ratio, and the profit depends on it.
- **R10.2** CRR maintenance relaxation leads to buying banks. Type: macro · Entry: on the effective date · Exit/Stop: number not given · Testable: partly (few events) · Clarity: low. The effect is small; this is a weak link.
- **R10.3** Macro beat leads to buying Nifty and manufacturing. Type: macro · Entry: GDP and IIP prints above consensus · Exit/Stop: number not given · Data: GDP/IIP vs consensus, Nifty · Testable: partly · Clarity: medium. Gemini's thresholds (GDP > 7.5%, IIP > 10%) were invented from one print, not taken from the source.

C. Forecasts: none (facts only). Track the Zee buyback acceptance ratio once it is published.

D. Comment: The buyback is the only real trade here, and it needs the acceptance-ratio maths to work. The rest is a calendar of facts.

---

### Video 11: Bajaj Healthcare share price soars 13% after Vijay Kedia picks 3% stake; up 30% in 1 week | LiveMint | livemint-11797401405730
Useful: PARTLY

A. Key points
1. Kedia bought about 3% through a bulk deal; the stock rose 13% that day and 30% in a week.
2. Q2 FY27: revenue +18.9% YoY, PAT +26.9% YoY.
3. EBITDA margin rose from 17.8% to 18.2% QoQ.
4. Example: a 35% gain in 3 sessions after a bulk deal.
5. Kedia sold a 3.12% stake in TAC Infosec after a sharp rally.

B. Rules
- **R11.1** "Ace investor" bulk-deal event. Type: swing/event · Market: NSE/BSE small caps · TF: 5/20/60 days · Entry: next open after a bulk-deal disclosure where a well-known individual investor buys ≥ 2% (Gemini's threshold; the article case was about 3%) · Stop: number not given · Exit: number not given. **[test def]** fixed holds of 5, 20 and 60 days · Conditions (optional, from this case): revenue YoY > 15% and PAT YoY > 20% · Data: NSE/BSE bulk-deal archive, OHLC · Testable: yes · Claim: bulk-deal entry triggers momentum · Clarity: medium

C. Forecasts: none.

D. Comment: When the news comes out the stock is often already up 30%, so the entry is late. Measure returns from the next open, not from the deal price. Gemini's "exit after 30–35% in 3–5 days" is an example, not a rule.

---

### Video 12: Indian bonds sink as traders fear larger move in RBI policy | BusinessLine | bl-71759916
Useful: PARTLY

A. Key points
1. Bond yields move inversely to prices.
2. The market expects a 50 bp RBI hike because CPI is above the 6% upper tolerance band.
3. Strong GDP (7.6% forecast) raises the odds of an aggressive hike.
4. The CRR daily-maintenance cut (99% to 90%) is liquidity positive.
5. RBI uses variable-rate repo auctions to manage liquidity.

B. Rules
- **R12.1** CPI above the band leads to shorter duration. Type: macro · Market: Indian G-secs / gilt funds · TF: 20 trading days after the CPI print · Entry: reduce duration (or short G-sec futures) when CPI > 6% · Exit: CPI < 6% (Gemini) · Stop: number not given · Data: CPI series, 10Y G-sec yield · Testable: yes · Claim: none · Clarity: medium
- **R12.2** GDP beat leads to higher hike odds and higher yields. Type: macro · Entry: GDP print > consensus · Exit/Stop: number not given · Testable: partly · Clarity: low. Gemini's "> 7%" threshold is not from the source.

C. Forecast: market expects a 50 bp hike at the 4 Dec 2026 policy (compare V26, where the Reuters poll says 25 bp).

D. Comment: CPI > 6% is public in advance, so the hike is largely priced in. Test whether yields actually rise after the print, not before it.

---

### Video 13: M&M shares tank 4%, turn top Sensex loser after Nov auto sales disappoint | Business Standard | bs-126120100652
Useful: YES

A. Key points
1. Day low ₹3,352 (−4.20%) after November sales.
2. Domestic SUVs were flat: 56,424 vs 56,336 YoY. Tractors fell 8.8% YoY to 38,558.
3. Support around ₹3,380, which is the 20-DMA.
4. A sustained break below ₹3,380 points to the 200-DMA near ₹3,200.
5. Resistance at ₹3,550 (previous swing high).
6. A correction to ₹3,300–3,200 is a buying opportunity.

B. Rules
- **R13.1** M&M dip buy. Type: swing/positional · Market: NSE stock · TF: daily · Entry: ₹3,300–3,200 (near the 200-DMA) · Stop: number not given. **[test def]** daily close < 200-DMA × 0.98 · Exit: ₹3,550 · Data: OHLC · Testable: yes · Claim: none · Clarity: medium
- **R13.2** M&M breakdown short. Type: swing · Entry: sustained close below ₹3,380 (the 20-DMA) · Stop: number not given · Exit: ₹3,200 (200-DMA) · Testable: yes · Clarity: medium
- **R13.3** Monthly auto-sales miss (generalised). Type: swing/event · Market: auto stocks (Maruti, M&M, TVS, Bajaj Auto) · TF: 1–10 days · Entry: short or avoid at the next open after monthly sales come in flat/negative YoY or below estimates · Stop/Exit: number not given. **[test def]** hold 5 days · Data: monthly sales releases (1st of the month), consensus · Testable: yes · Claim: none · Clarity: medium

C. Forecasts: M&M to ₹3,200 if ₹3,380 breaks; ₹3,550 resistance (1 Dec 2026, no time frame).

D. Comment: The day low of ₹3,352 was already below the "support" of ₹3,380, so the support was broken intraday. That is an inconsistency in the article. R13.3 is the reusable event study (data out on the 1st of every month).

---

### Video 14: Kospi jumps 4%, Japan up nearly 2%; Asian markets rally as AI stocks recover | CNBC-TV18 | cnbctv18-20043940
Useful: PARTLY

A. Key points
1. South Korea's government-backed stock rescue fund plan is 20 trillion won.
2. Hedge fund net equity exposure is at multi-year lows, so a sentiment shift can trigger heavy buying.
3. US jobs data and Fed meetings drive volatility.
4. Brent fell 20% in a month.
5. Japan industrial production fell 1.6%.

B. Rules
- **R14.1** Positioning contrarian. Type: macro · Entry: buy when positioning is at a multi-year low · Exit: "extreme greed" (undefined) · Data: hedge fund net exposure (prime broker data, not public). **[test def]** CFTC net speculative positions or NSE FII index-futures long % · Testable: partly · Clarity: low
- **R14.2** Government rescue-fund announcement leads to a long local index. Type: macro/event · Entry: on announcement · Exit: "after initial rally" (not given) · Testable: partly (few events) · Clarity: low

C. Forecasts: none.

D. Comment: Retail traders cannot get hedge fund exposure data, so use the NSE participant-wise OI proxy. A 20% monthly Brent fall is relevant to India (an oil importer); see R24.1.

---

### Video 15: Money Market Operations as on December 12, 2026 | RBI | rbi-64192
Useful: NO. 12 Dec 2026 was a Saturday, so every volume is 0.00 and there is no data.

---

### Video 16: Small-cap dredging stock jumps 9% despite Sensex, Nifty fall | LiveMint | livemint-11796111535586
Useful: PARTLY

A. Key points
1. DCIL rose 9% in a falling market after a Q2 FY27 turnaround.
2. PAT was ₹7.31 crore in Q2 FY27, against a loss of ₹34.17 crore in Q2 FY26.
3. Income from operations using its own dredgers rose 23.08% YoY.
4. Analysts say HOLD for existing holders; new investors should wait for consistent earnings.
5. Thesis: India's port and maritime expansion.

B. Rules
- **R16.1** Turnaround confirmation. Type: investing · Market: NSE/BSE · TF: quarterly · Entry: after a loss-to-profit turnaround, wait for N consecutive profitable quarters (N not given). **[test def]** compare buying after the first profitable quarter with buying after the second · Stop/Exit: number not given · Data: quarterly results, prices · Testable: partly · Claim: none · Clarity: medium

C. Forecasts: none.

D. Comment: This is a sensible patience rule and easy to test as "first-profit vs second-profit entry". A one-quarter turnaround on a small base is often driven by one-off items.

---

### Video 17: Gold, silver prices India forecast: Where should investors bet in 2027? Kotak Neo bull and bear case targets | LiveMint | livemint-11797393517353
Useful: NO. The title promises bull-case and bear-case targets for 2027, but the Gemini notes give none (number not given). Extract the targets again from the article; they would belong in section C.

---

### Video 18: Penny stock under ₹10 hits upper circuit despite Sensex, Nifty crash | LiveMint | livemint-11796122159100
Useful: PARTLY (mostly as a warning case)

A. Key points
1. Praxis Home Retail hit a 5% upper circuit on 1 Dec: open ₹4.70, high ₹5.09.
2. Nifty closed at 25,893.25 (−0.98%); Sensex fell 537.94 points to 84,483.08.
3. Q2 FY27 revenue rose 18% YoY to ₹25.05 crore.
4. EBITDA loss narrowed 41% YoY to ₹2.54 crore; margin improved 1,012 bps to −10.1%.
5. Returns: 1 month +18.82%, 1 week +7.22%, 1 year −45.70%, 5 years −85.85%.

B. Rules
- **R18.1** Penny stock upper circuit after results. Type: swing/event · Market: BSE/NSE stocks under ₹10 · TF: 5/20 days · Entry: next open after a 5% upper circuit following results with revenue YoY ≥ 15% and a narrowing EBITDA loss · Stop: previous close (Gemini) · Exit: number not given. **[test def]** 5-day and 20-day holds · Data: results, circuit history, OHLC · Testable: yes · Claim: none · Clarity: medium

C. Forecasts: none.

D. Comment: The stock is still loss-making, and the 5-year return is −85.85%. This rule mainly tests whether upper circuits in loss-makers continue. Fills at a circuit are uncertain, so model slippage.

---

### Video 19: BlackRock sees India growth easing to 7% in 2027 as policy buffers fade | Business Standard | bs-126120101137
Useful: PARTLY (mainly forecasts)

A. Key points
1. BII expects India's growth to ease to about 7% in 2027 from about 8% in 2026.
2. Foreign investors treated India as a "short-AI" trade: net outflows of over $50 bn from mid-2024 to late October.
3. Record-pace foreign buying started on 30 October.
4. Hyperscaler spending plans through 2030 rose from $2 trn to nearly $6 trn in a year.
5. IT services face disruption; GCCs offset much of the drag.
6. India data-centre capacity: about 12 GW planned or under construction vs 3.4 GW now.
7. A global shift from underweight to neutral on India could bring tens of billions of dollars in inflows.
8. Favoured: banks and internet platforms using AI; enablers (utilities, grids, industrials, defence).
9. BII is overweight India over a 5-year+ horizon; it sees earnings growth toward the mid-teens.
10. Households are projected to put $20 of every $100 of new assets into capital markets over the next decade (4 times the historical share).
11. Globally: overweight US and EM equities, short-term US Treasuries and local-currency EM debt.

B. Rules
- **R19.1** BII sector theme. Type: investing · Market: Indian equities · TF: 5 years+ · Entry: overweight banks, AI-using internet platforms, utilities, grids, industrials and defence · Stop: number not given · Exit: long-term · Testable: no (a view, not a rule) · Clarity: low
- **R19.2** Global fixed income. Type: macro · Overweight short-term US Treasuries and local-currency EM debt · Testable: no · Clarity: low (not directly actionable for an Indian retail trader)
- **R19.3** FPI positioning normalisation. Type: macro · Entry: when FPI ownership of Indian equities turns up from a multi-year low (proxy for underweight to neutral) · Exit: number not given · Data: NSDL/NSE FPI ownership % · Testable: partly · Clarity: low

C. Forecasts to track
- India GDP about 7% in 2027 (BII, Dec 2026)
- India earnings growth accelerating toward the mid-teens (5-year horizon)
- 2027 to provide evidence of AI lifting company earnings (Ben Powell)
- Households' $20 per $100 of new assets into capital markets (next decade)
- India DC capacity to 12 GW (planned/under construction; date not given)

D. Comment: This is a strategic outlook with no trading rule. The flow data point (more than $50 bn out, then a record return from 30 Oct) is the useful context for the FPI-flow rules in V24 and V42.

---

### Video 20: Eternal shares rise as Bernstein raises target by 43% | CNBC-TV18 | cnbctv18-20055467
Useful: PARTLY

A. Key points
1. Bernstein raised its target by 43% (the target value is not given).
2. Quick commerce is shifting from footprint expansion to network utilisation and monetisation.
3. 1,000 dark stores is the minimum viable scale to serve the lucrative customer segments.
4. Competitive intensity is expected to moderate in 2027.
5. Less discounting and higher fees indicate better store economics.
6. Net new stores were 600–700 in Q2 FY27 vs 900 in Q1 FY27 (normalisation).

B. Rules
- **R20.1** Quick-commerce scale and discipline. Type: investing · Market: Eternal, Swiggy · TF: quarterly · Entry: dark stores > 1,000, net store adds falling QoQ, and discount/fee metrics improving · Exit: competition spikes (net adds re-accelerate, take rates fall) · Stop: number not given · Data: company KPIs · Testable: partly (2 listed companies) · Claim: 1,000 stores = minimum viable scale · Clarity: medium

C. Forecast: Bernstein expects quick-commerce competitive intensity to moderate in 2027. Check Q4 FY27 and Q1 FY28 net store additions and discounting.

D. Comment: This is a useful KPI checklist rather than a price rule, and there are too few companies for a statistical test.

---

### Video 21: NSE index option volumes hit 8-month high in November | LiveMint | livemint-11796062527007
Useful: PARTLY

A. Key points
1. Nifty 50 rallied 13% in November (per Gemini; a 13% monthly move is very large, so verify it against the article).
2. FPIs made record cash-market purchases: ₹1.46 trn net through 27 Nov.
3. FPIs covered net shorts in index call options.
4. F&O settlement switches from the Closing Auction Session (CAS) to VWAP from 7 Dec.
5. The change is expected to increase retail, HNI, HFT and prop participation and raise option volumes.

B. Rules
- **R21.1** Rewritten version of Gemini's rule. Type: positional/event · Market: BSE, Angel One and other exchange/broker stocks · TF: event ±20 days · Entry: buy on the announcement of regulatory changes expected to raise F&O volumes · Stop/Exit: number not given · Data: SEBI/NSE circular dates, monthly F&O turnover · Testable: partly · Clarity: medium. Gemini's "go long index options when settlement changes" is illogical: higher volume says nothing about direction, and bought options lose time value.
- **R21.2** FPI index-derivative short covering. Type: positional · Market: Nifty · TF: daily/weekly · Entry: long Nifty when FPI net index position (participant-wise OI) rises from an extreme net short · Exit/Stop: number not given. **[test def]** FPI long/(long+short) index-futures ratio crosses up through its 20th percentile · Data: NSE participant-wise OI · Testable: yes · Clarity: medium

C. Forecast: index option volumes to rise after 7 Dec 2026. Check NSE December vs November 2026 turnover.

D. Comment: The source and V23 disagree on the direction of the change (V21 says CAS to VWAP; the V23 title says "new CAS rules kick in Dec 7"), so check the SEBI circular. R21.2 uses free daily NSE data and deserves a test.

---

### Video 22: Stock market crash: Nifty 50 dips 125 points, Sensex below 84,000 | LiveMint | livemint-11797396804840
Useful: NO. It is a daily news recap with no rules.

---

### Video 23: Sebi's new CAS rules kick in December 7: Here's what F&O traders should know | ET Markets | et-136471127
Useful: PARTLY (an operational rule, not a strategy)

A. Key points
1. Expiring F&O contracts settle at the VWAP of 3:30–3:40 pm (per notes).
2. Index and stock derivatives have different trading cut-offs.
3. Expiring index F&O stop trading at 3:30 pm.
4. Stock derivatives can trade until 3:45 pm.

B. Rules
- **R23.1** Expiry-day cut-off. Type: other/intraday · Market: NSE index F&O · TF: expiry day · Entry: n/a · Exit: close or roll expiring index positions before 3:30 pm · Stop: number not given · Conditions: settlement = VWAP of the 3:30–3:40 window (verify) · Data: NSE circular, expiry-day tick data · Testable: partly (test the gap between the last traded price and the settlement price) · Claim: none · Clarity: medium

C. Forecasts: none.

D. Comment: The notes are inconsistent. One point says stock derivatives trade until 3:45, while Gemini's rule says non-expiring index derivatives trade until 3:45. Confirm the exact timings from the NSE circular before relying on them.

---

### Video 24: Indian markets have 8-10% upside potential as FPI inflows return: Prateek Agrawal, Motilal Oswal AMC | BusinessLine | bl-71765125
Useful: PARTLY

A. Key points
1. About 8–10% upside to fair value, based on earnings growth and recovery.
2. FPI inflows above ₹1 lakh crore let domestic investors book profits, which broadens the rally beyond large caps.
3. Drivers: a strong results season, lower crude, and EM relative valuations at multi-year lows.
4. External factors: passive rebalancing, Brazil's correction, foreign selling in Korea.
5. Risks to FPI flows: MSCI weight increases, rising Western yields, a large IPO pipeline, a restart of the global AI trade.
6. Domestic SIPs average about $10 bn per month (verify this; it looks too high, since AMFI SIP flows were around ₹29,000 crore, roughly $3–3.5 bn, in 2025).

B. Rules
- **R24.1** FPI inflow plus falling crude leads to long Nifty. Type: macro/positional · Market: Nifty 50 · TF: monthly · Entry: monthly FPI net equity inflow > ₹1 lakh crore and Brent down MoM · Exit: monthly FPI flow turns negative · Stop: number not given (Gemini's "earnings-downgrade stop" was invented) · Data: NSDL monthly FPI flows, Brent, Nifty · Testable: yes · Claim: none · Clarity: medium
- **R24.2** Rally broadening. Type: macro/positional · Market: Nifty Midcap 150 / Smallcap 250 vs Nifty 50 · TF: 1–3 months · Entry: overweight mid/small caps when monthly FPI inflow > ₹1 lakh crore and DII net flow < 0 (DIIs selling to FPIs) · Exit: book profits when the index reaches the 8–10% upside to fair value (Gemini), or when the condition fails · Data: NSDL FPI and NSE DII daily flows · Testable: yes · Claim: FPI-funded DII selling broadens the rally · Clarity: medium

C. Forecast: Indian equities have 8–10% upside to fair value (said around 1 Dec 2026; no time frame). On Nifty 25,893 that implies roughly 27,960–28,480 (my arithmetic).

D. Comment: R24.2 is the most original idea: when FPIs buy and DIIs sell, broader indices should outperform, and it can be tested with public flow data. "MSCI weight increases" as a risk is odd, since higher weights usually bring passive inflows; it probably means other markets' weights, so verify.

---

### Video 25: After 19% fall in a year, small-cap realty stock rises 4% despite Sensex, Nifty crash | LiveMint | livemint-11797396466049
Useful: PARTLY

A. Key points
1. Promoters buying shares in the open market is a confidence signal (Embassy Developments).
2. Project announcements with a specific GDV and launch timelines are fundamental triggers.
3. Geographic expansion: from North Bengaluru to East Bengaluru.
4. The stock is −19% over a year and rose 4% on a down day.

B. Rules
- **R25.1** Promoter open-market buying. Type: investing/positional · Market: NSE/BSE · TF: 3/6/12 months · Entry: after multiple promoter open-market purchase disclosures (count not given). **[test def]** ≥ 2 disclosures within 90 days, entry at the next open after the 2nd · Stop/Exit: number not given · Data: SEBI SAST/PIT filings (NSE "insider trading" disclosures) · Testable: yes · Claim: none · Clarity: medium
- **R25.2** Realty project-launch announcement. Type: investing · Entry: on a launch announcement with GDV · Testable: no (GDV threshold not given) · Clarity: low

C. Forecasts: none.

D. Comment: Insider/promoter buying is a well-known signal with free Indian data, which makes R25.1 a good backtest. Exclude creeping acquisitions made only to reach SAST thresholds.

---

### Video 26: Stronger rupee aids govt bonds amid fears of larger RBI rate hike | BusinessLine | bl-71763839
Useful: PARTLY

A. Key points
1. G-secs recovered from opening losses on falling oil and a rupee rally.
2. The 6.94% 2036 benchmark yield was 7.2990% at 10:05 am vs a 7.3027% Monday close, after touching 7.3178% (a three-day climb).
3. The rupee moved past 92 to about 91.70 (+0.6%), after nearly +3% in November, on heavy foreign equity buying.
4. The RBI decision is due Friday (4 Dec 2026).
5. The Reuters poll expects 25 bp; SBI, Deutsche Bank, J.P. Morgan, State Street and Nomura expect an outsized hike.
6. Q2 GDP of 7.9% gives RBI room to fight inflation.

B. Rules
- **R26.1** Oil-down plus INR-up leads to long G-sec. Type: macro/swing · Market: 10Y G-sec (constant-maturity gilt ETF/fund) · TF: 1–5 days · Entry: Brent down on the day and USD/INR down ≥ 0.5% (INR up), and yield below the intraday high · Stop: yield closes above the prior swing high (here 7.3178%). Gemini's "stop below the yield breakout" was the wrong direction for a long-bond position · Exit: number not given. **[test def]** 5-day hold · Data: daily 10Y yield, USD/INR, Brent · Testable: yes · Claim: none · Clarity: medium

C. Forecast: RBI policy on 4 Dec 2026: 25 bp consensus vs ≥ 50 bp (SBI, DB, JPM, State Street, Nomura). Record the outcome; it settles the V12 vs V26 disagreement.

D. Comment: A cross-asset rule with free data. A one-day rupee/oil move is noisy, so test multi-day versions as well.

---

### Video 27: Nifty200 earnings outlook: 102 stocks face FY27 estimate cuts, 71 see upgrades | CNBC-TV18 | cnbctv18-20055124
Useful: PARTLY (upgraded from Gemini's NO)

A. Key points
1. 102 Nifty200 companies saw FY27 estimate cuts and 71 saw upgrades (implied about 27 unchanged; my subtraction).
2. Upgrades/(upgrades+cuts) = 71/173 ≈ 0.41, so revision breadth is negative (my calculation).

B. Rules
- **R27.1** Earnings-revision breadth. Type: investing/macro · Market: Nifty200 stocks and index · TF: monthly/quarterly · Entry: prefer stocks with net FY EPS upgrades; treat an index revision ratio < 0.5 as a headwind · Stop/Exit: number not given · Data: consensus EPS revisions (Bloomberg/Trendlyne/brokers) · Testable: yes (if you have revision data) · Claim: none in the article; this is a well-documented factor · Clarity: medium

C. Forecasts: none.

D. Comment: Gemini dismissed this, but revision breadth is one of the more robust factors. The article gives one data point; the test needs a time series of revisions.

---

### Video 28: Nifty Realty surges 20% in November: which stocks are leading | CNBC-TV18 | cnbctv18-20044299
Useful: NO. It is a list of monthly returns (ABREL +31.15%, Prestige +26.88%, Godrej Prop +26.15%, Lodha +25.91%, Sobha +19.4%, Brigade ~19%, Oberoi >18%, DLF +16.7%, Phoenix ~16%, Anant Raj +0.7%) with no rule. The index broke a 2-month losing streak.

---

### Video 29: Afcons Infra shares jump 16% after Tata Sons consensus to provide liquidity to SP Group | CNBC-TV18 | cnbctv18-20045345
Useful: PARTLY

A. Key points
1. Tata Sons' listing-plan approval is a catalyst for group-linked stocks.
2. A liquidity event for a big Tata Sons shareholder (SP Group) moved SP Group stocks; Afcons rose 16%.
3. Debt reduction and less refinancing risk for the conglomerate.
4. Stocks far below their IPO price can move sharply on restructuring news.

B. Rules
- **R29.1** Holding-company liquidity event. Type: swing/event · Market: promoter-group stocks · TF: 1–10 days · Entry: on board approval of a holding-company listing plan that gives the promoter liquidity · Stop: previous day's low (Gemini) · Exit: number not given · Data: corporate announcements, OHLC · Testable: partly (few events) · Claim: none · Clarity: medium
- **R29.2 (UNVERIFIED)** Gemini's "avoid stocks/regional banks when a state announces farm loan waivers". Nothing in Gemini's own points for this article supports it; it looks copied from another article (the Maharashtra relief package story). Testable: n/a · Clarity: low. Drop it or verify it.

C. Forecasts: none.

D. Comment: The second Gemini rule is likely contamination from a different article. R29.1 is a rare event with a small sample.

---

### Video 30: Result of the 14-day Variable Rate Repo (VRR) auction held on December 14, 2026 | RBI | rbi-64191
Useful: PARTLY (data input)

A. Key points
1. Notified amount ₹50,000 crore; bids received ₹47,797 crore; allotted ₹47,797 crore.
2. Cut-off rate 6.01%; weighted average rate 6.02%.
3. Bids/notified ≈ 0.96, so the auction was undersubscribed (my calculation).

B. Rules
- **R30.1** VRR bid-cover as a liquidity gauge. Type: macro · Market: short-end rates, bank stocks, G-secs · TF: weekly · Signal: bid-cover < 1 means banks need little liquidity (surplus, softer short rates); bid-cover well above 1 means tight liquidity · Threshold: number not given. **[test def]** 1.0 and 1.5 · Entry/Stop/Exit: number not given · Data: RBI VRR/VRRR press releases, 3M T-bill yield · Testable: yes · Claim: none · Clarity: medium

C. Forecasts: none.

D. Comment: Under-subscription at a cut-off just above 6.00% suggests liquidity was not tight on 14 Dec. Check this against the policy repo rate after the 4 Dec decision.

---

### Video 31: Up 48% in 5 days! Small-cap stock under ₹50 jumps 5% | LiveMint | livemint-11797400412920
Useful: YES

A. Key points
1. Aayush Wellness rose 48% in 5 sessions, from ₹26.73 to ₹39.50 (BSE).
2. It opened with a gap at ₹38.12 and hit ₹39.50; market cap above ₹190 crore.
3. Entry into preventive healthcare and nutraceuticals (Arjuna Plus Tablets).
4. Q2 FY27 consolidated income ₹36.86 crore (+9.2% QoQ); PAT ₹1.08 crore.
5. H1 FY27 income ₹70.62 crore (+10.61% YoY); PAT ₹2.50 crore.
6. Mahesh M Ojha (KC Securities): resistance break at ₹39; targets ₹45 and ₹52; stops ₹32.50 and ₹29.

B. Rules
- **R31.1** Aayush Wellness breakout. Type: swing · Market: BSE microcap · TF: daily · Entry: break above ₹39 · Stop: ₹32.50 (first) / ₹29 (final) · Exit: ₹45, then ₹52 · Data: OHLC · Testable: yes · Claim: none · Clarity: high

C. Forecast: Aayush Wellness ₹45 / ₹52 (around 16 Dec 2026; no time frame).

D. Comment: The risk/reward is poor. From ₹39, the stop at ₹32.50 risks 16.7% (₹29 risks 25.6%) against +15.4% to the first target, so R:R < 1. Chasing a microcap after +48% in 5 days is a high-risk setup.

---

### Video 32: Health stock close to 52-week high jumps despite crash | LiveMint | livemint-11796105657611
Useful: YES

A. Key points
1. Park Medi World was resilient on capex news (hospital commissioning).
2. It uses all-cash acquisitions to add beds in dense urban clusters.
3. Support ₹218; resistance ₹245.
4. A closing breakout above ₹245 targets ₹270.
5. ₹270 is strong resistance; a sustained close above it could make new 52-week highs.

B. Rules
- **R32.1** Park Medi World closing breakout. Type: swing · Market: NSE stock · TF: daily · Entry: daily close > ₹245 · Stop: ₹218 · Exit: ₹270 · Testable: yes · Claim: none · Clarity: high
- **R32.2** Hospital all-cash bed acquisitions in line with guidance. Type: investing · Testable: no · Clarity: low

C. Forecast: Park Medi World ₹270 on a close above ₹245 (around 1 Dec 2026).

D. Comment: The stop is 11% below entry and the target only 10% above, so R:R ≈ 0.9. Use a tighter stop or a trailing exit when testing.

---

### Video 33: Jefferies India sees 23% more gains for Axis Bank | LiveMint | livemint-11796094379626
Useful: YES

A. Key points
1. Jefferies: Buy with a ₹1,710 target (1.6x Dec-28E book).
2. The stock went from ₹1,209 to ₹1,391 in one month (+15%).
3. It trades about 35% below ICICI Bank and about 15% below HDFC Bank; 11x FY28E PE, 1.5x adjusted PB; CET-1 15%.
4. CASA +14% YoY; retail deposit growth accelerating from 10% YoY in Sept 2026.
5. Retail disbursements +20–25% YoY; corporate credit strong for 5 quarters.
6. NIM flat QoQ in Q3, expanding from Q4; through-cycle NIM 3.8%.
7. 17% profit CAGR over FY26–29; ROE 14% by FY28; no capital raise needed (CET-1 15%).

B. Rules
- **R33.1** Axis Bank target. Type: investing/positional · Market: NSE stock · TF: number not given (usually 12 months) · Entry: around ₹1,391 · Stop: number not given · Exit: ₹1,710 · Testable: yes (track it) · Claim: 23% upside · Clarity: high
- **R33.2** Relative-valuation bank screen (generalised). Type: investing · Market: Indian private banks · Entry: P/B discount ≥ 15% to the peer median, CET-1 ≥ 15%, ROE rising toward ≥ 14% · Stop/Exit: number not given · Data: bank financials, P/B · Testable: partly (small universe) · Claim: none · Clarity: medium

C. Forecasts: Axis ₹1,710 (Jefferies, Dec 2026); NIM flat in Q3 FY27, expanding from Q4 FY27; 17% profit CAGR over FY26–29; ROE 14% by FY28.

D. Comment: Broker targets are a forecast to track, not a tested edge. R33.2 turns the reasoning into a screen.

---

### Video 34: Market Trading Guide: Castrol India, Signature Global among 4 stocks to buy for Wednesday | ET Markets | et-136339075
Useful: YES

A. Key points
1. Signature Global: buy ₹861, SL ₹820, target ₹925; rebound from ₹695–720 support; above the 20/50/200 EMA; RSI > 70.
2. Castrol India: buy ₹192, SL ₹187, target ₹200; bounce from ₹188; above the 20/50/100 MAs clustered at ₹190–192; breakout from ₹188–192 consolidation with a strong bullish candle.
3. GE Shipping: buy ₹1,625–1,630, SL ₹1,560, target ₹1,755; +4.17% day with a bullish candle and higher volume; above the 10/50/200 EMA.
4. Piramal Pharma: buy ₹248–250, SL ₹238, target ₹268; higher highs and higher lows; +3.96% bullish candle after a correction; above the 10/50/200 EMA.

B. Rules
- **R34.1** Signature Global: entry ₹861 · stop ₹820 · exit ₹925 · conditions: above the 20/50/200 EMA, RSI > 70 · Type: swing (1–5 days) · Testable: yes · Clarity: high
- **R34.2** Castrol India: entry ₹192 · stop ₹187 · exit ₹200 · conditions: above the 20/50/100 MA, breakout of ₹188–192 · Testable: yes · Clarity: high
- **R34.3** GE Shipping: entry ₹1,625–1,630 · stop ₹1,560 · exit ₹1,755 · conditions: above the 10/50/200 EMA, volume rising · Testable: yes · Clarity: high
- **R34.4** Piramal Pharma: entry ₹248–250 · stop ₹238 · exit ₹268 · conditions: HH-HL, above the 10/50/200 EMA · Testable: yes · Clarity: high
- **R34.5** Generic template from the four. Type: swing · Market: NSE F&O/large-mid caps · TF: daily, 1–10 days · Entry: next open after a close above the 10 (or 20), 50 and 200 EMA, a day gain ≥ 4%, and volume above its 20-day average · Stop: about 4–5% below entry (the examples' implied stops: 4.8%, 2.6%, 4.1%, 4.4%) · Exit: about 7–8% target (examples: 7.4%, 4.2%, 7.8%, 7.6%) · Data: OHLCV · Testable: yes · Claim: none · Clarity: medium (the "bullish candle" body size is not given)

C. Forecasts: the 4 targets above for the "Wednesday" session (article date not given; around early Dec 2026).

D. Comment: R:R is 1.6–1.9 in all four cases, which is a consistent template (R34.5). Signature Global's entry is already about 20% above support and requires RSI > 70, which is a momentum entry, not a dip.

---

### Video 35: Sensex, Nifty fall on expiry day as autos, rate worries weigh; Tata stocks rally on IPO nod | BusinessLine | bl-71765150
Useful: PARTLY

A. Key points
1. Expectations of a 50 bp RBI hike after strong Q2 FY27 GDP weighed on sentiment.
2. Autos (Maruti, M&M, TVS, Bajaj Auto) fell on November sales below estimates.
3. Tata group stocks rose on board approval for listing/IPO.
4. Nifty range is 25,800–26,100 until a decisive breakout.
5. Brent is sensitive to Strait of Hormuz tensions (freight and food import costs).

B. Rules
- **R35.1** Nifty range breakout. Type: swing · Market: Nifty futures · TF: daily · Entry: long on a daily close > 26,100; short on a daily close < 25,800 · Stop: number not given. **[test def]** the opposite range edge, or 1×ATR · Exit: number not given. **[test def]** range height (300 pts) projected · Testable: yes · Claim: none · Clarity: medium
- **R35.2** Avoid fresh longs ahead of an expected 50 bp hike. Type: macro · Entry: n/a · Exit: reduce exposure before the policy · Testable: partly (needs expectation data) · Clarity: low
- The auto-sales-miss rule is the same as R13.3, and the Tata listing nod is the same as R29.1 (not repeated).

C. Forecast: Nifty to stay in 25,800–26,100 until a breakout (1 Dec 2026, a Tuesday weekly expiry).

D. Comment: R35.1 and R46.1 give two different ranges for the same week (25,800–26,100 vs 25,551–26,143). Test both definitions.

---

### Video 36: RBI to conduct 14-day VRR auction under LAF on December 16, 2026 | RBI | rbi-64200
Useful: NO. It is an auction announcement with no data; the result feeds R30.1.

### Video 37: Gold slides 31% from January peak as US yields rise: Wise Finserv | BusinessLine | bl-71764317
Useful: NO. It is news with no rule. Context: gold −31% from its January 2026 peak (title); see R41.1.

---

### Video 38: Cupid share price soars nearly 300% in 2026: can it continue? | LiveMint | livemint-11796024666261
Useful: YES

A. Key points
1. Strong uptrend with higher highs and higher lows.
2. The 20-DEMA acts as support for buying dips.
3. A cup-and-handle breakout is a continuation signal.
4. Key support ₹400; the trend persists while price stays above it.
5. V2 Retail partnership: ₹400 crore guaranteed revenue over 12 months.
6. Guidance upgrade: FY27 revenue ≥ ₹880 crore, net profit ≥ ₹275 crore.
7. Domestic FMCG/healthcare share was 67% in H1 FY27 vs 41% in FY26 (Gemini wrongly called this YoY).
8. Index inclusions: BSE Group A, Nifty Smallcap 250, FTSE EM.

B. Rules
- **R38.1** Buy dips to the 20-DEMA in an uptrend. Type: swing · Market: NSE stocks · TF: daily · Entry: low touches the 20-DEMA in an uptrend. **[test def]** uptrend = close > 50-DMA and 20-DEMA rising; touch = low ≤ 20-DEMA × 1.01 · Stop: close below the 20-DEMA · Exit: not given. **[test def]** trailing close below the 20-DEMA, or 2R · Testable: yes · Claim: none · Clarity: medium
- **R38.2** Cup-and-handle breakout. Type: swing · Entry: break above handle resistance · Stop: below the handle low · Exit: not given (the classic test uses cup depth projected) · Testable: partly (pattern detection is subjective) · Clarity: medium
- **R38.3** Cupid level: hold longs while price > ₹400; exit on a sustained break below ₹400 · Type: swing/positional · Testable: yes · Clarity: high
- **R38.4** Business-mix shift. Type: investing · Entry: domestic revenue share rising sharply (e.g., 41% to 67%) · Testable: no · Clarity: low

C. Forecast: Cupid FY27 revenue ≥ ₹880 crore and PAT ≥ ₹275 crore (management guidance). Check at the FY27 results (around May 2027).

D. Comment: The guidance implies a net margin of about 31% (275/880), which is unusually high for FMCG/healthcare, so verify it (the article or summary may be wrong). R38.1 is a standard, testable momentum-pullback rule.

---

### Video 39: FII return unlikely despite 7.5% GDP growth in FY27: DBS, BlackRock and Nomura | BusinessLine | bl-71765321
Useful: PARTLY

A. Key points
1. BlackRock: FIIs want evidence of AI deployment and profitability in earnings before committing.
2. DBS: rupee stability is the main factor for foreign debt allocation, along with benchmark yield spreads.
3. Nomura: real GDP to slow to 6.7% in FY28 from about 7.5% in FY27 (weak rural economy, price pressure).

B. Rules
- **R39.1** FPI debt flows vs rupee stability. Type: macro · Market: Indian G-secs / INR · TF: monthly · Signal: expect FPI debt inflows when USD/INR realised volatility is low and the India–US 10Y spread widens · Thresholds: number not given · Data: NSDL debt flows, USD/INR, yields · Testable: yes · Claim: rupee stability is the key driver (DBS) · Clarity: medium
- **R39.2** Buy companies with proven AI profitability (Gemini). Type: investing · Testable: no · Clarity: low
- **R39.3** Underweight rural/consumer stocks when GDP forecasts are cut on rural weakness. Type: macro · Testable: partly · Clarity: low

C. Forecasts: Nomura India GDP FY27 about 7.5%, FY28 6.7% (Dec 2026).

D. Comment: Mostly opinion. R39.1 is the only quantifiable relationship.

---

### Video 40: Money Market Operations as on December 13, 2026 | RBI | rbi-64193
Useful: NO. 13 Dec 2026 was a Sunday and all volumes are 0.00.

---

### Video 41: Fedbank Financial to auction thousands of gold ornaments on December 24 | CNBC-TV18 | cnbctv18-20045130
Useful: PARTLY

A. Key points
1. Fedfina announced public auctions of pledged gold on 24 Dec (unmet margin calls, NPAs).
2. Gold is down over 25% in rupee terms since January, which triggered margin calls across gold-loan NBFCs.
3. Q2: gold loan disbursements +31% YoY to ₹5,822 crore; gold loan AUM +77% YoY to ₹11,917 crore; LTV 68%.

B. Rules
- **R41.1** Gold crash leads to avoiding or shorting gold-loan NBFCs. Type: positional · Market: Fedbank, Muthoot Finance, Manappuram · TF: weeks · Entry: short or exit when gold (INR) is down ≥ 25% from its peak (Gemini's ">25%") and auctions are announced · Stop: above the recent swing high · Exit: cover when gold stabilises or NPA recovery completes (not quantified) · Data: MCX gold, NBFC prices, auction notices, GNPA · Testable: yes (few episodes, e.g., 2013) · Claim: none · Clarity: medium

C. Forecast/event: Fedbank auction on 24 Dec 2026. Check Q3 FY27 GNPA and credit costs at gold-loan NBFCs.

D. Comment: A 68% LTV with a 25% gold fall means an effective LTV of about 91% on loans made at January prices (my arithmetic), which explains the margin calls. Fast AUM growth (+77%) at peak prices adds to the risk. This conflicts with Packet 04's Manappuram buy call.

---

### Video 42: Rupee at 8-month high, breaches 92 per dollar for first time since March 2026 | CNBC-TV18 | cnbctv18-20045029
Useful: PARTLY

A. Key points
1. Rupee strength tracks large FPI equity inflows.
2. Corporate dollar sales support the rupee.
3. Lower crude supports the rupee.
4. RBI pausing dollar purchases helped the recovery.
5. Expected RBI hikes support the rupee.
6. Strong GDP (7.9% in Q2) gives RBI room to hike.
7. A strong DXY is a headwind.

B. Rules
- **R42.1** Record FPI month leads to long Indian equities. Type: macro/positional · Market: Nifty · TF: monthly · Entry: monthly FPI net equity inflow above its prior 24-month maximum **[test def]** · Exit: monthly FPI flow turns negative · Stop: number not given · Data: NSDL monthly flows · Testable: yes · Claim: none · Clarity: medium. Gemini's "> $16 bn" threshold is not supported by its own points.
- **R42.2** INR drivers composite. Type: macro · Market: USD/INR · TF: weekly · Entry: short USD/INR when FPI equity inflows are strong, Brent is falling and DXY is falling · Stop/Exit: number not given · Data: FPI flows, Brent, DXY, USD/INR · Testable: partly · Clarity: medium

C. Forecasts: none dated.

D. Comment: Monthly flow data arrives after the move, so test with a lag (enter the month after the record). This overlaps with R24.1, so test them together.

---

### Video 43: Japan's Nikkei closes at 2-week high as AI, domestic-demand plays rally | ET Markets | et-136288227
Useful: PARTLY

A. Key points
1. Nikkei up for a 3rd straight session: +2.32% to 60,070.75, after Wall Street gains.
2. Chips: Advantest and Tokyo Electron +6% each; Kioxia +12.38%.
3. Fibre-optic makers: Fujikura +9.2%, Furukawa Electric +11.58%.
4. Contractors: Taisei +5.15%, Obayashi +3.29%.

B. Rules
- **R43.1** AI/semis momentum after 3 up days. Type: swing · Market: Japan/US semis (for India, test on the Nifty IT index or EMS stocks) · TF: daily · Entry: buy after 3 consecutive up closes following a US tech rally · Stop: previous swing low · Exit: trailing stop (not quantified) · Data: OHLC · Testable: yes · Claim: none · Clarity: low

C. Forecasts: none.

D. Comment: Buying after 3 up days often mean-reverts, so test it against buying after 3 down days. Its relevance to Indian traders is low.

---

### Video 44: Up 172% in 1 yr, MTAR Technologies shares jump 20% today: SpaceX-Bloom Energy connection | LiveMint | livemint-11796099766534
Useful: YES

A. Key points
1. MTAR is a proxy for AI infrastructure: it supplies hot boxes and electrolyser units to Bloom Energy.
2. Bloom is 55–65% of MTAR's revenue (concentration risk).
3. In one move it reclaimed the 20-DMA (5,865), 50-DMA (6,689.90) and 200-DMA (6,118.70).
4. Resistance 7,200–7,300; supply ceiling 7,700–8,100.
5. Support: the 50-DMA (6,689.90), then 5,865–6,120.
6. Structural floor 5,200–5,350.
7. Management targets 80% revenue growth in FY27; order book ₹5,000 crore.

B. Rules
- **R44.1** Triple-MA reclaim (generalised). Type: swing · Market: NSE stocks · TF: daily · Entry: next open after a single daily close above the 20, 50 and 200 DMA when the prior close was below all three, with volume above 2× its 20-day average **[test def for volume]** · Stop: below the 50-DMA (Gemini) · Exit: not given generically. **[test def]** 2R or a 20-day hold · Testable: yes · Claim: none · Clarity: high
- **R44.2** MTAR specific. Entry: above the 200-DMA after base-building · Stop: below the 50-DMA (6,689.90) or the floor (5,200) · Exit: 7,200–7,300, then 7,700–8,100 · Testable: yes · Clarity: medium (two stops far apart)
- **R44.3** Supply-chain partners of AI infrastructure. Type: investing · Testable: no · Clarity: low

C. Forecasts: MTAR FY27 revenue growth of 80% (management). Check at the FY27 results. Levels as above (Dec 2026).

D. Comment: The MA order (50 > 200 > 20) shows the stock had fallen sharply before this; reclaiming all three takes a +20% day. R44.1 is a clean scanner rule. The 55–65% single-client exposure is the main risk.

---

### Video 45: Top stocks to watch today: Tata Steel, Dr Reddy's, TVS Motor, Paras Defence, IEX and 10 others on 4 December | LiveMint | livemint-11796352735281
Useful: PARTLY

A. Key points
1. IEX November volume 13,606 MU (+19.3% YoY); DAM price ₹4.09 per unit (+33%); RTM ₹3.89 (+24%).
2. Paras Defence is Airbus's Indian partner for 5 UAS platforms (Flexrotor, Capa X, Aliaca, VSR700, U145) for MoD and MHA tenders.
3. INOX India: ₹500 crore MoU with Gujarat (Vadodara, Kutch) for cryogenic and space-test equipment.
4. Sky Gold and Diamonds: QIP floor price ₹871.98.

B. Rules
- **R45.1** IEX monthly volume growth. Type: positional · Market: IEX · TF: monthly · Entry: buy when monthly traded volume YoY ≥ 15% (Gemini: ≥ 19%) · Exit: when YoY growth falls below the threshold **[test def]** · Stop: number not given · Data: IEX monthly business updates · Testable: yes · Claim: none · Clarity: medium. I dropped Gemini's "rising clearing price" condition: IEX earns a per-unit volume fee, and high prices can reduce volumes.
- **R45.2** QIP floor-price behaviour. Type: swing/event · Market: NSE stocks · TF: 30 days · Test: does price drift toward the QIP floor/issue price after a QIP launch? · Entry/Stop/Exit: number not given · Data: QIP notices, OHLC · Testable: partly · Clarity: low
- **R45.3** Defence/industrial MoU or partnership announcement leads to buying. Type: swing/event · Entry: on announcement · Exit/Stop: number not given · Testable: partly (event study) · Clarity: low

C. Forecasts: none.

D. Comment: The only monthly-data rule here is IEX. "Monitor Sky Gold during the QIP" is not a rule; R45.2 turns it into a testable question.

---

### Video 46: Nifty's Next BIG Move? This Liquidity Sweep Holds the Clue! | Buvanesh The Trader | q-_ioAd8Qp8
Useful: PARTLY

A. Key points
1. Nifty opened above 26,000 and then fell on selling pressure.
2. The speaker sees a 50-50 bullish/bearish setup.
3. Consolidation zone 25,551–26,143; watch for a breakout.
4. Liquidity sweep and swing points are discussed, but with no defined rules.

B. Rules
- **R46.1** Nifty range breakout. Type: swing · Market: Nifty · TF: daily · Entry: long on a close > 26,143; short on a close < 25,551 · Stop: number not given · Exit: number not given · Testable: yes · Claim: none · Clarity: medium

C. Forecasts: none dated (video date not given).

D. Comment: "Liquidity sweep" (a stop-run beyond a swing high or low, then reversal) could be coded, but the speaker gave no definition. Compare with R35.1's range.

---

### Video 47: Fix My Backtest: With Mark Anderson | Option Omega | q-yWKO38PPg
Useful: NO. General commentary with no rules.

### Video 48: Angel One Me Stop Loss and Target Kaise Lagaye? | Broker Lab | tjPN23W-6P0
Useful: NO. It is a broker-app order tutorial. ITC entry ₹280 / SL ₹279 / target ₹285 is only an example of entering an order, not a strategy. Gemini mislabelled it as a rule.

### Video 49: Session 3: The Risk Free Rate | Aswath Damodaran | xV80dt1OZtQ
Useful: NO. A valuation lecture (risk-free rate concept) with no trading rule.

### Video 50: Gold - Silver Central Banks की Buying, Jobs Data Weak | Share Market Analysis | zkoTUiVUrZo
Useful: NO. Commentary with no rules or numbers given.

---

## 1. Top 10 most promising rules

1. **R6.1 RSI(2) < 10 above SMA200, exit above SMA5.** Fully specified with published evidence; the key test is whether its edge beats simply holding Nifty during the same days.
2. **R44.1 Triple-MA reclaim in one candle.** Purely mechanical and easy to scan across the NSE universe.
3. **R24.2 FPI buying while DIIs sell leads to mid/small caps outperforming.** An original flow idea testable with free NSDL/NSE data.
4. **R25.1 Repeated promoter open-market buying.** A classic insider signal with free SAST/PIT data and a large sample.
5. **R11.1 Ace-investor bulk-deal event study.** Free bulk-deal archive; it shows whether the "follow the big name" trade works after costs.
6. **R10.1 Buyback tender arbitrage.** Payoff maths is known in advance; only the acceptance ratio is uncertain.
7. **R27.1 Earnings-revision breadth.** A well-documented factor; needs consensus revision data.
8. **R21.2 FPI index-futures short covering (participant-wise OI).** Free daily data with a clear extreme-positioning signal.
9. **R34.5 Multi-EMA + ≥ 4% bullish day + volume template.** Four live examples share a consistent 1.6–1.9 R:R structure.
10. **R41.1 Gold-loan NBFCs after a ≥ 25% gold fall.** A clear causal chain (LTV maths) and a live event to track (24 Dec auction).

## 2. CSV

```csv
packet,video_id,title,rule,type,market,timeframe,entry,stop,exit,conditions,data_needed,testable,claim,clarity
Packet_2026-12-16_03,GwfotgT2NTc,"Why I Trust the 20 Period MA","R4.1 Buy pullbacks to rising 20 MA",swing,"Any (Nifty/F&O stocks)",number not given,"Pullback to 20 MA while MA20 rising; [test def] low<=MA20*1.005 then close>prior high","number not given; [test def] close<MA20","number not given; [test def] close>=MA20+2*ATR14","MA20 slope>0",OHLC,partly,none,medium
Packet_2026-12-16_03,GwfotgT2NTc,"Why I Trust the 20 Period MA","R4.2 Short rallies into falling 20 MA",swing,"Any",number not given,"Rally to MA20 while MA20 falling","number not given; [test def] close>MA20","number not given","MA20 slope<0",OHLC,partly,none,medium
Packet_2026-12-16_03,XjTAti2RsJU,"I Tested Larry Connors' RSI(2) Over 14 Years (70% Win Rate)","R6.1 RSI(2) long above SMA200",swing,"Index futures (Nifty/BankNifty)","Daily, few days","Next open after close with RSI(2)<10","None (test 3*ATR or 10-day time stop)","First close>SMA5","Close>SMA200","Daily OHLC",yes,"~70% win rate over 14 yrs; edge mostly beta",high
Packet_2026-12-16_03,XjTAti2RsJU,"I Tested Larry Connors' RSI(2) Over 14 Years (70% Win Rate)","R6.2 RSI(2) short below SMA200",swing,"Index futures","Daily, few days","Next open after close with RSI(2)>90",None,"Not given; [test def] close<SMA5","Close<SMA200","Daily OHLC",yes,none,medium
Packet_2026-12-16_03,XjTAti2RsJU,"I Tested Larry Connors' RSI(2) Over 14 Years (70% Win Rate)","R6.3 Strip beta: compare strategy vs index exposure and report alpha t-stat",other,"Any",n/a,n/a,n/a,n/a,"Same exposure days","Strategy and index returns",yes,"RSI(2) alpha not significant",high
Packet_2026-12-16_03,livemint-11796100516414,"Afcons Infrastructure share price jumps 13%: Key levels to watch","R8.1 Afcons buy on sustained close above 250",swing,"NSE stock",Daily,"Sustained close>250; [test def] 2 closes",number not given,280,"Price>20 and 50 DEMA",OHLC,yes,none,medium
Packet_2026-12-16_03,livemint-11796100516414,"Afcons Infrastructure share price jumps 13%: Key levels to watch","R8.2 No daily breakout longs while below 20-week EMA with weekly RSI<40 and MACD<0",swing,"NSE stocks","Daily/Weekly","Only after weekly close>20W EMA",n/a,n/a,"Weekly RSI<40 and MACD<0 = block",OHLC,yes,none,high
Packet_2026-12-16_03,bl-71759596,"Nifty set for positive start; GDP data and RBI policy in focus","R9.1 Underweight rate-sensitive sectors before expected RBI hike",macro,"Nifty Bank/Realty/Consumer Durables vs Nifty","Policy window","Hike is consensus; [test def] T-10 days",number not given,"[test def] T+5 days","Hike expected (size not given)","RBI dates, polls, sector indices",partly,none,medium
Packet_2026-12-16_03,bl-71759596,"Nifty set for positive start; GDP data and RBI policy in focus","R9.2 Long sectors with top FPI net buying",macro,"NSE sector indices",Fortnightly,"Top sectors by NSDL fortnightly FPI flow",number not given,"Next fortnight rebalance",none,"NSDL fortnightly sector flows",yes,none,medium
Packet_2026-12-16_03,cnbctv18-20044759,"Market Pulse: Key triggers to watch before the December 1 trading session","R10.1 Buyback tender arbitrage (Zee at 91)",positional,"NSE stock","Record date to close","Buy if market price<91 by more than expected loss on unaccepted shares",number not given,"Tender then sell unaccepted","Acceptance ratio (not given)","Buyback documents, past acceptance ratios",yes,none,medium
Packet_2026-12-16_03,cnbctv18-20044759,"Market Pulse: Key triggers to watch before the December 1 trading session","R10.2 Long banks on CRR daily-maintenance relaxation (99% to 90%)",macro,"Bank stocks",number not given,"On effective date",number not given,number not given,"Weak link",RBI notices,partly,none,low
Packet_2026-12-16_03,cnbctv18-20044759,"Market Pulse: Key triggers to watch before the December 1 trading session","R10.3 Long Nifty/manufacturing on GDP and IIP beats",macro,"Nifty, manufacturing stocks",number not given,"GDP and IIP above consensus (Gemini thresholds 7.5%/10% unsupported)",number not given,number not given,none,"GDP/IIP vs consensus",partly,none,medium
Packet_2026-12-16_03,livemint-11797401405730,"Bajaj Healthcare soars 13% after Vijay Kedia picks 3% stake","R11.1 Buy next open after ace investor bulk deal >=2%",swing,"NSE/BSE small caps","5/20/60 days","Next open after disclosure",number not given,"number not given; [test def] fixed holds","Optional rev YoY>15% and PAT YoY>20%","Bulk deal archive, OHLC",yes,"Bulk deal triggers momentum",medium
Packet_2026-12-16_03,bl-71759916,"Indian bonds sink as traders fear larger move in RBI policy","R12.1 Reduce duration/short G-sec when CPI>6%",macro,"Indian G-secs","20 days after CPI","CPI print>6%",number not given,"CPI<6%",none,"CPI, 10Y yield",yes,none,medium
Packet_2026-12-16_03,bl-71759916,"Indian bonds sink as traders fear larger move in RBI policy","R12.2 GDP beat implies higher hike odds and yields",macro,"Indian G-secs",number not given,"GDP>consensus (Gemini 7% unsupported)",number not given,number not given,none,"GDP vs consensus, yields",partly,none,low
Packet_2026-12-16_03,bs-126120100652,"M&M shares tank 4% after Nov auto sales disappoint","R13.1 M&M buy 3300-3200 near 200-DMA",swing,"NSE stock",Daily,"3300-3200","number not given; [test def] close<200DMA*0.98",3550,none,OHLC,yes,none,medium
Packet_2026-12-16_03,bs-126120100652,"M&M shares tank 4% after Nov auto sales disappoint","R13.2 M&M short on sustained break below 3380 (20-DMA)",swing,"NSE stock",Daily,"Sustained close<3380",number not given,3200,none,OHLC,yes,none,medium
Packet_2026-12-16_03,bs-126120100652,"M&M shares tank 4% after Nov auto sales disappoint","R13.3 Short/avoid auto stocks after monthly sales miss",swing,"Auto stocks","1-10 days","Next open after flat/negative YoY or below-estimate sales",number not given,"number not given; [test def] 5 days","Monthly sales on 1st","Sales releases, consensus",yes,none,medium
Packet_2026-12-16_03,cnbctv18-20043940,"Kospi jumps 4%; Asian markets rally as AI stocks recover","R14.1 Buy when positioning at multi-year low",macro,"Equity indices",number not given,"Positioning at multi-year low (proxy CFTC/NSE FII OI)",N/A,"Extreme greed (undefined)",none,"Positioning proxy",partly,none,low
Packet_2026-12-16_03,cnbctv18-20043940,"Kospi jumps 4%; Asian markets rally as AI stocks recover","R14.2 Long local index on government rescue-fund announcement",macro,"Country index",number not given,"On announcement",N/A,"After initial rally (not given)",none,"Event dates",partly,none,low
Packet_2026-12-16_03,livemint-11796111535586,"Small-cap dredging stock jumps 9% despite Sensex, Nifty fall","R16.1 Enter turnarounds only after N consecutive profitable quarters",investing,"NSE/BSE",Quarterly,"After N profitable quarters (N not given; test 1 vs 2)",number not given,number not given,"Loss to profit turnaround","Quarterly results",partly,none,medium
Packet_2026-12-16_03,livemint-11796122159100,"Penny stock under 10 hits upper circuit despite Sensex, Nifty crash","R18.1 Penny stock 5% UC after results with rev YoY>=15% and narrowing EBITDA loss",swing,"Stocks under Rs10","5/20 days","Next open after UC",Previous close,"number not given; [test def] 5/20-day hold","Price<10, rev YoY>=15%, EBITDA loss narrowing","Results, circuits, OHLC",yes,none,medium
Packet_2026-12-16_03,bs-126120101137,"BlackRock sees India growth easing to 7% in 2027","R19.1 Overweight AI-using banks/internet platforms and enablers (utilities/grids/industrials/defence)",investing,"Indian equities","5 yr+","Accumulate on dips",number not given,Long-term,none,n/a,no,"Earnings to mid-teens",low
Packet_2026-12-16_03,bs-126120101137,"BlackRock sees India growth easing to 7% in 2027","R19.2 Overweight short-term USTs and local-currency EM debt",macro,"Global bonds",number not given,n/a,number not given,"Rebalance on rate shift",none,n/a,no,none,low
Packet_2026-12-16_03,bs-126120101137,"BlackRock sees India growth easing to 7% in 2027","R19.3 Long India when FPI ownership turns up from multi-year low",macro,"Nifty",Quarterly,"FPI ownership % turns up from low",number not given,number not given,none,"FPI ownership data",partly,"Underweight to neutral shift = tens of billions inflow",low
Packet_2026-12-16_03,cnbctv18-20055467,"Eternal shares rise as Bernstein raises target by 43%","R20.1 Quick commerce: >1000 dark stores + slowing net adds + less discounting",investing,"Eternal, Swiggy",Quarterly,"KPIs met",number not given,"Competition spikes",">1000 stores; net adds falling QoQ","Company KPIs",partly,"1000 stores = minimum viable scale",medium
Packet_2026-12-16_03,livemint-11796062527007,"NSE index option volumes hit 8-month high in November","R21.1 Long exchange/broker stocks on F&O-volume-boosting regulatory change",positional,"BSE, Angel One","Event +/-20 days","On announcement",number not given,number not given,none,"Circular dates, F&O turnover",partly,"Volumes to rise after Dec 7",medium
Packet_2026-12-16_03,livemint-11796062527007,"NSE index option volumes hit 8-month high in November","R21.2 Long Nifty when FPI index position rises from extreme short",positional,"Nifty",Daily/Weekly,"[test def] FPI long ratio crosses above 20th percentile",number not given,number not given,none,"NSE participant-wise OI",yes,none,medium
Packet_2026-12-16_03,et-136471127,"Sebi's new CAS rules kick in December 7","R23.1 Close/roll expiring index positions before 3:30 pm; settlement = VWAP 3:30-3:40 (verify)",other,"NSE index F&O","Expiry day",n/a,number not given,"Before 3:30 pm","Timings conflict in notes - verify","NSE circular, tick data",partly,none,medium
Packet_2026-12-16_03,bl-71765125,"Indian markets have 8-10% upside as FPI inflows return","R24.1 Long Nifty when monthly FPI inflow>Rs1 lakh cr and Brent down MoM",macro,"Nifty 50",Monthly,"Both conditions met",number not given,"Monthly FPI flow negative",none,"NSDL flows, Brent",yes,none,medium
Packet_2026-12-16_03,bl-71765125,"Indian markets have 8-10% upside as FPI inflows return","R24.2 Overweight mid/small caps when FPI inflow>Rs1 lakh cr and DII net<0",macro,"Midcap 150/Smallcap 250 vs Nifty","1-3 months","Both conditions met",number not given,"8-10% index upside reached or condition fails",none,"NSDL FPI, NSE DII flows",yes,"FPI-funded DII selling broadens rally",medium
Packet_2026-12-16_03,livemint-11797396466049,"After 19% fall, small-cap realty stock rises 4%","R25.1 Buy after >=2 promoter open-market purchases within 90 days",investing,"NSE/BSE","3/6/12 months","[test def] next open after 2nd disclosure",number not given,number not given,"Exclude creeping SAST buys","SAST/PIT filings",yes,none,medium
Packet_2026-12-16_03,livemint-11797396466049,"After 19% fall, small-cap realty stock rises 4%","R25.2 Monitor realty project launches with GDV",investing,"Realty stocks",number not given,"On launch announcement",N/A,N/A,"GDV threshold not given",Announcements,no,none,low
Packet_2026-12-16_03,bl-71763839,"Stronger rupee aids govt bonds amid fears of larger RBI rate hike","R26.1 Long 10Y G-sec when Brent down and INR up >=0.5% on the day",macro,"10Y G-sec/gilt ETF","1-5 days","Conditions met and yield below intraday high","Yield closes above prior swing high (e.g. 7.3178%)","number not given; [test def] 5 days",none,"10Y yield, USDINR, Brent",yes,none,medium
Packet_2026-12-16_03,cnbctv18-20055124,"Nifty200 earnings outlook: 102 stocks face FY27 estimate cuts, 71 upgrades","R27.1 Prefer stocks with net EPS upgrades; index revision ratio<0.5 = headwind",investing,"Nifty200",Monthly/Quarterly,"Net upgrades",number not given,number not given,"Ratio=71/173=0.41 now","Consensus EPS revisions",yes,none,medium
Packet_2026-12-16_03,cnbctv18-20045345,"Afcons Infra shares jump 16% after Tata Sons consensus","R29.1 Buy promoter-group stocks on holding-co listing plan approval",swing,"Group stocks","1-10 days","On board approval news","Previous day low",number not given,none,"Announcements, OHLC",partly,none,medium
Packet_2026-12-16_03,cnbctv18-20045345,"Afcons Infra shares jump 16% after Tata Sons consensus","R29.2 UNVERIFIED: avoid stocks/banks on state farm-loan waiver (not supported by this article)",other,n/a,n/a,n/a,n/a,n/a,"Likely copied from another article",n/a,no,none,low
Packet_2026-12-16_03,rbi-64191,"Result of the 14-day VRR auction held on December 14, 2026","R30.1 VRR bid-cover as liquidity gauge (<1 surplus; >1.5 tight [test def])",macro,"Short rates, banks, G-secs",Weekly,number not given,number not given,number not given,"Bid-cover 0.96 on Dec 14 (47797/50000)","RBI VRR results, T-bill yields",yes,none,medium
Packet_2026-12-16_03,livemint-11797400412920,"Up 48% in 5 days! Small-cap stock under 50 jumps 5%","R31.1 Aayush Wellness buy above 39",swing,"BSE microcap",Daily,"Break above 39","32.50 then 29","45 then 52","R:R<1 to first target",OHLC,yes,none,high
Packet_2026-12-16_03,livemint-11796105657611,"Health stock close to 52-week high jumps despite crash","R32.1 Park Medi World buy on close above 245",swing,"NSE stock",Daily,"Close>245",218,270,"R:R~0.9",OHLC,yes,none,high
Packet_2026-12-16_03,livemint-11796105657611,"Health stock close to 52-week high jumps despite crash","R32.2 Hospitals doing all-cash bed acquisitions per guidance",investing,"Hospital stocks",Long-term,"Post-acquisition",N/A,Long-term hold,none,Announcements,no,none,low
Packet_2026-12-16_03,livemint-11796094379626,"Jefferies sees 23% more gains for Axis Bank","R33.1 Axis Bank buy target 1710",investing,"NSE stock","number not given (~12m)","~1391",number not given,1710,"11x FY28E PE, 1.5x adj PB, CET-1 15%",Price,yes,"23% upside",high
Packet_2026-12-16_03,livemint-11796094379626,"Jefferies sees 23% more gains for Axis Bank","R33.2 Private bank screen: P/B discount>=15% to peers, CET-1>=15%, ROE rising to >=14%",investing,"Private banks",Quarterly,"Screen met",number not given,number not given,none,"Bank financials, P/B",partly,none,medium
Packet_2026-12-16_03,et-136339075,"Market Trading Guide: Castrol India, Signature Global among 4 stocks to buy","R34.1 Signature Global buy 861",swing,"NSE stock","1-5 days",861,820,925,"Above 20/50/200 EMA; RSI>70; rebound from 695-720",OHLC,yes,none,high
Packet_2026-12-16_03,et-136339075,"Market Trading Guide: Castrol India, Signature Global among 4 stocks to buy","R34.2 Castrol India buy 192",swing,"NSE stock","1-5 days",192,187,200,"Above 20/50/100 MA; breakout 188-192",OHLC,yes,none,high
Packet_2026-12-16_03,et-136339075,"Market Trading Guide: Castrol India, Signature Global among 4 stocks to buy","R34.3 GE Shipping buy 1625-1630",swing,"NSE stock","1-5 days","1625-1630",1560,1755,"Above 10/50/200 EMA; +4.17% day; volume up",OHLCV,yes,none,high
Packet_2026-12-16_03,et-136339075,"Market Trading Guide: Castrol India, Signature Global among 4 stocks to buy","R34.4 Piramal Pharma buy 248-250",swing,"NSE stock","1-5 days","248-250",238,268,"HH-HL; above 10/50/200 EMA; +3.96% day",OHLC,yes,none,high
Packet_2026-12-16_03,et-136339075,"Market Trading Guide: Castrol India, Signature Global among 4 stocks to buy","R34.5 Template: close above 10/20, 50, 200 EMA + day gain>=4% + volume>20d avg",swing,"NSE F&O/large-mid caps","1-10 days","Next open","~4-5% below entry","~7-8% target","Bullish candle size not given",OHLCV,yes,none,medium
Packet_2026-12-16_03,bl-71765150,"Sensex, Nifty fall on expiry day; Tata stocks rally on IPO nod","R35.1 Nifty range breakout 25800-26100",swing,"Nifty futures",Daily,"Long close>26100; short close<25800","number not given; [test def] opposite edge or 1 ATR","number not given; [test def] 300-pt projection",none,OHLC,yes,none,medium
Packet_2026-12-16_03,bl-71765150,"Sensex, Nifty fall on expiry day; Tata stocks rally on IPO nod","R35.2 Avoid fresh longs ahead of expected 50 bp hike",macro,"Nifty",Policy window,None,N/A,"Reduce exposure","50 bp expected","Policy expectations",partly,none,low
Packet_2026-12-16_03,livemint-11796024666261,"Cupid share price soars nearly 300% in 2026","R38.1 Buy dips to 20-DEMA in uptrend",swing,"NSE stocks",Daily,"[test def] low<=20DEMA*1.01 with close>50DMA and 20DEMA rising","Close below 20-DEMA","Not given; [test def] trail 20-DEMA or 2R",Uptrend,OHLC,yes,none,medium
Packet_2026-12-16_03,livemint-11796024666261,"Cupid share price soars nearly 300% in 2026","R38.2 Cup-and-handle breakout",swing,"NSE stocks",Daily/Weekly,"Break above handle resistance","Below handle low","Not given",Pattern,OHLC,partly,none,medium
Packet_2026-12-16_03,livemint-11796024666261,"Cupid share price soars nearly 300% in 2026","R38.3 Cupid: hold while above 400; exit on sustained break",positional,"NSE stock",Daily,Holding,"Sustained break<400","Break<400",none,OHLC,yes,none,high
Packet_2026-12-16_03,livemint-11796024666261,"Cupid share price soars nearly 300% in 2026","R38.4 Invest where domestic revenue share rises sharply (41% to 67%)",investing,"NSE stocks",Half-yearly,"Mix shift confirmed",number not given,"Growth plateaus",none,"Segment data",no,none,low
Packet_2026-12-16_03,bl-71765321,"FII return unlikely despite 7.5% GDP growth in FY27","R39.1 Expect FPI debt inflows when INR volatility low and India-US 10Y spread widens",macro,"G-secs/INR",Monthly,number not given,number not given,number not given,"Thresholds not given","NSDL debt flows, USDINR vol, yields",yes,"Rupee stability is key (DBS)",medium
Packet_2026-12-16_03,bl-71765321,"FII return unlikely despite 7.5% GDP growth in FY27","R39.2 Buy companies with proven AI profitability",investing,"Equities",number not given,"Post-earnings evidence",number not given,"AI gains not shown",none,Earnings,no,none,low
Packet_2026-12-16_03,bl-71765321,"FII return unlikely despite 7.5% GDP growth in FY27","R39.3 Underweight rural/consumer when GDP forecasts cut on rural weakness",macro,"Consumer/rural stocks",number not given,"GDP forecast cut",number not given,"Rural demand normalises",none,"Forecasts, sector indices",partly,"GDP FY28 6.7% (Nomura)",low
Packet_2026-12-16_03,cnbctv18-20045130,"Fedbank Financial to auction gold ornaments on December 24","R41.1 Short/avoid gold-loan NBFCs when gold (INR) down >=25% from peak and auctions announced",positional,"Fedbank, Muthoot, Manappuram",Weeks,"Conditions met","Above recent swing high","Gold stabilises / NPA recovery",LTV 68%,"MCX gold, NBFC prices, GNPA",yes,none,medium
Packet_2026-12-16_03,cnbctv18-20045029,"Rupee at 8-month high, breaches 92 per dollar","R42.1 Long Nifty after monthly FPI inflow exceeds prior 24-month max",macro,"Nifty",Monthly,"[test def] enter month after record",number not given,"Monthly FPI flow negative","Gemini >$16bn unsupported","NSDL monthly flows",yes,none,medium
Packet_2026-12-16_03,cnbctv18-20045029,"Rupee at 8-month high, breaches 92 per dollar","R42.2 Short USDINR when FPI inflows strong, Brent falling, DXY falling",macro,"USD/INR",Weekly,"All three conditions",number not given,number not given,none,"FPI flows, Brent, DXY",partly,none,medium
Packet_2026-12-16_03,et-136288227,"Japan's Nikkei closes at 2-week high as AI, domestic-demand plays rally","R43.1 Buy AI/semis after 3 consecutive up days following US tech rally",swing,"Japan/US semis (India: IT/EMS)",Daily,"After 3rd up close","Previous swing low","Trailing stop (not quantified)",none,OHLC,yes,none,low
Packet_2026-12-16_03,livemint-11796099766534,"Up 172% in 1 yr, MTAR Technologies shares jump 20% today","R44.1 Triple-MA reclaim: one close above 20, 50, 200 DMA from below all three + volume>2x",swing,"NSE stocks",Daily,"Next open","Below 50-DMA","Not given; [test def] 2R or 20 days","Prior close below all three","OHLCV",yes,none,high
Packet_2026-12-16_03,livemint-11796099766534,"Up 172% in 1 yr, MTAR Technologies shares jump 20% today","R44.2 MTAR levels",swing,"NSE stock",Daily,"Above 200-DMA after base","6689.90 (50-DMA) or 5200 floor","7200-7300 then 7700-8100","Bloom 55-65% of revenue",OHLC,yes,none,medium
Packet_2026-12-16_03,livemint-11796099766534,"Up 172% in 1 yr, MTAR Technologies shares jump 20% today","R44.3 Invest in supply-chain partners of AI infra companies",investing,"Equities",Long-term,"On order book/partnership news","Loss of key client","Growth targets missed",none,News,no,"80% FY27 revenue growth target",low
Packet_2026-12-16_03,livemint-11796352735281,"Top stocks to watch today: Tata Steel, Dr Reddy's, TVS Motor, Paras Defence, IEX on 4 December","R45.1 Buy IEX when monthly volume YoY>=15-19%",positional,"IEX",Monthly,"Monthly update meets threshold",number not given,"[test def] YoY falls below threshold","Price condition dropped","IEX monthly updates",yes,none,medium
Packet_2026-12-16_03,livemint-11796352735281,"Top stocks to watch today: Tata Steel, Dr Reddy's, TVS Motor, Paras Defence, IEX on 4 December","R45.2 Test price drift toward QIP floor price within 30 days",swing,"NSE stocks",30 days,number not given,number not given,number not given,"QIP floor e.g. 871.98","QIP notices, OHLC",partly,none,low
Packet_2026-12-16_03,livemint-11796352735281,"Top stocks to watch today: Tata Steel, Dr Reddy's, TVS Motor, Paras Defence, IEX on 4 December","R45.3 Buy defence/industrial stocks on major partnership or state MoU",swing,"NSE stocks",number not given,"On announcement",number not given,number not given,none,Announcements,partly,none,low
Packet_2026-12-16_03,q-_ioAd8Qp8,"Nifty's Next BIG Move? This Liquidity Sweep Holds the Clue!","R46.1 Nifty range breakout 25551-26143",swing,"Nifty",Daily,"Long close>26143; short close<25551",number not given,number not given,none,OHLC,yes,none,medium
```

ALL VIDEOS DONE: 50
