# Bundle_2026-12-17_40 — ALL ANSWERS


<!-- ===== Packet_2026-12-16_03_answer.md ===== -->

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

---

<!-- ===== Packet_2026-12-16_04_answer.md ===== -->

# Packet_2026-12-16_04 — Answer

Notes on this packet:
- Most items are news articles (Nov–Dec 2026). V29 is an old article from 21 Aug 2023, so its prices are stale.
- The Gemini notes for V1, V2, V4 and V60 are empty, so those videos need to be summarised again.
- **[test def]** marks a proxy I added to make a rule testable; it is not the speaker's.
- "R:R" figures are my arithmetic from the stated entry, stop and first target.
- Rule IDs (R<video>.<n>) match the CSV.

---

### Video 1: You're Paying Twice for the Same Stocks: 2 Dividend ETFs Are ENOUGH | Harry's Financial Fitness | 6TmtLwlvpEM
Useful: NO. The Gemini notes are empty. Summarise again from the transcript.

### Video 2: How to Find Multibagger Stocks? || Momentum Investing Strategy || Naresh Donkena | SocialPost Stock Market | 8uerohHxqHc
Useful: NO. The Gemini notes are empty, and the momentum criteria were not captured. Summarise again; this one is likely useful.

---

### Video 3: I Sacrificed Total Return for Cash Flow | Covered Call ETF | Dividend | OldFish Investing | MY4FHCetRLo
Useful: PARTLY (Canadian ETFs; not directly usable in India)

A. Key points
1. HDIV total return with DRIP was 119.36% (Jul 2021–Apr 2026), vs VFV 88.17%, VSP 62.8%, XIU 88.01% and XEQT 73.78% (CLAIM).
2. HDIV sectors as of 31 Mar 2026: Financials 34.2%, Energy 16.3%, Gold 14.7%, Utilities 13%, Tech 12.7%.
3. HUTE returned 21.87% (Apr 2025–Apr 2026) with a forward yield of about 9.58%; UTES (top 10 Canadian utilities) returned 18.5%, with an 18.5% dividend yield (transcript may be wrong; an 18.5% yield equal to the total return looks like a duplicated number).
4. CDAY returned 20.54% and ECHI 34.76% (Aug 2025–Apr 2026).
5. HYLD should be 10–15% of the portfolio as part of an income suite.

B. Rules
- **R3.1** Hold HDIV as the core for total return plus yield. Type: investing · Market: TSX ETFs · TF: long-term · Entry: accumulate · Exit: trim when more cash flow is needed · Stop: number not given · Testable: yes (backtest vs XEQT) · Claim: 119.36% vs 73.78% · Clarity: medium
- **R3.2** Allocate 10–15% to HYLD; trim above 15%. Type: investing · Testable: yes (rebalancing band) · Clarity: high
- **R3.3** Prefer HUTE (30 global utilities) over UTES when total return matters more than yield. Type: investing · Testable: partly (1-year sample) · Clarity: medium
- **R3.4** Prefer ECHI over CDAY for growth. Type: investing · Testable: partly · Clarity: low. This picks on past returns over 8 months.

C. Forecasts: none.

D. Comment: The comparisons use different periods, and covered-call ETFs give up upside. For Indian readers the transferable idea is a fixed allocation band for a high-yield product (R3.2).

---

### Video 4: Tricks for Intraday Option Trading | Nitin Murarka Nifty ke Nishanebaaz | SawZ_4A1zL8
Useful: NO. The Gemini notes are empty. Summarise again; an intraday options video probably has testable numbers.

---

### Video 5: Gold extends losses as hot US inflation cements Fed hike bets | ET Markets | et-136176262
Useful: PARTLY

A. Key points
1. Spot gold fell below $3,500 after hot US inflation and strong Q3 US growth.
2. CME FedWatch fully prices a December hike and a 60% chance of a 50 bp hike in January.
3. Proposed US tariffs on 14 trading partners hit risk assets.

B. Rules
- **R5.1** Short or reduce gold when Fed-hike odds are near certain and spot is below $3,500. Type: macro/positional · Market: XAUUSD / MCX gold · TF: days–weeks · Entry: spot below $3,500 and FedWatch next-meeting hike probability ≥ 90% **[test def for 90%]** · Exit: hike cycle peaks (not quantified) · Stop: number not given · Data: FedWatch history, gold · Testable: partly (FedWatch history is limited) · Claim: none · Clarity: medium

C. Forecast: markets price a 60% chance of a 50 bp Fed hike in January 2027. Check the January 2027 FOMC outcome.

D. Comment: Fully priced hikes may already be in the gold price. Test gold's returns after the probability crosses 90%, not just the level.

---

### Video 6: Sensex, Nifty surge nearly 2% to post best session since November 6 | Business Standard | bs-126112501149
Useful: PARTLY

A. Key points
1. Nifty +1.85% to 25,819.25; Sensex +1.82% to 83,938.28 (best day since 6 Nov), on falling oil and a stronger rupee.
2. Brent fell below $90 intraday, which helps oil-input sectors such as FMCG.
3. HUL +6.08% (biggest gain since June 2024), because detergents and soaps use crude-linked inputs.
4. FIIs net bought ₹4,479.08 crore and DIIs ₹4,018.72 crore.
5. PL Capital raised its Nifty target to 28,561 (earnings plus valuation comfort).
6. L&T won a ₹2,500 crore battery-storage project in Gujarat (stock +2%).

B. Rules
- **R6.1** Crude down leads to long HUL / FMCG. Type: positional · Market: HUL, Nifty FMCG · TF: monthly · Entry: Brent below $90 (Gemini) **[test def]** or Brent down ≥ 10% over 1 month · Exit/Stop: number not given · Data: Brent, HUL · Testable: yes (HUL relative return vs Brent change) · Claim: none · Clarity: medium
- **R6.2** Large order win leads to buying L&T. Type: swing/event · Entry: on announcement · Exit/Stop: number not given · Testable: partly · Clarity: low. A ₹2,500 crore order is around 1% of L&T's annual revenue, which is too small to matter. Use order value as a % of revenue (see R29.1).

C. Forecast: PL Capital Nifty target 28,561 (25 Nov 2026; time frame not given).

D. Comment: The HUL–crude link has a clear cost-of-input logic and long data history, which makes it the best test here. Gemini's "target 28,561" rule is a forecast, so I moved it to C.

---

### Video 7: HAL, Glenmark, Navin Fluorine: Top 3 stocks to buy on 30 Nov | LiveMint | livemint-11795923196432
Useful: YES

A. Key points
1. Chandan Taparia (Motilal Oswal) picks based on technical setups.
2. HAL: CMP ₹5,074, SL ₹4,920, target ₹5,350 (+5.4%); higher lows for 6 sessions; trigger above ₹5,150 on volume.
3. Glenmark: CMP ₹2,834, SL ₹2,750, target ₹3,000 (+6%); near all-time highs, strong volume on dips, pharma outperforming.
4. Navin Fluorine: CMP ₹10,457, SL ₹10,150, target ₹11,000 (+5.2%); pole-and-flag breakout at all-time highs with a close above ₹10,300 and an RSI bullish crossover.
5. Nifty pivot 25,650: above it, targets 25,800 and 25,900; below it, 25,500 and 25,400. Highest call OI at 26,000 and 25,800; highest put OI at 25,500 and 25,200.
6. Bank Nifty pivot 63,250: above it, 63,500 and 64,000; below it, 62,750 and 62,500.

B. Rules
- **R7.1** HAL: entry ₹5,074 or a breakout above ₹5,150 · stop ₹4,920 · exit ₹5,350 · conditions: 6 sessions of higher lows, volume · Type: swing · Testable: yes · R:R 1.8 · Clarity: high
- **R7.2** Glenmark: entry ₹2,834 on dips · stop ₹2,750 · exit ₹3,000 · conditions: near ATH · Type: swing · Testable: yes · R:R 2.0 · Clarity: high
- **R7.3** Navin Fluorine: entry ₹10,457 while holding above ₹10,300 · stop ₹10,150 · exit ₹11,000 · conditions: flag breakout, RSI crossover · Type: swing · Testable: yes · R:R 1.8 · Clarity: high
- **R7.4** Nifty pivot 25,650: long above, targets 25,800/25,900; short below, targets 25,500/25,400; flip if the pivot fails · Type: intraday/swing · Testable: yes · Clarity: high
- **R7.5** Bank Nifty pivot 63,250: long above, targets 63,500/64,000; short below, targets 62,750/62,500 · Type: intraday/swing · Testable: yes · Clarity: high
- **R7.6** Option-chain range (generalised). Type: options/intraday · Market: Nifty weekly · Use the strike with the highest put OI as support and the highest call OI as resistance until expiry; fade moves into these strikes · Stop: a close beyond the strike **[test def]** · Data: NSE option chain snapshots · Testable: yes · Claim: none · Clarity: medium

C. Forecasts: the three stock targets and the Nifty/Bank Nifty levels (for 30 Nov 2026 onward).

D. Comment: The three stock calls share one template: stop about 3%, target about 5–6%, R:R about 1.8–2. R7.6 is the reusable idea and can be tested on historical option-chain data.

---

### Video 8: Oil rises nearly 5% as demand rebounds, Middle East supply disrupted | Business Standard | bs-126120200045
Useful: NO. News only.

---

### Video 9: Python Developer Needed to Deploy Chartink Webhook to Zerodha Kite Connect Automation | TradingQnA | tradingqna-200063
Useful: PARTLY (architecture of an automated end-of-day system; the strategy itself is not disclosed)

A. Key points
1. Chartink sends a webhook at 3:15 PM to a FastAPI server on a static-IP VPS (AWS Mumbai / DigitalOcean, Nginx, SSL).
2. Entry at 3:15 PM: position size from 14-day ATR, a CNC limit order, and an initial GTT stop-loss.
3. Exit at 3:15 PM: cancel the active GTT, then place a CNC limit sell.
4. Live testing with 1 share for 3 trading days, then a 30-minute handover.

B. Rules
- **R9.1** End-of-day swing execution template. Type: swing/other · Market: NSE cash (CNC) · TF: daily · Entry: signal evaluated at 3:15 PM, limit order before the close · Stop: GTT stop placed at entry (distance not given). **[test def]** 2×ATR(14) · Exit: signal-based at 3:15 PM, after cancelling the GTT · Position size: ATR(14)-based (risk % and multiple not given). **[test def]** quantity = (capital × 1%) / (2 × ATR14) · Data: daily OHLC, broker API · Testable: partly (the signal is unknown) · Claim: none · Clarity: medium

C. Forecasts: none.

D. Comment: This is a practical blueprint: deciding at 3:15 PM avoids next-day gap risk on entry, and the GTT stop keeps working while the system is offline. Backtests should use the 3:15 PM price, not the close.

---

### Video 10: Top stocks to buy on Monday, 30 Nov: Choice Broking's Kkunal V | LiveMint | livemint-11795851548679
Useful: YES

A. Key points
1. Cummins India: buy on a sustained move above ₹4,330 (the 200-period hourly MA); targets ₹4,445–4,815; SL ₹3,900; hourly descending trendline breakout; hourly RSI above 60.
2. Hitachi Energy: falling-wedge breakout; "support near 25,745"; targets ₹32,410–34,600; SL ₹29,400; above the 50-DMA (30,226); daily RSI above 50.
3. BEL: descending-channel breakout from ₹355–360 support; targets ₹427–453; SL ₹390; above the 50-DMA (390.18); daily RSI about 65.

B. Rules
- **R10.1** Cummins: entry sustained above ₹4,330 · stop ₹3,900 · exit ₹4,445–4,815 · conditions: hourly trendline break, hourly RSI > 60 · Type: swing · Testable: yes · Clarity: high. R:R is about 0.27 to the first target and 1.1 to the second.
- **R10.2** Hitachi Energy: entry on a hold above the wedge breakout (price not given) · stop ₹29,400 · exit ₹32,410–34,600 · conditions: above the 50-DMA, RSI > 50 · Type: swing/positional · Testable: yes · Clarity: medium
- **R10.3** BEL: entry on a hold above the channel breakout (price not given) · stop ₹390 · exit ₹427–453 · conditions: above the 50-DMA (390.18), RSI about 65 · Type: swing · Testable: yes · Clarity: medium
- **R10.4** Generic: buy when price is above the 200-period hourly MA, an hourly descending trendline breaks, and hourly RSI > 60 · Type: swing · Stop/Exit: number not given · Data: hourly OHLC · Testable: partly (trendline detection) · Clarity: medium

C. Forecasts: the three targets (week of 30 Nov 2026).

D. Comment: Cummins' first target is much closer than its stop. Hitachi's "support 25,745" sits far below its own ₹29,400 stop and the ₹30,226 50-DMA (transcript may be wrong). BEL agrees with V44 (stop about 390, target about 456).

---

### Video 11: Asian markets rise as Wall Street rebound lifts investor sentiment | CNBC-TV18 | cnbctv18-20041609
Useful: PARTLY

A. Key points
1. On a GIFT Nifty gap-up, Monday's high of 25,992 is the key resistance to clear.
2. Catalysts: monthly Sensex expiry, block deals, new QIPs.
3. Nasdaq 100 closed 20% below its peak (bear market) on thin volume and AI-spending worries.
4. Core PCE +3.3% YoY in October (forecast 3.2%); headline 3.8%; FedWatch shows a 99% chance of a 9 Dec hike.
5. US Q3 GDP revised to 4.3%; jobless claims 189,000 (lowest since the 1960s).
6. US proposes up to 25% tariffs on Indian goods (17% with a reciprocal deal); public comments due 5 Jan.
7. US 10Y −8 bp to 4.85%; Brent +3% to just under $95.
8. Anjali LabTech IPO opens 18 Dec.
9. An India–US interim trade deal would help auto ancillaries.
10. UltraTech announced a ₹13,779 crore Phase V expansion.

B. Rules
- **R11.1** Gap-up vs prior-day high. Type: intraday · Market: Nifty · Entry: on a gap-up open, short if price fails to clear the prior day's high in the first 30–60 min **[test def]**, long on a clear break · Stop: beyond the prior-day high **[test def]** · Exit: number not given · Data: intraday OHLC · Testable: yes · Claim: none · Clarity: medium
- **R11.2** Nasdaq 100 bear-market threshold leads to reducing equities. Type: macro · Entry: first close ≥ 20% below peak · Exit: recovery (not quantified) · Testable: yes · Clarity: medium. Historically, forward returns after crossing 20% down are mixed, so this rule needs a test before use.
- **R11.3** Fed hike odds 99% and core PCE above forecast lead to reducing equities. Type: macro · Testable: partly · Clarity: low (largely priced in)
- **R11.4** Cement capacity-expansion announcement (UltraTech ₹13,779 crore) leads to buying. Type: investing/event · Testable: partly · Clarity: low
- **R11.5** India–US trade deal progress leads to buying auto ancillaries. Type: macro/theme · Testable: no (no event dates) · Clarity: low
- Gemini's "go long Brent after a >3% day near $95" is not a recommendation in the article; it was dropped as unsupported.

C. Forecasts/events to track: FOMC 9 Dec 2026 (99% hike odds); US tariff decision on India, 25% or 17% (comments due 5 Jan 2027); Anjali LabTech IPO opens 18 Dec 2026.

D. Comment: R11.1 (fading a gap-up that fails at the prior-day high) is the reusable intraday idea, with plenty of data to test it.

---

### Video 12: BSE shares gain 3%, hit 4-month high on HDFC Securities' upgrade to 'Buy' | Business Standard | bs-126112600196
Useful: YES

A. Key points
1. HDFC Securities upgraded BSE to Buy with a ₹4,450 target, citing volume recovery, CAS 2.0, options share gains and lower SGF requirements.
2. A golden cross (50-DMA above 200-DMA) after about a 30% correction from the ATH of ₹4,446; targets ₹4,000 and ₹4,200; dips toward ₹3,850 are buying chances.
3. F&O volumes are the key medium/long-term driver for exchange stocks (BSE, NSE, MCX).
4. MCX benefits when gold and silver reverse moderately.

B. Rules
- **R12.1** BSE upgrade target ₹4,450 · Type: positional · Entry: CMP on upgrade · Stop: number not given · Testable: yes (track) · Clarity: medium
- **R12.2** BSE technical: buy dips toward ₹3,850 or after the golden cross · Stop: number not given · Exit: ₹4,000 / ₹4,200 · Type: swing · Testable: yes · Clarity: medium
- **R12.3** Golden cross after a ≥ 30% drawdown (generalised). Type: positional · Market: NSE stocks · Entry: 50-DMA crosses above 200-DMA within N days of a ≥ 30% drawdown from ATH · Stop/Exit: number not given. **[test def]** exit on a death cross · Testable: yes · Clarity: medium
- **R12.4** Exchange stocks vs F&O turnover. Type: positional · Entry: buy BSE/MCX when monthly F&O turnover rises MoM **[test def]** · Testable: yes · Data: NSE/BSE/MCX monthly turnover · Clarity: medium

C. Forecasts: BSE ₹4,450 (HDFC Securities); technical ₹4,000/₹4,200 (26 Nov 2026).

D. Comment: The broker's target is about equal to the old ATH, and the technical targets sit below the ATH. The monthly-turnover link (R12.4) is a fundamental driver with public data.

---

### Video 13: Gold's global sell-off meets China's 174% buying surge | LiveMint | livemint-11795956414632
Useful: YES

A. Key points
1. China's gold imports rose 174% YoY in October to 155.9 t, despite falling prices.
2. Shanghai Gold Exchange withdrawals rose 2% MoM to 94 t.
3. CLAIM: in H1 2026, gold gained 12.9% during Asian hours, lost 15% during North American hours and lost 1.3% during European hours.
4. Western investors sell gold to meet margin calls in stress.
5. Indian gold price = international price × USD/INR + duties, taxes and premiums.

B. Rules
- **R13.1** China demand surge leads to long gold. Type: macro/positional · Entry: monthly China imports > 150 t (Gemini threshold) and rising SGE withdrawals during a price correction · Exit: Asian demand weakens · Stop: number not given · Data: China/HK customs data (about a 1-month lag), SGE withdrawals · Testable: partly · Clarity: medium
- **R13.2** Gold session effect. Type: intraday/swing · Market: XAUUSD / gold futures · TF: hourly · Entry: long at the Asian open, flat or short at the New York open **[test def]** (session times as per the data source) · Stop: number not given · Exit: at the session change · Data: hourly gold prices · Testable: yes · Claim: Asian hours +12.9% vs North American hours −15% in H1 2026 · Clarity: medium

C. Forecasts: none.

D. Comment: R13.2 is one of the most testable ideas in this packet; it is similar to the known overnight-vs-intraday split. Check that it survives spreads and more than one year. China's import data comes with a lag, which slows R13.1.

---

### Video 14: IndusInd Bank: Motilal Oswal's Buy call and 30% upside target | LiveMint | livemint-11797419905770
Useful: PARTLY

A. Key points
1. MOSL upgraded to Buy from Neutral, with a ₹1,250 target (about 30% above the report-date price of ₹964).
2. RoA target: about 1% by the end of FY27 and 1.5% by FY30.
3. Retail loan share from 58% to about 65% by FY30; retail deposits from 49% to above 55%.
4. Traditional retail lending from 21% to about 25% of advances; SME book to double to ₹1.15 lakh crore.
5. Watch: margin recovery, retail deposits, the rural book, and a possible capital raise in 6–12 months.

B. Rules
- **R14.1** IndusInd MOSL target. Type: investing · Entry: about ₹964–982 · Exit: ₹1,250 · Stop: number not given · Testable: yes (track) · Claim: 30% upside · Clarity: high
- **R14.2** Turnaround bank RoA path. Type: investing · Entry: buy when quarterly RoA rises toward guidance (about 1% by FY27) **[test def]**; exit if RoA misses guidance for 2 quarters · Data: quarterly RoA · Testable: partly · Clarity: medium

C. Forecasts: IndusInd ₹1,250 (MOSL, Dec 2026); RoA about 1% by end FY27 and 1.5% by FY30; a possible capital raise within 6–12 months (by about Dec 2027).

D. Comment: The RoA milestones give clear checkpoints. A capital raise could dilute shareholders and is the main risk to the target.

---

### Video 15: Brent rebounds above $91/barrel as West Asia tensions flare | LiveMint | livemint-11796126222181
Useful: NO. News only.

### Video 16: Wall Street's big money-makers: 11 S&P 500 stocks deliver up to 759% in 2026 | ET Markets | et-136476634
Useful: NO. A returns list with no rule.

---

### Video 17: Sensex, Nifty crash over 1%: PSU banks plunge 4%, IT slides 3% | CNBC-TV18 | cnbctv18-20055663
Useful: PARTLY

A. Key points
1. 16 Dec: Sensex −923 (−1.1%) to 83,537; Nifty −234 to 25,667; Nifty Bank −831 to 63,251; Midcap −490 to 61,863.
2. Advance/decline 1:2.
3. PSU Bank index about −4%, with all 12 constituents red (led by Bank of Maharashtra, Bank of India, SBI). Nifty IT about −3%, tracking US futures.
4. Data Patterns rose more than 8% in the weak market (defence buying).
5. Jai Balaji rose 20% on a ₹10,000 crore steel-plant MoU with Maharashtra.
6. InCred Holdings listed 7.4% below its IPO price.
7. India will allow private stock-lending deals to aid short selling.
8. HSBC and Nomura see up to 22% upside in IndusInd after its analyst day.
9. Tata Motors PV signed a ₹4,000 crore Sanand MoU with Gujarat.
10. Other moves: Max Financial and PB Fintech closed 2–3% higher after recovering from lows; Laurus and Divi's −3–6%; Motherson about −3% from its high.

B. Rules
- **R17.1** Relative strength on an index down day. Type: swing · Market: NSE stocks · TF: 1–20 days · Entry: next open after the stock closes up ≥ 8% while Nifty closes down ≥ 1% **[test def; 8% from Data Patterns]** · Stop: low of the signal day · Exit: momentum fade. **[test def]** 10-day hold · Data: OHLC · Testable: yes · Claim: none · Clarity: medium
- **R17.2** Sector breadth breakdown. Type: swing · Market: Nifty PSU Bank · Entry: short when the index falls about 4% with 100% of constituents red · Stop: recent swing high · Exit: key support. **[test def]** 5 days · Testable: yes (test continuation vs bounce) · Clarity: medium
- **R17.3** Avoid IPOs that list below their issue price. Type: swing/investing · Entry: avoid; **[test def]** measure 1/3/6-month returns of discount listings vs premium listings · Data: NSE IPO list, listing prices · Testable: yes · Claim: none · Clarity: high
- **R17.4** Large state MoU (≥ ₹4,000–10,000 crore) leads to buying (Jai Balaji, Tata Motors PV). Type: swing/event · Entry: on the announcement or breakout · Stop: the day's low · Exit: number not given · Testable: partly · Clarity: low. MoUs are non-binding.

