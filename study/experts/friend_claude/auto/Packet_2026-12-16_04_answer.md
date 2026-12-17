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
