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