C. Forecasts: IndusInd up to 22% upside (HSBC/Nomura, 16 Dec 2026). The stock-lending framework is pending; track the implementation date.

D. Comment: R17.1 and R17.3 are the clean, testable rules here. "Rose on an MoU" is a weak catalyst, since MoUs often don't turn into capex.

---

### Video 18: Zen Technologies: Elara sees 36% more upside after a 700% rally in 5 years | LiveMint | livemint-11797424039364
Useful: PARTLY

A. Key points
1. Elara: Buy, target ₹2,530 (32–36% upside vs a ₹1,859 close).
2. Growth from drones (interceptor, kamikaze, components), naval/underwater systems and battlefield management.
3. Management expects FY28 to beat FY27, and FY29 to be stronger still.
4. ARI subsidiary targets the Navy and Coast Guard; trials next year; a simulation deal with a major European firm is expected.
5. Vector Technics adds propulsion and drone parts. Interceptor drone market forecast at 28% CAGR, $315M (FY25) to $1.1B (FY30), which checks out arithmetically.
6. Cogknit adds battlefield management (addressable about ₹400 bn).
7. Valued at 40× Sept FY28E EPS.

B. Rules
- **R18.1** Zen Tech Elara target. Type: investing · Entry: about ₹1,859 · Exit: ₹2,530 · Stop: number not given · Testable: yes (track) · Claim: 36% upside · Clarity: medium

C. Forecasts: Zen ₹2,530 (Elara, Dec 2026); FY28 > FY27, FY29 stronger (management); ARI trials in 2027.

D. Comment: A 40× forward P/E needs those order wins to arrive on time, so the target depends on the timing of the order pipeline.

---

### Video 19: Rupee slips after RBI asks oil firms to partly tap market for dollars | ET Markets | et-136325731
Useful: NO. News only.

### Video 20: 91-Day, 182-Day and 364-Day T-Bill Auction Result: Cut-off | RBI | rbi-64204
Useful: NO. The Gemini notes give no cut-off numbers.

### Video 21: Asian stocks rally as Kospi jumps 3%; dollar, US yields climb on Fed bets | Business Standard | bs-126120200117
Useful: NO. News only.

---

### Video 22: Block deal: BAT unit to sell 6.28% stake in ITC Hotels in clean-out trade | CNBC-TV18 | cnbctv18-20043755
Useful: YES

A. Key points
1. Tobacco Manufacturers (BAT) is selling its entire 6.28% of ITC Hotels, worth about ₹2,288 crore.
2. Floor price ₹175, a 5.2% discount to the ₹184.6 close (arithmetic checks).
3. ITC Hotels Q2: PAT +52.3% to ₹201 crore; revenue +25.5% to ₹1,054 crore; EBITDA +37.2% to ₹338 crore; margin from 29.3% to 32%.
4. HSBC and Nomura see up to 22% upside in IndusInd.

B. Rules
- **R22.1** Clean-out block deal at a discount, with strong growth. Type: swing/positional · Market: NSE stocks · TF: 20–60 days · Entry: near or below the block floor price when a large holder sells its entire stake, quarterly revenue YoY > 25% and the EBITDA margin is expanding · Stop: number not given. **[test def]** close 5% below the floor · Exit: number not given. **[test def]** 60-day hold · Data: block-deal archive, results · Testable: yes · Claim: overhang removal is positive · Clarity: medium
- **R22.2** IndusInd: brokerages see up to 22% upside. Type: investing · Testable: yes (track) · Clarity: medium (same as V17)

C. Forecast: IndusInd up to 22% upside (HSBC/Nomura).

D. Comment: The overhang-removal idea is testable on Indian block-deal history. Separate full exits from partial sales, since partial sales leave the overhang in place.

---

### Video 23: Gold falls ₹1,356 per 10 grams, silver tumbles over ₹3,000 per kg on MCX | CNBC-TV18 | cnbctv18-20055491
Useful: NO. News only.

### Video 24: Negative breakout: 5 stocks close below their 200 DMA | ET Markets | et-136399491
Useful: NO. No stocks or levels are given in the notes. (The generic close-below-200-DMA rule appears in Packet 17_01, V37.)

### Video 25: Sensex crashes over 800 points, Nifty sheds 215 points as PSU banks, IT drag | BusinessLine | bl-71821459
Useful: NO. A market update.

---

### Video 26: RBI net buyer of dollars for fourth straight month in September | ET Markets | et-136163192
Useful: PARTLY

A. Key points
1. RBI net bought $6.94 bn in September (bought $82.18 bn, sold $75.25 bn), its fourth straight month of net buying.
2. Capital inflows about $143 bn, helped by zero-cost hedging for banks' overseas FX deposits (verify this figure; it is very large for a single month and may be cumulative).
3. Net forward dollar sales about $240 bn at end-September vs $200 bn in August.
4. In November, money leaving AI-driven markets flowed into Indian equities as oil fell, speeding up the rupee's reversal.

B. Rules
- **R26.1** RBI dollar buying plus inflows leads to long Indian equities. Type: macro · Entry: on the data release showing consecutive net RBI purchases plus inflows and falling oil · Exit: inflows reverse or RBI turns net seller · Stop: number not given · Data: RBI monthly bulletin (about a 2-month lag) · Testable: partly · Clarity: low

C. Forecasts: none.

D. Comment: The 2-month lag makes this a slow confirmation, not a trading signal. A rising forward-sales book ($240 bn) is a hidden future-dollar-demand risk.

---

### Video 27: Data Patterns, Godrej Prop: Top 2 stocks to buy in near term by Nagaraj Shetti | LiveMint | livemint-11797422405780
Useful: YES

A. Key points
1. Data Patterns: buy ₹5,049, target ₹5,450, SL ₹4,800 (2–3 weeks); sharp breakout, volume expansion, bullish daily RSI.
2. Godrej Properties: buy ₹1,911, target ₹2,065, SL ₹1,830 (2–3 weeks); bounce from a correction; near a breakout of a weekly down-sloping trendline at about ₹1,950; bullish volume and RSI.
3. Nifty: support about 25,500; resistance 26,050–26,100; higher lows in recent weeks.

B. Rules
- **R27.1** Data Patterns: entry ₹5,049 · stop ₹4,800 · exit ₹5,450 · TF: 2–3 weeks · Type: swing · R:R 1.6 · Testable: yes · Clarity: high
- **R27.2** Godrej Properties: entry ₹1,911 · stop ₹1,830 · exit ₹2,065 · TF: 2–3 weeks · conditions: weekly trendline about ₹1,950 · Type: swing · R:R 1.9 · Testable: yes · Clarity: high
- **R27.3** Nifty range: long on a close above 26,100; short on a close below 25,500 · Type: swing · Stop/Exit: number not given · Testable: yes · Clarity: medium

C. Forecasts: Data Patterns ₹5,450 and Godrej ₹2,065 within 2–3 weeks of about 16 Dec 2026 (check by about 6 Jan 2027).

D. Comment: The Godrej entry (₹1,911) comes before the ₹1,950 trendline breakout, so it buys in anticipation. Packet 17_01 V4 says to wait for Data Patterns dips to ₹4,300–4,400, so the analysts disagree.

---

### Video 28: Indian bonds fall, hit by higher oil prices, US yields | ET Markets | et-136791620
Useful: PARTLY

A. Key points
1. Puneet Pal (PGIM India MF): stay in the 1–2 month maturity segment and move into longer-duration funds in stages, as yields should top out in the next 3–4 months.
2. Bonds fall when Brent rises (to $84 here) and US Treasury yields climb.

B. Rules
- **R28.1** Staggered duration extension near a yield peak. Type: investing/macro · Market: Indian debt funds · TF: 3–4 months · Entry: park in 1–2 month instruments, then shift into longer duration in tranches (tranche count not given) **[test def: 4 monthly tranches]** · Exit: n/a · Stop: number not given · Data: debt fund NAVs, 10Y yield · Testable: partly · Claim: yields top out in 3–4 months · Clarity: medium
- **R28.2** Brent up and US 10Y up lead to cutting Indian bond duration. Type: macro · Entry: Brent rising (to about $84) and the US 10Y rebounding the same week · Exit/Stop: number not given · Testable: yes · Clarity: medium

C. Forecast: Indian bond yields to peak within 3–4 months (PGIM, Dec 2026, so by about Mar–Apr 2027).

D. Comment: The $84 Brent figure is well below the $90–95 seen in other December articles, so check the article date or the transcript.

---

### Video 29: Share Market Highlights 21 Aug 2023: Sensex gains 267 pts, Nifty ends at 19,393 | BusinessLine | bl-67217102
Useful: PARTLY (event templates only; the data is from 2023)

A. Key points
1. Sensex +267 (+0.41%) to 65,216; Nifty +83 (+0.43%) to 19,393.
2. The rupee hit a record low of 83.12 per $ (oil prices, FII selling).
3. Bharat Forge's subsidiary KSSL won an ₹850 crore defence export order; stock +1.18%.
4. Ramkrishna Forgings won a ₹145 crore European OEM order; stock +7.45%.
5. BHEL won a ₹4,000 crore 2×800 MW order from Mahan Energen.
6. PNB Housing fully recovered a ₹784 crore corporate NPA (1.3% of its loan book); stock +5.26%.
7. Tanla's 2-year Vodafone Idea A2P contract was not renewed; stock −5.3%.
8. 40% export duty on onions until 31 Dec (2023).
9. With the US 10Y about 4.25% and DXY > 103, FIIs sold EMs.

