# Packet_2026-12-08_06 — Answer (17 videos)

General notes for this packet
- Video 1 is GEMINI NOTES; Videos 2–17 are FILTERED TRANSCRIPTS. Several transcripts are cut at 10,000 characters (Videos 3, 4, 5, 8, 14, 15), so their last part is missing.
- Expiry days have changed over time. Videos 13 and 15 (2026) say Nifty weekly expiry is Tuesday, Sensex Thursday, and Bank Nifty monthly only. Video 1's "Thursday expiry" rules come from the old calendar and must be re-mapped before testing.
- Nifty levels vary a lot between videos: Videos 4 and 17 have Nifty at about 23,000; Videos 5 and 8 at 24,300–26,000. Several videos are undated, so always score forecasts against the video's own upload date.

---

### Video 1: Trading Nifty & Bank Nifty Options using STRADDLE VWAP | Options Trading Strategy | Rajesh Sriwastava - Derivatives Trader | 26dtrYiDqU4
Useful: YES

A. Key points
1. Use the VWAP of the combined option premium (straddle/strangle, 2 to 6 legs) as the entry/exit trigger for option selling.
2. Entry: sell when the combined premium trades below its VWAP.
3. Time filter: the combined premium must stay below VWAP for 5–10 minutes before entry. Exit only after the premium has stayed above VWAP for some minutes (to avoid fake-outs).
4. Gap filter on non-expiry days: if the gap between the entry price and VWAP is large (">5%" is Gemini's example), backtests show higher loss risk, so skip.
5. Expiry-day exception: on expiry day (Thursday in the video), ignore the gap filter. Backtests show it profits even with a 200+ point gap between VWAP and the combined premium (claim).
6. Indian metal stocks track the US economy; when the US is weak, Indian metals don't outperform.
7. Low VIX is dangerous for option sellers without careful risk management.

B. Rules
- R1.1 — Combined-premium VWAP short straddle/strangle
  - Type: options (intraday) | Market: Nifty, Bank Nifty options | Timeframe: 1-min/5-min intraday
  - Entry: sell an ATM straddle (or strangle) once the combined premium has been below its VWAP continuously for 5–10 minutes
  - Stop: combined premium above VWAP for a few minutes (number of minutes not given; test 5–10)
  - Exit: same as the stop, or end of day (EOD exit time not given)
  - Conditions: strike choice and number of legs (2–6) not specified
  - Data needed: 1-min option prices for both legs, computed combined-premium VWAP
  - Testable: yes | Claim: the backtest is profitable | Clarity: high
- R1.2 — Gap filter on non-expiry days
  - Type: options/filter | Market: Nifty, Bank Nifty | Timeframe: intraday
  - Entry: only if (VWAP − combined premium)/VWAP ≤ threshold. 5% is Gemini's example; the video's exact number is not given.
  - Stop/Exit: as R1.1
  - Conditions: non-expiry days only
  - Testable: yes | Claim: a large gap raises the chance of a loss | Clarity: medium
- R1.3 — Expiry-day: no gap filter
  - Type: options | Market: index options on their weekly expiry day | Timeframe: intraday
  - Entry: on expiry day, take the VWAP-breakdown short even if the gap is ≥ 200 points | Stop/Exit: as R1.1
  - Conditions: the video's expiry day was Thursday. Re-map to the current expiry (Nifty Tuesday, Sensex Thursday).
  - Testable: yes | Claim: profitable even with a 200+ point gap | Clarity: medium
  - Check on Gemini: "Mon/Tue/Wed/Fri = non-expiry" is out of date. "200+ points" for a combined premium is probably points of premium, not index points (unclear).
- R1.4 — Avoid Indian metal longs when the US economy/market is weak
  - Type: macro | Market: Nifty Metal stocks | Timeframe: positional
  - Entry: no longs while US data is weak (definition and threshold not given)
  - Testable: partly | Claim: Indian metal stocks are linked to the US economy | Clarity: low

C. Forecasts to track: none.

D. Comment: Using a VWAP of the combined premium (not of the underlying) with a time-persistence filter is a specific, codeable selling system. The weakness is that the stop is only "VWAP recross", so a gap or spike can cause large losses; a hard premium stop is needed for testing.

---

### Video 2: 🔴Top 20 Stocks Picks LIVE | Stock Market | Top 20 Stocks | Business News | Anuj Singhal | CNBC Awaaz | AL-7am5tsUY
Useful: PARTLY

A. Key points
1. Date is about 1 Dec 2026 (Parliament session starts "today"; the RBI CRR change applies from 1 Dec; MSCI changes take effect "tomorrow").
2. MSCI rebalance: India's weight goes from 11.5% to 11.7%, with about $2 bn of passive inflows at today's close. 4 stocks join the MSCI Global Standard index: "Fortis" (as heard), LIC, Adani Green ($350 mn) and Meesho ($307 mn). Another stock gets $630 mn (Nuvama estimate; name unclear). Passive funds adjust towards the close on the day before implementation.
3. Credit Access Grameen: 100% women-centric JLG model, well corrected from its high; kept on the radar into the Parliament session.
4. A stock (name not given) fell from 325 to below 270, near its yearly low; the promoter sold stake. Theme: once trust breaks, premium valuation takes long to return.
5. Power Grid: plans ₹45,000 cr via domestic bonds and a $600 mn loan from Export Development Canada.
6. A stock (name not given): high 948, closed about ₹910 ("off-high action"). Another company's needed price hike fell from 8% to 5% (name not given).
7. MCX has a 95%+ market share of India's exchange-traded non-agri commodity derivatives.
8. Emkay Buy, target ₹775, graphite electrode company (likely HEG or Graphite India; name not given). Reason: graphite electrode prices and sentiment improving globally after 3–4 subdued years.
9. Textiles: reports that Zara and H&M will shift manufacturing from Bangladesh to India. One textile stock (name not given) has debt/equity of 0.7.
10. Option call with "upper target ₹32" (name and entry not given). Advice: hedge overnight positions with puts.
11. RBI cut banks' daily minimum CRR maintenance from 99% to 90%, effective 1 Dec (liquidity boost). SEBI is working on a separate exchange for pre-IPO shares. BSE plans to scale stock futures and awaits eligibility for NSE stock futures.

B. Rules
- R2.1 — MSCI rebalance close trade
  - Type: other (event) | Market: Indian large caps | Timeframe: the day before implementation, closing auction
  - Entry: inclusion candidates. Buy before, or hold through, the rebalance-day close (when to buy before it is not given).
  - Stop: number not given | Exit: at or after the close on rebalance day
  - Conditions: expected passive flow (in $ mn) known from brokerage estimates (Nuvama: $630 mn, $350 mn, $307 mn)
  - Data needed: MSCI announcement dates, broker flow estimates, closing auction prices
  - Testable: yes | Claim: about $2 bn of passive inflows into India | Clarity: medium
- R2.2 — Promoter stake sale → avoid (premium valuation lost)
  - Type: investing | Market: Indian stocks | Timeframe: long term
  - Entry: none (avoid or reduce after a promoter's non-mandatory stake sale) | Exit: number not given
  - Data needed: shareholding pattern, bulk/block deals
  - Testable: yes (event study after promoter sales) | Claim: price damage, and multiples take long to recover | Clarity: medium
- R2.3 — Low leverage plus a sector tailwind (textile example)
  - Type: investing | Market: textile stocks | Entry: debt/equity ≤ 0.7 plus the supply-shift theme
  - Testable: partly | Clarity: low

C. Forecasts to track (about 1 Dec 2026)
- MSCI inclusion stocks (Fortis as heard, LIC, Adani Green, Meesho) rise into the close.
- BSE volumes rise sharply once its stock futures become eligible (no date given).
- Graphite electrode stock: ₹775 (Emkay).

D. Comment: The MSCI-closing-flow event is the only systematic rule here and can be tested well. Most of the rest are radar picks without levels.

---

### Video 3: First Trade 7th October 2026: Zee Business Live | Share Market Live Updates | Stock Market News | Zee Business | AL6qA1IXYH8
Useful: PARTLY (mostly ads; transcript cut)

A. Key points
1. RBI raised rates for the first time in 44 months: repo +25 bp to 5.5%. The Governor signalled more hikes and ruled out cuts. FY CPI forecast 5% → 5.2%; GDP forecast 6.6% → 7.1%.
2. Market reaction: PSU and private banks up (Kotak +1.5%; Bank of Maharashtra and PNB +2.5–3%). Autos down 1–3% (rate-sensitive). FMCG down 1.5–2%. Metals down 1.5–3.5%. OMCs and paints down 1–2% (crude up). Rupee fell ₹0.25 to about ₹96.65/$, a 2-month low.
3. Capital-market stocks up (BSE +2%; CDSL, Angel One, ABSL AMC +1–3%). Jewellery stocks up (Kalyan +3.5%).
4. Muthoot Microfin: 35% of its borrowings are variable-rate, so the hike has limited immediate impact. Industry credit growth is 18–19%.
5. Silver (Kunal): a fall due to higher bond yields; re-enter near $60 with a stop at $58.
6. Commodity call (instrument unclear, likely MCX silver in ₹/kg; transcript may be wrong): wait for 2,24,000, then buy with stop 2,22,000, target 2,28,500.
7. Silver (Soni): even after removing 20% "speculation" from the high, silver is about 30% below its high (trading at about 70% of the high); a good long-term buy above this level (the level is not stated).

B. Rules
- R3.1 — Rate-hike day sector rotation
  - Type: macro | Market: Nifty sectors | Timeframe: event day
  - Entry: on an RBI hike day, go long banks/financials and short or avoid autos and rate-sensitive consumer stocks
  - Stop/Exit: number not given
  - Data needed: RBI policy dates, sector index returns
  - Testable: yes | Claim: banks gain, autos/FMCG/metals fall on hike day | Clarity: medium
- R3.2 — Silver dip buy
  - Type: futures/commodity | Market: COMEX silver / MCX silver | Timeframe: short term
  - Entry: about $60 (or MCX 2,24,000) | Stop: $58 (MCX 2,22,000) | Exit: MCX 2,28,500 ($ target not given)
  - Conditions: pullback driven by bond yields | Testable: yes (single call) | Clarity: medium
- R3.3 — Buy silver long term when it is about 30% below its peak
  - Type: investing | Market: silver | Entry: price ≤ 70% of the all-time high
  - Testable: yes | Claim: it is good value at that level | Clarity: medium

C. Forecasts to track (7 Oct 2026): RBI will hike further (no cuts); silver recovers from $60 (stop $58); MCX target 2,28,500.

D. Comment: The rate-hike sector reaction is a clean event study. The silver "30% below peak" value rule is simple but has no stop.

---

### Video 4: Bazaar Agle Hafte | Next Week's Market Outlook: What You Need to Know with Anil Singhvi | Zee Business | AN5wTXopBDQ
Useful: PARTLY (transcript cut)

A. Key points
1. Context: after 8 straight weeks of decline, this is the second up week, closing at the week's high (a Saturday session). Sensex +414 to 74,729; Bank Nifty 55,844. Date not given; Dussehra was "tomorrow".
2. Nifty took support near 22,900 (oversold), recovered 250 points intraday and closed near the day's high at 23,150.
3. The weekly close above 22,600–22,700 was important: a triple bottom, and now well above the 200-week EMA. Resistance at 23,300–23,400.
4. Large caps now moving. Smallcap 100 corrected from 20,000 to about 19,180, taking support at its 100-DEMA.
5. Positional pick 1: "Sky Gold" (heard as सको गोल्ड; transcript may be wrong). Targets 370–380, stop 320; entry not given.
6. Positional pick 2: DDEV Plastiks (heard "double D E V"). Close about 265, targets 290–295, stop 254.
7. Long-term pick: Zensar Technologies (RPG group). P/E 14–15, EV/EBITDA below 10, dividend yield about 2.5%, 3-year profit CAGR 34%, high of 822 this year. Targets 590–630 (entry not given).
8. Another stock (name not given): 52-week high 157, earlier traded at 250–300; renewables theme; attractive after correction.
9. A caller's BSE holding: taking support near its 200-DEMA; expected to do well.
10. Singhvi pick: EIH Associated Hotels, closed at 293, targets 310–320, stop 285.
11. Option pick (Shivangi Sharda, Motilal Oswal): a 1920 CE (stock name not given) with high OI activity; stop ₹5 (as heard), target about ₹22; entry not given.
12. Laurus Labs: consistent returns for 5 months; about 85% return in 8 months (claim); transcript cut before levels.

B. Rules
- R4.1 — After an 8-week losing streak, a weekly close above the triple bottom and the 200-week EMA marks a bottom
  - Type: positional | Market: Nifty | Timeframe: weekly
  - Entry: weekly close above the triple-bottom zone (22,600–22,700) and the 200-week EMA, after ≥ 8 straight down weeks
  - Stop: below the triple bottom (number not given) | Exit: resistance 23,300–23,400 first
  - Data needed: Nifty weekly OHLC, 200-week EMA | Testable: yes | Claim: the market has bottomed | Clarity: medium
- R4.2 — Smallcap 100 support at its 100-DEMA
  - Type: positional | Market: Nifty Smallcap 100 | Timeframe: daily
  - Entry: buy at a test of the 100-day EMA (19,180 here) after a correction from 20,000
  - Stop/Exit: number not given | Testable: yes | Clarity: medium
- R4.3 — Value screen for long-term IT (Zensar example)
  - Type: investing | Market: Indian IT mid caps | Timeframe: long term
  - Entry: P/E 14–15, EV/EBITDA < 10, dividend yield ≥ 2.5%, 3-year profit CAGR ≥ 30% (34% in the example), strong promoter group
  - Exit: targets 590–630 in the example | Data needed: fundamentals | Testable: yes (screen) | Clarity: high
- R4.4 — Positional calls
  - Sky Gold (name uncertain): target 370–380, stop 320
  - DDEV Plastiks: close 265, target 290–295, stop 254
  - EIH Associated Hotels: close 293, target 310–320, stop 285
  - Type: swing | Testable: yes (call tracking) | Clarity: high
- R4.5 — Stock near its 200-DEMA support after news (BSE example)
  - Type: swing | Entry: at the 200-DEMA | Stop/Exit: number not given | Testable: yes | Clarity: low

C. Forecasts to track (date not given; week before Dussehra)
- Nifty resistance 23,300–23,400; the bottom is in.
- Sky Gold 370–380; DDEV 290–295; Zensar 590–630; EIH Associated 310–320.
- Option 1920 CE to about ₹22.

D. Comment: R4.1 matches Packet 05 Video 4 (8 down weeks, triple bottom, 200-week MA), so this is the same Singhvi framework with consistent numbers here (200-week EMA, 22,600–22,700). R4.3 is a clean, screenable fundamental filter.

---

### Video 5: First Trade 2nd December 2026: Zee Business Live | Share Market Live Updates | Stock Market News | Zee Business | ESk0Bye5v-c
Useful: PARTLY (transcript cut)

A. Key points
1. Context, 2 Dec 2026: Brent +5% to about $95 (Middle East tension and demand). Nasdaq +320, third straight up day. GIFT Nifty −200, near 25,900. US 10-year yield above 5%. FIIs bought for the 21st straight day, but only net ₹1,011 cr (heard 10110; transcript may be wrong). MPC meeting begins, decision Friday.
2. Nifty crossed 26,000 intraday (high "2677", likely 26,077; transcript may be wrong) but could not sustain; profit booking near 26,000.
3. Levels (Singhvi): if Nifty opens about 200 points lower, support 25,600–25,735 and resistance 25,950–26,075 (heard "2675"). Bank Nifty support 63,475–63,700; resistance 64,500–64,775.
4. Siddharth picks: "Biocon" (heard "bioक"; transcript may be wrong), closed about 372 after a breakout late in the day; T1 390, T2 405, stop 359. "Marico" (heard "mico"; name uncertain), open = low day, closed near the day's high at about 942; T1 965, T2 980, stop 928.
5. Paytm: resistance 1825–1830; fresh buying only above 1830. Block deal day; floor ₹1,175.25 (heard "₹175250").
6. Hero MotoCorp: closed below the 5,500 support; no turnaround expected until it closes or sustains back above 5,500.
7. MCX crude: 7,600 support held; broke resistance at 7,910; targets 8,100–8,200; buy on dips.
8. Tata Steel–APL Apollo revised deal: open offer at ₹2,301; Tata Steel's final stake would be 42.47% instead of about 53%.
9. IPOs: Swara Baby Products, price band ₹105–111, open until 4 Dec. Monomark Engineering, band ₹60–65.

B. Rules
- R5.1 — "Open = Low" day closing near the high → next-day buy (Marico example)
  - Type: swing (1–3 days) | Market: Indian cash stocks | Timeframe: daily
  - Entry: next day, after a day where open ≈ low and close ≈ high (942 in the example)
  - Stop: below the low/close zone (928 ≈ 1.5%) | Exit: T1 +2.4% (965), T2 +4% (980)
  - Data needed: daily OHLC | Testable: yes | Claim: none | Clarity: high
- R5.2 — Late-session breakout close → next-day buy (Biocon example)
  - Type: swing | Market: Indian cash stocks | Timeframe: daily
  - Entry: about 372 after a breakout that happened near the close | Stop: 359 (−3.5%) | Exit: 390 / 405
  - Testable: yes | Clarity: medium
- R5.3 — Buy only above a defined resistance (Paytm)
  - Type: swing | Entry: above 1830 | Stop/Exit: number not given | Testable: partly | Clarity: medium
- R5.4 — Lost support: no long until it is reclaimed on a closing basis (Hero MotoCorp)
  - Type: swing (filter) | Entry: only after a close above 5,500 | Testable: yes | Clarity: high
- R5.5 — MCX crude buy on dips after a breakout
  - Type: futures | Market: MCX crude | Entry: dips above the broken 7,910 level | Stop: below 7,600 (inferred) | Exit: 8,100–8,200
  - Testable: yes | Clarity: medium
- R5.6 — Gap-down day S/R bands (Singhvi)
  - Type: intraday | Market: Nifty, Bank Nifty | Entry: buy at support 25,600–25,735 (BN 63,475–63,700) | Exit: 25,950–26,075 (BN 64,500–64,775)
  - Testable: yes (aggregate S/R scoring) | Clarity: high

C. Forecasts to track (2 Dec 2026)
- Nifty support 25,600–25,735, resistance 25,950–26,075; Bank Nifty 63,475–63,700 / 64,500–64,775.
- Biocon (likely) 390/405 (stop 359); Marico (likely) 965/980 (stop 928); Paytm only above 1830.
- MCX crude 8,100–8,200.

D. Comment: R5.1 (open = low, close near high) is a mechanical candle setup and easy to backtest on all F&O stocks. Two stock names are uncertain in the captions.

---

### Video 6: "The COMEX Will Run Out of Silver Again" - Chris Verrico | Bwaibo Chaibo | EiPNfuU0TD4
Useful: NO. The fragments that remain are mining-company project talk (timelines, a stockpile by mid-to-late Q1, a "590 for, 10 against" vote). They contain no tradeable numbers. The only market claim is that silver is in deficit and that short sellers "got caught short" (no figures).

---

### Video 7: 1 crore Live Option trade by @PRSundar64 Sell options to make money - Special strategy with 0 Risk | Anant Ladha | MhIwiK9TY-4
Useful: PARTLY (an old video: Nifty about 17,000, lot 50)

A. Key points
1. Structure for ₹1 crore of capital: keep the capital in FDs (heard "₹60,000–67,000 interest" per ₹10 lakh; transcript may be wrong). Use the margin to go long Nifty futures (December/long-dated).
2. Hedge: buy a 17,000 PE at about ₹1,400 (about 7% of spot), so the downside is capped at about 7%.
3. To fund the put, sell 21,000 CE at about ₹500, three per future ("sold 3 calls" = 1,500 premium, which pays for the 1,400 put), so the hedge is "free".
4. Rationale (claims): since 1995 Nifty can rise 15–20% in a year (17,000 + 20% ≈ 21,000, by his rounding); a bad year is usually followed by a good one (2008→2009, 2020→2021). Chance of 30–40% return "very high". Profit if the market rises above +7%.
5. FD interest about ₹60,000, rollover charges about ₹30,000 (heard), net about ₹30,000.
6. Above 21,000, "one call is adjusted by the future".
7. Calls take about 5–6 months to lose; option sellers earn from time ("6% a year, 12% in 2 years").

B. Rules
- R7.1 — Long future + long OTM put (−7%) financed by short OTM calls (+23%), with capital in FDs
  - Type: futures/options (positional, 6–12 months) | Market: Nifty | Timeframe: long-dated expiries
  - Entry: long 1 Nifty future, buy 1 put about 7% OTM at about 8% premium, sell 3 calls about 23% OTM
  - Stop: none (the put is the hedge) | Exit: at expiry or roll; adjust if Nifty goes above the call strike
  - Conditions: after a bad year (inferred from the 2008/2020 argument)
  - Data needed: long-dated Nifty option prices, FD rates
  - Testable: yes | Claim: "zero risk"; 30–40% return likely | Clarity: medium
  - Weakness: with 3 short calls against 1 long future, 2 calls are naked. If Nifty rallies far above 21,000, the loss is unlimited. The "0 risk" claim is false on the upside; risk is only capped on the downside.
- R7.2 — Buy Nifty the year after a large annual fall
  - Type: investing | Market: Nifty | Timeframe: 1 year
  - Entry: start of the year after a down year | Exit: 1 year
  - Testable: yes | Claim: the following year gives good returns (2008, 2020 examples) | Clarity: medium

C. Forecasts to track: none dated.

D. Comment: This is a known "funded collar" idea; the useful part is the specific ratios (put about 7% OTM, calls about 23% OTM, 1:3). The 1:3 call ratio makes the "zero risk" title misleading; test a 1:1 ratio as the safe version.

---

### Video 8: First Trade 7th July 2026 : Zee Business Live | Share Market Live Updates | Stock Market News | Zee Business | NMMQfXIAvI0
Useful: PARTLY

A. Key points
1. Context, 7 Jul 2026 (weekly expiry): FIIs bought ₹3,234 cr (cash + index + stock futures) and DIIs ₹3,791 cr. Dow above 53,000 for the first time. GIFT Nifty about 24,575. Brent near $72, a 4-month low, −25% in a month. US 10-year yield 4.47%.
2. Singhvi: Nifty's breakout above 24,200 was confirmed. Leadership from Reliance, HDFC Bank, ICICI Bank. Bullish view, buy on dips; on expiry day the market is mildly overbought, so some profit booking at highs is likely.
3. Nifty strong support 24,275–24,375 (buy if reached); opening near 24,500; small resistance 24,500–24,600 (heard "24,52400"; transcript may be wrong). Bank Nifty support 57,800–58,000; profit booking 58,500–58,700.
4. Arpit Beriwal, AB Capital: monthly range breakout after 6 months; weekly higher-low structure with a range breakout after 4 weeks; daily strong bullish candle after 8 days. Close "40" (likely about 400; transcript may be wrong). Stop 395 (the anchor repeated 390), target 440.
5. Apollo Hospitals: monthly range breakout last month; the weekly base is shifting up; daily consolidation. Close "888" (likely about 8,880; transcript may be wrong). Stop 8,600, target 9,500.
6. Titan: consolidated 3–4 months while holding gains; weekly strong bullish candle; above its short-term MA. Major support 4,000; targets 4,500–4,600, then 4,600–4,800. Q1 update: domestic +37%, jewellery +39%, international +128%, 77 new stores.
7. Business-update data: Jubilant FoodWorks revenue +14%, Domino's India LFL +2.5%. Cochin Shipyard OFS of 5.04% at a ₹1,400 floor.

B. Rules
- R8.1 — Triple-timeframe range breakout (monthly + weekly + daily), Arpit's template (also used in Packet 05 Video 9)
  - Type: swing/positional | Market: Indian cash stocks | Timeframe: monthly/weekly/daily
  - Entry: the monthly chart breaks out of a ≥ 6-month range; the weekly breaks out of a ≥ 4-week range with higher lows; the daily prints a strong bullish candle after ≥ 8 days of consolidation
  - Stop: about 1–2.5% below (AB Capital) or about 3% below (Apollo) | Exit: +10% (AB Capital 400→440); +7% (Apollo 8,880→9,500)
  - Data needed: monthly/weekly/daily OHLC | Testable: yes | Claim: new life highs possible | Clarity: high
- R8.2 — Expiry-day buy-on-dip in a confirmed uptrend
  - Type: intraday | Market: Nifty, Bank Nifty | Timeframe: expiry day
  - Entry: buy at the support band (24,275–24,375; BN 57,800–58,000) | Stop: below the band (number not given) | Exit: at resistance (24,500–24,600; BN 58,500–58,700)
  - Conditions: FII + DII both net buyers the previous day; breakout above 24,200 confirmed
  - Testable: yes | Clarity: high
- R8.3 — Consolidation-hold plus a weekly strong bullish candle above the short-term MA (Titan)
  - Type: positional | Market: Indian large caps | Timeframe: weekly
  - Entry: weekly bullish candle after 3–4 months of consolidation | Stop: 4,000 (major support) | Exit: 4,500–4,600, then 4,600–4,800
  - Testable: yes | Clarity: medium
- R8.4 — Both FIIs and DIIs net buyers (cash + futures) → next-day bullish bias
  - Type: macro | Market: Nifty | Timeframe: next day
  - Entry: next day buy on dips | Testable: yes | Claim: bullish signal | Clarity: medium

C. Forecasts to track (7 Jul 2026)
- Nifty support 24,275–24,375; Bank Nifty 57,800–58,000 / 58,500–58,700.
- AB Capital 440 (stop 395/390); Apollo Hospitals 9,500 (stop 8,600); Titan 4,500–4,800 (support 4,000).

D. Comment: R8.1 is a fully specified multi-timeframe breakout template and among the best rules in the packet. The closing prices of both picks were garbled in the captions.

---

### Video 9: Why Silver Fell Despite a Shortage | The Earnings Wheel | aytPDk40TDs
Useful: PARTLY (macro factors for silver; claims)

A. Key points
1. Silver fell briefly to about $38 on 25 Nov (heard as "less than two-thirds of the peak"; the numbers suggest about one-third, so the transcript may be wrong). On 4 Dec it was still about 62% below its record.
2. The supply deficit is only about 3% of total demand.
3. From the late-January record to the late-November low: the Fed broad dollar index rose more than 5%; the 10-year TIPS yield rose from 1.89% to 2.73%; the Fed "raised" its target range to 3.75–4% in September.
4. Industry uses about 60% of silver. Metals Focus: industrial demand −3% to 640 Moz this year; solar demand could fall about 20%, while other industrial uses rise 4.5%.
5. Recycling +6% to a 14-year high of 210 Moz.
6. CME raised the silver futures margin from 8% to 9% of contract value after the close on 24 Nov.
7. Pressure factors named: strong dollar, high real rates, heavy futures positioning, weak solar demand, full London vaults, more recycling, higher margins.

B. Rules
- R9.1 — Silver bearish when the real yield and the dollar rise together
  - Type: macro | Market: silver (COMEX/MCX) | Timeframe: months
  - Entry: avoid longs or go short while the 10-year TIPS yield is rising (+84 bp in the example) and the broad USD is up more than 5%
  - Data needed: FRED 10-year TIPS, broad dollar index, silver price | Testable: yes | Claim: these factors outweigh the deficit | Clarity: medium
- R9.2 — Exchange margin hikes → near-term weakness in silver
  - Type: futures | Market: COMEX silver | Timeframe: days after the margin change
  - Entry: short or avoid after a CME margin increase (8%→9% in the example)
  - Data needed: CME margin history | Testable: yes | Claim: higher margins pressure the price | Clarity: medium

C. Forecasts to track: none (descriptive, about Dec 2026).

D. Comment: These are good data-based explanations; the useful point is that a deficit of about 3% of demand is too small to override real rates and the dollar. R9.1 and R9.2 are testable with public data.

---

### Video 10: Silver Price Prediction 2027: Silver Crashed 66% | Can Silver Reach $100 Again? | Inner Habit With Shruti Doctor | cE0pLK6r8V4
Useful: PARTLY

A. Key points
1. Silver's January peak was $121.65; it fell about 66% (to about $41).
2. Reaching $100 again needs about +145% from there (this is consistent with about $41).
3. Causes: trading conditions changed and margin requirements rose.
4. Conditional view: if precious-metal investment accelerates, physical tightness returns and financial conditions ease, silver could move to $80–100 or higher.

B. Rules
- R10.1 — Conditional silver recovery
  - Type: macro | Market: silver | Timeframe: 2027
  - Entry: only once physical tightness returns, investment demand accelerates and financial conditions ease (no measurable thresholds given)
  - Exit: $80–100 | Testable: partly | Clarity: low

C. Forecasts to track: silver $80–100+ in 2027 if the conditions are met (conditional; date about Dec 2026).

D. Comment: The video mostly confirms Video 9's numbers (peak $121.65, −66%). The forecast is conditional with no trigger levels.

---

### Video 11: 🔴Top 20 Stocks Picks LIVE | Stock Market | Top 20 Stocks | Business News | Anuj Singhal | CNBC Awaaz | c_VfYQiTN8Y
Useful: PARTLY

A. Key points
1. GIFT Nifty indicates about −50; the picture at 7:30 AM often differs from 9:00 AM.
2. Hindalco: CLSA Outperform, target ₹1,240 vs about ₹973. EBITDA could double in 5 years; Novelis debottlenecking adds volume. About $10 bn of capex in India, yet net debt/EBITDA peaks in Q4 FY27.
3. A stock (name not given) +4.5%: investor presentation guides a 15–18% EBITDA CAGR over 3–4 years; ₹400 cr capex in FY26.
4. Pine Labs: Mastercard Asia sold about 5 crore shares, a full exit (clean-out trade).
5. A stock listed at a listing-day high of 470 vs an issue price of 519 and has only fallen since; avoid.
6. A stock with a bullish engulfing pattern on the weekly chart (name not given): buy above 1,300, stop 1,290.
7. Voltas: management prioritising market share over margins; stock −12% in 6 months, −20% in 1 year, back at 2021 levels; kept green.
8. A stock (name not given): Outperform, target ₹1,700 vs about ₹1,373.
9. Shadowfax: Kotak Securities initiation, target ₹310 vs about ₹282; revenue CAGR about 31%; risk is concentration on Meesho (client). "When Meesho moves, watch Shadowfax."
10. Promoter bought 2.69 lakh shares in the open market at about 138.5, near the IPO price of about 140, within a week of listing (name unclear); watch, green.
11. Sapphire Foods: two Tamil Nadu GST show-cause notices, ₹516 cr and ₹21 cr; marked red.

B. Rules
- R11.1 — Weekly bullish engulfing → buy above the pattern high
  - Type: swing | Market: Indian stocks | Timeframe: weekly
  - Entry: above 1,300 | Stop: 1,290 (very tight, < 1%) | Exit: number not given
  - Data needed: weekly OHLC | Testable: yes | Clarity: medium
- R11.2 — Promoter open-market buying near the IPO price soon after listing → positive
  - Type: swing/positional | Market: recent IPOs | Timeframe: weeks
  - Entry: after a promoter buys within about 1 week of listing at ≤ the issue price | Stop/Exit: number not given
  - Data needed: insider/SAST disclosures, IPO prices | Testable: yes | Clarity: medium
- R11.3 — Avoid IPOs whose listing-day high is below the issue price
  - Type: investing (filter) | Market: IPOs | Entry: avoid if the listing-day high < issue price (470 < 519 in the example)
  - Testable: yes | Claim: these keep falling | Clarity: high
- R11.4 — Correlated client-supplier trading (Meesho → Shadowfax)
  - Type: other | Entry: trade Shadowfax in the direction of a big Meesho move | Testable: yes | Clarity: medium

C. Forecasts to track (date not given; about Dec 2026)
- Hindalco ₹1,240 (CLSA); EBITDA doubles in 5 years; net debt/EBITDA peaks Q4 FY27.
- Shadowfax ₹310 (Kotak). Unnamed stock ₹1,700.

D. Comment: R11.2 and R11.3 are useful IPO-specific filters that can be tested on NSE IPO data. Most other items are news-flow "green/red" marks.

---

### Video 12: Is India's Stock Market a Bubble About to Burst? | Bloomberg Originals | evLeG59X3HY
Useful: PARTLY (valuation claims)

A. Key points
1. Individuals plus mutual funds own about 18% of Indian equities, more than foreign investors for the first time since 2006.
2. Nifty fell about 16% from its September top.
3. Indian market cap reached a record 140% of GDP last year vs a 12-year average of 86%.
4. A SEBI report found 93% of F&O individual traders lost money.

B. Rules
- R12.1 — Market-cap-to-GDP valuation gauge
  - Type: investing/macro | Market: India | Timeframe: years
  - Entry: reduce equity exposure when market cap/GDP is far above its 12-year average (140% vs 86%); add when near or below the average
  - Data needed: total market cap, nominal GDP | Testable: yes (few data points) | Claim: a bubble risk at 140% | Clarity: medium

C. Forecasts to track: none explicit (video date not given; probably early 2025, from the "16% from the September top" context).

D. Comment: The video gives one useful long-term valuation metric with a clear average (86%). Everything else is background.

---

### Video 13: Nifty Intraday Expiry Option Selling Strategy with Rule Based Adjustments | Option Seekho Academy | g9_9-tzpMXk
Useful: YES

A. Key points
1. Trade only on Nifty weekly expiry day (Tuesday) at 10:00 AM. The concept also works on Sensex and Bank Nifty expiries.
2. Sell 1 lot ATM CE and 1 lot ATM PE (weekly expiry).
3. Put a 30% stop on each leg.
4. When a leg's stop hits, sell 1 new lot of the same option type 100 points further OTM (from the current spot), again with a 30% stop.
5. Repeat until 2:00 PM, as many times as needed. After 2:00 PM, close everything once a comfortable profit is available (the examples close at about 3:00–3:15 PM).
6. Overall stop: exit everything if the loss reaches 4% (base not stated; presumably capital).
7. Backtest examples (claims): 23 Nov at 10 AM, spot about 25,650; puts were stopped repeatedly (25,450 → 25,350 → 25,300); at 3:15 PM about +0.8% profit on a day Nifty fell about 500 points. 17 Nov expiry: calls were rolled up (25,500 etc.) and the trade was in profit by about 1:15–2:00 PM.
8. In one place the speaker says "buy 1 lot put" instead of sell (slip; transcript may be wrong). 23 Nov 2026 is a Monday, not a Tuesday, so the backtest date or year may be wrong.

B. Rules
- R13.1 — 10 AM ATM short straddle with 30% per-leg stops and 100-point OTM re-entries
  - Type: options (intraday, expiry day) | Market: Nifty (also Sensex, Bank Nifty) | Timeframe: expiry day 10:00–15:15
  - Entry: 10:00 AM sell 1 ATM CE + 1 ATM PE
  - Stop: each leg 30% above its sell price. On a hit, sell 1 lot of the same type 100 points OTM from the current spot with a new 30% stop. No new entries after 2:00 PM. Overall stop: 4% loss (base not given).
  - Exit: after 2:00 PM, when profitable; by about 3:00–3:15 PM
  - Data needed: 1-min Nifty option chain data on expiry days
  - Testable: yes | Claim: profitable even on a 500-point trend day (+0.8%) | Clarity: high
  - Weakness: the number of re-entries is unlimited, so on strong trend days the losses on one side can pile up. Re-entries are on the losing side, so the position becomes directional against the trend.

C. Forecasts to track: none.

D. Comment: This is a precise, fully codeable rule set and one of the most testable items in the bundle. The examples are only 2 cherry-picked days; it needs a full-year backtest including gap and trend days.

---

### Video 14: Secrets of Options Selling | Mitesh Patel's Trading Journey | REVEALED | Voice of Traders by Spider Software | he7eeAeSPco
Useful: PARTLY

A. Key points
1. With small capital (₹2–5 lakh), sell far OTM options where the probability is high; build capital slowly; later move to a multi-stock futures portfolio.
2. For futures, diversify across about 20 stocks with 1 lot each, which needs about ₹25–50 lakh. If 15 of 20 work, they cover the 5 losers. With ₹3–5 lakh you can only trade 2 stocks, which he calls gambling.
3. Entry/stop distance: if price has jumped 10% from the reversal level X to Y, entering at Y with the stop at X means 10% risk, or about 50% at 5x leverage. Wait for a retracement so the entry-stop gap is small.
4. With a 50% win rate, reward per unit of risk must exceed 1, "3 for 1" being mentioned. (Generic, but with numbers.)
5. A 2% monthly return is a realistic target (₹10,000 on ₹5 lakh).
6. He stopped expiry-day trading around 2022 (it worked in 2018–2021). Claims: on expiry days ₹1 options go to ₹100; Bankex ₹1→₹500; Sensex ₹15→₹800. In 2–3 recent expiries a Nifty ₹1 option went to ₹50 in 5 minutes after 3:00 PM, and a 30-paise option went to ₹18 in 3 minutes.
7. SEBI: 93% of traders lose (claim). Doesn't believe in astro trading.

B. Rules
- R14.1 — Small-capital option selling: far OTM only
  - Type: options | Market: index/stock options | Timeframe: positional (weekly/monthly)
  - Entry: sell far OTM (distance not given) | Stop: number not given | Exit: number not given
  - Testable: partly | Claim: higher probability | Clarity: low
- R14.2 — Diversified futures: 20 stocks × 1 lot, ₹25–50 lakh capital
  - Type: futures | Market: stock futures | Timeframe: positional
  - Entry: spread across about 20 stocks; never 1–2 stocks | Stop: number not given
  - Testable: yes (portfolio simulation) | Claim: 15 of 20 winning covers the losers | Clarity: medium
- R14.3 — Entry-stop distance filter
  - Type: swing (any) | Market: futures/stocks | Entry: only when (entry − stop)/entry is small; if ≥ 10%, wait for a retracement
  - Testable: yes | Clarity: medium
- R14.4 — Avoid buying or holding short options into the last 30 minutes of expiry
  - Type: options | Market: Nifty, Sensex, Bankex expiries | Timeframe: after 3:00 PM on expiry
  - Entry: avoid naked short OTM options after 3:00 PM without a stop
  - Testable: yes | Claim: ₹1 → ₹50 within 5 minutes; 30 paise → ₹18 within 3 minutes | Clarity: medium

C. Forecasts to track: none.

D. Comment: The gamma-spike claims on expiry afternoons (R14.4) are worth verifying with tick data; they directly affect R13.1. Most of the rest is position-sizing philosophy.

---

### Video 15: Option Buying & Selling में छोटा Profit कब और कैसे Book करें? | Complete Rules | Trading Secrets | iwuTZVVr4K0
Useful: YES (transcript cut)

A. Key points
1. SEBI study (Aug 2026): in FY25-26 about 87.7% of individual traders lost money; about 92% of total losses came from options; 97% mostly bought options (claim).
2. Current expiry calendar: Nifty weekly on Tuesday (NSE), Sensex weekly on Thursday (BSE), Bank Nifty monthly only. Nifty lot = 65.
3. Example of theta: buy an ATM CE at ₹120; Nifty +30 points in 10 minutes takes it to about ₹135 (delta 0.5); Nifty then stalls 25 minutes and the premium falls to ₹110, turning +₹1,000 into −₹650.
4. The fastest, cleanest money for option buyers comes in the first 5–15 minutes of a breakout or breakdown (delta + gamma) (claim).
5. Scale-out rule: with 2 lots (130 units) of a 25,200 CE bought at ₹100, Nifty +40 points in 10 minutes takes it to ₹122. Book lot 1 at ₹122 (+₹1,430) and move lot 2's stop to cost (₹100). With 1 lot, exit fully at the next resistance or at +15–20%.
6. Time stop: if there is no strong move within 15–20 minutes, or within 3–4 five-minute candles, exit at a small profit or at cost. Example: entered at ₹120, rose to ₹130, then stalled at ₹123 in 20 minutes with the price stop at ₹105; exit at 123 (+₹3 × 65 = ₹195; heard "₹193"; transcript may be wrong).
7. Expiry day: after 12:00 noon the premium decays ₹5–10 every 10 minutes vs about ₹5 an hour normally (claim). Halve the time stop to 5–8 minutes.
8. Strike: buy ATM or 1 strike ITM; avoid ₹10–20 OTM options with delta < 0.2. Example: OTM 25,200 CE at ₹16 (delta 0.16) vs ITM 24,900 CE at ₹130 (delta 0.7). Nifty +25 points: OTM goes to ₹20 then ₹12; ITM goes to ₹148, booked for +₹1,170.
9. Events/IV: on an RBI-day with VIX about 22, an ATM call costs ₹160 instead of ₹120; after the event IV crush means +35 points takes it only to ₹162, then ₹150. Rule: when India VIX > 18 or IV is high from an event, avoid buying or book 5–10% on the first spike, or use a spread (sell an OTM option against it). When VIX is around 12, book 10–15% quickly.
10. Option selling: don't chase the last 30–40% of premium. Example: sell a 25,300 CE at ₹40 and a 24,700 PE at ₹40 on Friday morning (spot 25,000); by Monday afternoon it is down to ₹18 + ₹14 = ₹32, 60% of the maximum captured (₹3,120). Book it. If Nifty falls 200 points on news at 2:00 PM Monday, the put goes to ₹75 and the call to ₹6, a total of ₹81, so the profit turns into a loss.

B. Rules
- R15.1 — Option buying time stop
  - Type: options (intraday) | Market: Nifty options | Timeframe: 5-min
  - Entry: any buy signal (breakout) | Stop: exit if no favourable move within 15–20 minutes or 3–4 five-minute candles (5–8 minutes on expiry day)
  - Exit: small profit or cost | Data needed: 1-min option prices | Testable: yes | Claim: avoids theta losses | Clarity: high
- R15.2 — Two-lot scale-out
  - Type: options | Market: Nifty | Entry: 2 lots on a breakout | Stop: original price stop, then cost after the first booking
  - Exit: lot 1 at about +22% premium (or the next resistance); lot 2 trailed from cost. With 1 lot, exit at +15–20% or at resistance.
  - Testable: yes | Clarity: high
- R15.3 — Strike selection: ATM or 1 ITM; never delta < 0.2 OTM
  - Type: options | Market: Nifty | Entry: delta 0.5–0.7 strikes
  - Testable: yes | Claim: ITM keeps profits under theta | Clarity: high
- R15.4 — VIX-based profit booking for option buyers
  - Type: options | Market: Nifty | Conditions: India VIX > 18 or an event day → avoid buying, or book +5–10% on the first spike, or use a debit spread; VIX ≈ 12 → book +10–15%
  - Data needed: India VIX, option prices | Testable: yes | Clarity: high
- R15.5 — Option sellers: book at 60–70% of premium captured
  - Type: options | Market: Nifty strangles | Timeframe: Friday → Tuesday expiry
  - Entry: sell an OTM strangle about ±300 points (±1.2%) at about ₹40 each on Friday morning | Exit: when 60–70% of the total premium has decayed (₹80 → ₹32 or lower) | Stop: number not given
  - Testable: yes | Claim: the last 30–40% causes the biggest losses | Clarity: high
- R15.6 — Trade only in the first 5–15 minutes after a breakout
  - Type: options | Entry: within 5–15 minutes of a breakout or breakdown | Testable: yes | Claim: fastest, cleanest gains | Clarity: medium

C. Forecasts to track: none.

D. Comment: This is a strong set of concrete, numeric option-management rules (time stop, delta floor, VIX thresholds of 18/12, 60–70% early profit-taking), all testable with option-chain history. The "research says" claims are not sourced.

---

### Video 16: RBI's BIG Banking Move! Why FIIs Bought & DIIs Sold Bank Stocks? | The N Show | Neeraj Bajpai | j8qnGwESejA
Useful: PARTLY

A. Key points
1. RBI hiked rates by 50 bp (date about early Dec 2026). The G-sec yield rose 2 bp to 7.3%; Bank Nifty opened negative, then reacted.
2. Global active funds pulled about $40 bn from AI-heavy markets (Taiwan, South Korea); India got 40% and the US 60%. After 10 months and about ₹3 lakh cr of selling, India became an attractive entry.
3. FII flows in November: about $17–18 bn ($16.5 bn equity, $1 bn debt), of which about $1.5–2 bn was passive (MSCI weight increase).
4. Claimed: Nifty rose "only 13%" (month or period unclear; transcript may be wrong) despite these inflows, because DIIs sold. FIIs earned about 13.5% + 2.5% rupee appreciation ≈ 16% in a month (claim).
5. Allocation of FII inflows: 53% financials; 20% consumption plus autos; 12% telecom plus selective IT; some healthcare in the second half of November.
6. India's valuation premium is 152% vs a long-term average of 66%, so "we are not cheap". Large-cap trailing P/E is still 21.
7. Crude fell 18% in a month; asks whether Brent can fall another 18% from $90.
8. Rupee: it neared 92; RBI told OMCs to take only 50% of their dollars from RBI, removing support so the rupee depreciates slightly (to protect exporters below 92–92.50).
9. Fed: 95% probability of 25 bp in December, possibly another 25 bp in January.
10. Bank changes: SLR change frees about 18% more lendable resources; better asset-liability matching. Credit growth 19% vs deposit growth 16.5% (a 3% gap). GFCF 35.4% of GDP. A unified route for FPI investment in corporate debt; NRI/OCI without limit.
11. DIIs sold about $6 bn of banks this month (possibly due to MF redemption pressure; AMFI data due on the 10th–11th).
12. Forecast: December is positive for FII flows but less than November; banks lead; FIIs restart a "second round" in January.

B. Rules
- R16.1 — Follow FII sector allocation (banks/financials) when FIIs return after a long selling streak
  - Type: positional/macro | Market: Bank Nifty, financials | Timeframe: 1–3 months
  - Entry: after ≥ 10 months of FII selling, the first month of big inflows (> $10 bn), overweight the sector getting > 50% of the flows
  - Exit: number not given | Data needed: NSDL FPI sector-wise fortnightly data
  - Testable: yes | Claim: banking is the long-term FII call | Clarity: medium
- R16.2 — Credit growth > deposit growth by about 3% plus a regulatory liquidity release (SLR/CRR) → positive for bank margins
  - Type: investing | Market: banks | Timeframe: quarters
  - Entry: after RBI liquidity-freeing measures while the credit-deposit gap is ≥ 3%
  - Testable: partly | Clarity: medium
- R16.3 — Valuation-premium check: India premium vs EM (152% vs 66% average) → limits upside
  - Type: macro | Market: Nifty | Testable: yes | Clarity: medium

C. Forecasts to track (about early Dec 2026)
- December FII flows positive but smaller than November's; FIIs restart in January with new allocations.
- Banks lead the market.
- Fed +25 bp in December (95%), possibly +25 bp in January.
- The rupee's 2.5% monthly gain will not repeat; RBI will resist moves below about 92–92.50.

D. Comment: The flow-allocation data (53% to financials) is a concrete basis for a "follow the FII sector" rule. The "Nifty +13% in a month" claim looks doubtful and should be checked against data.

---

### Video 17: Share Market Crash: बाजार में क्यों आई तेज गिरावट? 2 वजहें जान लें | Anil Singhvi | Zee Business | kniHWSLnG9g
Useful: PARTLY

A. Key points
1. Fall due to (a) Dow futures −350 and Nasdaq futures −175 during the session; (b) Bank Nifty weak despite HDFC Bank +1.5%.
2. India VIX +5–6%. The previous day VIX closed above its 50-DMA for the first time in a long while.
3. IT cushioned the fall (IT index up 4–5% in the morning). Without IT, Nifty would have reached 23,000 (the 23,150–23,175 range was mentioned, heard "2375 2315").
4. Friday's low of 23,231 is the important level; the big support is 23,125–23,231.
5. Expiry-day OI: the 23,300 PE has the highest put OI (2.6 crore shares). If Nifty trades below the highest put-OI strike before 2:00 PM, the risk of long unwinding rises.
6. PCR: all-series 0.668 (close to oversold); weekly-expiry PCR 0.59. Another strike (likely the call side) has the highest OI, 4.2 crore shares. An expiry above 23,400 is positive.
7. Trade (partly garbled): stop "700" (transcript may be wrong; perhaps 23,170); targets 23,325, 23,400–23,450, final 23,500.
8. Bank Nifty support 55,700–56,000 (Friday's low; first said "57,500", corrected).
9. Exit longs if Nifty closes below 23,200 and Bank Nifty below 56,000 (heard "5600").

B. Rules
- R17.1 — Expiry-day highest-put-OI break before 2 PM → long unwinding risk
  - Type: options/intraday | Market: Nifty | Timeframe: expiry day before 14:00
  - Entry: avoid longs, or short, if spot trades below the highest-put-OI strike before 2:00 PM
  - Stop: number not given | Exit: number not given
  - Data needed: intraday OI by strike, spot | Testable: yes | Claim: long unwinding follows | Clarity: medium
- R17.2 — PCR extreme low = oversold (contrarian)
  - Type: options/swing | Market: Nifty | Timeframe: daily
  - Entry: consider longs when the all-series PCR is ≤ about 0.67 (weekly ≤ about 0.6) at support
  - Stop: close below 23,200 | Exit: 23,325 → 23,400–23,450 → 23,500
  - Data needed: daily PCR history | Testable: yes | Claim: 0.668 is close to oversold | Clarity: medium
- R17.3 — India VIX close above its 50-DMA → risk-off warning
  - Type: filter | Market: Nifty | Timeframe: daily
  - Entry: reduce longs after a VIX close above its 50-DMA | Testable: yes | Claim: precedes declines | Clarity: high
- R17.4 — Closing-basis exit for longs
  - Type: positional | Market: Nifty, Bank Nifty | Stop: Nifty close < 23,200 and Bank Nifty close < 56,000 → exit all longs
  - Testable: yes | Clarity: high
- R17.5 — Expiry settling above the max-call-OI strike (23,400) is positive
  - Type: options | Testable: yes | Claim: positive for the next session | Clarity: medium

C. Forecasts to track (date not given; a weekly expiry day while Nifty was about 23,200–23,400)
- Support 23,125–23,231; targets 23,325, 23,400–23,450, 23,500.
- Bank Nifty support 55,700–56,000.

D. Comment: The PCR thresholds (0.668 / 0.59), the VIX-above-50DMA filter and the "below max put OI before 2 PM" rule are concrete and backtestable. The trade's stop number is garbled.

---

## 1. Top 10 most promising rules
1. R13.1 — 10 AM ATM straddle, 30% per-leg stop, re-sell 100 points OTM until 2 PM, overall 4% stop. Fully specified and codeable on expiry-day data.
2. R1.1 + R1.2 — Combined-premium VWAP short with a 5–10 minute persistence filter and a gap filter. A specific, unusual entry/exit logic with backtest claims.
3. R8.1 — Triple-timeframe range breakout (monthly 6-month range, weekly 4-week range, daily strong candle after 8 days). Precise and scannable across NSE stocks.
4. R15.5 — Option sellers exit after 60–70% of the premium is captured. A simple, testable improvement for any strangle system.
5. R15.1 + R15.3 — Option-buyer time stop (15–20 minutes / 3–4 candles; 5–8 minutes on expiry) plus delta ≥ 0.5 strikes. Concrete numbers that are easy to test.
6. R15.4 — VIX thresholds (> 18 avoid or quick 5–10%; ≈ 12 book 10–15%). Turns IV regimes into an exit policy.
7. R17.2 + R17.3 — PCR ≤ 0.67 contrarian long and VIX close above its 50-DMA as risk-off. Daily public data, clear thresholds.
8. R17.1 — Spot below the highest put-OI strike before 2 PM on expiry → long unwinding. A specific intraday OI rule.
9. R2.1 — MSCI rebalance close-flow trade. Known flows ($2 bn, $630 mn, etc.) and fixed event dates make it a clean event study.
10. R5.1 — "Open = Low and close near high" next-day buy with about 1.5% stop / 2.4–4% targets. A mechanical candle rule for all F&O stocks.

## 2. CSV

```csv
packet,video_id,title,rule,type,market,timeframe,entry,stop,exit,conditions,data_needed,testable,claim,clarity
Packet_2026-12-08_06,26dtrYiDqU4,"Trading Nifty & Bank Nifty Options using STRADDLE VWAP | Options Trading Strategy","R1.1 Sell straddle/strangle when combined premium stays below its VWAP 5-10 min",options,"Nifty, Bank Nifty options","1-min/5-min intraday","combined premium below its VWAP continuously 5-10 min","combined premium sustains above VWAP (minutes not given)","same as stop or EOD (time not given)","2 to 6 legs; strikes not specified","1-min option prices, combined-premium VWAP",yes,"backtest profitable",high
Packet_2026-12-08_06,26dtrYiDqU4,"Trading Nifty & Bank Nifty Options using STRADDLE VWAP | Options Trading Strategy","R1.2 Non-expiry days: skip if gap between combined premium and VWAP too large",options,"Nifty, Bank Nifty options",intraday,"only if gap <= threshold (5% is Gemini example)","as R1.1","as R1.1","non-expiry days","1-min option prices, VWAP",yes,"large gap increases loss risk",medium
Packet_2026-12-08_06,26dtrYiDqU4,"Trading Nifty & Bank Nifty Options using STRADDLE VWAP | Options Trading Strategy","R1.3 Expiry day: ignore gap filter even with 200+ point gap",options,"index options on expiry",intraday,"VWAP breakdown short regardless of gap","as R1.1","as R1.1","video used Thursday expiry; remap to Tue Nifty / Thu Sensex","1-min option prices",yes,"profitable even with 200+ point gap",medium
Packet_2026-12-08_06,26dtrYiDqU4,"Trading Nifty & Bank Nifty Options using STRADDLE VWAP | Options Trading Strategy","R1.4 Avoid Indian metal longs when US economy weak",macro,"Nifty Metal stocks",positional,"no longs while US weak (definition not given)","not given","not given","US weakness undefined","US macro data, Nifty Metal",partly,"Indian metals linked to US economy",low
Packet_2026-12-08_06,AL-7am5tsUY,"Top 20 Stocks Picks LIVE | Stock Market | Top 20 Stocks | Business News | Anuj Singhal | CNBC Awaaz","R2.1 MSCI rebalance: hold inclusion candidates into rebalance-day close",other,"Indian large caps","day before implementation, close","inclusion candidates before close (timing not given)","number not given","at/after rebalance close","India weight 11.5% to 11.7%; ~$2 bn passive; Nuvama $630 mn; Adani Green $350 mn; Meesho $307 mn","MSCI dates, broker flow estimates, closing prices",yes,"~$2 bn passive inflow at close",medium
Packet_2026-12-08_06,AL-7am5tsUY,"Top 20 Stocks Picks LIVE | Stock Market | Top 20 Stocks | Business News | Anuj Singhal | CNBC Awaaz","R2.2 Avoid stocks after non-mandatory promoter stake sale",investing,Indian stocks,long term,"avoid/reduce after promoter sale","n/a","number not given","example fell 325 to below 270","shareholding pattern, bulk/block deals",yes,"premium valuation slow to return",medium
Packet_2026-12-08_06,AL-7am5tsUY,"Top 20 Stocks Picks LIVE | Stock Market | Top 20 Stocks | Business News | Anuj Singhal | CNBC Awaaz","R2.3 Textile stock with debt/equity <=0.7 plus Zara/H&M supply-shift theme",investing,textile stocks,long term,"D/E <=0.7 plus theme","not given","not given","stock name not given","balance sheets",partly,none,low
Packet_2026-12-08_06,AL6qA1IXYH8,"First Trade 7th October 2026: Zee Business Live | Share Market Live Updates | Stock Market News","R3.1 RBI hike day: long banks, avoid autos/FMCG/metals",macro,"Nifty sectors","event day","on RBI hike announcement","not given","not given","repo +25 bp to 5.5%; first hike in 44 months","RBI dates, sector index returns",yes,"banks up, autos/FMCG/metals down on hike day",medium
Packet_2026-12-08_06,AL6qA1IXYH8,"First Trade 7th October 2026: Zee Business Live | Share Market Live Updates | Stock Market News","R3.2 Silver dip buy near $60 (MCX 2,24,000)",futures,"COMEX/MCX silver",short term,"~$60 or MCX 2,24,000","$58 or MCX 2,22,000","MCX 2,28,500 ($ target not given)","pullback on bond yields; MCX numbers may be wrong","silver futures prices",yes,none,medium
Packet_2026-12-08_06,AL6qA1IXYH8,"First Trade 7th October 2026: Zee Business Live | Share Market Live Updates | Stock Market News","R3.3 Long-term buy silver when ~30% below all-time high",investing,silver,long term,"price <=70% of ATH","not given","not given","speaker removed 20% speculation from high","silver price history",yes,"good value at that level",medium
Packet_2026-12-08_06,AN5wTXopBDQ,"Bazaar Agle Hafte | Next Week's Market Outlook: What You Need to Know with Anil Singhvi","R4.1 After >=8 down weeks, weekly close above triple bottom and 200-week EMA = bottom",positional,Nifty,weekly,"weekly close above 22,600-22,700 and 200W EMA","below triple bottom (number not given)","23,300-23,400 first","Nifty closed 23,150; support 22,900","Nifty weekly OHLC, 200W EMA",yes,"market has bottomed",medium
Packet_2026-12-08_06,AN5wTXopBDQ,"Bazaar Agle Hafte | Next Week's Market Outlook: What You Need to Know with Anil Singhvi","R4.2 Smallcap 100 support at 100-DEMA",positional,Nifty Smallcap 100,daily,"at 100-DEMA (19,180) after fall from 20,000","not given","not given","none","Smallcap 100 daily, EMA",yes,none,medium
Packet_2026-12-08_06,AN5wTXopBDQ,"Bazaar Agle Hafte | Next Week's Market Outlook: What You Need to Know with Anil Singhvi","R4.3 IT value screen: P/E 14-15, EV/EBITDA <10, div yield ~2.5%, 3y profit CAGR ~34% (Zensar)",investing,"Indian IT mid caps",long term,"when screen met","not given","590-630 in example","strong promoter group (RPG)","fundamentals",yes,none,high
Packet_2026-12-08_06,AN5wTXopBDQ,"Bazaar Agle Hafte | Next Week's Market Outlook: What You Need to Know with Anil Singhvi","R4.4 Positional calls: Sky Gold (name uncertain) / DDEV Plastiks / EIH Associated Hotels",swing,Indian cash stocks,"weeks","Sky Gold not given; DDEV ~265; EIH Assoc 293","Sky Gold 320; DDEV 254; EIH Assoc 285","Sky Gold 370-380; DDEV 290-295; EIH Assoc 310-320","names from captions","daily OHLC",yes,none,high
Packet_2026-12-08_06,AN5wTXopBDQ,"Bazaar Agle Hafte | Next Week's Market Outlook: What You Need to Know with Anil Singhvi","R4.5 Buy near 200-DEMA support after news (BSE example)",swing,Indian stocks,daily,"at 200-DEMA","not given","not given","none","daily OHLC, EMA",yes,none,low
Packet_2026-12-08_06,ESk0Bye5v-c,"First Trade 2nd December 2026: Zee Business Live | Share Market Live Updates | Stock Market News","R5.1 Open=Low day closing near high, buy next day (Marico, name uncertain)",swing,Indian cash stocks,daily,"~942 next day","928","T1 965, T2 980","open equals low; close near day high","daily OHLC",yes,none,high
Packet_2026-12-08_06,ESk0Bye5v-c,"First Trade 2nd December 2026: Zee Business Live | Share Market Live Updates | Stock Market News","R5.2 Late-session breakout close, buy next day (Biocon, name uncertain)",swing,Indian cash stocks,daily,~372,359,"390 / 405","breakout near close","daily and intraday OHLC",yes,none,medium
Packet_2026-12-08_06,ESk0Bye5v-c,"First Trade 2nd December 2026: Zee Business Live | Share Market Live Updates | Stock Market News","R5.3 Paytm fresh buy only above 1830 resistance",swing,Indian cash stock,daily,"above 1830","not given","not given","resistance 1825-1830; block deal day","daily OHLC",partly,none,medium
Packet_2026-12-08_06,ESk0Bye5v-c,"First Trade 2nd December 2026: Zee Business Live | Share Market Live Updates | Stock Market News","R5.4 No long until lost support reclaimed on close (Hero MotoCorp 5,500)",swing,Indian cash stock,daily,"close above 5,500","n/a","n/a","closed below 5,500 support","daily OHLC",yes,none,high
Packet_2026-12-08_06,ESk0Bye5v-c,"First Trade 2nd December 2026: Zee Business Live | Share Market Live Updates | Stock Market News","R5.5 MCX crude buy on dips after break of 7,910",futures,MCX crude,daily,"dips above 7,910","below 7,600 (inferred)","8,100-8,200","7,600 support held; Gulf conflict","MCX crude daily",yes,none,medium
Packet_2026-12-08_06,ESk0Bye5v-c,"First Trade 2nd December 2026: Zee Business Live | Share Market Live Updates | Stock Market News","R5.6 Gap-down day S/R bands (Nifty 25,600-25,735 / 25,950-26,075; BN 63,475-63,700 / 64,500-64,775)",intraday,"Nifty, Bank Nifty",intraday,"buy at support band","below band (number not given)","at resistance band","GIFT Nifty -200","intraday OHLC, daily levels",yes,none,high
Packet_2026-12-08_06,MhIwiK9TY-4,"1 crore Live Option trade by @PRSundar64 Sell options to make money - Special strategy with 0 Risk","R7.1 Long future + buy put ~7% OTM funded by selling 3 calls ~23% OTM, capital in FD",futures,Nifty,"6-12 months","long 1 future (17,000), buy 17,000 PE ~1,400, sell 3x 21,000 CE ~500","put is hedge; no stop","expiry/roll; adjust above 21,000","1:3 call ratio leaves 2 naked calls (unlimited upside risk)","long-dated option prices, FD rates",yes,"zero risk; 30-40% return likely",medium
Packet_2026-12-08_06,MhIwiK9TY-4,"1 crore Live Option trade by @PRSundar64 Sell options to make money - Special strategy with 0 Risk","R7.2 Buy Nifty the year after a large annual fall",investing,Nifty,1 year,"start of year after a down year","not given","after 1 year","examples 2008 and 2020","Nifty annual returns",yes,"following year gives good returns",medium
Packet_2026-12-08_06,NMMQfXIAvI0,"First Trade 7th July 2026 : Zee Business Live | Share Market Live Updates | Stock Market News","R8.1 Triple-timeframe range breakout: monthly 6-month range + weekly 4-week range + daily strong candle after 8 days",swing,Indian cash stocks,"monthly/weekly/daily","AB Capital ~400 (heard 40); Apollo ~8,880 (heard 888)","AB Capital 395 (also said 390); Apollo 8,600","AB Capital 440; Apollo 9,500","higher-low weekly structure","multi-timeframe OHLC",yes,"new life highs possible",high
Packet_2026-12-08_06,NMMQfXIAvI0,"First Trade 7th July 2026 : Zee Business Live | Share Market Live Updates | Stock Market News","R8.2 Expiry-day buy on dips in confirmed uptrend (Nifty 24,275-24,375; BN 57,800-58,000)",intraday,"Nifty, Bank Nifty",expiry day,"at support band","below band (number not given)","Nifty 24,500-24,600; BN 58,500-58,700","FII+DII net buyers; 24,200 breakout confirmed","intraday OHLC, FII/DII data",yes,none,high
Packet_2026-12-08_06,NMMQfXIAvI0,"First Trade 7th July 2026 : Zee Business Live | Share Market Live Updates | Stock Market News","R8.3 Weekly strong bullish candle after 3-4 month consolidation, above short-term MA (Titan)",positional,Indian large caps,weekly,"weekly bullish candle","4,000","4,500-4,600 then 4,600-4,800","holding gains during consolidation","weekly OHLC, MA",yes,"new life highs",medium
Packet_2026-12-08_06,NMMQfXIAvI0,"First Trade 7th July 2026 : Zee Business Live | Share Market Live Updates | Stock Market News","R8.4 FII and DII both net buyers, next-day bullish bias",macro,Nifty,next day,"buy dips next day","not given","not given","FII Rs 3,234 cr and DII Rs 3,791 cr example","FII/DII daily data",yes,"bullish signal",medium
Packet_2026-12-08_06,aytPDk40TDs,"Why Silver Fell Despite a Shortage","R9.1 Silver bearish while real yield (10y TIPS) and broad USD rise",macro,silver,months,"avoid longs/short while TIPS yield up and USD up >5%","not given","not given","TIPS 1.89% to 2.73%; deficit only ~3% of demand","FRED TIPS, broad dollar, silver",yes,"macro outweighs deficit",medium
Packet_2026-12-08_06,aytPDk40TDs,"Why Silver Fell Despite a Shortage","R9.2 CME margin hike, near-term silver weakness",futures,COMEX silver,days,"short/avoid after margin increase","not given","not given","margin 8% to 9% on 24 Nov","CME margin history, silver prices",yes,"higher margins pressure price",medium
Packet_2026-12-08_06,cE0pLK6r8V4,"Silver Price Prediction 2027: Silver Crashed 66% | Can Silver Reach $100 Again?","R10.1 Silver to $80-100 only if investment, physical tightness and financial conditions improve",macro,silver,2027,"when conditions met (no thresholds)","not given","$80-100","peak $121.65; -66%; +145% needed for $100","silver price, ETF/physical data",partly,"$80-100+ possible",low
Packet_2026-12-08_06,c_VfYQiTN8Y,"Top 20 Stocks Picks LIVE | Stock Market | Top 20 Stocks | Business News | Anuj Singhal | CNBC Awaaz","R11.1 Weekly bullish engulfing, buy above 1,300",swing,Indian stocks,weekly,"above 1,300",1290,"number not given","stock name not given","weekly OHLC",yes,none,medium
Packet_2026-12-08_06,c_VfYQiTN8Y,"Top 20 Stocks Picks LIVE | Stock Market | Top 20 Stocks | Business News | Anuj Singhal | CNBC Awaaz","R11.2 Promoter open-market buying near IPO price within a week of listing, positive",swing,recent IPOs,weeks,"after promoter buy at <= issue price (2.69 lakh shares at ~138.5 vs ~140)","not given","not given","stock name unclear","SAST/insider disclosures, IPO data",yes,none,medium
Packet_2026-12-08_06,c_VfYQiTN8Y,"Top 20 Stocks Picks LIVE | Stock Market | Top 20 Stocks | Business News | Anuj Singhal | CNBC Awaaz","R11.3 Avoid IPO whose listing-day high is below issue price",investing,IPOs,months,"avoid if listing-day high < issue (470 vs 519)","n/a","n/a","none","IPO listing data",yes,"keeps falling",high
Packet_2026-12-08_06,c_VfYQiTN8Y,"Top 20 Stocks Picks LIVE | Stock Market | Top 20 Stocks | Business News | Anuj Singhal | CNBC Awaaz","R11.4 Trade supplier (Shadowfax) in direction of big client move (Meesho)",other,Indian stocks,daily,"follow Meesho big move","not given","not given","Kotak target 310 vs 282; revenue CAGR ~31%","daily prices of both",yes,"Shadowfax follows Meesho",medium
Packet_2026-12-08_06,evLeG59X3HY,"Is India's Stock Market a Bubble About to Burst?","R12.1 Market cap/GDP far above 12-year average, reduce equity",investing,India equities,years,"reduce when mcap/GDP >> 86% average (140% record)","n/a","add back near average","households+MFs own ~18%; Nifty -16% from Sept top","market cap, nominal GDP",yes,"bubble risk at 140%",medium
Packet_2026-12-08_06,g9_9-tzpMXk,"Nifty Intraday Expiry Option Selling Strategy with Rule Based Adjustments","R13.1 Expiry 10 AM ATM straddle; 30% SL per leg; on hit re-sell same type 100 pts OTM; repeat till 2 PM; overall 4% SL",options,"Nifty (also Sensex, Bank Nifty)","expiry day 10:00-15:15","10:00 sell 1 ATM CE + 1 ATM PE","30% per leg; overall 4% loss (base not given)","after 2 PM when profitable; by ~3:00-3:15 PM","weekly expiry (Tuesday); unlimited re-entries until 2 PM","1-min option chain data",yes,"+0.8% even on 500-point fall day",high
Packet_2026-12-08_06,he7eeAeSPco,"Secrets of Options Selling | Mitesh Patel's Trading Journey | REVEALED","R14.1 Small capital: sell only far OTM options",options,index/stock options,positional,"sell far OTM (distance not given)","not given","not given","capital Rs 2-5 lakh","option chain",partly,"higher probability",low
Packet_2026-12-08_06,he7eeAeSPco,"Secrets of Options Selling | Mitesh Patel's Trading Journey | REVEALED","R14.2 Futures portfolio of ~20 stocks x 1 lot needs Rs 25-50 lakh",futures,stock futures,positional,"spread across ~20 stocks","not given","not given","never 1-2 stocks","stock futures data",yes,"15 of 20 winners cover losers",medium
Packet_2026-12-08_06,he7eeAeSPco,"Secrets of Options Selling | Mitesh Patel's Trading Journey | REVEALED","R14.3 Skip entry when entry-stop gap >=10%; wait for retracement",swing,"futures, stocks",any,"only when entry-stop distance small","at reversal level X","not given","10% gap x 5 leverage = 50% risk","OHLC",yes,none,medium
Packet_2026-12-08_06,he7eeAeSPco,"Secrets of Options Selling | Mitesh Patel's Trading Journey | REVEALED","R14.4 Avoid naked short OTM options after 3 PM on expiry",options,"Nifty, Sensex, Bankex expiries","after 3:00 PM expiry","avoid","n/a","n/a","no-stop positions","tick-level option data",yes,"Rs 1 to Rs 50 in 5 min; 30 paise to Rs 18 in 3 min",medium
Packet_2026-12-08_06,iwuTZVVr4K0,"Option Buying & Selling में छोटा Profit कब और कैसे Book करें? | Complete Rules","R15.1 Option buying time stop: exit if no move in 15-20 min or 3-4 five-min candles (5-8 min on expiry)",options,Nifty options,5-min,"any breakout buy","time stop; price stop also (e.g. 105 vs 120 entry)","small profit or cost","expiry day halves time stop","1-min option prices",yes,"avoids theta losses",high
Packet_2026-12-08_06,iwuTZVVr4K0,"Option Buying & Selling में छोटा Profit कब और कैसे Book करें? | Complete Rules","R15.2 Two-lot scale-out: book lot 1 at ~+22%, move lot 2 stop to cost; single lot exit +15-20%",options,Nifty options,intraday,"2 lots on breakout (25,200 CE at 100)","original stop then cost","lot 1 at 122; single lot +15-20% or resistance","lot = 65","1-min option prices",yes,none,high
Packet_2026-12-08_06,iwuTZVVr4K0,"Option Buying & Selling में छोटा Profit कब और कैसे Book करें? | Complete Rules","R15.3 Buy ATM or 1 ITM strike; never delta <0.2 OTM",options,Nifty options,intraday,"delta 0.5-0.7 strikes","n/a","n/a","avoid Rs 10-20 OTM","option chain with greeks",yes,"ITM keeps profit under theta",high
Packet_2026-12-08_06,iwuTZVVr4K0,"Option Buying & Selling में छोटा Profit कब और कैसे Book करें? | Complete Rules","R15.4 VIX>18 or event day: avoid buying or book +5-10%/use spread; VIX~12: book +10-15%",options,Nifty options,intraday,"per VIX regime","not given","+5-10% high VIX; +10-15% low VIX","IV crush after events (RBI example VIX ~22)","India VIX, option prices",yes,none,high
Packet_2026-12-08_06,iwuTZVVr4K0,"Option Buying & Selling में छोटा Profit कब और कैसे Book करें? | Complete Rules","R15.5 Option sellers book at 60-70% of premium captured",options,Nifty strangles,"Friday to Tuesday expiry","sell ~+/-300 pt OTM strangle at ~Rs 40 each Friday morning","number not given","when 60-70% decayed (80 to 32)","last 30-40% causes biggest losses","option chain history",yes,"last 30-40% is root of big losses",high
Packet_2026-12-08_06,iwuTZVVr4K0,"Option Buying & Selling में छोटा Profit कब और कैसे Book करें? | Complete Rules","R15.6 Option buyers trade only first 5-15 min after breakout",options,Nifty options,intraday,"within 5-15 min of breakout/breakdown","not given","not given","delta + gamma favourable","intraday data",yes,"fastest cleanest gains",medium
Packet_2026-12-08_06,j8qnGwESejA,"RBI's BIG Banking Move! Why FIIs Bought & DIIs Sold Bank Stocks? | The N Show","R16.1 After >=10 months FII selling, overweight sector getting >50% of first big FII inflow month",positional,"Bank Nifty, financials","1-3 months","after month of >$10 bn FII inflow","not given","not given","Nov inflow $17-18 bn; 53% financials","NSDL FPI sector data",yes,"banking is long-term FII call",medium
Packet_2026-12-08_06,j8qnGwESejA,"RBI's BIG Banking Move! Why FIIs Bought & DIIs Sold Bank Stocks? | The N Show","R16.2 Credit growth exceeds deposit growth by ~3% plus SLR/CRR liquidity release, positive bank margins",investing,banks,quarters,"after RBI liquidity measures","not given","not given","credit 19% vs deposit 16.5%; SLR frees ~18%","RBI banking data",partly,none,medium
Packet_2026-12-08_06,j8qnGwESejA,"RBI's BIG Banking Move! Why FIIs Bought & DIIs Sold Bank Stocks? | The N Show","R16.3 India valuation premium 152% vs 66% average limits upside",macro,Nifty,months,"n/a","n/a","n/a","large-cap PE 21","MSCI India vs EM valuations",yes,"not cheap",medium
Packet_2026-12-08_06,kniHWSLnG9g,"Share Market Crash: बाजार में क्यों आई तेज गिरावट? 2 वजहें जान लें | Anil Singhvi","R17.1 Expiry day: spot below highest put-OI strike before 2 PM, long unwinding risk",options,Nifty,expiry day before 14:00,"avoid longs/short below max put OI (23,300 PE 2.6 cr shares)","not given","not given","before 2 PM only","intraday strike-wise OI",yes,"long unwinding follows",medium
Packet_2026-12-08_06,kniHWSLnG9g,"Share Market Crash: बाजार में क्यों आई तेज गिरावट? 2 वजहें जान लें | Anil Singhvi","R17.2 PCR extreme low (all-series ~0.67, weekly ~0.59) = oversold, long at support",options,Nifty,daily,"at support 23,125-23,231 when PCR <=0.67","close below 23,200 (trade stop heard 700; transcript may be wrong)","23,325 then 23,400-23,450 then 23,500","expiry day","daily PCR history",yes,"0.668 close to oversold",medium
Packet_2026-12-08_06,kniHWSLnG9g,"Share Market Crash: बाजार में क्यों आई तेज गिरावट? 2 वजहें जान लें | Anil Singhvi","R17.3 India VIX close above its 50-DMA = risk-off warning",other,Nifty,daily,"reduce longs after VIX close > 50-DMA","n/a","n/a","VIX +5-6% that day","India VIX daily",yes,"precedes declines",high
Packet_2026-12-08_06,kniHWSLnG9g,"Share Market Crash: बाजार में क्यों आई तेज गिरावट? 2 वजहें जान लें | Anil Singhvi","R17.4 Exit longs on Nifty close <23,200 and Bank Nifty close <56,000",positional,"Nifty, Bank Nifty",daily,"n/a","Nifty close <23,200; BN close <56,000 (heard 5600)","exit all longs","BN support 55,700-56,000","daily closes",yes,none,high
Packet_2026-12-08_06,kniHWSLnG9g,"Share Market Crash: बाजार में क्यों आई तेज गिरावट? 2 वजहें जान लें | Anil Singhvi","R17.5 Expiry settling above max call OI strike (23,400) positive",options,Nifty,expiry day,"n/a","n/a","n/a","call OI 4.2 cr shares","strike-wise OI, settlement",yes,"positive next session",medium
```

ALL VIDEOS DONE: 17