B. Rules
- **R29.1** Order size vs revenue (generalised). Type: swing/event · Market: EPC/industrial stocks · TF: 1–10 days · Entry: next open after an order worth ≥ X% of TTM revenue (X not given). **[test def]** 5% and 10% · Stop/Exit: Gemini's 2%/5–10% figures are not from the source; number not given · Data: order announcements, TTM revenue · Testable: yes · Claim: none · Clarity: medium. Ramkrishna's +7.45% on a small absolute order vs Bharat Forge's +1.18% on a large one shows that relative size matters.
- **R29.2** Major client contract not renewed leads to short/exit (Tanla). Type: swing/event · Entry: on the news · Stop: prior-day high (Gemini) · Exit: number not given (Gemini's 5–8% is unsupported) · Testable: partly · Clarity: medium
- **R29.3** Large NPA recovery (≥ 1% of loan book) leads to buying NBFCs/HFCs. Type: swing/event · Entry: on the news · Stop: announcement-day low · Exit: number not given (Gemini's 3–7% is unsupported) · Testable: partly · Clarity: medium
- **R29.4** US 10Y > 4.25% and DXY > 103 lead to expecting FII selling and a weak rupee. Type: macro · Exit: US 10Y < 4.0% (Gemini) · Testable: yes · Clarity: low. The thresholds come from a single 2023 day; in Dec 2026 the US 10Y is about 4.87% and DXY about 106.

C. Forecasts: none (2023).

D. Comment: The prices are stale and Gemini added profit/stop percentages that the article did not give. Only the event templates (R29.1, R29.2) are worth keeping.

---

### Video 30: Gold pares gains as Fed hike risks linger, eyes first weekly rise in three weeks | ET Markets | et-136237788
Useful: PARTLY

A. Key points
1. Spot gold +2.1% to $3,639.61 after a 15-month low of $3,426.35 on Wednesday; about +3% for the week.
2. US December futures +2.9% to $3,637.60.
3. Zain Vawda: rallies toward $3,750–3,800 may attract sellers while the Fed hikes and real yields and the dollar stay high; he sees short-covering, not a trend change.
4. Longer term: $4,500 is realistic by mid-2027 if the Fed stops hiking and the dollar rolls over; $5,000 is possible "in the second half of a future year" (year not given).
5. Physical demand improved in India and China.
6. Silver +4.7% to $43.44; platinum +2.3% to $1,319.96; palladium +1.8% to $889.01.

B. Rules
- **R30.1** Sell gold rallies into $3,750–3,800 while the Fed is hiking. Type: swing/macro · Market: XAUUSD · Entry: rally into $3,750–3,800 · Stop: number not given (Gemini's stop field was garbled) · Exit: lower support (not quantified) · Testable: partly · Clarity: medium

C. Forecasts: gold $4,500 by mid-2027 if the Fed stops and the dollar weakens (Vawda); $5,000 later (year not given).

D. Comment: The rule depends on a regime condition (the Fed hiking), so log the regime when testing.

---

### Video 31: OPEC+ set to keep oil production targets steady | ET Markets | et-136232084
Useful: PARTLY

A. Key points
1. OPEC+ is expected to keep Q1 2027 targets unchanged.
2. Rystad sees a 2027 surplus of about 5 mb/d (about 5% of demand).

B. Rules
- **R31.1** Steady OPEC+ output plus a forecast surplus leads to reducing crude exposure. Type: macro · Entry: on an unchanged-quota decision when the forecast surplus is ≥ 5 mb/d · Exit: OPEC+ cuts or inventories normalise · Stop: supply shock (not quantified) · Testable: partly · Clarity: low

C. Forecast: 2027 global oil surplus about 5 mb/d (Rystad). Check IEA/EIA balances through 2027.

D. Comment: This conflicts with the Hormuz-risk articles (Brent at $95, the V11 spike). Surplus forecasts are often overwhelmed by supply shocks.

---

### Video 32: Redington shares jump as Apple expands India retail network | LiveMint | livemint-11795689140478
Useful: PARTLY

A. Key points
1. Stock +2% to ₹329 on a new Apple store in Hyderabad (opening 10 Dec).
2. Apple is 30% of revenue (29% a year earlier); Lenovo 10%, HP 8%, Dell 6%, Google 5%.
3. Q2 FY27 revenue ₹43,002 crore (+48% YoY); PAT ex-exceptionals ₹581 crore (+50%), a 1.35% margin (checks).
4. India revenue +67%; Middle East and Africa +41%.

B. Rules
- **R32.1** Apple retail expansion leads to buying Redington. Type: swing/event · Entry: on the news · Stop/Exit: number not given · Testable: partly · Clarity: low. One store is immaterial for a distributor doing about ₹43,000 crore a quarter.
- **R32.2** Thin-margin distributor growth screen. Type: investing · Entry: revenue and PAT growth both > 40% YoY **[test def]** · Testable: partly · Clarity: low

C. Forecasts: none.

D. Comment: The fundamentals (+48% revenue) explain the move better than the store headline. A 1.35% net margin leaves little room for error.

---

### Video 33: US stock market today: S&P 500, Nasdaq rise as chip stocks rally; Dow falls 175 points | CNBC-TV18 | cnbctv18-20055899
Useful: PARTLY

A. Key points
1. Chip stocks (Micron, AMD, Broadcom) react to big supply deals (Apple–Micron $8.5B).
2. Semis are sensitive to US–China export policy.
3. A drop in US factory output can signal friction for the rally.
4. Rising 10Y (4.87%) and a stronger dollar weigh on the Dow.
5. Honasa Consumer block-deal floor ₹501 acts as a short-term anchor.

B. Rules
- **R33.1** Multi-billion supply deal leads to buying the semiconductor stock. Type: swing/event · Entry: on the announcement · Stop: pre-announcement support · Exit: post-rally exhaustion (not quantified) · Testable: partly · Clarity: low
- **R33.2** US industrial production below consensus leads to reducing industrials. Type: macro · Entry: on the release · Testable: yes · Data: Fed G.17 release, consensus · Clarity: medium
- **R33.3** Block-deal floor as support. Type: swing · Market: NSE stocks · TF: 20 days · Entry: buy near the floor price after the block · Stop: close below the floor · Exit: post-deal stabilisation. **[test def]** 20-day hold · Data: block-deal archive · Testable: yes · Claim: the floor acts as support · Clarity: medium

C. Forecasts: none.

D. Comment: R33.3 has a large Indian sample and a clear yes/no outcome; it pairs well with R22.1.

---

### Video 34: Happiest Minds share price jumps 7% on CCI nod for ITC Infotech deal | LiveMint | livemint-11796274768096
Useful: NO. News with no rule.

### Video 35: Rupee slips after RBI asks oil firms to partly tap market for dollars | BusinessLine | bl-71764797
Useful: NO. News only (a duplicate of V19).

---

### Video 36: PSU banks and IT lead the sell-off as Nifty slips below 25,700 | Zerodha Aftermarket Report | zerodha-psu-banks-and-it
Useful: PARTLY

A. Key points
1. Nifty −234 (−0.90%) to 25,666.70; PSU banks −3.75%; IT −2.71%.
2. Maharashtra's ₹57,557 crore drought relief package raised fears of agri-loan stress: Bank of Maharashtra −9.03%, Bank of India −6.36%, Union Bank −4.84%.
3. Motherson: buying about 52.7% of IMI (Philippines, $269–291M) and a tender offer for Akebono Brake (¥38.6B / $242M).
4. Automakers announced price hikes of up to 3.5–5% / ₹30,000 on metal, rubber and logistics costs.
5. US–China chip cooperation after a G20 dinner: AMD +6%, Broadcom +3%, Nvidia +1%, SK Hynix +5%.
6. India flash composite PMI 58.2 in December (services 57.6, manufacturing 56.5) vs a 56.5 consensus.
7. RBA sold 36 t of gold at an average $4,140/oz (reserves from 80 t to 44 t).
8. Eurozone flash composite 51.3; DXY 106.34; 81% odds of a January Fed hike.

B. Rules
- **R36.1** State farm relief or waiver leads to shorting PSU banks with regional exposure. Type: swing/event · Market: PSU banks (especially Bank of Maharashtra for Maharashtra) · Entry: on the official announcement · Stop: above the pre-announcement high · Exit: cover after 3–5 sessions (Gemini) · Testable: yes (past waiver announcements, 2017–2019) · Claim: none · Clarity: medium. Gemini's "> ₹50,000 crore" threshold is fitted to this one event.
- **R36.2** US–China chip cooperation agreement leads to buying global semis. Type: swing/event · Entry: next open · Stop: 1–2% below the pre-news close · Exit: after 3–5 sessions (Gemini's numbers, not the article's) · Testable: partly · Clarity: low
- **R36.3** PMI surprise leads to long Nifty. Type: macro · Entry: flash composite PMI beats consensus by ≥ 1.5 points **[test def; here +1.7]** · Exit: PMI < 54 (Gemini) · Data: HSBC flash PMI, consensus · Testable: yes · Clarity: medium. Gemini's "> 58.0" level rule is replaced by the surprise vs consensus.
- **R36.4** Motherson cross-border acquisitions (> 50% stakes) lead to buying. Type: investing · Testable: no · Clarity: low
- **R36.5** Large central-bank gold sales (> 30 t) lead to hedging gold. Type: macro · Testable: partly (rare events) · Clarity: low. In aggregate, central banks were net buyers (see V57).

C. Forecast: 81% odds of a January 2027 Fed hike.

D. Comment: This article is where Packet 03's stray "loan waiver" rule (R29.2 there) came from. R36.1 is testable using past state waiver announcements.

---

### Video 37: Bajaj Holdings among 6 stocks hitting 52-week highs | ET Markets | et-136296341
Useful: NO. Performance information only.

---

### Video 38: Nasdaq 100 plunges nearly 5%, briefly enters bear-market zone | LiveMint | livemint-11795626875336
Useful: PARTLY

A. Key points
1. Nasdaq 100 fell about 5% in the session, 20% below its record.
2. Causes: doubts over returns on debt-funded AI capex, a 20% additional tariff on China, and hot core PCE.
3. Anthropic closed below its $83 IPO price and fell another 2.1% the next day; a break of the issue price triggers fresh selling (CLAIM).
4. Core PCE +0.3% MoM, 3.3% YoY (estimate 3.2%), which raises hike fears for high-valuation tech.

B. Rules
- **R38.1** Exit or avoid an IPO after a daily close below the issue price. Type: swing · Market: recent IPOs (test on NSE IPOs) · Entry: avoid; re-enter only after a decisive reclaim of the issue price · Stop: n/a · Data: IPO prices, OHLC · Testable: yes · Claim: a break of the issue price triggers selling · Clarity: high
- **R38.2** Hot core PCE plus a new ≥ 20% tariff leads to hedging tech. Type: macro · Entry: core PCE above estimate and a tariff announcement · Stop: previous swing high · Exit: Fed easing signal · Testable: partly · Clarity: low. Gemini's exit "on a 20% drawdown" makes no sense, because the index was already there.

C. Forecasts: none.

D. Comment: R38.1 matches R17.3 (InCred), so test both together as an "issue-price line" rule on Indian IPOs.

---

### Video 39: MCX share price gains 3% as gold and silver prices rise after crash | LiveMint | livemint-11795665575282
Useful: YES

A. Key points
1. Mahesh M Ojha: long MCX with SL ₹3,560; targets ₹3,775, ₹3,850, ₹3,880+.
2. Commodity volatility drives MCX turnover and revenue.
3. Q2: PAT +130.2% to ₹454.57 crore; income +113.7% to ₹799.66 crore.
4. Gaurav Garg: don't chase breakouts at premium valuations; wait for pullbacks and check that volumes sustain.
5. Rising US rates hurt bullion prices, but bigger swings help exchange revenue.

B. Rules
- **R39.1** MCX swing. Type: swing · Entry: around CMP (Gemini's ₹3,600–3,650 is its own estimate, not stated) · Stop: ₹3,560 · Exit: ₹3,775 / ₹3,850 / ₹3,880+ · Testable: yes · Clarity: medium
- **R39.2** Don't chase stocks up > 60% YTD; buy pullbacks. Type: positional · Entry: on a pullback **[test def: 10% from high]** · Testable: yes (forward returns of > 60% YTD stocks: breakout vs pullback entry) · Clarity: medium
- **R39.3** Commodity volatility leads to long MCX. Type: positional · Entry: when gold/silver 20-day realised volatility rises above its 1-year median **[test def]** · Testable: yes · Data: MCX turnover, bullion volatility · Clarity: medium

C. Forecast: MCX ₹3,775–3,880 (late Nov 2026).

D. Comment: R39.3 states the business logic directly: volatility drives turnover. The two analysts contradict each other (buy now vs wait for a dip).

---

### Video 40: Gold or silver as the Gold-Silver ratio crosses 80? | LiveMint | livemint-11796005856035
Useful: PARTLY (upgraded from Gemini's NO; the ratio is testable)

A. Key points
1. The gold-silver ratio (GSR) crossed 80 during the crash and rebound.
2. The article says a high ratio does not automatically signal buying silver.

B. Rules
- **R40.1** GSR mean reversion. Type: positional · Market: MCX gold and silver / XAU, XAG · TF: weeks–months · Entry: long silver, short gold (or switch gold to silver) when GSR > 80 · Exit: GSR < 70 **[test def]** · Stop: GSR > 90 **[test def]** · Data: daily gold and silver prices · Testable: yes · Claim: the article says no automatic signal · Clarity: medium

C. Forecasts: none.

D. Comment: The ratio rose further to above 87 (V57), which shows why a stop matters. Silver behaves like a high-beta industrial metal in slowdowns.

---

### Video 41: Mphasis shares jump 4%; among top OI gainers | LiveMint | livemint-11797342771988
Useful: NO. No numbers in the notes. Price up with OI up is a "long build-up", but no thresholds are given.

---

### Video 42: Siemens Energy jumps 9% as Sept qtr PAT rises 81%; ₹12 dividend | Business Standard | bs-126112600125
Useful: YES

A. Key points
1. PAT +81.5% to ₹653 crore; revenue +30.4% to ₹3,453 crore.
2. Orders +92.1% to ₹4,514 crore; backlog +25.6% to ₹20,362 crore.
3. Dividend ₹12 per share (600% on ₹2 face value).
4. Opened at ₹3,231.60, high ₹3,241; selling near the 200-day EMA formed a bearish candle.
5. DI+ widening over DI− (ADX) and an RSI uptick.
6. Resistance ₹3,230–3,250; a breakout targets ₹3,400–3,420; support ₹3,090–3,070.

B. Rules
- **R42.1** Siemens Energy breakout. Type: swing · Entry: decisive close above ₹3,250 · Stop: ₹3,070 (bottom of the support zone) · Exit: ₹3,400–3,420 · Conditions: DI+ > DI− · Testable: yes · Clarity: high. R:R is about 0.9 (risk 180 vs reward 160).
- **R42.2** Results with order growth > 90% and backlog growth > 25% lead to buying. Type: investing/event · Testable: partly · Clarity: low

C. Forecast: ₹3,400–3,420 on a breakout (26 Nov 2026).

D. Comment: R:R is below 1 with the stated stop. The rejection at the 200-day EMA on a +9% results day is a warning sign.

---

### Video 43: Sensex, Nifty trade lower at midday; rupee at 8-month high | BusinessLine | bl-71764263
Useful: NO. News only.

---

### Video 44: Best 3 stocks to buy: Manappuram Finance, BEL, SBI Life by Sumeet Bagadia | LiveMint | livemint-11795833212780
Useful: YES

A. Key points
1. Nifty support 25,450–25,500, resistance 25,800–25,900; RSI 65.47; PCR 1.15; India VIX 16.54.
2. Bank Nifty support 62,500–62,800, resistance 63,300–63,700.
3. Manappuram: buy ₹278.4, target ₹315, SL ₹263; ₹255–265 demand shelf, rising trendline, 100-week EMA.
4. BEL: buy ₹411.45, target ₹456, SL ₹389; breakout from a multi-month descending channel (weekly).
5. SBI Life: buy ₹1,856, target ₹2,060, SL ₹1,755; V-shaped recovery from ₹1,607.70, reclaiming the 20/50/100/200 daily EMAs.

B. Rules
- **R44.1** Manappuram: entry ₹278.4 · stop ₹263 · exit ₹315 · Type: swing · R:R 2.4 · Testable: yes · Clarity: high
- **R44.2** BEL: entry ₹411.45 · stop ₹389 · exit ₹456 · Type: swing · R:R 2.0 · Testable: yes · Clarity: high
- **R44.3** SBI Life: entry ₹1,856 · stop ₹1,755 · exit ₹2,060 · Type: swing · R:R 2.0 · Testable: yes · Clarity: high
- **R44.4** Nifty range 25,450–25,900 with filters: long near support or short near resistance, given PCR 1.15 and VIX 16.54 · Stop/Exit: number not given · Type: swing · Testable: yes · Clarity: medium
- **R44.5** Bank Nifty range 62,500–63,700 · Type: swing · Testable: yes · Clarity: medium

C. Forecasts: the three stock targets (late Nov 2026).

D. Comment: Manappuram is a gold-loan NBFC; Packet 03 R41.1 flags these as risky after gold's 25% fall, so the two views conflict. All three trades are about 2:1.

---

### Video 45: Gold gains 2%, silver jumps 4% on MCX: Will the recovery sustain | CNBC-TV18 | cnbctv18-20041815
Useful: PARTLY

A. Key points
1. MCX gold formed a daily doji after slipping below $3,500 internationally (short-covering before Thanksgiving).
2. The trend is still bearish below key EMAs; ₹1,25,000 per 10 g is resistance, with a downside target of ₹1,15,000.
3. Silver gets extra selling in risk-off phases (industrial exposure, funds raising margin cash).
4. US headline CPI 3.8% and GDP 4.3% reinforce tightening. Other sources say 3.8% is headline PCE (V11), so "CPI" may be a mix-up.

B. Rules
- **R45.1** Short MCX gold on rejection below ₹1,25,000. Type: swing · Entry: rally that fails below ₹1,25,000 while below key EMAs · Stop: close above ₹1,25,000 · Exit: ₹1,15,000 · Testable: yes · Clarity: high
- **R45.2** No lump-sum dip buying in silver crashes; accumulate in stages after volume confirms. Type: investing · Testable: no (confirmation not defined) · Clarity: low

C. Forecast: MCX gold to ₹1,15,000 (late Nov 2026).

D. Comment: This is directly opposite to V46 (buy dips at ₹1.21 lakh, target ₹1.27–1.30 lakh) in the same week. Test both against what MCX gold actually did after 27 Nov.

---

### Video 46: Gold Silver Rate Today Live: Gold jumps 2%, silver surges 5% | ET Markets | et-136208041
Useful: YES

A. Key points
1. MCX gold support ₹1.21 lakh (a break means more downside); resistance ₹1.27 lakh, then ₹1.30 lakh.
2. MCX silver support ₹1.47 lakh (a break targets ₹1.42 lakh); resistance ₹1.58 lakh, with a breakout opening ₹1.66 lakh.
3. Buy dips; don't chase rallies.

B. Rules
- **R46.1** MCX gold dip buy: entry near ₹1.21 lakh · stop below ₹1.21 lakh · exit ₹1.27 / ₹1.30 lakh · Type: swing · Testable: yes · Clarity: high
- **R46.2** MCX silver dip buy: entry near ₹1.47 lakh · stop below ₹1.47 lakh (risk to ₹1.42 lakh) · exit ₹1.58 lakh · Type: swing · Testable: yes · Clarity: high
- **R46.3** MCX silver breakout: entry above ₹1.58 lakh · stop below ₹1.58 lakh · exit ₹1.66 lakh · Type: swing · Testable: yes · Clarity: high

C. Forecasts: the levels above (27 Nov 2026).

D. Comment: The levels are specific. Contrast with V45's bearish view.

---

### Video 47: Sensex, Nifty open higher on global rebound | BusinessLine | bl-71759683
Useful: NO. News only.

---

### Video 48: Angel One surges 7% on huge volume; stock nears record high in weak market | Business Standard | bs-126112700640
Useful: YES

A. Key points
1. 52-week high ₹382.85 (+7%); volume more than 2× average (31.03 mn shares on NSE+BSE) in a weak market.
2. Drivers: expected order recovery and MTF book growth.
3. Average MTF book +21.4% to ₹7,450 crore (Sep 2026) from ₹6,140 crore (Jun); record period-end ₹8,200 crore in Q2 FY27.
4. India's MTF book grew more than 5×, from ₹28,200 crore (Apr 2022) to ₹1.5 trn (Nov 2026), as F&O tightening pushed retail into leveraged cash products.

B. Rules
- **R48.1** 52-week high on ≥ 2× volume in a weak market. Type: swing · Market: NSE stocks · TF: 10–60 days · Entry: next open after a close at a 52-week high with volume ≥ 2× its 20-day average, on a day Nifty closes down · Stop: number not given. **[test def]** signal-day low · Exit: number not given. **[test def]** 20/60-day hold · Testable: yes · Claim: none · Clarity: medium
- **R48.2** F&O tightening leads to MTF growth, which helps brokers. Type: investing · Entry: quarterly MTF book growth > 20% (Gemini) · Data: broker disclosures, NSE MTF data · Testable: partly · Clarity: medium

C. Forecasts: none.

D. Comment: R48.1 combines three known signals (52-week high, volume, relative strength) and is easy to scan for. The MTF data point is a real structural trend.

---

### Video 49: Auction of Government of India Dated Securities | RBI | rbi-64194
Useful: PARTLY (instrument and calendar information)

A. Key points
1. Bids on RBI e-Kuber on 18 Dec 2026 (Friday); result the same day; payment 21 Dec 2026 (Monday).
2. A greenshoe option of up to ₹2,000 crore per security.
3. Up to 5% of the notified amount goes to individuals and institutions under the non-competitive bidding scheme.
4. The securities are repo-eligible.

B. Rules
- **R49.1** Retail access to G-sec primary auctions. Type: other/investing · Market: G-secs (RBI Retail Direct) · Entry: non-competitive bid on auction day at the weighted-average cut-off · Testable: no · Clarity: high (procedure)

C. Event: G-sec auction 18 Dec 2026; settlement 21 Dec 2026.

D. Comment: Not a trading rule. Useful only if the trader wants direct G-sec exposure without bid-ask costs.

---

### Video 50: Hong Kong follows US Federal Reserve with second base rate increase this year | SCMP | scmp-3377497
Useful: NO. Banking news.

---

### Video 51: From refiners to hotels: 7 offbeat stocks Jefferies says buy for up to 28% returns | ET Markets | et-136261869
Useful: PARTLY

A. Key points (all upside figures check out)
1. Chalet Hotels: target ₹1,100 (+28% from ₹859.55); MMR room shortage; 12% RevPAR and 20% EBITDA growth through FY29.
2. BPCL: target ₹380 (+23% from ₹308.55); 1 SD below its long-term average forward P/B.
3. IOC: target ₹175 (+21% from ₹144.21); below its historical forward P/B.
4. IDFC First: target ₹100 (+15% from ₹86.80); 20% annual loan growth FY27–29; RoA 1.2% by FY29.
5. Global Health (Medanta): ₹1,700 (+15% from ₹1,473.70); new beds; Noida profitability.
6. Welspun Living: ₹320 (+12% from ₹285.52); revenue/EBITDA/profit CAGR of 15%/39%/74% over FY26–29.
7. Realty: sector P/B 3.1× vs a 5-year average of 3.3×; favours Godrej Properties, Lodha and DLF.

B. Rules
- **R51.1** Chalet → ₹1,100 · **R51.2** BPCL → ₹380 · **R51.3** IOC → ₹175 · **R51.4** IDFC First → ₹100 · **R51.5** Global Health → ₹1,700 · **R51.6** Welspun Living → ₹320. Type: investing · Entry: the stated CMP · Stop: number not given · Testable: yes (track) · Clarity: medium
- **R51.7** Valuation mean reversion (generalised). Type: investing · Market: OMCs and other cyclicals · Entry: forward P/B ≥ 1 SD below its long-term average · Exit: P/B back to the average **[test def]** · Data: forward P/B history · Testable: yes · Clarity: medium
- **R51.8** Sector P/B below its 5-year average leads to buying realty leaders. Type: investing · Entry: sector P/B < 5-year average (3.1× vs 3.3× here) · Testable: yes · Clarity: medium

C. Forecasts: the six targets above (Jefferies, around Nov 2026, horizon usually 12 months); IDFC First RoA 1.2% by FY29.

D. Comment: R51.7 is the reusable rule. A 3.1× vs 3.3× gap (about 6%) is too thin to call a sector cheap.

---

### Video 52: Trade at 3:25 PM Daily: Heikin Ashi Options Selling Strategy for Nifty & Sensex | Lemonn | b1ZN0POfIAU
Useful: PARTLY

A. Key points
1. Uses Heikin Ashi (HA) candles on the daily chart.
2. Trades at 3:25 PM, selling calls or puts on Nifty/Sensex; "strikes around 100" is ambiguous (100 points OTM, or a ₹100 premium?).
3. CLAIM (backtest): about ₹2.5 lakh in 2019, then ₹4.65 lakh, ₹3 lakh, ₹3 lakh, ₹4 lakh, and ₹3.82 lakh last year. Capital and lot size are not given.

B. Rules
- **R52.1** HA reversal options selling (rewritten). Type: options · Market: Nifty / Sensex weekly options · TF: daily HA, entry at 3:25 PM · Entry: if today's HA candle is green and breaks the high of the previous red HA candle, sell a put (bullish); if today's HA candle is red and breaks the low of the previous green candle, sell a call (bearish) **[test def; my reading]** · Strike: "around 100" (unit unclear). **[test def]** about 100 points OTM · Stop: number not given · Exit: number not given. **[test def]** opposite signal or expiry · Data: daily OHLC → HA, option prices at 3:25 PM · Testable: partly · Claim: ₹2.5–4.65 lakh per year since 2019 · Clarity: low

C. Forecasts: none.

D. Comment: Gemini's version doesn't make sense: a red candle breaking a green high being bullish is likely a garbled version of the rule above, so re-check the video. The returns have no capital base, so the edge can't be judged until the margin used is known.

---

### Video 53: Why Most People Will Miss India's Biggest Bull Run in History | ft. Ramesh Damani | Wealth By Motilal Oswal | ccBpG9mAyWE
Useful: NO. Long-term themes and generic advice (compounding, patience).

### Video 54: Stock Market Next Week: Nifty 50, FII DII & 5 Big Triggers | Stock Game | jedkQ-vN4pw
Useful: NO. No numbers or rules.

### Video 55: 2027 Commodity Outlook: Can Silver Hit ₹3 Lakh & Dhaniya ₹20,000? | KEDIA ADVISORY | mv73VeFiNJA
Useful: NO. Outlook only. The title asks whether silver reaches ₹3 lakh and dhaniya ₹20,000 in 2027; the notes don't confirm that the speaker forecasts these.

### Video 56: FII + DII Bought ₹8,930 Cr, Still Market Fell! WHO IS SELLING? | Ziddi Investor | sCFTKdOAMZA
Useful: NO. Commentary with no rules.

---

### Video 57: 10-Year Yields Hit 4.87% After 5.7% PPI: Why Gold & Silver Are Moving | Yield Daily | sHkPYQIriiY
Useful: YES

A. Key points
1. US PPI for Nov 2026 slowed to 5.7% YoY (from 6.5%), −0.1% MoM (energy).
2. The US 10Y still rose from 4.86% to 4.875% (positioning, supply, sticky services).
3. Higher nominal yields with falling inflation expectations mean higher real yields, which pressures gold and silver.
4. DXY 105.90–106.00 (near a 21-month high); Fed floor 4.00–4.25% under Chair Kevin Warsh; possible tightening into 2027.
5. Gold $3,700–3,770: support $3,700, resistance $3,770, ceiling $3,815–3,820.
6. ETFs trimming because the 10Y at 4.87–5.00% gives about 5% risk-free carry; central banks buy dips toward $3,700.
7. Silver $42.50–43.50 (futures band $39.50–45.50); GSR above 87 (3,700/42.5 ≈ 87, checks).
8. GSR > 87 points to dollar strength and slowdown fears hitting silver's industrial side.
9. Catalysts: US retail sales, industrial production, capacity utilisation and inventories (16 Dec); jobless claims (17 Dec).

B. Rules
- **R57.1** Gold breakdown short: entry on a break below $3,700 on high volume, with US 10Y > 4.875% and DXY > 106.00 · stop above $3,770 · exit $3,650, then $3,570 · Type: swing · Testable: yes · Clarity: high
- **R57.2** Gold breakout long: entry on a daily close above $3,770 · stop $3,700 · exit $3,815–3,820 · Type: swing · Testable: yes · Clarity: high
- **R57.3** Silver breakdown short: entry below $42.50 with DXY > 106 and GSR > 87 · stop above $44.00 · exit $42.00, then $39.50 · Type: swing · Testable: yes · Clarity: high
- **R57.4** Silver breakout long: entry on a close above $44.00 · stop below $42.50 · exit $45.20–45.80 · Type: swing · Testable: yes · Clarity: high
- **R57.5** Cool US data: retail sales and IP miss → buy gold (target $3,770) and silver (target **$44.00**; Gemini wrote "$4,400", a typo) · stops: gold < $3,700, silver < $42.50 · entry after the 8:30 AM ET release · Type: intraday/swing · Testable: partly · Clarity: medium
- **R57.6** Hot US data: retail sales and IP beat → short gold (target $3,650) and silver (target $42.00) · stops: gold > $3,770, silver > $44.00 · Type: intraday/swing · Testable: partly · Clarity: medium
- **R57.7** US 10Y ≥ 4.87% leads to gold ETF outflows (most around London/NY overlap hours); re-accumulate when the 10Y < 4.80% · Type: macro · Data: ETF tonnage · Testable: partly · Clarity: low
- **R57.8** Bond yields bounce after a cooler PPI if they fell heavily into the release: expect a 2–5 bp yield rebound · stop: yield breaks its multi-session low · Type: macro/intraday · Testable: partly · Clarity: medium

C. Forecasts/events: US retail sales, IP, capacity utilisation, inventories on 16 Dec 2026; jobless claims on 17 Dec 2026. Fed floor 4.00–4.25% with possible tightening into 2027.

D. Comment: The ceiling at $3,815–3,820 is called an "all-time peak zone", which is wrong: gold is about 31% below its January 2026 peak (Packet 03, V37). It is a local ceiling. The rules are well specified, with numbers and macro conditions.

---

### Video 58: India-US Trade Deal: Industry Experts Explain How Indian Businesses Stand To Gain | NDTV | t6lAqFLY5No
Useful: NO. A panel discussion with no rules.

### Video 59: Factor Investing - Which Factor Outperforms The Market Best? | PensionCraft | wA3EznEzDD8
Useful: NO. The notes contain no rules or numbers (the factor performance data was not captured).

### Video 60: Ex-Market Maker Shows the Exact VWAP Setup That Gets Traders Funded - Matteo Conti | IQCapital | wm4A6qo0g3I
Useful: NO. The Gemini notes are empty. Summarise again; a VWAP setup video likely has testable rules.

---

## 1. Top 10 most promising rules

1. **R13.2 Gold session effect (long in Asian hours, flat in US hours).** Large claimed spread (+12.9% vs −15% in H1 2026), and easy to test with hourly data.
2. **R48.1 52-week high on ≥ 2× volume on a down-market day.** Combines three robust signals and is easy to scan for.
3. **R17.1 Stock up ≥ 8% on a day Nifty falls ≥ 1%.** A clean relative-strength event with a large sample.
4. **R22.1 Clean-out block deal at a discount with strong growth.** A clear overhang-removal logic with an Indian block-deal history to test.
5. **R33.3 Block-deal floor price as support.** A binary outcome with a large sample.
6. **R38.1 / R17.3 IPO closing below its issue price.** Simple and testable on all NSE IPOs.
7. **R52.1 Heikin Ashi 3:25 PM option selling.** Fully mechanical with multi-year claimed results (needs the rule re-checked and a capital base).
8. **R9.1 3:15 PM end-of-day ATR-sized execution template.** A practical framework for automating any daily swing rule.
9. **R40.1 Gold-silver ratio > 80 mean reversion.** Long data history; needs a stop (the ratio reached 87).
10. **R7.6 Option-chain max-OI range.** Uses free NSE data and gives daily-testable support and resistance.

## 2. CSV

```csv
packet,video_id,title,rule,type,market,timeframe,entry,stop,exit,conditions,data_needed,testable,claim,clarity
Packet_2026-12-16_04,MY4FHCetRLo,"I Sacrificed Total Return for Cash Flow | Covered Call ETF","R3.1 Hold HDIV as core for total return plus yield",investing,"TSX ETFs",Long-term,"Accumulate",number not given,"Trim when more cash flow needed","Fin 34.2%, Energy 16.3%, Gold 14.7%","ETF total returns",yes,"119.36% vs XEQT 73.78% (Jul21-Apr26)",medium
Packet_2026-12-16_04,MY4FHCetRLo,"I Sacrificed Total Return for Cash Flow | Covered Call ETF","R3.2 Allocate 10-15% to HYLD; trim above 15%",investing,"TSX ETFs",Rebalance,"Buy to 10-15%",number not given,"Trim >15%",Band,"Portfolio weights",yes,none,high
Packet_2026-12-16_04,MY4FHCetRLo,"I Sacrificed Total Return for Cash Flow | Covered Call ETF","R3.3 Prefer HUTE over UTES for total return",investing,"TSX ETFs",Long-term,"Buy HUTE",number not given,number not given,"Total return priority","ETF returns",partly,"21.87% vs 18.5% (1 yr)",medium
Packet_2026-12-16_04,MY4FHCetRLo,"I Sacrificed Total Return for Cash Flow | Covered Call ETF","R3.4 Prefer ECHI over CDAY for growth",investing,"TSX ETFs",number not given,"Buy ECHI",number not given,number not given,"Past-return chasing","ETF returns",partly,"34.76% vs 20.54% (Aug25-Apr26)",low
Packet_2026-12-16_04,et-136176262,"Gold extends losses as hot US inflation cements Fed hike bets","R5.1 Short/reduce gold when spot<$3500 and FedWatch hike prob>=90%",macro,"XAUUSD/MCX gold",Days-weeks,"Both conditions",number not given,"Hike cycle peaks","[test def] 90% threshold","FedWatch history, gold",partly,none,medium
Packet_2026-12-16_04,bs-126112501149,"Sensex, Nifty surge nearly 2% to post best session since November 6","R6.1 Long HUL/FMCG when Brent<$90 or down>=10% in a month",positional,"HUL, Nifty FMCG",Monthly,"Brent condition",number not given,number not given,"Crude-linked inputs","Brent, HUL prices",yes,none,medium
Packet_2026-12-16_04,bs-126112501149,"Sensex, Nifty surge nearly 2% to post best session since November 6","R6.2 Buy L&T on major order win",swing,"L&T",number not given,"On announcement",number not given,number not given,"Order ~1% of revenue - immaterial",Announcements,partly,none,low
Packet_2026-12-16_04,livemint-11795923196432,"HAL, Glenmark, Navin Fluorine: Top 3 stocks to buy on 30 Nov","R7.1 HAL buy",swing,"NSE stock",Short-term,"5074 or breakout>5150",4920,5350,"6 sessions higher lows; volume",OHLC,yes,none,high
Packet_2026-12-16_04,livemint-11795923196432,"HAL, Glenmark, Navin Fluorine: Top 3 stocks to buy on 30 Nov","R7.2 Glenmark buy on dips",swing,"NSE stock",Short-term,2834,2750,3000,"Near ATH",OHLC,yes,none,high
Packet_2026-12-16_04,livemint-11795923196432,"HAL, Glenmark, Navin Fluorine: Top 3 stocks to buy on 30 Nov","R7.3 Navin Fluorine buy",swing,"NSE stock",Short-term,"10457 holding >10300",10150,11000,"Flag breakout; RSI crossover",OHLC,yes,none,high
Packet_2026-12-16_04,livemint-11795923196432,"HAL, Glenmark, Navin Fluorine: Top 3 stocks to buy on 30 Nov","R7.4 Nifty pivot 25650",intraday,"Nifty",Intraday/Swing,"Long>25650; short<25650","Flip if pivot fails","25800/25900 long; 25500/25400 short",none,OHLC,yes,none,high
Packet_2026-12-16_04,livemint-11795923196432,"HAL, Glenmark, Navin Fluorine: Top 3 stocks to buy on 30 Nov","R7.5 Bank Nifty pivot 63250",intraday,"Bank Nifty",Intraday/Swing,"Long>63250; short<63250","Flip if pivot fails","63500/64000 long; 62750/62500 short",none,OHLC,yes,none,high
Packet_2026-12-16_04,livemint-11795923196432,"HAL, Glenmark, Navin Fluorine: Top 3 stocks to buy on 30 Nov","R7.6 Max put OI strike = support; max call OI strike = resistance",options,"Nifty weekly",To expiry,"Fade moves into max-OI strikes","[test def] close beyond strike",Expiry,"Call OI 26000/25800; Put OI 25500/25200","NSE option chain history",yes,none,medium
Packet_2026-12-16_04,tradingqna-200063,"Python Developer Needed to Deploy Chartink Webhook to Zerodha Kite Connect","R9.1 EOD system: signal at 3:15 PM, ATR14 sizing, CNC limit, GTT stop",swing,"NSE cash",Daily,"3:15 PM limit order","GTT at entry (distance not given; [test def] 2*ATR14)","3:15 PM signal exit after cancelling GTT","[test def] qty=capital*1%/(2*ATR14)","OHLC, broker API",partly,none,medium
Packet_2026-12-16_04,livemint-11795851548679,"Top stocks to buy on Monday 30 Nov: Choice Broking's Kkunal V","R10.1 Cummins buy above 4330",swing,"NSE stock",Short-term,"Sustained >4330 (200-hr MA)",3900,"4445-4815","Hourly trendline break; hourly RSI>60",Hourly OHLC,yes,none,high
Packet_2026-12-16_04,livemint-11795851548679,"Top stocks to buy on Monday 30 Nov: Choice Broking's Kkunal V","R10.2 Hitachi Energy wedge breakout",swing,"NSE stock",Positional,"Hold above breakout (price not given)",29400,"32410-34600","Above 50-DMA 30226; RSI>50; support 25745 suspect",OHLC,yes,none,medium
Packet_2026-12-16_04,livemint-11795851548679,"Top stocks to buy on Monday 30 Nov: Choice Broking's Kkunal V","R10.3 BEL channel breakout",swing,"NSE stock",Short-term,"Hold above breakout (price not given)",390,"427-453","Above 50-DMA 390.18; RSI~65",OHLC,yes,none,medium
Packet_2026-12-16_04,livemint-11795851548679,"Top stocks to buy on Monday 30 Nov: Choice Broking's Kkunal V","R10.4 Price>200-hr MA + hourly trendline break + hourly RSI>60",swing,"NSE stocks",Hourly,"Signal",number not given,number not given,none,Hourly OHLC,partly,none,medium
Packet_2026-12-16_04,cnbctv18-20041609,"Asian markets rise as Wall Street rebound lifts investor sentiment","R11.1 Gap-up that fails to clear prior-day high = fade; clear break = long",intraday,"Nifty",Intraday,"[test def] first 30-60 min","[test def] beyond prior-day high",number not given,"Gap-up open",Intraday OHLC,yes,none,medium
Packet_2026-12-16_04,cnbctv18-20041609,"Asian markets rise as Wall Street rebound lifts investor sentiment","R11.2 Reduce equities when Nasdaq 100 closes 20% below peak",macro,"US/global equities",Weeks,"First close >=20% below peak",number not given,"Recovery",none,"Index history",yes,none,medium
Packet_2026-12-16_04,cnbctv18-20041609,"Asian markets rise as Wall Street rebound lifts investor sentiment","R11.3 Reduce equities when Fed hike prob 99% and core PCE>forecast",macro,"Equities",number not given,"Conditions",number not given,number not given,"Priced in","FedWatch, PCE",partly,none,low
Packet_2026-12-16_04,cnbctv18-20041609,"Asian markets rise as Wall Street rebound lifts investor sentiment","R11.4 Buy cement major on large capacity expansion (UltraTech Rs13779 cr)",investing,"Cement",number not given,"On announcement",number not given,number not given,none,Announcements,partly,none,low
Packet_2026-12-16_04,cnbctv18-20041609,"Asian markets rise as Wall Street rebound lifts investor sentiment","R11.5 Buy auto ancillaries on India-US trade deal progress",macro,"Auto ancillary stocks",number not given,"Deal progress",number not given,number not given,none,News,no,none,low
Packet_2026-12-16_04,bs-126112600196,"BSE shares gain 3%, hit 4-month high on HDFC Securities upgrade","R12.1 BSE upgrade target 4450",positional,"BSE",number not given,"CMP on upgrade",number not given,4450,none,Price,yes,none,medium
Packet_2026-12-16_04,bs-126112600196,"BSE shares gain 3%, hit 4-month high on HDFC Securities upgrade","R12.2 BSE buy dips to 3850 / after golden cross",swing,"BSE",Short-term,"~3850 dips",number not given,"4000/4200","Golden cross after ~30% fall",OHLC,yes,none,medium
Packet_2026-12-16_04,bs-126112600196,"BSE shares gain 3%, hit 4-month high on HDFC Securities upgrade","R12.3 Golden cross within N days of >=30% drawdown",positional,"NSE stocks",Daily,"50DMA crosses above 200DMA",number not given,"[test def] death cross",">=30% drawdown from ATH",OHLC,yes,none,medium
Packet_2026-12-16_04,bs-126112600196,"BSE shares gain 3%, hit 4-month high on HDFC Securities upgrade","R12.4 Buy exchange stocks when monthly F&O turnover rises MoM",positional,"BSE, MCX",Monthly,"[test def] turnover up MoM",number not given,number not given,none,"Monthly exchange turnover",yes,none,medium
Packet_2026-12-16_04,livemint-11795956414632,"Gold's global sell-off meets China's 174% buying surge","R13.1 Long gold when China imports>150t and SGE withdrawals rise in a correction",macro,"Gold",Monthly,"Conditions",number not given,"Asian demand weakens","Oct: 155.9t (+174% YoY), SGE 94t","China customs, SGE data",partly,none,medium
Packet_2026-12-16_04,livemint-11795956414632,"Gold's global sell-off meets China's 174% buying surge","R13.2 Long gold in Asian session, flat/short in US session",intraday,"XAUUSD/gold futures",Hourly,"[test def] Asian open",number not given,"Session change",none,"Hourly gold prices",yes,"H1 2026: Asia +12.9%, US -15%, Europe -1.3%",medium
Packet_2026-12-16_04,livemint-11797419905770,"IndusInd Bank: Motilal Oswal Buy call and 30% upside","R14.1 IndusInd target 1250",investing,"NSE stock",number not given,"~964-982",number not given,1250,none,Price,yes,"30% upside",high
Packet_2026-12-16_04,livemint-11797419905770,"IndusInd Bank: Motilal Oswal Buy call and 30% upside","R14.2 Hold turnaround bank while RoA tracks guidance; exit on 2 misses",investing,"Banks",Quarterly,"RoA rising toward ~1% FY27",number not given,"[test def] 2 quarters miss","RoA 1% FY27, 1.5% FY30","Quarterly RoA",partly,none,medium
Packet_2026-12-16_04,cnbctv18-20055663,"Sensex, Nifty crash over 1%: PSU banks plunge 4%, IT slides 3%","R17.1 Buy stock up>=8% on day Nifty down>=1%",swing,"NSE stocks","1-20 days","Next open","Signal-day low","[test def] 10-day hold",none,OHLC,yes,none,medium
Packet_2026-12-16_04,cnbctv18-20055663,"Sensex, Nifty crash over 1%: PSU banks plunge 4%, IT slides 3%","R17.2 Short sector index after ~4% fall with all constituents red",swing,"Nifty PSU Bank",Days,"After breakdown day","Recent swing high","[test def] 5 days","100% constituents red",OHLC,yes,none,medium
Packet_2026-12-16_04,cnbctv18-20055663,"Sensex, Nifty crash over 1%: PSU banks plunge 4%, IT slides 3%","R17.3 Avoid IPOs listing below issue price",investing,"NSE IPOs","1/3/6 months",Avoid,n/a,n/a,"Discount listing (e.g. InCred -7.4%)","IPO data",yes,none,high
Packet_2026-12-16_04,cnbctv18-20055663,"Sensex, Nifty crash over 1%: PSU banks plunge 4%, IT slides 3%","R17.4 Buy on large state MoU (Jai Balaji Rs10000 cr, Tata Motors PV Rs4000 cr)",swing,"NSE stocks",Days,"On announcement","Day low",number not given,"MoUs non-binding",Announcements,partly,none,low
Packet_2026-12-16_04,livemint-11797424039364,"Zen Technologies: Elara sees 36% more upside","R18.1 Zen Tech target 2530",investing,"NSE stock",number not given,"~1859",number not given,2530,"40x Sept FY28E EPS",Price,yes,"36% upside",medium
Packet_2026-12-16_04,cnbctv18-20043755,"Block deal: BAT unit to sell 6.28% in ITC Hotels in clean-out trade","R22.1 Buy near floor after full-stake clean-out block when rev YoY>25% and margin expanding",swing,"NSE stocks","20-60 days","Near/below floor (e.g. 175)","[test def] close 5% below floor","[test def] 60-day hold","Full exit only","Block deals, results",yes,"Overhang removal positive",medium
Packet_2026-12-16_04,cnbctv18-20043755,"Block deal: BAT unit to sell 6.28% in ITC Hotels in clean-out trade","R22.2 IndusInd up to 22% upside (HSBC/Nomura)",investing,"NSE stock",number not given,"Post analyst day",number not given,"+22%",none,Price,yes,"22% upside",medium
Packet_2026-12-16_04,et-136163192,"RBI net buyer of dollars for fourth straight month in September","R26.1 Long India equities on consecutive RBI net dollar buying plus inflows and falling oil",macro,"Nifty",Monthly,"On data release",number not given,"Inflows reverse / RBI net seller","~2-month data lag","RBI bulletin",partly,none,low
Packet_2026-12-16_04,livemint-11797422405780,"Data Patterns, Godrej Prop: Top 2 stocks to buy by Nagaraj Shetti","R27.1 Data Patterns buy",swing,"NSE stock","2-3 weeks",5049,4800,5450,"Breakout, volume, RSI",OHLC,yes,none,high
Packet_2026-12-16_04,livemint-11797422405780,"Data Patterns, Godrej Prop: Top 2 stocks to buy by Nagaraj Shetti","R27.2 Godrej Properties buy",swing,"NSE stock","2-3 weeks",1911,1830,2065,"Weekly trendline ~1950",OHLC,yes,none,high
Packet_2026-12-16_04,livemint-11797422405780,"Data Patterns, Godrej Prop: Top 2 stocks to buy by Nagaraj Shetti","R27.3 Nifty range 25500-26100 breakout",swing,"Nifty",Daily,"Long close>26100; short close<25500",number not given,number not given,none,OHLC,yes,none,medium
Packet_2026-12-16_04,et-136791620,"Indian bonds fall, hit by higher oil prices, US yields","R28.1 Park in 1-2 month paper; extend duration in tranches as yields top in 3-4 months",investing,"Indian debt funds","3-4 months","[test def] 4 monthly tranches",number not given,n/a,"Yield peak expected","Fund NAVs, 10Y yield",partly,"Yields top in 3-4 months",medium
Packet_2026-12-16_04,et-136791620,"Indian bonds fall, hit by higher oil prices, US yields","R28.2 Cut duration when Brent rises (to ~$84) and US 10Y rebounds",macro,"Indian G-secs",Weekly,"Both rising same week",number not given,number not given,none,"Brent, UST, G-sec",yes,none,medium
Packet_2026-12-16_04,bl-67217102,"Share Market Highlights 21 Aug 2023: Sensex gains 267 pts, Nifty 19393","R29.1 Buy after order worth >=X% of TTM revenue ([test def] 5%/10%)",swing,"EPC/industrial stocks","1-10 days","Next open",number not given,number not given,"Gemini % stops/targets unsupported","Orders, TTM revenue",yes,none,medium
Packet_2026-12-16_04,bl-67217102,"Share Market Highlights 21 Aug 2023: Sensex gains 267 pts, Nifty 19393","R29.2 Short/exit on major client contract non-renewal",swing,"IT/telecom vendors",Days,"On news","Prior-day high",number not given,none,News,partly,none,medium
Packet_2026-12-16_04,bl-67217102,"Share Market Highlights 21 Aug 2023: Sensex gains 267 pts, Nifty 19393","R29.3 Buy NBFC/HFC on full recovery of NPA >=1% of loan book",swing,"NBFC/HFC",Days,"On news","Announcement-day low",number not given,none,News,partly,none,medium
Packet_2026-12-16_04,bl-67217102,"Share Market Highlights 21 Aug 2023: Sensex gains 267 pts, Nifty 19393","R29.4 Expect FII selling when US10Y>4.25% and DXY>103",macro,"Nifty, INR",number not given,"Conditions",number not given,"US10Y<4.0%","Thresholds from one 2023 day","US10Y, DXY, FII flows",yes,none,low
Packet_2026-12-16_04,et-136237788,"Gold pares gains as Fed hike risks linger","R30.1 Sell gold rallies into $3750-3800 while Fed hiking",swing,"XAUUSD",Days,"Rally to 3750-3800",number not given,"Lower support","Fed hiking regime","Gold prices, Fed",partly,none,medium
Packet_2026-12-16_04,et-136232084,"OPEC+ set to keep oil production targets steady","R31.1 Reduce crude exposure on unchanged OPEC+ quotas with forecast surplus>=5 mb/d",macro,"Crude oil",Weeks,"On decision","Supply shock","OPEC+ cut / inventories normalise",none,"OPEC decisions, surplus forecasts",partly,"2027 surplus ~5 mb/d",low
Packet_2026-12-16_04,livemint-11795689140478,"Redington shares jump as Apple expands India retail network","R32.1 Buy Redington on Apple retail expansion",swing,"Redington",Days,"On news",number not given,number not given,"Immaterial catalyst",News,partly,none,low
Packet_2026-12-16_04,livemint-11795689140478,"Redington shares jump as Apple expands India retail network","R32.2 Distributor growth screen: revenue and PAT growth >40% YoY",investing,"Distributors",Quarterly,"[test def] both >40%",number not given,number not given,"Margin 1.35%",Results,partly,none,low
Packet_2026-12-16_04,cnbctv18-20055899,"US stock market today: S&P 500, Nasdaq rise as chip stocks rally","R33.1 Buy semis on multi-billion supply deal",swing,"US semis",Days,"On announcement","Pre-announcement support","Post-rally exhaustion",none,News,partly,none,low
Packet_2026-12-16_04,cnbctv18-20055899,"US stock market today: S&P 500, Nasdaq rise as chip stocks rally","R33.2 Reduce industrials when US IP below consensus",macro,"Industrial stocks",Monthly,"On release",N/A,"Reduce longs",none,"Fed G.17, consensus",yes,none,medium
Packet_2026-12-16_04,cnbctv18-20055899,"US stock market today: S&P 500, Nasdaq rise as chip stocks rally","R33.3 Block-deal floor acts as support",swing,"NSE stocks",20 days,"Near floor (e.g. Honasa 501)","Close below floor","[test def] 20-day hold",none,"Block deal archive",yes,"Floor acts as support",medium
Packet_2026-12-16_04,zerodha-psu-banks-and-it,"PSU banks and IT lead the sell-off as Nifty slips below 25700","R36.1 Short PSU banks with regional exposure on state farm relief/waiver",swing,"PSU banks","3-5 sessions","On announcement","Above pre-announcement high","Cover after 3-5 sessions","Gemini >Rs50000 cr fitted to one event","Past waiver dates, prices",yes,none,medium
Packet_2026-12-16_04,zerodha-psu-banks-and-it,"PSU banks and IT lead the sell-off as Nifty slips below 25700","R36.2 Buy global semis on US-China chip cooperation agreement",swing,"AMD, Broadcom, Nvidia, SK Hynix","3-5 sessions","Next open","1-2% below pre-news close (Gemini)","After 3-5 sessions",none,News,partly,none,low
Packet_2026-12-16_04,zerodha-psu-banks-and-it,"PSU banks and IT lead the sell-off as Nifty slips below 25700","R36.3 Long Nifty when flash composite PMI beats consensus by >=1.5",macro,"Nifty",Monthly,"[test def] surprise>=1.5","number not given","PMI<54 (Gemini)","Dec: 58.2 vs 56.5","Flash PMI, consensus",yes,none,medium
Packet_2026-12-16_04,zerodha-psu-banks-and-it,"PSU banks and IT lead the sell-off as Nifty slips below 25700","R36.4 Buy Motherson on cross-border majority acquisitions",investing,"Motherson",1-2 years,"On announcement",number not given,"Value realisation",none,Announcements,no,none,low
Packet_2026-12-16_04,zerodha-psu-banks-and-it,"PSU banks and IT lead the sell-off as Nifty slips below 25700","R36.5 Hedge gold on central bank sales >30t",macro,"Gold",number not given,"On announcement",number not given,"Selling stops","CBs net buyers overall","CB reserve data",partly,none,low
Packet_2026-12-16_04,livemint-11795626875336,"Nasdaq 100 plunges nearly 5%, briefly enters bear-market zone","R38.1 Exit/avoid IPO after daily close below issue price; re-enter on reclaim",swing,"Recent IPOs",Daily,"Avoid",n/a,"Re-enter on decisive reclaim",none,"IPO prices, OHLC",yes,"Issue-price break triggers selling",high
Packet_2026-12-16_04,livemint-11795626875336,"Nasdaq 100 plunges nearly 5%, briefly enters bear-market zone","R38.2 Hedge tech when core PCE beats and >=20% tariff announced",macro,"Nasdaq/SOX",Weeks,"Both conditions","Previous swing high","Fed easing signal",none,"PCE, tariff news",partly,none,low
Packet_2026-12-16_04,livemint-11795665575282,"MCX share price gains 3% as gold and silver rise after crash","R39.1 MCX swing long",swing,"MCX",Short-term,"Around CMP (price not stated)",3560,"3775/3850/3880+",none,OHLC,yes,none,medium
Packet_2026-12-16_04,livemint-11795665575282,"MCX share price gains 3% as gold and silver rise after crash","R39.2 Do not chase stocks >60% YTD; buy pullbacks",positional,"NSE stocks",Weeks,"[test def] 10% pullback",number not given,number not given,">60% YTD","OHLC",yes,none,medium
Packet_2026-12-16_04,livemint-11795665575282,"MCX share price gains 3% as gold and silver rise after crash","R39.3 Long MCX when bullion 20d realised vol above 1-yr median",positional,"MCX",Monthly,"[test def] vol condition",number not given,"Vol falls below median",none,"Bullion vol, MCX turnover",yes,none,medium
Packet_2026-12-16_04,livemint-11796005856035,"Time to buy gold or silver as Gold-Silver ratio crosses 80?","R40.1 Long silver/short gold when GSR>80",positional,"MCX/XAU-XAG",Weeks-months,"GSR>80","[test def] GSR>90","[test def] GSR<70",none,"Daily gold, silver",yes,"Article: no automatic signal",medium
Packet_2026-12-16_04,bs-126112600125,"Siemens Energy jumps 9% as Sept qtr PAT rises 81%","R42.1 Siemens Energy breakout above 3250",swing,"NSE stock",Short-term,"Close>3250",3070,"3400-3420","DI+>DI-; R:R~0.9",OHLC,yes,none,high
Packet_2026-12-16_04,bs-126112600125,"Siemens Energy jumps 9% as Sept qtr PAT rises 81%","R42.2 Buy on results with order growth>90% and backlog growth>25%",investing,"Capital goods",Quarterly,"After results",number not given,number not given,none,Results,partly,none,low
Packet_2026-12-16_04,livemint-11795833212780,"Best 3 stocks to buy: Manappuram, BEL, SBI Life by Sumeet Bagadia","R44.1 Manappuram buy",swing,"NSE stock",Short-term,278.4,263,315,"Demand shelf 255-265; 100W EMA; conflicts with gold-loan risk",OHLC,yes,none,high
Packet_2026-12-16_04,livemint-11795833212780,"Best 3 stocks to buy: Manappuram, BEL, SBI Life by Sumeet Bagadia","R44.2 BEL buy",swing,"NSE stock",Short-term,411.45,389,456,"Weekly channel breakout",OHLC,yes,none,high
Packet_2026-12-16_04,livemint-11795833212780,"Best 3 stocks to buy: Manappuram, BEL, SBI Life by Sumeet Bagadia","R44.3 SBI Life buy",swing,"NSE stock",Short-term,1856,1755,2060,"Reclaimed 20/50/100/200 EMA",OHLC,yes,none,high
Packet_2026-12-16_04,livemint-11795833212780,"Best 3 stocks to buy: Manappuram, BEL, SBI Life by Sumeet Bagadia","R44.4 Nifty range 25450-25900",swing,"Nifty",Daily,"Near support long / near resistance short",number not given,number not given,"RSI 65.47, PCR 1.15, VIX 16.54",OHLC,yes,none,medium
Packet_2026-12-16_04,livemint-11795833212780,"Best 3 stocks to buy: Manappuram, BEL, SBI Life by Sumeet Bagadia","R44.5 Bank Nifty range 62500-63700",swing,"Bank Nifty",Daily,"Range edges",number not given,number not given,none,OHLC,yes,none,medium
Packet_2026-12-16_04,cnbctv18-20041815,"Gold gains 2%, silver jumps 4% on MCX: Will the recovery sustain","R45.1 Short MCX gold on rejection below 125000",swing,"MCX gold",Short-term,"Failed rally <125000 below EMAs","Close>125000",115000,"Opposes V46",OHLC,yes,none,high
Packet_2026-12-16_04,cnbctv18-20041815,"Gold gains 2%, silver jumps 4% on MCX: Will the recovery sustain","R45.2 No lump-sum silver dip buying; stage in after volume confirmation",investing,"Silver",number not given,"Staggered after confirmation",number not given,number not given,"Confirmation undefined",Volume,no,none,low
Packet_2026-12-16_04,et-136208041,"Gold Silver Rate Today Live: Gold jumps 2%, silver surges 5%","R46.1 MCX gold dip buy at 1.21 lakh",swing,"MCX gold",Short-term,"~121000","Below 121000","127000/130000",none,OHLC,yes,none,high
Packet_2026-12-16_04,et-136208041,"Gold Silver Rate Today Live: Gold jumps 2%, silver surges 5%","R46.2 MCX silver dip buy at 1.47 lakh",swing,"MCX silver",Short-term,"~147000","Below 147000 (risk 142000)",158000,none,OHLC,yes,none,high
Packet_2026-12-16_04,et-136208041,"Gold Silver Rate Today Live: Gold jumps 2%, silver surges 5%","R46.3 MCX silver breakout above 1.58 lakh",swing,"MCX silver",Short-term,">158000","Below 158000",166000,none,OHLC,yes,none,high
Packet_2026-12-16_04,bs-126112700640,"Angel One surges 7% on huge volume; nears record high in weak market","R48.1 Buy 52-week high close with volume>=2x 20d avg on a Nifty down day",swing,"NSE stocks","10-60 days","Next open","[test def] signal-day low","[test def] 20/60-day hold",none,OHLCV,yes,none,medium
Packet_2026-12-16_04,bs-126112700640,"Angel One surges 7% on huge volume; nears record high in weak market","R48.2 Buy brokers when quarterly MTF book growth>20% amid F&O tightening",investing,"Brokers",Quarterly,"MTF growth>20%",number not given,number not given,"India MTF 28200 cr to 1.5 trn","Broker MTF data",partly,none,medium
Packet_2026-12-16_04,rbi-64194,"Auction of Government of India Dated Securities","R49.1 Retail non-competitive bid in G-sec auctions (up to 5% reserved)",other,"G-secs (RBI Retail Direct)",Auction day,"Non-competitive bid",n/a,Hold/sell,"Auction 18 Dec 2026; settle 21 Dec",RBI notices,no,none,high
Packet_2026-12-16_04,et-136261869,"From refiners to hotels: 7 offbeat stocks Jefferies says buy","R51.1 Chalet Hotels target 1100",investing,"NSE stock",number not given,"~859.55",number not given,1100,none,Price,yes,"28% upside",medium
Packet_2026-12-16_04,et-136261869,"From refiners to hotels: 7 offbeat stocks Jefferies says buy","R51.2 BPCL target 380",investing,"NSE stock",number not given,"~308.55",number not given,380,"1 SD below avg fwd P/B",Price,yes,"23% upside",medium
Packet_2026-12-16_04,et-136261869,"From refiners to hotels: 7 offbeat stocks Jefferies says buy","R51.3 IOC target 175",investing,"NSE stock",number not given,"~144.21",number not given,175,"Below historical fwd P/B",Price,yes,"21% upside",medium
Packet_2026-12-16_04,et-136261869,"From refiners to hotels: 7 offbeat stocks Jefferies says buy","R51.4 IDFC First target 100",investing,"NSE stock",number not given,"~86.80",number not given,100,"20% loan growth; RoA 1.2% FY29",Price,yes,"15% upside",medium
Packet_2026-12-16_04,et-136261869,"From refiners to hotels: 7 offbeat stocks Jefferies says buy","R51.5 Global Health target 1700",investing,"NSE stock",number not given,"~1473.70",number not given,1700,none,Price,yes,"15% upside",medium
Packet_2026-12-16_04,et-136261869,"From refiners to hotels: 7 offbeat stocks Jefferies says buy","R51.6 Welspun Living target 320",investing,"NSE stock",number not given,"~285.52",number not given,320,"Rev/EBITDA/PAT CAGR 15/39/74%",Price,yes,"12% upside",medium
Packet_2026-12-16_04,et-136261869,"From refiners to hotels: 7 offbeat stocks Jefferies says buy","R51.7 Buy when forward P/B >=1 SD below long-term average",investing,"OMCs/cyclicals",Quarterly,"P/B condition",number not given,"[test def] P/B back to average",none,"Forward P/B history",yes,none,medium
Packet_2026-12-16_04,et-136261869,"From refiners to hotels: 7 offbeat stocks Jefferies says buy","R51.8 Buy realty leaders when sector P/B < 5-yr average",investing,"Godrej Prop, Lodha, DLF",Quarterly,"3.1x vs 3.3x",number not given,number not given,"Thin gap",Sector P/B,yes,none,medium
Packet_2026-12-16_04,b1ZN0POfIAU,"Trade at 3:25 PM Daily: Heikin Ashi Options Selling Strategy","R52.1 Daily HA reversal at 3:25 PM: green breaks prior red high = sell put; red breaks prior green low = sell call",options,"Nifty/Sensex weekly options","Daily, 3:25 PM","[test def] my reading of rule","number not given","[test def] opposite signal or expiry","Strike 'around 100' unclear","Daily OHLC to HA, option prices",partly,"Rs2.5-4.65 lakh per year since 2019 (capital not given)",low
Packet_2026-12-16_04,sHkPYQIriiY,"10-Year Yields Hit 4.87% After 5.7% PPI: Why Gold & Silver Are Moving","R57.1 Gold short on high-volume break below 3700",swing,"XAUUSD",Days,"Break<3700","Above 3770","3650 then 3570","US10Y>4.875%, DXY>106",OHLCV,yes,none,high
Packet_2026-12-16_04,sHkPYQIriiY,"10-Year Yields Hit 4.87% After 5.7% PPI: Why Gold & Silver Are Moving","R57.2 Gold long on daily close above 3770",swing,"XAUUSD",Days,"Close>3770",3700,"3815-3820 (local ceiling, not ATH)",none,OHLC,yes,none,high
Packet_2026-12-16_04,sHkPYQIriiY,"10-Year Yields Hit 4.87% After 5.7% PPI: Why Gold & Silver Are Moving","R57.3 Silver short below 42.50",swing,"XAGUSD",Days,"Break<42.50","Above 44.00","42.00 then 39.50","DXY>106, GSR>87",OHLC,yes,none,high
Packet_2026-12-16_04,sHkPYQIriiY,"10-Year Yields Hit 4.87% After 5.7% PPI: Why Gold & Silver Are Moving","R57.4 Silver long above 44.00",swing,"XAGUSD",Days,"Close>44.00","Below 42.50","45.20-45.80",none,OHLC,yes,none,high
Packet_2026-12-16_04,sHkPYQIriiY,"10-Year Yields Hit 4.87% After 5.7% PPI: Why Gold & Silver Are Moving","R57.5 Cool US data: buy gold (3770) and silver (44.00; Gemini typo 4400)",intraday,"XAUUSD/XAGUSD",Intraday-days,"After 8:30 AM ET miss","Gold<3700; silver<42.50","Gold 3770; silver 44.00","Retail sales and IP miss","Data releases, prices",partly,none,medium
Packet_2026-12-16_04,sHkPYQIriiY,"10-Year Yields Hit 4.87% After 5.7% PPI: Why Gold & Silver Are Moving","R57.6 Hot US data: short gold (3650) and silver (42.00)",intraday,"XAUUSD/XAGUSD",Intraday-days,"After 8:30 AM ET beat","Gold>3770; silver>44.00","Gold 3650; silver 42.00","Retail sales and IP beat","Data releases, prices",partly,none,medium
Packet_2026-12-16_04,sHkPYQIriiY,"10-Year Yields Hit 4.87% After 5.7% PPI: Why Gold & Silver Are Moving","R57.7 Expect gold ETF outflows when US10Y>=4.87%; re-accumulate when <4.80%",macro,"Gold ETFs",Daily,"US10Y>=4.87%",number not given,"US10Y<4.80%",none,"ETF tonnage, yields",partly,none,low
Packet_2026-12-16_04,sHkPYQIriiY,"10-Year Yields Hit 4.87% After 5.7% PPI: Why Gold & Silver Are Moving","R57.8 After yields slide into a cooler PPI, expect a 2-5 bp yield bounce",macro,"UST futures",Intraday-days,"Post-release","Yield breaks multi-session low","After 2-5 bp rebound","Yields fell into release","Yields, PPI dates",partly,none,medium
```

ALL VIDEOS DONE: 60

---

<!-- ===== Packet_2026-12-17_01_answer.md ===== -->

# Packet_2026-12-17_01 — Answer

Notes on this packet:
- Most items are news articles (late Nov–17 Dec 2026). V2, V8 and V46 are backtesting and method pieces, and they are the most valuable here.
- **[test def]** marks a proxy I added to make a rule testable. "R:R" is my arithmetic from the stated entry, stop and first target.
- Rule IDs (R<video>.<n>) match the CSV.

---

### Video 1: "This Is Going To Happen Real Fast..." - Peter Schiff Silver Price Prediction | Bullion Times | OzxPFhCWApQ
Useful: NO. Macro commentary with no rule. Facts: US November CPI was in line (headline 3.7% YoY, core +0.2% MoM, core 2.9% YoY); the Dow fell about 1,500 points (about 3%) on Fed-hike talk. No silver price target is given.

---

### Video 2: How Traders Fool Themselves With Backtests | Investing Canvas | YO_wEx08BbE
Useful: YES

A. Key points
1. Example system: hold the top 5 strongest US stocks, rebalance monthly, and go to cash when the market is below its 200-day MA.
2. Tweaking parameters (5 vs 10 stocks, 12- vs 6-month momentum, MA 150/180/220) inflates backtest results because it fits noise.
3. If a small parameter change swings results a lot, the system is curve-fitted.
4. Robust systems use simple, logical rules, not parameters tuned to make a smooth equity curve.

B. Rules
- **R2.1** Top-N momentum with a 200-DMA regime filter. Type: positional · Market: US stocks (test on Nifty 500 for India) · TF: monthly · Entry: buy the top 5 stocks by 12-month momentum at month-end · Stop: none; go to cash when the index closes below its 200-DMA · Exit: monthly rebalance · Conditions: index > 200-DMA · Data: monthly prices, index · Testable: yes · Claim: none (an example) · Clarity: high
- **R2.2** Parameter-plateau robustness test. Type: other · Run a grid (N = 5/10, momentum 6/12 months, MA 150/180/200/220) and accept the system only if performance is stable across neighbouring settings · Testable: yes · Clarity: high

C. Forecasts: none.

D. Comment: These method rules (R2.2, along with V46) should be applied to every rule in all three packets. A 5-stock version is very concentrated; a 10–20 stock version is more realistic for Nifty 500.

---

### Video 3: US markets week ahead: jobs data, ISM, Salesforce & Marvell earnings | LiveMint | livemint-11795885001393
Useful: NO. A calendar preview (JOLTS, November payrolls, ISM, U. Michigan sentiment, Salesforce Q3 FY27, Marvell) with no rules.

---

### Video 4: 90% return in 2026: This smallcap defence stock rises 7.5% in weak market; Buy, Sell or Hold? | LiveMint | livemint-11797411120303
Useful: YES

A. Key points
1. Data Patterns: no fresh buying at current levels; wait for dips to ₹4,300–4,400.
2. Up 7.5% intraday as volume jumped from 3.83 lakh shares (previous session) to 34 lakh (about 8.9×).
3. Fundamentals: debt-free, pays dividends, consistently profitable; TTM operating margin 44% (40% last year); trades above its 50/100/200-day SMAs.
4. Order book ₹926 crore in FY26 vs ₹730 crore in FY25; about ₹2,000 crore of inflows expected in FY27.

B. Rules
- **R4.1** Data Patterns dip buy. Type: swing/positional · Entry: ₹4,300–4,400 while above the 50/100/200 SMAs · Stop: number not given · Exit: number not given · Testable: yes · Clarity: medium
- **R4.2** Volume spike ≥ 5× on an up day in a weak market (generalised). Type: swing · Entry: next open after the stock closes up with volume ≥ 5× the previous session **[test def]** on a day Nifty falls · Stop: signal-day low **[test def]** · Exit: 10/20-day hold **[test def]** · Testable: yes · Clarity: medium
- **R4.3** Quality filter. Type: investing · Debt-free + dividend payer + rising OPM + price above the 50/100/200 SMAs · Testable: yes (screen) · Clarity: medium

C. Forecast: Data Patterns FY27 order inflows of about ₹2,000 crore (management). Check at the FY27 results.

D. Comment: This conflicts with Packet 04 R27.1, which buys at ₹5,049. Here the advice is to wait for ₹4,300–4,400, about 13–15% lower.

---

### Video 5: Bitcoin fails to hold Nvidia bump with crypto headwinds in focus | ET Markets | et-136119619
Useful: PARTLY

A. Key points
1. Wait for a recovery above the 200-week MA (currently $68,200) before long-term or speculative buying.
2. Watch US spot Bitcoin ETF flows and exchange hacks (Binance) as liquidity and sentiment drivers.

B. Rules
- **R5.1** Bitcoin above its 200-week MA. Type: positional · Market: BTC · TF: weekly · Entry: weekly close above the 200-week MA ($68,200 now) · Exit: weekly close below it **[test def]** · Stop: number not given · Data: weekly BTC prices · Testable: yes · Claim: none · Clarity: high

C. Forecasts: none (BTC was about $60,795 on V27's date, so it is about 11% below the trigger; my arithmetic).

D. Comment: This is a classic long-term regime filter. The 200-week MA has rarely been broken in BTC's history, so there are few signals.

---

### Video 6: Coforge shares fall up to 5% in anticipation of a block deal soon | CNBC-TV18 | cnbctv18-20041903
Useful: YES

A. Key points
1. Reports that Advent (a PE firm) may sell up to 10% via block deals sent the stock down up to 5% intraday.
2. The expiry of the 6-month lock-in on preferential shares (from the Encora deal) is a key date for large holders to exit.
3. The preferential allotment price is a valuation reference.

B. Rules
- **R6.1** Coforge: short or avoid on block-deal reports near lock-in expiry · Entry: on the news · Stop: above the pre-news swing high · Exit: on a company clarification or after the block · Type: swing/event · Testable: partly · Clarity: medium
- **R6.2** Lock-in expiry supply event (generalised). Type: swing/event · Market: NSE stocks with preferential/anchor/IPO lock-ins · TF: −10 to +10 days around expiry · Entry: short or avoid from T−5 before the lock-in expiry date **[test def]** · Stop: number not given · Exit: T+5 **[test def]** · Data: lock-in dates (allotment date + 6 months; NSE/BSE filings), OHLC · Testable: yes · Claim: expiry creates supply pressure · Clarity: medium

C. Forecasts: none.

D. Comment: Lock-in dates are known in advance, so R6.2 can be scheduled and has a decent Indian sample (anchor-investor expiries alone give many events).

---

### Video 7: Mrs Bectors Food shares: Up 20% in 6 months; should you buy? | LiveMint | livemint-11797407868490
Useful: YES

A. Key points
1. +20% over 6 months while the indices were weak.
2. Q2 FY27 revenue ₹599.97 crore (+18.32% QoQ, +16.52% YoY); PAT ₹41.23 crore (+16.90% QoQ, +33.68% YoY).
3. Premiumisation campaign (Jim Sarbh for Cremica and NaturBaked).
4. Mahesh Ojha: support ₹204, resistance ₹240; targets ₹258 and ₹270 on a breakout.

B. Rules
- **R7.1** Mrs Bectors breakout. Type: swing · Entry: break above ₹240 · Stop: ₹204 · Exit: ₹258 / ₹270 · Testable: yes · Clarity: high

C. Forecast: ₹258/₹270 on a break above ₹240 (Dec 2026).

D. Comment: R:R is poor. From ₹240, risk is ₹36 (15%) against a reward of ₹18 to the first target (R:R 0.5). Use a tighter stop (for example, below the breakout candle) when testing.

---

### Video 8: Timing Volatility with RSI – A Potential Crisis Hedge for Equities | Quantpedia | quantpedia-rsi-vix
Useful: YES

A. Key points
1. Use VIXM (mid-term VIX futures) instead of VIXY to avoid contango and roll decay while keeping the hedge.
2. Signal: RSI of VIXM crosses above a threshold (yesterday below, today at or above).
3. Thresholds tested: 80/85/90/95; RSI lookbacks 2–7 days.
4. Best risk-adjusted results and crisis hedge (CLAIM): threshold 80 with lookback 6, or threshold 85 with lookback 5.
5. Hold VIXM for exactly 1 trading day when triggered; otherwise hold SPY.

B. Rules
- **R8.1** VIXM RSI(6) crosses 80. Type: other (hedge)/swing · Market: VIXM + SPY · TF: daily, 1-day hold · Entry: buy VIXM at the close/next open after RSI(6) crosses up through 80 · Stop: none · Exit: after 1 trading day · Conditions: otherwise long SPY · Data: daily VIXM, SPY · Testable: yes · Claim: best risk-adjusted crisis hedge · Clarity: high
- **R8.2** VIXM RSI(5) crosses 85, same structure · Testable: yes · Claim: same · Clarity: high
- **R8.3** Indian adaptation **[test def]**. Type: options · Market: Nifty · Entry: when India VIX RSI(6) crosses above 80, buy a 1-week ATM Nifty put for 1 day · Exit: next day · Data: India VIX, Nifty options · Testable: partly (no VIX ETF in India) · Clarity: low

C. Forecasts: none.

D. Comment: The idea is a hedge that is switched on only after a volatility spike, avoiding the constant cost of holding volatility. With nearby thresholds also tested, check plateau robustness (R2.2). The portfolio weighting (all-in VIXM vs a partial hedge) is not given.

---

### Video 9: Buyback alert! Supriya Lifescience sets December 2 board meeting to consider share buyback | LiveMint | livemint-11795714356991
Useful: PARTLY

A. Key points
1. Board meeting on 2 Dec 2026 to consider a buyback.
2. The insider trading window is closed from 1 Dec until 48 hours after the outcome.

B. Rules
- **R9.1** Buyback board-meeting announcement. Type: swing/event · Market: NSE/BSE · TF: from announcement to outcome (+5 days) · Entry: next open after the board-meeting intimation for a buyback · Stop: number not given · Exit: on the buyback outcome or execution **[test def: outcome day close]** · Data: corporate announcements, OHLC · Testable: yes · Claim: none · Clarity: medium

C. Event: Supriya board meeting on 2 Dec 2026. Record the size and price, and whether it is a tender or open-market buyback.

D. Comment: The price usually runs up on the intimation, and size and route are unknown until the outcome. Test returns from intimation to outcome separately from returns after the outcome.

---

### Video 10: Spike in oil prices partly reverses rupee rally, forward premiums surge | ET Markets | et-136188127
Useful: PARTLY

A. Key points
1. Brent above $96 raises India's import bill and inflation concerns, which pressures the rupee.
2. USD/INR support 92.00–92.30 after a sharp rupee rally; a recovery toward 93.00–93.50 looks likely during consolidation.
3. Hormuz threats could push Brent above $100.
4. An AI-trade reversal in Asia rotated money toward India.
5. The 1-year USD/INR forward premium is at its highest since Jan 2022, up more than 70 bp in 10 days (importer hedging).

B. Rules
- **R10.1** USD/INR rebound from support. Type: swing · Market: USD/INR futures (NSE) · Entry: in the 92.00–92.30 zone with Brent > $96 · Stop: below 91.80 (Gemini's number, not in the article's points) · Exit: 93.00–93.50 · Testable: yes · Clarity: medium
- **R10.2** Hormuz disruption leads to long Brent. Type: event · Entry: on confirmed attacks or disruption · Exit: $100+ · Stop: below the pre-event swing low · Testable: partly · Clarity: low

C. Forecasts: USD/INR 93.00–93.50 (late Nov 2026; time frame not given). Brent > $100 if Hormuz escalates (conditional).

D. Comment: A jump in forward premiums is a sign of importer hedging pressure that could be tested as a USD/INR signal. Brent here (> $96) is much higher than in the early-December articles ($84–90), which shows how fast oil moved.

---

### Video 11: Silver rate today 27 November: MCX 6% upper circuit at ₹1.54 lakh/kg | LiveMint | livemint-11795772565257
Useful: YES

A. Key points
1. The USD eased from a 19-month high and the INR fell 60 paise to 92.98, which triggered a 6% upper circuit in MCX silver at ₹1,54,804/kg.
2. COMEX silver hit $44.303/oz (+10% in a session); spot gold +3% near $3,670, silver +6% near $44.3, helped by the tech recovery easing liquidation.
3. Upside is capped near $47.90/oz under a hawkish Fed, so this is a corrective rebound.
4. MCX silver: resistance ₹1,56,000–1,58,000, then ₹1,64,000–1,66,000; support ₹1,51,300.
5. Gemini labelled the next point "COMEX Gold", but the levels are silver's: broke above $44/oz, new support $43.40, range $43–48 ahead of US jobs data on 4 Dec 2026.
6. MCX silver range ₹1,45,000–1,58,000 if COMEX ends above $43.40.

B. Rules
- **R11.1** MCX silver long while COMEX silver holds $43.40. Type: swing · Entry: dips holding ₹1,51,300 or COMEX above $43.40 · Stop: below ₹1,51,300 or COMEX below $43.40 · Exit: ₹1,56,000–1,58,000 (extension ₹1,64,000–1,66,000) · Testable: yes · Clarity: high
- **R11.2** Treat a single-session rebound under a hawkish Fed as corrective; fade near the $47.90 cap. Type: swing · Entry: short near $47.90 **[test def]** · Stop/Exit: number not given · Testable: partly · Clarity: low

C. Forecasts: COMEX silver range $43–48 into US payrolls on 4 Dec 2026; MCX ₹1,45,000–1,58,000.

D. Comment: The "gold" mislabel in Gemini's notes would have produced a wrong rule (gold is at about $3,670, not $43). Packet 04 V57 later shows silver back at $42.50–43.50, so the $43.40 level was tested again.

---

### Video 12: HSBC takes $8.5 billion equity hit in change to how it values BoCom stake | ET Markets | et-136792573
Useful: NO. An accounting change with no trading rule.

---

### Video 13: Nvidia's comeback: 70% of losses recovered; Baird is bullish | LiveMint | livemint-11795500713599
Useful: PARTLY

A. Key points
1. Nvidia +31.5% intraday after its CEO was reinstated, recovering about 70% of a 33% fall caused by the leadership uncertainty.
2. Baird, Bernstein and Melius upgraded after the crisis was resolved.
3. Risks: US export curbs, China exposure, the sustainability of AI financing, data-centre moratoria.
4. The stock is still 11% below its pre-crisis peak (consistent with −33% then +31.5%; my check).

B. Rules
- **R13.1** Buy a quality growth stock after a > 30% fall caused by a temporary governance shock, once it is resolved. Type: event · Entry: after the resolution · Stop: prior swing low · Exit: broker target (+19%, Gemini) · Testable: partly (rare) · Clarity: low
- **R13.2** Reduce AI/semis exposure on new export restrictions. Type: macro · Testable: no · Clarity: low

C. Forecast: broker targets imply about 19% upside (late Nov 2026).

D. Comment: This is a one-off event, so it can't be tested statistically. Its lesson is about distinguishing a governance shock from a fundamental shock.

---

### Video 14: APL Apollo Tubes jumps 4% after 28% crash in a week as SEBI may scrutinise Tata Steel deal | LiveMint | livemint-11795758411479
Useful: YES

A. Key points
1. Shares rose 4% after reports that SEBI may review the deal (minority interests, related-party rules); the stock had fallen 28% in a week.
2. Deal: APL buys Tata Steel's tubes and colour-coated business for ₹28,000 crore (debt-funded); Tata Steel buys a promoter stake for about ₹32,267 crore; contract manufacturing with SG Spectra.
3. SES asked whether the first tranche was kept under 10% to avoid regulatory triggers.
4. MOSL: Buy, target ₹2,200 (or ₹2,220); combined revenue/EBITDA ₹1,027 bn / ₹100 bn; EBITDA/t ₹7,000–8,000; revenue/EBITDA/PAT CAGR 17%/18%/21% over FY26–28.
5. HDFC Securities: downgraded to Add with a ₹1,750 target (multiple cut to 25× from 35×). The promoter sells 26.6% to Tata Steel at ₹2,100 in 3 tranches, followed by Tata Steel's open offer for 26% at ₹2,301.4.

B. Rules
- **R14.1** APL Apollo MOSL target ₹2,200–2,220. Type: investing · Entry: CMP or dips (CMP not given) · Stop: number not given · Testable: yes (track) · Clarity: medium
- **R14.2** APL Apollo HDFC Securities target ₹1,750. Type: investing · Testable: yes (track) · Clarity: medium
- **R14.3** Open-offer arbitrage (generalised). Type: positional/event · Market: NSE stocks under an SAST open offer · Entry: buy when market price < open-offer price (₹2,301.4 here) by more than the expected loss on unaccepted shares · Stop: number not given (deal-break risk, e.g., a SEBI review) · Exit: tender in the offer and sell the rest · Data: open-offer letters, acceptance history · Testable: yes · Claim: none · Clarity: medium

C. Forecasts: MOSL ₹2,200–2,220 vs HDFC ₹1,750; EBITDA/t ₹7,000–8,000; 17/18/21% CAGR over FY26–28. Track the SEBI review outcome and the open-offer timeline.

D. Comment: The two brokers' targets differ by 25%. The open offer at ₹2,301.4 is a hard reference price; the arbitrage depends on deal completion, which the SEBI review now puts at risk.

---

### Video 15: Honasa Consumer block deal: Peak XV, Sequoia likely to sell 10% stake | LiveMint | livemint-11797434390378
Useful: PARTLY

A. Key points
1. Block of 9.9% (about ₹1,600 crore) by Peak XV, Sequoia and Redwood Trust.
2. Floor ₹501, a 5% discount to ₹527 (checks).
3. Up 167% from a record low of ₹197 (checks); +84.4% in 2026; record high ₹561.
4. Q2 FY27: profit ₹73.24 crore (+86.72%); revenue ₹731.18 crore (+35.9%); EBITDA nearly doubled to ₹93 crore.
5. Focus categories grew more than 40% and are more than 80% of the business.

B. Rules
- **R15.1** VC/PE exit block after a big rally: use the floor as the reference. Type: swing · Entry: near the floor ₹501 **[test def]** · Stop: close below the floor **[test def]** · Exit: 20-day hold **[test def]** · Data: block deals · Testable: yes · Claim: none · Clarity: medium

C. Forecasts: none.

D. Comment: This is the same deal as Packet 04 R33.3 (Honasa floor ₹501), so it gives one live case to check: did the price hold ₹501 over the following 20 days?

---

### Video 16: Gold, silver, copper prices forecast 2027 | LiveMint | livemint-11797409776719
Useful: YES

A. Key points
1. MCX gold support zone for 2027: ₹1,17,900–1,05,900.
2. A sustained move above ₹1,40,000 would signal recovering bullish momentum.
3. MCX silver support ₹1,36,700–1,25,300.
4. MCX silver resistance band ₹1,64,000–1,91,000; a sustained breakout would strengthen the bull case.
5. MCX copper support ₹1,050–1,000; resistance ₹1,212–1,250.

B. Rules
- **R16.1** Gold: accumulate in ₹1,17,900–1,05,900 · stop below ₹1,05,900 · exit near ₹1,40,000 · Type: positional · Testable: yes · Clarity: high. Gemini's "(transcript may be wrong)" tags on the stops are spurious.
- **R16.2** Gold: long on a sustained close above ₹1,40,000 · Stop/Exit: number not given · Type: positional · Testable: yes · Clarity: medium
- **R16.3** Silver: accumulate in ₹1,36,700–1,25,300 · stop below ₹1,25,300 · exit ₹1,64,000–1,91,000 · Type: positional · Testable: yes · Clarity: high
- **R16.4** Silver: long on a sustained close above ₹1,91,000 · stop below ₹1,64,000 · exit number not given · Type: positional · Testable: yes · Clarity: medium
- **R16.5** Copper: buy ₹1,050–1,000 · stop below ₹1,000 · exit ₹1,212–1,250 (book profits there) · Type: positional · Testable: yes · Clarity: high

C. Forecasts: the 2027 MCX zones above (Dec 2026, horizon calendar 2027).

D. Comment: The zones are wide (gold's is about 10%), so a stop below the zone can mean about 10% risk from the top of the zone. Scale in across the zone when testing. The silver resistance band (₹1,64,000–1,91,000) is too wide to act as one level.

---

### Video 17: Copper falls below $12,000 after minor recovery as metals turmoil deepens | CNBC-TV18 | cnbctv18-20039550
Useful: PARTLY

A. Key points
1. LME copper fell back below $12,000/t after a 9% drop last week (AI-spending worries).
2. Large short positions built in Chinese copper in November while SHFE physical stocks fell to critically low levels.
3. Trump's copper-tariff threat pulled metal into the US, draining supply elsewhere and causing shortages in China.

B. Rules
- **R17.1** Copper short below $12,000 after a weekly fall > 9%. Type: swing · Entry: break below $12,000/t · Stop: above the recent recovery high · Exit: support/exhaustion (not quantified) · Testable: yes · Clarity: medium

C. Forecasts: none.

D. Comment: Gemini ignored the bullish side: low physical stocks plus heavy shorts are a classic short-squeeze setup. Test the short rule with a squeeze filter (exchange stocks at multi-year lows means no short).

---

### Video 18: Stock to buy: why you should still buy Lotus Developers | Target, stop-loss | LiveMint | livemint-11797412166817
Useful: YES

A. Key points
1. Monarch Networth: accumulate Sri Lotus Developers at ₹230–238.
2. Target ₹270–285 in 3–4 months.
3. Stop below ₹210 on a closing basis.
4. Weekly cup-and-handle continuation; the handle consolidates above ₹212–215 (polarity support).
5. Supertrend positive "after crossing above the 150 level" (unclear what 150 refers to; transcript may be wrong); volume above average; RSI > 60.
6. Q2 FY27: PAT +78% to ₹82 crore; revenue +52.5% to ₹268.5 crore; EBITDA +100% to ₹107.2 crore; pre-sales +83% to ₹470 crore.

B. Rules
- **R18.1** Sri Lotus. Type: positional · TF: 3–4 months · Entry: ₹230–238 · Stop: close below ₹210 · Exit: ₹270–285 · Conditions: weekly cup and handle, RSI > 60, above-average volume · Testable: yes · R:R about 1.5–2.1 · Clarity: high

C. Forecast: ₹270–285 within 3–4 months of about 16 Dec 2026 (check by about mid-April 2027).

D. Comment: This is one of the better-built calls in the bundle: defined zone, closing-basis stop, time frame, and fundamentals that support it.

---

### Video 19: Big boom in stock market today; Sensex up 1,400 points, Nifty 600 | 3 main reasons | LiveMint | livemint-11795578511242
Useful: PARTLY

A. Key points
1. Benchmarks rose more than 1.5% after a sharp sell-off the previous day.
2. FII inflows of $13.2–14.28 bn in the month; Nifty Q2 earnings growth 27%.
3. Drivers: FII buying, Brent −23% in the month to about $90.8, a stronger rupee.
4. Leaders: private banks, financials, IT, PSU banks, FMCG, realty. Laggards: media, metals, autos.
5. Shrikant Chouhan (Kotak): 25,600 (Sensex 83,300) is the pivot. Below it, weakness to 25,200–25,100; above it, a pullback to 25,800 (Sensex 84,000).

B. Rules
- **R19.1** Nifty long above 25,600: entry sustained above 25,600 · exit 25,800 · stop number not given · Type: intraday/swing · Testable: yes · Clarity: medium
- **R19.2** Nifty short below 25,600: entry below 25,600 · exit 25,200–25,100 · stop number not given · Type: intraday/swing · Testable: yes · Clarity: medium

C. Forecasts: none dated beyond the levels (late Nov 2026).

D. Comment: The flow numbers here ($13–14 bn) contradict Packet 03's "> $16 bn" threshold, which confirms that number was unsupported.

---

### Video 20: Rupee has room to rally before RBI steps in, strategists say | ET Markets | et-136176673
Useful: PARTLY

A. Key points
1. ANZ sees USD/INR at 90–91.
2. ICICI Securities PD expects at least 91 (about 1.4% stronger, which implies spot around 92.3; my arithmetic).
3. Barclays recommends a 3-month offshore long-rupee bet targeting 89.53.
4. Exporters sold about $15 bn in forwards in the first 20 days of November, about 25% less than the prior month.
5. ANZ: 90–91 is where exporters are likely to hedge more actively, which forms a floor for USD/INR.

B. Rules
- **R20.1** Short USD/INR toward 90–91 while FPI inflows are strong and crude is falling. Type: positional · Market: USD/INR futures · Entry: CMP (around 92.3) · Exit: 90–91 · Stop: number not given · Testable: yes (track) · Clarity: medium
- **R20.2** Barclays 3-month trade, target 89.53. Type: positional · Exit: 89.53 or 3 months · Stop: number not given · Testable: yes (track) · Clarity: medium

C. Forecasts: USD/INR 90–91 (ANZ), ≤ 91 (ICICI PD), 89.53 within 3 months (Barclays), from about 26 Nov 2026, so check by about 26 Feb 2027.

D. Comment: These are good forecasts to score. V10 and the later V36 (92.09) show USD/INR going back up, against these calls in the short run.

---

### Video 21: India bonds give up marginal opening gains as profit booking takes over | ET Markets | et-136090974
Useful: PARTLY

A. Key points
1. G-secs gave up early gains from a US Treasury rally as the rupee dropped toward 93.
2. The 6.94% 2036 yield was 7.2185% at 10:30 am, vs a 7.1678% low and a 7.1868% previous close.
3. Bulls turned cautious as the yield approached 7.15%, and booked profits when the rupee reversed.
4. Most economists in the Reuters poll expect a 25 bp RBI hike on 4 Dec.
5. Adani Enterprises plans a ₹1,000 crore NCD issue.

B. Rules
- **R21.1** Exit bond longs or cut duration when the yield nears a key level (7.15%) and the rupee reverses sharply toward 93. Type: swing/macro · Entry: yield at about 7.15% plus an INR reversal · Exit: Gemini's "cover above 7.20%" (as a short; this happened intraday at 7.2185%) · Stop: number not given · Testable: yes · Clarity: medium. Gemini called 7.15% "support"; for bond prices, a low yield level acts as resistance, so I corrected the wording.

C. Forecast: Reuters poll, 25 bp RBI hike on 4 Dec 2026 (the same event tracked in Packet 03, V26).

D. Comment: Yields and the rupee moved together intraday. Pair R21.1 with Packet 03 R26.1 (the reverse case: INR up leads to long bonds).

---

### Video 22: India Glycols shares rebound 11.6% after 5-day losing run | LiveMint | livemint-11795431191548
Useful: YES

A. Key points
1. +11.6% to ₹295, ending a 5-session losing streak; volume about 39× the weekly average (about 15.5 mn shares).
2. Q2 FY27 PAT ₹11.24 crore; revenue ₹358.18 crore; EBITDA ₹39.34 crore (not comparable YoY because of demergers).
3. Rajesh Bhosale: a move beyond ₹310 (above the 20 DEMA, with follow-through) can extend to ₹345–360; base ₹260–255.
4. Gaurav Garg: rebound from ₹259–260; resistance ₹305–310 (declining trendline).
5. A breakout above ₹310 on volume targets ₹338–343, then ₹390–400 (major resistance).
6. Support ₹280–270, then ₹255–260 (crucial), then ₹235–242 (long-term).

B. Rules
- **R22.1** India Glycols breakout. Type: swing · Entry: sustained close above ₹310 on volume · Stop: ₹270–280 (or the ₹255–260 base) · Exit: ₹338–343, then ₹345–360 (extension ₹390–400) · Testable: yes · Clarity: high. R:R is about 0.75 to ₹340 with a ₹270 stop.
- **R22.2** Capitulation-reversal volume (generalised). Type: swing · Entry: next open after an up day of ≥ 8% that ends a losing streak of ≥ 5 days with volume ≥ 20× average **[test def]** · Stop: signal-day low · Exit: 10/20-day hold **[test def]** · Testable: yes · Clarity: medium

C. Forecasts: ₹338–360 on a close above ₹310 (late Nov 2026).

D. Comment: Two analysts give overlapping but different targets, so use the nearer one. A 39× volume spike after a losing streak is an unusual setup worth a generic test (R22.2).

---

### Video 23: Gold slips marginally, silver gains 0.5% on MCX | Gold Silver Rates Live | ET Markets | et-136281557
Useful: NO. Generic advice (traders book profits on rallies, investors accumulate on dips; DSP FoF accumulates). MCX gold was ₹1,25,399.

---

### Video 24: Nifty Outlook for December 17: Analysts see 25,500 as support as near-term outlook weakens | CNBC-TV18 | cnbctv18-20055911
Useful: YES

A. Key points
1. Nifty resistance 26,050–26,100; near-term support 25,500.
2. Nifty Midcap 100 slipped below its 20-day EMA.
3. Bank Nifty support 62,700–62,600, resistance 63,300–63,400, after a 3rd straight bearish candle.

B. Rules
- **R24.1** Nifty short on a decisive break below 25,500 · Stop: back above 25,600 **[test def]** · Exit: number not given. Gemini's exit of "25,500" equals its entry, which is meaningless · Type: swing · Testable: yes · Clarity: medium
- **R24.2** Bank Nifty long on a sustained move above 63,400 (short covering) · Stop: back below 63,300 **[test def]** · Exit: number not given. Gemini's exit "63,300–63,400" equals its entry · Type: swing · Testable: yes · Clarity: medium
- **R24.3** Bank Nifty short below 62,600 · exit 62,200 · stop back above 62,700 **[test def]** · Type: swing · Testable: yes · Clarity: high
- **R24.4** Breadth warning: when Nifty Midcap 100 closes below its 20-day EMA, reduce midcap longs · Type: swing · Testable: yes · Clarity: medium

C. Forecasts: for 17 Dec 2026 (today). Check whether Nifty holds 25,500 and which side of the 62,600 / 63,400 levels Bank Nifty breaks.

D. Comment: Gemini's exits copied the entry levels in two rules, which I fixed. This article covers today's session, so it can be checked immediately.

---

### Video 25: Asian markets follow Wall Street: Nikkei, Kospi jump up to 8% on Jensen Huang's return | LiveMint | livemint-11795485047635
Useful: PARTLY

A. Key points
1. Nvidia +31.5%, its biggest one-day gain in 23 years, adding about $1 trn in market value.
2. 24 Nov: KOSPI +7.5%, Taiwan +9.1%, Nikkei +4.5%.
3. US PCE is the key Fed catalyst.

B. Rules
- **R25.1** Buy Asian semis/AI stocks at the next session after a > 30% Nvidia day. Type: swing/event · Entry: next open · Stop: previous session low · Exit: slowing AI spend or a hot PCE · Testable: no (n = 1) · Clarity: low

C. Forecasts: none.

D. Comment: This is a one-time event; the generic version is "follow-through of US sector leaders into Asia the next day", which can be tested with ordinary daily data.

---

### Video 26: Fed policymakers at odds over causes of high inflation | ET Markets | et-136160394
Useful: NO. Macro debate (PCE expected 3.8%, core 3.2%; oil from $120 to below $90) with no rules.

---

### Video 27: Dollar edges off 19-month high after market rout; yen softens | ET Markets | et-136086760
Useful: PARTLY

A. Key points
1. USD eased from a 19-month high after the market sell-off.
2. FedWatch: 88.6% chance of a 25 bp December hike, 11.4% hold; 50 bp fully priced out.
3. Standard Chartered expects USD outperformance (rate gaps, productivity, lower political risk).
4. EUR $1.0974 (+0.1%); AUD $0.6629 (+0.2%); GBP $1.3091; NZD $0.5474; USD/JPY 158.63 (+0.2%).
5. DXY 103.80; BTC $60,795.03; ETH $1,714.96.

B. Rules
- **R27.1** Long EUR/AUD vs USD when FedWatch prices out the 50 bp tail. Type: macro · Entry: when 50 bp probability falls to 0% **[test def]** · Exit: Fed expectations shift · Stop: technical levels (not given) · Testable: partly · Clarity: low

C. Forecast: Standard Chartered expects USD outperformance to continue (late Nov 2026). DXY later rose to about 106 (Packet 04 V36/V57), consistent with their call.

D. Comment: This is a weak rule; FX trades on the "change in hike odds", not on the level. Low priority.

---

### Video 28: Profit booking after nine-month highs drags Sensex down 500 points; Midcaps fall over 1% | CNBC-TV18 | cnbctv18-20036862
Useful: PARTLY

A. Key points
1. Sensex −500 to 82,032; Nifty −159 to 25,228; Midcap −751 (> 1%) to 60,979; Bank Nifty −235 to 62,039; A/D 1:3.
2. Hindalco is favoured (downstream mix, firm realisations); buy Vedanta on dips (dividend yield, demerger clarity).
3. Falling copper prices led to price cuts, and Polycab and KEI fell up to 5%.
4. IIFL Finance rose up to 7% after Fairfax sold its entire 13.25% via a block deal.
5. Ashoka Buildcon +10% on a ₹1,465 crore NHAI order.
6. PVR INOX +4% to a 26-month high after CRISIL raised its outlook to Positive.
7. Greenlam +10% after 2% equity changed hands in a block.
8. SpiceJet plans a ₹5,500 crore raise (QIP, rights, preferential).

B. Rules
- **R28.1** Full-stake exit by a large holder leads to buying (overhang removed; IIFL). Type: swing/event · Entry: day of the block · Stop: block-day low · Exit: 20-day hold **[test def]** · Testable: yes · Clarity: medium (same idea as Packet 04 R22.1)
- **R28.2** Credit rating outlook upgrade leads to buying. Type: swing/event · Entry: on the CRISIL/ICRA/CARE outlook upgrade · Stop/Exit: number not given. **[test def]** 20-day hold · Data: rating agency releases · Testable: yes · Clarity: medium
- **R28.3** Copper falling plus product price cuts leads to avoiding cable/wire makers. Type: swing · Entry: on price-cut news · Testable: partly · Clarity: low
- **R28.4** Buy Vedanta/Hindalco on dips. Type: investing · Testable: no · Clarity: low

C. Forecasts: none.

D. Comment: The IIFL case shows that a big seller's full exit can be bullish, which supports the overhang-removal tests. R28.2 has a clean event feed.

---

### Video 29: Up 32% in one month! Small-cap stock under ₹50 hits 5% upper circuit | LiveMint | livemint-11795422451498
Useful: YES

A. Key points
1. TAKE Ltd closed decisively above its 50-DEMA for the first time in several months, after 3 sessions of gains.
2. Daily RSI crossed above 60 for the first time in a long period.
3. Target ₹16.50.
4. The stock is illiquid and moves circuit to circuit, so avoid aggressive positions.

B. Rules
- **R29.1** Regime change: first close above the 50-DEMA in ≥ N months plus RSI(14) crossing 60. Type: swing · Market: NSE stocks · Entry: next open after both happen within 3 days **[test def; N = 3 months]** · Stop: close back below the 50-DEMA **[test def]** · Exit: target (₹16.50 for TAKE) or 20-day hold · Data: OHLC · Testable: yes · Claim: none · Clarity: medium

C. Forecast: TAKE ₹16.50 (late Nov 2026).

D. Comment: The generic version is a good scanner rule. For illiquid stocks, add a minimum traded-value filter.

---

### Video 30: Railway stock Jupiter Wagons falls 7.5% after 29% surge in 2 days post Woojin JV | LiveMint | livemint-11795760304111
Useful: YES

A. Key points
1. 80:20 JV with Woojin (South Korea) for metro coaches and propulsion.
2. −7.5% profit booking after a 2-day +29% rally.
3. Price ₹225.44; 20-SMA ₹202.96, 50-SMA ₹208.19 (price above both); 200-SMA ₹253.56 (price below).
4. Resistance ₹232–243; the 200-SMA near ₹253.56 is the major barrier.
5. A daily close above ₹254 targets ₹280–300.
6. Support: the 20/50-SMA band (₹202.96–208.19), then ₹190, then the floor at ₹170.

B. Rules
- **R30.1** Pullback buy to the 20/50-SMA band after a news rally. Type: swing · Entry: ₹202.96–208.19 · Stop: ₹190 (or ₹170) · Exit: ₹232–243 · Testable: yes · Clarity: high
- **R30.2** 200-SMA reclaim. Type: swing · Entry: daily close above ₹254 · Stop: back below ₹243 **[test def]** · Exit: ₹280–300 · Testable: yes · Clarity: high

C. Forecasts: ₹280–300 on a close above ₹254 (late Nov 2026).

D. Comment: Gemini merged two different setups (pullback and breakout) into one rule; I split them. The generic test is "buy the first pullback to the 20/50-SMA after a news gap" (R30.1).

---

### Video 31: Govt extends raw sugar import window to March 2027; sugar stocks fall up to 3% | CNBC-TV18 | cnbctv18-20041057
Useful: PARTLY

A. Key points
1. Duty-free imports of up to 10 lakh t of raw sugar under the TRQ, extended to 31 Mar 2027.
2. Sugar stocks (Bajaj Hindusthan, Shree Renuka, Triveni, Balrampur) fell up to 3%.
3. Patanjali Foods: ₹965 crore buyback at a maximum price of ₹400.

B. Rules
- **R31.1** Import window extension leads to shorting/avoiding sugar stocks. Type: swing/event · Entry: on the announcement · Stop: above the recent swing high · Exit: after a 3–5% sector fall · Testable: partly (few policy events) · Clarity: medium
- **R31.2** Buyback with a maximum price (₹400) leads to buying. Type: swing/event · Entry: on the announcement · Exit: near the maximum price or before the record date · Stop: below the pre-announcement support · Testable: yes (event study) · Clarity: medium

C. Event: the TRQ window runs to 31 Mar 2027.

D. Comment: A "maximum price" usually means an open-market buyback (no tender arbitrage, only price support), so check the route before treating it like Packet 03 R10.1.

---

### Video 32: SEBI eases KYC norms, centralises supplementary client data | ET Markets | et-136162936
Useful: NO. Regulatory changes (effective 24 Dec 2026; account closures reported to KRAs within 5 working days; SEBI asked intermediaries to stop publishing IPO grey market premiums). No trading rule.

---

### Video 33: Indian aluminium body urges govt to hike import duty to 10%, regulate scrap | BusinessLine | bl-71742217
Useful: PARTLY

A. Key points
1. AAI proposes raising basic customs duty on primary aluminium to 10%.
2. 15% duty on downstream aluminium imports.
3. Higher duties on scrap until quality control allows only scrap with > 91% aluminium content.

B. Rules
- **R33.1** Customs duty hike notified leads to buying domestic primary aluminium producers (Hindalco, Vedanta, NALCO). Type: positional/event · Entry: on official notification (not the proposal) · Stop: below the swing low before the policy · Exit: policy reversal · Testable: partly · Clarity: medium

C. Event: watch the Union Budget (1 Feb 2027) for any duty change.

D. Comment: This is a proposal; act only on notification. Many industry proposals are not adopted.

---

### Video 34: Stock Market LIVE: GIFT Nifty hints at a 250-point gap-up start | CNBC-TV18 | cnbctv18-20040632
Useful: PARTLY

A. Key points
1. Eicher (Royal Enfield): ₹1,000 crore EV MoU with Tamil Nadu.
2. Refex Power's arm won a 153.7 MW wind order from Purvah Green Power (a CESC unit).
3. TVS Motor: ₹2,000 crore over 4 years with Tamil Nadu.
4. Zydus: USFDA EIR for the Ahmedabad SEZ II facility, classified VAI (inspection 21–28 Sep 2026).

B. Rules
- **R34.1** USFDA EIR with a VAI/NAI classification leads to buying the pharma stock. Type: swing/event · Market: NSE pharma · Entry: next open after the EIR disclosure · Stop: number not given · Exit: 20-day hold **[test def]** · Data: company disclosures, USFDA records · Testable: yes · Claim: none · Clarity: medium
- **R34.2** Auto makers' state investment MoUs (₹1,000–2,000 crore) lead to buying. Type: event · Testable: partly · Clarity: low
- **R34.3** Large renewables order wins lead to buying. Type: event · Testable: partly · Clarity: low

C. Forecasts: none.

D. Comment: R34.1 is the most testable: EIR/VAI outcomes are frequent, binary and well documented, and they clear a regulatory overhang.

---

### Video 35: Gold ticks lower ahead of US inflation data | ET Markets | et-136145643
Useful: PARTLY

A. Key points
1. Spot gold −0.3% to $3,544.54; December futures −0.5% to $3,542.60 on hawkish Fed signals.
2. FedWatch: 96.4% chance of a 25 bp December hike, 3.6% chance of 50 bp.
3. Silver $40.79; platinum $1,267.65; palladium $851.25.

B. Rules
- **R35.1** Short gold when FedWatch next-meeting hike probability ≥ 90%. Type: macro · Entry: on hawkish signals and probability ≥ 90% · Exit: rate decision · Stop: number not given · Testable: partly · Clarity: medium (same as Packet 04 R5.1)

C. Forecasts: none.

D. Comment: Gold rose from about $3,544 here to $3,700+ later (Packet 04 V57) while the hike odds stayed high. That is early evidence against using the probability level alone.

---

### Video 36: Rupee trips to 92.09 against US dollar as Fed rate hike bets lift greenback | BusinessLine | bl-71822098
Useful: NO. News: INR 92.09; DXY +0.4% to 106.2 (highest since March 2025); flash PMI at a 7-month high.

---

### Video 37: Negative breakout: These 7 stocks close below their 200 DMAs | ET Markets | et-136280563
Useful: PARTLY

A. Key points
1. 7 Nifty 500 stocks closed below their 200-DMA (a negative signal).
2. Adani Energy Solutions ₹1,337 vs 200-DMA ₹1,361.14 (−1.8%); Infosys ₹1,151.30 vs ₹1,168 (−1.4%); Tata Motors ₹424.95 vs ₹429.56 (−1.1%); Aditya Birla Real Estate ₹1,271.70 vs ₹1,284.23 (−1.0%); LIC ₹405.40 vs ₹408.91 (−0.9%); JSW Cement ₹123.90 vs ₹124.48 (−0.5%); Hyundai Motor India ₹2,006 vs ₹2,014.17 (−0.4%). The % gaps are my arithmetic.

B. Rules
- **R37.1** Exit or avoid on a daily close below the 200-DMA, with a buffer. Type: positional · Market: Nifty 500 · Entry: short/exit when the close is below the 200-DMA by at least 2% **[test def buffer]**, or 2 consecutive closes below · Stop: close back above the 200-DMA · Exit: number not given · Testable: yes · Claim: none · Clarity: medium

C. Forecasts: none.

D. Comment: All seven are only 0.4–1.8% below the line, so whipsaw risk is high; test raw vs buffered crossings. This is the single-stock version of V46's 200-DMA filter.

---

### Video 38: ICICI Bank rallies 4%, hits all-time high; m-cap nears ₹12 trillion | Business Standard | bs-126112500224
Useful: PARTLY

A. Key points
1. Axis Securities: Buy, target ₹1,865.
2. H1 FY27 consolidated PAT ₹31,773 crore vs ₹26,915 crore (+18%; my arithmetic).
3. GNPA 1.3%, NNPA 0.3% as of 30 Sep 2026.
4. RoA 2.2–2.3% and RoE 16–18% projected for FY27–29E.

B. Rules
- **R38.1** ICICI Bank target ₹1,865. Type: investing · Entry: CMP or dips (CMP not given) · Stop: number not given · Testable: yes (track) · Clarity: medium

C. Forecasts: ICICI ₹1,865 (Axis Securities, 25 Nov 2026); RoA 2.2–2.3%, RoE 16–18% for FY27–29.

D. Comment: This is a broker target at an all-time high; track it as a forecast.

---

### Video 39: Nvidia stock plunges 35% from record high: Is it a buying opportunity? | ET Markets | et-136209377
Useful: PARTLY

A. Key points
1. Down about 35% from its ATH, matching its deepest correction since the AI boom began in 2023.
2. Management raised next year's revenue growth outlook to 75% from 70%.
3. Forward P/E about 9× next year's earnings, with margins about 62% (verify; 9× looks implausibly low for Nvidia, so the transcript may be wrong).

B. Rules
- **R39.1** GARP drawdown buy (generalised). Type: investing · Entry: stock ≥ 35% below its ATH, forward P/E below its 5-year low, revenue growth guidance ≥ 50% **[test def thresholds]** · Exit: back to the prior ATH · Stop: number not given · Testable: partly · Clarity: low

C. Forecast: Nvidia revenue growth of 75% next year (management).

D. Comment: Check the 9× figure before using it; the rule's logic depends on that number.

---

### Video 40: TAKE shares rally 24% in three weeks as company returns to profitability | Business Standard | bs-126112300872
Useful: PARTLY

A. Key points
1. Return to quarterly profit plus consecutive 5% upper circuits.
2. Expansion into preventive healthcare, wellness, digital health and AI health solutions.

B. Rules
- **R40.1** Loss-to-profit turnaround with consecutive 5% upper circuits leads to buying. Type: swing/event · Entry: after the profit report plus ≥ 2 consecutive upper circuits **[test def]** · Stop: number not given (Gemini's stop field was garbled) · Exit: growth slows · Testable: yes · Clarity: medium

C. Forecasts: none.

D. Comment: This is the opposite of Packet 03 R16.1 (wait for consistent profits). Test both on the same set of turnaround events to see which works.

---

### Video 41: Dow Jones, Nasdaq futures rebound up to 750 points: the most important trigger of the week | CNBC-TV18 | cnbctv18-20039464
Useful: PARTLY

A. Key points
1. Dow −8% and Nasdaq −10% in a week (worst since March 2020).
2. Nasdaq 100 entered a bear market (≥ 20% from its peak) at Friday's intraday low.
3. The S&P 500 closed below its 200-DMA; Yardeni cut his year-end target to 7,500.
4. Triggers: profit booking on the Anthropic IPO, Nvidia issues, technical breaks, Fed fears.
5. US 10Y fell from 5.12% to 4.95% (haven buying); DXY about 104.
6. HPE and Dell report Monday/Tuesday; PCE on Wednesday before the 9 Dec Fed meeting.
7. Fed 25 bp hike probability for 9 Dec: 89%.
8. EMs see fresh outflows after a 2-year rally.

B. Rules
- **R41.1** Reduce US equity exposure when the S&P 500 closes below its 200-DMA and the Nasdaq 100 is ≥ 20% off its peak. Type: macro/positional · Entry: both conditions · Stop: 200-DMA reclaim · Exit: 200-DMA reclaim · Testable: yes · Clarity: high

C. Forecast: Yardeni S&P 500 7,500 at year-end 2026 (check on 31 Dec 2026).

D. Comment: The combined condition is stricter than R46.1 alone. Expect late exits after sharp falls like this one.

---

### Video 42: Wall Street soars on Huang's return to Nvidia, Treasury yields rise | ET Markets | et-136116751
Useful: PARTLY

A. Key points
1. Nvidia +31% (+36% intraday) after Huang was reinstated.
2. Nasdaq 100 +6.5%; S&P 500 +4.7%.
3. Slimmon (Morgan Stanley IM): not too late to add back tech gradually.
4. DXY 104.31 (a 19-month high); short-dated US yields up.
5. Gold +2.9% to $3,661; Brent −3.5% to $89.34.

B. Rules
- **R42.1** Gradually add tech after a leadership-crisis rebound. Type: investing · Testable: no · Clarity: low

C. Forecasts: none.

D. Comment: An opinion, not a rule; see R13.1.

---

### Video 43: FIIs infuse nearly ₹17,630 crore in 4 days even as Nifty snaps four-week rally | CNBC-TV18 | cnbctv18-20043283
Useful: PARTLY

A. Key points
1. FIIs were net buyers for 19 straight sessions up to 27 Nov.
2. Week ended 27 Nov: FII net buying about ₹17,630 crore.
3. DIIs net sold ₹556.42 crore on Friday but were net buyers of ₹6,332.90 crore over the period.
4. Sensex −989 (about 1.2%) to 83,339; Nifty −277 (about 1.07%) to 25,607, ending a 4-week winning streak.
5. Metals and banks −2–4%; IT about +5% for the week; mid/small caps flat.
6. Weekly losers: Tata Steel, Shriram Finance, Bharti Airtel, Axis Bank.
7. Orders: Modis Navnirman ₹350 crore (Dahisar); RPP Infra JV ₹111 crore (NPCIL); Maruti–BPCL service partnership.

B. Rules
- **R43.1** FII buying streak (generalised). Type: macro/swing · Market: Nifty · Entry: test forward 5/20-day Nifty returns after FII net buying streaks of ≥ 10 sessions **[test def]** · Stop/Exit: number not given · Data: NSE daily FII/DII provisional data · Testable: yes · Claim: none · Clarity: medium
- **R43.2** Sector weekly recovery: IT +5% after 2 down weeks leads to buying IT. Type: swing · Stop: recovery-week low · Testable: yes · Clarity: low
- **R43.3** Small/mid infra order wins > ₹100 crore lead to buying. Type: event · Testable: partly · Clarity: low. Use order/revenue % instead (Packet 04 R29.1).

C. Forecasts: none.

D. Comment: The index fell during a 19-day FII buying streak, which is the counter-case R43.1 should measure. The daily flow data is free.

---

### Video 44: Gold price today 27 November 2026: MCX gold jumps but still 31% down from record high | LiveMint | livemint-11795752383038
Useful: YES

A. Key points
1. MCX gold opened at ₹1,24,300 per 10 g; high ₹1,24,787.
2. COMEX high $3,636 (+1.75% intraday).
3. Ponmudi R (Enrich Money), COMEX: support $3,630–3,660, then $3,500–3,530; resistance $3,730–3,760, then $3,870.
4. MCX: support ₹1,21,000–1,21,700, then ₹1,17,500–1,18,500; resistance ₹1,26,300–1,27,000, then ₹1,30,000–1,30,700.
5. Drivers: value buying when oversold, USD weakness, the tech rebound, Thanksgiving short covering, Indian wedding demand.

B. Rules
- **R44.1** COMEX gold long while above $3,630–3,660 · stop below $3,500–3,530 · exit $3,730–3,760, then $3,870 · Type: swing · Testable: yes · Clarity: medium
- **R44.2** MCX gold long near ₹1,24,300 or on dips holding ₹1,21,000–1,21,700 · stop below ₹1,21,000 · exit ₹1,26,300–1,27,000, then ₹1,30,000–1,30,700 · Type: swing · Testable: yes · Clarity: high

C. Forecasts: the levels above (27 Nov 2026).

D. Comment: The quoted COMEX "support" ($3,630–3,660) sits at or above the day's high ($3,636), so it is really the breakout zone. The stop below $3,500 is about 4% away. The MCX levels match Packet 04 V46.

---

### Video 45: Eternal, Adani Enterprises among 10 stocks with highest FII buying in Q2 | ET Markets | et-136178864
Useful: PARTLY

A. Key points (FII net buying in Q2; stock return in the quarter)
1. Eternal: +37.90 crore shares, ₹11,737 crore; +20.94%.
2. Adani Enterprises: +3.01 crore shares, ₹9,174 crore; −4.37%.
3. ICICI Bank: +4.72 crore shares, ₹6,653 crore; −3.89%.
4. Torrent Pharma: +1.32 crore shares, ₹6,539 crore; +3.89%.
5. LIC: +14.08 crore shares, ₹5,733 crore; −8.44%.
6. Welspun Corp: +2.23 crore shares, ₹5,074 crore; +78.53%.
7. Meesho: +21.58 crore shares, ₹4,472 crore; +18.37%.
8. Titan: +87.60 lakh shares, ₹4,245 crore; +4.16%.
9. Lenskart: +6.50 crore shares, ₹4,115 crore; +33.03%.
10. Nestle India: +2.69 crore shares, ₹3,929 crore; −6.77%.

B. Rules
- **R45.1** Follow the top quarterly FII buying. Type: investing · Market: NSE · TF: 1 quarter · Entry: buy the top 10 stocks by FII net buying value after the shareholding disclosure (about 3 weeks after quarter-end) · Exit: next quarter's rebalance · Stop: number not given · Data: quarterly shareholding patterns · Testable: yes · Claim: none · Clarity: medium

C. Forecasts: none.

D. Comment: In-quarter returns were mixed (6 up, 4 down), and the data arrives late. Rank by the change in FII holding % rather than ₹ value, so that large caps don't dominate.

---

### Video 46: (untitled; overfitting and backtest bias) | channel not given | caO7T8W1d_Y
Useful: YES

A. Key points
1. If you test many strategies on the same history, the best one may just be luck.
2. The more variants you test, the more the best backtest is biased upward.
3. Proper validation means testing on unseen (out-of-sample) data.
4. Multiple-testing maths: with 20 useless ideas at 5% significance, there is a 64% chance at least one looks good; with 100, 99% (checks: 1−0.95^20 = 64%, 1−0.95^100 = 99.4%).
5. Fragile rules that work only at one exact setting are fitting noise.
6. The Deflated Sharpe Ratio discounts results for the number of trials.
7. Example rule: own the S&P 500 above its 200-DMA; hold cash below it.

B. Rules
- **R46.1** 200-DMA trend filter. Type: positional · Market: S&P 500 (test on Nifty 50) · TF: daily · Entry: close above the 200-DMA · Exit: close below the 200-DMA · Stop: same as the exit · Testable: yes · Claim: none · Clarity: high
- **R46.2** Hold-out validation. Type: other · Choose rules on one period (for example, 2010–2019) and judge them only on 2020–2026 · Testable: yes · Clarity: high
- **R46.3** Count the trials and deflate. Type: other · Log every variant tested; apply the Deflated Sharpe Ratio or a Bonferroni-style adjustment (for 20 tests, require p < 0.0025) · Testable: yes · Clarity: high
- **R46.4** Reject fragile rules. Type: other · Accept a rule only if neighbouring parameter values give similar results (same as R2.2) · Testable: yes · Clarity: high

C. Forecasts: none.

D. Comment: With about 230 rules across this bundle, the multiple-testing problem is real: expect several to "work" by chance. Apply R46.2 and R46.3 before trusting any result.

---

## 1. Top 10 most promising rules

1. **R8.1 VIXM RSI(6) > 80, 1-day hedge.** A published test with exact parameters; an India VIX version (R8.3) is worth exploring.
2. **R2.1 Top-N momentum with a 200-DMA cash filter.** Simple and well known; easy to rebuild on Nifty 500 with monthly data.
3. **R46.1 / R37.1 200-DMA filter with a buffer.** A classic regime filter; the 7-stock list shows why a buffer is needed.
4. **R6.2 Lock-in expiry supply event.** Dates are known in advance and the Indian sample is large (anchor/pre-IPO/preferential).
5. **R34.1 USFDA EIR (VAI/NAI) leads to buying pharma.** Frequent, binary, well-documented events.
6. **R43.1 FII net-buying streak ≥ 10 sessions.** Free daily NSE flow data; this week's case (index down during the streak) makes a good test.
7. **R14.3 Open-offer arbitrage.** A hard reference price (₹2,301.4 here); the risk is deal completion.
8. **R29.1 First close above the 50-DEMA in months plus RSI crossing 60.** A clean scanner signal for a trend regime change.
9. **R22.2 Capitulation volume reversal (≥ 20× volume after a ≥ 5-day losing streak).** Unusual and easy to code.
10. **R45.1 Top quarterly FII buying.** Public quarterly data; tests whether institutional accumulation predicts the next quarter.

Method rules R2.2 and R46.2–R46.4 aren't ranked because they are not trades, but they should be applied to every test above.

## 2. CSV

```csv
packet,video_id,title,rule,type,market,timeframe,entry,stop,exit,conditions,data_needed,testable,claim,clarity
Packet_2026-12-17_01,YO_wEx08BbE,"How Traders Fool Themselves With Backtests","R2.1 Hold top 5 by 12m momentum, monthly rebalance; cash when index<200DMA",positional,"US stocks (test Nifty 500)",Monthly,"Month-end top 5","Cash when index<200DMA","Monthly rebalance","Index>200DMA","Monthly prices, index",yes,none,high
Packet_2026-12-17_01,YO_wEx08BbE,"How Traders Fool Themselves With Backtests","R2.2 Accept system only if neighbouring parameters give similar results",other,"Any",n/a,n/a,n/a,n/a,"Grid N 5/10, momentum 6/12, MA 150-220","Backtest grid",yes,"Over-tuning inflates results",high
Packet_2026-12-17_01,livemint-11797411120303,"90% return in 2026: This smallcap defence stock rises 7.5% in weak market","R4.1 Data Patterns buy dips 4300-4400",swing,"NSE stock",Positional,"4300-4400",number not given,number not given,"Above 50/100/200 SMA",OHLC,yes,none,medium
Packet_2026-12-17_01,livemint-11797411120303,"90% return in 2026: This smallcap defence stock rises 7.5% in weak market","R4.2 Buy after up day with volume>=5x previous session on Nifty down day",swing,"NSE stocks","10-20 days","Next open","[test def] signal-day low","[test def] 10/20-day hold","Here 34 lakh vs 3.83 lakh",OHLCV,yes,none,medium
Packet_2026-12-17_01,livemint-11797411120303,"90% return in 2026: This smallcap defence stock rises 7.5% in weak market","R4.3 Quality screen: debt-free, dividend, rising OPM, above 50/100/200 SMA",investing,"NSE stocks",Quarterly,"Screen met",number not given,number not given,"OPM 44% vs 40%","Financials, OHLC",yes,none,medium
Packet_2026-12-17_01,et-136119619,"Bitcoin fails to hold Nvidia bump with crypto headwinds in focus","R5.1 Long BTC on weekly close above 200-week MA",positional,"BTC",Weekly,"Weekly close>200WMA ($68200)",number not given,"[test def] weekly close<200WMA",none,"Weekly BTC",yes,none,high
Packet_2026-12-17_01,cnbctv18-20041903,"Coforge shares fall up to 5% in anticipation of a block deal soon","R6.1 Short/avoid Coforge on PE block reports near lock-in expiry",swing,"NSE stock",Days,"On news","Above pre-news swing high","Company clarification / after block","Advent up to 10%",News,partly,none,medium
Packet_2026-12-17_01,cnbctv18-20041903,"Coforge shares fall up to 5% in anticipation of a block deal soon","R6.2 Short/avoid from T-5 before lock-in expiry; exit T+5",swing,"NSE stocks with lock-ins","-10 to +10 days","[test def] T-5",number not given,"[test def] T+5","Preferential/anchor/IPO lock-ins","Lock-in dates, OHLC",yes,"Expiry creates supply",medium
Packet_2026-12-17_01,livemint-11797407868490,"Mrs Bectors Food shares: Up 20% in 6 months","R7.1 Mrs Bectors buy above 240",swing,"NSE stock",Short-term,"Break>240",204,"258/270","R:R 0.5",OHLC,yes,none,high
Packet_2026-12-17_01,quantpedia-rsi-vix,"Timing Volatility with RSI - A Potential Crisis Hedge for Equities","R8.1 Long VIXM 1 day when RSI(6) crosses above 80; else long SPY",other,"VIXM/SPY","Daily, 1 day","RSI(6) cross up 80",None,"After 1 trading day","Otherwise SPY","Daily VIXM, SPY",yes,"Best risk-adjusted crisis hedge",high
Packet_2026-12-17_01,quantpedia-rsi-vix,"Timing Volatility with RSI - A Potential Crisis Hedge for Equities","R8.2 Long VIXM 1 day when RSI(5) crosses above 85; else long SPY",other,"VIXM/SPY","Daily, 1 day","RSI(5) cross up 85",None,"After 1 trading day","Otherwise SPY","Daily VIXM, SPY",yes,"Best risk-adjusted crisis hedge",high
Packet_2026-12-17_01,quantpedia-rsi-vix,"Timing Volatility with RSI - A Potential Crisis Hedge for Equities","R8.3 [test def] India VIX RSI(6)>80 -> buy 1-week ATM Nifty put for 1 day",options,"Nifty options","Daily, 1 day","India VIX RSI(6) cross up 80",Premium,"Next day","Adaptation, not source","India VIX, option prices",partly,none,low
Packet_2026-12-17_01,livemint-11795714356991,"Buyback alert! Supriya Lifescience sets December 2 board meeting","R9.1 Buy on buyback board-meeting intimation; exit on outcome",swing,"NSE/BSE","Intimation to outcome","Next open after intimation",number not given,"[test def] outcome-day close","Size/route unknown","Announcements, OHLC",yes,none,medium
Packet_2026-12-17_01,et-136188127,"Spike in oil prices partly reverses rupee rally, forward premiums surge","R10.1 Long USDINR in 92.00-92.30 with Brent>$96",swing,"USDINR futures",Days-weeks,"92.00-92.30","Below 91.80 (Gemini)","93.00-93.50","Brent>$96","USDINR, Brent",yes,none,medium
Packet_2026-12-17_01,et-136188127,"Spike in oil prices partly reverses rupee rally, forward premiums surge","R10.2 Long Brent on confirmed Hormuz disruption",swing,"Brent",Days,"On confirmed attack","Below pre-event swing low","$100+",none,News,partly,none,low
Packet_2026-12-17_01,livemint-11795772565257,"Silver rate today 27 November: MCX 6% upper circuit at 1.54 lakh","R11.1 MCX silver long while COMEX silver holds $43.40",swing,"MCX silver",Short-term,"Dips holding 151300 or COMEX>43.40","Below 151300 / COMEX<43.40","156000-158000 (ext 164000-166000)","Levels are silver (Gemini mislabelled gold)","MCX, COMEX",yes,none,high
Packet_2026-12-17_01,livemint-11795772565257,"Silver rate today 27 November: MCX 6% upper circuit at 1.54 lakh","R11.2 Fade silver near $47.90 cap under hawkish Fed",swing,"COMEX silver",Days,"[test def] near 47.90",number not given,number not given,"Hawkish Fed",COMEX,partly,none,low
Packet_2026-12-17_01,livemint-11795500713599,"Nvidia's comeback: 70% of losses recovered; Baird is bullish","R13.1 Buy quality growth stock after >30% governance-shock fall once resolved",swing,"Growth stocks",Weeks,"After resolution","Prior swing low","Broker target (+19%)",">30% fall",News,partly,none,low
Packet_2026-12-17_01,livemint-11795500713599,"Nvidia's comeback: 70% of losses recovered; Baird is bullish","R13.2 Reduce AI/semis on new export restrictions",macro,"AI/semis",number not given,N/A,N/A,"Reduce on news",none,News,no,none,low
Packet_2026-12-17_01,livemint-11795758411479,"APL Apollo Tubes jumps 4% after 28% crash as SEBI may scrutinise Tata Steel deal","R14.1 APL Apollo MOSL target 2200-2220",investing,"NSE stock",number not given,"CMP/dips",number not given,"2200-2220",none,Price,yes,"17/18/21% CAGR FY26-28",medium
Packet_2026-12-17_01,livemint-11795758411479,"APL Apollo Tubes jumps 4% after 28% crash as SEBI may scrutinise Tata Steel deal","R14.2 APL Apollo HDFC Sec target 1750",investing,"NSE stock",number not given,CMP,number not given,1750,"Multiple 25x",Price,yes,none,medium
Packet_2026-12-17_01,livemint-11795758411479,"APL Apollo Tubes jumps 4% after 28% crash as SEBI may scrutinise Tata Steel deal","R14.3 Open-offer arbitrage: buy below offer price (2301.4) by more than expected loss on unaccepted shares",positional,"Stocks under SAST open offer","To offer close","Market price<offer price by spread","Deal-break risk (not quantified)","Tender and sell remainder","SEBI review risk","Offer letters, acceptance history",yes,none,medium
Packet_2026-12-17_01,livemint-11797434390378,"Honasa Consumer block deal: Peak XV, Sequoia likely to sell 10%","R15.1 Buy near block floor (501) after VC/PE exit; stop below floor",swing,"NSE stocks",20 days,"[test def] near floor","[test def] close<floor","[test def] 20-day hold","Same deal as Pkt04 R33.3","Block deals",yes,none,medium
Packet_2026-12-17_01,livemint-11797409776719,"Gold, silver, copper prices forecast 2027","R16.1 MCX gold accumulate 117900-105900",positional,"MCX gold",2027,"117900-105900","Below 105900","Near 140000","Wide zone ~10%",OHLC,yes,none,high
Packet_2026-12-17_01,livemint-11797409776719,"Gold, silver, copper prices forecast 2027","R16.2 MCX gold long on sustained close above 140000",positional,"MCX gold",2027,"Close>140000",number not given,number not given,none,OHLC,yes,none,medium
Packet_2026-12-17_01,livemint-11797409776719,"Gold, silver, copper prices forecast 2027","R16.3 MCX silver accumulate 136700-125300",positional,"MCX silver",2027,"136700-125300","Below 125300","164000-191000",none,OHLC,yes,none,high
Packet_2026-12-17_01,livemint-11797409776719,"Gold, silver, copper prices forecast 2027","R16.4 MCX silver long on sustained close above 191000",positional,"MCX silver",2027,"Close>191000","Below 164000",number not given,none,OHLC,yes,none,medium
Packet_2026-12-17_01,livemint-11797409776719,"Gold, silver, copper prices forecast 2027","R16.5 MCX copper buy 1050-1000; book profits 1212-1250",positional,"MCX copper",2027,"1050-1000","Below 1000","1212-1250",none,OHLC,yes,none,high
Packet_2026-12-17_01,cnbctv18-20039550,"Copper falls below $12000 after minor recovery as metals turmoil deepens","R17.1 Short copper below $12000 after weekly fall>9%",swing,"LME/COMEX copper",Days,"Break<12000","Above recent recovery high","Support/exhaustion","Squeeze risk: low SHFE stocks + big shorts","Copper prices, exchange stocks",yes,none,medium
Packet_2026-12-17_01,livemint-11797412166817,"Stock to buy: why you should still buy Lotus Developers","R18.1 Sri Lotus accumulate 230-238",positional,"NSE stock","3-4 months","230-238","Close<210","270-285","Weekly cup and handle; RSI>60; volume above avg","OHLC, results",yes,none,high
Packet_2026-12-17_01,livemint-11795578511242,"Big boom in stock market today; Sensex up 1400 points","R19.1 Nifty long above 25600 to 25800",intraday,"Nifty",Intraday-swing,"Sustained>25600",number not given,25800,"Sensex 83300/84000",OHLC,yes,none,medium
Packet_2026-12-17_01,livemint-11795578511242,"Big boom in stock market today; Sensex up 1400 points","R19.2 Nifty short below 25600 to 25200-25100",intraday,"Nifty",Intraday-swing,"Below 25600",number not given,"25200-25100",none,OHLC,yes,none,medium
Packet_2026-12-17_01,et-136176673,"Rupee has room to rally before RBI steps in","R20.1 Short USDINR toward 90-91 with strong FPI inflows and falling crude",positional,"USDINR futures",Weeks,"CMP ~92.3",number not given,"90-91","FPI inflows, crude down","USDINR, flows",yes,"ANZ 90-91; ICICI PD <=91",medium
Packet_2026-12-17_01,et-136176673,"Rupee has room to rally before RBI steps in","R20.2 Barclays 3-month long INR target 89.53",positional,"Offshore USDINR",3 months,CMP,number not given,"89.53 or 3 months",none,USDINR,yes,"Barclays target",medium
Packet_2026-12-17_01,et-136090974,"India bonds give up marginal opening gains as profit booking takes over","R21.1 Exit bond longs/cut duration when yield nears 7.15% and INR reverses toward 93",swing,"Indian G-secs",Intraday-days,"Yield ~7.15% + INR reversal",number not given,"Cover short above 7.20%","Gemini 'support' wording corrected","10Y yield, USDINR",yes,none,medium
Packet_2026-12-17_01,livemint-11795431191548,"India Glycols shares rebound 11.6% after 5-day losing run","R22.1 India Glycols buy on sustained close above 310",swing,"NSE stock",Short-term,"Close>310 with volume","270-280 (or 255-260)","338-343 then 345-360 (ext 390-400)","R:R ~0.75 to 340",OHLCV,yes,none,high
Packet_2026-12-17_01,livemint-11795431191548,"India Glycols shares rebound 11.6% after 5-day losing run","R22.2 Buy after >=8% up day ending >=5-day losing streak with volume>=20x avg",swing,"NSE stocks","10-20 days","Next open","Signal-day low","[test def] 10/20-day hold","Here 39x weekly avg",OHLCV,yes,none,medium
Packet_2026-12-17_01,cnbctv18-20055911,"Nifty Outlook for December 17: 25500 as support","R24.1 Nifty short on decisive break below 25500",swing,"Nifty",Daily,"Close<25500","[test def] back above 25600","number not given (Gemini exit = entry)",none,OHLC,yes,none,medium
Packet_2026-12-17_01,cnbctv18-20055911,"Nifty Outlook for December 17: 25500 as support","R24.2 Bank Nifty long above 63400",swing,"Bank Nifty",Daily,"Sustained>63400","[test def] back below 63300","number not given (Gemini exit = entry)","Short covering",OHLC,yes,none,medium
Packet_2026-12-17_01,cnbctv18-20055911,"Nifty Outlook for December 17: 25500 as support","R24.3 Bank Nifty short below 62600 to 62200",swing,"Bank Nifty",Daily,"Break<62600","[test def] back above 62700",62200,"3rd bearish candle",OHLC,yes,none,high
Packet_2026-12-17_01,cnbctv18-20055911,"Nifty Outlook for December 17: 25500 as support","R24.4 Reduce midcap longs when Midcap 100 closes below 20-EMA",swing,"Nifty Midcap 100",Daily,"Close<20EMA",n/a,"Close back above 20EMA",none,OHLC,yes,none,medium
Packet_2026-12-17_01,livemint-11795485047635,"Asian markets follow Wall Street: Nikkei, Kospi jump up to 8%","R25.1 Buy Asian semis next session after >30% Nvidia day",swing,"Asian AI/semis",Days,"Next open","Previous session low","Slowing AI spend / hot PCE","n=1",OHLC,no,none,low
Packet_2026-12-17_01,et-136086760,"Dollar edges off 19-month high after market rout","R27.1 Long EUR/AUD vs USD when FedWatch prices out the 50 bp tail",macro,"EURUSD/AUDUSD",Weeks,"[test def] 50bp prob = 0%","Technical (not given)","Fed expectations shift","88.6% 25bp, 11.4% hold","FedWatch, FX",partly,none,low
Packet_2026-12-17_01,cnbctv18-20036862,"Profit booking after nine-month highs drags Sensex down 500 points","R28.1 Buy on full-stake exit by large holder (overhang removed)",swing,"NSE stocks",20 days,"Block day","Block-day low","[test def] 20-day hold","IIFL: Fairfax sold 13.25%","Block deals",yes,none,medium
Packet_2026-12-17_01,cnbctv18-20036862,"Profit booking after nine-month highs drags Sensex down 500 points","R28.2 Buy on credit rating outlook upgrade",swing,"NSE stocks",20 days,"On upgrade",number not given,"[test def] 20-day hold","PVR INOX: CRISIL Positive","Rating releases",yes,none,medium
Packet_2026-12-17_01,cnbctv18-20036862,"Profit booking after nine-month highs drags Sensex down 500 points","R28.3 Avoid cable/wire makers when copper falls and they cut prices",swing,"Polycab, KEI",Days,"On price-cut news",number not given,number not given,none,"Copper, news",partly,none,low
Packet_2026-12-17_01,cnbctv18-20036862,"Profit booking after nine-month highs drags Sensex down 500 points","R28.4 Buy Vedanta/Hindalco on dips",investing,"Metals",number not given,"Dips",number not given,number not given,"Dividend, demerger",n/a,no,none,low
Packet_2026-12-17_01,livemint-11795422451498,"Up 32% in one month! Small-cap stock under 50 hits 5% upper circuit","R29.1 Buy on first close above 50-DEMA in >=3 months plus RSI crossing 60",swing,"NSE stocks",20 days,"Next open","[test def] close back below 50-DEMA","Target (TAKE 16.50) or 20-day hold","Add liquidity filter",OHLC,yes,none,medium
Packet_2026-12-17_01,livemint-11795760304111,"Railway stock Jupiter Wagons falls 7.5% after 29% surge in 2 days","R30.1 Buy pullback to 20/50-SMA band after news rally",swing,"NSE stock",Short-term,"202.96-208.19","190 (or 170)","232-243",none,OHLC,yes,none,high
Packet_2026-12-17_01,livemint-11795760304111,"Railway stock Jupiter Wagons falls 7.5% after 29% surge in 2 days","R30.2 Buy on daily close above 254 (200-SMA)",swing,"NSE stock",Short-term,"Close>254","[test def] below 243","280-300",none,OHLC,yes,none,high
Packet_2026-12-17_01,cnbctv18-20041057,"Govt extends raw sugar import window to March 2027","R31.1 Short/avoid sugar stocks on duty-free import extension",swing,"Sugar stocks",Days,"On announcement","Above swing high","After 3-5% fall",none,"Policy news",partly,none,medium
Packet_2026-12-17_01,cnbctv18-20041057,"Govt extends raw sugar import window to March 2027","R31.2 Buy on buyback announcement with maximum price",swing,"NSE stocks",Weeks,"On announcement","Below pre-announcement support","Near max price / before record date","Likely open-market route","Announcements",yes,none,medium
Packet_2026-12-17_01,bl-71742217,"Indian aluminium body urges govt to hike import duty to 10%","R33.1 Buy primary aluminium producers on notified duty hike (10% BCD / 15% downstream)",positional,"Hindalco, Vedanta, NALCO",Weeks,"On notification (not proposal)","Below pre-policy swing low","Policy reversal","Watch Budget 1 Feb 2027","Policy notifications",partly,none,medium
Packet_2026-12-17_01,cnbctv18-20040632,"Stock Market LIVE: GIFT Nifty hints at a 250-point gap-up","R34.1 Buy pharma on USFDA EIR with VAI/NAI",swing,"NSE pharma",20 days,"Next open after disclosure",number not given,"[test def] 20-day hold","Zydus SEZ II VAI","Disclosures, USFDA",yes,none,medium
Packet_2026-12-17_01,cnbctv18-20040632,"Stock Market LIVE: GIFT Nifty hints at a 250-point gap-up","R34.2 Buy auto makers on state investment MoUs",swing,"Auto stocks",Days,"On announcement",number not given,number not given,"Eicher 1000 cr; TVS 2000 cr",Announcements,partly,none,low
Packet_2026-12-17_01,cnbctv18-20040632,"Stock Market LIVE: GIFT Nifty hints at a 250-point gap-up","R34.3 Buy renewables on large order wins",swing,"Renewables",Days,"On announcement",number not given,number not given,"Refex 153.7 MW",Announcements,partly,none,low
Packet_2026-12-17_01,et-136145643,"Gold ticks lower ahead of US inflation data","R35.1 Short gold when FedWatch hike prob>=90%",macro,"XAUUSD",Days,"Hawkish signals + prob>=90%",number not given,"Rate decision","96.4% 25bp","FedWatch, gold",partly,none,medium
Packet_2026-12-17_01,et-136280563,"Negative breakout: These 7 stocks close below their 200 DMAs","R37.1 Exit/avoid on close below 200DMA by >=2% or 2 closes below",positional,"Nifty 500",Daily,"[test def] buffer","Close back above 200DMA",number not given,"All 7 only 0.4-1.8% below",OHLC,yes,none,medium
Packet_2026-12-17_01,bs-126112500224,"ICICI Bank rallies 4%, hits all-time high","R38.1 ICICI Bank target 1865",investing,"NSE stock",number not given,"CMP/dips",number not given,1865,"GNPA 1.3%, NNPA 0.3%",Price,yes,"RoA 2.2-2.3%, RoE 16-18%",medium
Packet_2026-12-17_01,et-136209377,"Nvidia stock plunges 35% from record high: Is it a buying opportunity?","R39.1 Buy growth stock >=35% below ATH with fwd P/E at 5-yr low and growth guidance>=50%",investing,"Growth stocks",Months,"[test def] thresholds",number not given,"Prior ATH","Verify fwd P/E 9x","Estimates, prices",partly,none,low
Packet_2026-12-17_01,bs-126112300872,"TAKE shares rally 24% in three weeks as company returns to profitability","R40.1 Buy loss-to-profit turnaround after >=2 consecutive 5% upper circuits",swing,"NSE small caps",Weeks,"[test def] after 2nd UC",number not given,"Growth slows","Opposite of Pkt03 R16.1","Results, circuits",yes,none,medium
Packet_2026-12-17_01,cnbctv18-20039464,"Dow Jones, Nasdaq futures rebound up to 750 points","R41.1 Reduce US equities when S&P<200DMA and Nasdaq 100>=20% off peak",macro,"US equities",Daily,"Both conditions","200DMA reclaim","200DMA reclaim",none,"Index data",yes,"Yardeni S&P 7500 year-end",high
Packet_2026-12-17_01,et-136116751,"Wall Street soars on Huang's return to Nvidia","R42.1 Gradually add tech after leadership-crisis rebound",investing,"Tech",number not given,"Gradual",number not given,number not given,none,n/a,no,none,low
Packet_2026-12-17_01,cnbctv18-20043283,"FIIs infuse nearly Rs17630 crore in 4 days even as Nifty snaps four-week rally","R43.1 Test Nifty 5/20-day returns after FII net-buying streak>=10 sessions",swing,"Nifty","5-20 days","[test def] streak>=10",number not given,number not given,"19-day streak, index fell","NSE FII/DII daily data",yes,none,medium
Packet_2026-12-17_01,cnbctv18-20043283,"FIIs infuse nearly Rs17630 crore in 4 days even as Nifty snaps four-week rally","R43.2 Buy IT after +5% week following 2 down weeks",swing,"Nifty IT",Weeks,"After recovery week","Recovery-week low",number not given,none,OHLC,yes,none,low
Packet_2026-12-17_01,cnbctv18-20043283,"FIIs infuse nearly Rs17630 crore in 4 days even as Nifty snaps four-week rally","R43.3 Buy small/mid infra on order wins >Rs100 cr",swing,"Infra small caps",Days,"On announcement","Pre-announcement support",number not given,"Use order/revenue %",Announcements,partly,none,low
Packet_2026-12-17_01,livemint-11795752383038,"Gold price today 27 November 2026: MCX gold jumps but still 31% down","R44.1 COMEX gold long while above 3630-3660",swing,"COMEX gold",Short-term,"Hold above 3630-3660","Below 3500-3530","3730-3760 then 3870","Support at/above day high",OHLC,yes,none,medium
Packet_2026-12-17_01,livemint-11795752383038,"Gold price today 27 November 2026: MCX gold jumps but still 31% down","R44.2 MCX gold long near 124300 or dips holding 121000-121700",swing,"MCX gold",Short-term,"~124300 or 121000-121700","Below 121000","126300-127000 then 130000-130700",none,OHLC,yes,none,high
Packet_2026-12-17_01,et-136178864,"Eternal, Adani Enterprises among 10 stocks with highest FII buying in Q2","R45.1 Buy top 10 FII net buying stocks after quarterly disclosure; hold 1 quarter",investing,"NSE stocks",Quarterly,"After shareholding disclosure",number not given,"Next quarter rebalance","Rank by holding % change","Quarterly shareholding",yes,none,medium
Packet_2026-12-17_01,caO7T8W1d_Y,"(untitled: overfitting and backtest bias)","R46.1 Own index above 200DMA; cash below",positional,"S&P 500 (test Nifty 50)",Daily,"Close>200DMA","Close<200DMA","Close<200DMA",none,"Daily index",yes,none,high
Packet_2026-12-17_01,caO7T8W1d_Y,"(untitled: overfitting and backtest bias)","R46.2 Choose rules in-sample; judge only out-of-sample",other,"Any",n/a,n/a,n/a,n/a,"e.g. 2010-19 in, 2020-26 out","Historical data",yes,none,high
Packet_2026-12-17_01,caO7T8W1d_Y,"(untitled: overfitting and backtest bias)","R46.3 Count trials; apply Deflated Sharpe or Bonferroni",other,"Any",n/a,n/a,n/a,n/a,"20 tests: p<0.0025","Trial log",yes,"20 tests at 5% = 64% false positive; 100 = 99%",high
Packet_2026-12-17_01,caO7T8W1d_Y,"(untitled: overfitting and backtest bias)","R46.4 Reject rules that work only at one exact parameter",other,"Any",n/a,n/a,n/a,n/a,"Neighbouring settings must hold","Parameter grid",yes,none,high
```

ALL VIDEOS DONE: 46

---
